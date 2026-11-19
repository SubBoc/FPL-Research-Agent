# 03_shortlist_s2025_26_gw19_MID_max60_n5

- Generated: 2026-11-05T16:39:35 by `src/03_shortlist.py` (transparent attacking score (method))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 18; latest kickoff used: 2025-12-28T16:30:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW14-18 >= 180 (choice, dev-tested); pool size after hard filters: 75
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 19 --position MID --max-price 6.0 --n 5`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | score | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Tijjani Reijnders | Man City | £5.2m (GW18) | 324 / 1168 | 0.46 | 0.12 | 27 | 1,508,837 selections as of GW18 (absolute count, not an ownership %) | 0.613 | - |
| 2 | Yéremy Pino Santos | Crystal Palace | £5.8m (GW18) | 404 / 1090 | 0.27 | 0.22 | 16 | 43,516 selections as of GW18 (absolute count, not an ownership %) | 0.570 | - |
| 3 | Samuel Chukwueze | Fulham | £5.3m (GW18) | 210 / 393 | 0.13 | 0.19 | 19 | 18,964 selections as of GW18 (absolute count, not an ownership %) | 0.553 | limited recent evidence |
| 4 | Harry Wilson | Fulham | £5.8m (GW18) | 430 / 1239 | 0.20 | 0.37 | 39 | 2,296,165 selections as of GW18 (absolute count, not an ownership %) | 0.548 | - |
| 5 | Diego Gómez Amarilla | Brighton | £4.9m (GW18) | 352 / 1042 | 0.42 | 0.03 | 13 | 18,207 selections as of GW18 (absolute count, not an ownership %) | 0.545 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).