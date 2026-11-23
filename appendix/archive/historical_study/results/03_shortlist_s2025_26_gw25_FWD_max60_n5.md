# 03_shortlist_s2025_26_gw25_FWD_max60_n5

- Generated: 2026-11-05T16:40:23 by `src/03_shortlist.py` (transparent attacking score (method))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 24; latest kickoff used: 2026-02-02T20:00:00Z
- Interpreted position: forward; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW20-24 >= 180 (choice, dev-tested); pool size after hard filters: 11
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 25 --position FWD --max-price 6.0 --n 5`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | score | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Dominic Calvert-Lewin | Leeds | £6.0m (GW24) | 440 / 1573 | 0.40 | 0.04 | 16 | 1,603,464 selections as of GW24 (absolute count, not an ownership %) | 0.624 | - |
| 2 | Mateus Mané | Wolves | £4.6m (GW24) | 445 / 716 | 0.15 | 0.18 | 27 | 254,388 selections as of GW24 (absolute count, not an ownership %) | 0.555 | - |
| 3 | Valentín Castellanos | West Ham | £5.5m (GW24) | 329 / 329 | 0.43 | 0.01 | 9 | 5,290 selections as of GW24 (absolute count, not an ownership %) | 0.527 | - |
| 4 | Junior Kroupi | Bournemouth | £4.6m (GW24) | 283 / 772 | 0.26 | 0.07 | 22 | 718,650 selections as of GW24 (absolute count, not an ownership %) | 0.504 | limited recent evidence |
| 5 | Tolu Arokodare | Wolves | £5.4m (GW24) | 350 / 838 | 0.30 | 0.04 | 9 | 9,836 selections as of GW24 (absolute count, not an ownership %) | 0.372 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).