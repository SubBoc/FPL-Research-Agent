# Handoff — FPL hidden-gem agent, historical prototype (stage 1–3 complete)

Written 2026-11-12 by the agent (OpenCode, GLM-5.3 Flash Free, free tier; exact model version metadata unavailable). Project state at handoff: git repo, auto-save commits present (latest `702fb40`), no manual commits pushed, worktree clean at time of writing.

## Agreed direction (value proposition, question, scope)

- **Value proposition (proposed, not established):** for FPL managers with limited research time, evidence-based identification of affordable players via an agent combining current-season underlying stats, playing-time, prices, ownership and fixtures. Faster research and better recommendations are hypotheses; historical evaluation can test recommendation performance, not time savings.
- **Research question (approved revision, 2026-11-06):** "Can a transparent current-season xG/xA method identify budget midfielders and forwards who subsequently outperform a recent-points-per-price baseline?"
- **Approved scope:** data audit; transparent shortlist method (MID/FWD only); recent-points-per-price baseline; historical evaluation with saved verification evidence; CSV/Markdown outputs on existing dependencies. Ownership omitted from score (`selected` counts as context only, never %); historical prices from latest completed row with approximation labeling; minutes floor 180 over the recent 5 GWs; no historical future-fixture reconstruction; £6.0m ⇔ `value ≤ 60` inclusive.
- **Deferred by approval:** previous-season features, age bonuses, other leagues, squad optimisation/captaincy/chips, GUI, complex ML, extra LLM APIs, and — until the user reviews results — the entire live stage (which must refresh performance history beyond GW6 together with prices and fixtures).

## Completed scripts, outputs, run commands

Scripts (numbered in run order; shared code in `src/fpl_common.py`): `01_top10_xg.py`, `02_profile_data.py`, `03_shortlist.py` (method + `--baseline` modes), `04_evaluate.py`, `05_run_evaluation.py`, `10_checks.py`. All invoked as `.\.venv\Scripts\python.exe -X utf8 src/<script>.py [args]` (see `data/README.md`, `plan.md`, and previous session summary for full CLI examples).

Outputs: `results/01_top10_xg_25_26.csv`; `results/02_data_audit.md` + `data/derived/02_gameweek_inventory_*.csv`; 10 method + 10 baseline shortlists `results/03_{shortlist,baseline}_s2025_26_gw{7,13,19,25,31}_{MID,FWD}_max60_n5.csv/.md`; `results/04_eval_shortlist_s2025_26_gw13_MID_max60_n5.csv`; `results/05_evaluation_summary.csv/.md`, `results/05_dev_threshold_sensitivity.csv`; `results/10_verification_report.md`, `10_verification_table.csv`, `10_exception_tracebacks.md`. Raw files in `data/raw/` are byte-identical to delivery (sha256 prefixes `0d09f1f1cb1b5520` / `0582c8e138db90af`).

Model metadata: analysis agent = OpenCode harness, GLM-5.3 Flash Free (free tier), sessions 5–6 Nov 2026; per-session prompt/output logging was NOT systematically saved to files — treat as **unknown** beyond this note.

## Findings: reported vs independently verified

- **Verified (automated checks, 14 GREEN / 0 RED):** numeric integrity of `expected_*`/points/minutes/value/`xP`/ICT columns in both files; element↔name 1:1 within seasons; known-answer aggregation incl. double gameweeks (C4); cutoff enforcement (C7); leakage test — tampering all post-decision rows leaves the pre-decision shortlist byte-identical (C8); independent recomputation of the `01` top-ten-xG via a different code path (C9); 409 legitimate DGW player-gameweeks preserved, 20 identical rescrapes dropped (C10); blanks at GW31/34 (C11); boundary inclusivity `value=60` in / `61` out, 179 min out, GK rejected (C6); prices never from future rows (C14).
- **Reported but NOT independently verified:** the historical evaluation results themselves (below) rest on one model-written pipeline; the user's three Excel checks (M1) are pending; another model agreeing would not count as verification.
- **Result:** method 13.60 vs baseline 12.90 mean subsequent points on the two final dates (GW25, GW31) → *higher observed performance* per the pre-registered rule. Honest caveat: on dev dates (GW7/13/19) the method was below the baseline on dev-date **averages** at every tested minutes threshold (per-date exceptions at the frozen 180 floor: GW7 MID and GW13 FWD, where the method was equal or higher — wording corrected 2026-11-12, see plan.md log); two final dates are a limited demonstration, and recurring players/teams make date-level results dependent.

