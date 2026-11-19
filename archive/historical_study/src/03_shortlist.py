# 03_shortlist.py — transparent, deterministic shortlist for MID/FWD at a historical decision date.
# Example: python src/03_shortlist.py --decision-gw 13 --position MID --max-price 6.0 --n 5

import argparse
import datetime
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from fpl_common import (DEFAULT_MAX_VALUE, LOOKBACK, MIN_RECENT_MINUTES, N_PICKS,  # noqa: E402
                        WEIGHTS, baseline_rank, file_sha256, load_season, shortlist)

SEASONS = {"2025_26": "data/raw/fpl_25_26_all gw_merged.csv",
           "2026_27": "data/raw/fpl_26_27_merged (up to gw 6).csv"}

POS_FULL = {"MID": "midfielder", "FWD": "forward"}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Historical xG/xA shortlist (MID/FWD only).")
    p.add_argument("--season", choices=SEASONS, default="2025_26")
    p.add_argument("--decision-gw", type=int, required=True, help="GW the advice would be given before")
    p.add_argument("--position", choices=["MID", "FWD"], required=True)
    p.add_argument("--max-price", type=float, default=6.0, help="GBP millions, inclusive (6.0 => value<=60)")
    p.add_argument("--n", type=int, default=N_PICKS)
    p.add_argument("--lookback", type=int, default=LOOKBACK)
    p.add_argument("--min-minutes", type=float, default=MIN_RECENT_MINUTES)
    p.add_argument("--baseline", action="store_true", help="rank by recent points/price instead of the score")
    return p.parse_args()


def fmt_v(units: float) -> str:
    return "\N{POUND SIGN}" + f"{units / 10:.1f}m"


