"""Reconcile the synthetic DSA runs and exercise immutable publication in a temporary root."""

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
DSA = ROOT / "verification/dsa"
BASE = Path("verification/fixtures/max-index")
SCRIPTS = ROOT / "skills/interview-coach/scripts"


def read(path):
    return json.loads(path.read_text())


def check():
    text = (DSA / "run.txt").read_text().split("Observed combined")[1]
    runs = re.findall(r"\n([^\n]+?) \| (\d+) \| (\S+)\n\s*(\d+)", text)
    assert len(runs) == 4
    for args, rc, actual, err in runs:
        assert (rc, err) == ("0", "0")
        method, *values = args.split()
        if method == "palindrome":
            s = values[0]
            valid = [s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                     if s[i:j] == s[i:j][::-1]]
            assert actual in valid and (len(actual) == max(map(len, valid))) == (s == "bb")
        else:
            target, *a = map(int, values)
            pairs = {(i, j) for i in range(len(a)) for j in range(i + 1, len(a))
                     if a[i] + a[j] == target}
            assert (not pairs) if actual == "none" else tuple(map(int, actual.split(","))) in pairs

    original = read(ROOT / BASE / "candidate/results.json")
    for path, digest in original["artifact_sha256"].items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
    assert original["cases"][-1]["expected_predicate"]["integer_in"] == [0, 2]
    fixes = (DSA / "correction-run.txt").read_text().split("Observed:")[1]
    assert "invalid compile exit 1" in fixes and "corrected case exit 0 stdout 1" in fixes
    assert original["cases"][1]["actual"] == 0

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copytree(ROOT / BASE, root / BASE)
        attempts = root / "attempts"
        def reserve():
            return Path(subprocess.check_output([sys.executable, SCRIPTS / "new_attempt.py", attempts], text=True).strip())
        first = reserve()
        first_text = "Scan the array and keep the largest value seen."
        (first / "reasoning.md").write_text(first_text)
        draft = {"status": "draft", "time": None, "space": None, "feedback": None}
        (first / "metadata.json").write_text(json.dumps(draft))
        assert read(first / "metadata.json")["feedback"] is None
        revision = reserve()
        (revision / "metadata.json").write_text(json.dumps({"previous_attempt_id": first.name,
            "assistance": "hint", "exposure": "seen", "hints": ["Which input value does the initial baseline represent?"]}))
        assert read(revision / "metadata.json")["previous_attempt_id"] == first.name
        assert (first / "reasoning.md").read_text() == first_text

        suite1 = BASE / "tests/v001/test-cases.json"
        suite2 = BASE / "tests/v002/test-cases.json"
        suite = read(root / suite1)
        suite["suite_id"] = "v002"
        suite["cases"] = suite["cases"][:2]
        (root / suite2).parent.mkdir()
        (root / suite2).write_text(json.dumps(suite))
        assert len(read(root / suite1)["cases"]) == 4
        result = dict(original, execution_status="compile_error", suite_id="v002",
                      compile={"exit_code": 1, "stderr": fixes.split("corrected case")[0]},
                      artifact_paths=["Incomplete.java", "correction-run.txt"],
                      commands=["see correction-run.txt"], failure_attribution="agent_translation",
                      cases=[dict(c, status="skipped", reason="compilation failed", actual=None,
                                  stdout=None, stderr=None, exit_code=None) for c in suite["cases"]])
        shutil.copy(DSA / "compile-error/Incomplete.java", root)
        shutil.copy(DSA / "correction-run.txt", root)
        temp = root / "draft.json"
        temp.write_text(json.dumps(result))
        dest = "compile-results.json"
        subprocess.run([sys.executable, SCRIPTS / "save_results.py", suite2, temp, dest], cwd=root, check=True)
        assert read(root / dest)["summary"] == dict(passed=0, failed=0, skipped=2, error=0, timeout=0)
        assert read(root / BASE / "candidate/results.json") == original
    print("DSA fixture reconciliation passed")


if __name__ == "__main__":
    check()