## Unresolved checks and limitations

- **Pending human checks (M1):** Excel SUMIF/COUNTIF on Haaland — xG 25.5, goals 27, 38 rows (columns A/M/Q of `data/raw/fpl_25_26_all gw_merged.csv`). Open read-only, never save from Excel.
- **Historical timing assumptions:** prices labeled approximations when the latest row predates GW d-1; postponed matches attributed to the gameweek actually played; missing outcome-window rows count 0 points and selected players are never dropped post-hoc; `xP` excluded (timing unverified); no historical fixture context.
- **Ownership-% impossible** from these files (`selected` counts only) — D3 UNVERIFIED by scope.
- **NEW (2026-11-12):** the 26/27 file **fails taxonomy check V-005** (`transfers_balance == transfers_in − transfers_out`); the 25/26 file passes. Reported, not corrected; columns unused in v1 scoring.
- The taxonomy's DQ-002/003 date-like tokens ("02. Jun" in xP, "01. Aug" in creativity etc.) are **Excel display artifacts, not file content** — both raw files parse fully numeric (verified 2026-11-12). The mitigation remains: never open-and-save raw CSVs from Excel (German locale turns `0.21` into "Feb 21").

## Freeze chronology (status: UNVERIFIED — discrepancy documented 2026-11-12)

The original text of this section asserted that the frozen specification was written before
`src/05_run_evaluation.py` computed final-date outcomes. That ordering is **not verifiable from
the preserved record**, and as preserved the record contradicts it:

- All pipeline outputs carry stamps of **2026-11-05 15:20–16:42** (embedded "Generated:" stamps
  and filesystem mtimes agree), including `results/05_evaluation_summary.md` (2026-11-05
  16:34:09).
- The plan.md approved-changes log dates the approval and freeze **2026-11-06**.
- Git shows no commits between 2026-11-05 14:27 (initial commit, containing a 25-line plan.md
  without the frozen-specification section) and 2026-11-12; all stage 1–3 work was first
  committed in the 2026-11-12 auto-saves.

Consequently: **freeze-before-final-outcome is UNVERIFIED, and the final outcomes have already
been seen.** The plan.md log entries are retained verbatim (dates were not changed); if
contemporaneous evidence (e.g. session history) resolves the ordering, record it with its
source in a new dated entry. Until then, any revision of the frozen specification must be
disclosed as post-hoc and evaluated as such. What the record does support: the minutes-floor
sensitivity (90/120/180/270) was computed on **dev dates only**
(`results/05_dev_threshold_sensitivity.csv`), and the final evaluation was never rerun after
that; original outputs are preserved.

## Course-workflow comparisons — status: NOT done

- **Guided-workflow vs bounded-autonomous-agent comparison:** not started; unknown beyond the fact that separate runs must be preserved (a fixed task spec, snapshot and criteria will need to be assembled first).
- **Independent headline recomputation (without the agent):** not started; the C7/C9 independent-path checks are within-agent evidence, not user recomputation.
- **Fresh-session replication / second model:** not started; unknown.
- **User Excel checks M1:** pending.

## AGENTS.md and fpl_data_taxonomy.json

- `AGENTS.md` (updated 2026-11-12 by the professor) now contains 9 standing rules plus a new "Dataset taxonomy" section requiring that `data/fpl_data_taxonomy.json` be read before any FPL data work and that its checks be implemented in code. It also holds the three agent-added rules from mistakes 1/3/4 (aggregate-not-deduplicate; derive expectations from plan.md; run every CLI mode before stage completion).
- `fpl_data_taxonomy.json` (root, v1.0, created 2026-11-12): structured data dictionary for the 46 FPL columns with candidate keys (season+element+fixture), parsing policy, 12 validation checks (V-001…V-012), prediction guardrails, and a 2-row sample from the **2026/27** file. Its evidence scope honestly states it is based on 2 pasted rows and is a specification, not an executable validator.
- **Are its definitions used by the code? NO, not yet.** `src/fpl_common.py` predates the taxonomy and implements its own dtype guards (which cover the scoring-relevant columns). None of V-001…V-012 is wired in as code (C1–C14 cover some overlapping ground: V-004 round==GW, V-006 xGI arithmetic partially, V-007 key uniqueness partially). Closing that gap is the natural first task of the review stage: implement V-003/V-005/V-007/V-008-style checks in `src/10_checks.py`, and reconcile the taxonomy's "candidate key = element+fixture" with the observed 20 identical-row rescrapes.