def main() -> None:
    a = parse_args()
    max_value = round(a.max_price * 10)
    if a.position not in ("MID", "FWD"):
        sys.exit("Unsupported position: the attacking-based score must NOT be applied to "
                 "goalkeepers or defenders. Explain the limitation instead of ranking them.")
    if a.decision_gw < a.lookback + 1:
        sys.exit(f"Decision GW {a.decision_gw} is earlier than first complete {a.lookback}-GW window.")

    # --- Interpreted configuration, printed BEFORE any recommendations (plan: never silent). ---
    path = SEASONS[a.season]
    cfg_echo = {
        "position (hard)": a.position,
        "max price (hard, inclusive)": f"{fmt_v(round(a.max_price * 10))} (value <= {max_value})",
        "n recommendations": a.n,
        "recent window": f"GW{a.decision_gw - a.lookback}-{a.decision_gw - 1} (completed before decision)",
        "min recent minutes (eligibility)": a.min_minutes,
        "score weights (judgement choices)": WEIGHTS,
        "data cutoff": f"rows with GW <= {a.decision_gw - 1} only; future-fixture context EXCLUDED "
                       f"(plan.md revision 5)",
        "season file": path,
        "sha256 prefix": file_sha256(path)[:16],
    }
    print("Interpreted request:")
    for k, v in cfg_echo.items():
        print(f"  {k}: {v}")

    df = load_season(a.season)
    hist = df[df["GW"] < a.decision_gw]
    cutoff_time = hist["kickoff_time"].max()
    print(f"[cutoff] latest kickoff in used history: {cutoff_time}")

    if a.baseline:
        config, feats, top = baseline_rank(df, a.decision_gw, a.position, max_value, a.n,
                                           a.lookback, a.min_minutes)
        ranked_by = "recent points / price (baseline)"
    else:
        config, feats, top = shortlist(df, a.decision_gw, a.position, max_value, a.n,
                                       a.lookback, a.min_minutes)
        ranked_by = "transparent attacking score (method)"
    n_pool = config["n_pool"]
    if n_pool == 0:
        sys.exit(f"No eligible players under these constraints (pool = 0). Constraints were NOT relaxed; "
                 f"returning fewer candidates is impossible when none qualify.")

    # --- Annotation for the report: warnings, price approximation, selection context. ---
    top = top.copy()
    top["price_approx"] = top["value_gw"] < a.decision_gw - 1
    top["price_note"] = top["price_approx"].map(
        lambda b: f"price from last completed row (stale approximation: team fixture/blank gap)"
        if b else "price at last completed gameweek")
    if a.baseline:
        metric_col = "baseline_value_per_price"  # recent-window points per GBP 0.1m
        metric_label = "recent pts per GBP 1m x10"
        extra_keep = [metric_col]
    else:
        metric_col = "score"
        metric_label = "score"
        extra_keep = ["score", "xg90_recent_contrib", "xa90_recent_contrib",
                      "xg90_sot_contrib", "xa90_sot_contrib"]
    if "warnings" not in top.columns:
        top["warnings"] = [[] for _ in range(len(top))]  # baseline mode never calls score_pool
    evidence = [
        "; ".join([*w, *(["limited recent evidence"] if m < 300 else [])])
        for w, m in zip(top["warnings"], top["minutes_recent"])
    ]
    top["evidence_flags"] = evidence
    top["selected_context"] = top.apply(
        lambda r: f"{int(r['selected']):,} selections as of GW{int(r['value_gw'])} "
                  f"(absolute count, not an ownership %)", axis=1)

    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    stem = (f"03_{'baseline' if a.baseline else 'shortlist'}_s{a.season}"
            f"_gw{a.decision_gw}_{a.position}_max{max_value}_n{a.n}")
    csv_path = Path("results") / (stem + ".csv")
    md_path = Path("results") / (stem + ".md")
    keep = ["rank", "element", "name", "team", "position", "value", "value_gw", "price_note",
            "selected_context", "minutes_recent", "starts_recent", "gws_recent",
            "xg_recent", "xa_recent", "pts_recent", "xg90_recent", "xa90_recent",
            "minutes_sot", "starts_sot", "xg_sot", "xa_sot", "xg90_sot", "xa90_sot",
            *extra_keep, "evidence_flags"]
    out = top[keep].copy()
    out.to_csv(csv_path, index=False)
    print(f"[rows] picks table: {len(out)} rows (pool {n_pool}) -> saved {csv_path}")

    md = [f"# {stem}", "",
          f"- Generated: {stamp} by `src/03_shortlist.py` ({ranked_by})", f"- Season file: `{path}`",
          f"- sha256 prefix: `{file_sha256(path)[:16]}`",
          f"- Performance cutoff: rows with GW <= {a.decision_gw - 1}; latest kickoff used: {cutoff_time}",
          f"- Interpreted position: {POS_FULL[a.position]}; inclusive price cap "
          f"{fmt_v(max_value)} (value <= {max_value}); N = {a.n}",
          f"- Eligibility floor: minutes over GW{a.decision_gw - a.lookback}-{a.decision_gw - 1} "
          f">= {a.min_minutes} (choice, dev-tested); pool size after hard filters: {n_pool}",
          f"- Weights (judgement choices, not learned): {WEIGHTS}",
          "- Future-fixture context: excluded in historical mode (plan.md revision 5).",
          f"- Run command: `python src/03_shortlist.py --season {a.season} --decision-gw {a.decision_gw}"
          f" --position {a.position} --max-price {a.max_price} --n {a.n}"
          f"{' --baseline' if a.baseline else ''}`", "",
          "| rank | player | club | price | minutes (5GW / season) | xG90 (5GW) | xA90 (5GW) |"
          f" recent pts | selection count (context, not %) | {metric_label} | flags |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in out.iterrows():
        md.append(
            f"| {r['rank']} | {r['name']} | {r['team']} | {fmt_v(r['value'])} "
            f"(GW{r['value_gw']}) | {r['minutes_recent']:.0f} / {r['minutes_sot']:.0f} | "
            f"{r['xg90_recent']:.2f} | {r['xa90_recent']:.2f} | {r['pts_recent']:.0f} | "
            f"{r['selected_context']} | {r[metric_col]:.3f} | {r['evidence_flags'] or '-'} |")
    md += ["", "## Interpretation limits", "",
           "- Independent options, not a legal assembled FPL squad, and not a transfer plan.",
           "- A high per-90 score reflects attacking rate, not high points totals; minutes "
           "reliability is the dominant uncertainty for rotation-risk picks (see flags).",
           "- High xG with low goals in history is treated as a signal to monitor, never as proof "
           "that goals are 'due'.",
           "- No causal claims: this ranks by observed statistics only.",
           "- Future availability (injuries, lineups, postponements) is NOT known in historical mode "
           "and is not reflected in the score.",
           "- Selection counts are absolute FPL counts at the given gameweek, not percentages, and "
           "contribute nothing to the score (plan.md approval: ownership omitted)."]
    md_path.write_text("\n".join(md), encoding="utf-8")
    print(f"[saved] {md_path}")
    print(out[["rank", "name", "team", "value", metric_col]].to_string(index=False))


if __name__ == "__main__":
    main()
