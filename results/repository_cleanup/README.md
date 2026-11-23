# Repository cleanup verification

The cleanup preserves all original tracked files and keeps the V3 runtime,
raw inputs, archived source and test evidence intact. The
[relocation manifest](../../appendix/relocation_manifest.json) records the baseline
commit, every old/current path and preservation fingerprints.

Producer: [verification/shared/audit_submission.py](../../verification/shared/audit_submission.py).
The audit saves a separate dated report and logs after running the app checks,
current-document link checks, preservation comparisons, an isolated raw-data
cross-check and a restored legacy check run.

The personal documents remain drafts for owner review. These checks establish
structure, reproducibility and the recorded runtime comparisons; they do not
complete personal review or establish untouched final model performance.

## Completed local audit

- [Audit and preservation comparisons](20261123T143815Z-c6267058/audit.json): PASS for code and structure; personal review remains pending.
- [Current unit-test output](20261123T143815Z-c6267058/app_unit_tests.txt)
- [Raw-data comparison](20261123T143815Z-c6267058/raw_recomputation.json)
- [Preserved legacy outcomes](legacy-20261123T143826Z-de4fa438/report.json)

The [initial audit](20261123T143544Z-bb35d4f8/audit.json) remains recorded as a
failed attempt. Its new wrapper compared the owner's explanatory transcript
header as if it were executed stdout. The corrected wrapper identifies the
console-output section explicitly and compares all of it, normalising whitespace
only. The original transcript, archived check code and saved historical outcomes
were not changed. The complete audit was rerun after the comparison correction.
