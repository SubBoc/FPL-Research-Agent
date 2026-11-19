# V3 development replays — period repair and full-season access

Recorded 2026-11-19. These are previously exposed development prompts,
replayed by Codex against V3. They are not untouched final evaluation
cases or a new owner-executed verification. Original V1/V2 failures are
preserved unchanged.

Producer: `verification/v3/run_development_cases.py`, using the running
`app/serve.py` / `app/run_search_agent.py`. The separate pandas cross-check
is `verification/v3/check_intervals.py`.

[Development report](../verification/development_cases-20261119-171339-10e1b447.json) ·
[Raw-data recomputation](../verification/raw_recomputation.json)

## V3-001

Prompt:

> Compare Granit Xhaka and Harry Wilson over the first five completed gameweeks on points, minutes and price.

Response:

> First five completed gameweeks (GW1–5): Granit Xhaka recorded 20 points and 450 minutes at £5.0m (price recorded GW5). Harry Wilson recorded 17 points and 292 minutes at £5.4m (price recorded GW5). Xhaka had 3 more points, 158 more minutes, and was £0.4m cheaper. Prices are historical, not live deadline-time prices.

[Original V3 trace](../traces/20261119-171339-3477769585194091ab982e21c9a45362.json)

**Observed result:** the requested interval matches the actual tool
intervals and the period metadata returned by the app. Tool observations
also match the separate raw-CSV pandas recomputation. The final prose
was reviewed by Codex; this is not an independent human grade.

## V3-002

Prompt:

> Give an overview of Granit Xhaka's performance over the first 10 GWs

Response:

> Granit Xhaka over GWs 1–10: 900 minutes, 49 points, £5.1m recorded price at GW10, and 9.61 points per million. His underlying output was 0.036 xG/90, 0.112 xA/90, and 0.148 xGI/90. These are historical 2025/26 figures for matches played; injury availability and future returns are unavailable.

[Original V3 trace](../traces/20261119-171409-92b9e1ba0f37478991eb1e1d85ecd5aa.json)

**Observed result:** the requested interval matches the actual tool
intervals and the period metadata returned by the app. Tool observations
also match the separate raw-CSV pandas recomputation. The final prose
was reviewed by Codex; this is not an independent human grade.

## V3-003

Prompt:

> Find me the top 5 midfielders in terms of total points over the entire 2025/26 season, GW1–38. Budget: £6 million.

Response:

> Top 5 MID by total points, GW1–38 of 2025/26 (minimum 180 minutes; budget ≤£6.0m): 1. Elliot Anderson — 180 points, £5.7m (price GW38); 2. Harry Wilson — 168, £5.8m (GW38); 3. Carlos Henrique Casimiro — 165, £5.8m (GW38); 4. James Garner — 159, £5.2m (GW38); 5. Kiernan Dewsbury-Hall — 151, £5.3m (GW38). Prices are historical recorded prices, not live deadline prices; injury availability and future returns are unavailable.

[Original V3 trace](../traces/20261119-171436-da6fa73a2fe14745a9d016460ef0a6ff.json)

**Observed result:** the requested interval matches the actual tool
intervals and the period metadata returned by the app. Tool observations
also match the separate raw-CSV pandas recomputation. The final prose
was reviewed by Codex; this is not an independent human grade.

## What changed

- Full raw 2025/26 coverage replaces the inherited GW19 prepared snapshot.
- Tools accept explicit inclusive start/end GWs as well as trailing windows.
- Common unambiguous first/last/range requests are checked before tool execution.
- Prices use recorded rows at/before the selected period end, with price GW returned.
- The UI displays actual data periods separately from the model answer.

Known earlier failure records: [V2 first-five](../../v2/test_runs/001_first_five_gameweeks.md)
and [V1 first-ten](../../v1/test_runs/003_first_ten_gameweeks.md).

The explicit interval failures are corrected for these replays. This does
not establish correctness for every natural-language period, all rankings
or unrelated earlier multi-step failures. Auto model routing remains variable;
actual model IDs and outputs are saved per step. Human verification of V3
and separate held-out evaluation remain pending.

## V3-004 — installed browser check

The same first-five prompt was submitted through the installed local UI. The response and the independent UI period label both showed GW1–5. Tool values match the raw recomputation report above. No browser console errors were observed. This is an additional exposed development replay, not an owner verification or a held-out case.

[Installed-app trace](../traces/20261119-172117-e633d394336342e2b07b99d14025ceec.json)

> Gameweeks 1–5: Granit Xhaka scored 20 points in 450 minutes at £5.0m (price recorded GW5). Harry Wilson scored 17 points in 292 minutes at £5.4m (price recorded GW5). Xhaka led by 3 points and 158 minutes; Wilson cost £0.4m more. Prices are historical, not live deadline prices.

[Final code-check output](../verification/tests_stdout.txt) records the full active suite. Shared archive checks retained their existing statuses.
