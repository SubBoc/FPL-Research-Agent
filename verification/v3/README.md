# V3 verification

`check_taxonomy_contract.py` checks the current dictionary against the archived
original schema, current configuration and Python interfaces. It evaluates the
declared metric rules against named synthetic fixture frames, including double
gameweeks, price timing, missing values and zero minutes, and checks UTC kickoff
timestamps in the cleaned active input. No model call is made. New reports and
row-count logs are preserved for each run.

```powershell
python verification/v3/check_taxonomy_contract.py
```

`check_intervals.py` recomputes named-player comparisons and shortlists from
the original CSV using pandas, including early, recent and full-season ranges.
It compares those values with the standard-library tools and saves
`results/search_agent/v3/verification/raw_recomputation.json`.
This is automated, same-author cross-checking; no new human verification is claimed.

`run_development_cases.py` sends previously exposed first-five, first-ten and
full-season prompts to a running V3 app, using its signed-in Copilot allowance.
It preserves a separate report for each run, including failures, and asserts
the actual tool intervals. It is not a held-out evaluation or complete grading
of free-text answers. Review the resulting traces and responses as well.

```powershell
python verification/v3/check_intervals.py
python app/serve.py
# In another terminal, with the app running:
python verification/v3/run_development_cases.py
```

The first script requires pandas from `verification/requirements.txt`. Raw CSVs
are only read. Use separate untouched requests for final evaluation.

## Located Bruno Fernandes result

`check_bruno_last_ten.py` verifies the saved recent-period result against a
separate pandas aggregation of the original CSV. It does not import app tools
or call a hosted model. It reads the recorded criteria first and saves a new
dated directory on every run, including the report, row counts and the winner's
fixture rows. It checks the full eligible-pool ranking, not only Bruno's total.

```powershell
python verification/v3/check_bruno_last_ten.py
```

See the [test record](../../results/search_agent/v3/test_runs/002_bruno_last_ten_verification.md).
The saved prompt differs from the owner's approximate recollection; numerical
agreement is separate from the prompt's unrestricted position request. This is
retrospective verification of an exposed result, not an untouched final test.
