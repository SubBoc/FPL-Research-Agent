# Touchline V3 — FPL research agent

Ask a question, inspect the response and review the data-tool evidence.
The active app researches midfielders and forwards using a saved historical
snapshot. It does not perform transfers or forecast future points.

## Project submission

The [submission index](submission/README.md) maps the assessed materials.
The [requirements checklist](submission/requirements.md) records the latest
submission email and the syllabus criteria. The [analysis](submission/analysis.md)
explains the question, method and a traceable worked result.

**The submission still needs owner review and final checks:** the
[error analysis](submission/error_analysis.md) and
[concise personal reflection](submission/reflection.md) are substantive drafts
organised from the owner's answers. [Working answers](submission/reflection_questions.md) and a
[final-check worksheet](submission/final_checks.md) support that work.

| Location | What to find |
| --- | --- |
| `app/` | Current agent, validated Python data tools, local server, frontend and unit tests |
| `agent_spec.md`, `app/config.json` | Current scope, period and price rules, data fingerprint and defaults |
| `AGENTS.md`, `fpl_data_taxonomy.json` | Coding-agent standing instructions and data definitions/check requirements |
| `data/raw/` | Original CSVs, included in the repository and never edited |
| `submission/` | Assessed-document drafts, analysis, instructions and owner checks |
| `results/search_agent/` | Versioned model traces, reported failures, test records and verification outputs |
| `results/submission/` | Dated submission audits and reproducible code-check logs |
| `verification/` | Separate raw-data and submission verification scripts |
| `versions/` | Prototype history and preservation policy |
| `archive/` | Earlier runtimes and the historical study, including its frozen plan, analysis and mistake log |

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
- [Current V3 test records](results/search_agent/v3/test_runs): development replays and their limits.
- [All prototype evidence](results/search_agent/README.md): original owner tests,
  failures, traces and version-specific verification.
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
scripts, install the optional requirements:

```powershell
python -m pip install -r requirements-verification.txt
```

If Python is available only inside an existing Windows virtual environment,
use `.\.venv\Scripts\python.exe` in place of `python`. Creating a new environment
is optional for the standard-library app. The existing project has a documented
OneDrive locking issue with `uv run`; direct Python invocation avoids its rebuild
step.

The archived study retains its original dependency specification and evidence.


Prototype evidence is separated by version in [the evidence index](results/search_agent/README.md). The active app is V3; V1 and V2 runtimes and evidence are preserved. See [the version policy](versions/README.md).

V3 raw-data cross-check: `python verification/v3/check_intervals.py` (requires pandas).
That verifier replaces its own report when run directly. To preserve
earlier evidence and run the checks in an isolated copy, use:

```powershell
python verification/shared/audit_submission.py
```

This runs local checks without hosted-model calls, preserves new evidence under
`results/submission/`, and reports unfinished documents separately from code
checks. It does not grade the owner's writing or establish general model accuracy.

The located Bruno Fernandes result has its own [verification record](results/search_agent/v3/test_runs/002_bruno_last_ten_verification.md).
Recompute it without a hosted model call using
`python verification/v3/check_bruno_last_ten.py`; each run preserves new evidence
and grades numerical agreement separately from the original prompt's position scope.

## Preparing the Blackboard ZIP

After completing and reviewing the documents, commit and push them, then export
the same commit that is on GitHub. From the repository root:

```powershell
git -c core.autocrlf=false archive --format=zip --output=../FPL-Recommender-Agent-submission.zip HEAD
```

The explicit Git setting preserves committed file bytes on Windows. Verify the
export, including a preflight after extraction, with:

```powershell
python verification/shared/check_submission_zip.py ../FPL-Recommender-Agent-submission.zip
```

The ZIP contains tracked source, data, documents and evidence; it excludes local
authentication, `.git` and the virtual environment. Submit the
[GitHub repository link](https://github.com/SubBoc/FPL-Recommender-Agent) together
with that ZIP in Blackboard's Individual AI assignment. An earlier draft ZIP
must be replaced after the owner finishes the writing.
