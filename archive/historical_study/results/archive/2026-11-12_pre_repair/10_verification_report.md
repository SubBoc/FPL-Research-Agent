# 10_verification_report.md

Automated verification (stages 1-3). Statuses per plan.md verification scheme.

| id | check | expected | observed | status |
|---|---|---|---|---|
| C1 | raw expected_* and statistics columns numeric in both seasons | all numeric, no coercion losses | dtypes checked on 25/26 and 26/27 | GREEN |
| C2 | element/name 1:1 within each season | (1,1) both seasons | 25/26 (np.int64(1), np.int64(1)), 26/27 (np.int64(1), np.int64(1)) | GREEN |
| C3 | per90: 0 min -> missing; 90*stat/min; NaN stat -> missing | (NaN, 45.0, NaN) | (nan, 45.0, nan) | GREEN |
| C4 | aggregation known-answer: DGW summed, window slice, no future leakage (d=12: GW12 row excluded), price from GW11 | minutes_recent=90 etc. (see expected) | got {'minutes_recent': np.int64(90), 'xg_recent': np.float64(0.2), 'xa_recent': np.float64(0.2), 'pts_recent': np.int64(3), 'minutes_sot': np.int64(270), 'xg_sot': np.float64(0.7), 'xa_sot': np.float64(0.5), 'pts_sot': np.int64(12), 'value_gw': np.int64(11), 'price_approx': np.False_} | GREEN |
| C5 | zero-minute player excluded by minutes floor; per-90 stays missing without any division-by-zero; no silent row drop from the feature table | 0 eligible of 2 synthetic; both rows kept; NaN per-90 | eligible rows: 0; feature table kept both players (2); zero-minute player per-90s are NaN (not 0, no exception) | GREEN |
| C6 | hard constraints: inclusive price boundary (value<=60), inclusive minutes floor, GK/DEF never eligible | all four true | value=60 in: True; value=61 out: True; 179 min out: True; GK rejected: True | GREEN |
| C7 | cutoff enforcement: features at GW13 identical to independent GW<13 aggregation (same-file, different code path) | all elements match | all 755 elements match on minutes/xG window+SOT totals | GREEN |
| C8 | leakage test: future performance rows changed by large factors; pre-decision shortlist byte-identical | identical ranking | original: ['Yéremy Pino Santos', 'Tomáš Souček', 'Marcus Tavernier'] | tampered outcome rows: 20929 -> identical: True | GREEN |
| C9 | independent recomputation of results/01_top10_xg_25_26.csv from raw data (element-keyed aggregation instead of name-keyed) | Haaland first, identical top-10 | top name: Erling Haaland xG 25.50; identical top-10: True | GREEN |
| C10 | 409 legitimate double-gameweek player-GWs preserved; only 20 fully identical rescrape rows deduplicated; dedup does not alter DGW totals | 409 / 20 / 409 | raw: DGW player-GWs 409, identical rows 20; after identical-only dedup: DGW 409 (unchanged) | GREEN |
| C11 | blank/partial gameweek detection recorded in inventory (GW31, GW34) | [31, 34] | GWs with <20 teams having fixtures: [31, 34] | GREEN |
| C12 | impossible constraint (value <= 30 for min price 37) returns empty pool cleanly and identically for method and baseline | both pools empty, no crash | pool sizes method/baseline: 0/0, no exception, no relaxation | GREEN |
| C13 | minmax: constant/single-value feature -> zero contribution (no arbitrary normalisation of a degenerate pool) | all zeros | (0    0.0
1    0.0
2    0.0
dtype: float64, 0    0.0
dtype: float64) | GREEN |
| C14 | historical prices: no feature uses a value row from GW > d-1 (any decision date) | 0 violations each date | d=7: price rows beyond cutoff 0; d=13: price rows beyond cutoff 0; d=19: price rows beyond cutoff 0; d=25: price rows beyond cutoff 0; d=31: price rows beyond cutoff 0 | GREEN |
| D1 | FPL API endpoints reachable; schema validated | deferred to live stage | not run / not available in this stage | UNVERIFIED |
| D2 | stale-snapshot refusal / offline mode | deferred to live stage | not run / not available in this stage | UNVERIFIED |
| D3 | selection-count denominators for true ownership % | omitted by approved scope; counts reported as context only | not run / not available in this stage | UNVERIFIED |
| M1 | user Excel checks: Haaland SUMIF xG=25.5, goals=27, COUNTIF rows=38 (plan.md) | UNVERIFIED until independently checked by the user | not run / not available in this stage | UNVERIFIED |

Notes: RED status must not ship; the live-stage deferred items remain UNVERIFIED until the API stage; manual checks stay UNVERIFIED until independently recomputed by the user in Excel (read-only, never saved).