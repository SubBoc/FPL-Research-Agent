# 03_shortlist_s2025_26_gw31_MID_max60_n5

- Generated: 2026-11-05T16:39:51 by `src/03_shortlist.py` (transparent attacking score (method))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 30; latest kickoff used: 2026-03-16T20:00:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW26-30 >= 180 (choice, dev-tested); pool size after hard filters: 75
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 31 --position MID --max-price 6.0 --n 5`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | score | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Marcus Tavernier | Bournemouth | £5.3m (GW30) | 270 / 2032 | 0.61 | 0.23 | 13 | 296,505 selections as of GW30 (absolute count, not an ownership %) | 0.770 | limited recent evidence |
| 2 | Dango Ouattara | Bournemouth | £6.0m (GW30) | 421 / 1697 | 0.12 | 0.40 | 19 | 484,570 selections as of GW30 (absolute count, not an ownership %) | 0.602 | - |
| 3 | Leon Bailey | Aston Villa | £5.5m (GW30) | 211 / 311 | 0.07 | 0.36 | 9 | 13,299 selections as of GW30 (absolute count, not an ownership %) | 0.509 | limited recent evidence |
| 4 | Crysencio Summerville | West Ham | £5.7m (GW30) | 359 / 1856 | 0.29 | 0.23 | 18 | 291,754 selections as of GW30 (absolute count, not an ownership %) | 0.496 | - |
| 5 | Samuel Chukwueze | Fulham | £5.3m (GW30) | 195 / 771 | 0.05 | 0.22 | 5 | 11,371 selections as of GW30 (absolute count, not an ownership %) | 0.483 | limited recent evidence |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).