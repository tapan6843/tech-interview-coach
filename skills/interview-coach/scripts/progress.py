"""Compute descriptive rates from saved evidence; use stdout or a temporary report file."""

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from statistics import mean

from history_records import discover
from coaching_metrics import annotate, outcomes


def rate(values):
    known = [v for v in values if v is not None]
    return {"numerator": sum(known), "denominator": len(known),
            "rate": mean(known) if known else None, "excluded": len(values) - len(known)}


def independent(meta):
    return meta["assistance"] in ("none", "neutral_clarification") and not meta.get("hints")


def problem(row):
    return (row["meta"]["round"], row["meta"]["problem_id"])


def correctness(row):
    results = row["results"]
    if results.get("execution_status") != "completed":
        return None
    cases = results["cases"]
    valid = [case["status"] for case in cases if learner_case(row, case)]
    if "failed" in valid:
        return False
    return True if valid and len(valid) == len(cases) and all(s == "passed" for s in valid) else None


def learner_case(row, case):
    attr = case.get("attribution", row["results"].get("failure_attribution"))
    if attr in ("agent_translation", "test_oracle", "infrastructure", "uncertain"):
        return False
    return case["status"] == "passed" or attr in ("user_logic", "user_complexity")


def judgments(row):
    complexity = row["complexity"]
    if "judgment" in complexity:
        yield complexity["judgment"]
    else:
        for operation in complexity.get("operations", []):
            yield operation["judgment"]


def summarize(rows):
    first = {}
    for row in rows:
        m = row["submission_meta"]
        if independent(m) and m["exposure"] == "unseen" and not m.get("previous_attempt_id"):
            first.setdefault(problem(row), row)
    dimensions = list(j for r in rows for j in judgments(r))
    accuracy = {}
    for name in ("time_accuracy", "space_accuracy", "time_justification", "space_justification"):
        states = [j.get(name) for j in dimensions]
        accuracy[name] = rate([s == "correct" if s in ("correct", "incorrect", "partially_correct") else None for s in states])
        accuracy[name]["statuses"] = dict(Counter(str(s) for s in states))
    tags = defaultdict(lambda: defaultdict(list))
    opportunities = defaultdict(set)
    weaknesses = defaultdict(set)
    for r in rows:
        key = problem(r)
        cases = [] if r["results"].get("execution_reused") else r["results"]["cases"]
        for c in cases:
            for tag in sorted(set(c["tags"])):
                tags[tag][key].append((c["status"], learner_case(r, c)))
        for o in r["observations"]["observations"]:
            if o["attribution"] in ("user_logic", "user_complexity") and o.get("evidence_refs"):
                skill = o["skill_id"]
                opportunities[skill].add(key)
                if o["polarity"] == "weakness":
                    weaknesses[skill].add(key)
    tag_rates = {}
    for tag, by_problem in tags.items():
        per_problem = [[s == "passed" for s, valid in cases if valid and s in ("passed", "failed")]
                       for cases in by_problem.values()]
        macros = [mean(v) for v in per_problem if v]
        tag_rates[tag] = {"execution": rate([s != "skipped" for cases in by_problem.values() for s, _ in cases]),
                          "micro_pass": rate([v for values in per_problem for v in values]),
                          "macro_pass": rate(macros),
                          "distinct_problems": len(by_problem),
                          "affected_problems": sum(any(not v for v in values) for values in per_problem)}
    feasible = []
    for row in rows:
        states = [j.get("constraint_feasibility") for j in judgments(row)]
        correct = correctness(row)
        known = states and all(s in ("meets", "does_not_meet") for s in states)
        feasible.append(correct and all(s == "meets" for s in states) if known and correct is not None else None)
    return {"coaching": outcomes(rows, rate, judgments),
            "attempts": len(rows), "distinct_problems": len(set(map(problem, rows))),
            "first_independent_correctness": rate([correctness(r) for r in first.values()]),
            "hint_dependency": rate([bool(r["submission_meta"].get("hints")) or r["submission_meta"]["assistance"] in ("hint","solution_exposed") for r in rows]),
            "self_correction": rate([r["meta"].get("self_correction") for r in rows]),
            "feasible_and_correct": rate(feasible), "complexity": accuracy, "tags": tag_rates,
            "skill_frequency": {s: rate([key in weaknesses[s] for key in keys]) for s, keys in opportunities.items()}}


def build(root, as_of=None):
    rows, excluded = discover(root)
    coaching_warnings = annotate(root, rows)
    groups = defaultdict(list)
    for row in rows:
        m = row["submission_meta"]
        stage = "revision" if m.get("previous_attempt_id") else "initial"
        key = (m["round"], m["exposure"], "independent" if independent(m) else "assisted", stage)
        groups[key].append(row)
    # Distinct problems and macro rates cannot be recovered by adding subgroup totals.
    buckets = defaultdict(list)
    for row in rows:
        meta = row["submission_meta"]
        month = datetime.fromisoformat(meta["created_at"]).strftime("%Y-%m")
        assistance = "independent" if independent(meta) else "assisted"
        for period in ("all", month):
            for round_name in ("all", meta["round"]):
                for mode in ("all", assistance):
                    buckets[(period, round_name, mode)].append(row)
    return {"coaching_unavailable": coaching_warnings,
            "dashboard_views": [{"period": key[0], "round": key[1], "mode": key[2],
                                  "metrics": summarize(group)} for key, group in sorted(buckets.items())],
            "schema_version": 1, "generated_at": as_of or datetime.now(timezone.utc).isoformat(),
            "period": "all saved evidence", "assessed_attempts": len(rows), "excluded_attempts": len(excluded),
            "total_attempt_records": len(rows) + len(excluded), "exclusions": excluded,
            "overall": summarize(rows),
            "groups": [dict(filters=dict(zip(("round","exposure","assistance","stage"), key)), metrics=summarize(group))
                       for key, group in sorted(groups.items())]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--as-of", help="fixed generation timestamp for replay")
    args = parser.parse_args()
    print(json.dumps(build(args.root, args.as_of), indent=2, allow_nan=False, sort_keys=True))

