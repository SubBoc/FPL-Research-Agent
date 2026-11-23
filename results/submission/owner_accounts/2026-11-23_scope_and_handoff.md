# Owner account of scope discovery and handoff losses

Recorded from the project owner's chat on 23 November 2026. This is a
transcription of personal testimony, not the output of an analysis script,
a new app test, or independent verification of every remembered detail.
No model request or runtime change was made to record this account.

## Discovery and requested change

The owner wrote:

> I discovered that the scenario.json file contained this condition: "decision_gameweek": 20
>
> Following discovering this, I asked Codex to update the file so the agent accesses all gameweeks. The .csv source fail/tool call stayed the same.

## Handoff experience

The owner wrote:

> When switching from one chat to another (for my initial idea, V1), I noticed that some of the calculation rules for the fpl transfer recommender got lost during the handoff process (for goalkeepers and defenders I believe). The remaining details were preserved I believe. This is not relevant for the final agent since I decided to get rid of the transfer recommender/squad evaluation feature.

Retain the owner's uncertainty about the affected positions and the other
details being preserved. An exact lost rule and paired before/after handoff
records have not been identified by this statement.

## Repository evidence that can be checked separately

- [Archived scenario](../../../archive/transfer_demo/demo/scenario.json): retains
  the decision-gameweek setting the owner identified.
- [Archived preparation code](../../../archive/transfer_demo/demo/prepare_demo.py):
  filters history using `int(row["GW"]) < decision`.
- [Archived research tools](../../../archive/transfer_demo/demo/search_tools.py):
  expose the last completed gameweek as the decision gameweek minus one.
- [Current configuration](../../../app/config.json): identifies explicit full-season
  bounds and the same source CSV and source fingerprint as the archived scenario.
- [V3 development record](../../search_agent/v3/test_runs/001_period_and_season_replays.md):
  records later full-season access, explicit-interval tools and exposed replays,
  produced by `verification/v3/run_development_cases.py` through the app runner.

The same configured CSV does not imply an unchanged loader, tool contract or
executed arguments. The owner's phrase about the tool call is recorded as their
description; no paired trace comparison establishing identical calls was supplied.
The V3 release included configuration, loader, policy and interval-tool changes.

This discovery concerns the coverage cutoff. It does not, by itself, establish
how the owner detected the separate first-versus-last interval substitution.
Post-change owner verification and the owner's lessons for future supervision
remain questions for the reflection conversation.
