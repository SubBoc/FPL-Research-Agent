# Standing instructions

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

<!-- Add a rule here every time the agent makes a mistake you do not want repeated. -->
