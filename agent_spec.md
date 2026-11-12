# agent_spec.md — target product specification

**Status: this file describes the intended product (future requirements). Nothing in it is
implemented or evaluated yet, and nothing in it was specified before the historical prototype's
results.** The completed historical prototype (`plan.md`, `results/`) remains a separate,
preserved study with its own research question, constraints and limitations; the historical
£6.0m cap belongs to that historical specification only (see §4). Created 2026-11-12 from the
owner's requirement message; it expands — and does not rewrite — the original scope.

## 1. Value proposition (proposed, not established)

> "For FPL managers considering a player replacement, we offer an explained shortlist of
> affordable, eligible alternatives using their squad context, current player evidence, and
> transparent five-gameweek points estimates."

Improving transfer decisions is a **proposed benefit to evaluate**, not an established outcome.
Historical evaluation can test recommendation performance; time savings and decision quality in
real use remain hypotheses.

## 2. Product form and delivery

- A **simple web application** the professor can obtain from the GitHub repository and run
  locally by following the README; the submission includes the report and supporting evidence.
- Runs **without requiring a Codex or OpenCode account**.
- **Any runtime language-model dependency must be explicitly proposed first**, including access
  requirements, cost, and implications for reproducibility. The default design needs none: all
  scoring and explanations are deterministic code.

## 3. Interaction flow

1. Enter an FPL team ID.
2. Import available squad information; display the **source gameweek and retrieval time**.
3. Let the user correct the imported squad and confirm missing or outdated information,
   including bank balance, free transfers, transfers already made, and relevant selling prices.
4. Let the user select **one** outgoing player.
5. Return **three ranked eligible replacements** in that player's position.
6. If fewer than three qualify, return fewer and explain why; **never silently relax
   constraints**.
7. The **full squad** is used to check transfer constraints and affordability; the user chooses
   the outgoing player. Automatic selection of outgoing players, multi-transfer combinations and
   full squad optimisation stay outside this first version.

## 4. Recommendation computation

- Rank candidates by **estimated points over the next five gameweeks**; show the
  **next-gameweek estimate separately**; compare each candidate against **keeping the outgoing
  player**.
- Affordability uses the **confirmed selling price plus available bank** (squad context).
  **Scope distinction:** the historical prototype's £6.0m (`value ≤ 60`) cap was a research
  constraint of the backtest; the target application replaces it with squad-based affordability.
  This difference must be stated wherever the two are compared.
- Input method: FPL team ID plus **editable structured inputs** (primary). Screenshot
  recognition is deferred. No FPL passwords or session cookies are requested. Do not assume
  public squad data include transfers made since the latest published deadline — surface what is
  unknown and let the user confirm it.

## 5. Position-specific indicator methods (all four positions)

- **Forwards:** xG, goals, assists.
- **Midfielders:** xG, goals, assists.
- **Defenders:** clean-sheet potential and assists, including the attacking contribution of
  wing-backs/full-backs.
- **Goalkeepers:** primarily clean-sheet potential.
- **Playing time** is accounted for across all positions. The approach stays transparent and
  proportionate.
- **The historical MID/FWD backtest does not validate these methods** for all four positions;
  any such claim requires its own evaluation.
- How these indicators become estimated points: **§6** (complete proposal awaiting owner
  approval, with official 2026/27 scoring rules, exact formulas and validation plan).

## 6. From indicators to estimated points (proposal — to be approved BEFORE implementation)

A weighted indicator score is **not** an expected-points forecast. This section proposes the
complete translation, with concrete defaults; the decisions still requiring owner input are in
§6.8. Before implementation it must be approved and then implemented exactly as specified.

### 6.1 Official scoring rules used (season 2026/27)

Source: official FPL help/rules pages — `https://fantasy.premierleague.com/en/help/rules` and the
premierleague.com explainer "FPL basics explained: Scoring points" — **accessed 2026-11-12**.
Scoring season: **2026/27** (the defensive-contribution rule, introduced in 2025/26, is
confirmed to remain for 2026/27). The historical data files are 2025/26, where the same
points table applied.

