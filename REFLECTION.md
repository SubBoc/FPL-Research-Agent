# Personal reflection

**Draft for owner review.** Organised from my recorded answers; I need to check
the wording and account before submission.

I chose Fantasy Premier League because I am a football fan, Premier League data
were readily available, and FPL added a gamification element. Initially, I wanted
to build a transfer recommender and squad-evaluation agent. Live retrieval,
calculation rules and recommendations made this too ambitious for the course
timeframe. I narrowed the project to a research tool for users interested in
historical player data from the saved season. This made the objective feasible
with the CSV already available.

This was my first agent project, and I initially expected it to work without
major problems. More testing exposed mistakes involving double gameweeks,
restricted data coverage and requested periods. These were different problems:
multiple fixtures in a gameweek are valid observations, while a complete CSV
does not guarantee that the agent can access every row. I discovered
`"decision_gameweek": 20` in the scenario configuration and asked Codex to make
all gameweeks accessible. The CSV source stayed the same. This showed me why I
needed to inspect the configuration and tool capabilities alongside the prompt.

The building process also exposed limits of conversational context. In OpenCode,
the context window filled quickly, so I used handoff files and opened new chats.
Some transfer-calculation rules did not carry over; I believe these concerned
goalkeepers and defenders, although I cannot identify the exact missing rules
now. Most other details appeared preserved. I later removed that feature, so
this is a lesson about managing development context, rather than a defect I can
attribute to the final research app. Handoffs helped preserve project state but
did not assure complete continuity.

As files and prototypes accumulated, I improved traceability through error
records, verification, version control and archives of retired work. This was
particularly useful when changing the project's scope. For one verification,
I manually filtered the CSV to check a Bruno Fernandes result and found that it
matched the answer. My recollection of the prompt is approximate; the linked
saved run has different wording. That check supports a particular result, not
every question the agent might answer. The model's tool choices, the calculations
and whether the response fulfils the request need separate attention.

Next time, I would begin with a rough prototype containing few features, verify
the basics and add features in iterations. I would continue personally checking
outputs through manual filtering of the source CSV. My experience changed my
initial expectation that an agent would work reliably from the beginning:
reliance needs to be supported by checks and traceable evidence as the project
develops.

[Working answers and evidence](appendix/submission/reflection_questions.md)
