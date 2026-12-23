# -*- coding: utf-8 -*-
"""自制视觉板：视觉脚本一页板、郭筝文字证据卡、阿盐报道配图板。"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
TASK = HERE.parent.parent
BOARD = TASK / "图片" / "风格板"
BOARD.mkdir(parents=True, exist_ok=True)
COV = TASK / "图片" / "参考封面"

INK = (20, 22, 28)
PAPER = (244, 238, 222)
PAPER2 = (236, 228, 208)
RED = (182, 58, 46)
TEAL = (46, 107, 122)
INDIGO = (16, 42, 67)
GOLD = (201, 163, 90)
ORANGE = (217, 119, 60)
MIST = (138, 166, 178)
WHITE = (250, 246, 236)


def f(path, size):
    return ImageFont.truetype(path, size)


SONG = r"C:\Windows\Fonts\STSONG.TTF"
SONGB = r"C:\Windows\Fonts\STZHONGS.TTF"
KAI = r"C:\Windows\Fonts\STKAITI.TTF"
XING = r"C:\Windows\Fonts\STXINGKA.TTF"
HEI = r"C:\Windows\Fonts\msyh.ttc"
HEIB = r"C:\Windows\Fonts\msyhbd.ttc"


def fit(im, w, h, bg=INK):
    im = im.convert("RGB")
    k = min(w / im.width, h / im.height)
    nw, nh = max(1, int(im.width * k)), max(1, int(im.height * k))
    c = Image.new("RGB", (w, h), bg)
    c.paste(im.resize((nw, nh), Image.LANCZOS), ((w - nw) // 2, (h - nh) // 2))
    return c


def text_w(d, txt, font):
    return d.textlength(txt, font=font)


def wrap(d, txt, font, maxw):
    lines, cur = [], ""
    for ch in txt:
        if ch == "\n":
            lines.append(cur)
            cur = ""
            continue
        if d.textlength(cur + ch, font=font) > maxw and cur:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def draw_para(d, xy, txt, font, fill, maxw, gap=8):
    x, y = xy
    for line in wrap(d, txt, font, maxw):
        d.text((x, y), line, font=font, fill=fill)
        y += font.size + gap
    return y


def guozheng_card():
    W, H = 1200, 675
    im = Image.new("RGB", (W, H), (231, 219, 194))
    d = ImageDraw.Draw(im)
    # paper texture bands / border
    for i in range(0, H, 3):
        d.line([(0, i), (W, i)], fill=(236 + (i % 7) - 3, 224 + (i % 5) - 2, 200), width=1)
    d.rectangle([34, 34, W - 34, H - 34], outline=(76, 60, 42), width=2)
    d.rectangle([46, 46, W - 46, H - 46], outline=(160, 120, 66), width=1)
    # left large title
    d.text((86, 74), "封面设计观察", font=f(HEI, 24), fill=RED)
    d.text((76, 112), "大話", font=f(XING, 132), fill=INK)
    d.text((76, 254), "山海經", font=f(XING, 132), fill=INK)
    # seal
    d.rectangle([90, 436, 178, 524], fill=RED)
    d.text((108, 448), "阿尼", font=f(KAI, 28), fill=WHITE)
    d.text((108, 482), "默繪", font=f(KAI, 28), fill=WHITE)
    d.text((200, 450), "郭箏 著 · 遠流 2018–2019", font=f(HEI, 20), fill=(70, 56, 42))
    d.text((200, 482), "七卷本奇幻武俠 · 封面繪圖／設計：阿尼默", font=f(HEI, 20), fill=(70, 56, 42))
    # right side notes
    x0 = 500
    d.line([(460, 84), (460, H - 76)], fill=(150, 120, 82), width=2)
    d.text((x0, 78), "引用原文（出版社／圖書館介紹）", font=f(HEI, 20), fill=RED)
    y = 120
    lines = [
        ("「仿古色澤質感，燙金書名字體，古樸與魔幻兼具。」", KAI, 30, INK),
        ("「每冊封面再現經典角色場景，又能彼此銜接，最終將連綴成宛如『奇幻版清明上河圖』的《大話山海經》萬里征妖典藏繪卷。」", SONG, 25, (44, 38, 30)),
        ("—— 台中市立圖書館／遠流／拾書所 書介摘要", HEI, 17, (108, 86, 58)),
    ]
    for t, fp, fs, col in lines:
        y = draw_para(d, (x0, y), t, f(fp, fs), col, W - x0 - 70, 11) + 22
    # takeaway band
    d.rounded_rectangle([x0, 512, W - 64, 602], radius=10, fill=(34, 36, 42))
    d.text((x0 + 20, 520), "给《精卫填海》的启发", font=f(HEIB, 19), fill=GOLD)
    draw_para(d, (x0 + 20, 548), "三集封面不做三张孤立海报：让「火塘 → 怒海 → 崖岸日出」连成一条长卷，三集拼起来才是一张完整的《精卫填海》图。", f(HEI, 18), WHITE, W - x0 - 114, 5)
    d.text((66, H - 46), "文字证据卡 · 未取到可公开复用的封面图，不用替代图冒充原作 · 图／文仅作学习研究", font=f(HEI, 15), fill=(100, 82, 58))
    out = BOARD / "09_郭筝_大话山海经_封面设计文字证据卡.jpg"
    im.save(out, quality=92)
    print("SAVED", out.name, im.size)


def ayan_board():
    W, H = 1640, 1220
    im = Image.new("RGB", (W, H), (245, 241, 232))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((46, 24), "阿盐《穿越山海经》｜公开报道配图 3 张", font=f(HEIB, 36), fill=WHITE)
    d.text((46, 76), "澎湃新闻·骨朵网络影视 2026-07-13 配图；非逐帧官方剧照。数据为报道口径：21分钟 / 单条最高1.6亿播放 / 点赞超400万 / 6天涨粉近60万", font=f(HEI, 18), fill=(215, 210, 195))
    # top screenshot
    p1 = COV / "05_阿盐_穿越山海经" / "阿盐_抖音第7集截图_373.7万赞.jpg"
    if p1.exists():
        im.paste(fit(Image.open(p1), 1500, 330, bg=(20, 20, 20)), (70, 146))
    d.text((74, 490), "① 抖音第7集页面截图：21:02、373.7 万赞（截图显示）", font=f(HEIB, 21), fill=INK)
    # two images
    p2 = COV / "05_阿盐_穿越山海经" / "阿盐_三大反骨仔_云端同框.jpg"
    p3 = COV / "05_阿盐_穿越山海经" / "阿盐_天吴化身_墨色巨兽.jpg"
    im.paste(fit(Image.open(p2), 730, 470), (70, 548))
    im.paste(fit(Image.open(p3), 730, 470), (838, 548))
    d.text((74, 1028), "② 三大反骨仔云端同框：红绫 / 白袍 / 金甲，熟人一眼认", font=f(HEIB, 21), fill=INK)
    d.text((842, 1028), "③ 天吴化身：多首人面、巨物压境、竖排墨书标题", font=f(HEIB, 21), fill=INK)
    draw_para(d, (74, 1076), "视觉要点：3D 国风角色 + 冷灰青蛮荒 + 朱红/旧金点睛；用国民熟脸带路，把《山海经》异兽做成视觉 Boss；人物越小，奇观越大。", f(HEI, 21), (55, 60, 66), 1480, 8)
    out = BOARD / "05_阿盐_穿越山海经_报道配图板.jpg"
    im.save(out, quality=88)
    print("SAVED", out.name, im.size)


def visual_script_board():
    W, H = 1600, 1960
    im = Image.new("RGB", (W, H), (245, 242, 233))
    d = ImageDraw.Draw(im)
    # header
    d.rectangle([0, 0, W, 260], fill=INK)
    d.text((64, 38), "《精卫填海》三集短视频", font=f(HEIB, 42), fill=WHITE)
    d.text((64, 100), "生图视觉脚本", font=f(XING, 92), fill=GOLD)
    d.text((780, 116), "一页板 v1.0", font=f(HEI, 32), fill=(220, 215, 200))
    d.text((780, 170), "海不退，她不归。", font=f(KAI, 44), fill=WHITE)
    d.text((1180, 192), "2026-12-22", font=f(HEI, 22), fill=(170, 165, 150))
    # section 1
    y = 292
    d.text((64, y), "01  三层画风 + 一层梗卡：画风是叙事距离，不是风格拼盘", font=f(HEIB, 29), fill=INK)
    cards = [
        ("A", "手绘岩彩", "被讲述的传说", ["宣纸底 / 矿物颗粒 / 飞白", "工笔重彩 / 金箔 / 留白", "火塘 · 渡口 · 壁画 · 回眸"], "约 60%", TEAL),
        ("B", "写实古风", "她记得的那一夜", ["35–85mm / 浅景深 / 湿发水珠", "青橙调 / 真实皮肤 / 炭灰", "回眸 · 手托石 · 父亲的手"], "15–20%", ORANGE),
        ("C", "3D 神话", "她成为的东西", ["羽毛 SSS / 体积光 / 流体", "深靛 + 朱红 + 旧金", "精卫 · 投石循环 · 金石日出"], "20–25%", INDIGO),
        ("P", "2D 梗卡", "让人笑的那一下", ["粗黑线 / 平涂 / 纸片 / 弹幕", "合同 · 考勤 · 步数 · 海鸥群", "每集 3–6 秒，不抢悲剧"], "插片", RED),
    ]
    cw, gap = 350, 24
    for i, (code, name, sub, bullets, pct, col) in enumerate(cards):
        x = 64 + i * (cw + gap)
        d.rounded_rectangle([x, y + 50, x + cw, y + 356], radius=16, fill=(255, 253, 246), outline=(218, 210, 193), width=2)
        d.rounded_rectangle([x, y + 50, x + cw, y + 104], radius=16, fill=col)
        d.rectangle([x, y + 82, x + cw, y + 104], fill=col)
        d.text((x + 20, y + 60), f"{code}  {name}", font=f(HEIB, 25), fill=WHITE)
        d.text((x + cw - 90, y + 64), pct, font=f(HEIB, 19), fill=WHITE)
        d.text((x + 20, y + 122), sub, font=f(KAI, 26), fill=col)
        yy = y + 168
        for b in bullets:
            d.text((x + 20, yy), "· " + b, font=f(HEI, 19), fill=(48, 52, 58))
            yy += 40
        d.text((x + 20, y + 316), f"精卫三集用法 →", font=f(HEI, 16), fill=(120, 110, 95))
    # section 2 palette
    y2 = 700
    d.text((64, y2), "02  四主色 + 辅助色（设计近似值，用于统一，不是从参考图取样）", font=f(HEIB, 29), fill=INK)
    pal = [
        ("朱砂红", "#B63A2E", RED), ("石青", "#2E6B7A", TEAL), ("深靛", "#102A43", INDIGO),
        ("旧金", "#C9A35A", GOLD), ("墨黑", "#14161A", INK), ("宣纸", "#E8DCC3", (232, 220, 195)),
        ("炭火橙", "#D9773C", ORANGE), ("海雾蓝", "#8AA6B2", MIST), ("暖白", "#F5ECD9", (245, 236, 217)),
    ]
    sw = 140
    for i, (n, hx, c) in enumerate(pal):
        x = 64 + i * 162
        d.rounded_rectangle([x, y2 + 54, x + 140, y2 + 174], radius=12, fill=c, outline=(190, 180, 160), width=1)
        lab = WHITE if sum(c) < 420 else INK
        d.text((x + 12, y2 + 150), hx, font=f(HEI, 16), fill=lab)
        d.text((x + 2, y2 + 184), n, font=f(HEIB, 20), fill=INK)
    # section 3 color script
    y3 = 940
    d.text((64, y3), "03  三集色彩脚本：从火到海，再到天光", font=f(HEIB, 29), fill=INK)
    scripts = [
        ("第①集  火 · 海", "从好笑到心疼", [("火塘暖橙", ORANGE), ("渡口暮金", GOLD), ("风暴墨青", (33, 67, 76)), ("海底深靛", INDIGO), ("石心旧金", GOLD)]),
        ("第②集  羽 · 石", "从萌到肃穆", [("晨青", (100, 150, 150)), ("午蓝", TEAL), ("暮金", GOLD), ("火塘橙", ORANGE), ("海底星金", (177, 145, 86))]),
        ("第③集  日 · 人", "从困惑到余味", [("冷雾蓝", MIST), ("壁画赭", (156, 118, 78)), ("朱红披风", RED), ("破晓金", GOLD), ("暖白", (245, 236, 217))]),
    ]
    yy = y3 + 52
    for title, mood, chips in scripts:
        d.text((64, yy + 8), title, font=f(HEIB, 25), fill=INK)
        d.text((64, yy + 46), mood, font=f(KAI, 22), fill=(105, 95, 82))
        x = 430
        for name, col in chips:
            d.rounded_rectangle([x, yy, x + 214, yy + 78], radius=10, fill=col)
            lab = WHITE if sum(col) < 430 else INK
            d.text((x + 12, yy + 46), name, font=f(HEI, 20), fill=lab)
            x += 230
        yy += 106
    # section 4 covers
    y4 = 1290
    d.text((64, y4), "04  三集封面：一张封面只讲一个矛盾（9:16 竖版为主）", font=f(HEIB, 29), fill=INK)
    covers = [
        ("①", "这姑娘说走就走，\n海却说吞就吞", "红衣小人 × 墨色巨浪", "人小海大，浪头如黑纸压下来；红发带飞出画面。", RED),
        ("②", "东海的钉子户：\n一只鸟，工期一万年", "小黑鸟 × 一石 × 整片海", "鸟小，海大，石头一点旧金；大字标题做「工牌」感。", GOLD),
        ("③", "海没被填平，\n但她赢了", "红披风 × 灰石 × 一线光", "崖上背影与远海；海面仍是海，只给天亮，不给「填平」。", TEAL),
    ]
    for i, (num, title, sub, desc, col) in enumerate(covers):
        x = 64 + i * 494
        d.rounded_rectangle([x, y4 + 56, x + 466, y4 + 318], radius=16, fill=(255, 253, 246), outline=(218, 210, 193), width=2)
        d.rectangle([x, y4 + 56, x + 10, y4 + 318], fill=col)
        d.text((x + 28, y4 + 70), num, font=f(XING, 54), fill=col)
        for k, line in enumerate(title.split("\n")):
            d.text((x + 100, y4 + 70 + k * 40), line, font=f(HEIB, 27), fill=INK)
        d.text((x + 28, y4 + 176), sub, font=f(KAI, 26), fill=col)
        draw_para(d, (x + 28, y4 + 218), desc, f(HEI, 18), (64, 68, 72), 410, 5)
    # footer motif + notes
    y5 = 1650
    d.rounded_rectangle([64, y5, W - 64, y5 + 220], radius=16, fill=(30, 33, 39))
    d.text((90, y5 + 18), "05  贯穿三集的三个物证", font=f(HEIB, 24), fill=GOLD)
    d.text((90, y5 + 66), "红发带：父亲系 → 风暴撕裂 → 化冠羽/回岸 → 阿岚披上红披风", font=f(HEI, 23), fill=WHITE)
    d.text((90, y5 + 108), "石：掌心燧石 → 嘴里灰石 → 海底星场 → 阿岚手里的普通灰石", font=f(HEI, 23), fill=WHITE)
    d.text((90, y5 + 150), "壁画：前四格（风暴/女娃/吞舟/化羽）→ 第五格（掷石）→ 第六格留给看画的人", font=f(HEI, 23), fill=WHITE)
    draw_para(d, (64, H - 70), "排版与字幕在后期完成，AI 图内不生成任何汉字。封面标题为工作稿，可在不改主矛盾的前提下做 A/B。完整依据见 03_精卫填海三集_生图逻辑内化.md 与 04_精卫填海三集_提示词库.md。", f(HEI, 16), (110, 102, 90), W - 128, 4)
    out = BOARD / "精卫三集_生图视觉脚本_一页板.jpg"
    im.save(out, quality=90)
    print("SAVED", out.name, im.size)


if __name__ == "__main__":
    guozheng_card()
    ayan_board()
    visual_script_board()
