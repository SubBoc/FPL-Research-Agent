# Offline FPL squad explorer

This folder contains a working local frontend and saved inputs for a small lecturer
demonstration. The interface uses a clearly labelled recent-actual-points baseline,
not a forecasting model. The numerical method in `agent_spec.md` section 6 still
needs a revised proposal and review; component-point forecasts are not implemented.

## Run the frontend

From the repository root, with an available Python 3.12+ interpreter:

```powershell
py -3 demo/serve_demo.py
```

Open `http://127.0.0.1:8765`. Stop the server with Ctrl+C. You can also invoke the
script with the existing venv if its base interpreter is available, or use another
Python 3.12+ executable directly. No third-party runtime packages are needed.

The server binds only to localhost and serves a fixed allowlist of frontend files
and the prepared data payload. No API calls or runtime language-model calls occur.
Squad edits and CSV import/export stay in the browser; files in the repository are
not rewritten by the server. Complete squads and partially entered drafts can be
saved in browser storage where available. Use Load example squad to reset.

The visual direction takes inspiration from the public FPLXI landing page and
product preview: pill navigation, white cards, purple accents and clear player
comparisons. Styling, shirt icons and code are original. No FPLXI account or assets
are required. Automatic screenshot recognition and FPL team-ID import are absent.

### Frontend checks

```powershell
py -3 demo/serve_demo.py --check
node demo/test_frontend.cjs
```

The first command validates inputs/assets without starting a server or writing
files. The optional Node command tests affordability boundaries, outgoing-player
club-limit accounting, ownership, positions, value/points ordering, low-evidence
filtering, quoted CSV parsing and invalid input rejection using built-in assertions.
Node is not needed to run the application.

## Files

- `scenario.json`: the demo season, decision gameweek, budget, agreed presentation
  preferences and provenance warnings. Technical defaults are editable starting
  values, not tuned parameters or approved final scoring formulas.
- `example_squad.csv`: a fictional, editable squad using real players from the
  scenario. It is not the owner's squad, an optimised squad, or a recommendation.
- `prepare_demo.py`: standard-library-only snapshot preparation and verification.
- `serve_demo.py`: a local server with descriptive recent-point aggregation.
- `web/`: the responsive HTML/CSS/JavaScript interface and pure constraint logic.
- `test_frontend.cjs`: dependency-free checks for the frontend's business rules.
- `SESSION.md`: the authorization, decisions and limitations of this setup task.
- `../data/derived/demo/history.csv`: only fixture records before the decision GW.
- `../data/derived/demo/players.csv`: a season-specific player catalogue with the
  latest historical market price, price GW and low-evidence flag.
- `../data/derived/demo/fixtures.csv`: the recorded fixture calendar for the horizon;
  contains no future scores, points, minutes or player performance.
- `../results/demo/01_preparation_report.json`: generated hashes, counts and checks;
  produced by `demo/prepare_demo.py`. These are data checks, not model validation.

## Prepare and check

Use Python 3.12 or newer. No new packages, account, API key or network connection
are needed. Scoped Git attributes keep source CSVs and demo files in their existing
LF format so a Windows checkout does not invalidate byte fingerprints. From the
repository root, use the existing interpreter if it works:

```powershell
.\.venv\Scripts\python.exe -B -X utf8 demo/prepare_demo.py
.\.venv\Scripts\python.exe -B -X utf8 demo/prepare_demo.py --check
```

Alternatively run the same script with an available Python 3.12+ interpreter
(for example `py -3 demo/prepare_demo.py --check`). Do not use `uv run`: the
original project's OneDrive/package-rebuild issue is unresolved. In this Codex
session the original venv could not find its base interpreter, so setup checks
used Codex's bundled Python without changing the venv or installing dependencies.

Preparation regenerates derived snapshots and the preparation report. It creates
an example squad only if one does not exist, preserving subsequent manual edits.
To deliberately replace the example squad with a fresh fictional one:

```powershell
.\.venv\Scripts\python.exe -B -X utf8 demo/prepare_demo.py --reset-example-squad
```

`--check` only reads files. It checks hashes, the history cutoff, fixture-only
calendar fields, source-to-snapshot agreement and squad validity. It does not
regenerate files or run any historical analysis pipeline. Failures return a
nonzero exit code.

## Edit the squad

Use player IDs from `players.csv` **in this season only**. The CSV columns are
`element,name,position,team,selling_price_millions`. The name, position and club
must match the catalogue; the checker reports mismatches instead of silently
correcting them. Selling prices and `bank_millions` are editable demo assumptions.
The initial selling prices equal the scenario's historical market prices; actual
owner selling prices cannot be recovered from this dataset. The example uses the
usual squad shape and club cap; these are demo constraints, not a recreation of
an owner's acquisition history.

You can send a screenshot in chat for transcription and confirmation. Screenshot
recognition inside the application, team-ID import and live refresh are not
implemented by this setup. A screenshot from another season needs a matching
scenario, not a blind cross-season ID join.

## Interface and model status

1. Load the example squad or enter/edit players, bank and selling prices.
2. Choose a player replacement, a position, or a general squad review.
3. Show affordable alternatives with recent actual points and descriptive evidence.
4. Default to recent actual points per purchase-price million, with a total-points
   switch. Both labels describe completed historical gameweeks, not forecasts.
5. Show differences against the existing player, without a transfer/keep verdict.
6. Hide low-evidence players by default, with an option to include flagged rows.

General review means separate single-transfer comparisons, not a combined transfer
plan. Each alternative checks position, affordability, existing squad membership
and club limits against the entered squad. Complete all slots for full squad
context; partial entry is labelled incomplete. Try in demo squad simulates one
change and updates the bank; it does not execute or recommend an actual transfer.

The planned model will estimate selected components with strong recent-form
influence. Its formulas, evaluation and points-based ranking switch remain future
work. Actual total FPL points used by this preview baseline must not be confused
with those planned selected-component estimates. No transfer/keep verdict or
invented squad rating is displayed.

## Historical replay limitations

The scenario deliberately uses one season and a fixed decision GW. Source hashes,
record counts and exact checks are in the generated report. The original raw
CSVs and historical `results/03_*` and `results/05_*` outputs are never rewritten.

Prices already exist in the supplied CSV (`value / 10` in millions); no API is
needed for historical demo prices. Old prices must not be labelled current.
Market collection timestamps and historical availability remain unverified.

The upcoming calendar is reconstructed from the *realised* fixtures in the source
file, including any recorded blanks or doubles. It is illustrative fixture context,
not proof of what a manager could have known at a historical deadline. Future
performance is excluded from the prepared history and player catalogue. The raw
file still contains outcomes and is not a blinded evaluation environment.

The owner's manual checks will follow a running prototype, per the owner's revised
instruction. They remain pending. This preparation does not satisfy those checks,
fresh-session replication, or the guided-versus-autonomous course activity.
