# Error analysis

Status: AWAITING OWNER WRITING. This is a worksheet, not the completed assessed
document. The owner will explain the errors and their investigation in their own
words. Keep the original failures and later confirming evidence separate.

## For each error you choose

Replace these prompts with your account:

- **Task and expected behaviour:** What exactly did you ask? What would count
  as a correct response under the agreed scope?
- **Observed error and location:** What happened, in which version, prompt,
  model step, tool call, configuration or calculation?
- **Detection and reference:** How did you notice? What did you compare against:
  raw CSV rows, a separate calculation, a frozen instruction, or trace metadata?
- **Explanation:** What evidence supports why it happened? What remains a
  hypothesis? A model switch or long conversation alone does not establish cause.
- **Change and follow-up:** What changed in the prompt, standing instructions,
  context files, tool schema or code? Which new evidence tests that change?
- **Remaining limitation:** How narrowly does the evidence support the fix?

## Evidence available for you to inspect

These are source pointers, not a completed root-cause analysis or personal account.

| Candidate to discuss | Original record | Questions to investigate |
| --- | --- | --- |
| Requested first gameweeks versus a trailing interval | [V1 first-ten test](../results/search_agent/v1/test_runs/003_first_ten_gameweeks.md), [V2 first-five test](../results/search_agent/v2/test_runs/001_first_five_gameweeks.md) | Compare requested bounds, actual JSON arguments, and available tool parameters. Would a clearer user prompt alone have solved the tool's representational limit? |
| Full-season CSV versus the cutoff exposed to the model | [V1 follow-up, full-season case](../results/search_agent/v1/test_runs/002_user_tests_followup.md), [old snapshot configuration](../archive/transfer_demo/demo/scenario.json) | Which layer limited access: source data, prepared snapshot, policy, or tool? What did you initially assume? |
| Shortlist produced but comparison not completed | [V1 follow-up, shortlist/comparison case](../results/search_agent/v1/test_runs/002_user_tests_followup.md) | Inspect the successful observation and final response. Does the evidence support the missing-data hypothesis? Has this exact behaviour been retested in V3? |
| Duplicate gameweeks and tests with faulty expectations | [Historical mistake log](../archive/historical_study/mistakes.md), [preserved verification report](../archive/historical_study/results/10_verification_report.md) | If you include this earlier work, distinguish a faulty analysis from a faulty checker and name raw versus derived reference frames. |

For later period-related behaviour, inspect the
[V3 replay record](../results/search_agent/v3/test_runs/001_period_and_season_replays.md)
and the pandas report it links. Those replays establish results for exposed
development cases; they do not settle every other earlier failure.

If you discuss the final saved request for a top performer “across all positions”,
inspect its [original trace](../results/search_agent/v3/traces/20261119-175418-c46a36cea301482fbba6c3f19b697730.json).
The answer discloses a MID/FWD scope. Decide whether you consider that a useful
limitation statement or an unfulfilled request, and state your criterion before
grading. Do not silently count it as coverage of goalkeeper and defender research.

## Owner's account

The owner has supplied an account of discovering the configured coverage limit:

> I discovered that the scenario.json file contained this condition: "decision_gameweek": 20

The owner then asked Codex to make all gameweeks accessible and reports that the
CSV source stayed the same. The [original statement and source pointers](../results/submission/owner_accounts/2026-11-23_scope_and_handoff.md)
are preserved separately. The archived preparation code filters history to before
the decision week; this supports a configuration/snapshot explanation for limited
coverage despite a complete raw file. The later release changed more than the
configuration value, including the loader and explicit-interval tools.

The owner also recalls losing transfer-recommender calculation rules across
chats, possibly for goalkeepers and defenders. That uncertainty is retained.
The feature was removed, so the observation concerns the development process;
it is not evidence of a current research-app calculation defect.

The owner's post-change verification, supervision choices and future lessons
are still being discussed in the [conversation notes](reflection_questions.md).
The final error analysis remains unfinished and should distinguish this coverage
case from the separate first-versus-last interval failures.
