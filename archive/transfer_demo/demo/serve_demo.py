"""Serve saved FPL data with an optional signed-in Copilot research endpoint."""

import argparse
import csv
import json
import threading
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
              "/logic.js": (web / "logic.js", "text/javascript; charset=utf-8"),
              "/search.js": (web / "search.js", "text/javascript; charset=utf-8")}
    require(all(path.is_file() for path, _ in routes.values()), "Missing frontend asset")
    if args.check:
        print("[PASS] Frontend assets and saved inputs verified; no files written")
        return

    search_lock = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.path != '/api/search':
                self.send_error(404)
                return
            expected_origin = f"http://127.0.0.1:{args.port}"
            if self.headers.get('Origin') != expected_origin or self.headers.get('Host') != f"127.0.0.1:{args.port}":
                self.send_error(403)
                return
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 10000:
                    raise ValueError('Request too large or empty')
                question = json.loads(self.rfile.read(length)).get('question')
                if not isinstance(question, str) or not 1 <= len(question.strip()) <= 2000:
                    raise ValueError('Enter a question between 1 and 2000 characters')
            except (ValueError, AttributeError):
                self.send_error(400)
                return
            if not search_lock.acquire(blocking=False):
                self.send_error(429, 'A search is already running')
                return
            try:
                from run_search_agent import run_search
                result = run_search(question)
                status = 200
            except Exception as exc:
                result, status = {'error': str(exc)}, 502
            finally:
                search_lock.release()
            body = json.dumps(result, ensure_ascii=False).encode('utf-8')
            self.send_response(status)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(body)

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
