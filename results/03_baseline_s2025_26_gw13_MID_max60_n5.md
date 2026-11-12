# 03_baseline_s2025_26_gw13_MID_max60_n5

- Generated: 2026-11-05T16:42:07 by `src/03_shortlist.py` (recent points / price (baseline))
- Season file: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Performance cutoff: rows with GW <= 12; latest kickoff used: 2025-11-24T20:00:00Z
- Interpreted position: midfielder; inclusive price cap £6.0m (value <= 60); N = 5
- Eligibility floor: minutes over GW8-12 >= 180 (choice, dev-tested); pool size after hard filters: 68
- Weights (judgement choices, not learned): {'xg90_recent': 0.35, 'xa90_recent': 0.25, 'xg90_sot': 0.2, 'xa90_sot': 0.2}
- Future-fixture context: excluded in historical mode (plan.md revision 5).
- Run command: `python src/03_shortlist.py --season 2025_26 --decision-gw 13 --position MID --max-price 6.0 --n 5 --baseline`

| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) | recent pts | selection count (context, not %) | recent pts per GBP 1m x10 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Carlos Henrique Casimiro | Man Utd | £5.5m (GW12) | 344 / 674 | 0.08 | 0.10 | 32 | 188,399 selections as of GW12 (absolute count, not an ownership %) | 0.582 | - |
| 2 | Kiernan Dewsbury-Hall | Everton | £4.9m (GW12) | 432 / 972 | 0.10 | 0.21 | 28 | 344,827 selections as of GW12 (absolute count, not an ownership %) | 0.571 | - |
| 3 | Mats Wieffer | Brighton | £4.9m (GW12) | 446 / 729 | 0.02 | 0.11 | 28 | 47,362 selections as of GW12 (absolute count, not an ownership %) | 0.571 | - |
| 4 | Elliot Anderson | Nott'm Forest | £5.3m (GW12) | 450 / 1080 | 0.21 | 0.13 | 28 | 358,857 selections as of GW12 (absolute count, not an ownership %) | 0.528 | - |
| 5 | João Maria Lobo Alves Palhares Costa Palhinha Gonçalves | Spurs | £5.5m (GW12) | 438 / 951 | 0.02 | 0.05 | 29 | 210,242 selections as of GW12 (absolute count, not an ownership %) | 0.527 | - |

## Interpretation limits

- Independent options, not a legal assembled FPL squad, and not a transfer plan.
- A high per-90 score reflects attacking rate, not high points totals; minutes reliability is the dominant uncertainty for rotation-risk picks (see flags).
- High xG with low goals in history is treated as a signal to monitor, never as proof that goals are 'due'.
- No causal claims: this ranks by observed statistics only.
- Future availability (injuries, lineups, postponements) is NOT known in historical mode and is not reflected in the score.
- Selection counts are absolute FPL counts at the given gameweek, not percentages, and contribute nothing to the score (plan.md approval: ownership omitted).