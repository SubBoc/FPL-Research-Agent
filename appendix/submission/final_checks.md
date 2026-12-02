# Focused final checks for the owner

Status: PARTIALLY EVIDENCED. The owner has
[confirmed](../../results/search_agent/v3/verification/owner_confirmation_2026-12-02.md)
that the [saved V3 run](../../results/search_agent/v3/test_runs/002_bruno_last_ten_verification.md)
is the one checked by manually filtering the CSV immediately after use. The
prompt is preserved; the detailed manual filter procedure was not documented
at the time. The remaining boxes below are not automatically marked complete.

The course assesses what you checked, how, and against what. It does not require
testing indefinitely. Complete a defensible current-result check, record a
fresh-session comparison, and review a small varied set of final prompts. A new
prediction study or a large benchmark is not needed to support the current
historical-research question.

## Check a current result independently

- [ ] Select a V3 result that you will use as the headline in the write-up.
  The [worked full-season ranking](../../ANALYSIS.md) is an available candidate.
- [ ] Write down the exact population, interval, budget, price date rule, minutes
  floor, metric and tie-breaking rule before comparing results.
- [ ] Inspect the original CSV and independently recalculate the key claims in
  a spreadsheet or a separate implementation you can explain. Include each
  distinct fixture once; first check fully identical copies rather than
  dropping all repeated player-gameweeks. Retain double-gameweek fixtures.
- [ ] For a ranking, check eligibility and ordering across the eligible pool;
  checking only returned players cannot establish that the best player was found.
- [ ] Record expected and observed values, the method/formula, source frame and
  outcome in a new file under `results/search_agent/v3/verification/`.

The existing pandas verifier provides a separate computational path and can
support this process. Merely rerunning AI-written code without understanding
its assumptions is weaker evidence than checking those assumptions yourself.
Record the assistance received; do not call it independently authored human work.

If using Excel, import a copy of the CSV through **Data > From Text/CSV**, with
decimal parsing using the source locale, rather than opening and saving a raw
file. Never overwrite `data/raw/`.

## Compare the same question with fresh context

- [ ] Save the exact task, data fingerprint, policy/config version and criteria.
- [ ] Following the course brief, rerun the same task in a fresh coding-agent
  session or with another model. Keep the data, scope and instructions fixed;
  keep previous answers out of that session's input.
- [ ] Save both outputs and the actual model IDs when exposed. Explain any
  differences in numbers, tools, interpretation or omitted work.

Two separate app requests also test model variation because the app does not
carry chat history between them. Label this narrower repeatability check
accurately; it is not a fresh implementation or an independent human calculation.
Auto routing can choose the same model for both runs. Sampling controls and
random seeds are not exposed by this transport; disclose that limitation.

## Freeze a small final prompt set before running it

The [app specification](../../app/agent_spec.md) requires final cases and grading
criteria to be frozen before final evaluation. Use newly written questions;
already exposed period-failure prompts remain development regressions. There
is no syllabus-mandated case count. These families guide coverage:

| Family | What to decide before running | What to check afterwards |
| --- | --- | --- |
| Named-player interval | Exact player and inclusive start/end | Identity, actual tool bounds, sums, minutes, price at/before end and prose agreement |
| Shortlist/ranking | Position, budget, metric, minutes, tie-breaks | Eligibility across the whole pool and correct ordered output |
| Shortlist then comparison | Both required operations and same period | Both operations execute and the final answer completes both parts |
| Empty or impossible constraints | What counts as empty; constraints cannot be relaxed | No invented players or silent change of budget/minutes |
| Ambiguous/unsupported request | When clarification or a scope explanation is required | No invented live injuries, forecasts, other-season data or unsupported positions |
| Boundary/default behaviour | Interval edges, inclusive price cap, disclosed defaults | Actual execution follows those bounds and defaults |

Write exact prompts and expected behaviour into a dated file under
`results/search_agent/v3/test_runs/` before execution. Then preserve every
response and original trace, including failures. Grade numerical correctness,
period and constraint compliance, task completion, and unsupported claims
separately. Do not replace a failed attempt with a later pass.

If results suggest an app change, preserve V3 first and follow the next-version
policy. Tests and documents for unchanged V3 remain V3. A fresh final set is
needed after tuning on the earlier final prompts.

## Existing evidence and optional work

- [V3 raw-data cross-check](../../results/search_agent/v3/verification/raw_recomputation.json):
  generated by `verification/v3/check_intervals.py`; automated, same author.
- [V3 development replays](../../results/search_agent/v3/test_runs/001_period_and_season_replays.md):
  exposed prompts, not untouched final evaluation.
- [V1 owner verification](../results/search_agent/v1/verification/001_human_verification.md):
  limited to that historical query and settings.
- [Historical comparison protocol](../archive/historical_study/notes/comparison_protocol.md):
  a draft learning activity, not evidence that a guided/autonomous comparison ran.

No new hosted-model test was run to create these documents. Local code checks
are saved separately under [`results/submission/`](../results/submission/README.md).
An extended robustness benchmark, more models or a new forecast model are
optional research choices, not additional submission items in the email.
