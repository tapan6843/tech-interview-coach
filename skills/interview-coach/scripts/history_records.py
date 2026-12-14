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
            ids = [c["test_id"] for c in cases]
            if len(set(ids)) != len(ids) or any(c["status"] not in ("passed", "failed", "error", "timeout", "skipped")
                                                or not isinstance(c["tags"], list) for c in cases):
                raise ValueError("invalid case record")
            for o in parts["observations"]["observations"]:
                if not isinstance(o, dict) or not all(k in o for k in ("skill_id", "polarity", "attribution", "evidence_refs")):
                    raise ValueError("incomplete observation")
                if not isinstance(o["evidence_refs"], list):
                    raise ValueError("invalid observation evidence references")
                for ref in o["evidence_refs"]:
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

