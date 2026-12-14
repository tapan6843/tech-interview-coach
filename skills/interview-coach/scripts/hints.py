"""Read or append one question's assistance events. Run from the repository root."""

import argparse
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

LIMIT = 3


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def event_key(event):
    if isinstance(event, str):
        return event
    if event.get("event_id"):
        return event["event_id"]
    # Older revisions can embed the same event also saved in assistance/.
    identity = [event.get(k) for k in ("timestamp", "type", "content", "reference")]
    return hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()


def ledger(problem):
    events = {}
    exposed = False
    for path in sorted((problem / "assistance").glob("*.json")):
        event = load(path)
        if event["type"] == "hint":
            events[event_key(event)] = event
        elif event["type"] != "solution_exposed":
            raise ValueError(f"Unrecognized assistance event: {path}")
        exposed |= event["type"] == "solution_exposed" or bool(event.get("solution_exposed"))
    for path in sorted((problem / "attempts").glob("*/metadata.json")):
        meta = load(path)
        exposed |= meta.get("assistance") == "solution_exposed"
        for hint in meta.get("hints", []):
            if isinstance(hint, dict) and hint.get("type") == "neutral_clarification":
                continue
            key = event_key(hint)
            events.setdefault(key, hint if isinstance(hint, dict) else {"event_id": key})
    ordered = sorted(events.values(), key=lambda h: h.get("timestamp") or "")
    exposed |= any(bool(h.get("solution_exposed")) for h in ordered)
    return {"hints": ordered, "solution_exposed": exposed,
            "used": len(events), "remaining": max(0, LIMIT - len(events))}


def publish(path, event):
    # Exclusive publication makes a racing writer retry the same level explicitly.
    path.parent.mkdir(exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8") as temp:
        json.dump(event, temp, indent=2, ensure_ascii=False)
        temp.write("\n")
        temp.flush()
        os.fsync(temp.fileno())
        os.link(temp.name, path)
    return load(path)


def issue(attempt, level, target, content, requested=False):
    problem = attempt.parent.parent
    meta = load(attempt / "metadata.json")
    if not attempt.name.isdecimal() or any(
            p.parent.name.isdecimal() and int(p.parent.name) > int(attempt.name)
            for p in attempt.parent.glob("*/metadata.json")):
        raise ValueError("A later submission exists. Recheck the latest attempt.")
    state = ledger(problem)
    coach = meta.get("coaching", {})
    if meta["status"] != "evaluated" or coach.get("mode") != "practice":
        raise ValueError("Hints require an evaluated practice submission")
    if coach.get("verdict") != "needs_work" or meta.get("supersedes") or state["solution_exposed"]:
        raise ValueError("No hint eligible")
    if not state["remaining"] or level != state["used"] + 1:
        raise ValueError("Stale or exhausted hint budget")
    if not content.strip() or any(h.get("content", "").strip() == content.strip() for h in state["hints"]):
        raise ValueError("Empty or repeated hint")
    if not requested and any(h.get("attempt_id") == meta["attempt_id"] for h in state["hints"]):
        raise ValueError("Automatic hint already issued")
    if target not in {g["skill_id"] for g in coach["gaps"]}:
        raise ValueError("Hint target must be a recorded gap")
    result = load(attempt / "results.json")
    if result["execution_status"] == "not_executed" and meta["round"] != "lld":
        raise ValueError("Unavailable execution")
    if result["execution_status"] == "blocked" or result.get("failure_attribution") in (
            "agent_translation", "infrastructure", "test_oracle", "uncertain"):
        raise ValueError("Execution cannot support a learner hint")
    if result["execution_status"] in ("compile_error", "runtime_error", "timeout") and (
            result.get("failure_attribution") != "user_logic"):
        raise ValueError("Unattributed execution failure")
    event = {"schema_version": 1, "type": "hint", "attempt_id": meta["attempt_id"],
             "event_id": f"{meta['round']}-{meta['problem_id']}-hint-{level}",
             "level": level, "target_skill": target, "content": content.strip(),
             "trigger": "requested" if requested else "automatic",
             "timestamp": datetime.now(timezone.utc).isoformat(), "solution_exposed": False}
    if level == LIMIT:
        event["learning_opportunities"] = coach["gaps"]
    return publish(problem / "assistance" / f"hint-{level}.json", event)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("attempt", type=Path)
    parser.add_argument("--issue", type=int, choices=range(1, LIMIT + 1))
    parser.add_argument("--target")
    parser.add_argument("--content")
    parser.add_argument("--requested", action="store_true")
    parser.add_argument("--solution-exposed", action="store_true")
    args = parser.parse_args()
    attempt = args.attempt.resolve()
    problem = attempt.parent.parent
    if attempt.parent.name != "attempts" or not attempt.is_dir():
        parser.error("Supply an existing numbered attempt directory")
    try:
        if args.issue:
            if args.solution_exposed or not args.content or not args.target:
                parser.error("Supply a target and content for the requested level")
            response = issue(attempt, args.issue, args.target, args.content, args.requested)
        elif args.solution_exposed:
            meta = load(attempt / "metadata.json")
            if meta.get("coaching", {}).get("mode") in ("revision", "reassessment"):
                raise ValueError("Solutions are unavailable in Revision and Reassessment")
            response = publish(problem / "assistance" / "solution.json", {
                "schema_version": 1, "type": "solution_exposed", "attempt_id": meta["attempt_id"],
                "timestamp": datetime.now(timezone.utc).isoformat()})
        else:
            response = ledger(problem)
        print(json.dumps(response, indent=2))
    except (KeyError, ValueError, OSError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
