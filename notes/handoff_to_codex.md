# Handoff to Codex — FPL BA AI Project (written 2026-11-12, after the authorized repair stage)

Audience: a fresh Codex session continuing this project. Read in this order: `AGENTS.md`,
`plan.md`, `notes/historical_prototype_handoff.md`, `notes/handoff_to_codex.md` (this file),
`fpl_data_taxonomy.json`, `notes/taxonomy_rule_status.md`, `notes/human_checks.md`,
`mistakes.md`, `agent_spec.md`, `notes/comparison_protocol.md`.

## 1. Git state and uncommitted changes

- Repository root: `.../AI Project/my-analysis`. Remote: `github.com/SubBoc/FPL-Recommender-Agent`.
- **Correction (2026-11-12, recorded for accuracy):** the environment's background auto-save
  mechanism committed **and pushed** the repair-stage changes to `origin/main` during this
  session; HEAD at handoff is **`fe2a18ce6fd99733d55bfffd1cded663795bb2d4`**
  ("Auto-save 2026-11-12 16:25:39"), identical with `origin/main`. The repair agent itself
  executed no `git commit`/`git push`; the working tree is clean. Earlier auto-save commits on
  2026-11-12: `ad3b8d2`, `a08b87d` (16:24), `fe2a18c` (16:25).
- The repair-stage content committed in these auto-saves: new files `agent_spec.md`,
  `src/11_taxonomy_v005_evidence.py`, `results/11_taxonomy_v005_evidence.md`,
  `results/11_v005_26_27_mismatches.csv`, `results/archive/2026-11-12_pre_repair/` (README +
  4 archived files), `notes/human_checks.md`, `notes/model_call_log.md`,
  `notes/taxonomy_rule_status.md`, `notes/comparison_protocol.md`, this file; modified
  `AGENTS.md` (taxonomy path corrected to project root; one added honesty rule), `plan.md`
  (dated log entries; M1/M2 status; model-call pointer), `mistakes.md` (Mistakes 5–6),
  `data/README.md` (sub-appearance counts clarified; V-005 limitation; import-procedure
  pointer), `notes/historical_prototype_handoff.md` (freeze section corrected to UNVERIFIED;
  dev wording corrected; addendum), `src/10_checks.py` (C1 replaced; V/T checks added),
  `results/10_verification_report.md` + `results/10_verification_table.csv` (re-run outputs),
  `results/10_exception_tracebacks.md` (appended).
- Git history limitation: everything from the 2026-11-05–06 work sessions was first committed
  in the 2026-11-12 auto-saves; history cannot date the freeze vs the final evaluation run.

## 2. Work states

**Completed (historical prototype — preserved, do not rerun):** data audit (`01`, `02`), frozen
MID/FWD shortlist pipeline (`fpl_common`, `03`, `04`, `05`), 20 shortlists + evaluation summary
(`03_*`, `04_*`, `05_*`), verification suite (`10`). Historical headline: **method 13.60 vs
baseline 12.90** mean subsequent points on final dates GW25/GW31 (two-date observed comparison;
reproduced exactly by an independent agent-side recomputation on 2026-11-12 — agent-side only).

**Verified:**
- Owner manual check (2026-11-12): the 2025/26 top-ten-xG output (`results/01_top10_xg_25_26.csv`)
  is correct — suite row **M2, VERIFIED** (exact scope: `notes/human_checks.md`). The owner also
  observed Excel displaying some xG entries as dates → classified as an import/display artifact
  (raw tokens verified numeric by C1/V-003); **not** an agent analytical failure.
- Automated suite after repairs: **23 GREEN / 1 RED / 6 UNVERIFIED / 1 VERIFIED**
  (`results/10_verification_report.md`). Internal cutoff/leakage/price checks (C7/C8/C14),
  known-answer aggregation (C4), DGW/dedup handling (C10/V-007), boundaries (C6), empty-pool
  behavior (C12), timing internal consistency (T-001) all pass.

**Failed / unresolved:**
- **V-005 RED** (26/27 file): `transfers_balance == transfers_in − transfers_out` fails on 2 GW2
  rows (elements 166, 28). Evidence: `results/11_taxonomy_v005_evidence.md`,
  `results/11_v005_26_27_mismatches.csv`. Columns unused in v1 → no historical result affected;
  no data changed; resolve supplier semantics before using transfer features in the live stage.
- **OneDrive/uv issue (unfixed):** `uv run` fails removing `.venv\...\my_analysis-0.1.0.dist-info`
  (OneDrive lock). Workaround for everything: `.\.venv\Scripts\python.exe -X utf8 src/<script>.py`.
  Do not claim it fixed; do not retry uv blindly (mistakes.md Mistake 2).
