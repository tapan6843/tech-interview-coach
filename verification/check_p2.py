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
from new_attempt import reserve
from progress import build
from reuse_results import digest, reuse


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value))


class RevisionExamples(unittest.TestCase):
    def test_tables_match_recorded_evidence(self):
        guide = (SCRIPTS.parent / "references/revision.md").read_text()
        examples = guide.split("**Revision · ")[1:]
        self.assertEqual(len(examples), 2)
        fixtures = ROOT / "verification"
        for response, source in zip(examples, (fixtures / "fixtures/max-index/candidate", fixtures / "lld/flawed")):
            with self.subTest(source=source.name):
                lines = [s for s in response.split("\n## ", 1)[0].splitlines() if s]
                self.assertEqual(lines[-1], "**Evidence saved ✓**")
                rows = [[v.strip() for v in line.strip("|").split("|")] for line in lines if line.startswith("|")][2:]
                self.assertTrue(all(len(row) == 4 and all(row) for row in rows))
                table = {row[0]: row[1:] for row in rows}
                self.assertEqual(len(table), 8)
                cases = read(source / "results.json")["cases"]
                passed = sum(c["status"] == "passed" for c in cases)
                failed = sum(c["status"] == "failed" for c in cases)
                self.assertEqual(table.get("Test cases", table.get("Behavioral scenarios")),
                                 [f"{passed}/{len(cases)} passed", "❌ Failed", f"{failed} failed"])
                costs = read(source / "complexity.json")
                if "judgment" in costs:
                    self.assertEqual([table[k][0] for k in ("Time complexity", "Space complexity")],
                                     [costs["user_assessment"][k] for k in ("time", "space")])
                    judgments = [costs["judgment"]]
                    cost_keys = ("Time complexity", "Space complexity", "Time justification", "Space justification")
                else:
                    judgments = [op["judgment"] for op in costs["operations"]]
                    cost_keys = ("Operation complexity", "Justifications")
                    for op in costs["operations"]:
                        self.assertIn(op["operation"], table["Operation complexity"][0].lower())
                for judgment in judgments:
                    for key in ("time_accuracy", "space_accuracy", "time_justification", "space_justification"):
                        self.assertEqual(judgment[key], "correct")
                self.assertTrue(all(table[key][1] == "✅ Correct" for key in cost_keys))


