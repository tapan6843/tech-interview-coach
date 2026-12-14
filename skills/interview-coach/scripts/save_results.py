"""Publish a complete result manifest once, after reconciling it with the frozen suite."""

import argparse
import hashlib
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


def publish(root, suite_path, draft, destination):
    root = root.resolve()

    def artifact(relative):
        path = (root / relative).resolve()
        if Path(relative).is_absolute() or not path.is_relative_to(root):
            raise ValueError(f"Expected a project-relative artifact: {relative}")
        return path

    suite = json.loads(artifact(suite_path).read_text())
    result = json.loads(draft.read_text())
    if suite["schema_version"] != 1 or result["schema_version"] != 1 or result["suite_id"] != suite["suite_id"]:
        raise ValueError("Suite or schema mismatch")
    statuses = {"completed", "compile_error", "timeout", "runtime_error", "blocked", "not_executed"}
    if result["execution_status"] not in statuses or not result.get("attempt_id"):
        raise ValueError("Invalid run identity or execution status")
    if result["execution_status"] in ("blocked", "not_executed") and not result.get("limitations"):
        raise ValueError("Unavailable execution needs a recorded reason")
    if result["execution_status"] == "completed" and not all(result.get(k) for k in ("environment", "commands", "artifact_paths")):
        raise ValueError("Missing replay provenance")
    expected = {c["test_id"]: c for c in suite["cases"]}
    recorded = {c["test_id"]: c for c in result["cases"]}
    if (expected.keys() != recorded.keys() or len(expected) != len(suite["cases"])
            or len(recorded) != len(result["cases"])):
        raise ValueError("Missing, unexpected or repeated case ID")

    counts = dict.fromkeys(("passed", "failed", "skipped", "error", "timeout"), 0)
    for key, row in recorded.items():
        case = expected[key]
        for field in ("input", "fixture_path", "tags", "expected", "expected_predicate"):
            if field in case and row[field] != case[field]:
                raise ValueError(f"{key}: {field} differs from frozen suite")
        status = row["status"]
        if status not in counts:
            raise ValueError(f"{key}: invalid case status")
        if "actual" not in row and "actual_path" not in row:
            raise ValueError(f"{key}: missing actual value or artifact reference")
        if status in ("passed", "failed"):
            if row.get("exit_code") != 0:
                raise ValueError(f"{key}: behavioral judgment without successful process exit")
            # Only evaluate the comparators whose semantics are explicit here.
            predicate = case.get("expected_predicate")
            if isinstance(predicate, dict) and "integer_in" in predicate:
                value = row.get("actual")
                accepted = type(value) is int and value in predicate["integer_in"]
                if accepted != (status == "passed"):
                    raise ValueError(f"{key}: case judgment conflicts with the frozen predicate")
        counts[status] += 1
        if status == "skipped" and (row["actual"] is not None or not row.get("reason")):
            raise ValueError(f"{key}: skipped case needs null actual and a reason")
        if result["execution_status"] in ("not_executed", "blocked", "compile_error") and status != "skipped":
            raise ValueError(f"{key}: case could not have executed")
    result["summary"] = counts
    result["artifact_sha256"] = {
        relative: hashlib.sha256(artifact(relative).read_bytes()).hexdigest()
        for relative in dict.fromkeys([suite_path, *result["artifact_paths"]])
    }
    dest = artifact(destination)
    with NamedTemporaryFile(dir=dest.parent, mode="w", encoding="utf-8") as tmp:
        json.dump(result, tmp, indent=2, ensure_ascii=False)
        tmp.write("\n")
        tmp.flush()
        os.fsync(tmp.fileno())
        os.link(tmp.name, dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", help="project-relative test-cases.json")
    parser.add_argument("draft", type=Path)
    parser.add_argument("destination", help="new project-relative results.json")
    args = parser.parse_args()
    publish(Path.cwd(), args.suite, args.draft, args.destination)

