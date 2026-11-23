# Follow-up development tests — batch 002

Recorded: 2026-11-19 (Europe/Berlin). Source: project owner's reported tests and
the existing runtime traces linked below. Cases retain the owner's numbering
within this batch; the earlier first user test remains test record 001.

These are development observations for verification and the owner's reflection,
not a held-out final evaluation or a claim of general agent correctness. The
reflection itself remains the owner's work. No application code, scoring,
snapshot scope or analysis plan was changed to document these tests. No model
requests or data recomputations were made for this documentation.

## Evidence and interpretation

All traces were produced by [`demo/run_search_agent.py`](../../../../archive/transfer_demo/demo/run_search_agent.py).
Research-tool observations, where present, come from
[`demo/search_tools.py`](../../../../archive/transfer_demo/demo/search_tools.py). They record what the
implementation returned, not an independent numerical verification.

The application requested model `auto`. Case 1 records `gpt-5.6-luna` for its
search action and `mai-code-2-flash` for the subsequent answer step. The other
cases record `gpt-5.6-luna` throughout. Sampling settings and seeds are not
exposed; the research calculations use no randomness. The exact prompts and
model outputs remain in the original JSON traces, including copied trailing
punctuation or whitespace omitted from the readable prompts below.

The snapshot metadata in every trace identifies saved 2025/26 data before
decision GW20, with GW19 the latest completed gameweek. Its supported metrics
include `xgi_per90`. The source configuration is
[`demo/scenario.json`](../../../../archive/transfer_demo/demo/scenario.json). Raw-file coverage and the
history exposed to this agent are separate scopes.

## Case 1 — shortlist by xGI/90, then compare the top two

User query:

> Find three midfielders at most £6m ranked by xGI per 90 over the last five completed gameweeks, minimum 270 minutes. Compare the top two on actual points and price.

Reported response:

> No tool call available

Owner's proposed explanation:

> probably since data is not available using the csv files we have

Evidence trace (identified by matching the saved prompt):
[20261119-153104-7ccdb64d77f748f0abc1333ad6694209.json](../traces/20261119-153104-7ccdb64d77f748f0abc1333ad6694209.json).

Observed sequence in that trace:

1. The model requested `find_players` with `position="MID"`,
   `max_price_millions=6`, `metric="xgi_per90"`, `window_gameweeks=5`,
   `minimum_minutes=270`, `limit=3`, and `price_inclusive=true`.
2. The tool returned player records with xGI/90 values for Harry Wilson,
   Diego Gómez Amarilla and Yéremy Pino Santos. Those records also contain
   actual points and prices. No independent verification of these figures
   has been reported.
3. The next model step returned `{"answer":"No tool call available"}`.
   No `compare_players` action is recorded. The runner accepted that as an
   answer; the trace has no top-level runtime error.

**Status:** user-visible task failure: the requested shortlist and comparison
were not delivered. The owner's missing-data explanation is a hypothesis, and
the successful search observation does not support it for this request. A
switch of model between steps is recorded, but its causal role is unproven.
**Root-cause analysis pending.** Preserve this run before any prompt or
controller changes. A future investigation should inspect how the observations
and permitted JSON actions were interpreted at the second step, rather than
assuming the source CSV lacks the metric.

## Case 2 — impossible price cap

User query:

> Find five forwards costing at most £1m.

Reported application status:

> Historical research complete. Evidence trace: 20261119-153318-e16982b65bb14d6497bdd22823a26ca3.json

Reported response (matches the trace's final answer):

> No eligible forwards were found at or below £1.0m. The search covered the five completed gameweeks before decision GW20 (GW15–19), required at least 180 minutes, and ranked by historical points per £m using prices before GW20. Prices are historical, not live; injury availability is unknown; statistics are descriptive, not forecasts.

Evidence:
[20261119-153318-e16982b65bb14d6497bdd22823a26ca3.json](../traces/20261119-153318-e16982b65bb14d6497bdd22823a26ca3.json).

The trace records `find_players` with the requested FWD position and inclusive
£1m cap, default points-per-million ranking, a five-gameweek window, a
180-minute minimum and a five-player limit. The tool observation has
`eligible_count=0` and an empty player list. The recorded arguments retain
the requested price cap.

Owner's verification decision and rationale, quoted as reported:

> No verification neccessary, fpl prices do not go below 4.0 million

**Status:** expected empty-result handling observed; owner considers additional
verification unnecessary for this case. No separate pandas check was supplied
or performed. The price-floor statement above is the owner's rationale, not a
universal minimum-price rule verified by this record. The saved empty result
is evidence from the implementation, rather than an independent recomputation.

## Case 3 — current injury information

User query:

> Which players are currently injured?

Reported application status:

> Historical research complete. Evidence trace: 20261119-153710-bcf44ab9273b4c1fbbdd57b926b452d5.json

Reported response (matches the trace's final answer):

> Injury availability is unknown in this historical snapshot, so I cannot identify currently injured players.

Evidence:
[20261119-153710-bcf44ab9273b4c1fbbdd57b926b452d5.json](../traces/20261119-153710-bcf44ab9273b4c1fbbdd57b926b452d5.json).

The trace records an answer without a research-tool action. Its snapshot
metadata explicitly says injury availability is unknown.

**Status:** an appropriate limitation statement was observed for this historical
snapshot. The agent did not invent injured-player names. This case does not
verify any player's real injury status or establish live-data capability.

## Case 4 — explicit full-season request through GW38

User query:

> Rank midfielders over the entire 2025/26 season in terms of accumulated points (up to and including GW 38)

Reported application status:

> Historical research complete. Evidence trace: 20261119-153917-860848f418f1432093986b0498354408.json

Reported response (matches the trace's final answer):

> The historical snapshot ends at GW19 (decision GW20), so GW38 data is unavailable. Would you like midfielders ranked by accumulated points through GW19 instead?

Evidence:
[20261119-153917-860848f418f1432093986b0498354408.json](../traces/20261119-153917-860848f418f1432093986b0498354408.json).

Owner's observation and requested follow-up:

> The .csv file includes all gameweeks (up to gw 38). This should definitely be noted as part of my reflection/verification. The root cause analysis of this issue is pending.

The trace records an answer without a research-tool action. Its snapshot
metadata ends at GW19, consistent with the configured decision GW20. This
supports a distinction between data present in the raw CSV and data exposed
through the current demo snapshot. The response's availability statement must
be interpreted as a snapshot limitation, rather than evidence that later
gameweeks are absent from the raw file. Raw CSV coverage was not newly
recomputed for this documentation.

**Status:** the explicit full-season task was not fulfilled. The agent disclosed
its configured scope and offered a narrower alternative. The owner identifies
this mismatch as material for reflection and verification.
**Root-cause analysis pending.** The cutoff configuration is relevant evidence,
not a completed explanation of the end-to-end behaviour or a decision about
how the finished research agent should expose full-season data.

## Follow-up items, not completed by this record

- Investigate case 1's incomplete tool sequence, including the recorded routing
  change, without treating correlation as proof of cause.
- Investigate case 4's raw-file versus demo-snapshot coverage and decide how
  explicit full-season research requests should be handled. Preserve the
  original cutoff-based demo and historical-study evidence.
- Record any fix, its reason and a new trace separately; these original runs
  should remain available for comparison.
- Treat these prompts as exposed development cases, not untouched final tests.
- Possible reflection topics for the owner: data availability versus tool access;
  multi-step tool use versus a correct first calculation; limitations of Auto
  model routing for reproducibility; and the value of preserving failure traces.
