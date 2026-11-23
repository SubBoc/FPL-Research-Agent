# 01_top10_xg.py — Top 10 players of the 2025/26 season by total expected goals (xG).
# Reads data/raw (never modified), writes data/derived and results/.

import pandas as pd

RAW = "data/raw/fpl_25_26_all gw_merged.csv"
DERIVED = "data/derived/top10_xg_25_26.csv"
RESULTS = "results/01_top10_xg_25_26.csv"

df = pd.read_csv(RAW)

# Guard against Excel date-corruption of decimal values (e.g. "0.21" -> "Feb 21"
# when a CSV is opened and re-saved in non-US locales): the column must be numeric.
for col in ["expected_goals", "expected_assists", "expected_goal_involvements",
            "expected_goals_conceded", "xP"]:
    assert pd.api.types.is_numeric_dtype(df[col]), (
        f"{col} is not numeric — possible Excel locale corruption. Do not open "
        f"data/raw files in Excel; re-download the original."
    )
print("Numeric-dtype check passed for all expected_* and xP columns.")

n_rows_before = len(df)
print(f"Rows read: {n_rows_before} (one row per player per gameweek)")

# A player can appear twice in one gameweek because of FPL double gameweeks
# (two distinct fixtures), so dropping by (name, GW) would DELETE real xG.
# Only fully identical rows (same fixture, same stats = rescrapes) are true dupes.
dupes = df.duplicated(keep=False).sum()
print(f"Fully identical duplicate rows found: {dupes}")
if dupes:
    df = df.drop_duplicates(keep="first")
    print(f"Rows after dropping fully identical rows: {len(df)} (reason: rescraped rows, keep='first')")
else:
    print("No deduplication needed.")

tot = (
    df.groupby(["name", "team", "position"], as_index=False)
    .agg(
        xG=("expected_goals", "sum"),
        goals=("goals_scored", "sum"),
        minutes=("minutes", "sum"),
        xA=("expected_assists", "sum"),
        xGI=("expected_goal_involvements", "sum"),
        gw_played=("GW", "nunique"),
    )
)

print(f"Rows after groupby (players): {len(tot)} (reason: season totals per player)")

tot["xG"], tot["xA"], tot["xGI"] = (
    tot["xG"].round(2),
    tot["xA"].round(2),
    tot["xGI"].round(2),
)

top10 = tot.sort_values(["xG", "goals"], ascending=False).head(10).reset_index(drop=True)
top10.insert(0, "rank", top10.index + 1)

print(f"Rows in output: {len(top10)} (top 10 by xG)")
print(top10.to_string(index=False))

# Latest gameweek covered, so the total is read in context.
print(f"\nGameweeks covered: GW1-{df['GW'].max()}")

top10.to_csv(DERIVED, index=False)
top10.to_csv(RESULTS, index=False)
print(f"\nSaved: {DERIVED} and {RESULTS}")
