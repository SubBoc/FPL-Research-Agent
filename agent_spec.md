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

## 6. From indicators to estimated points (proposal — to be approved BEFORE implementation)

A weighted indicator score is **not** an expected-points forecast. Before implementation, the
translation below must be approved and then implemented exactly as specified.

**Included components (proposed):**
- Appearance points from projected minutes (FPL rules: ≥60 min = 2 pts; 1–59 min = 1 pt; 0 = 0).
- Goal points from a per-90 attacking rate × projected minutes, converted at FPL position
  scoring (FWD goal 4, MID 5, DEF/GK 6).
- Assist points from a per-90 xA rate × projected minutes (3 pts, all positions).
- Clean-sheet points for DEF/GK from a team-level defensive estimate (source to be defined from
  live data; e.g. opponent-adjusted xGC or historical CS rate) × projected minutes (≥60 min:
  DEF/GK 4 pts; 1–59 min pro-rated per FPL rules; MID/FWD CS = 1 pt — include or exclude, state
  which).

**Omitted components (stated in every explanation):** bonus/BPS, saves (GK), penalty awards and
misses, cards, own goals, defensive-contribution points, ICT composites. Omission is a
documented simplification, expected to bias estimates downward for defensively productive or
bonus-prone players.

**Key assumptions (stated in every explanation):**
- Projected minutes come from recent minutes/starts plus the availability adjustment (§8);
  rotation risk is surfaced as a range or low/high scenario, not a single confident number.
- Per-90 attacking rates are treated as more stable than points but are **not** guaranteed to
  convert; historical xG "underperformance" is never read as goals being "due".
- Team clean-sheet estimates require live data the historical files do not contain; the source
  and its staleness must be displayed.

**Validation needs before any "estimated points" label is shown to users:**
1. Calibration on a **pre-disclosed historical window** of the 2025/26 data with decision dates
   that are **not** the already-seen GW25/GW31 final dates without explicit disclosure (the
   frozen dates' outcomes have already been seen; reusing them silently would be post-hoc).
2. Per-position evaluation (all four), reporting MAE/calibration of estimates vs realized
   points, plus the keep-vs-transfer decision rule's behavior.
3. A written statement that no historical clean sheets or per-90 rates guarantee future results.

**Labeling rules:** estimates are labelled "estimated points (model, assumptions listed)" —
never predicted points, never probabilities, never certainty. Do not imply historical clean
sheets guarantee future clean sheets.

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
