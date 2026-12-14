# Local progress dashboard

The self-contained report reads a version-one progress snapshot and its sibling focus-plan.md at build time. The HTML contains only derived display metrics and the focus text. Round and assistance filters use summaries computed from the underlying eligible records before rendering. Periods use the submission timestamp's calendar month. The trend shows monthly independent first-attempt correctness with eligible denominators. With older snapshots only available summaries can be displayed.

From the root, generate the snapshot with `python3 skills/interview-coach/scripts/progress.py .` during review and save it as profile/progress.json. Then run `python3 dashboard/render.py` and open dashboard/dist/index.html. The report has no network dependencies. For the reproducible synthetic demonstration run `python3 verification/dashboard/check.py` and open dashboard/dist/demo.html.
