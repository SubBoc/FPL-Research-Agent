# 03_shortlist_s2025_26_gw31_FWD_max60_n5

- Generated: 2026-11-05T16:40:32 by `src/03_shortlist.py` (transparent attacking score (method))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 30; latest kickoff used: 2026-03-16T20:00:00Z
- Interpreted position: forward; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW26-30 >= 180 (choice, dev-tested); pool size after hard filters: 13
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 31 --position FWD --max-price 6.0 --n 5`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | score | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Lukas Nmecha | Leeds | £5.0m (GW30) | 196 / 798 | 0.60 | 0.26 | 15 | 77,384 selections as of GW30 (absolute count, not an ownership %) | 0.871 | limited recent evidence |
| 2 | Thierno Barry | Everton | £5.7m (GW30) | 195 / 1620 | 0.82 | 0.01 | 12 | 121,755 selections as of GW30 (absolute count, not an ownership %) | 0.449 | limited recent evidence |
| 3 | Junior Kroupi | Bournemouth | £4.7m (GW30) | 295 / 1131 | 0.20 | 0.16 | 8 | 841,806 selections as of GW30 (absolute count, not an ownership %) | 0.446 | limited recent evidence |
| 4 | Dominic Calvert-Lewin | Leeds | £5.7m (GW30) | 360 / 2023 | 0.54 | 0.01 | 6 | 1,062,270 selections as of GW30 (absolute count, not an ownership %) | 0.426 | - |
| 5 | Norberto Bercique Gomes Betuncal | Everton | £5.0m (GW30) | 262 / 1115 | 0.52 | 0.01 | 14 | 319,287 selections as of GW30 (absolute count, not an ownership %) | 0.356 | limited recent evidence |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).