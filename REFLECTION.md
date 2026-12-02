# Personal reflection

I chose Fantasy Premier League because I am a football fan, and with the English Premier League being the most popular competition in the world, its data was readily
available, while FPL added a gamification element. My initial idea was to create a transfer recommender
and squad-evaluation tool, however, this required live data retrieval, complex calculations and
recommendations, making it too ambitious for the course timeframe. I narrowed
the project to a concrete problem: helping FPL users find and compare past
midfielder and forward performance over a chosen gameweek range and budget,
using natural-language questions and a saved season CSV from 2025/26.

This was my first agent project, and I did not expect to encounter many problems. Testing exposed
mistakes involving edge cases such as double gameweeks, restricted coverage and requested periods.
Multiple fixtures in a gameweek are valid observations, while a complete CSV
does not guarantee access to every row. I discovered `"decision_gameweek": 20`
in the scenario configuration and asked Codex to update the app to make all gameweeks accessible.
The CSV source stayed the same. I learned to inspect configuration and tool
capabilities alongside the prompt.

I now understand how a user question becomes a tool call. The model uses the
prompt, policy instructions and available tool definitions to propose a structured
request, including the position, metric (FPL points, points per £m, xGI/90 etc.) and gameweek range. Python validates
that request, executes the calculation on the CSV, and returns evidence for the
model's answer. A well-formed request can still contain the wrong arguments, so
I need to check what was executed as well as the final response.

Moreover, during the development of the agent, I also encountered limits of context windows. In OpenCode, which is the the agent development tool I used prior to receiving access to Codex, the
context window filled quickly, so I generated handoff files and opened new chats.
Using handoff files meant that I lost some details, every time I started a new chat. In my case, some transfer-calculation rules for goalkeepers and defenders did not carry over, when I was still pursuing the transfer recommender idea (see V1/V2 in archive). However, most other details seemed
preserved. Since I ended up removing the transfer recommendation feature, this observation only concerns development context, rather than an established defect in the final app.

As the number of prototypes grew, I decided to maintain error records, verification results, version control and archives. This improved traceability, especially when changing the project’s scope. After running a question on Touchline, I immediately checked the Bruno Fernandes result by manually filtering the source CSV and found that it matched the answer. However, I did not document this check at the time, so I could not remember the exact prompt when writing my reflection. We later recovered it from the saved run, which I confirmed was the one I had checked. This taught me to document verification when I perform it. The check supports that particular result, rather than every possible answer; tool choices, calculations and whether the response fulfils the request still need separate attention.

In conclusion, I would say that in the future, I would start with a smaller scope. Initially, I aimed to build a fully functional, feature-rich FPL transfer recommender. When I realised that this was too ambitious for the project’s timeframe, I progressively reduced its scope until it became manageable. In a future agent project, I would instead build a small prototype, verify its core functionality and add features iteratively. I would continue checking results manually against the source data and document those checks immediately. I began this project expecting the agent to be reliable; I now understand that confidence in its answers needs to be supported by checks and traceable evidence throughout development.

[Working answers and evidence](appendix/submission/reflection_questions.md)
