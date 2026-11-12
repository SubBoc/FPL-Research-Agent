# Plan

Project: FPL hidden-gem recommendation agent (historical prototype). Status and approved changes are logged at the bottom.

## Question

Can a transparent current-season xG/xA method identify budget midfielders and forwards who subsequently outperform a recent-points-per-price baseline?

## Theory

Underlying attacking performance (xG/xA per 90) is more stable than fantasy points, so a shortlist built from recent per-90 xG/xA should find underpriced players whose subsequent points beat a baseline that ranks by recent points divided by price. A price cap makes the comparison about value picks, not stars.

## Test

Historical evaluation on the 2025/26 FPL merged dataset (`data/raw/fpl_25_26_all gw_merged.csv`), both approaches under identical constraints (position MID or FWD, price ≤ £6.0m i.e. `value ≤ 60` inclusive, N = 5, same eligibility, same decision dates). Outcome windows are the 5 gameweeks after each decision date.

## Result that would prove me wrong

The method's mean subsequent five-gameweek points ≤ the baseline's on the final decision dates (GW25, GW31), or the method's scores are dominated by low-minutes substitutes promoted by a sampling artifact. Results are interpreted strictly as observed higher/tie/lower performance on two dates — a limited demonstration, not proof of general superiority.

## Frozen specification (before any final evaluation outcome)

- Dataset: 25/26 merged season, 29,757 rows, sha256 prefix `0d09f1f1cb1b5520`. `xP` column excluded (timing uncertainty).
- Identity: `element` (1:1 with `name` within the season; no cross-season ID matching in v1).
- Decision dates: development GW7, GW13, GW19; final evaluation GW25, GW31. One run per position per date.
- Everything about GW d uses only rows with `GW ≤ d-1` (completed information at decision time).
- Historical availability: a player is eligible only if rows exist for them in `GW ≤ d-1` (they were in the game by then). Player universe is NOT taken from end of season.
- Historical price: `value` (£0.1m units) from the player's most recent row with `GW ≤ d-1`. If that row is not GW `d-1`, the price is labeled an approximation (stale-by-blank-gameweek). No future prices.
- Historic selection count (`selected`) is reported as context with its gameweek date; it is the absolute FPL selection count, NOT an ownership percentage, and is not divided by any total. Ownership is omitted from the score.
- Recency window: L = 5 completed gameweeks (`d-5 … d-1`).
- Eligibility (hard): position MID or FWD; `value ≤ max`; minutes over the window ≥ 180 (a judgement choice, to be tested in development across alternative thresholds; players excluded by it are counted and explained; selection must not be read as a strong prediction for such small samples).
- Per-90 values: 90 × aggregate ÷ aggregate minutes; zero minutes → missing, never zero-imputed; a missing component contributes 0 to the score and raises an evidence warning. No aggregation before summation artifacts: double gameweeks are summed per fixture; fully-identical rescrape rows are dropped first (see mistakes.md Mistake 1).
- Score: min–max normalised within the FINAL constrained pool (constant columns contribute 0). Contribution = weight × normalised value; missing value → 0 with warning.
- Weights (provisional judgement choices, not learned): xG/90 recent 0.35; xA/90 recent 0.25; xG/90 season-to-date 0.20; xA/90 season-to-date 0.20. Any changes: development dates only, documented here, frozen before final runs.
- Tie-break: higher recent minutes, then player name (baseline: higher recent points, then name).
- Output label: "score" only — never predicted points or probabilities. High per-90 scores do not guarantee high total points; playing-time reliability prompts are printed with the interpretation.
- Fixtures: no historical future-fixture reconstruction. Live fixtures come only from the FPL API in the live stage.
- Baseline: Σ total_points over the same recent window ÷ `value` (points per £0.1m; per-£1m reported in evaluation), identical pool and top-N.
- Outcome metric (primary): mean total_points per selected player over `GW d … d+4`; missing gameweek rows count 0 points (player not removed post-selection). Secondary: subsequent points per £1m at selection-time price.
- Independence caveat: outcome windows do not overlap between decision dates, but recurring players and teams are shared across runs, so runs are dependent in the ordinary sense.

## Verification plan

Automated checks live in `src/10_checks.py`, results in `results/10_verification_report.md`, statuses GREEN / RED / UNVERIFIED per check. Highlights: known-answer aggregation (synthetic mini-dataset with a double gameweek and a zero-minute row); independent recomputation of the `src/01` top-ten-xG output from raw data via a different code path; eligibility boundary inclusive at `value = 60` and exclusive above; empty/unmatched constraints fail loudly without relaxation; cutoff enforcement (features identical when recomputed through an independent `GW < d` mask); **leakage test**: tamper with all rows `GW ≥ d` (scale `total_points`, inflate `expected_goals`) and confirm the pre-GW-d shortlist is byte-identical. Live-API checks (schema validation, staleness) are deferred to the live stage and marked as such rather than manufactured.

