"""Generate a reproducible synthetic demo and reconcile its filters to the source attempts."""
import hashlib
import json
import runpy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "skills/interview-coach/scripts"))
from progress import build
render = runpy.run_path(str(ROOT / "dashboard/render.py"))["render"]
seed = runpy.run_path(str(ROOT / "verification/review/check.py"))["seed"]


def hashes(root):
    return {p.relative_to(root): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}


def check():
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        profile = root / "profile"
        profile.mkdir()
        def snapshot():
            data = build(root, "2026-12-12T12:00:00-08:00")
            (profile / "progress.json").write_text(json.dumps(data))
            return data
        for month, passes in enumerate((1, 2, 2, 3, 3, 4), start=7):
            for i in range(4):
                name = f"example-{month}-{i}"
                passed = i >= 4 - passes
                ref = seed(root, name, "Synthetic reasoning for dashboard verification.",
                           [("passed" if passed else "failed", "user_logic")],
                           correct_time=(month+i)%4 != 0)
                attempt = (root / ref).parent
                is_lld = i % 2 == 1
                if is_lld:
                    dest = root / "history/lld" / name / "attempts/001"
                    dest.parent.mkdir(parents=True)
                    attempt.rename(dest)
                    attempt = dest
                for file in ("metadata","observations","results","complexity"):
                    path = attempt / (file+".json")
                    obj = json.loads(path.read_text())
                    if file == "metadata":
                        obj.update(round="lld" if is_lld else "dsa", created_at=f"2026-{month:02}-10T12:00:00-08:00", self_correction=(i==1) if passed else None)
                    elif file == "observations":
                        for observation in obj["observations"]:
                            observation["evidence_refs"] = [str((attempt/"reasoning.md").relative_to(root))]
                        obj["observations"][-1]["skill_id"] = ("state_transition" if is_lld else "boundary_reasoning" if i==2 else "initialization")
                    elif file == "results" and is_lld:
                        obj["cases"][-1]["tags"] = ["state_transition"]
                    elif file == "complexity" and i==2:
                        obj["judgment"]["space_accuracy"] = "incorrect"
                        obj["judgment"]["space_justification"] = "incorrect"
                    path.write_text(json.dumps(obj))
                meta_path = attempt / "metadata.json"
                meta = json.loads(meta_path.read_text())
                pattern = None
                if not is_lld:
                    pattern = dict(wording="Hash set", ids=["hash_lookup"], recognition="correct",
                                   applicability="correct" if passed else "partially_correct")
                if i == 2 and month == 7:
                    pattern.update(wording=None, ids=[], recognition="not_provided")
                gaps = []
                def gap(skill):
                    gaps.append(dict(skill_id=skill, detail="Synthetic practice gap",
                                     evidence_refs=[str((attempt / "reasoning.md").relative_to(root))]))
                if not passed:
                    gap("state_transition" if is_lld else "boundary_reasoning")
                if pattern and not pattern["wording"]:
                    gap("pattern_recognition")
                if i == 2 or (month+i)%4 == 0:
                    gap("complexity_analysis")
                meta["coaching"] = dict(mode="practice", verdict="needs_work" if gaps else "success",
                                        clarification_rounds=0, pattern=pattern, gaps=gaps, resolved_skills=[])
                if month >= 10 and i == 1:
                    meta["coaching"]["mode"] = "reassessment"
                elif (month, i) in ((7, 1), (8, 3)):
                    meta["coaching"]["mode"] = "revision"
                meta_path.write_text(json.dumps(meta))
                if i == 0:
                    seed(root, name, "Synthetic assisted revision.", [("passed","user_logic")], revision=True, assisted=True)
                    path = root / "history/dsa" / name / "attempts/002/metadata.json"
                    meta = json.loads(path.read_text())
                    meta["created_at"] = f"2026-{month:02}-11T12:00:00-08:00"
                    events = []
                    for level in range(1, 2 + (month - 7) % 3):
                        event = dict(schema_version=1, event_id=f"{name}-h{level}", type="hint",
                                     attempt_id=name+"-001", timestamp=f"2026-{month:02}-10T13:0{level}:00-08:00",
                                     level=level, target_skill=gaps[0]["skill_id"], content=f"Synthetic hint {level}")
                        if level == 3:
                            event["learning_opportunities"] = gaps
                        events.append(event)
                    meta["hints"] = events
                    meta["coaching"] = dict(mode="revision" if month >= 10 else "practice",
                        verdict="success", clarification_rounds=0,
                        pattern=dict(wording="Hash set", ids=["hash_lookup"], recognition="correct", applicability="correct"),
                        gaps=[], resolved_skills=[g["skill_id"] for g in gaps])
                    path.write_text(json.dumps(meta))
                    complexity = path.with_name("complexity.json")
                    record = json.loads(complexity.read_text())
                    record["judgment"]["space_justification"] = "correct"
                    complexity.write_text(json.dumps(record))
                    obs = path.with_name("observations.json")
                    record = json.loads(obs.read_text())
                    for g in gaps:
                        record["observations"].append(dict(skill_id=g["skill_id"], polarity="strength",
                            attribution="user_logic", evidence_refs=[str(path.with_name("reasoning.md").relative_to(root))]))
                    obs.write_text(json.dumps(record))
                if month==7 and i==0:
                    sparse=snapshot()
                    assert sparse["overall"]["distinct_problems"]==1
                    before=hashes(root)
                    render(profile, demo=True)
                    assert before==hashes(root)
        (profile / "focus-plan.md").write_text("## Check terminal states\nTrace confirmation and cancellation from each legal state before implementing a design.\n## Reassessment\nExplain the transition invariant on four of five unfamiliar problems without hints.")
        data=snapshot()
        views={(v["period"],v["round"],v["mode"]):v["metrics"] for v in data["dashboard_views"]}
        assert data["overall"]["distinct_problems"]==24 and data["overall"]["attempts"]==30
        assert data["overall"]["first_independent_correctness"]["numerator"]==14
        assert data["overall"]["first_independent_correctness"]["denominator"]==22
        assert views["all","dsa","assisted"]["attempts"]==6
        assert views["2026-12","lld","independent"]["first_independent_correctness"]["denominator"]==2
        assert ("all","lld","assisted") not in views
        coaching = data["overall"]["coaching"]
        assert coaching["covered_attempts"] == 30
        grades = coaching["grades"]
        for key, successes, total in (("overall", 11, 27), ("practice", 7, 22), ("revision", 4, 5)):
            assert grades[key] == dict(numerator=successes, denominator=total, rate=successes/total, excluded=0)
        assert coaching["revision_without_hints"] == 1
        assert views["all","lld","all"]["coaching"]["grades"]["revision"]["rate"] == 0.5
        assert views["2026-07","lld","independent"]["coaching"]["grades"]["revision"]["rate"] == 0
        assert views["2026-12","dsa","assisted"]["coaching"]["grades"]["revision"]["rate"] == 1
        assert views["2026-07","dsa","assisted"]["coaching"]["grades"]["revision"]["rate"] is None
        assert coaching["solved_by_hints"][1:] == [2, 2, 2]
        assert coaching["limit_reached"] == 2
        assert coaching["unseen_reassessment"]["denominator"] == 3
        assert coaching["improved_after_hint"]["numerator"] == 6
        assert coaching["omissions"]["pattern"]["numerator"] == 1
        assert views["all","lld","all"]["coaching"]["recognition"]["rate"] is None
        before=hashes(root)
        dest=render(profile, demo=True)
        assert hashes(root)==before
        print(dest)


if __name__ == "__main__":
    check()

