# Verification guide

This guide connects the checked claims in the analysis and error account to
their sources, scripts and outcomes. It distinguishes owner-reported manual
checks, automated calculations and model behaviour.

## Evidence for evaluation

| Check | Method and evidence | What it establishes |
| --- | --- | --- |
| Bruno Fernandes result | [Readable record](results/search_agent/v3/test_runs/002_bruno_last_ten_verification.md), [separate CSV computation](results/search_agent/v3/verification/bruno_last_ten-20261123T135943Z-0da53a39/report.json) | Numerical agreement for the saved MID/FWD result; original all-position task has partial scope |
| Owner manual check | [Owner's confirmation](results/search_agent/v3/verification/owner_confirmation_2026-12-02.md) | Owner confirms immediately filtering the CSV to check the exact saved Bruno run and matching the answer; detailed original filters were not recorded |
| Early, recent and full-season calculations | [Raw recomputation](results/search_agent/v3/verification/raw_recomputation.json), produced by [check_intervals.py](verification/v3/check_intervals.py) | A separate pandas calculation agrees with the app tools for the recorded cases |
| Period and coverage repairs | [Development replays](results/search_agent/v3/test_runs/001_period_and_season_replays.md) | Previously exposed cases execute their requested intervals in V3; not a held-out evaluation |
| Current data dictionary and codified rules | [Contract checker](verification/v3/check_taxonomy_contract.py), [alignment record](results/search_agent/v3/verification/taxonomy_alignment_2026-11-23.md) | Dictionary labels, tool interfaces and declared calculations agree with the unchanged V3 runtime for the checked data and synthetic cases |
| Code, layout and preservation | [Cleanup-check index](results/repository_cleanup/README.md) | Current app checks, documentation navigation and preservation of all original files |
| Original errors and earlier human evidence | [ERROR_ANALYSIS.md](ERROR_ANALYSIS.md) | Direct references to the preserved original failure and verification records |

The Bruno report is produced by
[check_bruno_last_ten.py](verification/v3/check_bruno_last_ten.py). It reconstructs
eligibility and ranking from the complete raw player pool without importing the
app's calculations. Its expected frame is the raw CSV after checking conflicting
fixture keys and removing only fully identical copies. The script checks the
saved values, not the model's internal reasoning.

The saved prompt asked for all positions; the app searched MID and FWD and
disclosed that restriction. Numerical agreement is therefore recorded separately
from task completion. The owner has since
[confirmed](results/search_agent/v3/verification/owner_confirmation_2026-12-02.md)
that this is the exact run checked manually, immediately after receiving the
answer. The check was not documented at the time, which explains the earlier
uncertainty about the prompt wording.

## Reproduce the checks

The [current dictionary](fpl_data_taxonomy.json) has its own edition number,
independent of the app prototype. The [original edition](appendix/taxonomy/README.md)
is preserved intact. The loader still consumes the same ordered schema and raw
position categories; the updated domain/metric descriptions are documentation,
not a replacement for the executed Python policy. The contract checker evaluates
those metric definitions and records actual comparisons; there are no static
pass/fail claims in the dictionary itself.

The app and its unit tests require only Python. The separate verification code
requires the pinned pandas dependency; the JavaScript syntax check requires Node.js.

    python -m pip install -r verification/requirements.txt
    python verification/shared/audit_submission.py

The audit writes a new report and logs. It runs the raw interval calculation in
an isolated directory, preserving the earlier result. It also checks original-file
preservation and replays preserved legacy checks in their original temporary
layout. That replay compares historical statuses with the saved baseline; it
does not reclassify old failures as fixed.

For the Bruno result:

    python verification/v3/check_bruno_last_ten.py

This preserves a new report on every run. It makes no hosted-model call.
The [fixture rows](results/search_agent/v3/verification/bruno_last_ten-20261123T135943Z-0da53a39/winner_fixture_rows.csv)
are available for owner inspection. Row counts and reasons are recorded with
the report. The runtime and data fingerprints identify the material checked.

## Limits and remaining work

The calculations are same-author automated cross-checks. They supplement the
owner's manual-check attestation; they are not independent human authorship or
validation against an external data supplier. Development replays and the
retrospective Bruno check do not establish general accuracy.

The error analysis still needs owner review. A fresh-session comparison and
separately frozen final cases remain uncompleted in the
[final-check worksheet](appendix/submission/final_checks.md). No claim of
untouched final performance is made. Earlier historical-study limitations retain
their recorded status.

Historical records are preserved exactly and may mention old paths. Their
[relocation index](appendix/FILE_INDEX.md) maps those paths to the current files.
The evaluation links in this guide and the root documents use the current layout.

The [exported ZIP check](results/repository_cleanup/exported_zip-e1815af/package_check.json)
also ran the full audit without Git metadata, checking the submission as an
extracted package rather than relying only on the developer's working directory.

That export test ran on the development Windows machine with its installed
Python and verification dependencies. It does not establish a clean operating
system installation, a fresh Copilot-account setup or macOS/Linux compatibility.
The [first-time setup instructions](README.md#run-the-current-app) distinguish
opening the website and running local checks from making authenticated AI calls.
