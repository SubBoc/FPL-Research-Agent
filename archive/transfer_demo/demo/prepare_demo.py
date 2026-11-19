"""Prepare a historical demo's inputs; --check verifies without writing files.

Uses only the Python standard library. Never runs the historical pipeline and
never writes raw files or historical result files. This is not a points engine.
"""

import argparse
import csv
import hashlib
import io
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCENARIO = Path(__file__).with_name("scenario.json")
POSITIONS = {"GK": 2, "DEF": 5, "MID": 5, "FWD": 3}
PLAYER_FIELDS = ["season", "element", "name", "position", "team", "price_millions",
                 "price_gameweek", "price_is_stale", "recent_minutes", "low_evidence"]
FIXTURE_FIELDS = ["season", "GW", "fixture", "kickoff_time", "home_team", "away_team"]
SQUAD_FIELDS = ["element", "name", "position", "team", "selling_price_millions"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def csv_bytes(fields, rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def repository_path(relative):
    path = (ROOT / relative).resolve()
    require(path.is_relative_to(ROOT), f"Path escapes repository: {relative}")
    return path


def money(value):
    parsed = Decimal(str(value))
    require(parsed.is_finite() and parsed >= 0, f"Invalid money value: {value}")
    require(parsed * 10 == (parsed * 10).to_integral_value(),
            f"Money must use tenths of a million: {value}")
    return parsed


def build(config):
    # Read the semantic dictionary before loading FPL data.
    taxonomy = json.loads((ROOT / "fpl_data_taxonomy.json").read_text(encoding="utf-8"))
    season_sources = {
        "2025_26": "data/raw/fpl_25_26_all gw_merged.csv",
        "2026_27": "data/raw/fpl_26_27_merged (up to gw 6).csv",
    }
    require(season_sources.get(config["season"]) == config["source_csv"],
            "Season label does not match the documented source file")
    require(isinstance(config["recent_gameweeks"], int) and config["recent_gameweeks"] > 0,
            "Invalid recent window")
    require(isinstance(config["minimum_recent_minutes"], int) and config["minimum_recent_minutes"] >= 0,
            "Invalid recent-minutes floor")
    source = repository_path(config["source_csv"])
    require(digest(source) == config["expected_source_sha256"], "Source hash changed")
    raw = read_csv(source)
    require(raw and list(raw[0]) == taxonomy["original_column_order"], "Unexpected CSV schema")
    print(f"[load] {len(raw)} raw player-fixture rows")
    keys = list(raw[0])
    unique, seen = [], set()
    for row in raw:
        token = tuple(row[field] for field in keys)
        if token not in seen:
            unique.append(row)
            seen.add(token)
    print(f"[dedup] {len(raw)} -> {len(unique)}; fully identical copies only")
    fixture_keys = [(r["element"], r["fixture"]) for r in unique]
    require(len(set(fixture_keys)) == len(fixture_keys), "Non-identical player-fixture collision")
    decision, horizon = config["decision_gameweek"], config["horizon_gameweeks"]
    require(isinstance(decision, int) and decision > config["recent_gameweeks"], "Invalid cutoff")
    require(isinstance(horizon, int) and horizon > 0 and decision + horizon - 1 <= 38,
            "Invalid horizon")
    require(all(r["round"] == r["GW"] for r in unique), "round/GW disagreement")
    history = [r for r in unique if int(r["GW"]) < decision]
    print(f"[filter] {len(unique)} -> {len(history)} history rows with GW < {decision}")
    require(history, "Empty history")
    recent = [r for r in history if int(r["GW"]) >= decision - config["recent_gameweeks"]]
    print(f"[filter] {len(history)} -> {len(recent)} recent-window rows")
    minutes = defaultdict(int)
    for row in recent:
        minutes[row["element"]] += int(row["minutes"])
    grouped = defaultdict(list)
    for row in history:
        grouped[row["element"]].append(row)
    players = []
    for element, rows in sorted(grouped.items(), key=lambda item: int(item[0])):
        latest_gw = max(int(r["GW"]) for r in rows)
        latest = [r for r in rows if int(r["GW"]) == latest_gw]
        require(len({r["value"] for r in latest}) == 1,
                f"Inconsistent price snapshots for {element}")
        row = latest[0]
        require(row["position"] in POSITIONS, "Invalid position")
        require(Decimal(row["value"]) > 0, "Nonpositive price")
        players.append(dict(zip(PLAYER_FIELDS, [config["season"], element, row["name"],
            row["position"], row["team"], f'{Decimal(row["value"]) / 10:.1f}',
            str(latest_gw), str(latest_gw < decision - 1).lower(),
            str(minutes[element]), str(minutes[element] < config["minimum_recent_minutes"]).lower()])))
    print(f"[aggregate] {len(history)} -> {len(players)} season-scoped catalogue players")
    future = [r for r in unique if decision <= int(r["GW"]) < decision + horizon]
    print(f"[filter] {len(unique)} -> {len(future)} rows for calendar extraction only")
    matches = defaultdict(list)
    for row in future:
        matches[row["fixture"]].append(row)
    fixtures = []
    for fixture, rows in matches.items():
        require(len({(r["GW"], r["kickoff_time"]) for r in rows}) == 1,
                f"Inconsistent fixture context: {fixture}")
        require(all(r["was_home"] in ("True", "False") for r in rows), "Invalid home flag")
        home = {r["team"] for r in rows if r["was_home"] == "True"}
        away = {r["team"] for r in rows if r["was_home"] == "False"}
        require(len(home) == len(away) == 1 and home != away, f"Invalid teams: {fixture}")
        first = rows[0]
        fixtures.append(dict(zip(FIXTURE_FIELDS, [config["season"], first["GW"], fixture,
            first["kickoff_time"], next(iter(home)), next(iter(away))])))
    fixtures.sort(key=lambda row: (int(row["GW"]), row["kickoff_time"], int(row["fixture"])))
    print(f"[project/aggregate] {len(future)} -> {len(fixtures)} fixture-calendar rows; no outcomes")
    require(fixtures, "Empty fixture calendar")
    latest_history = max(datetime.fromisoformat(r["kickoff_time"].replace("Z", "+00:00")) for r in history)
    earliest_future = min(datetime.fromisoformat(r["kickoff_time"].replace("Z", "+00:00")) for r in fixtures)
    require(latest_history < earliest_future, "Internal kickoff ordering fails")
    files = {"history.csv": csv_bytes(keys, history), "players.csv": csv_bytes(PLAYER_FIELDS, players),
             "fixtures.csv": csv_bytes(FIXTURE_FIELDS, fixtures)}
    counts = {"raw_rows": len(raw), "deduplicated_rows": len(unique), "history_rows": len(history),
              "recent_history_rows": len(recent), "catalogue_players": len(players),
              "horizon_fixtures": len(fixtures)}
    return source, players, files, counts


def example_squad(players, config):
    picked, clubs, spent = [], Counter(), Decimal("0")
    budget = money(config["example_squad_budget_millions"]) - money(config["bank_millions"])
    targets = {"GK": Decimal("4.5"), "DEF": Decimal("5.0"),
               "MID": Decimal("6.5"), "FWD": Decimal("7.0")}
    for position, number in POSITIONS.items():
        pool = [p for p in players if p["position"] == position and p["low_evidence"] == "false"]
        print(f"[filter] {len(players)} -> {len(pool)} regular-minute {position} example candidates")
        pool.sort(key=lambda p: (abs(money(p["price_millions"]) - targets[position]),
                                 -int(p["recent_minutes"]), int(p["element"])))
        before = len(picked)
        for player in pool:
            price = money(player["price_millions"])
            if clubs[player["team"]] >= 3 or spent + price > budget:
                continue
            picked.append({field: player[field] for field in SQUAD_FIELDS[:-1]} |
                          {"selling_price_millions": player["price_millions"]})
            spent += price
            clubs[player["team"]] += 1
            if len(picked) - before == number:
                break
        require(len(picked) - before == number, f"Cannot build example {position} group")
        print(f"[select] {len(pool)} -> {number} {position} example slots; club/budget checks")
    return csv_bytes(SQUAD_FIELDS, picked)


def validate_squad(path, players, config):
    squad = read_csv(path)
    catalogue = {p["element"]: p for p in players}
    require(squad and list(squad[0]) == SQUAD_FIELDS, "Unexpected squad CSV columns")
    require(len({p["element"] for p in squad}) == len(squad), "Duplicate squad player")
    require(Counter(p["position"] for p in squad) == Counter(POSITIONS), "Invalid squad position counts")
    for player in squad:
        require(player["element"] in catalogue, "Unknown season-scoped squad player")
        source = catalogue[player["element"]]
        require(all(player[k] == source[k] for k in ("name", "position", "team")),
                f"Squad identity mismatch: {player['element']}")
        require(money(player["selling_price_millions"]) > 0, "Nonpositive selling price")
    require(max(Counter(p["team"] for p in squad).values()) <= 3, "Club cap exceeded")
    value = sum((money(p["selling_price_millions"]) for p in squad), Decimal("0"))
    require(value + money(config["bank_millions"]) <= money(config["example_squad_budget_millions"]),
            "Example squad value plus bank exceeds configured budget")
    print(f"[check] {len(squad)} squad players; positions, clubs, identities and demo budget valid")
    return {"squad_players": len(squad), "assumed_selling_value_millions": str(value),
            "bank_millions": str(money(config["bank_millions"]))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="read-only verification")
    parser.add_argument("--reset-example-squad", action="store_true", help="replace the editable example")
    args = parser.parse_args()
    require(not (args.check and args.reset_example_squad), "--check cannot reset files")
    config = json.loads(SCENARIO.read_text(encoding="utf-8"))
    source, players, expected, counts = build(config)
    output = repository_path(config["derived_directory"])
    squad = repository_path(config["example_squad_csv"])
    report_path = repository_path(config["report_json"])
    if not args.check:
        output.mkdir(parents=True, exist_ok=True)
        for name, content in expected.items():
            (output / name).write_bytes(content)
        if args.reset_example_squad or not squad.exists():
            squad.parent.mkdir(parents=True, exist_ok=True)
            squad.write_bytes(example_squad(players, config))
    for name, content in expected.items():
        require((output / name).read_bytes() == content, f"Snapshot mismatch: {name}")
    squad_counts = validate_squad(squad, players, config)
    file_hashes = {str((output / name).relative_to(ROOT)).replace("\\", "/"): digest(output / name)
                   for name in expected}
    file_hashes[str(squad.relative_to(ROOT)).replace("\\", "/")] = digest(squad)
    require(digest(source) == config["expected_source_sha256"], "Raw source changed during preparation")
    report = {"script": "demo/prepare_demo.py", "scenario": config,
              "source_sha256": digest(source), "scenario_sha256": digest(SCENARIO),
              "counts": counts | squad_counts, "generated_files_sha256": file_hashes,
              "checks": {"source_fingerprint_matches": True, "exact_rescrapes_only": True,
                         "player_fixture_key_unique": True, "history_before_decision_only": True,
                         "internal_kickoff_ordering": True, "snapshot_matches_source_projection": True,
                         "future_calendar_contains_no_outcomes": True, "example_squad_valid": True},
              "not_established": ["historical_schedule_known_before_deadline", "market_snapshot_collection_time",
                                  "historical_injury_availability", "scoring_accuracy", "human_verification"]}
    if args.check:
        saved = json.loads(report_path.read_text(encoding="utf-8"))
        require(saved == report, "Preparation report is stale; review edits and rerun preparation")
        print("[PASS] Read-only verification; files unchanged")
    else:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[PASS] Prepared inputs; evidence: {config['report_json']}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        sys.exit(1)
