# Touchline V3 — current agent specification

Updated 2026-11-19. [Version policy and history](../appendix/versions/README.md).

## Purpose

Historical FPL player research for midfielders and forwards. A model chooses
validated data tools to answer questions about actual points, points per £m,
xG/90, xA/90 and xGI/90. The user can inspect the supporting tool evidence.
No live data, injury status, squad optimisation or future-point forecasts.

## Data and periods

[app/config.json](config.json) specifies the complete saved 2025/26 CSV,
its fingerprint and inclusive available bounds GW1–38. V3 reads all raw rows,
drops only fully identical copies and rejects conflicting player-fixture keys.
Raw data remain immutable. The root dictionary separates the active data contract
from retained unused columns and identifies runtime versus offline validation.
The loader consumes its ordered schema and raw position labels; the full document
is not a model prompt or an executable validator. The separate contract checker
verifies vocabularies, tool parameters and documented aggregation rules. Broader
semantics for unused source columns are not all validated by the current app.

Both statistics tools accept inclusive `start_gameweek` and `end_gameweek`, OR
a trailing `window_gameweeks`, never both. First five is GW1–5; first ten is
GW1–10; last five is GW34–38; full season is GW1–38. Unspecified period defaults
to the last five and must be disclosed. Invalid ranges are rejected, not clipped.

The model instructions explain this contract. A deterministic guard recognises
common unambiguous first/last-N, GW a–b and season phrases and rejects conflicting
statistics actions before execution. This is not a complete natural-language
parser; ambiguous or more complex requests can still require clarification.

Player prices and club context use the latest recorded fixture row at/before
the requested end GW, with GW/kickoff/fixture ordering. The price gameweek is
returned and stale prices flagged. These recorded prices are not verified
deadline-time market snapshots. No later-season price is substituted into an
early-season query; unavailable prices/statistics remain unavailable.

## Runtime

- Version: [app/version.json](version.json); next changed prototype is V4.
- Model policy and bounded loop: [app/run_search_agent.py](run_search_agent.py).
- Tool formulas and constraints: [app/search_tools.py](search_tools.py).
- Read-only data loading: [app/snapshot.py](snapshot.py).
- Period guard: [app/periods.py](periods.py).
- Four tools: describe snapshot, look up individual player names, find players,
  compare observed IDs. Lookup returns identity, not a potentially misleading
  end-season price. Period-specific prices come from statistics tools.
- Shortlists still require position and budget. Default minutes floor is 180
  over the selected interval; the cap is inclusive unless requested otherwise.
- Statistics sum distinct fixtures, including double gameweeks. xGI/90 equals
  90 times summed xG plus xA divided by summed minutes. Zero minutes yields an
  unavailable per-90 rate. Missing evidence is not silently zero-imputed.
- Absent fixture rows contribute zero totals only for a player with a record
  at/before the interval end, with a warning if the interval has no rows.
- The model emits JSON actions; Python validates and executes only research
  functions. Copilot's built-in tools and MCP servers remain disabled. Six model
  requests, 60 seconds per subprocess and an elapsed-time check before each
  step are retained. Auto routing may change models. Sampling settings/seeds
  are not exposed. These limits are not a hard total spending cap.

## Evidence and limitations

V3 traces go to `results/search_agent/v3/traces/`; human-readable cases to
`v3/test_runs/`; automated or owner verification outputs to `v3/verification/`.
The frontend displays the actual tool periods separately from model prose.
The old V1/V2 failures remain in their version folders. Do not claim a general
accuracy guarantee from development replays or passing code tests.

The pandas verifier in `verification/v3/check_intervals.py` is a separate raw-CSV
calculation written and run by Codex, not an independent author or a new human
verification. The owner can inspect and execute it. Separate untouched final
cases and grading criteria must be frozen before final evaluation.

The original historical study's frozen plan and pending checks remain separate.
See [the evidence index](../results/search_agent/README.md) for all versions.