| Action | Points |
|---|---|
| Playing up to 60 minutes | 1 |
| Playing 60+ minutes (excluding stoppage time) | 2 |
| Goal — goalkeeper / defender / midfielder / forward | **10** / 6 / 5 / 4 |
| Assist | 3 (all positions) |
| Clean sheet (≥60 minutes; **no prorating**) — GK/DEF | 4 |
| Clean sheet (≥60 minutes) — MID / FWD | 1 / 0 |
| Every 3 saves (GK) | 1 |
| Penalty save (GK) / penalty miss | 5 / −2 |
| Each 2 goals conceded (GK/DEF) | −1 |
| Defensive contributions: DEF ≥10 CBIT; MID/FWD ≥12 CBIRT (clearances, blocks, interceptions, recoveries, tackles) | 2 (max once per match; GK excluded) |
| Yellow / red card / own goal | −1 / −3 / −2 |
| Bonus (top-3 BPS in a match) | 1 / 2 / 3 |

**Corrections this proposal makes to the previous §6 text** (the previous text was wrong on
these and must not be implemented):
1. **Goalkeeper goals are 10 points**, not 6. GK goal expectations must never be priced at the
   defender rate (matters little in expectation, but the constant must be correct).
2. **Clean-sheet awards are not prorated**: a player reaching 60 minutes earns the full award;
   a player with 1–59 minutes earns **0** clean-sheet points, no partial credit. The previous
   "pro-rated per FPL rules" statement was wrong.
