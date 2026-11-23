# Submission audit evidence

Producer: [`verification/shared/audit_submission.py`](../../../verification/shared/audit_submission.py).

Each run writes a new dated directory containing the audit JSON, command logs,
and the separate raw-data cross-check output. Earlier app evidence is left
unchanged. The script uses an isolated copy for the verifier because that
existing verifier otherwise replaces its report.

The audit distinguishes runnable code and structural file checks from completed
personal writing and owner verification. It does not turn draft documents or
passing development cases into submission readiness or a model-accuracy claim.
No hosted-model calls are made by this audit. Exact interpreter/package versions,
source hashes, commands and exit codes are recorded in each report.

## Recorded audit

- [Audit report](20261123T122256Z-ec517ef8/audit.json)
- [App preflight](20261123T122256Z-ec517ef8/app_preflight.txt)
- [Unit-test output](20261123T122256Z-ec517ef8/app_unit_tests.txt)
- [JavaScript syntax check](20261123T122256Z-ec517ef8/frontend_syntax.txt)
- [Separate pandas calculation log](20261123T122256Z-ec517ef8/raw_interval_recomputation.txt)
- [Separate pandas comparison results](20261123T122256Z-ec517ef8/raw_recomputation.json)

The report identifies the source commit and working tree at execution time.
Later documentation-only link additions do not turn it into evidence of new app
behaviour. The personal writing and owner checks remain unfinished.

## Owner accounts

[Scope discovery and handoff losses](owner_accounts/2026-11-23_scope_and_handoff.md)
preserves the owner's words and separates personal recollection from repository
evidence. It is not a new app test or an independently verified handoff comparison.

[Manual verification and lessons](owner_accounts/2026-11-23_verification_and_lessons.md)
preserves the owner's Bruno-check recollection, traceability choices and intended
future practices. The linked V3 record distinguishes the remembered prompt, the
located trace and the later automated recomputation.
