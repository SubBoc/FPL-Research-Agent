# fpl_common.py — shared loader and feature builder for the FPL historical prototype.
# All feature logic lives here so scripts 03/04/05/10 test the same code path.

import hashlib

import pandas as pd

SEASON_FILES = {
    "2025_26": "data/raw/fpl_25_26_all gw_merged.csv",
    "2026_27": "data/raw/fpl_26_27_merged (up to gw 6).csv",
}

# Judgement-based weights (provisional, per plan.md frozen specification).
WEIGHTS = {
    "xg90_recent": 0.35,
    "xa90_recent": 0.25,
    "xg90_sot": 0.20,
    "xa90_sot": 0.20,
}

LOOKBACK = 5          # completed gameweeks used for "recent"
MIN_RECENT_MINUTES = 180  # eligibility floor over the recent window (dev-tested)
N_PICKS = 5
DEFAULT_MAX_VALUE = 60  # inclusive, price in GBP 0.1m units (value <= 60 means " GBP6.0m or less")

STAT_COLS = [
    "expected_goals", "expected_assists", "expected_goal_involvements",
    "expected_goals_conceded", "xP", "goals_scored", "minutes", "starts",
    "total_points", "selected", "value", "saves", "assists", "bonus",
]


def file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def per90(stat: float, minutes: float) -> float:
    """90 * stat / minutes. Returns NaN (missing) when minutes <= 0 — never zero-imputed."""
    if pd.isna(minutes) or minutes <= 0 or pd.isna(stat):
        return float("nan")
    return 90.0 * float(stat) / float(minutes)


def load_season(season: str) -> pd.DataFrame:
    """Load a raw merged season file. Asserts numeric dtypes (Excel-locale guard)."""
    path = SEASON_FILES[season]
    df = pd.read_csv(path)
    for col in STAT_COLS:
        assert pd.api.types.is_numeric_dtype(df[col]), (
            f"{col} is not numeric in {path} — possible Excel locale corruption."
        )
    # Defensive: only fully identical rows may be dropped (mistakes.md Mistake 1);
    # double-gameweek rows differ in `fixture` and must be kept.
    before = len(df)
    df = df.drop_duplicates(keep="first")
    print(f"[load] {path}: {before} rows -> {len(df)} after dropping fully identical rows")
    return df.reset_index(drop=True)


def build_features(df: pd.DataFrame, decision_gw: int, lookback: int = LOOKBACK) -> pd.DataFrame:
    """Per-player features available strictly before decision_gw (rows with GW < decision_gw)."""
    hist = df[df["GW"] < decision_gw].copy()
    print(f"[features] decision GW d={decision_gw}: history rows GW1-{decision_gw - 1}: {len(hist)}")
    high = df[df["GW"] >= decision_gw]
    assert len(high) > 0, f"No data at or after GW {decision_gw} — cannot evaluate outcomes."
    assert len(hist) > 0, f"No completed gameweeks before GW {decision_gw}."

    hist_agg = hist.groupby("element").agg(
        name=("name", "first"),
        team=("team", "first"),
        position=("position", "first"),
        minutes_sot=("minutes", "sum"),
        starts_sot=("starts", "sum"),
        xg_sot=("expected_goals", "sum"),
        xa_sot=("expected_assists", "sum"),
        pts_sot=("total_points", "sum"),
        first_gw=("GW", "min"),
        rows_hist=("GW", "size"),
    )
    assert hist_agg["name"].notna().all()

    win_start = decision_gw - lookback
    recent = hist[hist["GW"] >= win_start]
    print(
        f"[features] recent window GW{win_start}-{decision_gw - 1}: {len(recent)} rows "
        f"(after every filter printed above: full history then window slice)"
    )
    recent_agg = recent.groupby("element").agg(
        minutes_recent=("minutes", "sum"),
        starts_recent=("starts", "sum"),
        xg_recent=("expected_goals", "sum"),
        xa_recent=("expected_assists", "sum"),
        pts_recent=("total_points", "sum"),
        gws_recent=("GW", "nunique"),
    )

    # Price and historical selection count from the latest available row at or before d-1.
    latest = hist.sort_values(["element", "GW"]).groupby("element").tail(1)
    price = latest.set_index("element")[["value", "selected", "GW"]].rename(
        columns={"value": "value", "selected": "selected", "GW": "value_gw"}
    )

    f = hist_agg.join([recent_agg, price], how="left").reset_index()
    f["available_before_d"] = True
    f["minutes_recent"] = f["minutes_recent"].fillna(0)
    f["xg_recent"] = f["xg_recent"].fillna(0.0)
    f["xa_recent"] = f["xa_recent"].fillna(0.0)
    f["pts_recent"] = f["pts_recent"].fillna(0)
    f["starts_recent"] = f["starts_recent"].fillna(0)
    f["gws_recent"] = f["gws_recent"].fillna(0).astype(int)
    f["price_approx"] = f["value_gw"] < decision_gw - 1
    f["xg90_recent"] = f.apply(lambda r: per90(r["xg_recent"], r["minutes_recent"]), axis=1)
    f["xa90_recent"] = f.apply(lambda r: per90(r["xa_recent"], r["minutes_recent"]), axis=1)
    f["xg90_sot"] = f.apply(lambda r: per90(r["xg_sot"], r["minutes_sot"]), axis=1)
    f["xa90_sot"] = f.apply(lambda r: per90(r["xa_sot"], r["minutes_sot"]), axis=1)
    return f


