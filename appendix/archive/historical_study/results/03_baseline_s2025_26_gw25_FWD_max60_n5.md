# 03_baseline_s2025_26_gw25_FWD_max60_n5

- Generated: 2026-11-05T16:42:24 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 24; latest kickoff used: 2026-02-02T20:00:00Z
- Interpreted position: forward; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW20-24 >= 180 (choice, dev-tested); pool size after hard filters: 11
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 25 --position FWD --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mateus Mané | Wolves | £4.6m (GW24) | 445 / 716 | 0.15 | 0.18 | 27 | 254,388 selections as of GW24 (absolute count, not an ownership %) | 0.587 | - |
| 2 | Brian Brobbey | Sunderland | £5.6m (GW24) | 432 / 950 | 0.23 | 0.02 | 29 | 223,120 selections as of GW24 (absolute count, not an ownership %) | 0.518 | - |
| 3 | Junior Kroupi | Bournemouth | £4.6m (GW24) | 283 / 772 | 0.26 | 0.07 | 22 | 718,650 selections as of GW24 (absolute count, not an ownership %) | 0.478 | limited recent evidence |
| 4 | Thierno Barry | Everton | £5.7m (GW24) | 435 / 1357 | 0.10 | 0.04 | 27 | 171,862 selections as of GW24 (absolute count, not an ownership %) | 0.474 | - |
| 5 | Igor Jesus Maciel da Cruz | Nott'm Forest | £5.8m (GW24) | 383 / 1354 | 0.09 | 0.01 | 17 | 173,711 selections as of GW24 (absolute count, not an ownership %) | 0.293 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).