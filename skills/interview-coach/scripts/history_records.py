"""Read version-one evidence using repository-relative paths, retaining exclusion reasons."""

import hashlib
import json
from collections import Counter
from datetime import datetime
from pathlib import Path


def load_object(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or value.get("schema_version") != 1:
        raise ValueError(f"unsupported or missing schema in {path.name}")
    return value


def validate_coaching(meta, judgments, observations):
    if "coaching" not in meta:
        return []
    coaching = meta["coaching"]
    if coaching["mode"] not in ("practice", "revision", "reassessment"):
        raise ValueError("invalid coaching mode")
    if coaching["verdict"] not in ("success", "needs_work", "inconclusive"):
        raise ValueError("invalid coaching verdict")
    if type(coaching["clarification_rounds"]) is not int or coaching["clarification_rounds"] not in (0, 1):
        raise ValueError("invalid clarification count")
    elapsed = coaching.get("evaluation_ms")
    if elapsed is not None and (type(elapsed) is not int or elapsed < 0):
        raise ValueError("invalid evaluation duration")
    pattern = coaching["pattern"]
    if meta["round"] == "dsa":
        allowed = {"correct", "incorrect", "partially_correct", "not_provided", "not_assessable", "ambiguous"}
        if pattern["recognition"] not in allowed or pattern["applicability"] not in allowed:
            raise ValueError("invalid pattern assessment")
        if not isinstance(pattern["ids"], list) or any(not isinstance(i, str) for i in pattern["ids"]):
            raise ValueError("invalid pattern identifiers")
        if pattern["recognition"] in ("correct", "partially_correct") and not (
                pattern["ids"] and pattern["wording"]):
            raise ValueError("pattern credit needs explicit evidence")
    elif pattern is not None:
        raise ValueError("LLD design patterns are optional; use null for DSA assessment")
    gaps = coaching["gaps"]
    if not isinstance(gaps, list) or not isinstance(coaching["resolved_skills"], list):
        raise ValueError("invalid opportunity list")
    if any(not isinstance(g["skill_id"], str) or not g["skill_id"] or not g["detail"]
           or not isinstance(g["evidence_refs"], list) or not g["evidence_refs"] for g in gaps):
        raise ValueError("incomplete learning opportunity")
    open_ids = {g["skill_id"] for g in gaps}
    resolved = set(coaching["resolved_skills"])
    strengths = {o["skill_id"] for o in observations if o["polarity"] == "strength" and o["evidence_refs"]}
    if resolved & open_ids or not resolved.issubset(strengths):
        raise ValueError("resolution needs positive evidence and a closed gap")
    if coaching["verdict"] == "success":
        if pattern and any(pattern[k] != "correct" for k in ("recognition", "applicability")):
            raise ValueError("success requires supported DSA pattern judgments")
        if any(j.get(k) in ("incorrect", "partially_correct", "not_provided")
               for j in judgments for k in ("time_accuracy", "space_accuracy", "time_justification", "space_justification")):
            raise ValueError("success contradicts complexity evidence")
    if coaching["verdict"] != "inconclusive":
        if bool(gaps) != (coaching["verdict"] == "needs_work"):
            raise ValueError("verdict disagrees with outstanding gaps")
        if pattern and pattern["recognition"] == "not_provided" and "pattern_recognition" not in open_ids:
            raise ValueError("missing pattern gap")
        keys = ("time_accuracy", "space_accuracy", "time_justification", "space_justification")
        if meta["round"] == "dsa" and (not judgments or any(k not in judgments[0] for k in keys)):
            raise ValueError("record all four DSA judgments including missing answers")
        if any(j.get(k) == "not_provided" for j in judgments for k in keys) and "complexity_analysis" not in open_ids:
            raise ValueError("missing complexity gap")
    return gaps


def discover(root):
    root = Path(root).resolve()
    records, excluded = [], []
    for path in sorted((root / "history").glob("*/*/attempts/*")):
        if not path.is_dir():
            continue
        rel = path.relative_to(root)
        try:
            if not path.resolve().is_relative_to(root):
                raise ValueError("external attempt path")
            meta = load_object(path / "metadata.json")
            if (meta["round"], meta["problem_id"]) != tuple(rel.parts[1:3]):
                raise ValueError("problem identity mismatch")
            stamp = datetime.fromisoformat(meta["created_at"])
            if stamp.utcoffset() is None or not isinstance(meta["attempt_id"], str) or not meta["attempt_id"]:
                raise ValueError("missing offset or attempt ID")
            if meta["status"] not in ("evaluated", "superseded"):
                raise ValueError(f"attempt status {meta['status']}")
            if not (path / "reasoning.md").is_file():
                raise ValueError("original reasoning unavailable")
            parts = {name: load_object(path / (name + ".json"))
                     for name in ("results", "observations", "complexity")}
            for data in parts.values():
                if data.get("attempt_id", meta["attempt_id"]) != meta["attempt_id"]:
                    raise ValueError("attempt ID mismatch")
            if not isinstance(parts["results"]["cases"], list) or not isinstance(parts["observations"]["observations"], list):
                raise ValueError("invalid cases or observations")
            if meta["assistance"] not in ("none", "neutral_clarification", "hint", "solution_exposed"):
                raise ValueError("unknown assistance")
            if meta["exposure"] not in ("seen", "unseen", "unknown") or not isinstance(meta["hints"], list):
                raise ValueError("invalid exposure or hints")
            if not isinstance(meta["source_paths"], list):
                raise ValueError("invalid source paths")
            for field in ("previous_attempt_id", "supersedes"):
                if meta.get(field) is not None and not isinstance(meta[field], str):
                    raise ValueError("invalid attempt linkage")
            if meta.get("self_correction") is not None and type(meta["self_correction"]) is not bool:
                raise ValueError("invalid self_correction")
            judgments = ([parts["complexity"]["judgment"]] if "judgment" in parts["complexity"]
                         else [op["judgment"] for op in parts["complexity"].get("operations", [])])
            if any(not isinstance(j, dict) for j in judgments):
                raise ValueError("invalid complexity judgment")
            cases = parts["results"]["cases"]
            if meta.get("coaching", {}).get("verdict") == "success":
                design_only = meta["round"] == "lld" and parts["results"]["execution_status"] == "not_executed"
                if not design_only and (parts["results"]["execution_status"] != "completed" or not cases
                                        or any(c["status"] != "passed" for c in cases)):
                    raise ValueError("success lacks verified behavior")
            ids = [c["test_id"] for c in cases]
            if len(set(ids)) != len(ids) or any(c["status"] not in ("passed", "failed", "error", "timeout", "skipped")
                                                or not isinstance(c["tags"], list) for c in cases):
                raise ValueError("invalid case record")
            observations = parts["observations"]["observations"]
            gaps = validate_coaching(meta, judgments, observations)
            for o in observations:
                if not isinstance(o, dict) or not all(k in o for k in ("skill_id", "polarity", "attribution", "evidence_refs")):
                    raise ValueError("incomplete observation")
                if not isinstance(o["evidence_refs"], list):
                    raise ValueError("invalid observation evidence references")
            for item in observations + gaps:
                for ref in item["evidence_refs"]:
                    name = ref.split("#", 1)[0]
                    file = (root / name).resolve()
                    if Path(name).is_absolute() or not file.is_relative_to(root) or not file.is_file():
                        raise ValueError("unavailable observation evidence: " + name)
            for name, digest in parts["results"].get("artifact_sha256", {}).items():
                source = (root / name).resolve()
                if Path(name).is_absolute() or not source.is_relative_to(root):
                    raise ValueError("external replay artifact")
                if hashlib.sha256(source.read_bytes()).hexdigest() != digest:
                    raise ValueError("replay artifact digest mismatch: " + name)
            for source in meta["source_paths"]:
                file = (root / source).resolve()
                if Path(source).is_absolute() or not file.is_relative_to(root) or not file.is_file():
                    raise ValueError("unavailable source " + source)
            records.append(dict(path=str(rel), meta=meta, **parts))
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
            excluded.append({"path": str(rel), "reason": str(error).replace(str(root) + "/", "")})

    counts = Counter(r["meta"]["attempt_id"] for r in records)
    by_id = {r["meta"]["attempt_id"]: r for r in records if counts[r["meta"]["attempt_id"]] == 1}
    replaced = {r["meta"].get("supersedes") for r in records if counts[r["meta"]["attempt_id"]] == 1}
    eligible = []
    for row in records:
        ident = row["meta"]["attempt_id"]
        if counts[ident] != 1 or ident in replaced or row["meta"]["status"] == "superseded":
            reason = "duplicate ID" if counts[ident] != 1 else "superseded"
            excluded.append({"path": row["path"], "reason": reason})
        else:
            # A corrected translation evaluates the original learner submission.
            origin = row
            visited = {ident}
            while origin["meta"].get("supersedes"):
                parent = origin["meta"]["supersedes"]
                older = by_id.get(parent)
                if parent in visited or older is None or older["meta"]["problem_id"] != row["meta"]["problem_id"] or older["meta"]["round"] != row["meta"]["round"]:
                    break
                visited.add(parent)
                origin = older
            if origin["meta"].get("supersedes"):
                excluded.append({"path": row["path"], "reason": "unresolved correction chain"})
            else:
                row["submission_meta"] = origin["meta"]
                eligible.append(row)
    eligible.sort(key=lambda r: (datetime.fromisoformat(r["submission_meta"]["created_at"]), r["path"]))
    return eligible, excluded


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    records, exclusions = discover(args.root)
    print(json.dumps({"records": [r["path"] for r in records], "exclusions": exclusions}, indent=2))

