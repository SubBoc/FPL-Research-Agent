# Verification scripts

Keep code for checking reported results here. Original CSV inputs live in
`data/raw`; saved outputs and verification notes live under `results`.

With pandas installed, run from the repository root:

```powershell
python verification/01_check_agent_season_points.py
```

This script reads the original season CSV using a path resolved from its own
location. The first search-agent test and its verification evidence are recorded
in [the test record](../results/search_agent/test_runs/001_human_verification.md).
