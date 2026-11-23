# Verification scripts by prototype version

- [V1](v1/README.md): owner-executed pandas check of the original season-points test.
- [V2](v2/README.md): current status and future checks of the simplified agent.
- [V3](v3/README.md): raw-CSV interval cross-checks and exposed development replays.
- `shared/check_archive.py`: verifies frozen archived bytes and recreates the
  old checks in an isolated temporary directory. Requires pandas and Node.js.
- [`shared/audit_submission.py`](shared/audit_submission.py): checks the current
  app, submission links, raw-file and archive fingerprints; runs the raw-data
  verifier in an isolated copy and saves fresh evidence under
  [`results/submission/`](../results/submission/README.md). Requires the pinned
  optional pandas requirements and Node.js. Makes no hosted-model calls and
  explicitly reports draft personal documents as incomplete.
- [`shared/check_submission_zip.py`](shared/check_submission_zip.py): compares a
  supplied ZIP with every file at the current Git commit and runs the app
  preflight after extracting into a temporary directory. Does not call a model.

```powershell
python verification/v1/01_check_agent_season_points.py
python verification/shared/check_archive.py
python verification/v3/check_intervals.py
python verification/shared/audit_submission.py
```

Raw inputs stay in `data/raw/`. Evidence lives in
[results/search_agent](../results/search_agent/README.md), grouped by prototype.
V1 calculations have not been independently verified a second time merely by
reorganising folders. Automatic regression checks do not establish that V2
correctly follows every natural-language request.
