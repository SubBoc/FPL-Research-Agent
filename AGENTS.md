# Standing instructions

Current scope: `app/agent_spec.md`; runtime: `app/`; data limits: `app/config.json`.
Assessed documents: `ANALYSIS.md`, `ERROR_ANALYSIS.md`, `REFLECTION.md`, `VERIFICATION.md`.
Appendix index: `appendix/README.md`; relocation map: `appendix/relocation_manifest.json`.
Historical handoff: `appendix/archive/historical_study/notes/historical_prototype_handoff.md`.

## Prototype versions

- Every subsequent agent/frontend changeset starts a new numbered prototype.
  Current: V3 (`app/version.json`); the next agent/frontend changeset is V4.
- Before changing a released app, preserve its source/configuration/assets in
  `archive/vN/` with a source-commit/fingerprint manifest. Keep older test records
  and traces unchanged, and write new evidence under the new version.
- Adding tests or documentation for unchanged behaviour uses the existing
  version; it does not retroactively mark failures fixed.
- See `appendix/versions/README.md` and `results/search_agent/README.md`.
- The submission cleanup is a layout change only: V3 runtime/config/assets stay
  unchanged; one regression test now resolves its preserved V1 fixture in the appendix.

## Data
- Never modify anything in `data/raw/`.
- After every filter, merge or drop, print the number of rows and the reason.

## Results
- Every number in a write-up comes from a file in `results/`; name the script that made it.

## Plan
- Follow `app/agent_spec.md` for the current search app. The preserved historical study plan is `appendix/archive/historical_study/plan.md`; ask before changing its content and list every analysis choice. Do not treat archived future-product proposals as current requirements.

## Model calls
- Fix random seeds, and log the prompt, output and model name of every model call.

## Honesty
- No causal claims unless the design supports them. Say "I am not sure" when you are not.
- Check whether duplicate rows differ in any column before dropping them; if they do, aggregate instead of deduplicate.
- Historical-study verification expectations must be derived from `appendix/archive/historical_study/plan.md`, not reconstructed from intuition; re-run the full check suite after any check change.
- A check that cannot fail is not evidence: every GREEN must come from a runtime comparison, and every expectation must name its source frame (raw file vs derived frame).
- For saved console transcripts, identify the program-output section explicitly;
  preserve provenance headers, but do not compare them as executed stdout.
- After adding a CLI mode, run every mode once before declaring a stage complete.

<!-- Add a rule here every time the agent makes a mistake you do not want repeated. -->

## Dataset taxonomy

Before loading, transforming or analysing FPL data, read
fpl_data_taxonomy.json (project root; the earlier `data/fpl_data_taxonomy.json`
path reference was corrected on 2026-11-12).

Use its field definitions, units and validation requirements.
Report unresolved data issues rather than guessing corrections.
The taxonomy describes required checks; implement those checks in code.
Its edition number is independent of the agent prototype. Dictionary 1.0 is
preserved in `appendix/taxonomy/schema-1.0/`; edition 1.1 documents the unchanged
V3 research contract. Check dictionary/runtime consistency with
`verification/v3/check_taxonomy_contract.py` before changing domain definitions.
