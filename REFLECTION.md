# Personal reflection

**Draft for owner review.** Organised from my recorded answers; I need to check
the wording and account before submission.

I chose Fantasy Premier League because I am a football fan, its data were readily
available, and FPL added a gamification element. My initial transfer recommender
and squad-evaluation idea required live retrieval, complex calculations and
recommendations, making it too ambitious for the course timeframe. I narrowed
the project to a concrete problem: helping FPL users find and compare past
midfielder and forward performance over a chosen gameweek range and budget,
using natural-language questions and a saved season CSV.

This was my first agent project, and I expected few problems. Testing exposed
mistakes involving double gameweeks, restricted coverage and requested periods.
Multiple fixtures in a gameweek are valid observations, while a complete CSV
does not guarantee access to every row. I discovered `"decision_gameweek": 20`
in the scenario configuration and asked Codex to make all gameweeks accessible.
The CSV source stayed the same. I learned to inspect configuration and tool
capabilities alongside the prompt.

I now understand how a user question becomes a tool call. The model uses the
prompt, policy instructions and available tool definitions to propose a structured
request, including the position, metric and gameweek range. Python validates
that request, executes the calculation on the CSV, and returns evidence for the
model's answer. A well-formed request can still contain the wrong arguments, so
I need to check what was executed as well as the final response.

Development also exposed limits of conversational context. In OpenCode, the
context window filled quickly, so I used handoff files and opened new chats.
Some transfer-calculation rules did not carry over, possibly for goalkeepers and
defenders; I cannot identify the exact omissions now. Most other details seemed
preserved. I later removed that feature, so this concerns development context,
rather than an established defect in the final app. Handoffs helped preserve
project state but did not assure complete continuity.

As prototypes accumulated, error records, verification, version control and
archives improved traceability, especially when changing scope. I manually
filtered the CSV to check a Bruno Fernandes result and found that it matched the
answer. My recollection of the prompt is approximate; the linked saved run has
different wording. This supports that particular result, not every possible
answer. Tool choices, calculations and whether the response fulfils the request
need separate attention.

Next time, I would build a small prototype, verify the basics and add features
iteratively. I would continue manual CSV checks. My experience changed my
expectation of reliability from the beginning: reliance needs checks and
traceable evidence as the project develops.

[Working answers and evidence](appendix/submission/reflection_questions.md)
