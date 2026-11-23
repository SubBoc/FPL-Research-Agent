# Appendix

This folder preserves the supporting history and development material. Start with
the [root README](../README.md) for the current project and assessed documents.
The error analysis and verification guide link directly to historical evidence
when it supports a claim.

| Material | Location |
| --- | --- |
| Retired recommender, historical study and V2 runtime | [archive/](archive/README.md) |
| Original V1 evidence | [results/search_agent/v1/](results/search_agent/v1/) |
| Original V2 evidence | [results/search_agent/v2/](results/search_agent/v2/) |
| Older shared checks and submission audit logs | [results/](results/) |
| Earlier verification scripts | [verification/](verification/) |
| Version history | [versions/README.md](versions/README.md) |
| Historical data dictionaries | [taxonomy/README.md](taxonomy/README.md) |
| Submission instructions, working answers and lecture connections | [submission/](submission/README.md) |
| Every previous path and its current file | [FILE_INDEX.md](FILE_INDEX.md) |
| Source commit and preservation fingerprints | [relocation_manifest.json](relocation_manifest.json) |
| One-time layout migration code | [maintenance/](maintenance/) |

No original tracked file was discarded during the cleanup. Archived source,
the historical study plan, raw inputs, old traces and test records retain their
contents. Current app behaviour remains V3. The relocation manifest distinguishes
frozen evidence from navigation and verification code updated for the layout.

Historical records keep their original text, including paths and producer names.
Some cross-references therefore describe the old layout. Use the file index to
resolve them.

Small link-only files at a few old result paths keep references from the
unchanged current-version test records usable. Their original evidence is here
in the appendix; the root verification guide links directly to it.

To reproduce the older checks without editing those files:

    python verification/shared/replay_preserved_checks.py

Run that command from the repository root. It reconstructs the relevant original
layout in an isolated temporary directory, uses the unchanged raw inputs and
compares the original check outcomes. Its new output is separate evidence,
not a new owner verification or a repair of a historical failure.
