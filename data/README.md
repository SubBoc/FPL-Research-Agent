# Data used by the research agent

`raw/` contains the original CSV inputs. Do not edit them. Read
`../fpl_data_taxonomy.json` before analysing them.

`derived/research_snapshot/` contains the exact preserved history and player
catalogue used by the GW19 prototype. Their fingerprints and source fingerprint
are in `../app/config.json`. The active app verifies them before loading.

Original study-derived outputs and the transfer fixture/squad preparation are
preserved in `../archive/`. The active app does not depend on archived code.
The original 2026/27 file remains raw input for future work, not current live data.
