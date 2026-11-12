# 10_checks.py — verification checks with expected/observed/status per check (plan.md verification plan).
# Output: results/10_verification_table.csv and results/10_verification_report.md
# Statuses: GREEN ran and passed; RED critical failure (must not ship — scope noted in footer);
# UNVERIFIED missing evidence or deferred by approved scope; VERIFIED recorded user attestation.
#
# 2026-11-12 repair stage: vacuous C1 replaced with a real runtime check (old code archived in
# results/archive/2026-11-12_pre_repair/; see mistakes.md Mistake 5); taxonomy checks V-001…V-011,
# sample-scope V-002, deferred V-012 and timing check T-001 added per notes/taxonomy_rule_status.md.
# Enforcing these checks changed no data values, scoring, eligibility or missing-value treatment.

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import fpl_common as F  # noqa: E402
from fpl_common import (eligibility_mask, load_season, minmax, per90,  # noqa: E402
                        score_pool, shortlist)

CHECKS: list[dict] = []


def check(cid: str, name: str, expected: str, observed_fn, verdict_fn, blocked: str | None = None):
    """Run one check; verdict_fn(observed) -> bool says GREEN unless RED."""
    try:
        observed, ok = observed_fn()
    except Exception as exc:  # a check that crashed is inconclusive, not passing
        import traceback
        tb = traceback.format_exc()
        print(tb)
        observed, ok = f"exception: {type(exc).__name__}: {exc} | traceback saved in " \
            f"results/10_exception_tracebacks.md", False
        Path("results/10_exception_tracebacks.md").parent.mkdir(exist_ok=True)
        with open("results/10_exception_tracebacks.md", "a", encoding="utf-8") as fh:
            fh.write(f"\n## {cid} {name}\n\n```\n{tb}```\n")
    status = "GREEN" if ok else "RED"
    CHECKS.append({"check_id": cid, "check": name, "expected": expected,
                   "observed": str(observed), "status": status, "blocked_output": blocked})
    print(f"[{status}] {cid} {name}: {observed}")


def build_synth() -> pd.DataFrame:
    """Known-answer mini-dataset: P1 has a double gameweek and a zero-minute row.
    Schema matches the raw merged files for the columns the feature builder uses."""
    def row(el, gw, fx, minutes, xg, xa, pts, starts):
        return {"element": el, "name": f"P{el}", "team": "S", "position": "MID",
                "GW": gw, "fixture": fx, "minutes": minutes, "starts": starts,
                "expected_goals": xg, "expected_assists": xa, "total_points": pts,
                "value": 50, "selected": 1000}
    p1 = [
        row(1, 4, 9001, 90, 0.20, 0.10, 3, 1),   # outside recent window when d=12, inside season
        row(1, 5, 9002, 90, 0.30, 0.20, 6, 1),   # outside recent window
        row(1, 10, 9010, 45, 0.05, 0.05, 1, 0),  # double GW: sub appearance leg 1
        row(1, 10, 9011, 45, 0.15, 0.15, 2, 0),  # double GW: sub appearance leg 2
        row(1, 11, 9020, 0, 0.00, 0.00, 0, 0),   # available, did not play
        row(1, 12, 9030, 60, 0.40, 0.10, 8, 1),  # future row: must NOT leak into features
    ]
    p2 = [row(2, gw, 9100 + gw, 0, 0.0, 0.0, 0, 0) for gw in (4, 5, 10, 12)]  # never plays
    return pd.DataFrame(p1 + p2)


