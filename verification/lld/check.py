"""Reconcile each observed JVM trace with the versioned reservation contract."""
import json
from pathlib import Path

base = Path(__file__).resolve().parent
cases = json.loads((base / "tests/v001/test-cases.json").read_text())["cases"]
for variant in ("entity", "service", "flawed"):
    log = (base / variant / "execution.txt").read_text().split("Observed:\n")[1]
    lines = iter(log.strip().splitlines())
    assert next(lines) == "compile 0"
    for case in cases:
        assert next(lines) == " ".join(case["input"]) + " | exit 0"
        actual = [next(lines) for _ in case["input"]]
        assert next(lines).strip() == "0"
        assert (actual == case["expected"]) == (variant != "flawed")
        if variant == "flawed":
            assert actual[:-1] == case["expected"][:-1]
            assert actual[-1] == "confirm true confirmed"
    assert next(lines, None) is None
    print(variant, "verified")