def eligibility_mask(features: pd.DataFrame, position: str, max_value: float,
                     min_recent_minutes: float = MIN_RECENT_MINUTES) -> pd.Series:
    """Hard filters: attacking positions only, inclusive price cap, recent-minutes floor."""
    pos_ok = features["position"] == position
    if position not in ("MID", "FWD"):
        pos_ok = pd.Series(False, index=features.index)
    price_ok = features["value"] <= max_value  # inclusive boundary (u60 = 6.0m)
    mins_ok = features["minutes_recent"] >= min_recent_minutes
    return pos_ok & price_ok & mins_ok


def minmax(series: pd.Series) -> pd.Series:
    """Min-max to [0, 1]; constant series -> all 0 contribution (neutral, deterministic)."""
    s = pd.to_numeric(series, errors="coerce")
    lo, hi = s.min(skipna=True), s.max(skipna=True)
    if pd.isna(lo) or pd.isna(hi) or hi == lo:
        return pd.Series(0.0, index=series.index)
    return (s - lo) / (hi - lo)


def score_pool(pool: pd.DataFrame, weights: dict = WEIGHTS) -> pd.DataFrame:
    """Transparent additive score over per-90 features. Missing values: contribution 0 + warning."""
    out = pool.copy()
    out["warnings"] = [[] for _ in range(len(out))]
    for feat, w in weights.items():
        raw = out[feat]
        norm = minmax(raw)
        miss = raw.isna()
        out[feat + "_norm"] = norm
        out[feat + "_contrib"] = w * norm
        for idx in out.index[miss]:
            out.at[idx, "warnings"].append(f"{feat} missing (zero or unknown minutes)")
    contrib_cols = [c + "_contrib" for c in weights]
    out["score"] = out[contrib_cols].sum(axis=1)
    return out


def shortlist(df: pd.DataFrame, decision_gw: int, position: str, max_value: float = DEFAULT_MAX_VALUE,
              n: int = N_PICKS, lookback: int = LOOKBACK,
              min_recent_minutes: float = MIN_RECENT_MINUTES):
    """Full pipeline: features -> eligibility -> score -> top n. Returns (config, features, picks)."""
    feats = build_features(df, decision_gw, lookback)
    before = len(feats)
    mask = eligibility_mask(feats, position, max_value, min_recent_minutes)
    pool = feats[mask].copy()
    print(
        f"[eligible] pool for {position} <= {max_value:.0f} units with >= {min_recent_minutes} recent minutes: "
        f"{before} -> {len(pool)} ({before - len(pool)} excluded: position/price/minutes floor)"
    )
    if len(pool) == 0:
        return {"n_pool": 0}, feats, pool

    scored = score_pool(pool)
    # Score desc, then more recent minutes, then name — deterministic tie-breaking.
    scored = scored.sort_values(
        ["score", "minutes_recent", "name"], ascending=[False, False, True]
    ).head(n).reset_index(drop=True)
    scored.insert(0, "rank", scored.index + 1)
    config = {
        "season_file": SEASON_FILES.get("2025_26", ""),
        "decision_gw": decision_gw,
        "position": position,
        "max_value": max_value,
        "n": n,
        "lookback": lookback,
        "min_recent_minutes": min_recent_minutes,
        "weights": dict(WEIGHTS),
        "cutoff_gw": decision_gw - 1,
        "n_pool": len(pool),
    }
    return config, feats, scored


def baseline_rank(df: pd.DataFrame, decision_gw: int, position: str, max_value: float = DEFAULT_MAX_VALUE,
                  n: int = N_PICKS, lookback: int = LOOKBACK,
                  min_recent_minutes: float = MIN_RECENT_MINUTES):
    """Baseline: sum(total_points) over the same recent window / price, identical pool and top n."""
    feats = build_features(df, decision_gw, lookback)
    mask = eligibility_mask(feats, position, max_value, min_recent_minutes)
    pool = feats[mask].copy()
    print(f"[baseline] same pool: {len(pool)} players")
    if len(pool) == 0:
        return {}, feats, pool
    pool["baseline_value_per_price"] = pool["pts_recent"] / pool["value"]
    ranked = pool.sort_values(
        ["baseline_value_per_price", "pts_recent", "name"],
        ascending=[False, False, True],
    ).head(n).reset_index(drop=True)
    ranked.insert(0, "rank", ranked.index + 1)
    return {"n_pool": len(pool)}, feats, ranked


def outcome_points(df: pd.DataFrame, decision_gw: int, horizon: int = 5) -> pd.DataFrame:
    """Total fantasy points per player over GWs d..d+horizon-1. Missing rows -> 0 (engines)."""
    lo, hi = decision_gw, decision_gw + horizon - 1
    w = df[(df["GW"] >= lo) & (df["GW"] <= hi)]
    agg = w.groupby("element").agg(
        subsequent_points=("total_points", "sum"),
        subsequent_minutes=("minutes", "sum"),
    )
    print(f"[outcome] outcome window GW{lo}-{hi}: {len(w)} rows, {len(agg)} players with points")
    return agg
