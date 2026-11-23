# Touchline — historical FPL research agent

Touchline answers historical player-research questions using a saved Premier
League season. A model selects validated Python tools; the tools calculate
statistics from the CSV and save supporting evidence.

## For the evaluator

These are the main project materials, in suggested reading order.

| Material | Where to start | Assessment relevance |
| --- | --- | --- |
| Analysis | [ANALYSIS.md](ANALYSIS.md) | Question, data, method, worked results and interpretation |
| Agent code | [app/](app/), [agent specification](app/agent_spec.md) | Current model policy, tool loop, calculations and interface |
| Verification | [VERIFICATION.md](VERIFICATION.md) | What was checked, against what, outcomes and limitations |
| Error analysis | [ERROR_ANALYSIS.md](ERROR_ANALYSIS.md) | Errors, investigation, changes and evidence |
| Personal reflection | [REFLECTION.md](REFLECTION.md) | The owner's experience and lessons |
| Optional supporting history | [appendix/](appendix/README.md) | Earlier prototypes, preserved failures, study and working notes |

The personal documents remain drafts for owner review. The verification guide
identifies remaining evaluation activities; passing code checks is not a general
accuracy guarantee.

## Run the current app

Requirements: Python 3.12+ and a signed-in GitHub Copilot CLI account with
available usage. The app uses only the Python standard library.

    python app/serve.py

Open [the local app](http://127.0.0.1:8766). If Copilot is not on PATH, set
FPL_COPILOT_PATH to its executable; Windows also checks
~/copilot-win32-x64/copilot.exe. Requests use the signed-in user's allowance.

Terminal alternative:

    python app/run_search_agent.py "Find three midfielders at most £6m by recent points per million, minimum 180 minutes."

The current app is V3. It researches midfielders and forwards in the complete
saved 2025/26 season. It supports inclusive gameweek intervals and historical
prices recorded at or before the interval end. It does not provide live
injuries, future-point forecasts or a squad-transfer service. Each question is
independent; repeat relevant context. Check the actual tool intervals alongside
the answer.

## Repository structure

| Folder | Contents |
| --- | --- |
| [app/](app/) | Current agent, data tools, local UI, specification and unit tests |
| [data/](data/README.md) | Original CSV inputs |
| [results/](results/README.md) | Current-version traces and verification evidence |
| [verification/](verification/README.md) | Runnable current checks and reproducibility tools |
| [appendix/](appendix/README.md) | Historical versions, old evidence, working notes and relocation index |

The root [taxonomy](fpl_data_taxonomy.json) defines the data fields and checks;
[AGENTS.md](AGENTS.md) contains project instructions for the coding agent.
[Configuration](app/config.json) pins the raw source fingerprint. Raw data are
unchanged. Questions and returned football statistics are sent to Copilot;
credentials remain in its local authentication store.

## Checks and submission

    python app/serve.py --check
    python -m unittest discover -s app -p "test_*.py"
    node --check app/web/app.js

For the separate pandas checks, install the optional dependencies:

    python -m pip install -r verification/requirements.txt
    python verification/shared/audit_submission.py

Use an existing virtual environment's Python executable if python is not on
PATH. The [verification guide](VERIFICATION.md) explains the saved results and
check methods. The app itself needs no third-party Python package.

After reviewing the documents and completing the remaining checks, commit and
push the final state, then export that same commit:

    git -c core.autocrlf=false archive --format=zip --output=../FPL-Recommender-Agent-submission.zip HEAD
    python verification/shared/check_submission_zip.py ../FPL-Recommender-Agent-submission.zip

Submit the [GitHub repository link](https://github.com/SubBoc/FPL-Recommender-Agent)
and the ZIP in Blackboard by the date in the
[submission instructions](appendix/submission/requirements.md). Everything
needed to inspect the project is in this repository.
