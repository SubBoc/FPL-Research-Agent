# User test 001 — human verification follow-up

Date recorded: 2026-11-19 (Europe/Berlin).

**Status: owner reports a successful raw-CSV recomputation for the disclosed
GW1–19 ranking.** This supersedes the pending status for this specific numerical
check in the [original test record](../test_runs/001_user_test_season_points.md). The original
record is retained, with a dated follow-up link appended.

## Evidence

- The project owner reports: “I performed the verification. The output of the
  agent matches the data from the csv”.
- Current verification script:
  [01_check_agent_season_points.py](../../../../verification/v1/01_check_agent_season_points.py).
  The owner originally ran `data/raw/pandas check (1st agent test).py`; see
  the relocation note below.
- [Owner-provided console output](001_human_verification_stdout.txt), copied from
  the user's message; no fresh assistant execution is claimed.
- [Original agent trace](../traces/20261119-144223-292e1ef6d6c24dd4a5ee038d51eaa29b.json),
  produced by `demo/run_search_agent.py`, using
  `ResearchTools.find_players` in `demo/search_tools.py`.
- Raw input: `data/raw/fpl_25_26_all gw_merged.csv`.
- Original script SHA-256 before relocation:
  `3fde48d4b23074f4628498e13e2bc027d2db336f1628adf3b3c38e525362cb1e`.
- CSV SHA-256 at documentation time:
  `0d09f1f1cb1b5520ec8e2f25238aa652efe2a263d8ca7cb2b6538b27bf86727d`.

The verification code was supplied by Codex and executed by the project owner.
It reads the raw CSV and uses pandas grouping and filtering, rather than
importing the agent's research-tool implementation or derived demo files. This
is a human-executed recomputation through a separate code path; it is not an
unaided human calculation, an independently authored verifier, or validation
against an external source. The owner's Python and pandas versions were not
provided. No new hosted-model requests were made to document this follow-up.

## Scope and result

The script's settings are `END_GW = 19`, `BUDGET = 6.0`, and
`MIN_MINUTES = 180`. It removes only fully identical raw rows, retains separate
double-gameweek fixtures, sums actual points and minutes across the chosen
window, and uses each player's latest price in that window. Position, price
and minutes eligibility are applied to the entire player pool before ranking.

The pasted output records 29,757 loaded rows, 29,747 after exact-duplicate
removal, 14,175 rows in GW1–19, 780 aggregated players, and 129 eligible
midfielders. These numbers come from the linked console output produced by the
verification script. The eligible-player count also matches the saved agent
tool observation.

| Rank | Player | Club | Actual points | Minutes | Price (£m) | Price GW |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Ryan Gravenberch | Liverpool | 89 | 1501 | 5.7 | 19 |
| 2 | Harry Wilson | Fulham | 87 | 1323 | 5.8 | 19 |
| 3 | James Garner | Everton | 85 | 1703 | 5.0 | 19 |
| 4 | Granit Xhaka | Sunderland | 82 | 1692 | 5.2 | 19 |
| 5 | Anton Stach | Leeds | 81 | 1360 | 4.9 | 19 |

All entries in this table are transcribed from the linked owner-provided output.
The names, clubs, ordering, total points and historical prices match the agent's
final answer. IDs and minutes also match its saved tool observation. There is
no observed discrepancy for this case under these settings.

## What remains unresolved

- The original wording requested the season. This check confirms GW1–19 only;
  it does not verify a full-season ranking or resolve how the agent should
  handle a request exceeding the saved snapshot.
- The compulsory budget clarification and default minutes floor remain product
  decisions to review. A correct calculation does not establish that those
  assumptions satisfy every interpretation of the prompt.
- This development result does not establish correctness on other metrics,
  ambiguous names, impossible constraints, unsupported requests or live data.
- Separate historical-study checks and course-workflow activities retain their
  own status; they are not marked complete by this search-agent test.

## Repeating this check

With pandas installed, run from the repository root:

```powershell
python verification/v1/01_check_agent_season_points.py
```

The script locates the CSV under `data/raw` relative to the repository root
and only reads it. Preserve the script and CSV for this recorded run. Any later
changes to scope or methodology should
have their own dated test and evidence.


## Script relocation — 2026-11-19

At the owner's request, the verification script was moved to
`verification/01_check_agent_season_points.py`. Its CSV path now resolves from
the repository root, regardless of the launch directory. Only that path setup
changed; calculation and validation logic are unchanged. The original location
and original script hash above describe the file used for the owner's run.

Codex reran the relocated script from outside the repository and compared its
console output with the owner's saved output (ignoring whitespace formatting).
The comparison passed. See [relocation rerun output](001_relocated_script_stdout.txt),
produced by `verification/01_check_agent_season_points.py`. This rerun is an
automated regression check, separate from the earlier human-executed check.
Runtime: Python 3.12.14; pandas version recorded below.
Both raw CSV files and the owner's original console record retained their
pre-relocation SHA-256 hashes.

Relocated script SHA-256 (working-file bytes): `beabb76d2f8fe4bcf841d8aa24ee8942fbed74d64bb53d6168e8aac8d3b0f401`.
Pandas version for the relocation rerun: `3.0.1`.


## V1/V2 evidence organisation — 2026-11-19

The current script is `verification/v1/01_check_agent_season_points.py`. Only its repository-root path setup changed for the additional directory level; its calculation logic is unchanged. The earlier paths and hashes above describe the earlier file versions. Codex reran the moved script from outside the repo and compared its output with the original owner-provided output (ignoring whitespace): they match. See [the relocation output](001_versioned_script_stdout.txt). This is an automatic regression check, not another human verification.

Current working-file SHA-256: `c4a9fa8cb7103fc23b1f6d28007c96749fecd26c42cbc0ca8256cd6bd0a3ef1c`.