- **Freeze chronology UNVERIFIED:** evaluation outputs stamped 2026-11-05 16:33–16:42; freeze
  entry dated 2026-11-06; no commits between 11-05 14:27 and 11-12. Freeze-before-outcome cannot
  be evidenced; final outcomes have been seen. Any spec revision must be disclosed as post-hoc
  (plan.md log, handoff addendum).
- **Historical model-call logs missing** (5–6 Nov sessions): permanent gap, disclosed in
  `notes/model_call_log.md`.

**Unverified / not started (do not mark complete without owner confirmation or execution):**
- M1 owner formula checks (Haaland SUMIF xG 25.5 / goals 27 / COUNTIF 38 rows).
- Owner independent recomputation of the headline (13.60 vs 12.90) — NOT performed by the owner;
  procedure in §7 below.
- Guided-vs-autonomous comparison (protocol drafted: `notes/comparison_protocol.md`; execution
  explicitly deferred by the owner).
- Fresh-session replication and discrepancy explanation.
- Live stage (D1/D2 deferred checks), V-002 (sample-scope), V-012 (needs supplier docs), D3
  (ownership-% out of scope by approval).

## 3. Scripts, outputs, evidence paths

- Scripts (run order): `src/01_top10_xg.py`, `src/02_profile_data.py`, `src/fpl_common.py`
  (shared loader/features/weights), `src/03_shortlist.py` (`--baseline` flag), `src/04_evaluate.py`,
  `src/05_run_evaluation.py` (`--dev-thresholds` mode), `src/10_checks.py` (full suite),
  `src/11_taxonomy_v005_evidence.py` (new).
- Key outputs: `results/01_top10_xg_25_26.csv`; `results/02_data_audit.md` +
  `data/derived/02_gameweek_inventory_*.csv`; `results/03_{shortlist,baseline}_s2025_26_gw{7,13,19,25,31}_{MID,FWD}_max60_n5.csv/.md`;
  `results/04_eval_shortlist_s2025_26_gw13_MID_max60_n5.csv`; `results/05_evaluation_summary.csv/.md`;
  `results/05_dev_threshold_sensitivity.csv`; `results/10_verification_report.md` +
  `10_verification_table.csv` + `10_exception_tracebacks.md`; `results/11_taxonomy_v005_evidence.md`
  + `11_v005_26_27_mismatches.csv`; `results/archive/2026-11-12_pre_repair/` (pre-repair suite).
- Originals under `results/03_*` and `results/05_*` are frozen evidence — never overwrite.

## 4. Working commands and environment

- Windows, PowerShell, project inside OneDrive. Python venv at `.venv` (pandas, numpy; no other
  runtime deps).
- **All runs:** `.\.venv\Scripts\python.exe -X utf8 src/<script>.py [args]` (never `uv run`).
  Examples:
  - `.\.venv\Scripts\python.exe -X utf8 src/10_checks.py` (writes results/10_*)
  - `.\.venv\Scripts\python.exe -X utf8 src/03_shortlist.py --season 2025_26 --decision-gw 13 --position MID --max-price 6.0 --n 5`
  - `.\.venv\Scripts\python.exe -X utf8 src/05_run_evaluation.py --dev-thresholds`
- Console output is part of the audit trail (row counts printed after every filter/merge/drop).
- PowerShell gotcha: multi-line Python via `python -c` heredocs loses double quotes; use temp
  script files instead.

## 5. Data locations and versions

- `data/raw/fpl_25_26_all gw_merged.csv` — 2025/26, GW1–38, 29,757 rows, sha256 prefix
  `0d09f1f1cb1b5520`. Primary historical file.
- `data/raw/fpl_26_27_merged (up to gw 6).csv` — 2026/27, GW1–6, 3,883 rows, sha256 prefix
  `0582c8e138db90af`. Partial/stale; fails V-005 (2 rows); insufficient for live
  recommendations by itself.
- Both: 46 identical columns; row = player × fixture (DGWs ⇒ 2 rows); only fully-identical
  rescrapes dropped (20 rows/10 pairs in 25/26, all in GW1–9). Identity: `element`↔`name` 1:1
  within a season, never across seasons. Dictionary: `fpl_data_taxonomy.json` (project root).
- `data/raw/` is immutable (AGENTS rule); derived data belongs in `data/derived/`.

## 6. Model/session metadata and gaps

- Harness registry: **`opencode/glm-5.3-flash-free`** ("GLM-5.3-Flash Free", provider opencode,
  free tier, active). Exact underlying version not exposed.
