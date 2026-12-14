"""Run P0 checks using recorded JVM executions and an isolated, relocated history."""

import json
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path("skills/interview-coach/scripts")


def report(root):
    output = subprocess.check_output([sys.executable, SCRIPTS / "progress.py", ".", "--as-of",
                                      "2026-12-12T12:00:00-08:00"], cwd=root)
    return json.loads(output)


def check():
    for check_file in ("dsa/check.py", "lld/check.py", "review/check.py"):
        subprocess.run([sys.executable, ROOT / "verification" / check_file], cwd=ROOT, check=True)
    with TemporaryDirectory() as temp:
        root = Path(temp) / "original"
        shutil.copytree(ROOT / SCRIPTS, root / SCRIPTS, ignore=shutil.ignore_patterns("__pycache__"))
        sources = [Path("verification/fixtures/max-index/candidate")]
        sources.extend(Path("verification/lld") / name for name in ("entity", "service", "flawed"))
        for i, source in enumerate(sources, start=1):
            meta = json.loads((ROOT / source / "metadata.json").read_text())
            dest = root / "history" / meta["round"] / meta["problem_id"] / "attempts" / f"{i:03}"
            dest.mkdir(parents=True)
            for name in ("reasoning.md","metadata.json","results.json","complexity.json","observations.json"):
                shutil.copy2(ROOT / source / name, dest / name)
            result = json.loads((dest / "results.json").read_text())
            observations = json.loads((dest / "observations.json").read_text())["observations"]
            references = {ref.split("#")[0] for o in observations for ref in o["evidence_refs"]}
            for path in set(result["artifact_sha256"]) | references:
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / path, root / path)
        first = report(root)
        assert first["assessed_attempts"] == 4 and first["exclusions"] == []
        assert first["overall"]["distinct_problems"] == 2
        assert first["overall"]["first_independent_correctness"]["denominator"] == 0
        relocated = Path(temp) / "relocated"
        shutil.copytree(root, relocated)
        assert report(relocated) == first
        altered = relocated / sources[0] / "Solution.java"
        altered.write_text(altered.read_text() + "\n")
        after = report(relocated)
        assert after["assessed_attempts"] == 3 and "digest mismatch" in after["exclusions"][0]["reason"]
    print("P0 recorded-run checks passed. Four complete attempt records survived relocation; altered evidence was excluded.")


if __name__ == "__main__":
    check()

