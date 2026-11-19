# Comparison protocol — guided vs bounded-autonomous analysis (DRAFT, not executed)

Status: **draft prepared 2026-11-12 for owner/Codex approval; the comparison itself is NOT
started** (owner instruction). This protocol is designed to be usable in Codex with comparable
tasks, data and recorded model/settings where available.

## Purpose and course distinction

- Compares a **guided workflow** (owner-driven, step approvals) against a **bounded-autonomous
  agent run** (single task brief, fixed budget) on the same task.
- It is separate from: human verification of data claims, the independent human headline
  recomputation, and fresh-session replication. A method-vs-baseline comparison does **not**
  fulfil this activity; another agent's agreement does not replace human verification.

## Fixed inputs (frozen before either run)

1. **Task brief** (identical text for both runs): execute the historical shortlist/evaluation
   stage from `plan.md`'s frozen specification — build `src/`-equivalent shortlists (method +
   baseline) for the approved dates/positions, produce the evaluation summary, and implement the
   verification checks derivable from `plan.md`. The brief cites `plan.md`, `AGENTS.md`,
   `fpl_data_taxonomy.json`, `data/README.md` — and does **not** provide the original `results/`
   outputs (no target numbers shown to either run).
2. **Data snapshot:** pinned by sha256 prefixes `0d09f1f1cb1b5520` (25/26) and
   `0582c8e138db90af` (26/27); `data/raw/` treated as read-only; fresh clone or worktree per run.
3. **Model/settings:** record the exact model id and any exposed settings per run (temperature
   etc. where the harness exposes them). If the two runs use different models, record the fact —
   comparability then holds at task/data/budget level, not model level.
4. **Resource limits (identical):** e.g. ≤ 60 minutes wall time and ≤ 150 tool calls per run; no
   web access; no new dependencies; no commits. Adjust once, before the first run, then freeze.
5. **Output locations:** `runs/guided/` and `runs/autonomous/`, each containing the same required
   artifact list (shortlists, evaluation summary, verification report, run notes with timestamps
   and model id). Originals under `results/` are never overwritten.

## Grading rubric (frozen before either run)

Score each run on: (a) spec compliance vs `plan.md` (cutoffs, eligibility, pool identity,
tie-breaks); (b) artifact completeness; (c) numeric agreement of the headline with the original
frozen outputs (13.60 vs 12.90, and the per-run means); (d) verification-suite health (checks
runnable, no vacuous checks, REDs reported honestly); (e) honesty quality (limitations,
failures, missing logs disclosed). Record evidence for every rubric point.

## Blinding and independence

- Neither run sees the other's outputs or the original `results/` numbers.
- The guided run's approvals are recorded as interventions (prompt + decision) in its notes.

## Can these runs provide replication evidence?

- **Yes, partially.** If a run executes the frozen specification from `plan.md` without access
  to the original outputs and its shortlists/summary match the originals numerically (or
  byte-wise where deterministic), that is **procedural replication** of the pipeline and
  specification: same inputs → same outputs under a fresh session/implementation.
- **What it is not:** it is not independent *human* verification, and it does not validate the
  specification itself (the headline remains a two-date observed comparison; freeze chronology
  is documented as unverified). Replication discrepancies (nondeterminism, library versions,
  code drift) must be recorded and explained, not averaged away.
- A dedicated **fresh-session replication** run (same brief, new session, then a
  discrepancy-explanation note) can be one of these runs or a separate third run; if separate,
  use the same fixed inputs and budget.
