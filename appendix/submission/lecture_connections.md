# Lecture concepts for the owner's reflection

These are discussion notes connecting the owner's reported experience to the
professor's lectures. They are not a finished personal reflection. Statements
about what the owner did must come from the owner's answers or explicit records;
the lecture framework does not establish the cause of a project error.

Sources reviewed: Abhinav Pandey's `Prompt-Context-Harness-Workshop.pdf` and
`Knowledge-for-Agents-20595.pdf`, supplied by the owner from the project's
`Theory` folder. Page references below are PDF pages, checked against the
original files. The workshop was visually inspected because its slides do not
provide extractable text. These summaries preserve the relevant concepts inside
the repo; no external lecture-file path is needed to understand the discussion.

## Building the agent and using the finished agent

The knowledge lecture distinguishes the coding agent that reads files and writes
and runs code from smaller agents implemented inside that code (page 3).
That distinction makes the owner's OpenCode experience directly relevant.

Use two clearly identified settings in the reflection:

- **Development:** working with OpenCode/Codex, reviewing changes, maintaining
  context and handoffs, and checking what was built.
- **Research app:** how Touchline interprets a question, selects validated
  tools, receives observations and reports an answer.

The first setting supplies a lesson about the building process. It does not
establish that the same context problem caused an error in the second.

## Context management and state outside the conversation

Workshop pages 13–15 explain finite context and the trade-offs among loading
everything, summarising progressively, retrieving material when needed and
compacting near the limit. Page 22 includes persistent files and Git as ways
to carry project state across sessions. Knowledge pages 37 and 40 connect this
to short standing instructions and loading detailed material only when needed.

The owner reports a rapidly filling context window and handoffs that retained
most information while losing some details. In the
[follow-up account](../results/submission/owner_accounts/2026-11-23_scope_and_handoff.md),
the owner recalls lost calculation rules in the initial transfer recommender,
possibly for goalkeepers and defenders. Preserve that uncertainty: exact omitted
formulas and paired handoff evidence have not been identified. The feature was
subsequently removed, so this illustrates the building process rather than an
unresolved defect in the current research app.

The experience is relevant to context engineering. Its frequency, token volume
and technical cause have not been independently measured, and it is not evidence
that context loss caused the app's period errors. A future practice to consider
is keeping scope, calculation rules, completed work, unresolved issues and evidence
paths in persistent notes, then checking important rules after a handoff. That
last practice is a discussion suggestion; the owner's explicitly stated next-time
priorities are a smaller prototype, verified iterations and manual CSV spot checks.

## Domain knowledge and the unit of observation

Knowledge pages 4, 23 and 30 distinguish allowed labels from the things,
relationships, meanings and rules in a domain. Applied here, a player, fixture
and gameweek are different things. Multiple fixtures can occur in one gameweek;
repeated player-gameweek rows are not automatically duplicate observations.

The [historical mistake log](../archive/historical_study/mistakes.md) records an
incorrect duplicate-handling step. The
[project taxonomy](../../fpl_data_taxonomy.json) now documents fixture-level keys
and double-gameweek rules. The standing duplicate-inspection rule is in
[`AGENTS.md`](../../AGENTS.md). These provide material for explaining how domain
knowledge becomes instructions and checks.

The filename `fpl_data_taxonomy.json` does not mean every part of that file is a
classification taxonomy: its field meanings and relationships also perform the
data-dictionary/domain-model role discussed under ontology in the lecture.
The owner should explain the mistake and their own role in detecting it rather
than merely claim to have implemented an ontology.

## User prompts, system instructions and tool capabilities

Workshop pages 9–11 distinguish a request from standing behaviour. Page 16
describes structured tool calls and the observations fed back into context.
Page 26 brings prompt, context and the surrounding harness together.

For this project, distinguish:

- The owner's question to the research app.
- The runtime `POLICY` in [`app/run_search_agent.py`](../../app/run_search_agent.py).
- The coding agent's project instructions in [`AGENTS.md`](../../AGENTS.md).
- Tool parameters, validation and deterministic calculations in Python.

The [first-five failure](../results/search_agent/v2/test_runs/001_first_five_gameweeks.md)
records a trailing-window action where an early interval was requested; the old
tool interface lacked explicit start/end arguments. The
[V3 replay record](../../results/search_agent/v3/test_runs/001_period_and_season_replays.md)
documents later explicit-interval tools and checks. This supports discussing
why clear wording must be matched by capabilities the tools actually expose.
It does not show that any arbitrary prompt revision alone would fix the problem.

Ask the owner which wording, persistent rule or requested implementation change
they actually made, and what they checked afterwards. Keep the old snapshot
cutoff distinct from substituting a trailing interval.

The owner has now reported discovering the decision-gameweek setting in the
scenario file and asking Codex to broaden access. This is an example of looking
beyond the visible answer to inspect the system's configured scope. The archived
code restricts history to before that decision week; the current configuration
uses the same source CSV with explicit season bounds. Having a complete source
file and exposing all of it to the tools are different properties. The account
does not yet establish the owner's post-change numerical check.

## Verification, autonomy and future reliance

Workshop pages 21–22 distinguish model-directed tool loops, fixed workflows,
rules before execution and checks afterwards. Knowledge pages 46 and 54 connect
checking routines and error records to later improvements; page 48 favours
complexity matched to the task.

The owner's decision to narrow the project fits a discussion of scope and useful
complexity. Their initial expectation of reliable operation and later discovery
of errors support a reflection about changing beliefs. The owner has now stated
the intended future practice: verify a small prototype's basics before adding
features and continue personal manual checks of the CSV.

The missing part is the chain **expectation, observed error, reference used,
supported explanation, change, follow-up evidence, future practice**. Select a
small number of consequential examples and explain this chain, rather than
trying to mention every lecture term within one page.

An existing [owner-executed recomputation](../results/search_agent/v1/verification/001_human_verification.md)
used a separate pandas code path supplied by Codex. That is useful verification
with an explicit scope and authorship limit. It is distinct from independently
authoring the checker or validating every version and prompt.

The [latest owner account](../results/submission/owner_accounts/2026-11-23_verification_and_lessons.md)
also reports a manual Bruno Fernandes check and traceability through errors,
verification, version control and archives. The located trace and later raw-data
calculation are linked with their wording and scope limits. A fresh-session
comparison has not been established by that account. Successful tests on exposed
prompts do not guarantee general accuracy. Specific lecture exercises remain
examples to adapt to the current descriptive research task, rather than new
submission requirements.
