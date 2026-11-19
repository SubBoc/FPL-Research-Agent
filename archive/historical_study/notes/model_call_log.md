# Model-call log

Per `AGENTS.md` ("Model calls"): fix random seeds, and log the prompt, output and model name of
every model call. This file starts that record (2026-11-12).

**Format:** date | session | model id | prompt (summary) | output (summary) | interventions |
files touched.

**Disclosures (unavailable telemetry):**

- The harness does not persist per-call telemetry to files; entries below are written by the
  agent from session context and summarize prompts rather than quoting them in full.
- **Historical sessions (2026-11-05, 2026-11-06): no saved prompts, outputs or logs exist.**
  What is known about them is limited to what `plan.md`, `data/README.md` and
  `notes/historical_prototype_handoff.md` record. This is a permanent gap, disclosed in the
  handover.
- Model identifier: the harness registry reports **`opencode/glm-5.3-flash-free`**
  ("GLM-5.3-Flash Free", provider `opencode`, free tier, status active) — confirmed 2026-11-12
  via the harness model registry. The exact underlying model version behind this id is not
  exposed to the agent.
- No model calls occur inside the numerical pipeline (pure pandas, deterministic, no stochastic
  components; no seeds required).

## Entries

### 2026-11-12 — review session

- **Model:** opencode/glm-5.3-flash-free.
- **Prompt (summary):** owner asked for a critical review of the completed historical prototype:
  saved outputs vs reported findings, cutoffs/eligibility/prices/postponements/missing outcomes,
  exact headline calculation + Excel recomputation, freeze evidence, taxonomy/docs/code
  agreement, verification credibility, failure evidence, professor-activity status. Read-only
  boundaries (no edits, no regeneration, no live data, no commits).
- **Output (summary):** review delivered in chat — evidenced findings, unsupported claims
  (freeze chronology; per-date dev wording), material problems (vacuous C1; taxonomy not wired;
  V-005 unevidenced; model logs missing), Excel headline recomputation procedure,
  professor-activity status table, proposed corrections and execution plan.
- **Interventions:** none beyond the prompt.
- **Files touched:** none (read-only review).
- **Read-only recomputation executed during the session** (recorded here per the model-call
  rule): a single Python snippet loaded the raw 25/26 file and the saved `03_*` shortlist CSVs,
  recomputed outcome sums for the 20 final-date picks through a fresh code path, and reproduced
  the headline exactly (method 13.60 vs baseline 12.90; all four run means matched). No files
  were written. This is agent-side corroboration, not user verification.

### 2026-11-12 — repair stage (this session)

- **Model:** opencode/glm-5.3-flash-free.
- **Prompt (summary):** owner recorded their manual verification of the top-ten-xG output
  (exact scope; headline recomputation explicitly NOT performed), set target product
  requirements (`agent_spec.md`), authorized bounded documentation/verification repairs, set
  preservation boundaries, and requested a Codex handover.
- **Output (summary):** repairs and documentation (full list in the completion report and
  `notes/handoff_to_codex.md`).
- **Interventions:** owner boundary constraints — no `data/raw/` modification, no regeneration
  of historical shortlists/evaluation outputs, no live collection, no dependencies/commits, and
  no human check may be marked verified without the owner's explicit confirmation.
- **Files touched:** `src/10_checks.py` (C1 replaced; V/T checks added), `src/11_taxonomy_v005_evidence.py`
  (new), `results/10_*` (re-run outputs; pre-repair copies archived), `results/11_*` (new
  evidence), `results/archive/2026-11-12_pre_repair/`, `agent_spec.md`, `AGENTS.md`, `plan.md`,
  `mistakes.md`, `data/README.md`, `notes/*` (handoff, human checks, taxonomy status, comparison
  protocol, model log).
- **Git disclosure:** the agent executed no git commands; the environment's background auto-save
  committed and pushed the changes to `origin/main` (HEAD `fe2a18c`, 2026-11-12 16:25) during
  the session. Recorded here and in the handover for accuracy.
- **Scripts executed:** `src/11_taxonomy_v005_evidence.py` (once); `src/10_checks.py` (twice —
  full re-run after each check change per the AGENTS rule; the second run followed fixes to two
  check-authoring errors, see `mistakes.md` Mistake 6).

### 2026-11-12 — §6 revision session (agent_spec.md)

- **Model:** opencode/glm-5.3-flash-free.
- **Prompt (summary):** owner asked for a revision of `agent_spec.md` §6 before approving
  implementation: correct scoring rules against current official FPL rules (clean-sheet
  eligibility/awards, no prorating below 60', GK goal points; record season + source); specify
  a simple complete calculation (lookbacks, minimum evidence, missing data, exact rate formulas
  incl. blending, playing-time scenarios, scenario-based appearance points, CS estimator
  respecting qualification, fixture sums with blanks/doubles); inspect the schema before
  claiming unavailable data; accurate included/omitted list incl. conceded deductions and
  penalty saves, no blanket "downward bias" claim, output semantics; clearly defined model
  probabilities with honest uncertainty; dev/eval windows, baseline, per-position metrics,
  recommendation checks; preserve GW25/31 disclosure; concrete defaults; list remaining owner
  decisions. Documentation only — no engine implementation, no live data, no regeneration, no
  installs, no commit/push.
- **Web search performed (2 calls):** official FPL scoring rules for 2026/27 — results
  corroborated GK goals = 10 pts, CS ≥60' with no prorating, MID CS 1 / FWD 0, defcon rule
  (DEF ≥10 CBIT / MID-FWD ≥12 CBIRT, GK excluded), conceded deduction, appearance 1/2 pts.
  Sources cited in §6.1 (fantasy.premierleague.com/en/help/rules; premierleague.com explainer),
  accessed 2026-11-12.
- **Output (summary):** §6 fully rewritten (§6.1 rules + corrections; §6.2 schema inspection;
  §6.3 nine-step calculation; §6.4 components table; §6.5 probabilities/uncertainty; §6.6
  validation plan; §6.7 defaults table; §6.8 owner decisions D1–D8); §5 pointer line added;
  plan.md dated log entry appended. Returned the revised proposal and remaining decisions in
  chat.
- **Interventions:** owner boundaries (documentation only; preserve historical study and
  `results/`; never modify `data/raw/`; no implementation before approval).
- **Files touched:** `agent_spec.md` (§5 pointer, §6 rewrite), `plan.md` (log entry), this
  file. No scripts executed; no engine code written; no git commands run by the agent.
