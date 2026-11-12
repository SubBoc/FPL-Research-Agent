# Mistakes

<!-- Record every error the agent made: what it did wrong, where it went wrong, how you found out, and what rule you added to AGENTS.md so it is not repeated. -->

## Mistake 1

- What went wrong: dropped duplicate rows on `(name, GW)` when computing season-total xG; 409 of the duplicate player-gameweeks were real FPL double gameweeks (two distinct fixtures), so those players' xG was understated (e.g. Haaland 24.43 instead of 25.50).
- Where it went wrong (file/step): `src/01_top10_xg.py`, first run's dedup step.
- Why it went wrong: assumed one row per player per gameweek; FPL merged exports have one row per *fixture*, so GW33/GW36 double gameweeks legitimately have two rows.
- How I found out: after the first run, checked the duplicates instead of trusting the drop — `groupby(['name','GW'])['fixture'].nunique().gt(1).sum()` returned 409, and only 20 rows (10 pairs) were fully identical rescrapes.
- Fix and rule added: only fully identical rows are dropped; stats summed across all rows per player. Rule for AGENTS.md: *check whether duplicates differ in any column before dropping them; if they do, aggregate instead of deduplicate.*

## Mistake 2

- What went wrong: `uv run python src/01_top10_xg.py` failed with `error: failed to remove directory ...\.venv\Lib\site-packages\my_analysis-0.1.0.dist-info: Zugriff verweigert (os error 5)`, blocking every script run.
- Where it went wrong (file/step): environment/invocation, not project code.
- Why it went wrong: `uv run` rebuilds the project package (`my-analysis`) on every invocation; the project lives inside OneDrive-synced storage, and OneDrive locks the dist-info directory during the rebuild, so removal is denied.
- How I found out: first scripted run failed immediately; error message showed the dist-info removal step, not my code.
- Fix and rule added: NOT fixed at the root; working invocation is `.venv\Scripts\python.exe <script>` directly, which never triggers the rebuild. Do not "try uv again and assume it works"; use the direct-Python invocation for all run commands.

## Mistake 3

- What went wrong: first run of the verification suite produced 3 RED checks, all caused by errors in my check-authoring, not in the analysis code. (a) C5's expected value (1 eligible) contradicted the approved 180-minute floor — my own synthetic P1 had only 90 recent minutes. (b) C10 counted duplicate rows on the frame returned by `load_season`, which already dedupes — it would have reported 0 duplicates and could later have produced a false "dedup verified" claim. (c) C6 used `return "string",` followed by a newline to build a tuple; implicit continuation does not work outside brackets, so the function returned a 1-tuple and the harness unpack (`observed, ok = ...`) crashed, masking the checks.
- Where it went wrong (file/step): `src/10_checks.py`, first full run.
- Why it went wrong: expectations were written from memory rather than derived from the approved spec; dedup state of loaded frames not tracked; assumed comma-newline continues a return statement.
- How I found out: the suite itself flagged the REDs; replicating each check in isolation showed the analysis logic was correct; after this run the `check()` helper saves full tracebacks to `results/10_exception_tracebacks.md`, which revealed the 1-tuple bug.
- Fix and rule added: expectations now derived from plan.md's frozen spec; C10 counts on the raw file; explicit parenthesised tuple returns; tracebacks preserved. Rule for AGENTS.md: *verification expectations must be derived from plan.md, not reconstructed from intuition; re-run the full suite after any check change.*

## Mistake 4

- What went wrong: every `03_shortlist.py --baseline` run crashed with `KeyError: 'warnings'` before saving its CSV; all 10 baseline CLI outputs were missing from the first batch run.
- Where it went wrong (file/step): `src/03_shortlist.py`, annotation/export block for `--baseline` mode.
- Why it went wrong: the script assumed the ranked table always contains score-mode columns (`warnings`, `score`, `*_contrib`) that only exist after `score_pool()`; `baseline_rank()` never passes through it.
- How I found out: batch-running all 20 CLI combos; the traceback appeared on the first `--baseline` run.
- Fix and rule added: mode-aware metric column and keep-list; missing `warnings` column now created empty. Rule for AGENTS.md: *after adding a CLI mode, run every mode once before declaring a stage complete.*

## Mistake 5

- What went wrong: verification check C1 was **vacuous** — its observed function returned a constant string with `ok=True` hardcoded, so C1 could never fail. The reported "14 GREEN" therefore overstated real evidence by one check (13 substantive).
- Where it went wrong (file/step): `src/10_checks.py`, C1, authored in the 2026-11-05 run; found in the 2026-11-12 review.
- Why it went wrong: the check echoed the load-time dtype assertion in `fpl_common.load_season` instead of performing its own runtime test; the underlying property was only incidentally covered.
- How I found out: review read the check source and saw the hardcoded verdict.
- Fix and rule added: C1 replaced with a real raw-token numeric-parsing check (taxonomy V-003 semantics); the previous implementation is archived in `results/archive/2026-11-12_pre_repair/`. Rule for AGENTS.md: *a check that cannot fail is not evidence — every GREEN must come from a runtime comparison; delete or fix any check whose verdict is hardcoded.*

## Mistake 6

- What went wrong: while wiring taxonomy checks (2026-11-12 repair stage), two expectations were encoded against the wrong data frame, producing two false REDs on the first repair-stage suite run: V-007's "all duplicates fully identical" condition compared 20 duplicate-group rows with 10 extra-copy rows (the data was fine; the verdict logic was wrong), and V-010 compared the raw-file audit count (3,136 sub-appearance rows) against a measurement on the deduplicated frame (3,132 — 4 exact-copy rows sit inside the rescrape pairs).
- Where it went wrong (file/step): `src/10_checks.py`, V-007 and V-010, first repair-stage run.
- Why it went wrong: a recurrence of Mistake 3's pattern — expectations written from memory without naming the exact frame (raw file vs post-dedup frame) each number refers to.
- How I found out: the suite itself flagged both RED; comparing each expectation to its named reference frame identified the mismatch.
- Fix and rule added: V-007 rewritten to test exact 2-row identical pairs and post-dedup key uniqueness; V-010 now reports raw and loaded counts against the correct references. Full suite re-run after the change (23 GREEN / 1 RED / 6 UNVERIFIED / 1 VERIFIED). Rule for AGENTS.md: *derive each verification expectation from its named source frame (raw file vs derived frame), not from memory.*
