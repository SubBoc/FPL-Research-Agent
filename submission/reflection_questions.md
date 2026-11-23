# Reflection conversation

The owner writes the reflection and error analysis. The assistant asks questions,
organises the owner's answers, points to evidence, and checks factual claims.
It must not convert a suggested explanation into something the owner experienced.

## Owner's initial answers

Recorded from the owner's chat response on 23 November 2026. These working
notes are lightly edited for spelling and organisation. They are the owner's
account, not a completed reflection or independently established root-cause analysis.

### Motivation and scope

The owner is a football fan and chose the Premier League because of its data
availability. FPL added a gamification element. The initial goal was a transfer
recommender and squad-evaluation agent, involving live data retrieval, complex
calculation rules and agentic recommendations. The owner judged that scope
infeasible within the course project's timeframe and narrowed it to historical
research for FPL players interested in Premier League player data from the saved
season. A detailed season CSV was readily available online and became the data
source. The precise download URL is not supplied by this account.

### Initial expectations and encountered problems

This was the owner's first experience building an agent. Initially, the owner
expected it to work without major issues; more testing exposed more problems:

- Handling double gameweeks.
- A restricted gameweek interval being returned instead of the intended scope.
- A request for the first five gameweeks returning a recent trailing interval.
- During development in OpenCode, the context window filling quickly. The owner
  repeatedly created handoff files and started new chats. Most context survived,
  while some details were lost. A concrete example of a lost detail has not yet
  been supplied.

The owner asked whether the development-process experience belongs in the
reflection. It does: the lectures explicitly cover both coding agents and
agents built inside the code. Label the two experiences clearly and do not infer
that context loss caused the research app's period errors.

### Evidence clarification before writing the error account

Keep these related observations separate:

- [V1 first-ten request](../results/search_agent/v1/test_runs/003_first_ten_gameweeks.md):
  the saved request asks for GW1–10; the actual trailing-window call returns
  GW10–19. This is the source of the owner's GW10–19 example.
- [Full-season request in the V1 follow-up](../results/search_agent/v1/test_runs/002_user_tests_followup.md):
  the prepared snapshot is capped at GW19, although the raw season contains
  later gameweeks. This is a different scope problem.
- [V2 first-five request](../results/search_agent/v2/test_runs/001_first_five_gameweeks.md):
  GW1–5 was requested but GW15–19 was returned.

Those intervals are recorded in the linked results, produced through the
version-specific app runners and research tools. The accompanying original
traces are the execution evidence. They support the mismatches, not a claim
that the owner personally inspected every trace or independently recomputed
every statistic.

## Current follow-up questions

Asked in the chat after reviewing the lecture materials; answers pending:

- For the first-five error, what did you personally do to establish it was wrong:
  notice the returned interval label, inspect a tool call, compare the CSV, or
  something else? Did you change your prompt, request a code/tool change, or both?
- Can you recall a specific detail lost or changed after starting a new chat,
  and what the handoff successfully preserved? If not, record that honestly.

The [lecture connections](lecture_connections.md) identify useful concepts for
later discussion. The existing Word document beside the repo was locked during
the earlier review; none of its contents has been inferred.

## Later rounds

Ask only a small related set at a time, building on what the owner actually says.

### Prompt engineering and system instructions

- Give an example of an early user prompt and a later version. Which ambiguity
  did you remove, and what evidence showed whether the revision helped?
- Which `AGENTS.md` rule came from a real mistake? How is that persistent
  instruction different from repeating a request in a user prompt?
- The app also has a `POLICY` string in its Python runner. How do those runtime
  instructions differ from the coding agent's project instructions?

### Context window and handoffs

- When you moved from OpenCode to Codex or opened a fresh chat, what information
  needed to survive? Which handoff file actually helped? What did it omit?
- Did the agent lose or misapply a decision after a long conversation? What
  evidence supports a context explanation, rather than a configuration error?
- What belongs in a short always-loaded instruction file, and what is better
  retrieved from a taxonomy, specification, trace or result file when needed?
- Does the app remember earlier questions? How did that affect how you prompted it?

### Tool calls, workflows and autonomy

- In a failed request, did the model choose the wrong tool/arguments, did Python
  compute incorrectly, or did the final prose fail to use a correct observation?
- Which actions gathered knowledge, extended calculation capability, or changed
  files? Which ones did you supervise, and which did you let the agent decide?
- Did you compare a guided workflow with an autonomous attempt? If so, what was
  held constant and what choices differed? If not, record that honestly.
- How would you check a multi-step request where the first tool call succeeds
  but the requested comparison never happens?

### Verification and changed beliefs

- What result did you recompute yourself, from which source, and using which
  method? What did that establish beyond the fact that the code ran?
- Did a checker ever contain a wrong expectation or a verdict that could not fail?
  What does that imply about trusting an all-green test report?
- What changed when you repeated the same question with fresh context or another
  model? Were differences numerical, interpretive, or only wording?
- What do successful development replays establish, and why would you keep
  separate final cases? Which uncertainty remains after the latest tests?

### Future reliance

- Which decisions would you delegate next time, and which would you retain?
- What concrete practice would you change before another AI project, and why?
- How did an observed failure update your initial belief about what the agent
  could do reliably? Avoid claiming time savings or better decisions unless measured.

## Evidence and authorship

Use the [error worksheet](error_analysis.md) and
[requirements](requirements.md) to locate records. Distinguish what you checked
personally from code written or checks run by Codex. Preserve your rough answers
here before condensing them into [the one-page reflection](reflection.md).
