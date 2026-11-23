# Reflection conversation

The owner writes the reflection and error analysis. The assistant asks questions,
organises the owner's answers, points to evidence, and checks factual claims.
It must not convert a suggested explanation into something the owner experienced.

## Current round

Questions asked in the chat; answers have not yet been recorded:

- Why FPL? Who did you want to help, and how did the goal change from the
  original analysis/transfer idea to the current research app?
- Which error taught you the most? What did you expect, how did you notice
  and verify the error, and what did you change in your prompts, standing
  instructions, handoff files or tool design?

Owner's answers: pending. The existing Word document beside the repo was locked
when inspected; no content has been inferred from its filename.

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
