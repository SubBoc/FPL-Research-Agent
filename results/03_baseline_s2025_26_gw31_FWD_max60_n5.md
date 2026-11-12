# 03_baseline_s2025_26_gw31_FWD_max60_n5

- Generated: 2026-11-05T16:42:25 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 30; latest kickoff used: 2026-03-16T20:00:00Z
- Interpreted position: forward; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW26-30 >= 180 (choice, dev-tested); pool size after hard filters: 13
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 31 --position FWD --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Zian Flemming | Burnley | £5.3m (GW30) | 339 / 1092 | 0.39 | 0.03 | 19 | 43,468 selections as of GW30 (absolute count, not an ownership %) | 0.358 | - |
| 2 | Adam Armstrong | Wolves | £5.3m (GW30) | 477 / 567 | 0.12 | 0.05 | 16 | 7,054 selections as of GW30 (absolute count, not an ownership %) | 0.302 | - |
| 3 | Lukas Nmecha | Leeds | £5.0m (GW30) | 196 / 798 | 0.60 | 0.26 | 15 | 77,384 selections as of GW30 (absolute count, not an ownership %) | 0.300 | limited recent evidence |
| 4 | Norberto Bercique Gomes Betuncal | Everton | £5.0m (GW30) | 262 / 1115 | 0.52 | 0.01 | 14 | 319,287 selections as of GW30 (absolute count, not an ownership %) | 0.280 | limited recent evidence |
| 5 | Valentín Castellanos | West Ham | £5.5m (GW30) | 409 / 816 | 0.15 | 0.07 | 15 | 14,313 selections as of GW30 (absolute count, not an ownership %) | 0.273 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).