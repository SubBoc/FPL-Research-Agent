# Owner account of manual verification and lessons

Recorded from the owner's chat on 23 November 2026. The statements below are
personal testimony, not new model outputs or independently authored calculation
code. The owner's wording and uncertainty about the original prompt are retained.

## Manual verification recollection

> I actually cannot find the prompt I used in the github repo. It was something along the lines of: Give me top midfielder in terms of points scored for the last 10 gameweeks. The agent correctly outputted Bruno Fernandes and gave me all necessary details. I performed a manual check by filtering the CSV and it matched the output exactly. Please check if you can find this test somewhere in my repo, otherwise, let's rerun it as a final verification check.

## Traceability and supervision

> To improve traceability (especially given growing number of files/folders/agent versions), I decided to track errors and implement verification and version control. Whenever I changed the agent, I created a new version within my repo and created an archive for files that I did not need anymore. This was especially useful since I went from my initial "agentic recommender" to a research tool.

## Future practice

> Instead of starting off with a complex idea, I would build a rough prototype first (with very little features) and add features as we go, i.e. first verify that the basics work and then add features in iterations. I would still make sure to check the output of the agent by performing random manual filtering checks in the source .csv file.

The future manual checks described here are a proposed practice. No formal
random sampling scheme, coverage level or error-rate estimate is claimed.

## Located evidence and limits

The closest saved run is the [original V3 trace](../../search_agent/v3/traces/20261119-175418-c46a36cea301482fbba6c3f19b697730.json),
originally produced by `app/run_search_agent.py`. Its exact prompt is:

> Give me the top performer in terms of points across all positions in gw 29-38. Unlimited budget

The saved answer names Bruno Fernandes. Its time interval is the last ten
gameweeks of the configured saved season. The wording differs from the owner's
remembered midfielder question. This is a likely matching result, not proof that
the exact recalled prompt or the manual check is preserved in that trace.
The detailed original spreadsheet filters and a contemporaneous manual worksheet
have not been supplied. The owner's manual-check report is retained as an
attestation with this scope and provenance.

A later separate pandas recomputation by Codex checks the saved MID and FWD
rankings, eligibility counts and returned values from the original CSV:
[report](../../search_agent/v3/verification/bruno_last_ten-20261123T135119Z-cfe0fe19/report.json),
produced by [`verification/v3/check_bruno_last_ten.py`](../../../verification/v3/check_bruno_last_ten.py).
It is additional automated evidence, not a reconstruction of the owner's manual
steps. Its criteria were recorded before that recomputation; the original result
was already known, so this is retrospective verification, not a held-out final test.

Numerical agreement and task scope are distinct. The saved app searched MID and
FWD and disclosed that restriction, while the original prompt requested all
positions. Goalkeepers and defenders were not searched. No unrestricted
all-position correctness claim or new hosted-model run is made here.