- Sessions: 2026-11-05/06 (build; **no saved logs** — permanent gap), 2026-11-12 (review +
  repair; logged from session context in `notes/model_call_log.md`).
- Codex must establish and log its own model id/settings per `AGENTS.md` (Model calls) and
  `notes/model_call_log.md` format.
- No model calls inside the numerical pipeline (deterministic pandas; no seeds needed).

## 7. Two studies — keep them distinct

1. **Historical prototype (done, preserved):** research question "Can a transparent
   current-season xG/xA method identify budget MID/FWD who beat a recent-points-per-price
   baseline?" — frozen spec in `plan.md`, boundaries (value ≤ 60 inclusive, ownership excluded,
   dev GW7/13/19, final GW25/31, no live stage) still stand. Its result is a limited two-date
   observed comparison; dev-date averages ran the other way; freeze chronology unverified.
2. **Target product (`agent_spec.md`, future work):** explained-replacement web app for all
   four positions with squad context, affordability from selling price + bank (NOT the £6.0m
   historical cap — scope distinction must be stated), estimated 5-GW/next-GW points, keep-vs-
   transfer comparison, live + saved-demo modes. Nothing in it is implemented or validated; the
   historical MID/FWD backtest does not validate the four-position methods.

## 8. Owner headline recomputation (still pending — give the owner this)

Level 1: on `results/05_evaluation_summary.csv`, `=AVERAGEIFS(F:F, A:A, "final", D:D, "method")`
→ 13.60; `"baseline"` → 12.90 (F = mean_points, A = kind, D = approach).
Level 2 (from raw + saved shortlists, no agent code): for each of the 20 final-date picks in the
eight `results/03_{shortlist,baseline}_s2025_26_gw{25,31}_{MID,FWD}_max60_n5.csv` files, compute
`=SUMIFS(raw!AI:AI, raw!J:J, <element>, raw!AT:AT, ">="&d, raw!AT:AT, "<="&d+4)` (columns:
J element, AI total_points, AT GW; verify the header), average the 5 picks per run, then average
the four run means per approach → expect 13.60 / 12.90. Missing outcome rows count 0 (spec).
No dedup needed for final dates (identical rescrapes are all in GW1–9). Import via the
locale-safe procedure in `notes/human_checks.md`; never save over `data/raw/`.

## 9. Phased implementation plan for the target application (proposed; owner approves each gate)

- **Phase 0 — approvals:** owner signs off `agent_spec.md`; approves/adjusts the §6
  points-translation proposal (that proposal is inside `agent_spec.md`); owner completes M1 +
  headline recomputation.
- **Phase 1 — data foundation:** `src/06_fetch_live.py` (FPL API: bootstrap-static + element
  history + fixtures), snapshot validation per taxonomy guardrails + D1/D2 checks, dated
  snapshot files for the saved demo; refresh history beyond GW6 together with prices/fixtures.
- **Phase 2 — points engine:** implement the approved translation (minutes projection, per-90
  conversions, clean-sheet component for DEF/GK); calibration/validation report on a
  pre-disclosed window (not the already-seen GW25/31 without disclosure); all four positions.
- **Phase 3 — squad import:** team ID → squad, editable corrections (bank, free transfers,
  transfers made, selling prices), displayed timestamps/staleness.
- **Phase 4 — recommendation engine:** eligibility incl. squad affordability, position-specific
  estimates, opt-in penalty handling, keep-comparison, fewer-than-three explanations.
- **Phase 5 — UI + demo:** simple local web page, README, saved-demo snapshot + example squad +
  reference outputs + verification instructions.
- **Phase 6 — verification & acceptance:** live-mode checks (D1/D2), demo-vs-reference checks,
  professor acceptance per `agent_spec.md` §13.

## 10. Smallest recommended next task

Owner completes the two pending human verifications — the three M1 Excel checks (plan.md) and
the Level-1/Level-2 headline recomputation (§8) — and records the results in `plan.md`; then
approves or adjusts the points-translation proposal in `agent_spec.md` §6. No code changes are
needed before those two owner actions.

## 11. Course-activity rules (restate, so they survive the tool change)

- Human verification of specific claims ≠ agent checks ≠ fresh-session replication; keep them
  distinct and labelled. Another agent's agreement is not verification.
- A method-vs-baseline comparison does not fulfil the guided-vs-autonomous activity
  (`notes/comparison_protocol.md`; execution deferred).
- Preserve failures and original outputs; log model calls; never modify `data/raw/`; every
  number in a write-up comes from a `results/` file and names the script that made it.
