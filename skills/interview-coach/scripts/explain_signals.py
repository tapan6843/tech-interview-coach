"""Read-only learner signal lookup for the Explain workflow. Never writes to disk."""

import argparse
import json
import re
import sys
from pathlib import Path

from hints import ledger
from history_records import discover

NON_LEARNER_ATTRIBUTIONS = frozenset({"agent_translation", "test_oracle", "infrastructure", "uncertain"})
LEARNER_ATTRIBUTIONS = frozenset({"user_logic", "user_complexity"})
COMPLEXITY_KEYS = ("time_accuracy", "space_accuracy", "time_justification", "space_justification")
ISSUE_STATUSES = frozenset({"incorrect", "partially_correct", "not_provided"})


def norm_words(text):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).split())


def norm_compact(text):
    return re.sub(r"[^a-z0-9]+", "", (text or "").lower())


def read_title(problem_dir):
    problem_md = problem_dir / "problem.md"
    if not problem_md.is_file():
        return problem_dir.name
    try:
        for line in problem_md.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if stripped.startswith("#"):
                heading = stripped.lstrip("#").strip()
                if heading:
                    return heading
    except OSError:
        pass
    return problem_dir.name


def rel_path(root, path):
    return str(path.resolve().relative_to(root.resolve()))


def find_problem_dirs(root, round_filter=None):
    rounds = [round_filter] if round_filter else ["dsa", "lld"]
    found = []
    for rnd in rounds:
        base = root / "history" / rnd
        if not base.is_dir():
            continue
        for entry in sorted(base.iterdir()):
            if entry.is_dir() and not entry.name.startswith("."):
                found.append((rnd, entry.name, entry, read_title(entry)))
    return found


def match_problem(root, query, round_filter=None):
    raw = (query or "").strip()
    inferred_round = round_filter
    if not inferred_round and "/" in raw:
        prefix, rest = raw.split("/", 1)
        if prefix.lower() in ("dsa", "lld") and rest.strip():
            inferred_round = prefix.lower()
            raw = rest.strip()
    q_words = norm_words(raw)
    q_compact = norm_compact(raw)
    if not q_compact:
        return "not_found", []

    candidates = find_problem_dirs(root, inferred_round)
    exact, token_match, substring = [], [], []
    q_tokens = set(q_words.split())
    for item in candidates:
        rnd, pid, pdir, title = item
        pid_words, pid_compact = norm_words(pid), norm_compact(pid)
        title_words, title_compact = norm_words(title), norm_compact(title)
        if q_compact in (pid_compact, title_compact) or q_words in (pid_words, title_words):
            exact.append(item)
            continue
        if len(q_compact) < 3:
            continue
        all_tokens = set(pid_words.split()) | set(title_words.split())
        if q_tokens and (q_tokens.issubset(all_tokens) or set(pid_words.split()).issubset(q_tokens)):
            token_match.append(item)
        elif q_compact in pid_compact or q_compact in title_compact or pid_compact in q_compact:
            substring.append(item)

    for bucket in (exact, token_match, substring):
        if len(bucket) == 1:
            return "found", bucket
        if len(bucket) > 1:
            return "ambiguous", bucket
    return "not_found", []


def collect_references(root, problem_dir):
    refs = []
    for container in ("reference", "solution"):
        base = problem_dir / container
        if not base.is_dir():
            continue
        versions = sorted((p for p in base.iterdir() if p.is_dir()), reverse=True)
        for ver in versions:
            entry = {"kind": container, "version": ver.name, "paths": [], "validation_status": None}
            for item in sorted(ver.iterdir()):
                if item.name.startswith("."):
                    continue
                if item.is_file() or (item.is_dir() and item.name == "src"):
                    entry["paths"].append(rel_path(root, item))
            val_file = ver / "validation.json"
            if val_file.is_file():
                try:
                    val = json.loads(val_file.read_text(encoding="utf-8"))
                    entry["validation_status"] = val.get("status")
                except (OSError, ValueError, TypeError):
                    entry["validation_status"] = "unreadable"
            if entry["paths"]:
                refs.append(entry)
    return refs


def inspect_raw_attempts(problem_dir):
    drafts = 0
    reassessment_warning = False
    latest_raw = None
    attempts_dir = problem_dir / "attempts"
    if not attempts_dir.is_dir():
        return drafts, reassessment_warning, latest_raw
    numbered = sorted(p for p in attempts_dir.iterdir() if p.is_dir())
    for attempt in numbered:
        meta_path = attempt / "metadata.json"
        if not meta_path.is_file():
            drafts += 1
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError):
            drafts += 1
            continue
        latest_raw = meta
        status = meta.get("status")
        if status in ("draft", "blocked"):
            drafts += 1
        coaching = meta.get("coaching") or {}
        if coaching.get("mode") == "reassessment" and (
                status in ("draft", "blocked") or coaching.get("verdict") != "success"):
            reassessment_warning = True
    return drafts, reassessment_warning, latest_raw


