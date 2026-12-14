"""Reuse a verified run for a linked analysis-only revision, without executing Java."""

import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from save_results import publish


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reuse(root, earlier, revision):
    earlier = earlier.resolve()
    revision = revision.resolve()
    if earlier.parent != revision.parent or not earlier.is_relative_to(root) or earlier == revision:
        raise ValueError("Expected different attempts on one problem")
    prior = json.loads((earlier / "metadata.json").read_text())
    current = json.loads((revision / "metadata.json").read_text())
    result_path = earlier / "results.json"
    results = json.loads(result_path.read_text())
    if prior["status"] != "evaluated" or current["status"] != "draft":
        raise ValueError("Expected an evaluated attempt and a new draft")
    if current["previous_attempt_id"] != prior["attempt_id"] or results["attempt_id"] != prior["attempt_id"]:
        raise ValueError("Broken revision link")
    version_keys = ("problem_id", "round", "problem_version", "test_suite_version", "reference_version")
    if any(not prior[k] or prior[k] != current[k] for k in version_keys):
        raise ValueError("Problem, suite or reference changed")
    if results["execution_status"] != "completed" or not results["cases"] or any(
            c["status"] not in ("passed", "failed") for c in results["cases"]):
        raise ValueError("Only fully executed behavioral runs can be reused")
    if any(c.get("attribution", results.get("failure_attribution")) not in (None, "user_logic")
           for c in results["cases"]):
        raise ValueError("Uncertain run attribution")
    suite = earlier.parent.parent / "tests" / current["test_suite_version"]
    suite_file = str((suite / "test-cases.json").relative_to(root))
    hashes = results["artifact_sha256"]
    harnesses = list(suite.rglob("*.java"))
    if not suite.resolve().is_relative_to(earlier.parent.parent):
        raise ValueError("Invalid suite path")
    frozen_files = [p for p in suite.rglob("*") if p.is_file() and not p.name.startswith(".")]
    if not harnesses or any(str(p.relative_to(root)) not in hashes for p in frozen_files) or suite_file not in hashes:
        raise ValueError("Incomplete frozen suite or harness")
    for name, expected in hashes.items():
        path = (root / name).resolve()
        if not path.is_relative_to(root) or digest(path) != expected:
            raise ValueError(f"Changed replay artifact: {name}")
    if not prior["source_paths"] or len(prior["source_paths"]) != len(current["source_paths"]):
        raise ValueError("Candidate source set changed")
    for old, new in zip(prior["source_paths"], current["source_paths"]):
        before = (root / old).resolve().relative_to(earlier)
        after = (root / new).resolve().relative_to(revision)
        if before != after or hashes.get(old) != digest(root / new):
            raise ValueError("Candidate source changed")
    results.update(attempt_id=current["attempt_id"], reused_from=prior["attempt_id"],
                   execution_reused=True, artifact_paths=list(dict.fromkeys(
                       [*hashes, *current["source_paths"], str(result_path.relative_to(root))])))
    with TemporaryDirectory() as scratch:
        draft = Path(scratch) / "draft.json"
        draft.write_text(json.dumps(results))
        publish(root, suite_file, draft, str((revision / "results.json").relative_to(root)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("earlier", type=Path)
    parser.add_argument("revision", type=Path)
    args = parser.parse_args()
    reuse(Path.cwd(), args.earlier, args.revision)
