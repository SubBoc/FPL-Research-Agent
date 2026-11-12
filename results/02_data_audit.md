# 02_data_audit.md

Automated audit of raw files. Row counts printed by every step below are the reasons/logs required by AGENTS.md.

## 2025_26
- File: `data/raw/fpl_25_26_all gw_merged.csv`
- sha256 prefix: `0d09f1f1cb1b5520`
- Gameweek inventory: `data/derived/02_gameweek_inventory_2025_26.csv`
- Full console log of counts is the row-level audit trail; key findings embedded above.

## 2026_27
- File: `data/raw/fpl_26_27_merged (up to gw 6).csv`
- sha256 prefix: `0582c8e138db90af`
- Gameweek inventory: `data/derived/02_gameweek_inventory_2026_27.csv`
- Full console log of counts is the row-level audit trail; key findings embedded above.

## Excel-checkable anchors (UNVERIFIED until user checks)

- SUMIF(name,"Erling Haaland",expected_goals) = 25.50
- SUMIF(name,"Erling Haaland",goals_scored) = 27
- COUNTIF(name,"Erling Haaland") = 38 rows
