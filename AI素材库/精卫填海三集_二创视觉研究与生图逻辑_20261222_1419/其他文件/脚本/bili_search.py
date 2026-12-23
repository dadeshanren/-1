# -*- coding: utf-8 -*-
"""B站公开搜索接口采集器（仅公开数据，用于视觉对标研究）。

用法:
  python bili_search.py --queries queries.json --out ../数据/bili_search_results.json

只访问 api.bilibili.com 的公开搜索接口；不登录、不绕过验证。
每页最多 20 条，请求之间随机停顿，遇 412 等风控码立即停止并如实记录。
"""
import argparse
import http.cookiejar
import json
import random
import re
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent.parent
RAW = TASK / "其他文件" / "原始响应"
RAW.mkdir(parents=True, exist_ok=True)

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)
HEADERS = {
    "User-Agent": UA,
    "Referer": "https://www.bilibili.com/",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
}


def clean_title(s):
    return re.sub(r"<[^>]+>", "", s or "").replace("&quot;", '"').replace("&amp;", "&")


COOKIE_JAR = http.cookiejar.CookieJar()
OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(COOKIE_JAR))


def warmup():
    """拿公开首页的 buvid3 等基础 Cookie，降低搜索接口 412 概率。"""
    try:
        req = urllib.request.Request(
            "https://www.bilibili.com/",
            headers={
                "User-Agent": UA,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "zh-CN,zh;q=0.9",
            },
        )
        with OPENER.open(req, timeout=25) as resp:
            resp.read(4096)
        print("warmup cookies:", [c.name for c in COOKIE_JAR])
    except Exception as exc:  # noqa: BLE001
        print("warmup failed (continue):", exc)


def fetch(url, retries=2):
    last_err = None
    for attempt in range(retries + 1):
        try:
            h = dict(HEADERS)
            h["Referer"] = "https://search.bilibili.com/"
            h["Origin"] = "https://search.bilibili.com"
            req = urllib.request.Request(url, headers=h)
            with OPENER.open(req, timeout=25) as resp:
                raw = resp.read()
            return json.loads(raw), None
        except Exception as exc:  # noqa: BLE001
            last_err = f"{type(exc).__name__}: {exc}"
            if attempt < retries:
                time.sleep(2.5 + attempt * 2)
    return None, last_err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queries", required=True, help="JSON: [{kw, pages}]")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    queries = json.loads(Path(args.queries).read_text(encoding="utf-8"))
    now = datetime.now().strftime("%Y%m%d_%H%M%S")
    all_rows = {}
    log = []
    stop = False
    warmup()
    time.sleep(1.5)

    for q in queries:
        kw = q["kw"]
        pages = int(q.get("pages", 1))
        for page in range(1, pages + 1):
            if stop:
                break
            url = (
                "https://api.bilibili.com/x/web-interface/search/type?"
                + urllib.parse.urlencode(
                    {"search_type": "video", "keyword": kw, "page": page}
                )
            )
            data, err = fetch(url)
            entry = {"kw": kw, "page": page, "at": datetime.now().isoformat(timespec="seconds")}
            if err:
                entry["error"] = err
                log.append(entry)
                print("ERR", kw, page, err)
                if "412" in err or "403" in err:
                    stop = True
                continue
            code = data.get("code")
            entry["code"] = code
            entry["message"] = data.get("message")
            rows = (data.get("data") or {}).get("result") or []
            entry["n"] = len(rows)
            log.append(entry)
            for r in rows:
                if r.get("type") != "video":
                    continue
                bvid = r.get("bvid")
                rec = {
                    "bvid": bvid,
                    "author": r.get("author"),
                    "mid": r.get("mid"),
                    "title": clean_title(r.get("title")),
                    "play": r.get("play"),
                    "like": r.get("like"),
                    "danmaku": r.get("danmaku"),
                    "favorites": r.get("favorites"),
                    "duration": r.get("duration"),
                    "pubdate": r.get("pubdate"),
                    "pic": r.get("pic"),
                    "desc": r.get("description"),
                    "tag": r.get("tag"),
                    "typename": r.get("typename"),
                    "arcurl": r.get("arcurl"),
                    "found_by": [],
                }
                prev = all_rows.get(bvid)
                if prev:
                    prev["found_by"] = sorted(set(prev["found_by"] + [kw]))
                    continue
                rec["found_by"] = [kw]
                all_rows[bvid] = rec
            print(f"OK {kw} p{page}: {len(rows)} rows, total {len(all_rows)}")
            time.sleep(2.0 + random.random() * 1.2)

    out = {
        "collected_at": datetime.now().isoformat(timespec="seconds"),
        "source": "api.bilibili.com/x/web-interface/search/type (public, logged-out)",
        "queries": queries,
        "log": log,
        "items": list(all_rows.values()),
    }
    outpath = Path(args.out)
    outpath.parent.mkdir(parents=True, exist_ok=True)
    outpath.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (RAW / f"bili_search_log_{now}.json").write_text(
        json.dumps({"queries": queries, "log": log}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )
    print("SAVED", outpath, "items", len(all_rows))


if __name__ == "__main__":
    main()
