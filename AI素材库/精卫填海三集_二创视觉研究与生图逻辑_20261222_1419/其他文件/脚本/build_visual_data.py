# -*- coding: utf-8 -*-
"""把 B 站元数据 + 人工整理参考 + Liblib 模型 + 文学 IP 合成视觉参考总表。"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent.parent
DATA = TASK / "其他文件" / "数据"
META = json.loads((DATA / "bili_curated_meta.json").read_text(encoding="utf-8"))
LOG = json.loads((DATA / "frame_extract_log.json").read_text(encoding="utf-8"))
BY_BV = {x["bvid"]: x for x in META}
BOARD_BY_BV = {
    r["bvid"]: f"图片/风格板/抽帧总览_{r['group']}_{r['bvid']}.jpg"
    for r in LOG
    if r.get("frames")
}


def fmt_wan(n):
    if n is None:
        return "—"
    if n >= 10000:
        return f"{n / 10000:.1f} 万"
    return f"{n:,}"


def bili(bvid, **over):
    m = dict(BY_BV[bvid])
    has_board = bvid in BOARD_BY_BV
    rec = {
        "id": f"B-{len(out)+1:02d}",
        "group": m["group"],
        "role": m["role"],
        "flag": "边界" if "边界" in m["role"] else ("同题" if ("同题" in m["role"] or "同题" in m["group"]) else "核心"),
        "title": m["title"],
        "author": m["author"],
        "platform": "Bilibili",
        "date": m["date"],
        "metrics": f"B站 {fmt_wan(m.get('like'))} 赞 · {fmt_wan(m.get('play'))} 播放 · {m.get('duration')}",
        "url": m.get("url", f"https://www.bilibili.com/video/{bvid}/"),
        "image": m["cover_local"],
        "board": BOARD_BY_BV.get(bvid),
        "why": m["why"],
        "takeaway": m["takeaway"],
        "tags": m["tags"],
        "bdvid": bvid,
        "source_note": m.get("source_note", "B站视频页公开元数据（2026-12-22 抓取）"),
    }
    rec.update(over)
    return rec


out = []

# ---------------- 01 我是不白吃 ----------------
out.append(bili("BV1xYkgYJEJm", id="V-01"))
out.append(bili("BV1jz42117Gr", id="V-02"))
out.append({
    "id": "V-03", "group": "01_我是不白吃", "role": "图书封面（同题卷）", "flag": "核心",
    "title": "《不白吃漫话山海经：北山经》封面（含《精卫填海》）",
    "author": "我是不白吃 著 · 湖南文艺出版社 / 博集天卷", "platform": "豆瓣读书", "date": "2024-03",
    "metrics": "豆瓣 7.5（104 人评价）· 同题卷",
    "url": "https://book.douban.com/subject/36818238/",
    "image": "图片/参考封面/01_我是不白吃/不白吃漫话山海经_北山经_豆瓣封面.jpg",
    "board": None,
    "why": "正好是包含《精卫填海》的《北山经》卷：亮黄+青绿+大眼萌主视觉，说明同一 IP 可以把精卫收编进“吃货探险”的合家欢框架；但封面上看不到原典的“状如乌”，这是我们可以补上的空隙。",
    "takeaway": "学它“黄色角色+巨字标题+夸张表情”的货架识别；不学把精卫变成五彩大鸟。我们的精卫保留“乌黑小身体+文首旧金纹+短白喙+赤足”。",
    "tags": ["图书封面", "合家欢", "高饱和", "北山经"],
})
out.append({
    "id": "V-04", "group": "01_我是不白吃", "role": "同题正片（低幼2D参照）", "flag": "核心",
    "title": "《不白吃话山海经》第7集《精卫与大海的环保之约》",
    "author": "我是不白吃 / 优酷少儿", "platform": "优酷", "date": "2025-01-01",
    "metrics": "优酷正片页；无公开点赞。豆瓣短评：“画风比较低幼向，但内容是值得一看的”",
    "url": "https://v.youku.com/v_show/id_XNjQ0Nzc1ODkzNg==.html",
    "image": "图片/参考封面/01_我是不白吃/不白吃话山海经_第7集_优酷封面.jpg",
    "board": None,
    "why": "直接同题的低幼 2D 案例：精卫是一只蓝粉大鸟，在海边奔跑。它降低理解门槛，也暴露风险——颜色与体型偏“鹦鹉/凤凰”，离“状如乌、白喙、赤足”的原典很远。",
    "takeaway": "学可爱度，不学五彩鸟。精卫的“乌黑身体”是区别所有同题作品的第一识别点，只把朱红、旧金用在冠羽、翼缘和石头上。",
    "tags": ["同题", "低幼2D", "精卫造型", "原典偏差"],
})

# ---------------- 02 无聊的无桥 ----------------
for bv in ["BV1ih411o7SF", "BV1DE411d7NC", "BV19U4y1t7Jz", "BV1LZ4y1x7rP"]:
    out.append(bili(bv))

# ---------------- 03 柒叶 ----------------
for bv in ["BV1Vi421U7yU", "BV1hm421j7es", "BV162421Z7bm", "BV1XCu4zgEdd"]:
    out.append(bili(bv))

# ---------------- 04 栖光 ----------------
out.append({
    "id": "V-13", "group": "04_栖光_天宫之约", "role": "核心画面（媒体报道配图）", "flag": "核心",
    "title": "栖光「天宫」系列 · 云海长廊与月夜",
    "author": "栖光（陈爱军）· AI TOP100 拆解文章配图", "platform": "AI TOP100（转引）", "date": "2026-08-07",
    "metrics": "《天宫之约》34s：据新浪 2026-08-14 报道抖音 428 万+赞、海外 540 万+浏览；可灵AI 微博称近 7000 万播放、超 400 万赞",
    "url": "https://www.aitop100.cn/infomation/details/34417.html",
    "image": "图片/参考封面/04_栖光_天宫之约/栖光_天宫_云海长廊月夜.png",
    "board": "图片/风格板/抽帧总览_04_栖光_天宫之约_BV1MZG36jEev.jpg",
    "why": "低饱和蓝灰与象牙白打底，朱红只点人物；左侧巨柱+红墙做“框中框”，斜向长廊与月亮把视线送往深处宫阙；人物只给背影，建筑与天空占九成。",
    "takeaway": "用于第一集“东海”或第三集“崖岸”的大远景：让海与天先像“不属于人间”的巨大空间，人只留一个小背影；封面/首帧可以把人物压到画面高度 1/10 以下。",
    "tags": ["最大远景", "云海", "低饱和", "框中框", "小人物"],
})
out.append({
    "id": "V-14", "group": "04_栖光_天宫之约", "role": "核心画面（媒体报道配图）", "flag": "核心",
    "title": "栖光「天宫」系列 · 崖松、白袍与云瀑",
    "author": "栖光（陈爱军）· AI TOP100 拆解文章配图", "platform": "AI TOP100（转引）", "date": "2026-08-07",
    "metrics": "同上；同系列视觉样本，不单独计播放",
    "url": "https://www.aitop100.cn/infomation/details/34417.html",
    "image": "图片/参考封面/04_栖光_天宫之约/栖光_天宫_崖松白袍云瀑.png",
    "board": "图片/风格板/封面总览_04_栖光_天宫之约.jpg",
    "why": "巨松从右下压进画面、白袍背影靠在右下三分之一，云瀑从平台边缘垂直落下；松针细、石面粗糙、云海绵软三种质感同框。",
    "takeaway": "把这个构图翻译成精卫三集：第一集“小舟—巨浪”是海版框中框；第三集“崖松—阿岚—远海”是山版框中框。一根斜枝/一块崖石就够，不要堆满。",
    "tags": ["前景框景", "巨松", "云瀑", "背影", "留白"],
})
out.append({
    "id": "V-15", "group": "04_栖光_天宫之约", "role": "过程证据（提示词截图）", "flag": "过程",
    "title": "栖光「天宫」创作界面截图：巨物尺度的写法",
    "author": "AI TOP100 文章所附生成界面截图", "platform": "AI TOP100", "date": "2026-08-07",
    "metrics": "截图可见两段提示词：英文空间/材质/镜头 + 中文“天宫巨物尺度”比例",
    "url": "https://www.aitop100.cn/infomation/details/34417.html",
    "image": "图片/参考封面/04_栖光_天宫之约/栖光_创作界面_提示词截图.png",
    "board": None,
    "why": "中文提示词把“巨物感”写成可验证的数字：主柱直径≈5–10 位仙人身高、柱高≈40–80 位仙人、门洞≈20–50 位仙人；每张图至少四种尺度证据：画外延伸、人物与柱门悬殊、重复构件到消失点、人物周围 10–30 倍身长的空旷。",
    "takeaway": "写“大”别只写“宏大”：改成可数比例——“浪高约为木舟的 20 倍”“人物仅占画面高度 1/12”“宫柱高约 40 个精卫身长”。这就是可直接搬进精卫生图 prompt 的“尺度证据法”。",
    "tags": ["提示词", "巨物尺度", "可执行比例", "过程证据"],
})
out.append(bili(
    "BV1MZG36jEev", id="V-16",
    metrics="B站转载 576 赞 · 7,092 播放（非原爆款）；原片《天宫之约》数据见 V-13",
    source_note="B站转载样本：标题与画面可参考，数据不代表原爆款；原片出自抖音/可灵",
))

# ---------------- 05 阿盐 ----------------
out.append({
    "id": "V-17", "group": "05_阿盐_穿越山海经", "role": "核心参考（报道截图）", "flag": "核心",
    "title": "《穿越山海经》第7集 · 抖音页面截图（373.7 万赞）",
    "author": "阿盐（原创）/ 骨朵网络影视 报道配图", "platform": "澎湃新闻 · 骨朵网络影视", "date": "2026-07-13",
    "metrics": "截图 373.7 万赞、21:02；报道：单条最高 1.6 亿播放、点赞超 400 万；6 天涨粉近 60 万（新榜 2026-09-01）",
    "url": "https://m.thepaper.cn/newsDetail_forward_33571519",
    "image": "图片/参考封面/05_阿盐_穿越山海经/阿盐_抖音第7集截图_373.7万赞.jpg",
    "board": "图片/风格板/05_阿盐_穿越山海经_报道配图板.jpg",
    "why": "报道口径：21 分钟 AI 动画，单条最高 1.6 亿播放、点赞超 400 万，6 天涨粉近 60 万；一人约三个月完成。它的核心不是“更快”，是“用熟脸带路 + 把异兽做成 Boss 关卡”。",
    "takeaway": "三集没有三十分钟，也请不起‘三大反骨仔’；我们的“熟脸”是成语本身。第一秒就把“精卫填海”四个字变成画面：红衣少女、巨浪、小黑鸟、石头。",
    "tags": ["21分钟", "熟人带路", "异兽Boss", "AI长片"],
})
out.append({
    "id": "V-18", "group": "05_阿盐_穿越山海经", "role": "核心参考（角色配色）", "flag": "核心",
    "title": "三大反骨仔云端同框：红绫 / 白袍 / 金甲",
    "author": "阿盐（原创）/ 骨朵网络影视 报道配图", "platform": "澎湃新闻 · 骨朵网络影视", "date": "2026-07-13",
    "metrics": "同一作品报道配图（原片单条最高 1.6 亿播放 / 400 万+赞）",
    "url": "https://m.thepaper.cn/newsDetail_forward_33571519",
    "image": "图片/参考封面/05_阿盐_穿越山海经/阿盐_三大反骨仔_云端同框.jpg",
    "board": "图片/风格板/05_阿盐_穿越山海经_报道配图板.jpg",
    "why": "哪吒=朱红+红绫+金圈，杨戬=白袍银甲，悟空=旧金甲+长翎；三人并排就能读，不靠字幕。人物面孔偏写实、服装偏国风幻想，站在白灰云海里，红/白/金各占一块。",
    "takeaway": "三集人物也要“一色一剪影”：女娃=朱红+红发带；炎帝=炭黑+火橙；阿岚=灰蓝+半截红；舟伯=旧赭+墨。观众在 0.5 秒内靠颜色就能认人。",
    "tags": ["角色配色", "三人同框", "国风3D", "剪影识别"],
})
out.append({
    "id": "V-19", "group": "05_阿盐_穿越山海经", "role": "核心参考（异兽奇观）", "flag": "核心",
    "title": "天吴化身：多首人面、巨物压境、竖排墨书标题",
    "author": "阿盐（原创）/ 骨朵网络影视 报道配图", "platform": "澎湃新闻 · 骨朵网络影视", "date": "2026-07-13",
    "metrics": "同一作品报道配图（原片单条最高 1.6 亿播放 / 400 万+赞）",
    "url": "https://m.thepaper.cn/newsDetail_forward_33571519",
    "image": "图片/参考封面/05_阿盐_穿越山海经/阿盐_天吴化身_墨色巨兽.jpg",
    "board": "图片/风格板/05_阿盐_穿越山海经_报道配图板.jpg",
    "why": "“八首人面”被做成从鬃毛里冒出来的多张脸；巨兽占九成画面，底部只有两个小人做尺度；冷灰青烟尘里点一点旧金与暗红；左上是黑墨竖排书法“天吴化身”。",
    "takeaway": "精卫的“反派”不是怪兽，是海：把海做成“巨物 + 黑纸合拢 + 没有脸”，用巨物尺度而非怪物化。异兽名称竖排书法可借给“东海”“发鸠山”“精卫”等章节题字。",
    "tags": ["异兽", "八首人面", "巨物尺度", "竖排书法", "冷灰青"],
})

# ---------------- 06 AI疯人院 ----------------
out.append(bili(
    "BV1CDkszYEqm", id="V-20",
    metrics="B站 4,738 赞 · 450,107 播放 · 11:51；其《山海经》系列 75 分钟全网播放近 1 亿（2025-01-23 报道）",
    why="《西游记·第四集 寻仙求道》：450,107 播放、4,738 赞、11:51 长片。AI 疯人院（冯彬）以超写实奇幻、电影级空镜和大量手绘重绘著称；其《山海经》纪录片 75 分钟全网播放近 1 亿，第 4 集登 B 站热门榜首。",
    source_note="B站视频页 + 经济观察报/南方+ 2025-01-30 报道 + 扬子晚报 2024-08-30 报道",
))
out.append({
    "id": "V-21", "group": "06_AI疯人院", "role": "抽帧参考（写实层）", "flag": "核心",
    "title": "孙悟空侧脸 · 写实层抽帧（435.5s）",
    "author": "AI疯人院（冯彬）", "platform": "Bilibili", "date": "2026-12-04",
    "metrics": "来自 V-20 11:51 正片 · 435.5 秒",
    "url": "https://www.bilibili.com/video/BV1CDkszYEqm/",
    "image": "图片/参考帧/06_AI疯人院/BV1CDkszYEqm_f07.jpg",
    "board": "图片/风格板/抽帧总览_06_AI疯人院_BV1CDkszYEqm.jpg",
    "why": "斗笠侧脸：毛发、汗光、风吹发丝、粗布纤维像实拍；背景压成暗雷云，人物占一侧，留出情绪空间。全片不是靠“清晰度”，而是靠材质、光和“真在那里”的体感。",
    "takeaway": "我们的“写实古风层”只给女娃记忆的 2–3 个镜头：回眸、手托石、父亲的手。别全片超写实；每张关键帧预留手绘修正工时。",
    "tags": ["超写实", "毛发", "侧脸", "电影感", "写实层"],
})
out.append({
    "id": "V-22", "group": "06_AI疯人院", "role": "抽帧参考（空镜/场景）", "flag": "核心",
    "title": "青绿山水瀑布空镜（503.3s）",
    "author": "AI疯人院（冯彬）", "platform": "Bilibili", "date": "2026-12-04",
    "metrics": "来自 V-20 11:51 正片 · 503.3 秒",
    "url": "https://www.bilibili.com/video/BV1CDkszYEqm/",
    "image": "图片/参考帧/06_AI疯人院/BV1CDkszYEqm_f08.jpg",
    "board": "图片/风格板/抽帧总览_06_AI疯人院_BV1CDkszYEqm.jpg",
    "why": "苔石、松、瀑布、雾气分出前中后景，像自然纪录片而不是游戏 CG；绿是灰绿、蓝是灰蓝，饱和压低，靠水汽和逆光提气。",
    "takeaway": "发鸠山的场景不要“游戏场景感”：有苔的石头、湿润的树干、火的烟、山顶的雾。少叠“仙气光效”，多给空气和湿度。",
    "tags": ["空镜", "青绿山水", "瀑布", "纪录片感", "氛围"],
})

# ---------------- 07 AI咒术师（同赛道参照） ----------------
out.append(bili("BV1KwxYzHE4w"))
out.append(bili("BV1ujLwz5Esi"))
out.append(bili("BV1NcuA6kEut"))

# ---------------- 08 同题高赞观察 ----------------
for bv in ["BV1Hy411q7p6", "BV1RV411C78X", "BV1W4es6hEAd", "BV1MK3g6uENv", "BV1WQdoBgEXP", "BV1RzQmBQEKo"]:
    out.append(bili(bv))

# ---------------- 09 文学 IP 视觉 ----------------
out.append({
    "id": "V-31", "group": "09_文学IP视觉", "role": "文学 IP 封面", "flag": "文学",
    "title": "酒九《山海异闻录》封面：红米色群像 + 黑墨大字",
    "author": "酒九 著 / 江苏凤凰文艺出版社", "platform": "豆瓣读书", "date": "2018-04",
    "metrics": "豆瓣 6.4 · 2018 年长篇小说 · 非视频作品",
    "url": "https://book.douban.com/subject/30171102/",
    "image": "图片/参考封面/03_酒九_山海异闻录/酒九_山海异闻录_豆瓣封面.jpg",
    "board": None,
    "why": "奶油底色 + 一条正红竖带 + 黑墨书法大字；四周是古风人物与圆眼异兽的群像，祥云以金线勾边。它把“山海经”从恐怖/史料，翻译成“暖萌、可亲近的青春读物”。",
    "takeaway": "酒九教的是“让神怪先可爱、可亲近”。三集里可把“红发带、燧石、灰石”等道具做成群像封面里的暖色小亮点；但不要把女娃画成恋爱偶像，故事底色仍是悲壮。",
    "tags": ["群像", "红米色", "黑墨书法", "暖萌", "祥云"],
})
out.append({
    "id": "V-32", "group": "09_文学IP视觉", "role": "文学 IP 封面设计（文字证据卡）", "flag": "文学",
    "title": "郭筝《大话山海经》封面设计：七卷连缀成“奇幻版清明上河图”",
    "author": "郭筝 著 / 阿尼默 绘图·设计 / 远流出版", "platform": "出版社·图书馆书介（文字证据）", "date": "2018–2019",
    "metrics": "七卷本长篇奇幻武侠；未取到可公开复用封面图；无视频数据",
    "url": "https://webpac.taichung.gov.tw/bookDetail/855156?domain=32",
    "image": "图片/风格板/09_郭筝_大话山海经_封面设计文字证据卡.jpg",
    "board": None,
    "why": "据台中市立图书馆/远流/拾书所书介：阿尼默绘图并设计封面，“仿古色泽质感，烫金书名字体，古朴与魔幻兼具”；每册封面再现经典角色场景、彼此衔接，最终连缀成《大话山海经》万里征妖典藏绘卷。",
    "takeaway": "三集封面不要做三张孤立海报：第一集火塘与海、第二集小鸟与石、第三集崖岸与日出，三张并排能连成一条“从火到天光”的长卷。三集拼起来才是一张完整的精卫图。",
    "tags": ["长卷", "群像", "烫金", "仿古", "系列封面"],
})

# ---------------- 10 LiblibAI ----------------
liblib = [
    {
        "id": "L-01", "title": "北邦｜F.1 山海猎奇_新中式3D奇幻", "author": "北邦（LiblibAI）",
        "metrics": "页面 151.5k 浏览 · 281 赞 · v1.0（2025-02-12 首发 / 2025-09-17 更新）",
        "url": "https://www.liblib.art/modelinfo/b13f73e964cd44988a412c7d3bed1951",
        "image": "图片/参考封面/LiblibAI/北邦_山海猎奇_新中式3D奇幻.png",
        "why": "黑蓝底上一头只露半身的巨兽：荧光青蓝斑纹、朱红焰云、荧光绿烟；底边一行极小的人类/军阵做尺度尺；英文字标+杂志封面排版。新中式奇幻+当代潮流插画色。",
        "takeaway": "可借给“东海异兽/高概念彩蛋/特效概念海报”：巨物局部+荧光点睛+极小的人物。主片不要整段用霓虹绿，会抢走“岩彩”的根。",
        "tags": ["新中式3D", "荧光青蓝", "巨物局部", "杂志封面", "会员可商用"],
        "license": "页面标注“会员可商用”；使用时仍以模型页最新条款为准",
    },
    {
        "id": "L-02", "title": "塔塔丨绮绘山海经 工笔插画", "author": "塔塔呀（LiblibAI）",
        "metrics": "页面 10.9k 浏览 · 16 赞 · v1.0（2025-05-31）",
        "url": "https://www.liblib.art/modelinfo/541c93c626cf43d5be2201c4c34e509e",
        "image": "图片/参考封面/LiblibAI/塔塔_绮绘山海经_工笔插画.png",
        "why": "工笔金线+青绿发髻+金饰+玉白肌肤；一半是黑面金冠的佛/神像，一半是青发金花的神女；云纹、背光、局部留白。作者建议分辨率 1096×1360、LoRA 0.8、CFG 3.5。",
        "takeaway": "最适合“手绘岩彩/壁画”层的参考：女娃回眸、壁画里的女娃/海神祠、片尾神仙气。借其细线、金箔、青绿+朱红；不要照搬成网红仙女脸。",
        "tags": ["工笔", "青绿金线", "神女", "壁画感", "会员可商用"],
        "license": "页面标注“会员可商用”；作者说明为自然语言插画描述词",
    },
    {
        "id": "L-03", "title": "起风了ai｜山海经异兽集（含“精卫”示例）", "author": "起风了ai（LiblibAI）",
        "metrics": "页面 16.7k 浏览 · 70 赞 · v18（2025-01-12 首发 / 2025-09-18 更新）",
        "url": "https://www.liblib.art/modelinfo/5a3f66448fe2436fb18ac71910430486",
        "image": "图片/参考封面/LiblibAI/起风了ai_山海经异兽集.png",
        "why": "橙红金羽的大鸟立于青蓝山水之间，云、瀑布、岩壁全在；羽毛是层层发光的三维笔触，色彩饱和但主体清晰。模型页文字直接以“精卫衔石子、海浪细线”为示例。",
        "takeaway": "给 3D 精卫的羽色/飞行姿态作参考：暖橙金只放在冠羽、翼缘和逆光，主体仍然是乌蓝黑；白喙、赤足不可丢。别被它带成凤凰/大鹏。",
        "tags": ["3D异兽", "橙红金羽", "青蓝山水", "精卫", "会员可商用"],
        "license": "页面标注“会员可商用”；请以模型页最新条款为准",
    },
    {
        "id": "L-04", "title": "小皮小皮｜中式旷野之境 国风插画 场景", "author": "小皮小皮（LiblibAI）",
        "metrics": "页面 3.5k 浏览 · 128 赞 · v1.0（2023-09-15 首发 / 2024-11-27 更新）",
        "url": "https://www.liblib.art/modelinfo/37d43581a3144cbf858bd2a1bc455123",
        "image": "图片/参考封面/LiblibAI/小皮小皮_中式旷野之境_国风场景.png",
        "why": "左图：月夜、云海、墨龙、楼阁、孤客背影，几乎只有黑灰+月金；右图：青绿荷塘远山，大面积留白，湿水粉/水墨质感。作者称“简洁、富有美学、大留白”，可试金箔/岩彩。",
        "takeaway": "最适合发鸠山夜景、片头/片尾留白、海底空镜的“呼吸感”：给画面留 40–60% 空白，云与海是留白，不是贴图。",
        "tags": ["水墨", "大留白", "湿水粉", "月夜", "青绿"],
        "license": "页面未见统一商用徽标，使用前以模型页条款为准",
    },
    {
        "id": "L-05", "title": "AI训练魔法师椰冬｜敦煌飞天岩彩插画竖版", "author": "AI训练魔法师椰冬（LiblibAI）",
        "metrics": "页面 1.9k 浏览 · 63 赞 · v1.0（2023-09-28 首发 / 2024-11-27 更新）",
        "url": "https://www.liblib.art/modelinfo/0c435ad673f84758aae1872ff0dec312",
        "image": "图片/参考封面/LiblibAI/AI训练魔法师椰冬_敦煌飞天岩彩插画.png",
        "why": "白底/黑底两版飞天：金线勾云、青绿飘带、朱砂衣裙、圆形背光；人物比例修长、动作如舞。把“岩彩”做成现代插画，不脏不土。",
        "takeaway": "借“青绿飘带+朱红衣裙+金线+圆光”的四色关系，用于女娃化羽、红发带飘动、壁画神像；作者声明商用需联系授权，不能直接商用。",
        "tags": ["敦煌", "岩彩", "金线", "青绿朱红", "商用需授权"],
        "license": "作者声明：商业用途需联系作者；不得直接售卖生成图；仅作研究参考",
    },
]
for m in liblib:
    out.append({
        "id": m["id"], "group": "10_LiblibAI生图模型", "role": "生图模型参考", "flag": "模型",
        "title": m["title"], "author": m["author"], "platform": "LiblibAI", "date": "见指标",
        "metrics": m["metrics"], "url": m["url"], "image": m["image"], "board": None,
        "why": m["why"], "takeaway": m["takeaway"], "tags": m["tags"],
        "source_note": "LiblibAI 模型页（Chrome 实访，2026-12-22）；页面上方数据会随时间变化。许可：" + m["license"],
    })

assert len(out) == 38, len(out)
(DATA / "visual_refs_final.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
with open(DATA / "视觉参考清单.csv", "w", encoding="utf-8-sig", newline="") as fp:
    w = csv.writer(fp)
    w.writerow(["id", "分组", "角色", "标题", "作者", "平台", "日期", "数据/指标", "链接", "本地图", "拆解", "可迁移做法", "标签"])
    for r in out:
        w.writerow([r["id"], r["group"], r["role"], r["title"], r["author"], r["platform"], r["date"], r["metrics"], r["url"], r["image"], r["why"], r["takeaway"], " ".join(r["tags"])])
print("total", len(out))
from collections import Counter
print(Counter(r["group"] for r in out))
print("flags", Counter(r["flag"] for r in out))
