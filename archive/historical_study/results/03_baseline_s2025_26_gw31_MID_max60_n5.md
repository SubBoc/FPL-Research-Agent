# 03_baseline_s2025_26_gw31_MID_max60_n5

- Generated: 2026-11-05T16:42:17 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 30; latest kickoff used: 2026-03-16T20:00:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW26-30 >= 180 (choice, dev-tested); pool size after hard filters: 75
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 31 --position MID --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | João Victor Gomes da Silva | Wolves | £5.3m (GW30) | 363 / 2297 | 0.08 | 0.13 | 30 | 39,845 selections as of GW30 (absolute count, not an ownership %) | 0.566 | - |
| 2 | Diego Gómez Amarilla | Brighton | £4.9m (GW30) | 406 / 1838 | 0.10 | 0.03 | 27 | 44,991 selections as of GW30 (absolute count, not an ownership %) | 0.551 | - |
| 3 | Jaidon Anthony | Burnley | £5.0m (GW30) | 443 / 2018 | 0.18 | 0.11 | 27 | 256,215 selections as of GW30 (absolute count, not an ownership %) | 0.540 | - |
| 4 | Hannibal Mejbri | Burnley | £4.7m (GW30) | 416 / 964 | 0.05 | 0.07 | 25 | 25,648 selections as of GW30 (absolute count, not an ownership %) | 0.532 | - |
| 5 | Archie Gray | Spurs | £4.8m (GW30) | 450 / 1287 | 0.12 | 0.22 | 23 | 19,960 selections as of GW30 (absolute count, not an ownership %) | 0.479 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).