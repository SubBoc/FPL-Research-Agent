# 03_shortlist_s2025_26_gw25_MID_max60_n5

- Generated: 2026-11-05T16:39:43 by `src/03_shortlist.py` (transparent attacking score (method))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 24; latest kickoff used: 2026-02-02T20:00:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW20-24 >= 180 (choice, dev-tested); pool size after hard filters: 69
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 25 --position MID --max-price 6.0 --n 5`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | score | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Marcus Tavernier | Bournemouth | £5.4m (GW24) | 246 / 1762 | 0.44 | 0.19 | 15 | 196,841 selections as of GW24 (absolute count, not an ownership %) | 0.685 | limited recent evidence |
| 2 | Yéremy Pino Santos | Crystal Palace | £5.8m (GW24) | 381 / 1552 | 0.13 | 0.43 | 16 | 30,112 selections as of GW24 (absolute count, not an ownership %) | 0.670 | - |
| 3 | Mathias Jensen | Brentford | £4.9m (GW24) | 393 / 1019 | 0.16 | 0.38 | 13 | 10,142 selections as of GW24 (absolute count, not an ownership %) | 0.587 | - |
| 4 | Carlos Henrique Casimiro | Man Utd | £5.5m (GW24) | 407 / 1548 | 0.23 | 0.26 | 29 | 168,781 selections as of GW24 (absolute count, not an ownership %) | 0.533 | - |
| 5 | Lewis Miley | Newcastle | £4.5m (GW24) | 293 / 1133 | 0.20 | 0.32 | 14 | 436,770 selections as of GW24 (absolute count, not an ownership %) | 0.518 | limited recent evidence |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).