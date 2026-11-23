# 03_baseline_s2025_26_gw19_MID_max60_n5

- Generated: 2026-11-05T16:42:12 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 18; latest kickoff used: 2025-12-28T16:30:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW14-18 >= 180 (choice, dev-tested); pool size after hard filters: 75
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 19 --position MID --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Harry Wilson | Fulham | £5.8m (GW18) | 430 / 1239 | 0.20 | 0.37 | 39 | 2,296,165 selections as of GW18 (absolute count, not an ownership %) | 0.672 | - |
| 2 | Anton Stach | Leeds | £4.8m (GW18) | 450 / 1270 | 0.14 | 0.31 | 32 | 396,591 selections as of GW18 (absolute count, not an ownership %) | 0.667 | - |
| 3 | Tijjani Reijnders | Man City | £5.2m (GW18) | 324 / 1168 | 0.46 | 0.12 | 27 | 1,508,837 selections as of GW18 (absolute count, not an ownership %) | 0.519 | - |
| 4 | Ryan Gravenberch | Liverpool | £5.6m (GW18) | 450 / 1411 | 0.08 | 0.07 | 28 | 722,087 selections as of GW18 (absolute count, not an ownership %) | 0.500 | - |
| 5 | Ethan Ampadu | Leeds | £4.9m (GW18) | 442 / 1409 | 0.11 | 0.11 | 24 | 20,149 selections as of GW18 (absolute count, not an ownership %) | 0.490 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).