def truncate_value(value, limit=120):
    if value is None:
        return None
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    return text if len(text) <= limit else text[: limit - 3] + "..."


def extract_complexity(latest_row):
    comp = latest_row["complexity"]
    issues = []
    optimization_opportunity = False
    if "judgment" in comp and isinstance(comp["judgment"], dict):
        j = comp["judgment"]
        for key in COMPLEXITY_KEYS:
            if j.get(key) in ISSUE_STATUSES:
                issues.append({"scope": "overall", "dimension": key, "status": j[key]})
        optimization_opportunity = j.get("optimization_opportunity") == "yes"
    else:
        for op in comp.get("operations", []):
            if not isinstance(op, dict):
                continue
            name = op.get("operation") or "operation"
            j = op.get("judgment") or {}
            for key in COMPLEXITY_KEYS:
                if j.get(key) in ISSUE_STATUSES:
                    issues.append({"scope": name, "dimension": key, "status": j[key]})
            if j.get("optimization_opportunity") == "yes":
                optimization_opportunity = True
    user = comp.get("user_assessment") or {}
    ref = comp.get("reference_assessment") or {}
    agent = comp.get("agent_assessment") or {}
    return {
        "issues": issues,
        "optimization_opportunity": optimization_opportunity,
        "user_time": user.get("time"),
        "user_space": user.get("space"),
        "agent_time": agent.get("time_worst") or agent.get("time_expected"),
        "agent_space": agent.get("auxiliary_space"),
        "reference_time": ref.get("time_worst") or ref.get("time_expected"),
        "reference_space": ref.get("auxiliary_space"),
    }


def extract_failed_cases(latest_row):
    res = latest_row["results"]
    if res.get("failure_attribution") in NON_LEARNER_ATTRIBUTIONS:
        return [], []
    failed = []
    tags = set()
    for case in res.get("cases", []):
        if case.get("status") not in ("failed", "timeout", "error"):
            continue
        if case.get("attribution") in NON_LEARNER_ATTRIBUTIONS:
            continue
        case_tags = [t for t in case.get("tags", []) if isinstance(t, str)]
        tags.update(case_tags)
        failed.append({
            "test_id": case.get("test_id"),
            "status": case.get("status"),
            "tags": case_tags,
            "expected": truncate_value(case.get("expected")),
            "actual": truncate_value(case.get("actual")),
        })
    return failed[:6], sorted(tags)


def build_focus_priorities(pattern_sig, open_gaps, open_weaknesses, complexity_info, resolved_weaknesses):
    priorities = []
    seen_keys = set()

    def add(category, skill_id, detail, refs=()):
        key = (category, skill_id)
        if key in seen_keys:
            return
        seen_keys.add(key)
        priorities.append({
            "category": category,
            "skill_id": skill_id,
            "detail": detail,
            "evidence_refs": list(refs),
        })

    if pattern_sig:
        for dim in ("applicability", "recognition"):
            st = pattern_sig.get(dim)
            if st in ISSUE_STATUSES:
                add("pattern", f"pattern_{dim}",
                    f"Pattern {dim} was {st} (submitted: {pattern_sig.get('wording') or 'none'}).")

    for gap in open_gaps:
        cat = "complexity" if gap["skill_id"] == "complexity_analysis" else "gap"
        add(cat, gap["skill_id"], gap["detail"], gap.get("evidence_refs", []))

    for obs in open_weaknesses:
        cat = "complexity" if obs["attribution"] == "user_complexity" else "weakness"
        detail = obs.get("symptom") or obs.get("root_cause_hypothesis") or obs["skill_id"]
        add(cat, obs["skill_id"], detail, obs.get("evidence_refs", []))

    if complexity_info["issues"] and not any(p["category"] == "complexity" for p in priorities):
        summary = ", ".join(
            f"{i['scope']}:{i['dimension']}={i['status']}" if i["scope"] != "overall"
            else f"{i['dimension']}={i['status']}"
            for i in complexity_info["issues"]
        )
        add("complexity", "complexity_analysis", f"Complexity judgment issues: {summary}.")

    has_open = bool(priorities)
    if complexity_info["optimization_opportunity"]:
        ref_t = complexity_info.get("reference_time")
        ref_s = complexity_info.get("reference_space")
        target = ", ".join(x for x in (f"time {ref_t}" if ref_t else None, f"space {ref_s}" if ref_s else None) if x)
        prefix = "Optimal approach improves on submitted bounds" if has_open else "Working solution has an optimization opportunity"
        detail = f"{prefix} ({target})." if target else f"{prefix}."
        add("optimization", "optimization_reasoning", detail)

    if not has_open and resolved_weaknesses:
        for obs in resolved_weaknesses:
            detail = obs.get("symptom") or obs.get("root_cause_hypothesis") or obs["skill_id"]
            add("resolved_reinforcement", obs["skill_id"], f"Earlier mistake (later fixed): {detail}", obs.get("evidence_refs", []))

    if has_open:
        focus_kind = "open_gaps"
    elif complexity_info["optimization_opportunity"]:
        focus_kind = "optimization_only"
    elif resolved_weaknesses:
        focus_kind = "resolved_reinforcement"
    else:
        focus_kind = "clean_review"
    return focus_kind, priorities[:3]


