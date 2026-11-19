# Project archive

This is a dated record of retired work, not the current agent specification.
The [file manifest](manifest.json) maps every original path to its archived path
and records SHA-256 fingerprints of the source commit file bytes. Moving files organises the repo; Git retains
the historical commits and this is not a claim of reduced Git history size.

- `transfer_demo/`: the squad editor, transfer-oriented frontend, fixture display,
  example squad, preparation code, old runtime and tests, and original product
  proposal. The current app is under `app/`.
- `historical_study/`: the original analysis scripts, frozen plan, study outputs,
  repair evidence, notes and dependency files. These remain useful assessment
  and reflection evidence. Archiving does not resolve their pending checks or
  retract/replace their results.

Raw input CSVs stay in `data/raw/`; the taxonomy stays at the root. Current
research traces stay in `results/search_agent/`. The active snapshot under
`data/derived/research_snapshot/` preserves the exact same history and catalogue
bytes as the old demo. GW19 is still the cutoff, at the owner's request.

## Reproduce the original layout

Archived code and notes retain original paths in their text. They are frozen
reference files, not maintained entry points from their new directories. To
reproduce the original runtime, use a separate checkout of the source commit:

```powershell
git worktree add ../fpl-before-cleanup 8a606b1e8823bca3ec02f60c5a57f14d463021c4
```

Then follow that checkout's setup instructions and dependency requirements.
Do not point the active app at archived transfer code. The source commit and
manifest preserve provenance; current verification records link to archived
sources where needed. No raw CSV contents were edited during this cleanup.


The [V2 runtime archive](v2/README.md) preserves the simplified GW19 app before V3. Current prototype versions are indexed in [versions/README.md](../versions/README.md).