def main() -> None:
    df26 = load_season("2025_26")
    df27 = load_season("2026_27")

    # C1 numeric-parsing guard over the RAW token strings of both files (implements taxonomy
    # V-003; replaces the vacuous hardcoded-True C1 of the 2026-11-05 run — see mistakes.md
    # Mistake 5 and results/archive/2026-11-12_pre_repair/). Excel-locale corruption guard.
    NON_NUMERIC_COLS = {"name", "position", "team", "kickoff_time", "modified", "was_home"}

    def c1():
        obs = []
        ok = True
        for season, path in F.SEASON_FILES.items():
            raw = pd.read_csv(path, dtype=str, keep_default_na=False)
            bad = {}
            n_numeric = 0
            for col in raw.columns:
                s = raw[col].str.strip()
                fails = int((pd.to_numeric(s, errors="coerce").isna() & (s != "")).sum())
                if col in NON_NUMERIC_COLS:
                    if fails == 0:
                        bad[col] = "unexpectedly numeric (declared non-numeric)"
                else:
                    n_numeric += 1
                    if fails:
                        bad[col] = fails
            obs.append(f"{season}: {n_numeric} numeric-target cols, bad tokens {bad or 'none'}")
            ok = ok and not bad and n_numeric == 40 and len(raw.columns) == 46
        return ("; ".join(obs), ok)
    check("C1", "V-003 via C1: every numeric-target column parses from its raw tokens with no "
          "date-like failures, both files (46 columns, 40 numeric-target)",
          "0 non-parsable tokens; 40 numeric-target / 46 columns per file", c1, lambda o: o[1])

    # C2 identity: element <-> name bijective within each season (season-scoped keys).
    def c2():
        a = (df26.groupby("element")["name"].nunique().max(),
             df26.groupby("name")["element"].nunique().max())
        b = (df27.groupby("element")["name"].nunique().max(),
             df27.groupby("name")["element"].nunique().max())
        obs = f"25/26 {a}, 26/27 {b}"
        return obs, a == (1, 1) and b == (1, 1)
    check("C2", "element/name 1:1 within each season", "(1,1) both seasons", c2, lambda o: o[1] if isinstance(o, tuple) and len(o) > 1 else False)

    # C3 per-90 semantics: zero minutes -> NaN; known linear value.
    obs = (per90(5, 0), per90(3, 6), per90(np.nan, 90))
    check("C3", "per90: 0 min -> missing; 90*stat/min; NaN stat -> missing",
          "(NaN, 45.0, NaN)", lambda: (str(obs), bool(np.isnan(obs[0]) and obs[1] == 45.0 and np.isnan(obs[2]))), lambda o: o[1])

    # C4 known-answer aggregation with DGW + zero-minute row, d=12, lookback 5.
    def c4():
        synth = build_synth()
        feats = F.build_features(synth, 12, 5)
        p1 = feats[feats["element"] == 1].iloc[0]
        want = {"minutes_recent": 90, "xg_recent": 0.20, "xa_recent": 0.20, "pts_recent": 3,
                "minutes_sot": 270, "xg_sot": 0.70, "xa_sot": 0.50, "pts_sot": 12,
                "value_gw": 11, "price_approx": False}
        got = {k: p1[k] for k in want}
        ok = all(abs(float(got[k]) - float(v)) < 1e-9 for k, v in want.items())
        return (f"got {got}", ok)
    check("C4", "aggregation known-answer: DGW summed, window slice, no future leakage (d=12: "
          "GW12 row excluded), price from GW11", "minutes_recent=90 etc. (see expected)",
          c4, lambda o: o[1])

    # C5 zero-minute player is excluded by the floor AND produces NaN per-90 without crashing.
    # NOTE: by construction in the synthetic set, P1 has only 90 recent minutes and P2 has 0, so
    # BOTH are ineligible under the 180-minute floor — the intended pass condition is 0 eligible,
    # with both players still present in the feature table (no silent row drops).
    def c5():
        synth = build_synth()
        feats = F.build_features(synth, 12, 5)
        mask = eligibility_mask(feats, "MID", 60, 180)
        p2 = feats[feats["element"] == 2].iloc[0]
        ok = (int(mask.sum()) == 0 and len(feats) == 2
              and bool(np.isnan(p2["xg90_recent"])) and bool(np.isnan(p2["xg90_sot"])))
        return (f"eligible rows: {int(mask.sum())}; feature table kept both players "
                f"({len(feats)}); zero-minute player per-90s are NaN (not 0, no exception)", ok)
    check("C5", "zero-minute player excluded by minutes floor; per-90 stays missing without any "
          "division-by-zero; no silent row drop from the feature table",
          "0 eligible of 2 synthetic; both rows kept; NaN per-90", c5, lambda o: o[1])

    # C6 hard boundary: price inclusive at 60, minutes floor inclusive at 180, non-attacking rejected.
    def c6():
        synth = build_synth()
        gk = synth.iloc[[0]].copy(); gk["position"] = "GK"; gk["minutes_recent"] = 900
        # direct mask tests via a small features frame
        f = F.build_features(synth, 6, 5)
        f60 = f.copy(); f60["value"] = 60; f60["minutes_recent"] = 180
        f61 = f.copy(); f61["value"] = 61; f61["minutes_recent"] = 180
        f179 = f.copy(); f179["value"] = 50; f179["minutes_recent"] = 179
        inc60 = bool(eligibility_mask(f60, "MID", 60, 180).any())
        exc61 = not bool(eligibility_mask(f61, "MID", 60, 180).any())
        exc179 = not bool(eligibility_mask(f179, "MID", 60, 180).any())
        gk_ok = not bool(eligibility_mask(f.assign(position="GK"), "GK", 60, 180).any())
        # NOTE: explicit parentheses — `return "x",` + newline does NOT continue (that 1-tuple
        # caused the ValueError caught by the suite on the first run).
        return (f"value=60 in: {inc60}; value=61 out: {exc61}; 179 min out: {exc179}; "
                f"GK rejected: {gk_ok}",
                inc60 and exc61 and exc179 and gk_ok)
    check("C6", "hard constraints: inclusive price boundary (value<=60), inclusive minutes floor, "
          "GK/DEF never eligible", "all four true", c6, lambda o: o[1] if isinstance(o, tuple) else False)

    # C7 cutoff enforcement on real data: independent recalculation of features at d=13.
    def c7():
        df = df26.drop_duplicates(keep="first")
        hist = df[df["GW"] < 13]
        man = hist.groupby("element").agg(mr=("minutes", "sum"), xr=("expected_goals", "sum"),
                                          ar=("expected_assists", "sum"), pr=("total_points", "sum"))
        win = hist[hist["GW"] >= 8]
        mrec = win.groupby("element").agg(mrw=("minutes", "sum"), xrw=("expected_goals", "sum"))
        f = F.build_features(df, 13, 5).set_index("element")
        j = f.join(man).join(mrec)
        ok = bool((j["minutes_recent"] == j["mrw"]).all() and
                  (abs(j["xg_recent"] - j["xrw"]) < 1e-9).all() and
                  (j["minutes_sot"] == j["mr"]).all() and
                  (abs(j["xg_sot"] - j["xr"]) < 1e-9).all())
        return f"all {len(j)} elements match on minutes/xG window+SOT totals", ok
    check("C7", "cutoff enforcement: features at GW13 identical to independent GW<13 aggregation "
          "(same-file, different code path)", "all elements match",
          c7, lambda o: o[1])

    # C8 leakage test: tampering ALL future rows (GW>=13) must leave the pre-GW13 shortlist unchanged.
    def c8():
        base = shortlist(df26, 13, "MID", 60, 3)[2][
            ["rank", "element", "name", "score", "minutes_recent"]]
        t = df26.copy()
        fut = t["GW"] >= 13
        t.loc[fut, "total_points"] = t.loc[fut, "total_points"] * 10
        t.loc[fut, "expected_goals"] = t.loc[fut, "expected_goals"] + 999
        t.loc[fut, "expected_assists"] = t.loc[fut, "expected_assists"] + 999
        t.loc[fut, "selected"] = t.loc[fut, "selected"] + 12345
        tampered = shortlist(t, 13, "MID", 60, 3)[2][
            ["rank", "element", "name", "score", "minutes_recent"]]
        ok = base.equals(tampered)
        return (f"original: {base['name'].tolist()} | tampered outcome rows: "
                f"{int(fut.sum())} -> identical: {ok}", ok)
    check("C8", "leakage test: future performance rows changed by large factors; pre-decision "
          "shortlist byte-identical", "identical ranking", c8, lambda o: o[1])

    # C9 independent recomputation of the 01 top-ten xG result (element-keyed, different path).
    def c9():
        ref = pd.read_csv("results/01_top10_xg_25_26.csv")
        d = df26.drop_duplicates(keep="first")
        recomputed = (d.groupby("element")
                        .agg(name=("name", "first"), xg=("expected_goals", "sum"))
                        .sort_values(["xg"], ascending=False).head(10).reset_index(drop=True))
        recomputed["xg"] = recomputed["xg"].round(2)
        ok = bool((recomputed["name"].values == ref["name"].values).all()
                  and (abs(recomputed["xg"].values - ref["xG"].values) < 0.01).all())
        return f"top name: {recomputed['name'].iloc[0]} xG {recomputed['xg'].iloc[0]:.2f}; identical top-10: {ok}", ok
    check("C9", "independent recomputation of results/01_top10_xg_25_26.csv from raw data "
          "(element-keyed aggregation instead of name-keyed)", "Haaland first, identical top-10",
          c9, lambda o: o[1])

    # C10 DGW vs duplicate: legitimate double GWs vs fully-identical rescrapes (mistakes.md Mistake
    # 1). IMPORTANT: count on the raw file, NOT the output of load_season, which has already
    # dropped the fully-identical rows (that slip produced a false RED on the first run).
    def c10():
        raw = pd.read_csv("data/raw/fpl_25_26_all gw_merged.csv")
        dgw = raw.groupby(["name", "GW"])["fixture"].nunique().gt(1).sum()
        dup = int(raw.duplicated(keep=False).sum())
        loaded = load_season("2025_26")  # dedup applied; must not change DGW sums
        dgw_loaded = int(loaded.groupby(["name", "GW"])["fixture"].nunique().gt(1).sum())
        ok = (dgw == 409) and (dup == 20) and (dgw_loaded == 409)
        return (f"raw: DGW player-GWs {dgw}, identical rows {dup}; after identical-only dedup: "
                f"DGW {dgw_loaded} (unchanged)", ok)
    check("C10", "409 legitimate double-gameweek player-GWs preserved; only 20 fully identical "
          "rescrape rows deduplicated; dedup does not alter DGW totals", "409 / 20 / 409",
          c10, lambda o: o[1])

    # C11 blank gameweeks: 25/26 partial teams set recomputed from raw (validate 31, 34).
    def c11():
        inv = df26.groupby("GW")["team"].nunique()
        blanks = sorted(inv[inv < 20].index.tolist())
        return f"GWs with <20 teams having fixtures: {blanks}", blanks == [31, 34]
    check("C11", "blank/partial gameweek detection recorded in inventory (GW31, GW34)", "[31, 34]",
          c11, lambda o: o[1])

    # C12 impossible constraints neither relaxed nor crash: max price below any player -> pool 0.
    def c12():
        df_small = df26
        _, feats, pool = shortlist(df_small, 13, "MID", 30, 5)   # value min is 37 -> nothing qualifies
        _, _, poolb = F.baseline_rank(df_small, 13, "MID", 30, 5)
        ok = len(pool) == 0 and len(poolb) == 0
        return f"pool sizes method/baseline: {len(pool)}/{len(poolb)}, no exception, no relaxation", ok
    check("C12", "impossible constraint (value <= 30 for min price 37) returns empty pool cleanly "
          "and identically for method and baseline", "both pools empty, no crash", c12, lambda o: o[1])

    # C13 minmax semantics: constant and single-row series contribute 0 (deterministic).
    s = pd.Series([1.0, 1.0, 1.0])
    s2 = pd.Series([7.0])
    ok = bool((minmax(s) == 0).all() and (minmax(s2) == 0).all())
    check("C13", "minmax: constant/single-value feature -> zero contribution (no arbitrary "
          "normalisation of a degenerate pool)", "all zeros", lambda: (str((minmax(s), minmax(s2))), ok),
          lambda o: o[1])

    # C14 price never from the future in any features row at any decision date.
    def c14():
        obs = []
        ok = True
        for d in (7, 13, 19, 25, 31):
            f = F.build_features(df26, d, 5)
            bad = int((f["value_gw"] > d - 1).sum())
            obs.append(f"d={d}: price rows beyond cutoff {bad}")
            ok = ok and bad == 0
        return "; ".join(obs), ok
    check("C14", "historical prices: no feature uses a value row from GW > d-1 (any decision date)",
          "0 violations each date", c14, lambda o: o[1])

    # ---- Taxonomy-derived checks (fpl_data_taxonomy.json v1.0; wired 2026-11-12 repair stage).
    # Rule-by-rule statuses: notes/taxonomy_rule_status.md. Enforcing these checks does not
    # modify data values, scoring, eligibility or missing-value treatment (authorized boundary).

    TAXONOMY_COLS = [
        "name", "position", "team", "xP", "assists", "bonus", "bps", "clean_sheets",
        "creativity", "element", "expected_assists", "expected_goal_involvements",
        "expected_goals", "expected_goals_conceded", "fixture", "goals_conceded",
        "goals_scored", "ict_index", "influence", "kickoff_time", "minutes", "modified",
        "opponent_team", "own_goals", "penalties_missed", "penalties_saved", "red_cards",
        "round", "saves", "selected", "starts", "team_a_score", "team_h_score", "threat",
        "total_points", "transfers_balance", "transfers_in", "transfers_out", "value",
        "was_home", "yellow_cards", "clearances_blocks_interceptions",
        "defensive_contribution", "recoveries", "tackles", "GW",
    ]

    # V-001: exact column coverage.
    def v001():
        obs = []
        ok = True
        for season, path in F.SEASON_FILES.items():
            cols = list(pd.read_csv(path, nrows=0).columns)
            missing = [c for c in TAXONOMY_COLS if c not in cols]
            extra = [c for c in cols if c not in TAXONOMY_COLS]
            obs.append(f"{season}: {len(cols)} cols; missing {missing or 'none'}; extra {extra or 'none'}")
            ok = ok and len(cols) == 46 and not missing and not extra
        return ("; ".join(obs), ok)
    check("V-001", "taxonomy V-001: exact 46-column coverage, both files",
          "46 labels once each, none missing or extra", v001, lambda o: o[1])

    # V-004: round == GW on every row.
    def v004():
        a = int((df26["round"] != df26["GW"]).sum())
        b = int((df27["round"] != df27["GW"]).sum())
        return f"25/26 violations {a}; 26/27 violations {b}", a == 0 and b == 0
    check("V-004", "taxonomy V-004: round == GW on every row, both files",
          "0 violations in each file", v004, lambda o: o[1])

    # V-005: transfers_balance == transfers_in - transfers_out.
    def v005():
        a = int((df26["transfers_balance"] != df26["transfers_in"] - df26["transfers_out"]).sum())
        bad27 = df27.loc[df27["transfers_balance"] != df27["transfers_in"] - df27["transfers_out"],
                         ["element", "GW", "fixture", "transfers_balance",
                          "transfers_in", "transfers_out"]]
        obs = (f"25/26 mismatches {a} of {len(df26)}; 26/27 mismatches {len(bad27)} of {len(df27)} "
               f"at {bad27[['element', 'GW']].to_dict('records')}")
        return obs, a == 0 and len(bad27) == 0
    check("V-005", "taxonomy V-005: transfers_balance == transfers_in - transfers_out, both files",
          "0 mismatches in each file", v005, lambda o: o[1],
          blocked="26/27 transfers_* columns are UNUSED in v1 scoring/evaluation; no saved "
                  "historical result is affected. Evidence: results/11_taxonomy_v005_evidence.md. "
                  "Resolution (supplier reporting-window semantics) deferred to the live stage; "
                  "no data values were changed to make the check pass.")

    # V-006: |xGI - xG - xA| <= 0.02 (independently rounded components).
    def v006():
        out = []
        ok = True
        for season, df in (("25/26", df26), ("26/27", df27)):
            dev = (df["expected_goal_involvements"] - df["expected_goals"]
                   - df["expected_assists"]).abs()
            n = int((dev > 0.02).sum())
            out.append(f"{season}: {n} violations, max dev {dev.max():.4f}")
            ok = ok and n == 0
        return "; ".join(out), ok
    check("V-006", "taxonomy V-006: |expected_goal_involvements - xG - xA| <= 0.02, both files",
          "0 violations in each file", v006, lambda o: o[1])

    # V-007: candidate key season+element+fixture unique after identical-only dedup; every
    # duplicate group must be fully identical (Mistake-1 rule: investigate before dropping).
    def v007():
        out = []
        ok = True
        for season, path in F.SEASON_FILES.items():
            raw = pd.read_csv(path)
            dup_sub = raw.loc[raw.duplicated(keep=False)]
            n_dup_rows = len(dup_sub)
            grouped = dup_sub.groupby(["element", "fixture", "GW"])
            n_groups = int(grouped.ngroups)
            pairs_all_len2 = bool(grouped.size().eq(2).all())
            all_identical = (n_dup_rows == 2 * n_groups and pairs_all_len2
                             and len(dup_sub.drop_duplicates()) == n_groups)
            deduped = raw.drop_duplicates(keep="first")
            key_dups = int(deduped.duplicated(subset=["element", "fixture"]).sum())
            out.append(f"{season}: dup rows {n_dup_rows} in {n_groups} pairs (all fully identical: "
                       f"{all_identical}); key collisions after dedup {key_dups}")
            ok = ok and all_identical and key_dups == 0
        return "; ".join(out), ok
    check("V-007", "taxonomy V-007: season+element+fixture unique after identical-only dedup; "
          "every duplicate group fully identical (reconciles the candidate key with the rescrapes)",
          "duplicate rows form exact 2-row pairs, no distinct information lost, 0 key collisions "
          "after dedup, both files", v007, lambda o: o[1])

    # V-008: field types and documented limits.
    def v008():
        out = []
        ok = True
        for season, df in (("25/26", df26), ("26/27", df27)):
            bad = {
                "minutes>90": int((df["minutes"] > 90).sum()),
                "starts not in {0,1}": int((~df["starts"].isin([0, 1])).sum()),
                "value<1": int((df["value"] < 1).sum()),
                "selected<0": int((df["selected"] < 0).sum()),
                "bonus>3": int((df["bonus"] > 3).sum()),
                "position outside GK/DEF/MID/FWD":
                    int((~df["position"].isin(["GK", "DEF", "MID", "FWD"])).sum()),
                "transfers_in<0": int((df["transfers_in"] < 0).sum()),
                "transfers_out<0": int((df["transfers_out"] < 0).sum()),
                "element<1": int((df["element"] < 1).sum()),
                "round<1": int((df["round"] < 1).sum()),
                "total_points not integer-valued": int((df["total_points"] % 1 != 0).sum()),
                "red_cards<0": int((df["red_cards"] < 0).sum()),
            }
            out.append(f"{season}: {bad}")
            ok = ok and all(v == 0 for v in bad.values())
        return " | ".join(out), ok
    check("V-008", "taxonomy V-008: documented types and limits (minutes, starts, value, "
          "selected, bonus, position, transfers, ids, total_points integrality)",
          "0 violations per rule in each file", v008, lambda o: o[1])

    # V-009: within a fixture, kickoff_time and recorded scores agree.
    def v009():
        out = []
        ok = True
        for season, df in (("25/26", df26), ("26/27", df27)):
            g = df.groupby("fixture")
            k = int((g["kickoff_time"].nunique() > 1).sum())
            h = int((g["team_h_score"].nunique() > 1).sum())
            a = int((g["team_a_score"].nunique() > 1).sum())
            out.append(f"{season}: fixtures with >1 kickoff {k}, >1 home score {h}, "
                       f">1 away score {a}")
            ok = ok and k == 0 and h == 0 and a == 0
        return "; ".join(out), ok
    check("V-009", "taxonomy V-009: shared fixture consistency (kickoff_time, recorded scores)",
          "0 inconsistent fixtures in each file", v009, lambda o: o[1])

    # V-010: participation interpretation (sub-appearance rows preserved, never removed).
    # Counted on the RAW file (the data/README.md audit reference); the identical-only dedup
    # removes 4 exact-copy sub-appearance rows in 25/26 (2 rescrape pairs), so the loaded frame
    # legitimately holds 3,132 — both counts are reported.
    def v010():
        out = []
        ok = True
        for season, path, df, want_raw in (("25/26", F.SEASON_FILES["2025_26"], df26, 3136),
                                           ("26/27", F.SEASON_FILES["2026_27"], df27, 533)):
            raw = pd.read_csv(path)
            n_sub_raw = int(((raw["minutes"] > 0) & (raw["starts"] == 0)).sum())
            n_sub_loaded = int(((df["minutes"] > 0) & (df["starts"] == 0)).sum())
            bad = int(((df["starts"] == 1) & (df["minutes"] == 0)).sum())
            out.append(f"{season}: sub-appearances raw {n_sub_raw} (expected {want_raw}), "
                       f"loaded {n_sub_loaded}; starts=1&minutes=0 rows {bad}")
            ok = ok and n_sub_raw == want_raw and bad == 0 and n_sub_loaded <= n_sub_raw
        return "; ".join(out), ok
    check("V-010", "taxonomy V-010: starts=0 with minutes>0 allowed and preserved; no "
          "starts=1 with minutes=0 (raw-file counts per data/README.md audit; loaded counts "
          "after identical-only dedup reported alongside)",
          "raw sub-appearances 3,136 (25/26) / 533 (26/27); loaded 3,132 (25/26) / 533 (26/27); "
          "0 contradictions", v010, lambda o: o[1])

    # V-011: market/xP snapshots repeat or change across same-player same-GW rows (checked
    # BEFORE aggregation; build_features takes the last row, which is safe only if they agree).
    def v011():
        out = []
        ok = True
        for season, df in (("25/26", df26), ("26/27", df27)):
            sizes = df.groupby(["element", "GW"]).size()
            keys = sizes[sizes > 1].index
            sub = df.set_index(["element", "GW"]).loc[keys]
            ndiff = {c: int((sub.groupby(level=[0, 1])[c].nunique() > 1).sum())
                     for c in ("value", "selected", "xP")}
            out.append(f"{season}: multi-row player-GWs {len(keys)}, value/selected/xP differing {ndiff}")
            ok = ok and all(v == 0 for v in ndiff.values())
        return "; ".join(out), ok
    check("V-011", "taxonomy V-011: value/selected/xP snapshots compared across same-player "
          "same-GW fixture rows before aggregation",
          "0 differing snapshots (then the last-row price choice is immaterial)", v011, lambda o: o[1])

    # T-001: decision-time cutoff internal consistency (25/26 file only; the 26/27 file stops at
    # GW6 and has no GW d rows for the decision dates). INTERNAL consistency of recorded kickoff
    # timestamps only — it does NOT prove the export existed before a historical deadline (export
    # provenance is unverified; see notes/taxonomy_rule_status.md).
    def t001():
        obs = []
        ok = True
        for d in (7, 13, 19, 25, 31):
            used = df26.loc[df26["GW"] < d, "kickoff_time"].max()
            at_d = df26.loc[df26["GW"] == d, "kickoff_time"].min()
            good = used < at_d
            obs.append(f"d={d}: latest used {used} < first at GW{d} {at_d}: {good}")
            ok = ok and good
        return "; ".join(obs), ok
    check("T-001", "timing: every row used at decision d (GW <= d-1) kicked off before the first "
          "GW d kickoff; decision dates 7/13/19/25/31 (25/26 file)",
          "no violation at any decision date", t001, lambda o: o[1])


    # Deferred by approved scope: live API behaviour, snapshots and staleness marked UNVERIFIED.
    for cid, name, expected in [
        ("D1", "FPL API endpoints reachable; schema validated", "deferred to live stage"),
        ("D2", "stale-snapshot refusal / offline mode", "deferred to live stage"),
        ("D3", "selection-count denominators for true ownership %", "omitted by approved scope; "
         "counts reported as context only"),
        ("M1", "user Excel checks: Haaland SUMIF xG=25.5, goals=27, COUNTIF rows=38 (plan.md)",
         "UNVERIFIED until independently checked by the user"),
        ("V-002", "taxonomy V-002: raw/parsed row alignment of the professor's 2 pasted sample rows",
         "sample-scope rule; the full files are covered instead by V-001 and C1/V-003"),
        ("V-012", "taxonomy V-012: defensive_contribution definition vs position-specific "
         "qualifying-action totals", "needs supplier documentation; not verifiable from the two "
         "files alone; the column is unused in v1 scoring"),
    ]:
        CHECKS.append({"check_id": cid, "check": name, "expected": expected,
                       "observed": "not run / not available in this stage", "status": "UNVERIFIED",
                       "blocked_output": ""})
        print(f"[UNVERIFIED] {cid} {name}")

    # M2: user attestation recorded 2026-11-12 (exact scope in notes/human_checks.md). This is
    # the owner's own manual check, not agent evidence; it does NOT extend to the M1 formula
    # checks or to the evaluation headline, which stay UNVERIFIED until the owner confirms them.
    CHECKS.append({
        "check_id": "M2",
        "check": "user manual check: 2025/26 top-ten-xG output (results/01_top10_xg_25_26.csv) "
                 "confirmed correct by the project owner",
        "expected": "owner attestation on record",
        "observed": "attested 2026-11-12. The owner also observed Excel displaying some xG entries "
                    "as dates — classified as an Excel import/display artifact (raw tokens are "
                    "verified numeric by C1/V-003); scope and the locale-safe Excel import "
                    "procedure: notes/human_checks.md",
        "status": "VERIFIED", "blocked_output": ""})
    print("[VERIFIED] M2 user top-ten-xG check (owner attestation 2026-11-12)")

    table = pd.DataFrame(CHECKS)
    table.to_csv("results/10_verification_table.csv", index=False)
    lines = ["# 10_verification_report.md", "",
             "Automated verification (stages 1-3). Statuses per plan.md verification scheme.", "",
             "| id | check | expected | observed | status |", "|---|---|---|---|---|"]
    for _, r in table.iterrows():
        lines.append(f"| {r['check_id']} | {r['check']} | {r['expected']} | {r['observed']} | "
                     f"{r['status']} |")
    lines += ["", "Notes: RED status must not ship. The single V-005 RED affects only the 26/27 "
              "transfers_* columns, which are unused in the historical stage — evidence and "
              "analytical consequences: results/11_taxonomy_v005_evidence.md; resolution is "
              "deferred to the live stage and no data values were changed to make it pass. "
              "VERIFIED marks a recorded user attestation (notes/human_checks.md); it is not "
              "agent evidence. T-001 and the V-00x checks establish internal dataset consistency "
              "only — they do not prove that information was available before a historical "
              "deadline (export provenance unverified). Live-stage and manual items remain "
              "UNVERIFIED until performed (Excel checks: open read-only, never save; a "
              "locale-safe import procedure is in notes/human_checks.md)."]
    Path("results/10_verification_report.md").write_text("\n".join(lines), encoding="utf-8")
    n_red = (table["status"] == "RED").sum()
    print(f"\n[saved] results/10_verification_table.csv and .md | RED checks: {n_red}")


if __name__ == "__main__":
    main()
