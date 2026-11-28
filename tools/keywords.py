"""Fetch keyword observations from the maintainer's authorized HTTPS service."""
import argparse
import json
import os
import sys
import urllib.request
from urllib.parse import urlsplit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("market")
    parser.add_argument("keywords", nargs="+")
    args = parser.parse_args()
    url = os.getenv("ETSY_KEYWORD_SERVICE_URL", "")
    if urlsplit(url).scheme != "https" or not urlsplit(url).hostname:
        parser.exit(2, "维护方尚未配置 HTTPS 查询服务。\n")
    payload = {"market": args.market, "keywords": args.keywords}
    request = urllib.request.Request(url, json.dumps(payload).encode(),
                                     {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            rows = json.load(response)["results"]
        seen = set()
        for row in rows:
            word = row["keyword"]
            if word not in args.keywords or word in seen or row["market"] != args.market:
                raise ValueError()
            seen.add(word)
            if row["status"] not in ("ok", "missing", "error"):
                raise ValueError()
            if row["status"] == "ok":
                if not all(row.get(k) for k in ("source", "metric", "window", "observed_at")):
                    raise ValueError()
                value = row["value"]
                bounds = (value["min"], value["max"]) if isinstance(value, dict) else (value, value)
                if not all(type(n) in (float, int) and 0 <= n < float("inf") for n in bounds) or bounds[0] > bounds[1]:
                    raise ValueError()
        if seen != set(args.keywords):
            raise ValueError()
    except (OSError, ValueError, TypeError, KeyError):
        sys.exit("服务请求失败或返回数据不完整，请保留为待验证候选。")
    print(json.dumps({"results": rows}, ensure_ascii=False))


if __name__ == "__main__":
    main()
