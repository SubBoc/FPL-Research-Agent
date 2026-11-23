# 03_baseline_s2025_26_gw7_FWD_max60_n5

- Generated: 2026-11-05T16:42:18 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 6; latest kickoff used: 2025-09-29T19:00:00Z
- Interpreted position: forward; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW2-6 >= 180 (choice, dev-tested); pool size after hard filters: 7
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 7 --position FWD --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Igor Thiago Nascimento Rodrigues | Brentford | £6.0m (GW6) | 404 / 494 | 0.25 | 0.03 | 24 | 197,608 selections as of GW6 (absolute count, not an ownership %) | 0.400 | - |
| 2 | Wilson Isidor | Sunderland | £5.5m (GW6) | 305 / 319 | 0.35 | 0.01 | 22 | 319,493 selections as of GW6 (absolute count, not an ownership %) | 0.400 | - |
| 3 | Lyle Foster | Burnley | £5.0m (GW6) | 424 / 497 | 0.15 | 0.01 | 18 | 241,705 selections as of GW6 (absolute count, not an ownership %) | 0.360 | - |
| 4 | Dominic Calvert-Lewin | Leeds | £5.5m (GW6) | 268 / 268 | 0.40 | 0.04 | 16 | 94,152 selections as of GW6 (absolute count, not an ownership %) | 0.291 | limited recent evidence |
| 5 | Norberto Bercique Gomes Betuncal | Everton | £5.4m (GW6) | 288 / 378 | 0.66 | 0.03 | 12 | 579,036 selections as of GW6 (absolute count, not an ownership %) | 0.222 | limited recent evidence |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).