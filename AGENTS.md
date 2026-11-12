# Standing instructions

Handoff/milestones: `notes/historical_prototype_handoff.md` (project state, evidence, next actions).

## Data
- Never modify anything in `data/raw/`.
- After every filter, merge or drop, print the number of rows and the reason.

## Results
- Every number in a write-up comes from a file in `results/`; name the script that made it.

## Plan
- Follow `plan.md`. Ask before changing anything in it, and list every analysis choice you make.

## Model calls
- Fix random seeds, and log the prompt, output and model name of every model call.

## Honesty
- No causal claims unless the design supports them. Say "I am not sure" when you are not.
- Check whether duplicate rows differ in any column before dropping them; if they do, aggregate instead of deduplicate.
- Verification expectations must be derived from `plan.md`, not reconstructed from intuition; re-run the full check suite after any check change.
- After adding a CLI mode, run every mode once before declaring a stage complete.

<!-- Add a rule here every time the agent makes a mistake you do not want repeated. -->

## Dataset taxonomy

Before loading, transforming or analysing FPL data, read
data/fpl_data_taxonomy.json.

Use its field definitions, units and validation requirements.
Report unresolved data issues rather than guessing corrections.
The taxonomy describes required checks; implement those checks in code.
