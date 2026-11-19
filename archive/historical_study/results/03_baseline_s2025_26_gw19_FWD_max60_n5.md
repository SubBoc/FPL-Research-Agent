# 03_baseline_s2025_26_gw19_FWD_max60_n5

- Generated: 2026-11-05T16:42:22 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 18; latest kickoff used: 2025-12-28T16:30:00Z
- Interpreted position: forward; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW14-18 >= 180 (choice, dev-tested); pool size after hard filters: 7
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 19 --position FWD --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Dominic Calvert-Lewin | Leeds | £5.8m (GW18) | 435 / 1113 | 0.93 | 0.05 | 45 | 1,133,431 selections as of GW18 (absolute count, not an ownership %) | 0.776 | - |
| 2 | Igor Jesus Maciel da Cruz | Nott'm Forest | £5.8m (GW18) | 425 / 910 | 0.20 | 0.14 | 20 | 135,736 selections as of GW18 (absolute count, not an ownership %) | 0.345 | - |
| 3 | Armando Broja | Burnley | £5.2m (GW18) | 296 / 398 | 0.55 | 0.01 | 14 | 24,605 selections as of GW18 (absolute count, not an ownership %) | 0.269 | limited recent evidence |
| 4 | Eddie Nketiah | Crystal Palace | £5.4m (GW18) | 225 / 414 | 0.26 | 0.01 | 14 | 72,017 selections as of GW18 (absolute count, not an ownership %) | 0.259 | limited recent evidence |
| 5 | Thierno Barry | Everton | £5.7m (GW18) | 292 / 838 | 0.37 | 0.02 | 12 | 57,257 selections as of GW18 (absolute count, not an ownership %) | 0.211 | limited recent evidence |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).