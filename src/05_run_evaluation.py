# 05_run_evaluation.py — frozen historical evaluation: method vs baseline on dev and final dates.
# Development dates first (optionally with a threshold sensitivity pass), then final dates with the
# SAME frozen specification (plan.md). No weight/threshold changes after dev inspection.

import argparse
import datetime
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import fpl_common as F  # noqa: E402
from fpl_common import baseline_rank, load_season, outcome_points, shortlist  # noqa: E402

DEV_DATES = [7, 13, 19]
FINAL_DATES = [25, 31]
POSITIONS = ["MID", "FWD"]
HORIZON = 5
N = F.N_PICKS
MAX_VALUE = F.DEFAULT_MAX_VALUE
# Frozen floor after dev sensitivity (thr=180 kept; sensitivity evidence printed by --dev-thresholds).
MIN_MINUTES = 180


def score_and_evaluate(df, d, pos, approach, table, out):
    ev = table.merge(out, on="element", how="left")
    ev["subsequent_points"] = ev["subsequent_points"].fillna(0)  # missing window rows -> 0, kept
    ev["subsequent_minutes"] = ev["subsequent_minutes"].fillna(0)
    ev["points_per_1m"] = ev["subsequent_points"] / (ev["value"] / 10)
    return {
        "decision_gw": d, "position": pos, "approach": approach,
        "n_selected": len(ev),
        "mean_points": ev["subsequent_points"].mean(),
        "mean_points_per_1m": ev["points_per_1m"].mean(),
        "zero_minute_selected": int((ev["subsequent_minutes"] == 0).sum()),
        "players": "; ".join(ev["name"]),
    }


