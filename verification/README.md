# Verification tools

Start with the root [verification guide](../VERIFICATION.md) for the graded
claims, evidence and limits.

| Tool | Purpose |
| --- | --- |
| [v3/check_intervals.py](v3/check_intervals.py) | Separate raw-CSV interval and shortlist calculation |
| [v3/check_bruno_last_ten.py](v3/check_bruno_last_ten.py) | Retrospective verification of the located Bruno trace |
| [v3/check_taxonomy_contract.py](v3/check_taxonomy_contract.py) | Check the documented domain contract against the current tools and data |
| [shared/audit_submission.py](shared/audit_submission.py) | App, navigation, preservation and reproducibility audit |
| [shared/replay_preserved_checks.py](shared/replay_preserved_checks.py) | Restore and run preserved legacy checks without editing them |
| [shared/check_submission_zip.py](shared/check_submission_zip.py) | Check a ZIP against the committed file bytes and start the extracted app |
| [v3/run_development_cases.py](v3/run_development_cases.py) | Exposed prompt replays using the running app and signed-in Copilot allowance |

Optional calculation dependency:

    python -m pip install -r verification/requirements.txt

Recommended local audit:

    python verification/shared/audit_submission.py

This creates new evidence, rather than replacing the existing interval report.
No hosted-model call is made by the audit. The direct interval script replaces
its own output when run directly; use the audit when preserving old evidence.

Older V1/V2 scripts are preserved under
[appendix/verification/](../appendix/verification/). They retain original paths;
the replay tool reconstructs those paths before execution. Historical check
statuses and the owner's original verification records are kept separate from
the current-version checks.
