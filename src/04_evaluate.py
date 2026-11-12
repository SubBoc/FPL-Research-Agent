# 04_evaluate.py — compute subsequent 5-GW fantasy points for a saved shortlist CSV.
# Example: python src/04_evaluate.py --shortlist results/03_shortlist_s2025_26_gw13_MID_max60_n5.csv

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from fpl_common import SEASON_FILES, load_season, outcome_points  # noqa: E402

SEASONS = {"2025_26": "data/raw/fpl_25_26_all gw_merged.csv",
           "2026_27": "data/raw/fpl_26_27_merged (up to gw 6).csv"}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--shortlist", required=True, help="a results/03_*.csv file with element + value + name")
    p.add_argument("--season", choices=SEASONS, default=None)
    a = p.parse_args()

    sl = pd.read_csv(a.shortlist)
    assert "element" in sl.columns and "name" in sl.columns, "shortlist CSV lacks identity columns"
    season = a.season or next(
        (s for s, path in SEASONS.items() if s in Path(a.shortlist).stem), "2025_26")
    df = load_season(season)
    gw = int(Path(a.shortlist).stem.split("_gw")[1].split("_")[0])
    print(f"[config] decision GW {gw}, horizon 5, outcome window GW{gw}-{gw + 4}, season {season}")

    out = outcome_points(df, gw, 5)
    ev = sl.merge(out, on="element", how="left")
    n_missing = int(len(ev) - ev["subsequent_points"].notna().sum())
    print(f"[merge] shortlist {len(sl)} rows; matched {int(ev['subsequent_points'].notna().sum())}; "
          f"rows without outcome (no rows in window at all) -> treated as 0 points and flagged: {n_missing}")
    ev["subsequent_points"] = ev["subsequent_points"].fillna(0)
    ev["subsequent_minutes"] = ev["subsequent_minutes"].fillna(0)
    ev["points_per_1m"] = ev["subsequent_points"] / (ev["value"] / 10)  # value in GBP 0.1m units
    ev["missing_outcome_rows"] = False
    ev.at[:, "missing_outcome_rows"] = ev["subsequent_minutes"] == 0

    stem = Path(a.shortlist).stem.replace("03_", "04_eval_")
    path = Path("results") / (stem + ".csv")
    keep = ["rank", "element", "name", "team", "position", "value", "score",
            "subsequent_points", "subsequent_minutes", "points_per_1m", "missing_outcome_rows"]
    ev[keep].to_csv(path, index=False)
    print(f"[saved] {path} ({len(ev)} rows)")
    print(ev[["name", "subsequent_points", "points_per_1m"]].to_string(index=False))
    print(f"[summary] mean subsequent points: {ev['subsequent_points'].mean():.2f} | "
          f"mean points per GBP 1m: {ev['points_per_1m'].mean():.2f}")


if __name__ == "__main__":
    main()
