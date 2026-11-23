# Data README

Describes every file in `data/raw/` as used by the scripts in `src/`. Written for a Business Analytics reader; numbers quoted here are evidenced by `results/02_data_audit.md` and `results/10_verification_report.md`.

## Files

| File | Season | Coverage | Rows | sha256 (prefix) |
|---|---|---|---|---|
| `fpl_25_26_all gw_merged.csv` | 2025/26 | GW1–38, kickoffs 2025-08-15 → 2026-05-24 (complete season) | 29,757 | `0d09f1f1cb1b5520` |
| `fpl_26_27_merged (up to gw 6).csv` | 2026/27 | GW1–6, kickoffs 2026-08-21 → 2026-10-12 (partial; stale by download date) | 3,883 | `0582c8e138db90af` |

Both files have 46 identical columns. Observation unit: **one row per player (`element`) per fixture played**, aggregated to the fixture by the exporter. Key caveat: a player in a *double gameweek* has TWO rows with the same `GW` and different `fixture`; only fully-identical rows (same fixture AND same stats = rescrapes) are duplicates (20 in 25/26; 0 in the GW1–6 file).

Identity: `element` ↔ `name` is 1:1 **within each season file** (verified, check C2). Never assume `element` identifies the same person across seasons or files.

## Columns (units and meaning)

- `name`, `position` (GK/DEF/MID/FWD), `team` (20 clubs, short names): identity, constant per element within a season.
- `element`: FPL numeric player id; stable within a season.
- `GW`, `round`: gameweek number; verified identical in all rows.
- `fixture`: numeric fixture id; distinct per match (this is what distinguishes a real double gameweek from a duplicate row).
- `kickoff_time`: match kickoff (UTC ISO). Row-level timing; earliest/latest per file above. Postponed matches appear under the gameweek in which they were actually played (`round` follows actual play, per the exporter's construction; contrast with `fixture` id which is the original pairing).
- `minutes`, `starts`: appearance facts (0–90). 3,136 rows in 25/26 have `minutes>0` but `starts=0` (sub-appearances; raw-file count — 3,132 remain in the loaded frame after the identical-only rescrape dedup, since 4 exact-copy rows sit inside the duplicate pairs). No rows have `starts=1` with `minutes=0`.
- `xP`: FPL's published expected-points snapshot. **EXCLUDED from all analyses** by approval decision (timing uncertainty).
- `expected_goals` (xG), `expected_assists` (xA), `expected_goal_involvements` (xGI), `expected_goals_conceded`: per-fixture values in **goal-equivalent counts**; both files verified fully numeric (no Excel date corruption — see Validation below).
- `goals_scored`, `assists`, `own_goals`, `saves`, `penalties_saved`, `penalties_missed`, `yellow_cards`, `red_cards`, `bonus`, `bps`: counting fantasy statistics per fixture.
- `goals_conceded`, `clean_sheets`: team-conceding facts attributed per player per fixture.
- `total_points`: FPL fantasy points earned in the fixture. This is the outcome variable for evaluation windows.
- `influence`, `creativity`, `threat`, `ict_index`: composite FPL index scores (not used v1).
- `value`: **player price at that gameweek in GBP 0.1m units** (25/26 range 37–151). Price = value/10 in £m. Verified to move for 600 players in 25/26.
- `selected`: **absolute number of managers owning the player at that gameweek** (25/26 max 9,515,178). NOT an ownership percentage; no denominator exists in these files, so true ownership-% is unavailable (checks D3).
- `transfers_balance`, `transfers_in`, `transfers_out`: net transfer flows per gameweek (not used v1).
- `was_home`: home/away flag.
- `team_a_score`, `team_h_score`: final match scores.
- `modified`: exporter provenance flag.
- `clearances_blocks_interceptions`, `defensive_contribution`, `recoveries`, `tackles`: defensive-action counts (not used v1).

## Gameweek inventory notes (25/26)

- Rows per gameweek: 582–1,077. High rows = partial double gameweeks (409 player-gameweeks have 2 distinct fixtures, 171 with minutes>0).
- **Blank/partial gameweeks: GW31 and GW34** (fewer than 20 teams have a fixture). Decision dates and outcome windows account for these by treating missing player rows as 0 minutes/0 points for that GW.
- 20 fully-identical rows (10 pairs) are rescrapes; scripts drop exactly these and nothing else.

## Validation performed

- Numeric dtype guard on all statistic columns at every load (`src/fpl_common.py`), prompted by Excel-locale display corruption (e.g. `0.21` shown as "Feb 21" in Excel with German locale). Files verified clean: 0 non-parsable values (suite check C1, taxonomy V-003). **Do not open raw files in Excel and save them.** A locale-safe Excel import procedure is in `notes/human_checks.md`.
- Known-answer aggregation with synthetic double gameweek + zero-minute rows (check C4).
- Cutoff/leakage checks (C7, C8): features at decision date d use only rows with `GW < d`; tampering with all future rows leaves shortlists identical.

## Limitations

- No historical ownership percentages; `selected` counts are context only.
- The 26/27 file **fails taxonomy check V-005** (`transfers_balance == transfers_in − transfers_out`) on 2 GW2 rows; the transfers columns are unused in v1, so no historical result is affected. Evidence: `results/11_taxonomy_v005_evidence.md`. Resolution deferred to the live stage; no data values were changed.
- No historical future-fixture data; live fixtures only from the FPL API in the live stage.
- 2026/27 file stops at GW6 and is stale relative to the current date; live stage must refresh performance history together with prices and fixtures.
- `xP` timing semantics unverified → excluded by decision.
