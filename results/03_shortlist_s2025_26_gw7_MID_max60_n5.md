# 03_shortlist_s2025_26_gw7_MID_max60_n5

- Generated: 2026-11-05T16:39:19 by `src/03_shortlist.py` (transparent attacking score (method))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 6; latest kickoff used: 2025-09-29T19:00:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW2-6 >= 180 (choice, dev-tested); pool size after hard filters: 74
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 7 --position MID --max-price 6.0 --n 5`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | score | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Yéremy Pino Santos | Crystal Palace | £6.0m (GW6) | 220 / 220 | 0.45 | 0.18 | 8 | 14,086 selections as of GW6 (absolute count, not an ownership %) | 0.768 | limited recent evidence |
| 2 | David Brooks | Bournemouth | £5.0m (GW6) | 287 / 370 | 0.22 | 0.35 | 12 | 47,888 selections as of GW6 (absolute count, not an ownership %) | 0.703 | limited recent evidence |
| 3 | Dango Ouattara | Bournemouth | £6.0m (GW6) | 289 / 289 | 0.43 | 0.09 | 19 | 73,897 selections as of GW6 (absolute count, not an ownership %) | 0.628 | limited recent evidence |
| 4 | Yankuba Minteh | Brighton | £5.9m (GW6) | 435 / 503 | 0.31 | 0.20 | 26 | 167,563 selections as of GW6 (absolute count, not an ownership %) | 0.615 | - |
| 5 | Carlos Henrique Casimiro | Man Utd | £5.5m (GW6) | 182 / 246 | 0.48 | 0.02 | 9 | 23,764 selections as of GW6 (absolute count, not an ownership %) | 0.543 | limited recent evidence |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).