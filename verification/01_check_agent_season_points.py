from pathlib import Path
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = REPO_ROOT / "data" / "raw" / "fpl_25_26_all gw_merged.csv"

END_GW = 19       # Reproduce the demo response; use 38 for the full season
BUDGET = 6.0      # £million per player
MIN_MINUTES = 180 # Across the selected window

raw = pd.read_csv(
    CSV_PATH,
    encoding="utf-8-sig",
    dtype={"element": "string"},
)
print(f"Loaded {len(raw):,} fixture rows")

# Remove only completely identical copies, checking every original column.
df = raw.drop_duplicates().copy()
print(f"Exact-duplicate removal: {len(raw):,} → {len(df):,} rows")

# Conflicting copies of the same player-fixture must be investigated.
if df.duplicated(["element", "fixture"]).any():
    raise ValueError("Conflicting player-fixture records: inspect before continuing.")

for column in ["GW", "fixture", "total_points", "minutes", "value"]:
    df[column] = pd.to_numeric(df[column], errors="raise")

if df[["GW", "fixture", "total_points", "minutes", "value"]].isna().any().any():
    raise ValueError("Missing values in required calculation columns.")

history = df.loc[df["GW"].between(1, END_GW)].copy()
print(f"GW1–{END_GW} filter: {len(df):,} → {len(history):,} rows")

# Sum every distinct fixture, preserving double gameweeks.
totals = history.groupby("element").agg(
    total_points=("total_points", "sum"),
    total_minutes=("minutes", "sum"),
    fixture_rows=("fixture", "size"),
)
print(f"Aggregate: {len(history):,} fixture rows → {len(totals):,} players")

# Take each player's latest available historical price within this window.
last_gw = history.groupby("element")["GW"].transform("max")
latest_rows = history.loc[history["GW"].eq(last_gw)].copy()
print(f"Latest-GW selection: {len(history):,} → {len(latest_rows):,} rows")

if latest_rows.groupby("element")["value"].nunique().gt(1).any():
    raise ValueError("Inconsistent prices within a player's latest gameweek.")

latest = (
    latest_rows.sort_values(["GW", "kickoff_time", "fixture"])
    .drop_duplicates("element", keep="last")
    .set_index("element")
)
print(f"Latest snapshot selection: {len(latest_rows):,} → {len(latest):,} players")

# The CSV stores price in tenths of £1m: value=60 means £6.0m.
latest["price_millions"] = latest["value"] / 10

ranking = totals.join(
    latest[["name", "team", "position", "price_millions", "GW"]],
    validate="one_to_one",
).rename(columns={"GW": "price_gameweek"})
print(f"Join totals and snapshots: {len(totals):,} → {len(ranking):,} players")

eligible = ranking.loc[
    ranking["position"].eq("MID")
    & ranking["price_millions"].le(BUDGET)
    & ranking["total_minutes"].ge(MIN_MINUTES)
].reset_index()
print(f"MID/budget/minutes filter: {len(ranking):,} → {len(eligible):,} players")

eligible = eligible.sort_values(
    ["total_points", "total_minutes", "name", "element"],
    ascending=[False, False, True, True],
)

top5 = eligible.head(5)
print(f"Top-five selection: {len(eligible):,} → {len(top5):,} players")
print(top5.to_string(index=False))