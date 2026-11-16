# Demo setup session — 2026-11-16

## Authorization

The owner requested: "please add the required files to my repo in a dedicated demo
folder and make sure to push these changes to my github repo."

Scope: prepare an offline historical demo's data, editable fictional squad,
configuration, provenance and reproducible checks. Preserve raw inputs and saved
historical results. Do not change `plan.md` or implement the pending points engine.

## Owner preferences carried forward

- Default to estimated selected-component points per purchase-price million;
  allow switching to total estimated component points.
- Include appearances, goals, assists, applicable clean sheets and goalkeeper /
  defender conceded-goals deductions; disclose omitted components.
- Strong influence of recent form; exact formulas still require review.
- Show the comparison, without a transfer/keep verdict.
- Hide low-evidence players by default with an option to include them.
- Use an editable squad and saved data for the lecturer demonstration. No team ID
  or app-based screenshot recognition is necessary for this stage.
- Perform independent owner checks after a runnable prototype; keep them pending.

## Setup choices

- Reuse the complete 2025/26 file, with a fixed historical decision GW and horizon
  in `scenario.json`. The choice is illustrative, not a new evaluation design.
- Keep executable setup/configuration in `demo/`, derived data in
  `data/derived/demo/`, and generated check evidence in `results/demo/`.
- Add scoped root Git attributes to preserve the existing LF bytes of raw CSVs
  and new demo artifacts across checkouts; no raw data content is changed.
- Use historical market prices. Initial fictional selling prices equal those
  prices and are explicitly editable assumptions.
- Use the original recent-minutes floor as an editable demo default, not a newly
  approved scoring parameter. Store all players; the flag supports a later toggle.
- Build a fictional legal-shaped squad deterministically, targeting moderate
  prices and regular minutes. This is sample input, not agent recommendations.
- Reconstruct only fixture-calendar fields from the horizon. Historical schedule
  availability remains unestablished; do not claim a pre-deadline backtest.
- No live requests, new packages or changes to the historical numerical method.

## Model / evidence record

Harness: Codex desktop. Model family exposed by the session: GPT-6; exact model ID
and sampling settings are not exposed and are not guessed. No model calls occur
inside the preparation script. No randomness is used.

Prompt/output record: the task prompt above and the preceding owner preferences
are summarised here; the complete interaction remains in the Codex chat. Output:
demo input files, preparation/check script and the generated preparation report.
Actual verification and commit/push results are reported in the completion reply;
this file does not pre-claim a successful push or completed human verification.

Environment observation: invoking the original `.venv/Scripts/python.exe` reported
that it could not find its base Python. Verification uses the bundled Python;
neither the venv nor the OneDrive/uv issue is repaired by this task.

## Frontend pass — 2026-11-16

Owner prompt: "Yes, for the frontend, take this as inspiration" with
https://fplxi.com/. The public landing page and its product-preview image were
inspected in the browser. The actual team page required login and was not inspected.

Output: original responsive frontend, local Python server, pure browser constraint
logic, Node assertion checks and revised demo instructions. No new runtime packages.
The title Touchline is a working demo name, not a change to the historical study.

The UI supports manual squad entry, selling prices and bank, example reset,
CSV import/export, player/position/squad exploration, low-evidence filtering,
comparison details and reversible sandbox substitutions. It shows recent actual
FPL points and points/price as a descriptive baseline; no forecast engine is
implemented and no component estimates, injuries or squad ratings are invented.

Agent checks: server input and asset validation; JavaScript syntax; assertion
checks for constraints/ranking/CSV input; browser checks of manual entry, CSV
import, ranking/position/evidence changes, squad review, comparison/sandbox update,
browser persistence and desktop/mobile layout. These are implementation checks,
not owner verification or evidence of forecasting performance. Browser-found
issues in stored-state handling and comparison labels were corrected.

Historical raw inputs, saved outputs, plan and points-model proposal are unchanged.
Model metadata remains as disclosed above; no exact model ID or sampling settings
became available. Full prompts, tool results and screenshots remain in this chat.
