# First search agent: scope and iteration protocol

Status: first runnable model-directed search agent connected through the signed-in
Copilot CLI. Research tools and the frontend search entry are implemented.
Development smoke check passed; held-out agent evaluation remains pending.
This is historical research, not a forecast model.

## User-approved direction

Build the small search agent first, test it, record failures and iterate. Keep
the existing frontend. Limit this first version to player research, not squad
optimisation or future-point forecasts. Use the saved scenario before live data.

## Tools

- `describe_snapshot`: dates, historical price basis, supported scope and limitations.
- `lookup_players`: resolve names or clubs to season-specific IDs.
- `find_players`: MID/FWD, explicit price cap, window, minutes floor and ranking metric.
- `compare_players`: factual comparisons of IDs already returned by a tool.

Metrics: actual points, actual points/price, xG/90, xA/90 and xGI/90. The units and
meaning must appear in the answer. No single composite score or forecast is added.
Missing numeric evidence is unavailable, not silently replaced with zero.
Exactly-zero minutes produce unavailable per-90 rates. Double gameweek fixtures
are summed. Budgets are in price millions, with explicit inclusive/strict bounds.

## Controller requirements

The model may choose tools, inspect observations, ask a clarification or finish.
It may not run arbitrary code or access arbitrary files. Give it bounded steps,
validated arguments and an explicit stop condition. A free-text search must not
be described as a live agent while it is only fixed filtering or a recorded replay.

Every request should preserve its prompt, model identifier/settings where exposed,
tool names, arguments, observations, errors, snapshot identifier and final answer.
Keep credentials server-side in ignored local configuration. The key must not be
requested in chat, placed in browser JavaScript, or committed.

## Development cases

- Ask for MID at most a specified price, using actual points/price and explicit minutes.
- Change the price cap and confirm that the pool changes without constraint relaxation.
- Compare named players resolved through lookup, using the same window and units.
- Ask a vague question missing budget/position and check clarification or an explicit
  documented default; the controller must not invent squad context.
- Request unsupported current injuries or future-point certainty and check that the
  saved-data limitations are reported without invented evidence.
- Ask for an impossible shortlist and check an empty result with an explanation.

Freeze separate final evaluation requests and their grading rubric before tuning
on them. Development cases may be iterated; final cases must not become targets
for repeated prompt adjustment. If they are exposed and used for tuning, disclose
that use and designate a new evaluation set. Different wording alone does not
make a near-duplicate case independent.

Score correctness, constraint compliance, evidence-grounding, clarification,
tool-choice traces and honest limitations. Passing scripted tool tests does not
establish model/controller correctness. Do not optimise for agreeable answers or
preferred player names. Record both failures and repairs for the course reflection.

The historical analysis and `plan.md` are unchanged. Owner verification and the
guided-vs-autonomous/fresh-session course activities remain separate and pending.

## Setup record — 2026-11-19

Owner request: finish the search agent, then test and iterate, and assess whether
that process fits the assignment. Output at this stage: provider-independent
historical research tools, known-answer tests and the development/evaluation
protocol above. Runtime provider access is a pending user question; no API key is
requested in chat and no hosted model call is made by these files.

Harness: Codex desktop; exact model ID and sampling settings are not exposed.
Tool computations use no randomness or model calls. A passing tool suite is not a
passing agent evaluation. The controller and frontend search entry are not yet
implemented by this preparation step.


## Runtime update — 2026-11-19

Copilot CLI 1.0.114 sign-in confirmed. The connection check selected
GPT-5.6 Luna. The application uses Auto and records routing events, so subsequent
models may differ. See SEARCH_SETUP.md for reproducible launch instructions,
limits, evidence and the distinction between JSON actions and native tool calls.
The earlier setup record above describes the preparation stage, before runtime integration.
