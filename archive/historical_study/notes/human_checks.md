# Human verification log

Purpose: record manual checks performed by the project owner with their **exact scope**.
Agent work never counts as human verification, and nothing is marked verified beyond what the
owner's statement clearly establishes. No formulas, screenshots or cell-level observations are
recorded beyond what the owner reported.

## H1 — 2025/26 top-ten-xG output (owner attestation, 2026-11-12)

- **Reviewer:** the project owner (human).
- **Statement (as given):** "I manually checked the top-ten-xG analysis for the 2025/26 season
  and found the output correct."
- **Scope supported by this statement:** the top-ten-xG output for the 2025/26 season —
  `results/01_top10_xg_25_26.csv`, produced by `src/01_top10_xg.py`. Recorded in the verification
  suite as check **M2 (VERIFIED)**.
- **Explicitly NOT covered by this statement (remain UNVERIFIED):**
  - the three M1 Excel formula checks in `plan.md` (SUMIF Haaland xG = 25.5, SUMIF goals = 27,
    COUNTIF = 38 rows) — the owner has not confirmed performing these specific formulas;
  - the historical evaluation headline (method 13.60 vs baseline 12.90) — the owner has not
    recomputed it;
  - every other manual claim in `plan.md` / the suite.
- The owner did **not** recompute or verify any shortlist, evaluation or headline number.

## H1 observation — Excel displayed some xG entries as dates (not an agent failure)

- The owner observed that when opening the CSV in Excel, some xG entries were interpreted or
  displayed as dates. The checked output was unaffected.
- **Classification: Excel import/display artifact** (consistent with German-locale
  auto-detection, e.g. `0.21` displayed as "Feb-21"). It is **not** classified as an agent
  analytical failure: the underlying raw tokens are verified fully numeric by suite check C1
  (taxonomy V-003) — 0 non-parsable tokens across all 40 numeric-target columns in both files
  (`results/10_verification_report.md`). The taxonomy's DQ-002/003 tokens originate from the
  professor's pasted table, not from the files.
- `data/raw/` was not opened-and-saved from Excel; the raw files are unchanged.

## Locale-safe Excel import procedure (German-locale Excel)

Goal: keep numeric columns as numbers with `.` decimal separators.

1. **Never double-click** a CSV to open it (German-locale auto-import can display decimals as
   dates) and **never open-and-save anything under `data/raw/`**. Work on a copy if Excel is
   needed at all.
2. Reliable import: Excel → **Data → Get Data → From Text/CSV** → choose the file → File Origin
   **65001: Unicode (UTF-8)**, delimiter **comma**. In the preview, click the type icon on each
   numeric column → **Using Locale…** → **English (United States)** → **Decimal Number** → Load.
   This parses `0.21` as 0.21 instead of a date.
3. Alternatives: LibreOffice Calc's import dialog (column type Number/Standard with locale
   English (USA)); or inspect values in a plain-text editor (Notepad / VS Code), where no locale
   conversion occurs.
4. Sanity anchors after import: Haaland season xG **25.50** (top row of
   `results/01_top10_xg_25_26.csv`); row counts 29,757 (25/26) and 3,883 (26/27).
5. If a value still shows as a date: re-import with the locale method. Do not "fix" by
   re-typing, and never save over the raw file.

## Outstanding human checks (open)

- **M1** — the three formula checks in `plan.md`.
- **Independent headline recomputation** (method 13.60 vs baseline 12.90) — procedure recorded
  in the 2026-11-12 review; restated for handover in `notes/handoff_to_codex.md`.
- Guided-vs-autonomous and fresh-session activities are separate course activities, not human
  data checks (see `notes/comparison_protocol.md`).