class Practice(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.problem = self.root / "history/dsa/example"

    def submit(self, gaps=(), resolved=(), *, mode="practice", pattern="Hash set", missing=False):
        """An isolated, synthetic agent assessment. CLI hint requests use fresh processes."""
        events = ledger(self.problem)["hints"]
        folder = reserve(self.problem / "attempts")
        n = int(folder.name)
        problem = self.problem.name
        reason = folder / "reasoning.md"
        reason.write_text(f"I use a {pattern} to find the missing integer." if pattern else "Check membership.")
        refs = [str(reason.relative_to(self.root))]
        coaching = dict(mode=mode, clarification_rounds=0, verdict="needs_work" if gaps else "success",
                        gaps=[dict(skill_id=g, detail="Synthetic gap", evidence_refs=refs) for g in gaps],
                        resolved_skills=list(resolved),
                        pattern=dict(wording=pattern, ids=["hash_lookup"] if pattern else [],
                                     recognition="correct" if pattern else "not_provided", applicability="correct"))
        meta = dict(schema_version=1, attempt_id=f"{problem}-{n}", round="dsa", problem_id=problem,
                    created_at=f"2026-12-{n:02d}T10:00:00-08:00", exposure="unseen" if n==1 else "seen",
                    hints=events, assistance="hint" if events else "none", status="evaluated",
                    previous_attempt_id=f"{problem}-{n-1}" if n>1 else None, source_paths=[], coaching=coaching)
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

    def test_mode_switch_preserves_budget_and_grades(self):
        default = read(SCRIPTS.parent / "assets/metadata.json")["coaching"]["mode"]
        self.assertEqual(default, "practice")
        first = self.submit(["initialization"], mode=default)
        self.assertEqual(self.request(first, 1).returncode, 0)
        prior = ledger(self.problem)
        revision = self.submit(["initialization"], mode="revision")
        for requested in (False, True):
            denied = self.request(revision, 2, requested)
            self.assertNotEqual(denied.returncode, 0)
            self.assertIn("practice submission", denied.stderr)
        exposed = subprocess.run([sys.executable, SCRIPTS / "hints.py", revision, "--solution-exposed"],
                                 capture_output=True)
        self.assertNotEqual(exposed.returncode, 0)
        self.assertEqual(ledger(self.problem), prior)
        self.assertEqual(self.metrics()["unresolved"], {"initialization": 1})
        retry = self.submit(["initialization"])
        self.assertEqual(self.request(retry, 2).returncode, 0)
        self.submit(resolved=["initialization"], mode="revision")
        c = self.metrics()
        self.assertEqual(c["grades"]["practice"]["rate"], 0)
        self.assertEqual(c["grades"]["revision"]["rate"], 0.5)
        self.assertEqual(c["grades"]["overall"], dict(numerator=1, denominator=4, rate=0.25, excluded=0))
        self.assertEqual(c["solved_by_hints"], [0, 0, 1, 0])
        self.assertEqual(c["unresolved"], {})
        self.assertEqual(ledger(self.problem)["remaining"], 1)

    def test_revision_first_is_graded_separately_from_independence(self):
        self.submit(mode="revision")
        summary = build(self.root)["overall"]
        c = summary["coaching"]
        self.assertEqual(c["grades"]["overall"]["rate"], 1)
        self.assertIsNone(c["grades"]["practice"]["rate"])
        self.assertIsNone(summary["first_independent_correctness"]["rate"])
        self.assertIsNone(c["unseen_reassessment"]["rate"])
        self.assertEqual(c["solved_by_hints"], [0, 0, 0, 0])
        self.assertEqual(c["revision_without_hints"], 1)
        self.assertEqual(ledger(self.problem)["used"], 0)

    def test_revision_retries_and_new_question(self):
        first_problem = self.problem
        saved = {}
        previous = None
        for _ in range(3):
            folder = self.submit(["complexity_analysis"], mode="revision", missing=True)
            meta = read(folder / "metadata.json")
            self.assertEqual(meta["previous_attempt_id"], previous)
            previous = meta["attempt_id"]
            saved.update({p: digest(p) for p in folder.iterdir()})
            self.assertNotEqual(self.request(folder, 1).returncode, 0)
        self.problem = first_problem.with_name("next-question")
        fresh = self.submit(mode="revision")
        self.assertIsNone(read(fresh / "metadata.json")["previous_attempt_id"])
        self.assertEqual(fresh.name, "001")
        self.assertEqual({p: digest(p) for p in saved}, saved)
        self.assertEqual([ledger(p)["used"] for p in (first_problem, self.problem)], [0, 0])
        c = self.metrics()
        self.assertEqual(c["questions"], 2)
        self.assertEqual(c["omissions"]["space_justification"]["numerator"], 3)
        self.assertEqual(c["grades"]["revision"], dict(numerator=1, denominator=4, rate=0.25, excluded=0))
        self.assertEqual(c["grades"]["overall"], c["grades"]["revision"])

    def test_revision_distinguishes_partial_incorrect_and_blocked(self):
        for status in ("partially_correct", "incorrect"):
            folder = self.submit(["pattern_applicability"], mode="revision")
            meta = read(folder / "metadata.json")
            meta["coaching"]["pattern"]["applicability"] = status
            write(folder / "metadata.json", meta)
        folder = self.submit(mode="revision")
        meta = read(folder / "metadata.json")
        meta["coaching"]["verdict"] = "inconclusive"
        meta["coaching"]["pattern"]["applicability"] = "not_assessable"
        write(folder / "metadata.json", meta)
        write(folder / "results.json", dict(schema_version=1, execution_status="blocked",
              cases=[dict(test_id="T1", status="skipped", tags=["standard"])]))
        rows, excluded = discover(self.root)
        self.assertEqual(excluded, [])
        self.assertEqual([r["meta"]["coaching"]["pattern"]["applicability"] for r in rows],
                         ["partially_correct", "incorrect", "not_assessable"])
        c = self.metrics()
        self.assertEqual(c["grades"]["revision"], dict(numerator=0, denominator=2, rate=0, excluded=1))
        self.assertEqual(c["recognition"]["numerator"], 3)
        self.assertEqual(ledger(self.problem)["used"], 0)

    def test_grade_exclusions_and_corrections(self):
        self.submit(mode="reassessment")
        legacy = self.submit() / "metadata.json"
        meta = read(legacy)
        del meta["coaching"]
        write(legacy, meta)
        uncertain = self.submit(mode="revision") / "metadata.json"
        meta = read(uncertain)
        meta["coaching"]["verdict"] = "inconclusive"
        write(uncertain, meta)
        blocked = self.submit(["initialization"]) / "results.json"
        write(blocked, dict(schema_version=1, execution_status="blocked", cases=[]))
        self.assertIsNone(self.metrics()["grades"]["overall"]["rate"])
        original = self.submit(["initialization"], mode="revision")
        fixed = self.submit() / "metadata.json"
        meta = read(fixed)
        meta["supersedes"] = read(original / "metadata.json")["attempt_id"]
        write(fixed, meta)
        report = build(self.root)
        self.assertEqual([e["reason"] for e in report["exclusions"]], ["superseded"])
        c = report["overall"]["coaching"]
        self.assertEqual(c["unseen_reassessment"]["rate"], 1)
        self.assertEqual(c["grades"]["overall"], dict(numerator=1, denominator=1, rate=1, excluded=2))
        self.assertIsNone(c["grades"]["practice"]["rate"])
        self.assertEqual(c["grades"]["revision"]["rate"], 1)

    def test_design_only_revision(self):
        folder = self.submit(mode="revision")
        path = folder / "metadata.json"
        meta = read(path)
        meta["round"] = "lld"
        meta["coaching"]["pattern"] = None
        write(path, meta)
        write(folder / "results.json", dict(schema_version=1, execution_status="not_executed",
                                            reason="Design only", cases=[]))
        write(folder / "complexity.json", dict(schema_version=1, operations=[]))
        self.problem.parent.rename(self.root / "history/lld")
        c = self.metrics()
        self.assertEqual(c["grades"]["revision"]["rate"], 1)
        self.assertIsNone(c["recognition"]["rate"])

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
                     attempt_id=read(first / "metadata.json")["attempt_id"], level=1, content="Legacy prompt")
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
        for technique in ("hash_lookup", "cyclic_placement"):
            self.problem = self.root / "history/dsa" / technique
            folder = self.submit(pattern=technique)
            meta = read(folder / "metadata.json")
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
