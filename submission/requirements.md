# Submission requirements and readiness

Reviewed against the owner's submission email and the local course documents.
The email specifies the packaging and deadline; the syllabus specifies the
assessment criteria. The course brief supplies relevant verification activities.

## Latest submission email

Due **Sunday, 6 December 2026, 11:59 p.m.** Submit the GitHub repository link
and a ZIP of that repository in Blackboard's Individual AI assignment.
Everything submitted must be inside the repository.

| Required item | Location | Readiness |
| --- | --- | --- |
| Agent code | [`app/`](../app/) | Present; checks recorded by the submission audit |
| Clear README with structure and locations | [`README.md`](../README.md) | Updated with setup, evidence and assessed-document links |
| Error analysis explaining errors, locations and method of analysis, Markdown or PDF | [`error_analysis.md`](error_analysis.md) | DRAFT; owner must write and review it |
| One-page personal reflection, Markdown or PDF, following syllabus | [`reflection.md`](reflection.md) | DRAFT; initial owner answers recorded in conversation notes, further discussion pending |
| All supporting material in the repo | [`analysis.md`](analysis.md), [`results/`](../results/), [`data/`](../data/README.md), [`verification/`](../verification/README.md) | Evidence and data are included; final owner work remains |
| GitHub link plus matching ZIP | Root README export command | Draft export can be made now; regenerate after the final writing |

A file existing is a structural check, not proof that the assessed requirement
has been fulfilled. No unfinished document is marked submission-ready.

## Syllabus criteria

Source: `_Syllabus__DSBA_20595_2026.pdf`, Appendix B, PDF page 8, located in the
parent Business Analytics course folder and read for this audit. The relevant
criteria are transcribed here so the submitted repo does not depend on that
external path.

| Axis | Weight | Criterion |
| --- | --- | --- |
| Analysis | 50% | Analysis appropriate to the data and question; correctly interpreted results |
| Reflection | 30% | Clear account of what went wrong, why, and implications for future reliance |
| Verification | 20% | What was checked, how, and against what; evidence of testing rather than acceptance |

The verification method is assessed whether or not it finds an error.
The syllabus does not prescribe a numerical test count or require a predictive
model, a new statistical study, or an accuracy guarantee for this research app.
The current question and worked result are in [analysis.md](analysis.md).

## Course brief and remaining evidence

Source: `Individual-AI-Project-Brief 1.md` / corresponding PDF, Abhinav Pandey,
5 November 2026, in the project's parent `Theory` folder. Its session-output
table says these intermediate activities are not separately handed in or
graded; only the final project is. Relevant activities include:

- Check claims against the data by hand.
- Compare a guided workflow with an autonomous run and record choices made
  without asking. This is a learning activity, not an extra document in the email.
- Recompute the headline result without relying on the agent's answer.
- Rerun the same question in a fresh session or another model and explain differences.
- Keep a record of errors and how they were established.

Existing owner verification covers a historical V1 query, not every V3 answer.
V3 has same-author pandas cross-checks, code tests and exposed development
replays. Those are useful, but differ from an owner checking a current result
and documenting repeat-run differences. See the
[versioned evidence index](../results/search_agent/README.md) and
[V1 owner-verification record](../results/search_agent/v1/verification/001_human_verification.md).

The [final-check worksheet](final_checks.md) focuses the remaining work on a
current headline result, a repeat/fresh-session comparison, and a small varied
prompt evaluation frozen before it is run. The last is recommended evaluation
practice from the [current specification](../agent_spec.md), not an invented
minimum imposed by the syllabus. Reopening the archived historical study is
not necessary to evaluate the current app. Its pending checks remain pending;
any claims reused from it need their own appropriately scoped verification.

## Personal writing and source limits

The owner requested that the error analysis and reflection be their own work.
The assistant therefore prepares evidence links, questions and draft structure,
without inventing personal experiences, completed checks or explanations.
An existing `Reflection AI_Project.docx` beside the repo could not be read
because it was locked. No claim about its contents is made; incorporate relevant
notes into the Markdown reflection with the owner before final submission.

The rubric above is the reflection guidance located in the syllabus. Lecture
concepts are prompts for explaining experience, not a checklist to mention every
technical term. The [conversation guide](reflection_questions.md) connects
prompt engineering, context, handoffs, system instructions, tools and agency
to concrete project evidence.
