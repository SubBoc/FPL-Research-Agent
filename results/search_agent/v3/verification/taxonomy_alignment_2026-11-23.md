# Current-domain dictionary alignment

The current dictionary describes the historical research agent. Its edition is
independent of the agent prototype. The previous file's prediction-planning
guidance and pasted-example validation findings are preserved in the appendix,
not presented as current CSV failures or current app capabilities.

## Files and provenance

- Current dictionary: [fpl_data_taxonomy.json](../../../../fpl_data_taxonomy.json).
- Original dictionary: [frozen copy](../../../../appendix/taxonomy/schema-1.0/fpl_data_taxonomy.json) and [fingerprint/source manifest](../../../../appendix/taxonomy/schema-1.0/manifest.json).
- Authoring/preservation script: [update_fpl_taxonomy.py](../../../../appendix/maintenance/update_fpl_taxonomy.py).
- Executed checker: [check_taxonomy_contract.py](../../../../verification/v3/check_taxonomy_contract.py).

## Executed comparisons

- [Final dictionary-contract report](taxonomy_contract-20261123T161802Z-524881ea/report.json): PASS.
- [Contract row counts](taxonomy_contract-20261123T161802Z-524881ea/row_counts.txt).
- [Complete audit](../../../repository_cleanup/20261123T161801Z-2845b084/audit.json): PASS for code and structure; personal review remains pending.
- [Current unit-test output](../../../repository_cleanup/20261123T161801Z-2845b084/app_unit_tests.txt).
- [Preserved historical outcomes](../../../repository_cleanup/legacy-20261123T161814Z-85b33bb2/report.json).

Expected frames are explicit in the report: the original dictionary for the
loader-consumed schema/position values; the current configuration, controller
allowlist and Python interfaces for the documented contract; cleaned active
fixture records for UTC parsing; named synthetic records for metric calculations,
double gameweeks, price cutoffs, missing measurements and zero minutes.

The file retains all source-column definitions and marks active versus unused
roles. The raw position vocabulary still contains every source category, while
the research subset remains MID/FWD. No runtime-consumed taxonomy value changed;
the agent code, configuration and assets remain unchanged. This is a dictionary
documentation change, not a new agent prototype or a claimed repair to old tests.

The current dictionary contains rule definitions and enforcement references,
not static pass/fail labels. Its derived-metric descriptions are evaluated by the
checker, but the live app executes the Python tools and policy. The offline UTC
check is identified separately from the loader; broader unused-field semantics
remain unverified until needed. No hosted-model call or raw-data edit was made.

Earlier successful contract and audit runs remain preserved in their own dated
directories. The final run includes the controller-allowlist and default/boundary
comparisons. Restored historical checks receive the original dictionary through
the updated preservation map, so their old statuses retain their original scope.
