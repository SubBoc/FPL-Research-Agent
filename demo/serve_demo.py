"""Serve the offline frontend with real saved data. No packages or external requests."""

import argparse
import csv
import json
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from prepare_demo import ROOT, build, require, validate_squad


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def payload():
    config = json.loads((ROOT / "demo/scenario.json").read_text(encoding="utf-8"))
    _, catalogue, expected, _ = build(config)
    data_dir = ROOT / config["derived_directory"]
    for filename, content in expected.items():
        require((data_dir / filename).read_bytes() == content,
                f"Stale snapshot: {filename}; run demo/prepare_demo.py")
    squad_path = ROOT / config["example_squad_csv"]
    validate_squad(squad_path, catalogue, config)
    history = read_rows(data_dir / "history.csv")
    cutoff = config["decision_gameweek"]
    recent = [r for r in history if cutoff - config["recent_gameweeks"] <= int(r["GW"]) < cutoff]
    print(f"[frontend filter] {len(history)} -> {len(recent)} rows for recent actual statistics")
    stats = defaultdict(lambda: {"recent_points": 0, "recent_xg": 0.0, "recent_xa": 0.0})
    for row in recent:
        item = stats[row["element"]]
        item["recent_points"] += int(row["total_points"])
        item["recent_xg"] += float(row["expected_goals"])
        item["recent_xa"] += float(row["expected_assists"])
    players = []
    for row in catalogue:
        players.append({**row, **stats[row["element"]], "id": row["element"],
                        "price": float(row["price_millions"]),
                        "minutes": int(row["recent_minutes"]),
                        "low_evidence": row["low_evidence"] == "true"})
    print(f"[frontend aggregate] {len(recent)} recent rows -> {len(players)} catalogue records")
    return {"scenario": config, "players": players, "squad": read_rows(squad_path),
            "fixtures": read_rows(data_dir / "fixtures.csv"),
            "metric": "recent_actual_points", "forecast_available": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--check", action="store_true", help="verify frontend inputs without serving")
    args = parser.parse_args()
    data = json.dumps(payload(), ensure_ascii=False).encode("utf-8")
    web = Path(__file__).with_name("web")
    routes = {"/": (web / "index.html", "text/html; charset=utf-8"),
              "/styles.css": (web / "styles.css", "text/css; charset=utf-8"),
              "/app.js": (web / "app.js", "text/javascript; charset=utf-8"),
              "/logic.js": (web / "logic.js", "text/javascript; charset=utf-8")}
    require(all(path.is_file() for path, _ in routes.values()), "Missing frontend asset")
    if args.check:
        print("[PASS] Frontend assets and saved inputs verified; no files written")
        return

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            path = urlparse(self.path).path
            if path == "/api/demo":
                body, kind = data, "application/json; charset=utf-8"
            elif path == "/favicon.ico":
                self.send_response(204)
                self.end_headers()
                return
            elif path in routes:
                file, kind = routes[path]
                body = file.read_bytes()
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Open http://127.0.0.1:{args.port} — Ctrl+C stops the local demo", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
