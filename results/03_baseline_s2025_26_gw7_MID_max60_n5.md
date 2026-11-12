# 03_baseline_s2025_26_gw7_MID_max60_n5

- Generated: 2026-11-05T16:42:04 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 6; latest kickoff used: 2025-09-29T19:00:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW2-6 >= 180 (choice, dev-tested); pool size after hard filters: 74
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 7 --position MID --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Jaidon Anthony | Burnley | £5.6m (GW6) | 445 / 529 | 0.35 | 0.05 | 38 | 341,577 selections as of GW6 (absolute count, not an ownership %) | 0.679 | - |
| 2 | Ryan Gravenberch | Liverpool | £5.6m (GW6) | 450 / 450 | 0.07 | 0.07 | 35 | 442,247 selections as of GW6 (absolute count, not an ownership %) | 0.625 | - |
| 3 | James Garner | Everton | £5.0m (GW6) | 450 / 540 | 0.08 | 0.10 | 30 | 85,620 selections as of GW6 (absolute count, not an ownership %) | 0.600 | - |
| 4 | Josh Cullen | Burnley | £5.0m (GW6) | 410 / 500 | 0.02 | 0.06 | 27 | 230,078 selections as of GW6 (absolute count, not an ownership %) | 0.540 | - |
| 5 | Moisés Caicedo Corozo | Chelsea | £5.6m (GW6) | 450 / 540 | 0.09 | 0.04 | 30 | 1,456,073 selections as of GW6 (absolute count, not an ownership %) | 0.536 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).