"""Serve an approved eRank snapshot behind the maintainer's HTTPS reverse proxy."""
from observations import validate
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def handler_for(index):
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.path != "/keywords":
                return self.send_error(404)
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 65536:
                    return self.send_error(413)
                query = json.loads(self.rfile.read(length))
                market, words = query["market"], query["keywords"]
                if not isinstance(market, str) or not market.strip() or not isinstance(words, list) or not 1 <= len(words) <= 100:
                    raise ValueError()
                if not all(isinstance(w, str) and w.strip() for w in words):
                    raise ValueError()
                rows = [index.get((market, word), {"market": market, "keyword": word,
                        "status": "missing"}) for word in dict.fromkeys(words)]
            except (ValueError, KeyError, TypeError):
                return self.send_error(400)
            data = json.dumps({"results": rows}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
    return Handler


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--port", default=8765, type=int)
    args = parser.parse_args()
    rows = json.loads(args.snapshot.read_text(encoding="utf-8"))["results"]
    fields = ("keyword", "market", "status", "value", "source", "metric", "window", "observed_at")
    index = {}
    for row in rows:
        validate(row)
        key = (row["market"], row["keyword"])
        if key in index:
            parser.error("重复的市场和原词")
        index[key] = {field: row[field] for field in fields if field in row}
    ThreadingHTTPServer(("127.0.0.1", args.port), handler_for(index)).serve_forever()