## Environment: OneDrive/uv

`uv run` fails with access-denied removing `.venv\...\my_analysis-0.1.0.dist-info` (OneDrive lock during package rebuild). **Not fixed.** All documented commands use `.venv\Scripts\python.exe -X utf8` directly. Do not claim the environment issue is fixed.

## Mistakes ledger (for the Reflection axis)

`mistakes.md` holds Mistakes 1–4, each with detection evidence: 1 — DGW dedup understated season xG (caught by checking duplicates before dropping); 2 — OneDrive/uv build failure (workaround, unresolved); 3 — verification-suite authoring errors (3 first-run REDs, tracebacks preserved in `results/10_exception_tracebacks.md`); 4 — baseline CLI crash from score-mode column assumptions (caught by running every mode). Failures' original outputs were preserved; nothing rerun-and-overwritten.

## Recommended next task

**Review the historical prototype before any live development.** Suggested order: (1) user completes the three Excel checks (M1) and marks them VERIFIED/FAILED in `plan.md`; (2) independent headline recomputation by the user (e.g. recompute one baseline shortlist's mean subsequent points in Excel/pandas without agent code); (3) reconcile `fpl_data_taxonomy.json` checks with `src/10_checks.py` and resolve V-005 in the 26/27 file; (4) fresh-session replication if desired; (5) only then plan the live stage (`src/06_fetch_live.py` with snapshot validation per taxonomy guardrails).

## Addendum — 2026-11-12 repair stage (documentation/verification repairs; historical outputs untouched)

- **Owner human check recorded:** the 2025/26 top-ten-xG output confirmed correct (suite row
  **M2, VERIFIED**; exact scope and the locale-safe Excel import procedure in
  `notes/human_checks.md`). M1 and the headline recomputation stay UNVERIFIED.
- **Verification repairs:** vacuous C1 replaced (mistakes.md Mistake 5; pre-repair suite and
  code archived in `results/archive/2026-11-12_pre_repair/`); taxonomy rules inspected and
  wired per `notes/taxonomy_rule_status.md` (V-001/V-004/V-006/V-007/V-008/V-009/V-010/V-011 +
  T-001 implemented; V-002 sample-scope; V-012 deferred). Full suite re-run:
  **23 GREEN / 1 RED / 6 UNVERIFIED / 1 VERIFIED**. The one RED is V-005 (26/27 transfers
  arithmetic, 2 GW2 rows; unused columns; evidence `results/11_taxonomy_v005_evidence.md`;
  no data values changed).
- **Timing check T-001:** internal cutoff consistency holds at all five decision dates
  (kickoffs of used rows precede the first GW-d kickoff). This is internal consistency only —
  it does not prove information was available before a historical deadline (export provenance
  unverified).
- **Chronology and wording corrections:** freeze-before-outcome documented as UNVERIFIED (see
  the corrected section above); dev-underperformance wording corrected to averages with
  per-date exceptions; both also recorded in the plan.md log without rewriting old entries.
- **New artifacts:** `agent_spec.md` (target product spec — future requirements, recorded
  separately from the historical study); `notes/human_checks.md`; `notes/model_call_log.md`
  (historical session logs disclosed as missing); `notes/taxonomy_rule_status.md`;
  `notes/comparison_protocol.md` (guided-vs-autonomous draft, not executed);
  `notes/handoff_to_codex.md` (Codex handover).
- **Taxonomy path:** AGENTS.md now points to `fpl_data_taxonomy.json` at the project root.
- **Git note (corrected 2026-11-12):** the repair agent executed no git commands, but the
  environment's auto-save mechanism committed and pushed these changes to `origin/main`
  (HEAD `fe2a18c`) during the session — see `notes/handoff_to_codex.md` §1.
