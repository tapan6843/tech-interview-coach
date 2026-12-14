"""Build an offline report from derived profile files."""
import argparse
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

HERE = Path(__file__).resolve().parent


def render(profile, demo=False):
    source = profile / "progress.json"
    data = json.loads(source.read_text()) if source.exists() else {}
    if data and data.get("schema_version") != 1:
        raise ValueError("Unsupported progress schema")
    plan = profile / "focus-plan.md"
    payload = {"views": data.get("dashboard_views", []), "overall": data.get("overall", {}),
               "period": data.get("period", "all saved evidence"), "date": data.get("generated_at"),
               "excluded": data.get("excluded_attempts", 0), "demo": demo,
               "focus": plan.read_text().strip() if plan.exists() else ""}
    encoded = json.dumps(payload, ensure_ascii=True, allow_nan=False).replace("<", r"\u003c")
    html = (HERE / "template.html").read_text().replace("/*REPORT_DATA*/", encoded)
    dest = HERE / "dist" / ("demo.html" if demo else "index.html")
    dest.parent.mkdir(exist_ok=True)
    with NamedTemporaryFile(dir=dest.parent, mode="w", encoding="utf-8", delete=False) as tmp:
        tmp.write(html)
    Path(tmp.name).replace(dest)
    return dest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE.parent / "profile")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    print(render(args.profile, args.demo))
