# -*- coding: utf-8 -*-
"""下载少量参考视频（公开 360P/720P）并抽帧，只用于视觉研究。

输出:
  视频/参考片段/{bvid}.mp4
  图片/参考帧/{group}/{bvid}_f01.jpg ...
  其他文件/数据/frame_extract_log.json
"""
import json
import shutil
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent.parent
DATA = TASK / "其他文件" / "数据"
VID = TASK / "视频" / "参考片段"
FR = TASK / "图片" / "参考帧"
RAW = TASK / "其他文件" / "原始响应" / "playurl"
for d in (VID, FR, RAW):
    d.mkdir(parents=True, exist_ok=True)

CURL = shutil.which("curl.exe") or r"C:\Windows\System32\curl.exe"
# 系统自带 JiJiDown 的 ffmpeg 是精简版，没有图片编码器；用本地 pydeps 中 imageio-ffmpeg 自带的全量 ffmpeg。
FFMPEG = str(next((TASK / "其他文件" / "pydeps").rglob("ffmpeg-win-*.exe")))
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"

TARGETS = [
    {"bvid": "BV1jz42117Gr", "qn": 64, "n": 8},   # 不白吃·北山经
    {"bvid": "BV1ih411o7SF", "qn": 64, "n": 8},   # 无桥·260皇后
    {"bvid": "BV1Vi421U7yU", "qn": 64, "n": 8},   # 柒叶·塌房
    {"bvid": "BV1MZG36jEev", "qn": 64, "n": 8},   # 栖光·天宫之约转载
    {"bvid": "BV1MK3g6uENv", "qn": 64, "n": 8},   # 阿盐·B站转载
    {"bvid": "BV1CDkszYEqm", "qn": 32, "n": 10},  # AI疯人院·西游记（长，360P）
    {"bvid": "BV1KwxYzHE4w", "qn": 64, "n": 8},   # 动物融合同类
    {"bvid": "BV1Hy411q7p6", "qn": 64, "n": 8},   # 同题·赛博故事会
    {"bvid": "BV1RV411C78X", "qn": 64, "n": 8},   # 同题·皮影剪纸
    {"bvid": "BV1WQdoBgEXP", "qn": 64, "n": 8},   # 同题·32s
]


def run(args, timeout=400):
    return subprocess.run(args, capture_output=True, timeout=timeout)


def main():
    meta = {
        x["bvid"]: x
        for x in json.loads((DATA / "bili_curated_meta.json").read_text(encoding="utf-8"))
        if "error" not in x
    }
    log = []
    for i, t in enumerate(TARGETS):
        bvid, qn = t["bvid"], t["qn"]
        x = meta[bvid]
        group = x["group"]
        mp4 = VID / f"{bvid}.mp4"
        rec = {"bvid": bvid, "group": group, "title": x["title"], "qn": qn, "mp4": str(mp4.relative_to(TASK))}
        try:
            url = (
                f"https://api.bilibili.com/x/player/playurl?bvid={bvid}&cid={x['cid']}"
                f"&qn={qn}&fnval=0&fnver=0&fourk=0&platform=html5&high_quality=1"
            )
            r = run([CURL, "-s", "--compressed", "-A", UA, "-e", f"https://www.bilibili.com/video/{bvid}/", url])
            (RAW / f"{bvid}_playurl.json").write_bytes(r.stdout)
            d = json.loads(r.stdout)
            data = d.get("data") or {}
            durl = (data.get("durl") or [{}])[0]
            vurl = durl.get("url")
            rec["quality"] = data.get("quality")
            rec["timelength_ms"] = data.get("timelength")
            if d.get("code") != 0 or not vurl:
                raise RuntimeError(f"playurl code={d.get('code')} msg={d.get('message')}")
            if not mp4.exists() or mp4.stat().st_size < 100000:
                rr = run([CURL, "-s", "-L", "--max-time", "300", "-A", UA, "-e",
                          f"https://www.bilibili.com/video/{bvid}/", vurl, "-o", str(mp4)], timeout=360)
                if rr.returncode != 0 or not mp4.exists():
                    raise RuntimeError(f"download failed rc={rr.returncode}")
            rec["mp4_mb"] = round(mp4.stat().st_size / 1048576, 2)
            dur = max(1.0, (data.get("timelength") or (x.get("duration_sec", 0) * 1000)) / 1000.0)
            rec["duration_sec"] = round(dur, 2)
            outdir = FR / group
            outdir.mkdir(parents=True, exist_ok=True)
            n = t["n"]
            fracs = [0.04 + (0.90 - 0.04) * k / (n - 1) for k in range(n)]
            frames = []
            for k, frac in enumerate(fracs, 1):
                ts = round(dur * frac, 2)
                fp = outdir / f"{bvid}_f{k:02d}.jpg"
                cmd = [FFMPEG, "-loglevel", "error", "-y", "-ss", str(ts), "-i", str(mp4),
                       "-frames:v", "1", "-q:v", "2", "-vf", "scale=960:-2", str(fp)]
                rr = run(cmd, timeout=60)
                if fp.exists() and fp.stat().st_size > 5000:
                    frames.append({"n": k, "t": ts, "path": str(fp.relative_to(TASK)).replace("\\", "/"),
                                   "rel": frac})
            rec["frames"] = frames
            rec["ok"] = len(frames) == n
            print(f"[{i+1}/{len(TARGETS)}] {bvid} {rec['mp4_mb']}MB dur {dur:.1f}s frames {len(frames)}/{n}")
        except Exception as exc:  # noqa: BLE001
            rec["error"] = f"{type(exc).__name__}: {exc}"
            print(f"[{i+1}/{len(TARGETS)}] FAIL {bvid}: {rec['error']}")
        log.append(rec)
        (DATA / "frame_extract_log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        time.sleep(1.5)
    print("DONE", sum(1 for x in log if x.get("ok")), "/", len(log))


if __name__ == "__main__":
    main()
