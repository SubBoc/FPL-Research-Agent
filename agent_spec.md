# Current agent specification

Updated 2026-11-19. The current product is a small historical FPL research agent.
The retired transfer recommendation proposal is in
[the archive](archive/transfer_demo/agent_spec.md).

## Purpose and scope

Find and compare midfielders and forwards using actual points, actual
points per £m, xG/90, xA/90 and xGI/90. The user supplies a question; the model
chooses from validated research tools and answers using the returned evidence.
The interface centres on that question, response and evidence.

## Current data limits

[app/config.json](app/config.json) fixes the saved 2025/26 snapshot before GW20
(completed GW1–19). The full raw CSV is retained, but the tools still use the
preserved GW19 snapshot. Full-season access was explicitly deferred by the
owner during the cleanup. No transfer forecasts, squad analysis, live prices
or current injury information are provided.

Windows are trailing lengths ending at GW19; the default is five completed
gameweeks. Explicit earlier intervals, such as GW1–10, are not yet expressible
by the tool interface. This limitation caused the recorded Xhaka test failure;
the cleanup does not repair it. Full-season and multi-step tool-use issues
remain separate development work.

## Executed behaviour

- Model instructions: `POLICY` in [app/run_search_agent.py](app/run_search_agent.py).
- Tools and calculations: [app/search_tools.py](app/search_tools.py).
- Snapshot loading and fingerprint checks: [app/snapshot.py](app/snapshot.py).
- Four tools: describe snapshot, look up players, find players, compare players.
- The existing policy requires position and budget for shortlists. Default
  eligibility is 180 minutes in the selected window; an inclusive price cap.
- The model emits JSON actions. Python validates the action and executes only
  the allowed research functions. This is a CLI-based loop, not native tool
  schemas or the Copilot SDK. Built-in Copilot tools and MCP servers are disabled.
- Six model requests maximum, 60 seconds per subprocess, elapsed-time check
  before each step. Existing runtime limits are retained; they are not a hard
  total spending cap. Auto routing may select different models across steps.

## Evidence and evaluation

Prompts, outputs, model-routing metadata, action arguments, observations and
errors go to `results/search_agent/`. Sampling settings and seeds are not
exposed. Statistics are deterministic; zero minutes give unavailable per-90
values, and missing evidence is flagged. Exact player-fixture duplicates must
not inflate totals; distinct double-gameweek fixtures are retained.

The [test records](results/search_agent/v1/test_runs) preserve both successes and
failures. Human-executed pandas verification is under `verification/`. Existing
development cases must not be relabelled as untouched final evaluation cases.
Freeze separate final cases and grading criteria before tuning on them. Score
correctness, constraints, tool choices, grounding, clarification and limitations.

The archived historical study has its own frozen plan and verification status.
Course-workflow comparisons and independent historical headline checks are not
marked complete by the current search-agent tests.


Prototype evidence is separated into V1 and V2 in [the evidence index](results/search_agent/README.md). The active app is V2; the richer retired transfer interface is V1. Raw datasets are shared, and the GW19 cutoff and interval limitations are unchanged.
