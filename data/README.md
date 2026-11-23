# Research data

The original CSV inputs stay immutable under `raw/`. V3 loads the complete
2025/26 CSV specified in `app/config.json` and checks its SHA-256 fingerprint.
It reads `fpl_data_taxonomy.json` before processing data. The dictionary separates
the full raw schema from the narrower active research fields and labels. The
loader consumes the ordered column list and raw position categories; other
sections document the domain and are checked separately. Calculations happen
in Python; the model receives snapshot metadata and tool results, not the entire CSV.

The dictionary edition is independent of the app prototype. The original
sample-based edition is preserved under [appendix/taxonomy](../appendix/taxonomy/README.md).
The current file documents historical research, not live transfers or predictions.

The retired GW19 history/catalogue is preserved under
`appendix/archive/v2/data/derived/research_snapshot/`, with the original V2 configuration.
V3 does not depend on that prepared snapshot or transfer-demo code. Older study
derived data remain archived separately. The 2026/27 CSV is unchanged and not
used by V3. Live data access has not been added.
