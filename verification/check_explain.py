"""Verify P5 read-only interactive visual Explain workflow (A31-A34)."""

import hashlib
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/interview-coach/scripts"
sys.path.insert(0, str(SCRIPTS))

from explain_signals import inspect as inspect_signals


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def tree_digest(folder):
    folder = Path(folder)
    h = hashlib.sha256()
    if not folder.exists():
        return h.hexdigest()
    for p in sorted(x for x in folder.rglob("*") if x.is_file()):
        h.update(str(p.relative_to(folder)).encode("utf-8"))
        h.update(hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()


def run_cli(root, query, round_filter=None):
    cmd = [sys.executable, str(SCRIPTS / "explain_signals.py"), str(root), query]
    if round_filter:
        cmd.extend(["--round", round_filter])
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(proc.stdout)


class ExplainDocsAndRouting(unittest.TestCase):
    def test_a34_docs_routing_and_relative_links(self):
        skill_root = ROOT / "skills/interview-coach"
        explain_ref = skill_root / "references/explain.md"
        explain_script = skill_root / "scripts/explain_signals.py"
        ldr = ROOT / "documents/ldr/0002-interactive-visual-explain.md"
        self.assertTrue(explain_ref.is_file())
        self.assertTrue(explain_script.is_file())
        self.assertTrue(ldr.is_file())

        skill_text = (skill_root / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: interview-coach", skill_text)
        self.assertIn("references/explain.md", skill_text)
        self.assertIn("explain_signals.py", skill_text)

        agents_text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("explain", agents_text.lower())
        self.assertIn("read-only", agents_text.lower())

        workflows_text = (ROOT / "documents/04-coaching-workflows.md").read_text(encoding="utf-8")
        self.assertIn("0002-interactive-visual-explain.md", workflows_text)
        self.assertIn("explain.md", workflows_text)

        readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("explain_signals.py", readme_text)
        self.assertIn("check_explain.py", readme_text)

        ref_text = explain_ref.read_text(encoding="utf-8")
        for required in (
            "Never write to `history/`, `assistance/`, `profile/`, or `reviews/`",
            "Play / Pause",
            "Speed",
            "Prev / Next",
            "Your gap vs. Correct",
            "Queue / Stack",
            "Call Stack",
            "LLD:",
            "mode: \"targeted\"",
            "mode: \"general\"",
            "rough-idea",
        ):
            self.assertIn(required, ref_text, f"Missing required Explain contract phrase: {required}")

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


class ExplainSignalsAcceptance(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()

    def test_a31_targeted_dsa_open_gaps_and_non_learner_exclusion(self):
        pdir = self.root / "history/dsa/window-sum"
        pdir.mkdir(parents=True)
        (pdir / "problem.md").write_text("# Window Sum\nFind shortest subarray >= target.\n", encoding="utf-8")

        ref_dir = pdir / "reference/v001"
        ref_dir.mkdir(parents=True)
        (ref_dir / "approach.md").write_text("Sliding window with positive numbers.\n", encoding="utf-8")
        (ref_dir / "Solution.java").write_text("class Solution {}\n", encoding="utf-8")
        write_json(ref_dir / "validation.json", {"schema_version": 1, "status": "validated"})

        # Superseded attempt caused by agent_translation error.
        a1 = pdir / "attempts/001"
        a1.mkdir(parents=True)
        (a1 / "reasoning.md").write_text("Expand right, shrink left once.\n", encoding="utf-8")
        r1_rel = "history/dsa/window-sum/attempts/001/reasoning.md"
        write_json(a1 / "results.json", {
            "schema_version": 1, "attempt_id": "dsa-window-sum-001",
            "execution_status": "runtime_error", "failure_attribution": "agent_translation",
            "cases": [{"test_id": "T01", "tags": ["standard"], "status": "error", "attribution": "agent_translation"}],
        })
        write_json(a1 / "complexity.json", {
            "schema_version": 1, "attempt_id": "dsa-window-sum-001",
            "judgment": {"time_accuracy": "incorrect", "space_accuracy": "correct",
                         "time_justification": "incorrect", "space_justification": "correct"},
        })
        write_json(a1 / "observations.json", {
            "schema_version": 1, "attempt_id": "dsa-window-sum-001",
            "observations": [{"observation_id": "O0", "skill_id": "pointer_index_reasoning",
                              "polarity": "weakness", "attribution": "agent_translation",
                              "evidence_refs": [r1_rel]}],
        })
        write_json(a1 / "metadata.json", {
            "schema_version": 1, "attempt_id": "dsa-window-sum-001", "problem_id": "window-sum",
            "round": "dsa", "created_at": "2026-12-20T10:00:00-08:00", "previous_attempt_id": None,
            "status": "superseded", "source_paths": [], "exposure": "unseen", "hints": [],
            "assistance": "none", "self_correction": None, "supersedes": None,
            "coaching": {
                "mode": "practice", "verdict": "inconclusive", "clarification_rounds": 0,
                "evaluation_ms": None,
                "pattern": {"wording": None, "ids": [], "recognition": "not_provided", "applicability": "correct"},
                "gaps": [], "resolved_skills": [],
            },
        })

        # Corrected evaluation with real learner gaps + mixed non-learner observation/case.
        a2 = pdir / "attempts/002"
        a2.mkdir(parents=True)
        (a2 / "reasoning.md").write_text("Expand right, shrink left once.\n", encoding="utf-8")
        r2_rel = "history/dsa/window-sum/attempts/002/reasoning.md"
        write_json(a2 / "results.json", {
            "schema_version": 1, "attempt_id": "dsa-window-sum-001-fix",
            "execution_status": "completed", "failure_attribution": "user_logic",
            "cases": [
                {"test_id": "T01", "tags": ["standard"], "status": "passed", "expected": 2, "actual": 2},
                {"test_id": "T02", "tags": ["edge_case", "shrink_loop"], "status": "failed",
                 "expected": 1, "actual": 3, "attribution": "user_logic"},
                {"test_id": "T03", "tags": ["oracle_bug"], "status": "failed",
                 "expected": 0, "actual": 1, "attribution": "test_oracle"},
            ],
        })
        write_json(a2 / "complexity.json", {
            "schema_version": 1, "attempt_id": "dsa-window-sum-001-fix",
            "user_assessment": {"time": "O(n^2)", "space": "O(1)"},
            "reference_assessment": {"time_worst": "O(n)", "auxiliary_space": "O(1)"},
            "judgment": {"time_accuracy": "incorrect", "space_accuracy": "correct",
                         "time_justification": "incorrect", "space_justification": "correct",
                         "constraint_feasibility": "unknown", "optimization_opportunity": "no"},
        })
        write_json(a2 / "observations.json", {
            "schema_version": 1, "attempt_id": "dsa-window-sum-001-fix",
            "observations": [
                {"observation_id": "O1", "skill_id": "invariant_reasoning", "polarity": "weakness",
                 "attribution": "user_logic", "symptom": "Shrinks once instead of while sum >= target.",
                 "evidence_refs": [r2_rel]},
                {"observation_id": "O2", "skill_id": "pointer_index_reasoning", "polarity": "weakness",
                 "attribution": "agent_translation", "symptom": "Translated loop bound incorrectly.",
                 "evidence_refs": [r2_rel]},
                {"observation_id": "O3", "skill_id": "auxiliary_space", "polarity": "strength",
                 "attribution": "user_complexity", "symptom": "Constant pointers only.",
                 "evidence_refs": [r2_rel]},
            ],
        })
        write_json(a2 / "metadata.json", {
            "schema_version": 1, "attempt_id": "dsa-window-sum-001-fix", "problem_id": "window-sum",
            "round": "dsa", "created_at": "2026-12-20T10:02:00-08:00", "previous_attempt_id": None,
            "status": "evaluated", "source_paths": [], "exposure": "unseen", "hints": [],
            "assistance": "none", "self_correction": None, "supersedes": "dsa-window-sum-001",
            "coaching": {
                "mode": "practice", "verdict": "needs_work", "clarification_rounds": 0,
                "evaluation_ms": None,
                "pattern": {"wording": None, "ids": [], "recognition": "not_provided", "applicability": "correct"},
                "gaps": [
                    {"skill_id": "pattern_recognition", "detail": "Sliding window not named.",
                     "evidence_refs": [r2_rel]},
                    {"skill_id": "invariant_reasoning", "detail": "Shrinks once instead of while sum >= target.",
                     "evidence_refs": [r2_rel]},
                ],
                "resolved_skills": [],
            },
        })
        write_json(pdir / "assistance/hint-1.json", {
            "schema_version": 1, "type": "hint", "attempt_id": "dsa-window-sum-001-fix",
            "event_id": "dsa-window-sum-hint-1", "level": 1, "target_skill": "invariant_reasoning",
            "content": "What if one shrink still leaves sum >= target?", "trigger": "automatic",
            "timestamp": "2026-12-20T18:03:00+00:00", "solution_exposed": False,
        })

        before = tree_digest(self.root)
        res = run_cli(self.root, "Window Sum")
        after = tree_digest(self.root)
        self.assertEqual(before, after)

        self.assertEqual(res["status"], "found")
        self.assertEqual(res["mode"], "targeted")
        self.assertEqual(res["problem"]["problem_id"], "window-sum")
        self.assertEqual(res["problem"]["references"][0]["validation_status"], "validated")
        self.assertIn("history/dsa/window-sum/reference/v001/approach.md", res["problem"]["references"][0]["paths"])

        sig = res["signals"]
        self.assertEqual(sig["focus_kind"], "open_gaps")
        self.assertEqual(sig["attempts_count"], 1)
        self.assertEqual(sig["hints_used"], 1)
        self.assertEqual(sig["excluded_non_learner_observations"], 1)
        self.assertEqual([c["test_id"] for c in sig["failed_cases"]], ["T02"])
        self.assertEqual(sig["failed_tags"], ["edge_case", "shrink_loop"])
        self.assertEqual(sig["strengths"], ["auxiliary_space"])
        priority_skills = [p["skill_id"] for p in sig["focus_priorities"]]
        self.assertIn("pattern_recognition", priority_skills)
        self.assertIn("invariant_reasoning", priority_skills)
        self.assertNotIn("pointer_index_reasoning", priority_skills)

    def test_a32_legacy_p0_and_lld_targeted_signals(self):
        # 1) Legacy P0 DSA solved cleanly with optimization opportunity.
        p1 = self.root / "history/dsa/missing-num"
        a1 = p1 / "attempts/001"
        a1.mkdir(parents=True)
        (a1 / "reasoning.md").write_text("Put all in HashSet, scan 0..n.\n", encoding="utf-8")
        r1 = "history/dsa/missing-num/attempts/001/reasoning.md"
        write_json(a1 / "results.json", {
            "schema_version": 1, "attempt_id": "dsa-missing-num-001", "execution_status": "completed",
            "cases": [{"test_id": "T01", "tags": ["standard"], "status": "passed"}],
        })
        write_json(a1 / "complexity.json", {
            "schema_version": 1, "attempt_id": "dsa-missing-num-001",
            "user_assessment": {"time": "O(n)", "space": "O(n)"},
            "reference_assessment": {"time_worst": "O(n)", "auxiliary_space": "O(1)"},
            "judgment": {"time_accuracy": "correct", "space_accuracy": "correct",
                         "time_justification": "correct", "space_justification": "correct",
                         "optimization_opportunity": "yes"},
        })
        write_json(a1 / "observations.json", {
            "schema_version": 1, "attempt_id": "dsa-missing-num-001",
            "observations": [{"observation_id": "O1", "skill_id": "boundary_reasoning",
                              "polarity": "strength", "attribution": "user_logic", "evidence_refs": [r1]}],
        })
        write_json(a1 / "metadata.json", {
            "schema_version": 1, "attempt_id": "dsa-missing-num-001", "problem_id": "missing-num",
            "round": "dsa", "created_at": "2026-12-13T10:00:00-08:00", "previous_attempt_id": None,
            "status": "evaluated", "source_paths": [], "exposure": "unknown", "hints": [],
            "assistance": "none", "self_correction": None, "supersedes": None,
        })
        out1 = inspect_signals(self.root, "missing-num")
        self.assertEqual(out1["mode"], "targeted")
        self.assertEqual(out1["signals"]["focus_kind"], "optimization_only")
        self.assertEqual(out1["signals"]["modes_used"], ["legacy"])
        self.assertEqual(out1["signals"]["focus_priorities"][0]["category"], "optimization")

        # 2) Legacy P0 DSA resolved weakness trajectory.
        p2 = self.root / "history/dsa/swap-set"
        for idx, (passed, polarity) in enumerate([(False, "weakness"), (True, "strength")], start=1):
            ad = p2 / f"attempts/{idx:03}"
            ad.mkdir(parents=True)
            (ad / "reasoning.md").write_text(f"Attempt {idx}\n", encoding="utf-8")
            rel = f"history/dsa/swap-set/attempts/{idx:03}/reasoning.md"
            write_json(ad / "results.json", {
                "schema_version": 1, "attempt_id": f"dsa-swap-set-{idx:03}", "execution_status": "completed",
                "cases": [{"test_id": "T01", "tags": ["removal"], "status": "passed" if passed else "failed"}],
            })
            write_json(ad / "complexity.json", {
                "schema_version": 1, "attempt_id": f"dsa-swap-set-{idx:03}",
                "judgment": {"time_accuracy": "correct", "space_accuracy": "correct",
                             "time_justification": "correct", "space_justification": "correct",
                             "optimization_opportunity": "no"},
            })
            write_json(ad / "observations.json", {
                "schema_version": 1, "attempt_id": f"dsa-swap-set-{idx:03}",
                "observations": [{"observation_id": f"O{idx}", "skill_id": "invariant_reasoning",
                                  "polarity": polarity, "attribution": "user_logic",
                                  "symptom": "Shifted indices after list removal." if not passed else "Swap-with-last keeps indices valid.",
                                  "evidence_refs": [rel]}],
            })
            write_json(ad / "metadata.json", {
                "schema_version": 1, "attempt_id": f"dsa-swap-set-{idx:03}", "problem_id": "swap-set",
                "round": "dsa", "created_at": f"2026-12-13T1{idx}:00:00-08:00",
                "previous_attempt_id": None if idx == 1 else "dsa-swap-set-001",
                "status": "evaluated", "source_paths": [], "exposure": "seen", "hints": [],
                "assistance": "none", "self_correction": True if idx == 2 else None, "supersedes": None,
            })
        out2 = inspect_signals(self.root, "swap-set")
        self.assertEqual(out2["mode"], "targeted")
        self.assertEqual(out2["signals"]["focus_kind"], "resolved_reinforcement")
        self.assertEqual(out2["signals"]["open_weaknesses"], [])
        self.assertEqual(len(out2["signals"]["resolved_weaknesses"]), 1)

        # 3) Practiced LLD executable with operations[] complexity issue.
        p3 = self.root / "history/lld/booking-engine"
        a3 = p3 / "attempts/001"
        a3.mkdir(parents=True)
        (a3 / "reasoning.md").write_text("Service confirms or cancels reservations.\n", encoding="utf-8")
        r3 = "history/lld/booking-engine/attempts/001/reasoning.md"
        write_json(a3 / "results.json", {
            "schema_version": 1, "attempt_id": "lld-booking-engine-001", "execution_status": "completed",
            "failure_attribution": "user_logic",
            "cases": [{"test_id": "S01", "tags": ["state_transition"], "status": "failed",
                       "expected": "false", "actual": "true"}],
        })
        write_json(a3 / "complexity.json", {
            "schema_version": 1, "attempt_id": "lld-booking-engine-001",
            "operations": [{"operation": "confirm", "judgment": {
                "time_accuracy": "correct", "space_accuracy": "correct",
                "time_justification": "not_provided", "space_justification": "correct",
                "optimization_opportunity": "no",
            }}],
        })
        write_json(a3 / "observations.json", {
            "schema_version": 1, "attempt_id": "lld-booking-engine-001",
            "observations": [{"observation_id": "O1", "skill_id": "state_transition",
                              "polarity": "weakness", "attribution": "user_logic",
                              "symptom": "Revives cancelled booking.", "evidence_refs": [r3]}],
        })
        write_json(a3 / "metadata.json", {
            "schema_version": 1, "attempt_id": "lld-booking-engine-001", "problem_id": "booking-engine",
            "round": "lld", "created_at": "2026-12-20T12:00:00-08:00", "previous_attempt_id": None,
            "status": "evaluated", "source_paths": [], "exposure": "unseen", "hints": [],
            "assistance": "none", "self_correction": None, "supersedes": None,
            "coaching": {
                "mode": "revision", "verdict": "needs_work", "clarification_rounds": 0,
                "evaluation_ms": None, "pattern": None,
                "gaps": [
                    {"skill_id": "state_transition", "detail": "Revives cancelled booking.", "evidence_refs": [r3]},
                    {"skill_id": "complexity_analysis", "detail": "confirm time rationale omitted.", "evidence_refs": [r3]},
                ],
                "resolved_skills": [],
            },
        })
        out3 = inspect_signals(self.root, "booking-engine")
        self.assertEqual(out3["problem"]["round"], "lld")
        self.assertEqual(out3["mode"], "targeted")
        self.assertIsNone(out3["signals"]["pattern"])
        self.assertEqual(out3["signals"]["focus_kind"], "open_gaps")
        self.assertEqual(out3["signals"]["complexity"]["issues"], [
            {"scope": "confirm", "dimension": "time_justification", "status": "not_provided"}
        ])

        # 4) Design-only LLD clean success.
        p4 = self.root / "history/lld/policy-only"
        a4 = p4 / "attempts/001"
        a4.mkdir(parents=True)
        (a4 / "reasoning.md").write_text("Interface CancellationPolicy.\n", encoding="utf-8")
        r4 = "history/lld/policy-only/attempts/001/reasoning.md"
        write_json(a4 / "results.json", {
            "schema_version": 1, "attempt_id": "lld-policy-only-001", "execution_status": "not_executed", "cases": [],
        })
        write_json(a4 / "complexity.json", {
            "schema_version": 1, "attempt_id": "lld-policy-only-001", "operations": [],
        })
        write_json(a4 / "observations.json", {
            "schema_version": 1, "attempt_id": "lld-policy-only-001",
            "observations": [{"observation_id": "O1", "skill_id": "abstraction",
                              "polarity": "strength", "attribution": "user_logic", "evidence_refs": [r4]}],
        })
        write_json(a4 / "metadata.json", {
            "schema_version": 1, "attempt_id": "lld-policy-only-001", "problem_id": "policy-only",
            "round": "lld", "created_at": "2026-12-20T12:10:00-08:00", "previous_attempt_id": None,
            "status": "evaluated", "source_paths": [], "exposure": "unseen", "hints": [],
            "assistance": "none", "self_correction": None, "supersedes": None,
            "coaching": {
                "mode": "revision", "verdict": "success", "clarification_rounds": 0,
                "evaluation_ms": None, "pattern": None, "gaps": [], "resolved_skills": [],
            },
        })
        out4 = inspect_signals(self.root, "policy-only")
        self.assertEqual(out4["mode"], "targeted")
        self.assertEqual(out4["signals"]["focus_kind"], "clean_review")

    def test_a33_unpracticed_ambiguous_and_reassessment_guard(self):
        # 1) Completely unpracticed problem -> general mode, zero files created.
        before = tree_digest(self.root)
        missing = run_cli(self.root, "binary-tree-paths")
        self.assertEqual(missing["status"], "not_found")
        self.assertEqual(missing["mode"], "general")
        self.assertIsNone(missing["signals"])
        self.assertEqual(before, tree_digest(self.root))

        # 2) Empty problem folder with no attempts -> general mode.
        empty_prob = self.root / "history/dsa/empty-prob"
        empty_prob.mkdir(parents=True)
        (empty_prob / "problem.md").write_text("# Empty Prob\n", encoding="utf-8")
        empty_out = inspect_signals(self.root, "empty-prob")
        self.assertEqual(empty_out["status"], "not_found")
        self.assertEqual(empty_out["mode"], "general")
        self.assertIsNone(empty_out["signals"])

        # 3) Ambiguous slug across dsa and lld, resolved via --round or <round>/<slug>.
        for rnd in ("dsa", "lld"):
            d = self.root / f"history/{rnd}/rate-limiter"
            d.mkdir(parents=True)
            (d / "problem.md").write_text("# Rate Limiter\n", encoding="utf-8")
        ambig = run_cli(self.root, "rate-limiter")
        self.assertEqual(ambig["status"], "ambiguous")
        self.assertEqual(ambig["mode"], "disambiguate")
        self.assertEqual(len(ambig["candidates"]), 2)
        disambig = run_cli(self.root, "rate-limiter", round_filter="lld")
        self.assertEqual(disambig["problem"]["round"], "lld")
        disambig_prefix = run_cli(self.root, "dsa/rate-limiter")
        self.assertEqual(disambig_prefix["problem"]["round"], "dsa")

        # 4) Active reassessment draft triggers reassessment_warning.
        reassess = self.root / "history/dsa/unseen-graph/attempts/001"
        reassess.mkdir(parents=True)
        (reassess / "reasoning.md").write_text("Draft reassessment.\n", encoding="utf-8")
        write_json(reassess / "metadata.json", {
            "schema_version": 1, "attempt_id": "dsa-unseen-graph-001", "problem_id": "unseen-graph",
            "round": "dsa", "created_at": "2026-12-21T10:00:00-08:00", "previous_attempt_id": None,
            "status": "draft", "source_paths": [], "exposure": "unseen", "hints": [],
            "assistance": "none", "self_correction": None, "supersedes": None,
            "coaching": {"mode": "reassessment", "verdict": "inconclusive", "clarification_rounds": 0,
                         "evaluation_ms": None, "pattern": None, "gaps": [], "resolved_skills": []},
        })
        re_out = run_cli(self.root, "unseen-graph")
        self.assertEqual(re_out["status"], "found")
        self.assertTrue(re_out["signals"]["reassessment_warning"])

    def test_workspace_history_read_only_smoke(self):
        hist_before = tree_digest(ROOT / "history")
        prof_before = tree_digest(ROOT / "profile")

        expectations = [
            ("all-one", "targeted", "open_gaps"),
            ("AllOne", "targeted", "open_gaps"),
            ("first-missing-positive", "targeted", "optimization_only"),
            ("randomized-set", "targeted", "resolved_reinforcement"),
            ("subsets", "general", None),
        ]
        for query, expected_mode, expected_focus in expectations:
            with self.subTest(query=query):
                res = run_cli(ROOT, query)
                self.assertEqual(res["mode"], expected_mode)
                if expected_focus is None:
                    self.assertIsNone(res["signals"])
                else:
                    self.assertEqual(res["signals"]["focus_kind"], expected_focus)

        self.assertEqual(hist_before, tree_digest(ROOT / "history"))
        self.assertEqual(prof_before, tree_digest(ROOT / "profile"))


if __name__ == "__main__":
    unittest.main()
