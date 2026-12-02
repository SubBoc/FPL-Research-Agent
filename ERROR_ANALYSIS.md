# Error analysis

**Draft for owner review.** This account combines the owner's reported experience
with preserved configurations, code and traces. Repository inspection and new
automated calculations were performed by Codex; they are distinguished from the
owner's reported manual checks. Review this account before submission.

## Data coverage restricted by an inherited scenario

The research task required access to the complete saved season. Earlier runs
instead exposed a prepared snapshot ending before the configured decision
gameweek. The original [full-season request](appendix/results/search_agent/v1/test_runs/002_user_tests_followup.md)
was not fulfilled, even though later gameweeks were present in the raw source.

The owner reports finding `"decision_gameweek": 20` in `scenario.json` and asking
Codex to make all gameweeks accessible. The owner's
[statement](appendix/results/submission/owner_accounts/2026-11-23_scope_and_handoff.md)
records that discovery. The preserved
[scenario](appendix/archive/transfer_demo/demo/scenario.json) and
[preparation code](appendix/archive/transfer_demo/demo/prepare_demo.py) support the
explanation: history was filtered using `int(row["GW"]) < decision`. The old
[tools](appendix/archive/transfer_demo/demo/search_tools.py) exposed the last completed
gameweek as the decision gameweek minus one.

This was a mismatch between the new research objective and the inherited
snapshot configuration. It was not evidence that the later rows were absent
from the CSV. The restriction had a purpose in the earlier decision-time demo;
it did not suit unrestricted historical research. The configured source CSV
and its fingerprint remain the same in the current
[configuration](app/config.json).

The later release replaced the prepared snapshot loader with full-season raw
loading and changed interval tools and model instructions. It would therefore
be inaccurate to describe the implemented repair as only changing one JSON
value. The [V3 replay record](results/search_agent/v3/test_runs/001_period_and_season_replays.md)
documents the later behaviour. Those exposed development replays do not establish
general correctness or replace the original failure record.

## Requested early periods replaced by trailing windows

This is separate from the coverage cutoff. The
[V1 first-ten test](appendix/results/search_agent/v1/test_runs/003_first_ten_gameweeks.md)
requested the opening gameweeks but returned a trailing interval ending at the
snapshot cutoff. The [V2 first-five test](appendix/results/search_agent/v2/test_runs/001_first_five_gameweeks.md)
similarly returned a recent window instead of the requested early interval.
The original prompts, actual arguments, returned bounds and responses are
preserved in those records and their traces, produced through the corresponding
version's agent runner and research tools.

The mismatch can be established by comparing requested and actual bounds; it
does not require proving that the returned point totals were arithmetically
wrong. The archived tool interface accepted a trailing-window length and could
not express arbitrary inclusive start/end bounds. This supports a tool-contract
explanation. It does not reveal the model's internal reasoning, and the owner's
exact personal detection steps for this separate case have not been supplied.

V3 introduced explicit bounds, period instructions and a guard against conflicting
actions for common unambiguous phrases. The linked
[replays](results/search_agent/v3/test_runs/001_period_and_season_replays.md)
and [raw-data cross-check](results/search_agent/v3/verification/raw_recomputation.json),
produced by `verification/v3/run_development_cases.py` and
`verification/v3/check_intervals.py`, support the repaired cases. They do not
show that every natural-language interval is understood. Disclosing a substituted
period in prose does not make it the period requested.

## Double gameweeks and the observation unit

The owner identifies double-gameweek handling as another encountered problem.
The preserved [historical mistake log](appendix/archive/historical_study/mistakes.md)
records an early analysis step that treated repeated player-gameweek records
as duplicates. Distinct fixtures can occur in the same gameweek, so removing
one of them loses valid observations and understates totals.

The recorded investigation compared fixture identities within repeated
player-gameweek groups. The resulting rule was to inspect differences before
dropping rows, remove only fully identical copies, and aggregate distinct
fixtures. This concerns an earlier analysis stage; the owner's latest account
does not establish that they personally carried out every investigation in that
historical log. The [taxonomy](fpl_data_taxonomy.json),
[standing instructions](AGENTS.md), current loader and unit tests preserve
the relevant fixture-level rules and checks. The
[saved code-check output](appendix/results/submission/20261123T122256Z-ec517ef8/app_unit_tests.txt)
is automated evidence, not a new manual check by the owner.

## Handoff losses during the earlier development process

The owner recalls some calculation rules being lost when moving between chats
during the initial recommender idea, possibly for goalkeepers and defenders.
The owner believes most other details were retained. Those qualifications are
preserved in the [owner account](appendix/results/submission/owner_accounts/2026-11-23_scope_and_handoff.md).
Exact missing formulas and paired before/after records have not been identified.

The feature was subsequently removed. This experience informs the reflection
on context and handoff files; it is not evidence that the current research app
has that calculation defect or that context loss caused its interval errors.

## A checked result and a remaining scope distinction

The owner confirms that the
[saved run](results/search_agent/v3/test_runs/002_bruno_last_ten_verification.md)
is the exact run they manually checked. Immediately after running the prompt
in Touchline, they filtered the source CSV and found that the Bruno Fernandes
result matched the answer. They did not document the check at the time, which
explains why they could not recall the exact prompt when preparing the
reflection. This [later confirmation](results/search_agent/v3/verification/owner_confirmation_2026-12-02.md)
establishes which run they checked; the original detailed filtering procedure
was not recorded.

Codex subsequently used a separate raw-CSV pandas calculation, without importing
the app's tools, to compare the full eligible-pool ordering and every returned
player statistic. The [report](results/search_agent/v3/verification/bruno_last_ten-20261123T135119Z-cfe0fe19/report.json),
produced by `verification/v3/check_bruno_last_ten.py`, records numerical agreement
within the actual MID/FWD scope. The original trace is unchanged and no model
request was repeated for that recomputation.

The saved app searched MID and FWD only and disclosed this restriction. Its
original prompt asked for all positions. Therefore numerical correctness is
recorded separately from **partial task scope**: the run does not establish an
unrestricted all-position search or support for goalkeepers and defenders.
It is a previously exposed result checked retrospectively, not an untouched
final evaluation.

## What the evidence leaves open

The records support specific errors, configuration and tool-contract findings,
and checks under stated assumptions. They do not establish the model's internal
reasoning or a universal accuracy rate. Earlier multi-step failures, including
the [incomplete shortlist/comparison](appendix/results/search_agent/v1/test_runs/002_user_tests_followup.md),
are not marked fixed by unrelated period replays. The owner proposes continuing
manual CSV spot checks and developing future agents through verified, small
iterations. The [final-check worksheet](appendix/submission/final_checks.md) distinguishes completed
records from evaluation activities still pending.
