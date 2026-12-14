"""Generate synthetic review inputs in scratch and verify A13–A17 from files alone."""

import json
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = Path("skills/interview-coach/scripts")
STAMP = "2026-12-12T12:00:00-08:00"


def save(path, **fields):
    path.write_text(json.dumps({"schema_version": 1, **fields}, indent=2))


def seed(root, problem, reasoning, edge_results, *, revision=False, assisted=False, correct_time=True):
    number = "002" if revision else "001"
    d = root / "history/dsa" / problem / "attempts" / number
    d.mkdir(parents=True)
    aid = problem + "-" + number
    (d / "reasoning.md").write_text(reasoning)
    ref = str((d / "reasoning.md").relative_to(root))
    save(d / "metadata.json", round="dsa", problem_id=problem, attempt_id=aid, created_at=STAMP,
         status="evaluated", exposure="seen" if revision else "unseen", source_paths=[],
         previous_attempt_id=problem + "-001" if revision else None,
         hints=["requested hint"] if assisted else [], assistance="hint" if assisted else "none",
         self_correction=None)
    cases = [dict(test_id="ordinary", tags=["standard"], status="passed", attribution="user_logic")]
    observations = [dict(skill_id="operation_counting", polarity="strength", attribution="user_complexity",
                         evidence_refs=[ref])]
    for i, (status, attribution) in enumerate(edge_results):
        cases.append(dict(test_id=f"E{i}", tags=["edge_case","boundary"], status=status, attribution=attribution))
        observations.append(dict(skill_id="initialization", polarity="weakness" if status=="failed" else "strength",
                                 attribution=attribution, evidence_refs=[ref]))
    save(d / "observations.json", attempt_id=aid, observations=observations)
    save(d / "results.json", attempt_id=aid, execution_status="completed", cases=cases)
    save(d / "complexity.json", attempt_id=aid, judgment=dict(
        time_accuracy="correct" if correct_time else "incorrect", space_accuracy="correct",
        time_justification="correct" if correct_time else "incorrect",
        space_justification="not_provided" if revision else "correct", constraint_feasibility="unknown"))
    return ref


def measure(root):
    return subprocess.check_output([sys.executable, SCRIPTS / "progress.py", ".", "--as-of", STAMP],
                                   cwd=root, text=True)


def check():
    with TemporaryDirectory() as temp:
        root = Path(temp) / "first"
        shutil.copytree(ROOT / SCRIPTS, root / SCRIPTS, ignore=shutil.ignore_patterns("__pycache__"))
        empty = json.loads(measure(root))
        assert empty["overall"]["first_independent_correctness"]["rate"] is None
        failure = ("failed","user_logic")
        positive = ("passed","user_logic")
        refs = [seed(root,"maximum","I use zero as the initial maximum.",[failure]*100),
                seed(root,"product","I initialize the product to zero.",[failure],correct_time=False),
                seed(root,"empty-prefix","I skip the empty prefix in the initial count.",[failure,positive])]
        seed(root,"agent-error","I initialize from the first legal value.",[("failed","agent_translation")])
        baseline = json.loads(measure(root))["overall"]
        assert baseline["skill_frequency"]["initialization"]["denominator"] == 3
        assert baseline["skill_frequency"]["initialization"]["numerator"] == 3
        assert baseline["tags"]["edge_case"]["micro_pass"]["denominator"] == 103
        assert baseline["tags"]["edge_case"]["macro_pass"]["denominator"] == 3
        assert abs(baseline["tags"]["edge_case"]["macro_pass"]["rate"] - 1/6) < 1e-10
        seed(root,"product","After a hint, I initialize from the identity.",[positive],revision=True,assisted=True)
        seed(root,"unseen-range","I initialize from the first legal interval.",[positive])
        final = json.loads(measure(root))
        assert final["overall"]["first_independent_correctness"]["denominator"] == 4
        assert final["overall"]["first_independent_correctness"]["numerator"] == 1
        assert final["overall"]["hint_dependency"]["numerator"] == 1
        assert final["overall"]["complexity"]["space_justification"]["excluded"] == 1
        assert final["overall"]["complexity"]["time_accuracy"]["numerator"] == 5
        profile = root / "profile"
        profile.mkdir()
        review = ("Synthetic baseline. Ordinary cases passed on 4/4 distinct problems. "
                  "Three distinct eligible problems show an initialization error in the original reasoning. "
                  "The agent translation error is excluded. Confidence is moderate given the limited sample. "
                  "The first unseen reassessment shows one independent success. Continue the priority.\n"
                  + "\n".join(refs))
        (profile / "learning-profile.md").write_text(review)
        (profile / "progress.json").write_text(measure(root))
        (profile / "focus-plan.md").write_text(
            "Synthetic priority: initialization. Trace smallest valid input and state the initial invariant. "
            "Spend 10 minutes reviewing identity elements and 20 minutes on boundary traces. "
            "Reassess on five unfamiliar problems across two patterns. Target independent correct initial "
            "state on four of five, with no recurrence on successful cases. Review after five opportunities.\n"
            + "\n".join(refs))
        snapshot = root / "reviews/2026-12-12-synthetic.md"
        snapshot.parent.mkdir()
        with snapshot.open("x") as f:
            f.write(review)
        dest = Path(temp) / "moved"
        shutil.copytree(root, dest)
        assert measure(dest) == (dest / "profile/progress.json").read_text()
        assert snapshot.read_text() == (dest / "profile/learning-profile.md").read_text()
        assert all((dest / ref).is_file() for ref in refs)
        assert (dest / "profile/focus-plan.md").is_file()
        original = dest / "history/dsa/unseen-range/attempts/001"
        correction = original.with_name("002")
        shutil.copytree(original, correction)
        parent = json.loads((original / "metadata.json").read_text())
        parent["status"] = "superseded"
        save(original / "metadata.json", **parent)
        meta = dict(parent, status="evaluated", supersedes=parent["attempt_id"], attempt_id="corrected-translation")
        save(correction / "metadata.json", **meta)
        for name in ("results", "observations", "complexity"):
            path = correction / (name + ".json")
            record = json.loads(path.read_text())
            record["attempt_id"] = meta["attempt_id"]
            save(path, **record)
        corrected = json.loads(measure(dest))
        assert corrected["overall"] == final["overall"] and corrected["excluded_attempts"] == 1
        print("A13–A17: synthetic counts, independence, exclusions, snapshot and relocation verified")


if __name__ == "__main__":
    check()

