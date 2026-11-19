# Touchline V3 — FPL research agent

Ask a question, inspect the response and review the data-tool evidence.
The active app researches midfielders and forwards using a saved historical
snapshot. It does not perform transfers or forecast future points.

## Run locally

Requirements: Python 3.12+ and a signed-in GitHub Copilot CLI account with
available usage. The app itself uses only the Python standard library.

```powershell
python app/serve.py
```

Open http://127.0.0.1:8766. If Copilot is not on PATH, set `FPL_COPILOT_PATH`
to its executable. Windows also checks `~/copilot-win32-x64/copilot.exe`.
Each question uses the signed-in user's Copilot allowance. Another person needs
their own access and sign-in. No Azure deployment or API key is required.

Terminal alternative:

```powershell
python app/run_search_agent.py "Find three midfielders at most £6m by recent points per million, minimum 180 minutes."
```

## Read first

- [Current specification](agent_spec.md): scope, tools, defaults and limitations.
- [Configuration](app/config.json): complete GW1–38 season and source fingerprint.
- [Executed model instructions](app/run_search_agent.py): the `POLICY` string.
- [User test records](results/search_agent/v1/test_runs): verification and failures.
- [Verification scripts](verification/README.md).
- [Archive index](archive/README.md): retired transfer demo and historical study.

V3 uses the full saved 2025/26 season, GW1–38. Ask for the first or last
gameweeks, an explicit inclusive interval, or the whole season. Prices are
historical values recorded at/before the requested interval end. Injuries and
live prices are unknown. Each request is independent: repeat relevant context.
The interface displays actual tool intervals; check these alongside the answer.

Questions and returned football statistics are sent to Copilot. Credentials stay
in the CLI's local authentication store, outside source control. Request traces
are saved locally; review them before committing private future queries.

## Checks

```powershell
python app/serve.py --check
python -m unittest discover -s app -p "test_*.py"
node --check app/web/app.js
```

The app has no third-party Python dependency. For the separate owner verification
script, install the optional requirements in `requirements-verification.txt`.
The archived study retains its original dependency specification and evidence.


Prototype evidence is separated by version in [the evidence index](results/search_agent/README.md). The active app is V3; V1 and V2 runtimes and evidence are preserved. See [the version policy](versions/README.md).

V3 raw-data cross-check: `python verification/v3/check_intervals.py` (requires pandas).
