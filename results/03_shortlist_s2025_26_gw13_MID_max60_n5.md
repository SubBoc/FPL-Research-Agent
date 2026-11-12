# 03_shortlist_s2025_26_gw13_MID_max60_n5

- Generated: 2026-11-05T16:39:27 by `src/03_shortlist.py` (transparent attacking score (method))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 12; latest kickoff used: 2025-11-24T20:00:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW8-12 >= 180 (choice, dev-tested); pool size after hard filters: 68
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 13 --position MID --max-price 6.0 --n 5`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | score | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Yéremy Pino Santos | Crystal Palace | £5.8m (GW12) | 302 / 609 | 0.11 | 0.27 | 14 | 18,471 selections as of GW12 (absolute count, not an ownership %) | 0.554 | - |
| 2 | Tomáš Souček | West Ham | £5.7m (GW12) | 229 / 460 | 0.83 | 0.01 | 23 | 38,340 selections as of GW12 (absolute count, not an ownership %) | 0.550 | limited recent evidence |
| 3 | Marcus Tavernier | Bournemouth | £5.5m (GW12) | 450 / 946 | 0.31 | 0.21 | 27 | 250,699 selections as of GW12 (absolute count, not an ownership %) | 0.524 | - |
| 4 | Curtis Jones | Liverpool | £5.4m (GW12) | 190 / 415 | 0.07 | 0.32 | 5 | 9,234 selections as of GW12 (absolute count, not an ownership %) | 0.515 | limited recent evidence |
| 5 | Jhon Arias | Wolves | £5.1m (GW12) | 203 / 560 | 0.62 | 0.07 | 6 | 22,275 selections as of GW12 (absolute count, not an ownership %) | 0.506 | limited recent evidence |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).