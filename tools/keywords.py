"""Fetch keyword observations from the maintainer's authorized HTTPS service."""
from http.client import HTTPException
from observations import validate
import argparse
import json
import os
import sys
import urllib.request
from urllib.parse import urlsplit


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("market")
    parser.add_argument("keywords", nargs="+")
    args = parser.parse_args()
    if not args.market.strip() or any(not word.strip() for word in args.keywords):
        parser.error("目标市场与关键词不能为空")
    args.keywords = list(dict.fromkeys(args.keywords))
    if len(args.keywords) > 100:
        parser.error("每批最多 100 个词")
    url = os.getenv("ETSY_KEYWORD_SERVICE_URL", "").strip()
    if urlsplit(url).scheme != "https" or not urlsplit(url).hostname:
        parser.exit(2, "维护方尚未配置 HTTPS 查询服务。\n")
    payload = {"market": args.market, "keywords": args.keywords}
    request = urllib.request.Request(url, json.dumps(payload).encode(),
                                     {"Content-Type": "application/json"})
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=25) as response:
            rows = json.load(response)["results"]
        seen = set()
        for row in rows:
            word = row["keyword"]
            if word not in args.keywords or word in seen or row["market"] != args.market:
                raise ValueError()
            seen.add(word)
            validate(row)
        if seen != set(args.keywords):
            raise ValueError()
    except (HTTPException, OSError, ValueError, TypeError, KeyError):
        sys.exit("服务请求失败或返回数据不完整，请保留为待验证候选。")
    print(json.dumps({"results": rows}, ensure_ascii=False))


if __name__ == "__main__":
    main()
