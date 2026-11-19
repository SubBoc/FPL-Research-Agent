# V3 verification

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

The first script requires pandas from `requirements-verification.txt`. Raw CSVs
are only read. Use separate untouched requests for final evaluation.
