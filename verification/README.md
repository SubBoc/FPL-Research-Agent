# Verification scripts by prototype version

- [V1](v1/README.md): owner-executed pandas check of the original season-points test.
- [V2](v2/README.md): current status and future checks of the simplified agent.
- [V3](v3/README.md): raw-CSV interval cross-checks and exposed development replays.
- `shared/check_archive.py`: verifies frozen archived bytes and recreates the
  old checks in an isolated temporary directory. Requires pandas and Node.js.

```powershell
python verification/v1/01_check_agent_season_points.py
python verification/shared/check_archive.py
python verification/v3/check_intervals.py
```

Raw inputs stay in `data/raw/`. Evidence lives in
[results/search_agent](../results/search_agent/README.md), grouped by prototype.
V1 calculations have not been independently verified a second time merely by
reorganising folders. Automatic regression checks do not establish that V2
correctly follows every natural-language request.