Manual claims for the user, each with exact source columns, status UNVERIFIED until checked by hand (open the CSV in Excel read-only and do NOT save it — German-locale Excel turns `0.21` into "Feb 21"; see mistakes.md):
`data/raw/fpl_25_26_all gw_merged.csv`; column A = `name`, column M = `expected_goals`, column Q = `goals_scored`.
1. `=SUMIF(A:A,"Erling Haaland",M:M)` → expect 25.5 (season xG, from `src/01_top10_xg.py`).
2. `=SUMIF(A:A,"Erling Haaland",Q:Q)` → expect 27 (season goals).
3. `=COUNTIF(A:A,"Erling Haaland")` → expect 38 rows (36 gameweeks played + GW33 and GW36 double gameweeks).

Status update (2026-11-12): the owner manually checked the 2025/26 top-ten-xG output
(`results/01_top10_xg_25_26.csv`) and found it correct — recorded as M2 (VERIFIED) in the suite,
scope in `notes/human_checks.md`. The three formula checks above (M1) remain UNVERIFIED — the
owner has not confirmed performing them. The owner has NOT recomputed the evaluation headline
(method 13.60 vs baseline 12.90), which therefore also remains UNVERIFIED. A locale-safe Excel
import procedure is in `notes/human_checks.md`.

## Model calls

- Analysis agent: OpenCode, GLM-5.3 Flash Free (opencode provider, free tier; exact model version metadata unavailable) — sessions on 5 and 6 Nov 2026. No model calls are required inside the numerical pipeline; scoring and evaluation are pure pandas.
- 2026-11-12: model-call logging has begun (`notes/model_call_log.md`); the harness registry confirms the id `opencode/glm-5.3-flash-free`. Disclosed gap: the 5–6 Nov sessions have no saved prompts/outputs/logs; knowledge of them is limited to what plan.md, data/README.md and the handoff record.

## Approved changes log

