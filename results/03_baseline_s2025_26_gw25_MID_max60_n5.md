# 03_baseline_s2025_26_gw25_MID_max60_n5

- Generated: 2026-11-05T16:42:14 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 24; latest kickoff used: 2026-02-02T20:00:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW20-24 >= 180 (choice, dev-tested); pool size after hard filters: 69
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 25 --position MID --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Yasin Ayari | Brighton | £4.8m (GW24) | 352 / 1699 | 0.06 | 0.11 | 34 | 127,765 selections as of GW24 (absolute count, not an ownership %) | 0.708 | - |
| 2 | Crysencio Summerville | West Ham | £5.5m (GW24) | 450 / 1407 | 0.17 | 0.09 | 31 | 46,550 selections as of GW24 (absolute count, not an ownership %) | 0.564 | - |
| 3 | Alex Scott | Bournemouth | £5.0m (GW24) | 433 / 1678 | 0.23 | 0.13 | 28 | 43,996 selections as of GW24 (absolute count, not an ownership %) | 0.560 | - |
| 4 | Brenden Aaronson | Leeds | £5.4m (GW24) | 420 / 1486 | 0.18 | 0.11 | 30 | 108,319 selections as of GW24 (absolute count, not an ownership %) | 0.556 | - |
| 5 | Elliot Anderson | Nott'm Forest | £5.3m (GW24) | 450 / 2160 | 0.02 | 0.06 | 28 | 628,878 selections as of GW24 (absolute count, not an ownership %) | 0.528 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).