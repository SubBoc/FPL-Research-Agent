# Run the historical search agent

Requires Python 3.11+ and the signed-in GitHub Copilot CLI. No additional Python
packages or Azure deployment are required. Model calls use the signed-in user's
Copilot allowance. A professor needs their own Copilot access and sign-in.

Set FPL_COPILOT_PATH to the full copilot executable path if it is not on PATH.
The Windows fallback is ~/copilot-win32-x64/copilot.exe.

Run `python demo/serve_demo.py --port 8766`, then open
http://127.0.0.1:8766 and use Research players. The squad preview remains local;
research questions and tool evidence are sent to Copilot. Squad edits are not
sent to the research agent. Never put credentials in source files or Git.

Terminal alternative:
`python demo/run_search_agent.py "Find three midfielders at most 6 million by recent points per million, minimum 180 minutes."`

Implementation: Python bounds the loop to six model requests. Copilot returns
JSON actions; Python validates and executes only the four research tools.
This uses a CLI transport, not the Copilot SDK or native function-call schemas.
Copilot's built-in tools and MCP servers are disabled by an explicit tool
allowlist with no matching built-in tools. Each model request has a 60-second
timeout and the CLI minimum supported credit ceiling of 30 credits. That is a
ceiling per request, not an expected cost or a total application spending cap.
One browser search at a time is allowed. Refreshing does not cancel a request.

Prompts, outputs, model-routing events, arguments, observations and errors are
stored under results/search_agent. Do not enter private information. Automatic
model routing can change the model across steps; inspect traces for actual IDs.
Sampling settings are not exposed. No random calculations are used.

The initial development smoke request used saved 2025/26 data before GW20.
It passed the constraint assertions recorded in connection_verification.json.
This establishes a working connection and tool loop, not general model accuracy.
Follow SEARCH_AGENT_SCOPE.md for development and untouched final evaluation.
No live prices, squad-ID access, point forecasts or transfer verdicts are provided.

Checks: `python -m unittest discover -s demo -p test_search_tools.py`,
`python demo/serve_demo.py --check`, `node demo/test_frontend.cjs`.
