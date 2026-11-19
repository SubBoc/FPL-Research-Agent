# Archive: pre-repair verification evidence (2026-11-12)

Created by the authorized repair stage (2026-11-12). Nothing here was regenerated; these are
byte copies of the outputs and check code as they stood before the repair.

- `10_checks_pre_repair.py` — the check suite as first authored (2026-11-05 run). Its C1 check
  was vacuous: the observed function returned a constant string with `ok=True` hardcoded, so C1
  could never fail (see mistakes.md Mistake 5). All other checks are unchanged by the repair
  except where noted in the live `src/10_checks.py`.
- `10_verification_report.md`, `10_verification_table.csv` — the original "14 GREEN / 0 RED /
  4 UNVERIFIED" report. Counting the vacuous C1, the report overstated real evidence by one
  check (13 substantive GREENs).
- `10_exception_tracebacks.md` — original tracebacks from the first suite run (Mistake 3).

The live suite (`src/10_checks.py`) was then extended (C1 replaced; taxonomy checks V-001…V-011,
V-002/V-012 statuses, timing check T-001, user attestation M2 added) and re-run in full per the
AGENTS.md rule; its results overwrite `results/10_verification_report.md` and
`results/10_verification_table.csv` (tracebacks file appends). Original shortlist and evaluation
outputs (`03_*`, `04_*`, `05_*`, `01_*`, `02_*`) were NOT rerun or modified.