def inspect(root, query, round_filter=None):
    root = Path(root).resolve()
    status, matches = match_problem(root, query, round_filter)
    if status == "ambiguous":
        return {
            "schema_version": 1,
            "status": "ambiguous",
            "mode": "disambiguate",
            "query": query,
            "candidates": [
                {"round": r, "problem_id": pid, "title": title, "path": rel_path(root, pdir)}
                for r, pid, pdir, title in matches
            ],
            "signals": None,
        }
    if status == "not_found":
        return {
            "schema_version": 1,
            "status": "not_found",
            "mode": "general",
            "query": query,
            "problem": None,
            "signals": None,
        }

    rnd, pid, pdir, title = matches[0]
    eligible, excluded = discover(root)
    attempts = [row for row in eligible if row["meta"]["round"] == rnd and row["meta"]["problem_id"] == pid]
    problem_excluded = [e for e in excluded if e["path"].startswith(f"history/{rnd}/{pid}/")]
    drafts, reassessment_warning, _ = inspect_raw_attempts(pdir)

    ledger_warning = False
    try:
        assist = ledger(pdir)
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        assist = {"hints": [], "solution_exposed": False, "used": 0, "remaining": 3}
        ledger_warning = True

    references = collect_references(root, pdir)
    problem_info = {
        "round": rnd,
        "problem_id": pid,
        "title": title,
        "path": rel_path(root, pdir),
        "problem_md": rel_path(root, pdir / "problem.md") if (pdir / "problem.md").is_file() else None,
        "references": references,
    }

    if not attempts and drafts == 0 and assist["used"] == 0 and not assist["solution_exposed"]:
        return {
            "schema_version": 1,
            "status": "not_found",
            "mode": "general",
            "query": query,
            "problem": problem_info,
            "signals": None,
        }

    if not attempts:
        return {
            "schema_version": 1,
            "status": "found",
            "mode": "general",
            "query": query,
            "problem": problem_info,
            "signals": {
                "focus_kind": "general",
                "attempts_count": 0,
                "draft_or_blocked_attempts": drafts,
                "reassessment_warning": reassessment_warning,
                "hints_used": assist["used"],
                "solution_exposed": assist["solution_exposed"],
                "ledger_warning": ledger_warning,
                "focus_priorities": [],
                "excluded_records": problem_excluded,
            },
        }

    modes = sorted({
        (row["submission_meta"].get("coaching") or {}).get("mode", "legacy")
        for row in attempts
    })
    latest = attempts[-1]
    latest_coaching = latest["meta"].get("coaching")

    # Track P2+ open gaps across attempts + H3 learning_opportunities snapshot.
    open_gaps_map = {}
    h3_snapshot = next((h for h in assist["hints"] if h.get("learning_opportunities")), None)
    resolved_skills = set()
    strengths = set()
    excluded_non_learner = 0
    weaknesses_by_attempt = []

    for idx, row in enumerate(attempts):
        coaching = row["meta"].get("coaching")
        if coaching:
            for s in coaching.get("resolved_skills", []):
                open_gaps_map.pop(s, None)
                resolved_skills.add(s)
            for gap in coaching.get("gaps", []):
                open_gaps_map[gap["skill_id"]] = {
                    "skill_id": gap["skill_id"],
                    "detail": gap["detail"],
                    "evidence_refs": gap.get("evidence_refs", []),
                }
            if h3_snapshot and h3_snapshot.get("attempt_id") == row["submission_meta"]["attempt_id"]:
                for gap in h3_snapshot["learning_opportunities"]:
                    open_gaps_map.setdefault(gap["skill_id"], {
                        "skill_id": gap["skill_id"],
                        "detail": gap["detail"],
                        "evidence_refs": gap.get("evidence_refs", []),
                    })

        attempt_weaknesses = []
        for obs in row["observations"].get("observations", []):
            attr = obs.get("attribution")
            if attr in NON_LEARNER_ATTRIBUTIONS:
                excluded_non_learner += 1
                continue
            if attr not in LEARNER_ATTRIBUTIONS:
                continue
            if obs.get("polarity") == "strength":
                strengths.add(obs["skill_id"])
            elif obs.get("polarity") == "weakness":
                attempt_weaknesses.append({
                    "attempt_id": row["meta"]["attempt_id"],
                    "attempt_index": idx,
                    "skill_id": obs["skill_id"],
                    "attribution": attr,
                    "symptom": obs.get("symptom"),
                    "root_cause_hypothesis": obs.get("root_cause_hypothesis"),
                    "severity": obs.get("severity"),
                    "evidence_refs": obs.get("evidence_refs", []),
                })
        weaknesses_by_attempt.append(attempt_weaknesses)

    strengths.update(resolved_skills)

    # Separate currently-open learner weaknesses from earlier weaknesses resolved in later attempts.
    latest_idx = len(attempts) - 1
    latest_passed_all = (
        latest["results"].get("execution_status") == "completed"
        and bool(latest["results"].get("cases"))
        and all(c.get("status") == "passed" for c in latest["results"]["cases"])
    )
    latest_weakness_skills = {w["skill_id"] for w in weaknesses_by_attempt[latest_idx]}
    open_weaknesses = []
    resolved_weaknesses = []

    if latest_coaching:
        # In P2+, open_gaps tracks unresolved skills; include latest attempt's learner weaknesses too.
        for w in weaknesses_by_attempt[latest_idx]:
            if w["skill_id"] not in open_gaps_map:
                open_weaknesses.append(w)
        for prior_list in weaknesses_by_attempt[:latest_idx]:
            for w in prior_list:
                if w["skill_id"] in resolved_skills or (
                        w["skill_id"] not in open_gaps_map and w["skill_id"] not in latest_weakness_skills):
                    resolved_weaknesses.append(w)
    else:
        # Legacy P0 attempts: latest attempt weaknesses are open; earlier weaknesses absent from a passing latest attempt are resolved.
        open_weaknesses = list(weaknesses_by_attempt[latest_idx])
        for prior_list in weaknesses_by_attempt[:latest_idx]:
            for w in prior_list:
                if w["skill_id"] not in latest_weakness_skills and (latest_passed_all or w["skill_id"] in strengths):
                    resolved_weaknesses.append(w)
                elif w["skill_id"] not in latest_weakness_skills:
                    open_weaknesses.append(w)

    complexity_info = extract_complexity(latest)
    failed_cases, failed_tags = extract_failed_cases(latest)
    pattern_sig = latest_coaching.get("pattern") if (latest_coaching and rnd == "dsa") else None
    open_gaps = list(open_gaps_map.values())
    focus_kind, focus_priorities = build_focus_priorities(
        pattern_sig, open_gaps, open_weaknesses, complexity_info, resolved_weaknesses
    )

    latest_verdict = (
        latest_coaching["verdict"]
        if latest_coaching
        else ("passed" if latest_passed_all else "needs_work")
    )

    return {
        "schema_version": 1,
        "status": "found",
        "mode": "targeted",
        "query": query,
        "problem": problem_info,
        "signals": {
            "focus_kind": focus_kind,
            "focus_priorities": focus_priorities,
            "attempts_count": len(attempts),
            "draft_or_blocked_attempts": drafts,
            "modes_used": modes,
            "latest_attempt_id": latest["meta"]["attempt_id"],
            "latest_verdict": latest_verdict,
            "latest_reasoning_path": f"{latest['path']}/reasoning.md",
            "hints_used": assist["used"],
            "solution_exposed": assist["solution_exposed"],
            "reassessment_warning": reassessment_warning,
            "pattern": pattern_sig,
            "open_gaps": open_gaps,
            "open_weaknesses": open_weaknesses,
            "resolved_weaknesses": resolved_weaknesses,
            "strengths": sorted(strengths),
            "failed_cases": failed_cases,
            "failed_tags": failed_tags,
            "complexity": complexity_info,
            "excluded_non_learner_observations": excluded_non_learner,
            "ledger_warning": ledger_warning,
            "excluded_records": problem_excluded,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Repository root directory")
    parser.add_argument("query", help="Problem ID, title, or <round>/<problem-id>")
    parser.add_argument("--round", dest="round_filter", choices=("dsa", "lld"), default=None)
    args = parser.parse_args()
    result = inspect(args.root, args.query, args.round_filter)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
