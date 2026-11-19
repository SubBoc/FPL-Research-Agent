# 03_shortlist_s2025_26_gw13_FWD_max60_n5

- Generated: 2026-11-05T16:40:07 by `src/03_shortlist.py` (transparent attacking score (method))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 12; latest kickoff used: 2025-11-24T20:00:00Z
- Interpreted position: forward; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW8-12 >= 180 (choice, dev-tested); pool size after hard filters: 9
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 13 --position FWD --max-price 6.0 --n 5`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | score | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Lukas Nmecha | Leeds | £5.0m (GW12) | 195 / 342 | 0.92 | 0.12 | 19 | 79,290 selections as of GW12 (absolute count, not an ownership %) | 1.000 | limited recent evidence |
| 2 | Junior Kroupi | Bournemouth | £4.6m (GW12) | 315 / 336 | 0.69 | 0.05 | 23 | 596,801 selections as of GW12 (absolute count, not an ownership %) | 0.591 | - |
| 3 | Norberto Bercique Gomes Betuncal | Everton | £5.2m (GW12) | 192 / 615 | 0.63 | 0.01 | 7 | 370,738 selections as of GW12 (absolute count, not an ownership %) | 0.360 | limited recent evidence |
| 4 | Callum Wilson | West Ham | £5.8m (GW12) | 246 / 416 | 0.56 | 0.01 | 23 | 51,087 selections as of GW12 (absolute count, not an ownership %) | 0.322 | limited recent evidence |
| 5 | Igor Jesus Maciel da Cruz | Nott'm Forest | £5.8m (GW12) | 310 / 411 | 0.47 | 0.02 | 10 | 84,012 selections as of GW12 (absolute count, not an ownership %) | 0.265 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).