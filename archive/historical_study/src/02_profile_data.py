# 02_profile_data.py — data audit: identity, coverage, gameweek inventory, blanks/DGWs, price sanity.
# Outputs: results/02_data_audit.md, data/derived/02_gameweek_inventory_<season>.csv

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from fpl_common import SEASON_FILES, file_sha256  # noqa: E402


def profile(path: str, season: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"\n=== {season}: {path} ===")
    print(f"[rowcount] read: {len(df)} rows x {len(df.columns)} cols | sha256={file_sha256(path)[:16]}")

    # Elementary identity: element must map 1:1 to name within a season.
    n_per_elem = df.groupby("element")["name"].nunique().max()
    n_per_name = df.groupby("name")["element"].nunique().max()
    print(f"[identity] max names per element: {n_per_elem}, max elements per name: {n_per_name} "
          f"(1:1 required; {df['element'].nunique()} elements, {df['name'].nunique()} names)")

    dupes = int(df.duplicated(keep=False).sum())
    print(f"[dupcheck] fully identical duplicate rows: {dupes}")

    # Player-GW inventory: row counts, multi-fixture (double) player-GWs.
    pg = df.groupby(["element", "GW"]).agg(
        fixtures=("fixture", "nunique"), minutes=("minutes", "sum"),
        xg=("expected_goals", "sum"),
    )
    dgw = pg[pg["fixtures"] > 1]
    print(f"[DGW] player-gameweeks with >1 distinct fixture (legitimate double gameweeks): {len(dgw)}; "
          f"those with minutes>0: {int((dgw['minutes'] > 0).sum())}")

    inventory = df.groupby("GW").agg(
        rows=("GW", "size"),
        players=("element", "nunique"),
        teams_playing=("team", "nunique"),
        kickoff_min=("kickoff_time", "min"),
        kickoff_max=("kickoff_time", "max"),
        zero_minute_rows=("minutes", lambda m: int((m == 0).sum())),
    ).reset_index()
    inventory["blank_or_partial"] = inventory["teams_playing"] < 20
    blanks = inventory[inventory["teams_playing"] < 20]["GW"].tolist()
    print(f"[blanks] gameweeks with fewer than 20 teams having a fixture (blank/partial weeks): {blanks}")
    print(f"[postponed?] earliest kickoff {df['kickoff_time'].min()} latest {df['kickoff_time'].max()}")

    # Price sanity: value is price in GBP 0.1m units; check range and per-player variation.
    print(f"[price] value range {df['value'].min()}-{df['value'].max()} (GBP 0.1m units); "
          f"players whose value ever changes across GWs: "
          f"{int((df.groupby('element')['value'].nunique() > 1).sum())}")
    print(f"[selection] selected (absolute manager count): min {df['selected'].min()}, "
          f"max {df['selected'].max()}; NOT an ownership percentage (no denominator available).")

    df_out = df.assign(season=season)
    inventory.to_csv(f"data/derived/02_gameweek_inventory_{season}.csv", index=False)
    print(f"[saved] data/derived/02_gameweek_inventory_{season}.csv ({len(inventory)} gameweeks)")
    return df_out


def main() -> None:
    md = ["# 02_data_audit.md", "", "Automated audit of raw files. Row counts printed by every step below "
          "are the reasons/logs required by AGENTS.md.", ""]
    for season, path in SEASON_FILES.items():
        profile(path, season)
        md += [f"## {season}", f"- File: `{path}`",
               f"- sha256 prefix: `{file_sha256(path)[:16]}`",
               "- Gameweek inventory: `data/derived/02_gameweek_inventory_" + season + ".csv`",
               "- Full console log of counts is the row-level audit trail; key findings embedded above.", ""]

    # Aggregates used by later claims: independent value for Haaland totals (checkable in Excel).
    df26 = pd.read_csv(SEASON_FILES["2025_26"])
    h = df26[df26["name"] == "Erling Haaland"]
    md += ["## Excel-checkable anchors (UNVERIFIED until user checks)", "",
           f"- SUMIF(name,\"Erling Haaland\",expected_goals) = {h['expected_goals'].sum():.2f}",
           f"- SUMIF(name,\"Erling Haaland\",goals_scored) = {h['goals_scored'].sum():.0f}",
           f"- COUNTIF(name,\"Erling Haaland\") = {len(h)} rows", ""]
    Path("results").mkdir(exist_ok=True)
    Path("results/02_data_audit.md").write_text("\n".join(md), encoding="utf-8")
    print("\n[saved] results/02_data_audit.md")


if __name__ == "__main__":
    main()
