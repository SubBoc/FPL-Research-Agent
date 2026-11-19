"""Read-only research tools for a bounded FPL search agent.

These tools describe saved historical evidence. They do not forecast points or
choose transfers. Model access and the agent loop are configured separately.
"""

import math


METRICS = ("points_per_million", "points", "xg_per90", "xa_per90", "xgi_per90")
POSITIONS = ("MID", "FWD")


class ResearchTools:
    def __init__(self, data=None, history=None):
        if data is None:
            from serve_demo import payload, read_rows
            from prepare_demo import ROOT
            data = payload()
            history = read_rows(ROOT / data["scenario"]["derived_directory"] / "history.csv")
        self.config = data["scenario"]
        self.players = {str(p["id"]): p for p in data["players"]}
        self.history = history if history is not None else []
        cutoff = self.config["decision_gameweek"]
        if any(int(row["GW"]) >= cutoff for row in self.history):
            raise ValueError("History contains data at or beyond the decision cutoff")
        keys = [(str(r["element"]), str(r["fixture"])) for r in self.history]
        if len(set(keys)) != len(keys):
            raise ValueError("Duplicate player-fixture records in the prepared history")

    def describe_snapshot(self):
        return {
            "season": self.config["season"],
            "decision_gameweek": self.config["decision_gameweek"],
            "last_completed_gameweek": self.config["decision_gameweek"] - 1,
            "available_positions": list(POSITIONS),
            "available_metrics": list(METRICS),
            "price_basis": "latest historical market price before the decision gameweek",
            "is_live": False,
            "forecast_available": False,
            "limitations": ["injury availability is unknown", "historical prices are not current prices",
                            "underlying statistics describe played matches, not future returns"],
        }

    def lookup_players(self, query, limit=5):
        if not isinstance(query, str) or not query.strip():
            raise ValueError("A non-empty player or club search is required")
        limit = self._limit(limit)
        needle = query.strip().casefold()
        pool = [p for p in self.players.values()
                if needle in p["name"].casefold() or needle in p["team"].casefold()]
        print(f"[research filter] {len(self.players)} -> {len(pool)} player/club name matches")
        ordered = sorted(pool, key=lambda p: (p["name"], p["id"]))
        results = [{k: p[k] for k in ("id", "name", "position", "team", "price")} for p in ordered[:limit]]
        print(f"[research limit] {len(pool)} -> {len(results)} lookup records")
        return {"matches": results, "matching_count": len(pool), "truncated": len(pool) > limit}

    @staticmethod
    def _limit(limit):
        if type(limit) is not int or not 1 <= limit <= 10:
            raise ValueError("limit must be an integer from 1 to 10")
        return limit

    def _window(self, window_gameweeks):
        if type(window_gameweeks) is not int or not 1 <= window_gameweeks < self.config["decision_gameweek"]:
            raise ValueError("Window must fit within the completed historical gameweeks")
        return self.config["decision_gameweek"] - window_gameweeks

    @staticmethod
    def _number(value):
        try:
            number = float(value)
            return number if math.isfinite(number) else None
        except (ValueError, TypeError):
            return None

    def _evidence(self, player, rows, start):
        warnings = []
        def total(field):
            values = [self._number(row[field]) for row in rows]
            if any(v is None for v in values):
                warnings.append(f"missing or invalid {field}; aggregate unavailable")
                return None
            return sum(values)
        minutes, points = total("minutes"), total("total_points")
        xg, xa = total("expected_goals"), total("expected_assists")
        rate = lambda value: 90 * value / minutes if minutes and value is not None else None
        price = float(player["price"])
        if not math.isfinite(price) or price <= 0:
            raise ValueError("Player price must be finite and positive")
        if not rows:
            warnings.append("no fixture rows in this window; absent gameweeks contribute zero totals")
        if int(player.get("price_gameweek", self.config["decision_gameweek"] - 1)) < self.config["decision_gameweek"] - 1:
            warnings.append("price snapshot predates the last completed gameweek")
        return {"id": player["id"], "name": player["name"], "position": player["position"],
                "team": player["team"], "price_millions": price,
                "window_start_gw": start, "window_end_gw": self.config["decision_gameweek"] - 1,
                "minutes": minutes, "points": points, "xg": xg, "xa": xa,
                "points_per_million": points / price if points is not None else None,
                "xg_per90": rate(xg), "xa_per90": rate(xa),
                "xgi_per90": rate(xg + xa) if xg is not None and xa is not None else None,
                "warnings": warnings}

    def find_players(self, position, max_price_millions, metric="points_per_million",
                     window_gameweeks=5, minimum_minutes=180, limit=5, price_inclusive=True):
        if position not in POSITIONS:
            raise ValueError("This first search agent supports MID and FWD only")
        price = self._number(max_price_millions)
        if isinstance(max_price_millions, bool) or price is None or price <= 0:
            raise ValueError("Specify a positive budget in millions")
        if metric not in METRICS:
            raise ValueError("Unknown ranking metric")
        if type(minimum_minutes) is not int or minimum_minutes < 0:
            raise ValueError("minimum_minutes must be a non-negative integer")
        if type(price_inclusive) is not bool:
            raise ValueError("price_inclusive must be a boolean")
        limit, start = self._limit(limit), self._window(window_gameweeks)
        pool = [p for p in self.players.values() if p["position"] == position and
                (p["price"] <= price if price_inclusive else p["price"] < price)]
        print(f"[research filter] {len(self.players)} -> {len(pool)} position/price candidates")
        window = [r for r in self.history if int(r["GW"]) >= start]
        print(f"[research filter] {len(self.history)} -> {len(window)} window fixture rows")
        grouped = {}
        for row in window:
            grouped.setdefault(str(row["element"]), []).append(row)
        evidence = [self._evidence(p, grouped.get(p["id"], []), start) for p in pool]
        eligible = [p for p in evidence if p["minutes"] is not None and p["minutes"] >= minimum_minutes
                    and p[metric] is not None]
        print(f"[research filter] {len(evidence)} -> {len(eligible)} minutes/metric-complete candidates")
        eligible.sort(key=lambda p: (-p[metric], -p["minutes"], p["name"], p["id"]))
        selected = eligible[:limit]
        print(f"[research limit] {len(eligible)} -> {len(selected)} shortlist records")
        return {"snapshot": self.describe_snapshot(), "constraints": {"position": position,
                "max_price_millions": price, "price_inclusive": price_inclusive,
                "metric": metric, "window_gameweeks": window_gameweeks, "minimum_minutes": minimum_minutes},
                "eligible_count": len(eligible), "players": selected,
                "interpretation": "Descriptive historical research; no forecast or transfer verdict"}

    def compare_players(self, player_ids, window_gameweeks=5):
        if not isinstance(player_ids, list) or not 1 <= len(player_ids) <= 3:
            raise ValueError("Compare one to three season-specific IDs returned by a tool")
        ids = [str(element) for element in player_ids]
        if len(set(ids)) != len(ids) or any(element not in self.players for element in ids):
            raise ValueError("Player IDs must be known, unique and from this snapshot")
        if any(self.players[element]["position"] not in POSITIONS for element in ids):
            raise ValueError("This first research agent compares MID and FWD only")
        start = self._window(window_gameweeks)
        window = [r for r in self.history if str(r["element"]) in ids and int(r["GW"]) >= start]
        print(f"[research filter] {len(self.history)} -> {len(window)} player/window fixture rows")
        return {"snapshot": self.describe_snapshot(), "players": [self._evidence(self.players[element],
                [r for r in window if str(r["element"]) == element], start) for element in ids]}
