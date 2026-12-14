"""Question-level coaching outcomes derived from immutable submissions and assistance."""

from collections import Counter, defaultdict
from pathlib import Path

from hints import LIMIT, event_key, ledger


def submission_mode(row):
    # A corrected evaluation can change the verdict, never the learner's mode.
    return row["submission_meta"].get("coaching", {}).get("mode")


def unassisted(meta):
    return meta["assistance"] in ("none", "neutral_clarification") and not meta.get("hints")


def independent_first(row):
    meta = row["submission_meta"]
    return (submission_mode(row) != "revision" and unassisted(meta)
            and meta["exposure"] == "unseen" and not meta.get("previous_attempt_id"))


def grades(covered, rate):
    values = {"practice": [], "revision": []}
    for row in covered:
        mode = submission_mode(row)
        if mode not in values:
            continue
        verdict = row["meta"]["coaching"]["verdict"]
        status = row["results"]["execution_status"]
        unavailable = status == "blocked" or (status == "not_executed" and row["meta"]["round"] != "lld")
        values[mode].append(None if unavailable or verdict == "inconclusive" else verdict == "success")
    values["overall"] = values["practice"] + values["revision"]
    return {key: rate(results) for key, results in values.items()}


def annotate(root, rows):
    """Resolve lifetime state once before slicing by month, round or assistance."""
    problems = defaultdict(list)
    for row in rows:
        problems[(Path(root) / row["path"]).parent.parent].append(row)
    warnings = []
    for directory, attempts in problems.items():
        if not any(r["meta"].get("coaching") for r in attempts):
            continue
        try:
            state = ledger(directory.resolve())
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            warnings.append(str(directory.relative_to(root)))
            continue
        events = state["hints"]
        snapshot = next((h for h in events if h.get("learning_opportunities")), None)
        open_skills = set()
        for row in attempts:
            meta = row["submission_meta"]
            coaching = row["meta"].get("coaching")
            if not coaching:
                continue
            before = {event_key(h) for h in meta["hints"]}
            after = [h for h in events if h.get("attempt_id") == meta["attempt_id"]]
            seen = before | {event_key(h) for h in after}
            skills = {g["skill_id"] for g in coaching["gaps"]}
            resolved = set(coaching["resolved_skills"])
            open_skills.difference_update(resolved)
            open_skills.update(skills)
            if snapshot and snapshot.get("attempt_id") == meta["attempt_id"]:
                open_skills.update(g["skill_id"] for g in snapshot["learning_opportunities"])
            targeted = {h["target_skill"] for h in events if event_key(h) in before and h.get("target_skill")}
            row["coaching_state"] = {
                "hints_before": len(before), "limit_reached": len(seen) >= LIMIT,
                "open_skills": sorted(open_skills),
                "improved": bool(resolved & targeted) if targeted else None,
                "solution_exposed": meta["assistance"] == "solution_exposed"
            }
        if state["solution_exposed"] and attempts[-1].get("coaching_state"):
            attempts[-1]["coaching_state"]["exposed_after"] = True
    return warnings


def outcomes(rows, rate, judgments):
    covered = [r for r in rows if "coaching_state" in r]
    dsa = [r["meta"]["coaching"]["pattern"] for r in covered if r["meta"]["round"] == "dsa"]
    by_question = defaultdict(list)
    for row in covered:
        by_question[row["meta"]["round"], row["meta"]["problem_id"]].append(row)

    solved = [0] * (LIMIT + 1)
    limit_count = exposed = 0
    gaps = Counter()
    improvement = []
    unverified = revision_without_hints = 0
    reassessments = []
    for attempts in by_question.values():
        latest = attempts[-1]["coaching_state"]
        for row in attempts:
            coaching = row["meta"]["coaching"]
            if (submission_mode(row) == "reassessment" and coaching["verdict"] != "inconclusive"
                    and independent_first(row)):
                reassessments.append(coaching["verdict"] == "success")
                break
        gaps.update(latest["open_skills"])
        limit_count += any(r["coaching_state"]["limit_reached"] for r in attempts)
        exposed += latest["solution_exposed"] or latest.get("exposed_after", False)
        changes = [r["coaching_state"]["improved"] for r in attempts]
        if any(value is not None for value in changes):
            improvement.append(any(changes))
        for row in attempts:
            if row["meta"]["coaching"]["verdict"] != "success":
                continue
            state = row["coaching_state"]
            n = state["hints_before"]
            if state["solution_exposed"]:
                break
            if n == 0 and submission_mode(row) == "revision":
                revision_without_hints += 1
            elif n == 0 and not independent_first(row):
                unverified += 1
            elif n <= LIMIT:
                solved[n] += 1
            break

    def pattern_rate(key):
        return rate([p[key] == "correct" if p[key] in ("correct", "incorrect", "partially_correct")
                     else None for p in dsa])

    omissions = {"pattern": rate([p["recognition"] == "not_provided" for p in dsa])}
    for key in ("time_accuracy", "space_accuracy", "time_justification", "space_justification"):
        eligible = [[j[key] for j in judgments(r) if j.get(key) not in (None, "not_applicable", "not_assessable")]
                    for r in covered]
        omissions[key] = rate(["not_provided" in states for states in eligible if states])
    return {"covered_attempts": len(covered), "questions": len(by_question),
            "grades": grades(covered, rate), "revision_without_hints": revision_without_hints,
            "recognition": pattern_rate("recognition"), "applicability": pattern_rate("applicability"),
            "omissions": omissions, "solved_by_hints": solved, "unverified_success": unverified,
            "limit_reached": limit_count, "solution_exposed": exposed,
            "unresolved": dict(gaps), "improved_after_hint": rate(improvement),
            "unseen_reassessment": rate(reassessments)}