- 2026-11-05: Layout created; directory mirrors brief. (agent-assisted)
- 2026-11-05: `src/01_top10_xg.py` produced season top-10 xG; dedup error found and fixed (mistakes.md Mistake 1).
- 2026-11-06 (approval): Historical prototype approved with revisions. Registered decisions: ownership omitted from score, `selected` counts reported as context only; revised question (above); historical prices from latest completed row with approximation labeling; availability from `GW ≤ d-1` rows; minutes threshold 180 over the recent window replacing "270 SOT or 90 recent"; no historical future-fixture reconstruction; evaluation dates dev {7,13,19} / final {25,31}; interpreted as higher/tie/lower observed performance; dependence caveat corrected (shared players/teams, not nil); leakage test added; thresholds tested on dev dates only.
- 2026-11-06 (freeze): specification above frozen; final evaluation runs must use exactly this spec.
- 2026-11-06 (stage 1 done): `src/02_profile_data.py` audit saved to `results/02_data_audit.md` + per-GW inventories in `data/derived/`; `data/README.md` written.
- 2026-11-06 (stages 2-3 done): `src/fpl_common.py`, `src/03_shortlist.py` (method + baseline CLI), `src/04_evaluate.py`, `src/05_run_evaluation.py`, `src/10_checks.py`. All 20 shortlist/baseline per-date-position outputs saved in `results/`; dev threshold sensitivity saved (frozen floor = 180 kept); frozen evaluation verdict: method 13.60 mean subsequent points vs baseline 12.90 on final dates GW25/GW31 (higher OBSERVED performance; limited two-date demonstration, dev dates ran the other way). Verification: 14 GREEN, 0 RED, 4 UNVERIFIED (D1-D2 live stage deferred, D3 ownership-% out of scope, M1 user Excel checks pending).
- 2026-11-12 (owner verification): the owner manually checked the 2025/26 top-ten-xG output (`results/01_top10_xg_25_26.csv`) and found it correct (suite row M2, VERIFIED; exact scope in `notes/human_checks.md`). Owner-observed Excel date display of some xG entries classified as an import/display artifact (raw tokens verified numeric by C1/V-003); not counted as an agent analytical failure. The M1 formula checks and the headline recomputation remain UNVERIFIED by owner instruction.
- 2026-11-12 (freeze-chronology discrepancy, documented — dates NOT changed): the evaluation outputs are stamped 2026-11-05 16:33–16:42 (embedded "Generated:" stamps and filesystem mtimes), the approval/freeze entries above are dated 2026-11-06, and git shows no commits between 2026-11-05 14:27 (initial commit containing a 25-line plan.md without the frozen-specification section) and 2026-11-12. **Freeze-before-final-outcome is therefore UNVERIFIED from the preserved record, and final outcomes have already been seen.** The 2026-11-06 freeze entry above is retained verbatim; if contemporaneous evidence (e.g. session history) resolves the ordering, record it with its source in a new entry. Until then, any specification revision must be disclosed as post-hoc and evaluated as such.
- 2026-11-12 (dev-underperformance wording corrected): the method was below the baseline on **dev-date averages** at every tested minutes threshold (90/120/180/270 in `results/05_dev_threshold_sensitivity.csv`); per-date exceptions exist at the frozen 180 floor — GW7 MID (method 17.8 vs 16.6) and GW13 FWD (9.4 vs 8.8) where the method was equal or higher. The 2026-11-06 entry above ("dev dates ran the other way") is retained verbatim; this entry is the precise statement.
- 2026-11-12 (repair stage, authorized): documentation and verification repairs only; historical shortlists/evaluation outputs preserved and NOT rerun; `data/raw/` untouched; nothing committed. (a) Scope expansion recorded separately: `agent_spec.md` created as the TARGET product spec (web app, four positions, squad context, estimated points, live + saved-demo modes) — future requirements, not retroactive history. (b) C1 replaced (was vacuous; archived in `results/archive/2026-11-12_pre_repair/`; mistakes.md Mistake 5) and taxonomy checks V-001…V-011, sample-scope V-002, deferred V-012, and timing check T-001 wired per `notes/taxonomy_rule_status.md`; enforcing checks changed no data/scoring/eligibility/missing-value treatment. (c) V-005 evidence saved (`results/11_taxonomy_v005_evidence.md` + `11_v005_26_27_mismatches.csv`): 26/27 fails on 2 GW2 rows; columns unused in v1; no historical result affected. (d) T-001: internal cutoff consistency holds at all five decision dates (kickoffs of used rows precede the first GW-d kickoff); this documents internal consistency only, not provenance/availability before historical deadlines. (e) Full suite re-run after each check change: **23 GREEN, 1 RED (V-005, scope-limited), 6 UNVERIFIED, 1 VERIFIED (M2)**; two check-authoring false REDs fixed and recorded (mistakes.md Mistake 6). (f) `data/fpl_data_taxonomy.json` path reference in AGENTS.md corrected to the project root. (g) Model-call logging started (`notes/model_call_log.md`). (h) Guided-vs-autonomous protocol drafted, not executed (`notes/comparison_protocol.md`).
- 2026-11-12 (agent_spec.md §6 revised, awaiting owner approval — documentation only; no engine implemented, no live data, no historical outputs touched): §6 rewritten per owner instructions. (a) Scoring rules corrected to official 2026/27 (source `https://fantasy.premierleague.com/en/help/rules` + premierleague.com explainer, accessed 2026-11-12): GK goals **10 pts** (was wrongly 6); clean sheets **no prorating** below 60' (full award at ≥60', zero otherwise); MID CS 1 / FWD 0; conceded deduction −1 per 2 (GK/DEF); defcon 2 pts (DEF ≥10 CBIT, MID/FWD ≥12 CBIRT, GK excluded). Corrections listed explicitly in §6.1. (b) Complete calculation specified (§6.3): 5-GW evidence window with 180-min minimum evidence and widening/no-history fallback; missing-data policy (drop stat from numerator, keep minutes, flag); playing-time scenarios p1/p2/p3 via shrinkage (k1=4/π1=0.70; k2=2/π2=0.85) with doubtful ×0.5; appearance points across scenarios (2·p1+1·p2, not thresholded averages); blended rates g90 = 0.5·xg90 + 0.5·goals90 (λ tunable [0.3,0.7] on dev dates only, m0=180 min prior weight); clean-sheet estimator P(CS)=exp(−λ_f) from blended team-def × opp-att rates over 10 matches (m0=5), capped [0.05,0.80], multiplied by p1 to respect the ≥60' award qualification; optional conceded deduction and Poisson-threshold defcon; fixture-level sums with blanks→0 and doubles summed; Monte-Carlo uncertainty (seed 42, 1,000 draws, 10th–90th pct). (c) Schema inspection recorded (§6.2): the historical files DO contain the columns needed for historical defensive estimates (clean_sheets, goals_conceded, team scores, opponent_team, CBIT/recovery columns, xGC) — the earlier "unavailable data" claim withdrawn; only the future fixture schedule is absent, with match evidence vs contemporaneous fixture knowledge distinguished. (d) Included/omitted table (§6.4) with per-component bias directions; the "all omissions bias downward" claim withdrawn (conceded deduction and cards/own goals bias upward if omitted; bonus is player-specific); output semantics defined as selected-components estimate, with optional calibrated total (§6.3 step 9). (e) Model probabilities defined with estimation procedures and simulated intervals (§6.5); the estimated/predicted wording distinction alone is not treated as sufficient. (f) Validation plan (§6.6): dev dates GW8/14/20, frozen eval dates GW10/16/22/28/34 (GW25/31 already-seen disclosure preserved; historical dates 7/13/19/25/31 not recycled); baseline = recent 5-GW points ÷ price on identical pools; per-position MAE/bias/calibration/Brier (incl. starter probability and CS calibration); recommendation-performance checks incl. keep-threshold behavior. (g) Defaults-and-tradeoffs table (§6.7) and owner decisions D1–D8 (§6.8) replacing all placeholders. §5 gained a pointer to §6.
