# Touchline — historical FPL research agent

Touchline answers historical player-research questions using a saved Premier
League season. A model selects validated Python tools; the tools calculate
statistics from the CSV and save supporting evidence.

## Problem statement

A player of the Fantasy Premier League (FPL) game interested in researching past performance needs to turn fixture-level season
data into answers about players over a chosen gameweek range and budget.
Answering each question manually requires filtering records, aggregating
fixtures and calculating comparable metrics, including multiple fixtures in
double gameweeks.

Touchline V3 addresses this research task through natural-language questions
and validated data tools. It finds and compares midfielders and forwards in the
saved 2025/26 season and exposes the supporting calculations and tool evidence.
Its objective is historical research; time savings and decision benefits have
not been measured.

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

All frontend files, Python agent code and source CSVs are included. There is no
frontend build step, database setup or snapshot-generation step. The website
and local data checks need only Python; **new AI answers additionally need a
compatible Copilot CLI, the reviewer's own Copilot access and an internet connection**.

### 1. Get the project

Clone the repository with Git:

    git clone https://github.com/SubBoc/FPL-Recommender-Agent.git
    cd FPL-Recommender-Agent

Alternatively, extract the submitted ZIP and open a terminal in the folder
containing this README and the app folder. Keep the whole folder structure.
The author's local virtual environment and credentials are not needed or included.

### 2. Install the prerequisites

Install [Python](https://www.python.org/downloads/), version 3.12 or later.
Python 3.12 is recommended when reproducing the recorded verification environment.
The app uses only the Python standard library, so no pip install is needed to
open the website. Node.js is not a frontend dependency.

For live questions, follow the
[official Copilot CLI installation instructions](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli).
For example, Windows users with WinGet can run:

    winget install GitHub.Copilot

On macOS with Homebrew:

    brew install --cask copilot-cli

GitHub documents PowerShell 6+ for its Windows CLI. Its optional npm installation
route requires Node.js 22+; using npm is not required by this app. Copilot access
and organization policies are controlled by GitHub and the reviewer's account.

### 3. Sign in for live questions

Confirm the CLI is available, then authenticate with your own account:

    copilot --version
    copilot login

Follow the browser sign-in instructions. The interactive CLI also supports
/login; see [GitHub's authentication guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/authenticate-copilot-cli).
Each research question uses the signed-in account's allowance.

If the executable is installed outside PATH, set FPL_COPILOT_PATH to its full
path before starting the server. In Windows PowerShell, for example:

    $env:FPL_COPILOT_PATH = 'C:\path\to\copilot.exe'

On macOS/Linux, the equivalent is:

    export FPL_COPILOT_PATH="/full/path/to/copilot"

Use your actual installed executable path. The author's Windows home-directory
fallback is a convenience and is not required for another person's setup.

### 4. Check the files and open the website

From the repository folder:

| System | Check data and assets without contacting a model | Start the website |
| --- | --- | --- |
| Windows | `py -3 app/serve.py --check` | `py -3 app/serve.py` |
| macOS/Linux | `python3 app/serve.py --check` | `python3 app/serve.py` |

Use python instead if that is the Python 3.12+ executable on your system; an
existing virtual environment's Python executable also works. Open
[http://127.0.0.1:8766](http://127.0.0.1:8766), keep the terminal open, and stop
the server with Ctrl+C. The page can open without Copilot, but submitting an AI
question requires the setup above.

Try this complete example in the website:

> Find three midfielders at most £6m by total points over GW29–38, minimum 180 minutes.

The terminal alternative uses the same runner:

    python app/run_search_agent.py "Find three midfielders at most £6m by total points over GW29–38, minimum 180 minutes."

### What has been reproduced

The exported repository passed the app and data checks on the development
Windows machine without relying on its .git folder or .venv. This is package
reproducibility, not a separate clean-OS or fresh-account installation test.
macOS/Linux launch commands are provided but were not executed on those systems.

The locally inspected CLI is
[Copilot CLI 1.0.114](https://github.com/github/copilot-cli/releases/tag/v1.0.114);
the [version record](results/reviewer_setup/copilot_version_2026-11-23.txt) and
[required flag inspection](results/reviewer_setup/required_cli_flags_2026-11-23.txt)
identify that setup. A newer CLI may require a compatibility check. Auto model
routing and unavailable sampling controls mean identical AI wording or tool
choices are not guaranteed, even with the same code and CSV.

Without Copilot access, the reviewer can still inspect the code, run local data
checks and unit tests, and read the saved responses and tool evidence through
[VERIFICATION.md](VERIFICATION.md).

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

The root [taxonomy](fpl_data_taxonomy.json) is the current data dictionary and
domain contract: field meanings and roles, allowed labels, metric definitions,
period/price conventions and validation coverage. Its edition number is separate
from the app version. Workflow and model instructions are documented in the
[agent specification](app/agent_spec.md) and executed in the Python runner;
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
