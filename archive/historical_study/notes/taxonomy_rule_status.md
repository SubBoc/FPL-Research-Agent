# Taxonomy rule status — `fpl_data_taxonomy.json` v1.0 (inspected before enforcement, 2026-11-12)

Authorized repair stage: each taxonomy rule was inspected and given a status **before** being
enforced. Enforcing these checks changed **no data values, no scoring, no eligibility, no
missing-value treatment**. Live statuses (GREEN/RED/UNVERIFIED/VERIFIED) are in
`results/10_verification_report.md`; this file records the design decision per rule.

Status vocabulary here: **IMPLEMENTED** (running check in `src/10_checks.py`, id in brackets) ·
**DEFERRED** (moved to a later stage, named) · **CLARIFICATION** (cannot be decided from the two
files alone; needs supplier/professor input).

| Rule | Requires | Status | Evidence / note |
|---|---|---|---|
| V-001 | Exact 46-column coverage | IMPLEMENTED (V-001) | Both files 46/46 labels, none missing/extra. |
| V-002 | Raw/parsed alignment of the 2 pasted sample rows | CLARIFICATION (sample-scope) | The rule was written for the professor's pasted sample, not the files; the full files are covered by V-001 + C1/V-003. Marked UNVERIFIED in the suite by scope. |
| V-003 | Numeric fields parse without date interpretation | IMPLEMENTED (via C1) | Raw-token parsing of all 40 numeric-target columns in both files: 0 non-parsable tokens. This is also the replacement for the vacuous old C1 (mistakes.md Mistake 5). |
| V-004 | round == GW on every row | IMPLEMENTED (V-004) | 0 violations in both files. |
| V-005 | transfers_balance == transfers_in − transfers_out | IMPLEMENTED (V-005) | **RED**: 25/26 passes (0/29,747 loaded rows); 26/27 fails (2/3,883 rows, both GW2: element 166 Nicolas Jackson, element 28 Emiliano Martínez). Evidence incl. affected rows: `results/11_taxonomy_v005_evidence.md`, `results/11_v005_26_27_mismatches.csv`. Columns unused in v1 → no historical result affected; no data changed; resolution deferred to live stage. |
| V-006 | abs(xGI − xG − xA) ≤ 0.02 | IMPLEMENTED (V-006) | 0 violations in both files; max deviation 0.01. |
| V-007 | season+element+fixture unique; investigate duplicates before dropping | IMPLEMENTED (V-007) | 25/26: 20 duplicate rows form exactly 10 fully-identical pairs (rescrapes); no distinct information lost by identical-only dedup; 0 key collisions afterwards. 26/27: 0 duplicates. Reconciles the candidate key with the observed rescrapes. |
| V-008 | Documented types and limits | IMPLEMENTED (V-008) | 0 violations per bound (minutes ≤ 90 per fixture row, starts ∈ {0,1}, value ≥ 1, selected ≥ 0, bonus ≤ 3, position values, transfers ≥ 0, ids ≥ 1, total_points integer-valued). |
| V-009 | Shared fixture consistency (kickoff_time, scores) | IMPLEMENTED (V-009) | 0 fixtures with inconsistent kickoff or scores in either file. |
| V-010 | Participation interpretation (starts=0 & minutes>0 valid; never removed) | IMPLEMENTED (V-010) | Sub-appearance rows preserved: 3,136 raw (25/26) → 3,132 in the loaded frame (4 exact-copy rows inside the rescrape pairs); 533 raw = loaded (26/27). No starts=1 & minutes=0 rows. |
| V-011 | Check market/xP snapshots across same-player same-GW rows before aggregating | IMPLEMENTED (V-011) | 409 multi-row player-GWs (25/26): value/selected/xP identical across rows → the last-row price choice in `build_features` is immaterial. 26/27: no multi-row player-GWs (GW1–6 only). |
| V-012 | defensive_contribution definition vs qualifying actions | DEFERRED | Needs supplier documentation; not decidable from the two files; column unused in v1 scoring. Marked UNVERIFIED in the suite. |

Other taxonomy elements:

- **DQ-001** (missing requested row): informational, documented in the taxonomy itself.
- **DQ-002 / DQ-003** (date-like tokens "01. Aug"/"02. Jun"): **RESOLVED with evidence** — these
  tokens come from the professor's pasted table (Excel display), not from the files; both raw
  files parse fully numeric (C1/V-003: 0 non-parsable tokens). The mitigation stands: never
  open-and-save raw CSVs from Excel; locale-safe import procedure in `notes/human_checks.md`.
- **row_model candidate key** (element+fixture): reconciled by V-007 above.
- **parsing_policy**: implemented in code as strict numeric-parsing guards (C1/V-003) plus the
  `load_season` dtype asserts; "missing ≠ zero" honored by `per90` (0 minutes → NaN, never
  zero-imputed, C3/C5). Outcome-window missing rows → 0 points is a frozen **analysis policy**
  (plan.md), documented and applied uniformly — not a silent repair.
- **schema_drift**: detected by V-001 (missing/extra columns fail the check).
- **prediction_guardrails**: historical cutoff (features from `GW < d` only) implemented in
  `src/fpl_common.py` and verified by C7 (independent path), C8 (tamper test), C14 (price
  cutoffs); `xP` excluded by approval decision; chronological evaluation windows (no random
  splits). **Live guardrails (snapshot validation, staleness refusal) are D1/D2, deferred to the
  live stage.**
- **Timing/availability distinction**: new check **T-001** verifies *internal* consistency — every
  row used at decision d (GW ≤ d−1) kicked off before the first GW-d kickoff (verified for d =
  7/13/19/25/31, all consistent). This does **not** prove that the merged export existed, or that
  its content was knowable, before any historical deadline — export provenance is unverified and
  remains a documented assumption (plan.md, handoff). The two claims are kept separate by design.
