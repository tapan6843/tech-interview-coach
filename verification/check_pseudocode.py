"""Verify P4 language-agnostic pseudocode support (A28-A30) in disposable workspaces."""

import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/interview-coach/scripts"
sys.path.insert(0, str(SCRIPTS))

from history_records import discover
from new_attempt import reserve
from progress import build
from reuse_results import reuse
from save_results import publish


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def format_revision_cell(text):
    collapsed = " ".join(line.strip() for line in text.splitlines() if line.strip())
    return collapsed.replace("|", r"\|")


def split_markdown_row(line):
    inner = line.strip()
    assert inner.startswith("|") and inner.endswith("|")
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", inner[1:-1])]


def find_jdk_bins():
    candidates = []
    if shutil.which("javac") and shutil.which("java"):
        candidates.append((shutil.which("javac"), shutil.which("java")))
    for home in sorted(Path("/Library/Java/JavaVirtualMachines").glob("*/Contents/Home/bin"), reverse=True):
        javac, java = home / "javac", home / "java"
        if javac.is_file() and java.is_file():
            candidates.append((str(javac), str(java)))
    for javac, java in candidates:
        probe = subprocess.run([javac, "-version"], capture_output=True, text=True)
        if probe.returncode == 0:
            return javac, java
    raise RuntimeError("No working JDK found for pseudocode execution tests")


