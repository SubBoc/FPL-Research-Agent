# Prototype versions

| Version | Behaviour | Preserved source | Evidence |
| --- | --- | --- | --- |
| V1 | Squad/transfer explorer with embedded historical research | [Transfer archive](../archive/transfer_demo) | [V1](../results/search_agent/v1) |
| V2 | Simplified research app, GW19 cutoff, trailing windows | [V2 archive](../archive/v2/README.md), source commit `79eac2d` | [V2](../results/search_agent/v2) |
| V3 (current) | Full 2025/26 GW1–38, explicit inclusive intervals, prices at/before interval end | [Current app](../../app), [version](../../app/version.json) | [V3](../../results/search_agent/v3) |

The owner requires a new numbered prototype for every subsequent agent/frontend
changeset. The next such change is V4. Preserve the previous released runtime
and data configuration before editing, document changes and limitations, and
use matching version folders for new traces, tests and verification scripts.
New tests against an unchanged app stay with that app's version. Iterations
within one unreleased changeset form one release; preserve failed test attempts.

V3 replays of already-exposed V1/V2 failures are development regressions, not
untouched final evaluation cases. Original failure records remain unchanged.
