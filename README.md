# Touchline — FPL research agent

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
- [Configuration](app/config.json): preserved GW19 cutoff and data fingerprints.
- [Executed model instructions](app/run_search_agent.py): the `POLICY` string.
- [User test records](results/search_agent/v1/test_runs): verification and failures.
- [Verification scripts](verification/README.md).
- [Archive index](archive/README.md): retired transfer demo and historical study.

The current snapshot is 2025/26 through GW19. Full-season and explicit arbitrary
interval support remain deferred. Historical prices are not live prices;
injuries are unknown. Each search is independent, so repeat relevant context.
The UI examples are suggestions, not claims that the model always succeeds.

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


Prototype evidence is separated into V1 and V2 in [the evidence index](results/search_agent/README.md). The active app is V2; the richer retired transfer interface is V1. Raw datasets are shared, and the GW19 cutoff and interval limitations are unchanged.