3. **Midfielder clean sheet = 1 point, forward = 0** (previous text left this as "include or
   exclude" without the correct award values).
4. **Defensive-contribution points exist** (2 pts at the thresholds above, capped once per
   match, GK excluded) and are a deliberate include/omit decision (§6.4, D4), not an unknown.
5. **Goals-conceded deductions** (−1 per 2 conceded for GK/DEF) are part of the rules and are
   handled explicitly (§6.3, step 6).

Boundary nuance recorded for validation: the data files' `minutes` column **includes stoppage
time**, while the 60-minute award threshold officially **excludes** it. Players recorded at
exactly 90 or 60 minutes are safely above the threshold either way; edge cases near the
boundary are a known minor measurement mismatch, checked in validation.

### 6.2 What the historical data schema supports (inspected, not assumed)

The previous §6 text claimed team-level defensive estimates "require live data the historical
files do not contain". **Schema inspection of both raw files contradicts this** — the required
columns exist:

- Player defensive evidence: `clean_sheets`, `goals_conceded`, `expected_goals_conceded`,
  `clearances_blocks_interceptions`, `tackles`, `recoveries`, `defensive_contribution`, `saves`,
  `penalties_saved`, `own_goals`, `yellow_cards`, `red_cards`.
- Fixture context: `team_h_score`, `team_a_score`, `was_home`, `opponent_team`, `fixture`,
  `kickoff_time`.

So **historical defensive estimates (clean-sheet rates, conceded rates, CBIT/CBIRT rates) are
computable from the 2025/26 file alone**; no live data are needed for the *historical*
validation of this translation.

What the files genuinely do **not** contain is the **future fixture schedule** (who plays whom
in the next five gameweeks). That is a *live-API* input, and the distinction matters: historical
match evidence (rows up to a decision date) is knowable by construction of the cutoff;
**contemporaneous knowledge of future fixtures is not** — the historical validation below
therefore evaluates clean-sheet/defensive estimates using each decision date's *known*
upcoming opponents as recorded in the files' fixture rows, and the live application will use
the live fixtures feed (D1/D2 staleness guardrails apply). Historical estimates do not
retroactively gain access to information a manager would not have had; the cutoff rule
(features from `GW < d` only) is preserved.

### 6.3 The calculation (concrete default parameters in §6.7)

All features use only rows with `GW < d` (decision date d), consistent with `src/fpl_common.py`.
Per player and decision date:

**Step 0 — evidence window and minimum evidence.** Window E = the last **5 completed
gameweeks** before d (`GW d−5 … d−1`; all of the player's fixture rows in those GWs, including
0-minute rows — absence is information). **Minimum evidence: ≥180 minutes** within E.
- If <180 minutes in E, widen to the last 10 gameweeks and use that window.
- If still <180 minutes (returning from long injury, new signing), fall back to the player's
  season-to-date rates (all `GW < d`) and flag the row **low-evidence** in every explanation.
- If the player has no rows at all in the current season (mid-season signing), use the
  position-and-price-band median rate from the current season data and flag **no-history**.

**Missing-data handling:** missing xG/xA values are never imputed as 0 silently — the statistic
is dropped from the numerator while the minutes stay in the denominator (conservative), and the
affected estimate carries a "partial data" flag. Missing fixture rows in a future gameweek are
treated as blanks (0 points), never as skipped gameweeks.

**Step 1 — playing-time scenarios per upcoming fixture.** From E (or the widened window):
- Observed shares: s1 = share of matches with ≥60 min; s3 = share with 0 min.
- **p1** = P(≥60') shrunk toward the squad-regular prior: p1 = (n·s1 + k1·π1)/(n + k1),
  with n = matches in the window, **k1 = 4, π1 = 0.70**.
- Among matches not reaching 60', the sub-appearance share q = P(1–59' | <60'), shrunk with
  **k2 = 2, prior π2 = 0.85** (most non-starters in a squad come on): p2 = (1 − p1)·q.
- p3 = 1 − p1 − p2 (no appearance).
- **Availability adjustment (§8):** a *doubtful* player has p1 and p2 each multiplied by
  **0.5**, with the residual added to p3 (documented adjustment, shown as a warning;
  confirmed-unavailable players are excluded upstream). The multiplier is a crude documented
  adjustment, **not** a calibrated probability — stated as such.

Expected minutes per fixture: **E[min] = 90·p1 + 25·p2** (25' = documented expected length of a
substitute appearance; a stated default, tunable).

**Step 2 — appearance points across scenarios (not thresholded averages).**
E[appearance pts] = **2·p1 + 1·p2** per fixture. Averaging minutes first and then thresholding
is explicitly forbidden: a player with 55 average minutes is not a 1-point player.

**Step 3 — goal and assist rates (blending).**
- Recent per-90 rate: xg90_E = (Σ_E xG) / (Σ_E minutes / 90), analog for goals, xA, assists.
- Shrink each toward a prior (position-and-price-band median from the current season, `GW < d`)
  with a prior weight of **m0 = 180 minutes** (≈ two full matches):
  xg90_blend = (Σ_E xG + (m0/90)·xg90_prior) / (Σ_E minutes/90 + m0/90); same shape for
  goals90_blend, xa90_blend, assists90_blend.
- Final rates blend model and outcome: **g90 = λg·xg90_blend + (1−λg)·goals90_blend** and
  **a90 = λa·xa90_blend + (1−λa)·assists90_blend**, with **λg = λa = 0.5** by default,
  tunable only on the development dates (§6.6) within [0.3, 0.7], frozen before evaluation.
  xG/xA under- or over-performance is never read as regression "due"; blending is the honest
  treatment, not a form claim.
- Expected goal points per fixture = **g90 · (E[min]/90) · points-per-goal(position)**
  (FWD 4, MID 5, DEF 6, GK 10); assists = **a90 · (E[min]/90) · 3**.

**Step 4 — clean-sheet estimator (respects award qualification).**
- Team defensive rate d_t = goals conceded per match by the player's team, blended over the
  last **10 matches** with prior weight **m0 = 5 matches** toward the league average; opponent
  attacking rate a_o = goals scored per match by the upcoming opponent, blended the same way.
- Fixture goal expectation **λ_f = d_t · a_o / league_avg** (league_avg = league-average goals
  per team per match that season).
- **P(CS) = exp(−λ_f)**, capped to **[0.05, 0.80]**.
- Clean-sheet points per fixture = **P(CS) · p1 · award** — multiplied by p1 because the award
  requires ≥60 minutes; players with only p2 probability earn **nothing** from clean sheets
  (no prorating, per §6.1). Awards: GK/DEF 4; MID 1; FWD 0. Default scope: the CS component is
  included for **GK and DEF** (per §5); the MID 1-point award is omitted by default and listed
  as omitted (D4).
- This estimator is a **model probability** (§6.5), not a certainty; historical clean sheets
  never guarantee future ones.

**Step 5 — defensive-contribution points (optional component, D4).**
Per-match qualifying-action rate µ from the last 10 matches (CBIT for DEF: clearances + blocks
+ interceptions + tackles; CBIRT for MID/FWD: CBIT + recoveries), shrunk with m0 = 5 matches
toward the position median; actions modeled as **Poisson(µ)**; E[defcon pts] =
**2 · P(Poisson(µ) ≥ threshold)** with threshold 10 (DEF) / 12 (MID/FWD), **GK excluded**,
capped once per match (the cap is inactive at the expectation level and noted). Default:
**omitted** and listed in every explanation; if enabled (D4), it uses the same formula.

**Step 6 — goals-conceded deduction (GK/DEF; default included, D4).**
E[goals conceded per fixture] = λ_f · (E[min]/90); points = **−0.5 · λ_f · (E[min]/90)**
(−1 per 2 conceded). Only matches actually played earn/incur this; it is multiplied by the
appearance probability implicitly through E[min].

**Step 7 — fixture aggregation across five gameweeks.**
Each component is computed **per fixture**, then: a blank gameweek contributes **0** (flagged in
the explanation); a double gameweek contributes the **sum over its two fixtures**. The
five-gameweek estimate is the sum of per-fixture estimates over the next 5 gameweeks; the
next-gameweek estimate is the first gameweek only. There is no per-gameweek cap and no
assumption that a double gameweek is automatically better — heavy fixtures can lower λ_f-based
components.

**Step 8 — uncertainty (Monte Carlo, reproducible).**
Each estimate is accompanied by a simulated distribution: draw scenario (multinomial
p1/p2/p3), minutes (90 / 25 / 0), goals and assists (Poisson at the blended rates scaled by
minutes), clean sheet (Bernoulli at P(CS), only if minutes ≥ 60), conceded goals
(Poisson(λ_f·min/90)), defcon (Poisson tail) — **seed 42, 1,000 draws**; report the mean and
the **10th–90th percentile interval** per player. See §6.5 for what these probabilities mean.

**Step 9 — output semantics: selected components, not total points.**
The primary output is the **selected-components estimate**: the sum of the components included
in §6.4 — appearance + goals + assists + clean sheets (GK/DEF) + conceded deduction (if D4 on)
+ defcon (if D4 on). It is **not** an estimate of total FPL points: bonus, saves, penalties,
cards and own goals are absent, and §6.4 gives each omission's expected direction of error.
An **optional secondary figure** is the **calibrated total**: primary × a single multiplicative
calibration factor estimated on the development dates only (ratio of realized total points to
realized selected-component points, per position), displayed with a wider interval and an
explicit "rough total, wider uncertainty" label. Both are labelled model estimates; neither is
a prediction.

### 6.4 Included and omitted components (accurate directions of error)

| Component | Status | Direction of estimation error if omitted |
|---|---|---|
| Appearance points (scenario-based) | **Included** | — |
| Goal points (position-correct constants, GK = 10) | **Included** | — |
| Assist points | **Included** | — |
| Clean-sheet points, GK/DEF (4 pts, ≥60', no prorating) | **Included** | — |
| Goals-conceded deduction (GK/DEF, −1 per 2) | Included by default (D4) | If omitted: GK/DEF estimates biased **upward** (the deduction only subtracts) |
| Defensive-contribution points (2 pts, thresholds, GK excluded) | Omitted by default (D4) | If omitted: **downward** bias for tackling/defensive midfielders and block-heavy centre-backs; near-zero effect for wide attackers |
| Saves (GK, 1 per 3) and penalty saves (5) | Omitted (D8) | **Downward** bias for busy GKs; penalty-save frequency is too low to estimate per player from 5-GW windows |
| Penalty misses (−2) | Omitted | Small **upward** bias for designated takers |
| Bonus / BPS | Omitted | **Downward** bias for high-BPS players (often the same players the model likes); direction is player-specific, **not uniformly downward** |
| Cards (−1 yellow / −3 red), own goals (−2) | Omitted | Small **upward** bias (these only subtract) |
| MID clean sheet (1 pt) | Omitted by default (D4) | Small **downward** bias for ≥60'-playing MID |
| FWD clean sheet (0 pts) | Correctly absent (rule) | — |

The previous claim that "all omissions bias estimates downward" is **withdrawn** — it was wrong
for the conceded deduction and for card/own-goal omissions (which bias upward), and
player-specific for bonus. Every explanation states which components are missing and the
per-component direction above, so the user can judge the sign of the error for the specific
player.

### 6.5 Model probabilities and honest uncertainty

- All probabilities in this section (p1/p2/p3, P(CS), Poisson tails) are **model probabilities
  with stated estimation procedures** — frequency estimates shrunk toward documented priors, or
  parametric models (Poisson) fit on documented windows. They are not frequencies presented as
  truths, and not bookmaker-style calibrated probabilities (their calibration is itself
  evaluated in §6.6, e.g. Brier scores).
- Uncertainty is reported as a **simulated 10th–90th interval** (§6.3 step 8), not suppressed
  into a single number. Honest uncertainty is a requirement, not a wording choice: the
  distinction between the words "estimated" and "predicted" is **not** treated as sufficient
  protection on its own.
- Labeling: outputs are labelled "model estimate (assumptions listed)" with the interval shown.
  No output is labelled certain, and historical clean sheets or per-90 rates are never
  presented as guaranteeing future results.

### 6.6 Validation plan (before any estimate is shown to users)

- **Development dates (tuning):** decision dates **GW8, GW14, GW20** of 2025/26 — λg/λa, priors
  and any thresholds may be tuned on these dates only. These are *not* the historical study's
  dev dates (7/13/19), and the historical study's final dates (25/31) are not used for tuning.
- **Evaluation dates (frozen before the first evaluation run):** **GW10, GW16, GW22, GW28,
  GW34** — each window covers d…d+4, so the last window ends at GW38. No parameter may be
  changed after seeing evaluation results; any post-hoc change must be logged as such.
- **GW25/GW31 disclosure (preserved):** the outcomes of the historical study's final dates
  GW25 and GW31 **have already been seen** during the historical stage. They are excluded from
  the windows above; if they are ever used anywhere, that use must carry an explicit
  already-seen disclosure. The historical decision dates 7/13/19/25/31 are not silently
  recycled as new decision dates.
- **Baseline:** **recent 5-gameweek actual points ÷ price** (the historical study's baseline
  family), applied to **identical pools and eligibility** as the method, top-3 per position and
  date. The historical £6.0m cap is not reused (§4 scope distinction); pools are defined by the
  same affordability rule as the application.
- **Per-position error and calibration (all four positions):** MAE of 5-GW estimates vs
  realized points; mean bias (over- vs under-estimation); calibration table (estimates binned
  into deciles vs mean realized points); **Brier score** for next-fixture starter probability
  (p1 vs actual ≥60 minutes) and for P(CS) vs actual clean sheets (GK/DEF). Goalkeepers and
  defenders are validated on their own data — **the historical MID/FWD backtest provides no
  evidence for them**.
- **Recommendation-performance checks:** for each evaluation date/position, compare the
  subsequent points of the method's top-3 against the baseline's top-3 and against the
  outgoing player kept (keep-value comparison); record how often the keep-threshold (§6.7)
  correctly declines transfers that would have lost points. Report win/loss counts with dates,
  not averages alone.
- Every number above comes from a `results/` file produced by a named script, per AGENTS.md.

### 6.7 Defaults and tradeoffs (concrete)

| Parameter | Default | Tradeoff |
|---|---|---|
| Evidence window | last 5 GWs (widen to 10 if <180 min) | Short = responsive to rotation; long = stable but stale. 5 matches the baseline's window, keeping comparisons fair |
| Minimum evidence | 180 min in window | Lower = more noisy rates; higher = more no-history fallbacks |
| Minutes shrinkage | k1 = 4, π1 = 0.70; k2 = 2, π2 = 0.85 | Strong shrinkage protects against 2–3-match hot streaks; it also dilutes real rotation news |
| Doubtful multiplier | ×0.5 on p1, p2 | Crude but documented; must not masquerade as a calibrated probability |
| Sub-appearance minutes | 25' | Understates late 60'+ cameos, overstates brief cameos; simple and stated |
| Goal/assist blend | λg = λa = 0.5, tunable [0.3, 0.7] on dev dates only | 0.5 hedges between xG stability and finishers' conversion; tuning on dev dates only keeps the eval clean |
| Rate prior weight | m0 = 180 min | ≈ 2 matches of prior; small enough to react within ~4 matches |
| CS estimator | exp(−λ_f), blended over 10 matches (m0 = 5), capped [0.05, 0.80] | Poisson form is simple and inspectable; the cap prevents extreme single-fixture CS beliefs |
| Defcon model | Poisson ≥10 (DEF) / ≥12 (MID/FWD) | Simple; ignores opponent difficulty of defensive actions (documented simplification) |
| Uncertainty | MC seed 42, 1,000 draws, 10th–90th pct | Reproducible and cheap; percentiles are stable to ±1 point at this draw count |
| Keep-vs-transfer threshold | Transfer only if 5-GW estimate exceeds the outgoing player's by **+2** points (next-GW difference shown when within ±1) | Conservative default favors "keep" on close calls; tunable by owner (D6) |

### 6.8 Decisions requiring owner input (no placeholders remain)

- **D1 — λg/λa:** keep the 0.5 default, or allow dev-date tuning within [0.3, 0.7]?
  (Recommendation: tune on dev dates, freeze before evaluation.)
- **D2 — m0 = 180** prior minutes for rates and 5-match prior for CS/defcon: accept, or change?
- **D3 — primary output:** selected-components estimate (recommended), with calibrated total as
  optional secondary — or the reverse?
- **D4 — conceded deduction and defcon:** conceded deduction included by default (recommended);
  defcon omitted by default (recommended) or included for all outfield positions?
- **D5 — doubtful multiplier 0.5:** accept, or a different documented adjustment?
- **D6 — keep-threshold:** +2 points (5-GW) with ±1 next-GW display, or another rule?
- **D7 — evaluation windows:** GW10/16/22/28/34 as frozen eval dates and GW8/14/20 as dev
  dates — accept?
- **D8 — goalkeeper saves/penalty saves omitted:** accept the downward GK bias (recommended,
  with the bias displayed), or add a simple saves component (1 pt per 3 saves at the blended
  rate)?

## 7. Transfer penalties

- **Disabled by default.** Considered only when the user explicitly opts in.
- When enabled: show and subtract the applicable points penalty in the transfer-vs-keep
  comparison.

## 8. Availability

- **Exclude** players confirmed unavailable.
- **Allow doubtful** players with a clear warning and a **documented adjustment** to expected
  playing time.
- An availability flag is not treated as a precise probability without justification.

## 9. Explanation requirements

For each recommendation, show:

- Rank, player, club, position, purchase price.
- Estimated five-gameweek points and next-gameweek points.
- Comparison with keeping the outgoing player, including any opted-in transfer penalty.
- The main numerical evidence supporting the recommendation.
- Why it ranks above the alternatives.
- Playing-time and availability risks, assumptions, and uncertainty.
- Data timestamps and relevant limitations.

Explanations must **follow from the computed evidence**. Do not invent qualitative claims about
form, tactics, injuries or starting certainty. **"Keep your existing player" is a valid
conclusion** when the estimated improvement does not justify a transfer; close or uncertain
comparisons are explained as such.

## 10. Application modes

- **Live mode:** current performance history, prices, fixtures and availability. **Performance
  data ending at GW6 are insufficient** for current recommendations; history must be refreshed
  together with prices and fixtures. Display snapshot gameweek and retrieval time; warn on
  staleness.
- **Saved-demo mode:** clearly labelled, using a **dated snapshot** and an example squad so the
  professor can test the app without an FPL account or internet access. Reference outputs and
  verification instructions accompany the saved demo.

## 11. Data integrity guardrails (carried from the taxonomy)

- Display the source gameweek and retrieval time of every import; refuse or clearly flag stale
  snapshots.
- Use `fpl_data_taxonomy.json` field definitions and checks; report unresolved data issues
  rather than guessing corrections.
- Never modify `data/raw/`; snapshots and derived data live elsewhere.

## 12. Explicit non-goals for the first version

Automatic outgoing-player selection; multi-transfer combinations; squad optimisation, captaincy
or chips; screenshot recognition; other leagues; previous-season player features; age bonuses;
any paid service.

## 13. Acceptance criteria (for the professor's local run)

1. Clone → follow README → the app starts locally without external accounts.
2. Saved-demo mode works offline and matches its shipped reference outputs.
3. With a team ID, the app imports a squad, shows timestamps, allows correction, and returns up
   to three ranked, explained replacements (or fewer, with reasons).
4. Explanations reference only computed evidence; penalty logic appears only when opted in;
   "keep" is reachable and explained.
