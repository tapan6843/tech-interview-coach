"""Exercise the coaching protocol in disposable histories. No model or learner data needed."""

import json
import shutil
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/interview-coach/scripts"
sys.path.insert(0, str(SCRIPTS))

from hints import ledger
from history_records import discover
from progress import build
from reuse_results import digest, reuse


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value))


class Practice(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.problem = self.root / "history/dsa/example"

    def submit(self, gaps=(), resolved=(), *, mode="practice", pattern="Hash set", missing=False):
        """An isolated, synthetic agent assessment. CLI hint requests use fresh processes."""
        events = ledger(self.problem)["hints"]
        parent = self.problem / "attempts"
        n = len(list(parent.glob("*"))) + 1
        folder = parent / f"{n:03d}"
        folder.mkdir(parents=True)
        reason = folder / "reasoning.md"
        reason.write_text(f"I use a {pattern} to find the missing integer." if pattern else "Check membership.")
        refs = [str(reason.relative_to(self.root))]
        coaching = dict(mode=mode, clarification_rounds=0, verdict="needs_work" if gaps else "success",
                        gaps=[dict(skill_id=g, detail="Synthetic gap", evidence_refs=refs) for g in gaps],
                        resolved_skills=list(resolved),
                        pattern=dict(wording=pattern, ids=["hash_lookup"] if pattern else [],
                                     recognition="correct" if pattern else "not_provided", applicability="correct"))
        meta = dict(schema_version=1, attempt_id=f"a{n}", round="dsa", problem_id="example",
                    created_at=f"2026-12-{n:02d}T10:00:00-08:00", exposure="unseen" if n==1 else "seen",
                    hints=events, assistance="hint" if events else "none", status="evaluated",
                    previous_attempt_id=f"a{n-1}" if n>1 else None, source_paths=[], coaching=coaching)
        write(folder / "metadata.json", meta)
        write(folder / "results.json", dict(schema_version=1, execution_status="completed",
              cases=[dict(test_id="T1", status="passed", tags=["standard"])]))
        write(folder / "complexity.json", dict(schema_version=1, judgment=dict(
            time_accuracy="correct", space_accuracy="correct", time_justification="correct",
            space_justification="not_provided" if missing else "correct")))
        write(folder / "observations.json", dict(schema_version=1, observations=[
            dict(skill_id=g, polarity="strength", attribution="user_logic", evidence_refs=refs)
            for g in resolved]))
        return folder

    def request(self, folder, level, requested=False):
        cmd = [sys.executable, SCRIPTS / "hints.py", folder, "--issue", str(level),
               "--target", "initialization", "--content", f"Directional prompt {level}"]
        if requested:
            cmd.append("--requested")
        return subprocess.run(cmd, capture_output=True, text=True)

    def metrics(self):
        report = build(self.root)
        self.assertEqual(report["exclusions"], [])
        return report["overall"]["coaching"]

    def test_omission_and_explicit_wording(self):
        self.submit(["pattern_recognition", "complexity_analysis"], pattern=None, missing=True)
        self.submit(resolved=["pattern_recognition", "complexity_analysis"])
        c = self.metrics()
        self.assertEqual(c["recognition"]["denominator"], 1)
        self.assertEqual(c["applicability"]["numerator"], 2)
        self.assertEqual(c["omissions"]["pattern"]["numerator"], 1)
        self.assertEqual(c["omissions"]["space_justification"]["numerator"], 1)
        self.assertEqual(c["unresolved"], {})

    def test_independent(self):
        folder = self.submit()
        self.assertEqual(self.metrics()["solved_by_hints"], [1,0,0,0])
        self.assertNotEqual(self.request(folder, 1, True).returncode, 0)

    def test_hint_budget_and_resolution(self):
        first = self.submit(["initialization"])
        before = digest(first / "metadata.json")
        with ThreadPoolExecutor(4) as pool:
            responses = list(pool.map(lambda _: self.request(first, 1), range(4)))
        self.assertEqual(sum(r.returncode == 0 for r in responses), 1)
        self.assertNotEqual(self.request(first, 2).returncode, 0)
        self.assertEqual(self.request(first, 2, True).returncode, 0)
        second = self.submit(["initialization"])
        self.assertNotEqual(self.request(first, 3, True).returncode, 0)
        self.assertEqual(self.request(second, 3).returncode, 0)
        event = self.problem / "assistance/hint-3.json"
        snapshot = digest(event)
        self.assertEqual(read(event)["learning_opportunities"][0]["skill_id"], "initialization")
        self.assertEqual(self.metrics()["limit_reached"], 1)
        self.assertEqual(self.metrics()["unresolved"], {"initialization": 1})
        self.assertEqual(ledger(self.problem)["used"], 3)
        retry = self.submit(["initialization"])
        self.assertNotEqual(self.request(retry, 3, True).returncode, 0)
        self.assertNotEqual(self.request(retry, 4, True).returncode, 0)
        self.submit(resolved=["initialization"])
        c = self.metrics()
        self.assertEqual(c["solved_by_hints"], [0,0,0,1])
        self.assertEqual(c["improved_after_hint"]["numerator"], 1)
        self.assertEqual(c["unresolved"], {})
        self.assertEqual(c["limit_reached"], 1)
        self.assertEqual(before, digest(first / "metadata.json"))
        self.assertEqual(snapshot, digest(event))
        self.assertEqual(build(self.root)["overall"]["first_independent_correctness"]["denominator"], 1)

    def test_reassessment_and_infrastructure(self):
        folder = self.submit(["initialization"], mode="reassessment")
        self.assertNotEqual(self.request(folder, 1, True).returncode, 0)
        folder = self.submit(["initialization"])
        for attr in ("agent_translation", "infrastructure", "test_oracle", "uncertain"):
            write(folder / "results.json", dict(execution_status="compile_error", failure_attribution=attr))
            self.assertNotEqual(self.request(folder, 1).returncode, 0)
        self.assertEqual(ledger(self.problem)["used"], 0)

    def test_legacy_dedup_and_exposure(self):
        first = self.submit(["initialization"])
        assist = self.problem / "assistance"
        assist.mkdir()
        event = dict(type="hint", timestamp="2026-12-01T11:00:00-08:00",
                     attempt_id="a1", level=1, content="Legacy prompt")
        write(assist / "legacy.json", event)
        second = self.submit(["initialization"])
        self.assertEqual(ledger(self.problem)["used"], 1)
        subprocess.run([sys.executable, SCRIPTS / "hints.py", second, "--solution-exposed"],
                       check=True, capture_output=True)
        self.assertNotEqual(self.request(second, 2, True).returncode, 0)
        self.assertEqual(self.metrics()["solution_exposed"], 1)
        self.assertEqual(read(first / "metadata.json")["hints"], [])

    def test_fresh_revision_scores_and_alternative_patterns(self):
        # Both valid lookup and placement solutions get recognition credit.
        for index, technique in enumerate(("hash_lookup", "cyclic_placement")):
            self.problem = self.root / "history/dsa" / technique
            folder = self.submit(pattern=technique)
            meta = read(folder / "metadata.json")
            meta.update(problem_id=technique, attempt_id=f"alternative-{index}")
            meta["coaching"]["pattern"]["ids"] = [technique]
            write(folder / "metadata.json", meta)
        self.assertEqual(self.metrics()["recognition"]["numerator"], 2)

    def test_ledger_damage_preserves_other_metrics(self):
        self.submit(["initialization"])
        assist = self.problem / "assistance"
        assist.mkdir()
        (assist / "hint-1.json").write_text("{")
        progress = build(self.root)
        self.assertEqual(progress["coaching_unavailable"], ["history/dsa/example"])
        self.assertEqual(progress["overall"]["coaching"]["covered_attempts"], 0)
        self.assertEqual(progress["assessed_attempts"], 1)

    def test_incomplete_metadata_does_not_reset_budget(self):
        first = self.submit(["initialization"])
        self.assertEqual(self.request(first, 1).returncode, 0)
        path = first.parent / "002"
        path.mkdir()
        (path / "metadata.json").write_text("{")
        self.assertNotEqual(self.request(first, 2, True).returncode, 0)
        self.assertEqual(len(list((self.problem / "assistance").glob("*.json"))), 1)

    def test_invalid_opportunity(self):
        path = self.submit(["initialization"]) / "metadata.json"
        meta = read(path)
        meta["coaching"]["gaps"][0]["evidence_refs"] = ["missing.md"]
        write(path, meta)
        self.assertEqual(len(discover(self.root)[1]), 1)

    def test_reuse(self):
        source = ROOT / "verification/fixtures/max-index"
        prior = self.problem / "attempts/001"
        revision = prior.with_name("002")
        shutil.copytree(source / "candidate", prior)
        suite = self.problem / "tests/v001"
        shutil.copytree(source / "tests/v001", suite)
        revision.mkdir()
        shutil.copy(prior / "Solution.java", revision)
        old = read(prior / "metadata.json")
        def relative(path):
            return str(path.relative_to(self.root))
        old["source_paths"] = [relative(prior / "Solution.java")]
        write(prior / "metadata.json", old)
        write(revision / "metadata.json", dict(old, attempt_id="revision", status="draft",
              source_paths=[relative(revision / "Solution.java")], previous_attempt_id=old["attempt_id"]))
        result = read(prior / "results.json")
        files = [prior / "Solution.java", *suite.glob("*")]
        result["artifact_sha256"] = {relative(f): digest(f) for f in files}
        write(prior / "results.json", result)
        start = perf_counter()
        reuse(self.root, prior, revision)
        print(f"Verified reuse helper only: {1000*(perf_counter()-start):.2f} ms")
        self.assertEqual(read(revision / "results.json")["cases"], result["cases"])
        for file in [revision / "Solution.java", suite / "TestRunner.java", suite / "test-cases.json"]:
            original = file.read_bytes()
            file.write_text("changed")
            with self.assertRaises(ValueError):
                reuse(self.root, prior, revision)
            file.write_bytes(original)


if __name__ == "__main__":
    unittest.main()
