# -*- coding: utf-8 -*-
"""按 curated_bilibili.json 抓 B 站视频页元数据 + 封面（公开页面，不登录）。

用系统 curl.exe 取压缩后的页面，解析 window.__INITIAL_STATE__ 的 videoData。
"""
import json
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent.parent
DATA = TASK / "其他文件" / "数据"
RAW = TASK / "其他文件" / "原始响应" / "bili_meta"
IMGS = TASK / "图片" / "参考封面"
RAW.mkdir(parents=True, exist_ok=True)

CURL = shutil.which("curl.exe") or r"C:\Windows\System32\curl.exe"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"


def curl_get(url, out, referer="https://www.bilibili.com/"):
    cmd = [
        CURL, "-s", "--compressed", "-L", "--max-time", "45",
        "-A", UA, "-e", referer, url, "-o", str(out),
    ]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"curl failed {r.returncode}: {r.stderr[:200]!r}")
    return out.exists() and out.stat().st_size > 100


def fmt_dur(sec):
    sec = int(sec or 0)
    return f"{sec // 60}:{sec % 60:02d}"


def main():
    curated = json.loads((DATA / "curated_bilibili.json").read_text(encoding="utf-8"))
    result = []
    for i, c in enumerate(curated):
        bvid = c["bvid"]
        html_path = RAW / f"{bvid}.html"
        try:
            ok = curl_get(f"https://www.bilibili.com/video/{bvid}/", html_path)
            if not ok:
                raise RuntimeError("empty page")
            t = html_path.read_text(encoding="utf-8", errors="ignore")
            marker = "__INITIAL_STATE__="
            idx = t.index(marker) + len(marker)
            state, _ = json.JSONDecoder().raw_decode(t[idx:])
            vd = state["videoData"]
            owner = vd.get("owner") or {}
            stat = vd.get("stat") or {}
            pic = vd.get("pic") or ""
            if pic.startswith("//"):
                pic = "https:" + pic
            cover_dir = IMGS / c["group"]
            cover_dir.mkdir(parents=True, exist_ok=True)
            cover_path = cover_dir / f"{bvid}_cover.jpg"
            if not cover_path.exists():
                curl_get(pic, cover_path, referer=f"https://www.bilibili.com/video/{bvid}/")
            rec = {
                **c,
                "title": vd.get("title"),
                "author": owner.get("name"),
                "mid": owner.get("mid"),
                "bvid": bvid,
                "url": f"https://www.bilibili.com/video/{bvid}/",
                "cid": vd.get("cid"),
                "duration_sec": vd.get("duration"),
                "duration": fmt_dur(vd.get("duration")),
                "pubdate": vd.get("pubdate"),
                "date": datetime.fromtimestamp(vd.get("pubdate", 0)).strftime("%Y-%m-%d"),
                "play": stat.get("view"),
                "like": stat.get("like"),
                "coin": stat.get("coin"),
                "fav": stat.get("favorite"),
                "share": stat.get("share"),
                "danmaku": stat.get("danmaku"),
                "reply": stat.get("reply"),
                "desc": (vd.get("desc") or "").strip(),
                "dimension": vd.get("dimension"),
                "cover_url": pic,
                "cover_local": str(cover_path.relative_to(TASK)).replace("\\", "/"),
                "cover_ok": cover_path.exists() and cover_path.stat().st_size > 1000,
                "fetched_at": datetime.now().isoformat(timespec="seconds"),
            }
            (RAW / f"{bvid}.meta.json").write_text(
                json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8"
            )
            result.append(rec)
            print(f"[{i+1}/{len(curated)}] OK {bvid} {rec['author']} | {rec['title'][:45]} | like {rec['like']} | play {rec['play']} | cover {rec['cover_ok']}")
        except Exception as exc:  # noqa: BLE001
            print(f"[{i+1}/{len(curated)}] FAIL {bvid}: {type(exc).__name__}: {exc}")
            result.append({**c, "error": str(exc)})
        time.sleep(1.0 + (i % 3) * 0.4)
    out = DATA / "bili_curated_meta.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print("SAVED", out, "ok", sum(1 for x in result if "error" not in x), "/", len(result))


if __name__ == "__main__":
    main()
