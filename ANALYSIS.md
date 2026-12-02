# Historical FPL player research

## Problem statement

The intended user is an FPL player researching past player performance. The
practical problem is turning fixture-level season records into a shortlist or
comparison for a chosen gameweek range and budget. This requires selecting the
right records, aggregating fixtures correctly and applying consistent metrics.
The project aims to make this task accessible through natural-language questions
with inspectable tool evidence.

Touchline answers a descriptive question: which saved midfielders or forwards
meet a user's budget and playing-time requirements, and how do their observed
results compare over a specified interval? This supports historical player
research. Whether it saves users time or improves their decisions has not been
measured. It does not predict future returns or establish a transfer strategy's
effectiveness.

## Data and method

The active data are the saved season CSV under [`data/raw/`](data/raw).
The [configuration](app/config.json) pins its fingerprint; the
[taxonomy](fpl_data_taxonomy.json) defines fields, units and validation rules.
A record describes a player in a fixture. Different fixtures in the same
gameweek must remain separate. The loader removes only fully identical copies
and rejects conflicting player-fixture keys.

[`app/run_search_agent.py`](app/run_search_agent.py) sends the policy, question,
snapshot description and earlier tool observations to the model. The model
chooses JSON actions. Python validates them and executes the allowlisted
functions in [`app/search_tools.py`](app/search_tools.py). Calculations use
the CSV; they are not estimated from model memory. Each new request starts
with no previous user's question history.

Statistics sum distinct fixture rows within inclusive gameweek bounds. A rate
per ninety minutes divides the summed underlying quantity by total minutes
and multiplies by ninety. Price and team context use the latest recorded row
at or before the interval end. Eligible players are ranked on the requested
metric, with deterministic tie-breaking. The
[current specification](app/agent_spec.md) documents defaults and missing-data
handling; prices are historical recordings, not verified deadline snapshots.

## Full-season worked result

Question: find the leading midfielders by accumulated points over the complete
saved 2025/26 season, with a budget of at most £6m and a minimum of 180 minutes.

| Player | Actual points | Recorded price (£m) |
| --- | ---: | ---: |
| Elliot Anderson | 180 | 5.7 |
| Harry Wilson | 168 | 5.8 |
| Carlos Henrique Casimiro | 165 | 5.8 |
| James Garner | 159 | 5.2 |
| Kiernan Dewsbury-Hall | 151 | 5.3 |

All numerical entries and settings here come from
[`raw_recomputation.json`](results/search_agent/v3/verification/raw_recomputation.json),
the full-season MID shortlist case produced by
[`verification/v3/check_intervals.py`](verification/v3/check_intervals.py),
and the saved [V3 development replay](results/search_agent/v3/test_runs/001_period_and_season_replays.md)
produced through `verification/v3/run_development_cases.py` and the app runner.
The raw recomputation compares an independent calculation path in pandas with
the standard-library tools, including ordering across the eligible pool.
It was authored and run by Codex. It is not independent human authorship or
external validation. The owner has not yet attested to verification of this V3
headline in the repository.

## Recent-period result and owner verification

The owner confirms that the
[located trace and verification record](results/search_agent/v3/test_runs/002_bruno_last_ten_verification.md)
are the exact run they checked manually. They ran the question in Touchline,
immediately filtered the source CSV and found that the Bruno Fernandes result
matched the answer. The [dated confirmation](results/search_agent/v3/verification/owner_confirmation_2026-12-02.md)
explains that the check was not documented at the time, so the exact prompt
was not recalled when preparing the reflection. The saved prompt asks for the
top performer across all positions over GW29–38 with unlimited budget.

For this interval, the separate raw-CSV reference calculation places Bruno
Borges Fernandes first among eligible midfielders: **77 points, 900 minutes,
recorded price £10.4m at GW38**. These values come from
[`report.json`](results/search_agent/v3/verification/bruno_last_ten-20261123T135119Z-cfe0fe19/report.json),
produced by [`verification/v3/check_bruno_last_ten.py`](verification/v3/check_bruno_last_ten.py).
The report compares both traced MID and FWD shortlists with rankings of their
complete eligible pools, including the recorded minimum of 180 minutes.

This gives a current-version result with a reported owner manual check and a
separate automated computation. The original manual filters were not recorded;
the owner has confirmed the identity of the saved run. The app
searched MID and FWD only, so the original all-position task has partial scope
even though the restriction is disclosed and the checked numbers agree. The
case is retrospective verification, not a new held-out test.

## Interpretation and limits

The result describes realised points among players eligible under the stated
historical rules. It supports a historical ranking under those rules. It does
not show who was the best purchase before the season or who will score most
next week. Ranking by points per million or an underlying rate answers a
different question and can change the order.

Development prompts were used to diagnose and repair the app; their later
success is regression evidence. It is not an untouched final evaluation.
The period guard recognises common phrases but is not a complete parser.
The model can still omit steps or make unsupported prose claims, even when
the underlying tools calculate correctly. Actual model IDs are saved in traces;
Auto routing and unavailable sampling controls limit exact model reproducibility.
The dictionary identifies runtime and offline validation separately. The app
does not fully validate the broader semantics of every unused source column.

The owner's [final checks](appendix/submission/final_checks.md), [error analysis](ERROR_ANALYSIS.md)
and [reflection](REFLECTION.md) should state precisely what was checked and what
remains uncertain. Earlier historical-study findings are separately preserved
under [`archive/historical_study/`](appendix/archive/historical_study); they are not
silently adopted as validation of this app.
