# -*- coding: utf-8 -*-
"""用 Pillow 生成抽帧总览与封面总览，便于人工看片与归档。"""
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
TASK = HERE.parent.parent
BOARDS = TASK / "图片" / "风格板"
BOARDS.mkdir(parents=True, exist_ok=True)
COVERS = TASK / "图片" / "参考封面"
FONT = r"C:\Windows\Fonts\msyh.ttc"
FONTB = r"C:\Windows\Fonts\msyhbd.ttc"


def fnt(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def fit_image(im, w, h, bg=(18, 20, 24)):
    im = im.convert("RGB")
    ratio = min(w / im.width, h / im.height)
    nw, nh = max(1, int(im.width * ratio)), max(1, int(im.height * ratio))
    canvas = Image.new("RGB", (w, h), bg)
    canvas.paste(im.resize((nw, nh), Image.LANCZOS), ((w - nw) // 2, (h - nh) // 2))
    return canvas


def frames_boards():
    log = json.loads((TASK / "其他文件" / "数据" / "frame_extract_log.json").read_text(encoding="utf-8"))
    for rec in log:
        if not rec.get("frames"):
            continue
        bvid = rec["bvid"]
        frames = rec["frames"]
        cols = 4 if len(frames) > 8 else 4
        rows = math.ceil(len(frames) / cols)
        cw, ch = 480, 270
        gap = 12
        top = 58
        lab = 24
        W = cols * cw + (cols + 1) * gap
        H = top + rows * (ch + lab + gap) + gap
        canvas = Image.new("RGB", (W, H), (245, 243, 237))
        d = ImageDraw.Draw(canvas)
        d.text((gap, 12), f"{rec['group']}  |  {bvid}", font=fnt(22, True), fill=(20, 30, 40))
        d.text((gap, 39), f"{rec['title']}  ·  抽帧 {len(frames)} 张", font=fnt(14), fill=(80, 90, 100))
        for i, fr in enumerate(frames):
            r, c = divmod(i, cols)
            x = gap + c * (cw + gap)
            y = top + r * (ch + lab + gap)
            p = TASK / fr["path"]
            if p.exists():
                canvas.paste(fit_image(Image.open(p), cw, ch), (x, y))
            d.text((x + 2, y + ch + 3), f"{fr['t']:.1f}s  ·  frame {fr['n']:02d}", font=fnt(13), fill=(60, 70, 80))
        out = BOARDS / f"抽帧总览_{rec['group']}_{bvid}.jpg"
        canvas.save(out, quality=88)
        print("BOARD", out.name, canvas.size)


def cover_boards():
    meta = json.loads((TASK / "其他文件" / "数据" / "bili_curated_meta.json").read_text(encoding="utf-8"))
    groups = {}
    for m in meta:
        if "error" in m:
            continue
        groups.setdefault(m["group"], []).append(m)
    for g, items in sorted(groups.items()):
        cols = 2 if len(items) <= 2 else 3
        rows = math.ceil(len(items) / cols)
        cw, ch = 520, 300
        gap = 14
        W = cols * cw + (cols + 1) * gap
        H = 58 + rows * (ch + 54 + gap) + gap
        canvas = Image.new("RGB", (W, H), (245, 243, 237))
        d = ImageDraw.Draw(canvas)
        d.text((gap, 12), f"封面总览  |  {g}", font=fnt(23, True), fill=(20, 30, 40))
        d.text((gap, 40), "B站公开页面截取 · 仅作视觉研究，版权归原作者", font=fnt(13), fill=(95, 105, 115))
        for i, m in enumerate(items):
            r, c = divmod(i, cols)
            x = gap + c * (cw + gap)
            y = 58 + r * (ch + 54 + gap)
            p = TASK / m.get("cover_local", "")
            if p.exists():
                canvas.paste(fit_image(Image.open(p), cw, ch), (x, y))
            title = m["title"]
            if len(title) > 24:
                title = title[:24] + "…"
            d.text((x + 2, y + ch + 4), title, font=fnt(15, True), fill=(25, 35, 45))
            d.text((x + 2, y + ch + 26), f"{m['author']} · {m.get('like', '?')}赞 · {m.get('play', '?')}播放 · {m.get('date','')}",
                   font=fnt(12), fill=(90, 100, 110))
        out = BOARDS / f"封面总览_{g}.jpg"
        canvas.save(out, quality=88)
        print("COVERBOARD", out.name, canvas.size)


if __name__ == "__main__":
    frames_boards()
    cover_boards()
