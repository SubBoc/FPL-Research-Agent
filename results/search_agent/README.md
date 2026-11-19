# Search-agent evidence by prototype version

Keep the public FPL prompts, full original traces, observed failures and
verification records locally and in GitHub. They support reproducibility and
the owner's reflection. Do not commit credentials, private future queries,
virtual environments or machine caches. Version the evidence rather than
duplicating the raw datasets for every prototype.

| Prototype | Interface | Evidence |
| --- | --- | --- |
| V1 | Squad/transfer explorer with an embedded research form | [Tests](v1/test_runs/), [traces](v1/traces/), [verification](v1/verification/) |
| V2 | Simplified research question, response and evidence interface | [Tests](v2/test_runs/), [traces](v2/traces/), [verification](v2/verification/) |

V2 was introduced in commit `3a95cfbe7920bb4ad201be35d6290ba75e93fcd5`.
The development preview trace at 16:20 belongs to V2 even though it preceded
that commit. V1's richer interface did not include a validated forecast engine;
its alternatives were based on descriptive historical statistics.

[V2-001](v2/test_runs/001_first_five_gameweeks.md) records the first-five versus
last-five interval failure. [V1 test 003](v1/test_runs/003_first_ten_gameweeks.md)
records the earlier first-ten interval failure. They remain failures, not fixes.

The [migration manifest](version_manifest.json) maps the previous file paths.
Trace JSON content is preserved; canonical fingerprints ignore CRLF versus LF
so they remain comparable across operating systems. Raw reports retain original
producer paths from their creation, even where the scripts now live elsewhere.
Markdown links and current run instructions have been updated.

Future V2 runtime traces go directly to `v2/traces/` and identify V2 in metadata.
The active app's unit tests stay under `app/`; frozen V1 code and tests remain
in `archive/transfer_demo/`. Shared archive verification is under
`shared/verification/` and is separate from version-specific human checks.

Source CSVs and the GW19 research snapshot stay shared. This reorganisation
does not change the model policy, tool formulas, cutoff or supported intervals.
