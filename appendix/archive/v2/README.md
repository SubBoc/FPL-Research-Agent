# Touchline V2 — preserved runtime

The [manifest](manifest.json) freezes the app code, configuration, frontend and
GW19 snapshot from commit `79eac2dea974683f76b725c8fbea3cc6e57d5391` before V3.
Files match those Git blobs exactly. V1/V2 traces and manual records remain
under `results/search_agent/v1/` and `results/search_agent/v2/` at the repo root.

These are reference files, not current entry points. For the original executable
layout and its shared inputs, use a separate checkout:

```powershell
git worktree add ../touchline-v2 79eac2dea974683f76b725c8fbea3cc6e57d5391
```

Then follow that checkout's README. Original failures remain recorded as failures;
archiving V2 does not retrospectively change their results.