def run_once(df: pd.DataFrame, d: int, pos: str, min_minutes: float = MIN_MINUTES) -> list[dict]:
    cfg_m, _, method = shortlist(df, d, pos, MAX_VALUE, N, lookback=5, min_recent_minutes=min_minutes)
    cfg_b, _, base = baseline_rank(df, d, pos, MAX_VALUE, N, lookback=5, min_recent_minutes=min_minutes)
    assert cfg_m["n_pool"] == cfg_b["n_pool"], "method and baseline pools must be identical"
    out = outcome_points(df, d, HORIZON)
    return [score_and_evaluate(df, d, pos, "method", method, out),
            score_and_evaluate(df, d, pos, "baseline", base, out)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--season", default="2025_26")
    ap.add_argument("--dev-thresholds", action="store_true",
                    help="development-only sensitivity of the minutes floor on DEV dates")
    a = ap.parse_args()
    df = load_season(a.season)
    stamp = datetime.datetime.now().isoformat(timespec="seconds")

    if a.dev_thresholds:
        recs = []
        for thr in (90, 120, 180, 270):
            for d in DEV_DATES:
                for pos in POSITIONS:
                    cfg, _, method = shortlist(df, d, pos, MAX_VALUE, N,
                                               lookback=5, min_recent_minutes=thr)
                    _, _, base = baseline_rank(df, d, pos, MAX_VALUE, N,
                                               lookback=5, min_recent_minutes=thr)
                    out = outcome_points(df, d, HORIZON)
                    for label, table in (("method", method), ("baseline", base)):
                        ev = table.merge(out, on="element", how="left")
                        ev["subsequent_points"] = ev["subsequent_points"].fillna(0)
                        ev["points_per_1m"] = ev["subsequent_points"] / (ev["value"] / 10)
                        recs.append({"threshold": thr, "decision_gw": d, "position": pos,
                                     "approach": label, "pool_size": cfg["n_pool"],
                                     "mean_points": ev["subsequent_points"].mean(),
                                     "mean_points_per_1m": ev["points_per_1m"].mean()})
        sens = pd.DataFrame(recs)
        sens.to_csv("results/05_dev_threshold_sensitivity.csv", index=False)
        piv = sens.groupby(["threshold", "approach"], as_index=False)[
            ["mean_points", "mean_points_per_1m"]].mean()
        print("\nDEV-only threshold sensitivity (judgement; frozen spec still uses 180):")
        print(piv.to_string(index=False))
        print("[saved] results/05_dev_threshold_sensitivity.csv — dev dates only, "
              "no weights or final dates touched.")

    window = []
    for d in DEV_DATES:
        for pos in POSITIONS:
            window += run_once(df, d, pos)
    dev = pd.DataFrame(window)

    # Frozen spec goes unchanged into final dates.
    final_rows = []
    for d in FINAL_DATES:
        for pos in POSITIONS:
            final_rows += run_once(df, d, pos)
    final = pd.DataFrame(final_rows)

    dev.insert(0, "kind", "dev")
    final.insert(0, "kind", "final")
    allr = pd.concat([dev, final], ignore_index=True)
    allr.to_csv("results/05_evaluation_summary.csv", index=False)

    final_both = final.groupby(["approach"], as_index=False)[["mean_points", "mean_points_per_1m"]].mean()
    by_approach = {r["approach"]: r for _, r in final_both.iterrows()}
    m, b = by_approach["method"], by_approach["baseline"]
    if m["mean_points"] > b["mean_points"]:
        verdict = "HIGHER observed performance"
    elif m["mean_points"] == b["mean_points"]:
        verdict = "TIE"
    else:
        verdict = "LOWER observed performance"

    md = [f"# 05_evaluation_summary.md (generated {stamp})", "",
          f"- Season: `{a.season}`; N={N} picks per approach per run; inclusive cap "
          f"value <= {MAX_VALUE}; eligibility floor {MIN_MINUTES} recent-window minutes; "
          "weights per plan.md (frozen).",
          f"- Development dates {DEV_DATES}, final dates {FINAL_DATES}; horizon {HORIZON} GWs.",
          "- Primary metric: mean subsequent points per selected player. Secondary: points per GBP 1m "
          "at selection-time price.",
          "- Interpretation rule (pre-registered in plan.md): higher / tie / lower OBSERVED "
          "performance; two final dates and two positions are a limited demonstration, not proof of "
          "general superiority.",
          "- Dependence note (corrected in plan.md): outcome windows do not overlap between dates, "
          "but recurring players and teams are shared across runs, so date-level results are NOT "
          "independent.", "",
          "## By decision date and position", "",
          "| kind | date | pos | approach | n | mean pts | mean pts/1m | players |",
          "|---|---|---|---|---|---|---|---|"]
    for _, r in allr.iterrows():
        md.append(f"| {r['kind']} | GW{r['decision_gw']} | {r['position']} | {r['approach']} | "
                  f"{r['n_selected']} | {r['mean_points']:.2f} | {r['mean_points_per_1m']:.2f} | "
                  f"{r['players']} |")
    md += ["", f"## Final-dates overall (mean over GW{FINAL_DATES[0]} and GW{FINAL_DATES[1]}, both positions)", "",
           f"- method: {m['mean_points']:.2f} pts/player, {m['mean_points_per_1m']:.2f} pts per GBP1m",
           f"- baseline: {b['mean_points']:.2f} pts/player, {b['mean_points_per_1m']:.2f} pts per GBP1m",
           f"- Verdict by the pre-registered rule: {verdict}.", "",
           "## Documented limitations", "",
           "- Players with no rows in the outcome window (injury free or blanked gameweeks) count as "
           "0 points; no selected player is removed after selection.",
           "- Postponed matches are attributed to the gameweek in which they were actually played "
           "(row `round` = played round), so postponements can shift points out of a measured window.",
           "- Method and baseline share the identical candidate pool (asserted per run), price source, "
           "eligibility floor, tie-breaks and cutoffs (src/fpl_common.py)."]
    Path("results/05_evaluation_summary.md").write_text("\n".join(md), encoding="utf-8")
    print("\nSummary (FINAL dates only, mean over dates and positions):")
    print(final_both.to_string(index=False))
    print(f"[saved] results/05_evaluation_summary.csv and .md | verdict: {verdict}")


if __name__ == "__main__":
    main()
