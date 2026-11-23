# Research app reorganisation — 2026-11-19

Owner request: archive retired work, simplify the transfer-oriented frontend and
push the completed changes. Clarification: the owner explicitly deferred
full-season access and requested that the Xhaka interval failure be recorded
before changing data scope. The [new failure record](../v1/test_runs/003_first_ten_gameweeks.md)
and its original trace are preserved.

## Decisions

- Active application: `app/`, with one question form, response and expandable
  tool evidence. The transfer pitch, squad editor, bank and transfer comparisons
  are retired from the active UI.
- [Current specification](../../../agent_spec.md) replaces the old future transfer
  product proposal. The original proposal is preserved in the archive.
- [Archive index](../../../archive/README.md) and [manifest](../../../archive/manifest.json)
  explain the moves and retain original path/fingerprint provenance. Old study
  scripts, frozen plan, outputs, dependencies, mistakes and handoffs are kept as
  assessment evidence. Archive content is not rewritten into current requirements.
- Raw CSVs and the taxonomy remain at their original locations. Current search
  logs, test records and owner verification scripts remain outside the archive.
- The active research snapshot has the same history and player-catalogue bytes
  as the retired demo. `app/config.json` retains decision GW20 / completed GW19.
  The active loader verifies source and snapshot fingerprints and does not
  import archived transfer code.
- The model policy, calculation formulas and tool period contract are retained.
  This is an organisation/interface change, not a repair of previous failures.

## Validation evidence

- `python app/serve.py --check` verifies active assets and source/snapshot hashes.
- `python -m unittest discover -s app -p "test_*.py"` checks calculation/controller
  behaviour, HTTP handling and equality with saved tool observations.
  The replay checks use the existing recorded observations as regression
  expectations; they are not a new independent numerical verification.
- [Archive check report](verification/reorganisation_check.json), produced by
  `verification/check_archive.py`: archived hashes match; original historical
  check statuses and original demo checks match the preserved baseline in an
  isolated reconstructed layout. Existing RED/UNVERIFIED items are retained.
- [Final active-app test output](verification/cleanup_tests_stdout.txt) records the suite run
  from the reorganised local repository.
- `node --check app/web/app.js` checks JavaScript syntax.
- [New frontend smoke trace](traces/20261119-162049-55facfc9b8c548a5ba976c82915a5261.json),
  produced by `app/run_search_agent.py`, records the real research request used
  to check the simplified form and evidence display. This is a development
  smoke test, not a held-out evaluation.

The browser displayed a GW19 scope label and a research result. No browser
console errors were observed during that check. Questions, response and tool
evidence are now the central interface. The archive is versioned in Git; this
reorganisation does not remove old Git history or claim to reduce its size.

## Still pending

The multi-step comparison failure, full-season request limitation and first-ten-
gameweeks interval failure remain open development items. No live data was
added. The historical study's pending human checks and separate course-workflow
activities retain their previous status.
