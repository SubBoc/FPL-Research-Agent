# Search-agent evidence by prototype version

Keep the public FPL prompts, full original traces, observed failures and
verification records locally and in GitHub. They support reproducibility and
the owner's reflection. Do not commit credentials, private future queries,
virtual environments or machine caches. Version the evidence rather than
duplicating the raw datasets for every prototype.

| Prototype | Interface | Evidence |
| --- | --- | --- |
| V1 | Squad/transfer explorer with an embedded research form | [Tests](v1/test_runs/), [traces](v1/traces/), [verification](v1/verification/) |
| V2 | Simplified interface with GW19 trailing-window tools | [Tests](v2/test_runs/), [traces](v2/traces/), [verification](v2/verification/) |
| V3 (current) | Full season and explicit inclusive intervals | [Tests](v3/test_runs/), [traces](v3/traces/), [verification](v3/verification/) |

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

New V3 runtime traces go to `v3/traces/` and identify V3 in metadata. Existing V1/V2 traces are preserved.
The active app's unit tests stay under `app/`; frozen V1 code and tests remain
in `archive/transfer_demo/`. Shared archive verification is under
`shared/verification/` and is separate from version-specific human checks.

Source CSVs and the GW19 research snapshot stay shared. V3 changes period selection and extends coverage to GW38; the old evidence still records the earlier behaviour. See [the version policy](../../versions/README.md).

The [located V3 Bruno Fernandes result](v3/test_runs/002_bruno_last_ten_verification.md)
now links the original trace, the owner's later manual-check attestation, and
a separate retrospective raw-CSV recomputation. Numerical agreement and the
original request's incomplete position scope are graded separately. No new
held-out performance or hosted-model rerun is claimed by that record.