class SkillAndDocLinks(unittest.TestCase):
    def test_pseudocode_docs_and_relative_links(self):
        skill_root = ROOT / "skills/interview-coach"
        pseudocode_ref = skill_root / "references/pseudocode.md"
        ldr = ROOT / "documents/ldr/0001-pseudocode-approach-support.md"
        self.assertTrue(pseudocode_ref.is_file())
        self.assertTrue(ldr.is_file())

        skill_text = (skill_root / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: interview-coach", skill_text)
        self.assertIn("references/pseudocode.md", skill_text)
        self.assertIn("pseudocode.md", (skill_root / "references/submission.md").read_text(encoding="utf-8"))
        self.assertIn("pseudocode.md", (skill_root / "references/lld.md").read_text(encoding="utf-8"))
        self.assertIn("0001-pseudocode-approach-support.md",
                      (ROOT / "documents/04-coaching-workflows.md").read_text(encoding="utf-8"))

        symlink = ROOT / ".agents/skills/interview-coach"
        self.assertEqual(symlink.resolve(), skill_root.resolve())

        md_files = [
            ROOT / "README.md",
            *sorted(skill_root.rglob("*.md")),
            *sorted((ROOT / "documents").rglob("*.md")),
        ]
        link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
        for md in md_files:
            content = md.read_text(encoding="utf-8")
            for target in link_pattern.findall(content):
                if target.startswith(("http://", "https://", "#")):
                    continue
                rel = target.split("#", 1)[0]
                if not rel:
                    continue
                resolved = (md.parent / rel).resolve()
                self.assertTrue(resolved.exists(), f"Broken link {target} in {md.relative_to(ROOT)}")


class PseudocodeAcceptance(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()

    def test_a28_dsa_pseudocode_verbatim_execution_reuse_and_table(self):
        problem = self.root / "history/dsa/max-index"
        suite_src = ROOT / "verification/fixtures/max-index/tests/v001"
        suite_dir = problem / "tests/v001"
        shutil.copytree(suite_src, suite_dir)
        suite_rel = str((suite_dir / "test-cases.json").relative_to(self.root))

        attempt1 = reserve(problem / "attempts")
        pseudocode_submission = (
            "## Learner submission\n"
            "Type: DSA\n"
            "Question: Return any index of the maximum value in a nonempty int array.\n"
            "Approach:\n"
            "```pseudo\n"
            "// linear scan\n"
            "def max_index(a):\n"
            "    if a == null || len(a) == 0: return -1\n"
            "    best_val = 0\n"
            "    best_idx = 0\n"
            "    for i in range(len(a)):\n"
            "        if a[i] > best_val:\n"
            "            best_val = a[i]\n"
            "            best_idx = i\n"
            "    return best_idx\n"
            "```\n"
            "TC: O(n) — single pass over all n elements.\n"
            "SC: O(1) — constant number of local integers.\n"
            "\n"
            "## Coach capture\n"
            "2026-12-19T19:00:00-08:00 · Harmless shorthand normalized: def/range/len/untyped locals; "
            "zero sentinel preserved faithfully.\n"
        )
        reason_path = attempt1 / "reasoning.md"
        reason_path.write_text(pseudocode_submission, encoding="utf-8")
        self.assertEqual(reason_path.read_text(encoding="utf-8"), pseudocode_submission)
        self.assertIn("    if a == null || len(a) == 0: return -1", reason_path.read_text(encoding="utf-8"))

        # Faithful translation preserving best_val = 0 bug and ignoring pseudocode syntax shorthand.
        solution_path = attempt1 / "Solution.java"
        solution_path.write_text(
            "class Solution {\n"
            "    static int maxIndex(int[] a) {\n"
            "        if (a == null || a.length == 0) return -1;\n"
            "        int bestVal = 0;\n"
            "        int bestIdx = 0;\n"
            "        for (int i = 0; i < a.length; i++) {\n"
            "            if (a[i] > bestVal) {\n"
            "                bestVal = a[i];\n"
            "                bestIdx = i;\n"
            "            }\n"
            "        }\n"
            "        return bestIdx;\n"
            "    }\n"
            "}\n",
            encoding="utf-8",
        )

        # Real compilation and execution against the frozen test suite in a disposable build directory.
        javac, java = find_jdk_bins()
        build_dir = self.root / "workspace_run"
        build_dir.mkdir()
        compile_cmd = [javac, "-d", str(build_dir), str(solution_path), str(suite_dir / "TestRunner.java")]
        comp = subprocess.run(compile_cmd, capture_output=True, text=True, timeout=15)
        self.assertEqual(comp.returncode, 0, comp.stderr)

        suite = read_json(suite_dir / "test-cases.json")
        executed_cases = []
        for case in suite["cases"]:
            args = [str(x) for x in case["input"]]
            run = subprocess.run(
                [java, "-Xmx32m", "-cp", str(build_dir), "TestRunner", *args],
                capture_output=True, text=True, timeout=5,
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            actual = int(run.stdout.strip())
            if "expected" in case:
                passed = actual == case["expected"]
            else:
                passed = actual in case["expected_predicate"]["integer_in"]
            row = dict(case)
            row.update(actual=actual, status="passed" if passed else "failed",
                       exit_code=run.returncode, stdout=run.stdout, stderr=run.stderr, duration_ms=None)
            executed_cases.append(row)

        sol_rel = str(solution_path.relative_to(self.root))
        reason_rel = str(reason_path.relative_to(self.root))
        results_rel = str((attempt1 / "results.json").relative_to(self.root))
        suite_files = sorted(str(p.relative_to(self.root))
                             for p in suite_dir.rglob("*") if p.is_file() and not p.name.startswith("."))
        draft = self.root / "draft-results.json"
        write_json(draft, {
            "schema_version": 1,
            "attempt_id": "dsa-max-index-001",
            "suite_id": "v001",
            "execution_status": "completed",
            "commands": ["javac Solution.java TestRunner.java", "java -Xmx32m TestRunner <args>"],
            "environment": {"java_version": "local-jdk", "timeout_ms": 5000},
            "artifact_paths": [sol_rel, *suite_files],
            "cases": executed_cases,
            "failure_attribution": "user_logic",
            "limitations": [],
        })
        publish(self.root, suite_rel, draft, results_rel)
        published = read_json(attempt1 / "results.json")
        self.assertEqual(published["summary"], {"passed": 3, "failed": 1, "skipped": 0, "error": 0, "timeout": 0})
        self.assertEqual(published["cases"][1]["status"], "failed")
        self.assertEqual(published["cases"][1]["actual"], 0)

        write_json(attempt1 / "complexity.json", {
            "schema_version": 1,
            "attempt_id": "dsa-max-index-001",
            "user_assessment": {"time": "O(n)", "space": "O(1)",
                                "justification": "Single pass over all n elements; constant local integers."},
            "judgment": {"time_accuracy": "correct", "space_accuracy": "correct",
                         "time_justification": "correct", "space_justification": "correct",
                         "constraint_feasibility": "unknown", "optimization_opportunity": "no"},
        })
        write_json(attempt1 / "observations.json", {
            "schema_version": 1,
            "attempt_id": "dsa-max-index-001",
            "observations": [
                {"observation_id": "O1", "skill_id": "initialization", "polarity": "weakness",
                 "attribution": "user_logic", "evidence_refs": [reason_rel, f"{results_rel}#T02", sol_rel]},
                {"observation_id": "O2", "skill_id": "operation_counting", "polarity": "strength",
                 "attribution": "user_complexity", "evidence_refs": [reason_rel, sol_rel]},
            ],
        })
        write_json(attempt1 / "metadata.json", {
            "schema_version": 1,
            "attempt_id": "dsa-max-index-001",
            "problem_id": "max-index",
            "round": "dsa",
            "created_at": "2026-12-19T19:00:00-08:00",
            "previous_attempt_id": None,
            "status": "evaluated",
            "agent": "Antigravity",
            "model": None,
            "problem_version": "v001",
            "reference_version": "v001",
            "test_suite_version": "v001",
            "source_paths": [sol_rel],
            "exposure": "unseen",
            "hints": [],
            "assistance": "none",
            "self_correction": None,
            "confirmed_assumptions": ["Normalized Python-like def/range/len syntax to Java int[] method"],
            "translation_status": "faithful",
            "supersedes": None,
            "coaching": {
                "mode": "revision",
                "verdict": "needs_work",
                "clarification_rounds": 0,
                "evaluation_ms": None,
                "pattern": {"wording": "linear scan", "ids": ["linear_scan"],
                            "recognition": "correct", "applicability": "correct"},
                "gaps": [{"skill_id": "initialization",
                          "detail": "best_val initialized to 0 fails on all-negative inputs.",
                          "evidence_refs": [reason_rel, f"{results_rel}#T02"]}],
                "resolved_skills": [],
            },
        })

        rows, excluded = discover(self.root)
        self.assertEqual(excluded, [])
        self.assertEqual(len(rows), 1)
        summary = build(self.root)["overall"]
        self.assertEqual(summary["coaching"]["grades"]["revision"],
                         {"numerator": 0, "denominator": 1, "rate": 0, "excluded": 0})
        self.assertEqual(summary["complexity"]["time_accuracy"]["rate"], 1)

        # Complexity-only revision reuses verified results cleanly on a pseudocode attempt.
        attempt2 = reserve(problem / "attempts")
        shutil.copy2(solution_path, attempt2 / "Solution.java")
        (attempt2 / "reasoning.md").write_text("Same pseudocode; clarifying worst-case Theta(n) time.", encoding="utf-8")
        meta2 = read_json(attempt1 / "metadata.json")
        meta2.update(attempt_id="dsa-max-index-002", previous_attempt_id="dsa-max-index-001",
                     created_at="2026-12-19T19:05:00-08:00", status="draft",
                     source_paths=[str((attempt2 / "Solution.java").relative_to(self.root))])
        write_json(attempt2 / "metadata.json", meta2)
        reuse(self.root, attempt1, attempt2)
        self.assertTrue(read_json(attempt2 / "results.json")["execution_reused"])
        self.assertEqual(read_json(attempt2 / "results.json")["summary"]["passed"], 3)

        # Revision table pipe escaping keeps exactly 4 columns even when pseudocode contains || and newlines.
        snippet = "if a == null || len(a) == 0: return -1\nbest_val = 0; scan a[i] > best_val"
        table_row = f"| Approach | {format_revision_cell(snippet)} | ❌ Incorrect | Fails on negative inputs |"
        cells = split_markdown_row(table_row)
        self.assertEqual(len(cells), 4)
        self.assertIn(r"\|\|", cells[1])

    def test_a29_mixed_comment_credit_and_translation_correction(self):
        problem = self.root / "history/dsa/two-pointers-sum"
        first = reserve(problem / "attempts")
        reason1 = first / "reasoning.md"
        reason1.write_text(
            "Start from both ends and move inward.\n"
            "```pseudo\n"
            "// two pointers\n"
            "l, r = 0, len(a) - 1\n"
            "for step in range(n):\n"
            "    if l >= r: break\n"
            "    sub = a[l:r]  // slice copy inside loop\n"
            "```\n"
            "TC: O(n), SC: O(1)\n",
            encoding="utf-8",
        )
        r1_rel = str(reason1.relative_to(self.root))
        # First evaluation injects an agent_translation misread (range(n) translated as i <= n).
        write_json(first / "results.json", {
            "schema_version": 1, "attempt_id": "dsa-two-pointers-sum-001",
            "execution_status": "runtime_error", "failure_attribution": "agent_translation",
            "cases": [{"test_id": "T01", "tags": ["standard"], "status": "error", "attribution": "agent_translation"}],
        })
        write_json(first / "complexity.json", {
            "schema_version": 1, "attempt_id": "dsa-two-pointers-sum-001",
            "judgment": {"time_accuracy": "incorrect", "space_accuracy": "incorrect",
                         "time_justification": "not_provided", "space_justification": "not_provided",
                         "constraint_feasibility": "unknown", "optimization_opportunity": "yes"},
        })
        write_json(first / "observations.json", {
            "schema_version": 1, "attempt_id": "dsa-two-pointers-sum-001",
            "observations": [
                {"observation_id": "O1", "skill_id": "pointer_index_reasoning", "polarity": "weakness",
                 "attribution": "agent_translation", "evidence_refs": [r1_rel]},
            ],
        })
        write_json(first / "metadata.json", {
            "schema_version": 1, "attempt_id": "dsa-two-pointers-sum-001",
            "problem_id": "two-pointers-sum", "round": "dsa",
            "created_at": "2026-12-19T19:10:00-08:00", "previous_attempt_id": None,
            "status": "superseded", "source_paths": [], "exposure": "unseen",
            "hints": [], "assistance": "none", "self_correction": None, "supersedes": None,
            "coaching": {
                "mode": "practice", "verdict": "inconclusive", "clarification_rounds": 0,
                "evaluation_ms": None,
                "pattern": {"wording": "two pointers", "ids": ["two_pointers"],
                            "recognition": "correct", "applicability": "correct"},
                "gaps": [], "resolved_skills": [],
            },
        })

        # Corrected translation supersedes attempt 001 without penalizing learner for range(n) misread.
        fixed = reserve(problem / "attempts")
        reason2 = fixed / "reasoning.md"
        shutil.copy2(reason1, reason2)
        r2_rel = str(reason2.relative_to(self.root))
        write_json(fixed / "results.json", {
            "schema_version": 1, "attempt_id": "dsa-two-pointers-sum-001-fix",
            "execution_status": "completed", "failure_attribution": None,
            "cases": [{"test_id": "T01", "tags": ["standard"], "status": "passed"}],
        })
        write_json(fixed / "complexity.json", {
            "schema_version": 1, "attempt_id": "dsa-two-pointers-sum-001-fix",
            "judgment": {"time_accuracy": "incorrect", "space_accuracy": "incorrect",
                         "time_justification": "not_provided", "space_justification": "not_provided",
                         "constraint_feasibility": "unknown", "optimization_opportunity": "yes"},
        })
        write_json(fixed / "observations.json", {
            "schema_version": 1, "attempt_id": "dsa-two-pointers-sum-001-fix",
            "observations": [
                {"observation_id": "O2", "skill_id": "complexity_analysis", "polarity": "weakness",
                 "attribution": "user_complexity", "evidence_refs": [r2_rel]},
            ],
        })
        write_json(fixed / "metadata.json", {
            "schema_version": 1, "attempt_id": "dsa-two-pointers-sum-001-fix",
            "problem_id": "two-pointers-sum", "round": "dsa",
            "created_at": "2026-12-19T19:12:00-08:00", "previous_attempt_id": None,
            "status": "evaluated", "source_paths": [], "exposure": "unseen",
            "hints": [], "assistance": "none", "self_correction": None,
            "supersedes": "dsa-two-pointers-sum-001",
            "coaching": {
                "mode": "practice", "verdict": "needs_work", "clarification_rounds": 0,
                "evaluation_ms": None,
                "pattern": {"wording": "two pointers", "ids": ["two_pointers"],
                            "recognition": "correct", "applicability": "correct"},
                "gaps": [{"skill_id": "complexity_analysis",
                          "detail": "Slice copy a[l:r] inside loop makes time O(n^2) and auxiliary space O(n).",
                          "evidence_refs": [r2_rel]}],
                "resolved_skills": [],
            },
        })

        report = build(self.root)
        self.assertEqual([e["reason"] for e in report["exclusions"]], ["superseded"])
        overall = report["overall"]
        self.assertEqual(overall["attempts"], 1)
        self.assertEqual(overall["first_independent_correctness"]["rate"], 1)
        self.assertEqual(overall["coaching"]["recognition"]["numerator"], 1)
        self.assertEqual(overall["coaching"]["grades"]["practice"],
                         {"numerator": 0, "denominator": 1, "rate": 0, "excluded": 0})
        self.assertNotIn("pointer_index_reasoning", overall["skill_frequency"])
        self.assertEqual(overall["skill_frequency"]["complexity_analysis"]["numerator"], 1)

    def test_a30_lld_pseudocode_executable_and_design_only(self):
        # 1) Executable LLD pseudocode sketch compiled and run via multi-file Java under src/.
        exec_problem = self.root / "history/lld/reservation-pseudo"
        attempt1 = reserve(exec_problem / "attempts")
        reason1 = attempt1 / "reasoning.md"
        reason1.write_text(
            "Type: LLD\n"
            "Approach:\n"
            "```pseudo\n"
            "enum State { HELD, CONFIRMED, CANCELLED }\n"
            "class Reservation { state = HELD }\n"
            "class Service:\n"
            "    confirm(r):\n"
            "        if r.state == HELD || r.state == CANCELLED:\n"
            "            r.state = CONFIRMED\n"
            "            return true\n"
            "        return false\n"
            "    cancel(r):\n"
            "        if r.state != CANCELLED:\n"
            "            r.state = CANCELLED\n"
            "            return true\n"
            "        return false\n"
            "```\n"
            "TC/SC: O(1) time and space per operation (single enum field).\n",
            encoding="utf-8",
        )
        src_dir = attempt1 / "src"
        src_dir.mkdir()
        (src_dir / "Reservation.java").write_text(
            "enum State { HELD, CONFIRMED, CANCELLED }\n"
            "class Reservation { State state = State.HELD; }\n",
            encoding="utf-8",
        )
        (src_dir / "Service.java").write_text(
            "class Service {\n"
            "    boolean confirm(Reservation r) {\n"
            "        if (r.state == State.HELD || r.state == State.CANCELLED) {\n"
            "            r.state = State.CONFIRMED;\n"
            "            return true;\n"
            "        }\n"
            "        return false;\n"
            "    }\n"
            "    boolean cancel(Reservation r) {\n"
            "        if (r.state != State.CANCELLED) {\n"
            "            r.state = State.CANCELLED;\n"
            "            return true;\n"
            "        }\n"
            "        return false;\n"
            "    }\n"
            "}\n",
            encoding="utf-8",
        )
        harness_dir = exec_problem / "tests/v001"
        harness_dir.mkdir(parents=True)
        harness = harness_dir / "Harness.java"
        harness.write_text(
            "class Harness {\n"
            "    public static void main(String[] args) {\n"
            "        Reservation r = new Reservation();\n"
            "        Service s = new Service();\n"
            "        boolean c1 = s.cancel(r);\n"
            "        boolean c2 = s.confirm(r);\n"
            "        System.out.println(c1 + \",\" + c2 + \",\" + r.state);\n"
            "    }\n"
            "}\n",
            encoding="utf-8",
        )
        javac, java = find_jdk_bins()
        out_dir = self.root / "lld_build"
        out_dir.mkdir()
        comp = subprocess.run(
            [javac, "-d", str(out_dir), str(src_dir / "Reservation.java"),
             str(src_dir / "Service.java"), str(harness)],
            capture_output=True, text=True, timeout=15,
        )
        self.assertEqual(comp.returncode, 0, comp.stderr)
        run = subprocess.run([java, "-Xmx32m", "-cp", str(out_dir), "Harness"],
                             capture_output=True, text=True, timeout=5)
        self.assertEqual(run.returncode, 0, run.stderr)
        # Faithful pseudocode bug: cancel -> confirm revives the cancelled reservation.
        self.assertEqual(run.stdout.strip(), "true,true,CONFIRMED")

        r1_rel = str(reason1.relative_to(self.root))
        src_rels = [str((src_dir / f).relative_to(self.root)) for f in ("Reservation.java", "Service.java")]
        write_json(attempt1 / "results.json", {
            "schema_version": 1, "attempt_id": "lld-reservation-pseudo-001",
            "execution_status": "completed", "failure_attribution": "user_logic",
            "cases": [{"test_id": "S01", "tags": ["state_transition"], "status": "failed",
                       "expected": "true,false,CANCELLED", "actual": run.stdout.strip()}],
        })
        write_json(attempt1 / "complexity.json", {
            "schema_version": 1, "attempt_id": "lld-reservation-pseudo-001",
            "operations": [{"operation": "confirm", "judgment": {
                "time_accuracy": "correct", "space_accuracy": "correct",
                "time_justification": "correct", "space_justification": "correct",
                "constraint_feasibility": "unknown"}}],
        })
        write_json(attempt1 / "observations.json", {
            "schema_version": 1, "attempt_id": "lld-reservation-pseudo-001",
            "observations": [{"observation_id": "O1", "skill_id": "state_transition",
                              "polarity": "weakness", "attribution": "user_logic",
                              "evidence_refs": [r1_rel, src_rels[1]]}],
        })
        write_json(attempt1 / "metadata.json", {
            "schema_version": 1, "attempt_id": "lld-reservation-pseudo-001",
            "problem_id": "reservation-pseudo", "round": "lld",
            "created_at": "2026-12-19T19:20:00-08:00", "previous_attempt_id": None,
            "status": "evaluated", "source_paths": src_rels, "exposure": "unseen",
            "hints": [], "assistance": "none", "self_correction": None, "supersedes": None,
            "coaching": {
                "mode": "practice", "verdict": "needs_work", "clarification_rounds": 0,
                "evaluation_ms": None, "pattern": None,
                "gaps": [{"skill_id": "state_transition",
                          "detail": "confirm revives CANCELLED reservations.",
                          "evidence_refs": [r1_rel, src_rels[1]]}],
                "resolved_skills": [],
            },
        })

        # 2) Interface-only LLD pseudocode sketch evaluated as design-only (not_executed).
        design_problem = self.root / "history/lld/policy-sketch"
        attempt2 = reserve(design_problem / "attempts")
        reason2 = attempt2 / "reasoning.md"
        reason2.write_text(
            "Type: LLD\n"
            "Approach:\n"
            "```pseudo\n"
            "interface CancellationPolicy:\n"
            "    canCancel(reservation) -> bool\n"
            "class ReservationService(policy: CancellationPolicy):\n"
            "    cancel(id) -> delegates eligibility to policy\n"
            "```\n",
            encoding="utf-8",
        )
        r2_rel = str(reason2.relative_to(self.root))
        write_json(attempt2 / "results.json", {
            "schema_version": 1, "attempt_id": "lld-policy-sketch-001",
            "execution_status": "not_executed", "reason": "Interface-only pseudocode sketch",
            "cases": [],
        })
        write_json(attempt2 / "complexity.json", {
            "schema_version": 1, "attempt_id": "lld-policy-sketch-001",
            "operations": [],
        })
        write_json(attempt2 / "observations.json", {
            "schema_version": 1, "attempt_id": "lld-policy-sketch-001",
            "observations": [{"observation_id": "O1", "skill_id": "responsibility_allocation",
                              "polarity": "strength", "attribution": "user_logic",
                              "evidence_refs": [r2_rel]}],
        })
        write_json(attempt2 / "metadata.json", {
            "schema_version": 1, "attempt_id": "lld-policy-sketch-001",
            "problem_id": "policy-sketch", "round": "lld",
            "created_at": "2026-12-19T19:25:00-08:00", "previous_attempt_id": None,
            "status": "evaluated", "source_paths": [], "exposure": "unseen",
            "hints": [], "assistance": "none", "self_correction": None, "supersedes": None,
            "coaching": {
                "mode": "revision", "verdict": "success", "clarification_rounds": 0,
                "evaluation_ms": None, "pattern": None,
                "gaps": [], "resolved_skills": [],
            },
        })

        rows, excluded = discover(self.root)
        self.assertEqual(excluded, [])
        self.assertEqual(len(rows), 2)
        c = build(self.root)["overall"]["coaching"]
        self.assertEqual(c["grades"]["practice"], {"numerator": 0, "denominator": 1, "rate": 0, "excluded": 0})
        self.assertEqual(c["grades"]["revision"], {"numerator": 1, "denominator": 1, "rate": 1, "excluded": 0})
        self.assertIsNone(c["recognition"]["rate"])


if __name__ == "__main__":
    unittest.main()
