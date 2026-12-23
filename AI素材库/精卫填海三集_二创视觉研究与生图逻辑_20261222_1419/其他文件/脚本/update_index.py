# -*- coding: utf-8 -*-
"""在 素材库索引.html 增量加入「视觉二创」页签；保留原有全部页签与数据。"""
import html
import json
import shutil
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent.parent
ROOT = TASK.parent
INDEX = ROOT / "素材库索引.html"
BACKUP = TASK / "其他文件" / "备份" / "素材库索引_改动前_含声音方案_20261222_1455.html"
DATA = json.loads((TASK / "其他文件" / "数据" / "visual_refs_final.json").read_text(encoding="utf-8"))
PREFIX = TASK.name + "/"

BACKUP.parent.mkdir(parents=True, exist_ok=True)
if not BACKUP.exists():
    shutil.copy2(INDEX, BACKUP)

s = INDEX.read_text(encoding="utf-8")
assert 'id="panel-visual"' not in s, "visual panel already exists"


def esc(x):
    return html.escape(str(x), quote=True)


def local(p):
    return PREFIX + p.replace("\\", "/")


GROUPS = [
    ("01_我是不白吃", "01 我是不白吃", "低幼 2D 的合家欢 + 熟脸锚点；同题第 7 集是“可爱但偏离原典”的反向提醒"),
    ("02_无聊的无桥", "02 无聊的无桥", "数据说书：Excel 表、黑底资料卡、表情包拼贴封面"),
    ("03_柒叶Qiye", "03 柒叶Qiye", "古装 cos 怼脸 + 固定“假如神仙…”封面句式 + 一人多角靠服色区分"),
    ("04_栖光_天宫之约", "04 栖光（陈爱军）·《天宫之约》", "34 秒天宫：巨物尺度证据法、框中框、留白、低饱和 + 一点红"),
    ("05_阿盐_穿越山海经", "05 阿盐 ·《穿越山海经》", "21 分钟、单条最高 1.6 亿播放：熟人带路、异兽 Boss、一色一剪影"),
    ("06_AI疯人院", "06 AI疯人院（冯彬）", "超写实纪录片感：毛发、水汽、苔石；70% 手绘重置；只借写实层"),
    ("07_AI咒术师", "07 AI咒术师 · 同赛道参照", "本人原片因抖音登录未核到；以下 3 张是 B 站同赛道样本（非本人）"),
    ("08_同题高赞观察", "08 同题高赞观察（含边界样本）", "同题 AI 叙事 / 剪纸皮影 / 观点向；2 张鬼畜向只作边界，不进正向主参考"),
    ("09_文学IP视觉", "09 文学 IP 视觉：郭筝 · 酒九", "郭筝=七卷可拼接成长卷；酒九=红米色群像；两位是小说家，不是视频博主"),
    ("10_LiblibAI生图模型", "10 LiblibAI 生图模型", "5 个实访模型：工笔、异兽、旷野、岩彩、新中式 3D；许可逐页写清"),
]

FLAG_LABEL = {
    "核心": "核心参考",
    "同题": "同题参考",
    "边界": "边界样本",
    "模型": "生图模型",
    "文学": "文学 IP",
    "过程": "过程证据",
}
FLAG_CLASS = {"核心": "", "同题": " same", "边界": " edge", "模型": " model", "文学": " lit", "过程": " proc"}
CONTAIN_KEYS = ["LiblibAI", "酒九", "北山经", "优酷", "抖音第7集", "郭筝"]


def card(r):
    img = local(r["image"])
    thumb_cls = " contain" if any(k in r["image"] for k in CONTAIN_KEYS) else ""
    flag = r.get("flag", "核心")
    bcls = "vbadge" + FLAG_CLASS.get(flag, "")
    label = FLAG_LABEL.get(flag, "参考")
    board_html = ""
    if r.get("board"):
        board_html = f'<a href="{esc(local(r["board"]))}" target="_blank">抽帧总览</a>'
    tags = "".join(f"<span>#{esc(t)}</span>" for t in r.get("tags", []))
    take = esc(r.get("takeaway", ""))
    return f'''<article class="vcard{' edge' if flag == '边界' else ''}">
 <a class="vthumb" href="{esc(img)}" target="_blank"><img loading="lazy" class="{thumb_cls.strip()}" src="{esc(img)}" alt="{esc(r['title'])}"><span class="{bcls}">{esc(label)}</span><span class="vnum">{esc(r['id'])}</span></a>
 <div class="vbody">
  <h4 class="vtitle">{esc(r['title'])}</h4>
  <div class="vmeta">{esc(r['author'])} · {esc(r['platform'])} · {esc(r['date'])}</div>
  <div class="vmetrics">{esc(r['metrics'])}</div>
  <p class="vwhy">{esc(r['why'])}</p>
  <div class="vtake"><b>怎么用｜</b>{take}</div>
  <div class="vtags">{tags}</div>
 </div>
 <div class="vfoot"><a href="{esc(img)}" target="_blank">本地图</a>{board_html}<a class="sp" href="{esc(r['url'])}" target="_blank">原链接 ↗</a></div>
</article>'''


DOCS = [
    ("00", "任务反向整理：我到底让你干什么", "从最终交付倒推角色、任务、红线与验收", "00_任务反向整理_我到底要干什么.md"),
    ("01", "素材库现状体检 & 本轮扩建方案", "原库 121 视频 + 12 配乐 + 声音方案；缺“视觉 / 生图”页签；本轮增量说明", "01_素材库现状体检_与_本轮扩建方案.md"),
    ("02", "十组对标 · 视觉风格拆解", "每组：图细节 → 为什么抓人 → 我们怎么用 → 不照搬什么", "02_十组对标_视觉风格拆解.md"),
    ("03", "生图逻辑内化（Visual Bible）", "三层画风 + 梗卡、角色卡、色盘、构图、三集逐镜生图表、质检", "03_精卫填海三集_生图逻辑内化.md"),
    ("04", "提示词库 P01–P20", "封面 / 关键帧 / 梗卡：中英提示词 + 负面词 + 模型参数", "04_精卫填海三集_提示词库.md"),
    ("05", "高爆款视觉素材入库清单", "38 张卡、分级口径、证据明细、版权边界", "05_高爆款素材入库清单.md"),
    ("06", "参考片段与抽帧清单", "10 条片段 / 82 张抽帧；看片顺序与提问", "06_参考片段与抽帧清单.md"),
    ("07", "执行日志 · 数据质量与限制", "可达性、风控、登录门、未完成项，全写清", "07_本次执行日志_数据质量与限制.md"),
    ("08", "下一轮生图执行单", "先画 9 张定脸图；命名、验收门、工时", "08_下一轮生图执行单_可以直接开画.md"),
]

doc_html = ""
for n, title, desc, fn in DOCS:
    doc_html += (
        f'<a class="vdoc" href="{esc(local("md文件/" + fn))}" target="_blank">'
        f'<span class="n">{n}</span><span><b>{esc(title)}</b><span>{esc(desc)}</span></span></a>'
    )

jump = "".join(
    f'<a href="#vg-{g[0][:2]}">{esc(g[1].split(" ")[0])} {esc(g[1].split(" ")[1])}</a>'
    for g in GROUPS
)

by_group = {}
for r in DATA:
    by_group.setdefault(r["group"], []).append(r)

groups_html = ""
for gkey, gname, gdesc in GROUPS:
    items = by_group.get(gkey, [])
    cards = "\n".join(card(r) for r in items)
    groups_html += f'''
<div class="vgroup" id="vg-{gkey[:2]}">
 <h3>{esc(gname)}</h3><span class="vgtag">{len(items)} 张</span>
 <div class="vgdesc">{esc(gdesc)}</div>
</div>
<div class="vgrid">
{cards}
</div>'''

panel = f'''
<!-- 视觉二创 -->
<section class="panel" id="panel-visual">
 <div class="phead"><div><h2>视觉二创 · 十组对标与生图逻辑</h2><p>把十组对标创作者的“图细节”拆成可执行的画法：三层画风 + 一层梗卡、角色锚点、色盘、构图、三集逐镜生图表、P01–P20 提示词与 38 张带出处的参考卡。这里不是“再写一版故事”，是补上《精卫填海》三集的“看得见”。</p></div><div class="hint">2026-12-22 新增 · 9 份文档 · 38 张参考卡 · 10 条参考片段 / 82 帧</div></div>
 <div class="vtop">
  <a class="vposter" href="{esc(local('图片/风格板/精卫三集_生图视觉脚本_一页板.jpg'))}" target="_blank"><img src="{esc(local('图片/风格板/精卫三集_生图视觉脚本_一页板.jpg'))}" alt="精卫三集 生图视觉脚本 一页板"></a>
  <div class="vtoptext">
   <h3>先看这一张：生图视觉脚本一页板</h3>
   <p><b>一句话</b>：一集一个视觉锤——① 红点入墨 → ② 一点旧金在飞 → ③ 一线天光。三层画风是叙事距离，不是滤镜拼盘；2D 梗卡是笑点插片。</p>
   <p><b>红线</b>：原典四锚点不丢；海不被填平；女娃不复活不转世；悲剧不抖机灵；精卫必须“状如乌、文首、白喙、赤足”，不能猎奇成凤凰或融合怪。</p>
   <p><b>证据口径</b>：核心 24 / 过程 1 / 同题 4 / 边界 2 / 文学 2 / 模型 5。参考图只作学习研究，版权归原作者；边界样本已明确标黄，不建议借鉴。</p>
   <div class="vquick"><a href="#vg-01">01 我是不白吃</a><a href="#vg-02">02 无桥</a><a href="#vg-03">03 柒叶</a><a href="#vg-04">04 栖光</a><a href="#vg-05">05 阿盐</a><a href="#vg-06">06 AI疯人院</a><a href="#vg-07">07 AI咒术师</a><a href="#vg-08">08 同题观察</a><a href="#vg-09">09 文学 IP</a><a href="#vg-10">10 LiblibAI</a></div>
   <div class="vquick" style="margin-top:8px"><a href="{esc(local('md文件/04_精卫填海三集_提示词库.md'))}" target="_blank">直接看 P01–P20 提示词 →</a><a href="{esc(local('md文件/08_下一轮生图执行单_可以直接开画.md'))}" target="_blank">下一轮先画哪 9 张 →</a></div>
  </div>
 </div>
 <h3 style="font-family:'Noto Serif SC','Songti SC',serif;font-size:22px;margin:26px 0 10px">本轮 9 份文档（从“我到底让你干什么”到“下一轮开画单”）</h3>
 <div class="vdocgrid">{doc_html}</div>
 <h3 style="font-family:'Noto Serif SC','Songti SC',serif;font-size:22px;margin:30px 0 4px">38 张视觉参考卡 · 按 10 组排列</h3>
 <div class="vjump">{jump}</div>
 {groups_html}
 <div class="vnote-box"><b>版权与使用：</b>所有封面、抽帧、报道配图、LiblibAI 模型页截屏版权归原作者 / 出版社 / 模型作者，仅用于个人学习、风格研究与选题参考；不要直接嵌入成片、二次上传、去水印发布或商用。模型与素材许可逐页确认；LiblibAI 页面数据为 2026-12-22 实访截面。参考卡中的“怎么用”是给《精卫填海》三集的原创设计建议，不代表原作者观点或授权。<br><b>数据限制：</b>AI咒术师本人原片因抖音搜索需登录未核到，该组 3 张为 B 站同赛道替代样本；阿盐 3 张为澎湃/骨朵报道配图，作者截图为非逐帧官方剧照；栖光 B 站转载 34s 仅作画面观察，不作原爆款数据；郭筝封面图未取到，以“文字证据卡”代替。详见 <a href="{esc(local('md文件/07_本次执行日志_数据质量与限制.md'))}" target="_blank" style="font-weight:700">执行日志</a>。</div>
</section>
'''

# ---------- CSS ----------
css = '''
/* ===== 视觉二创 (2026-12-22) ===== */
.vtop{display:grid;grid-template-columns:minmax(0,390px) 1fr;gap:22px;align-items:start;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:18px;box-shadow:var(--shadow);margin-bottom:18px}
.vposter{display:block;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:#efe6d3}
.vposter img{display:block;width:100%;height:auto}
.vtoptext h3{font-family:"Noto Serif SC","Songti SC",serif;font-size:24px;margin-bottom:10px;line-height:1.35}
.vtoptext p{font-size:13px;color:var(--sub);margin-bottom:10px;line-height:1.75}
.vtoptext p b{color:var(--ink)}
.vquick{display:flex;flex-wrap:wrap;gap:6px}
.vquick a{font-size:11.5px;text-decoration:none;color:#145f59;background:#eef6f4;border:1px solid #cfe5e0;padding:4px 8px;border-radius:999px;font-weight:600}
.vquick a:hover{background:#e0f0ec}
.vdocgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:10px}
.vdoc{display:flex;gap:10px;align-items:flex-start;text-decoration:none;color:inherit;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:11px 12px;box-shadow:0 2px 0 rgba(15,23,42,.02);transition:.16s}
.vdoc:hover{border-color:#9ecbc6;transform:translateY(-1px)}
.vdoc .n{font-family:Georgia,"Times New Roman",serif;font-weight:800;color:var(--brand);font-size:19px;line-height:1.1;flex:none;width:24px}
.vdoc b{display:block;font-size:13.5px;line-height:1.45;color:#17242f}
.vdoc span span{display:block;font-size:11.5px;color:var(--sub);line-height:1.55;margin-top:3px}
.vjump{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 12px}
.vjump a{font-size:11.5px;text-decoration:none;color:#3f4e5b;border:1px solid var(--line);background:#fff;border-radius:999px;padding:4px 9px}
.vjump a:hover{border-color:#9ecbc6;color:var(--brand)}
.vgroup{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:30px 0 0;padding:13px 0 2px;border-top:2px solid #1a2e38}
.vgroup h3{font-family:"Noto Serif SC","Songti SC",serif;font-size:21px;line-height:1.3;color:#12212c}
.vgroup .vgtag{font-size:11px;font-weight:700;color:#fff;background:#1a2e38;padding:2px 8px;border-radius:999px;white-space:nowrap}
.vgroup .vgdesc{font-size:12.5px;color:var(--sub);flex-basis:100%;line-height:1.65}
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin-top:12px}
.vcard{background:var(--surface);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column;box-shadow:var(--shadow)}
.vcard.edge{border-color:#e8b7a8;background:#fffbf8}
.vthumb{position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:#e8ecef}
.vthumb img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .4s}
.vthumb img.contain{object-fit:contain;background:#f1eee7}
.vcard:hover .vthumb img{transform:scale(1.03)}
.vbadge{position:absolute;left:10px;top:10px;color:#fff;font-size:10.5px;font-weight:700;padding:3px 8px;border-radius:6px;background:#0f766e;letter-spacing:.01em}
.vbadge.edge{background:#b45309}.vbadge.model{background:#0e7490}.vbadge.lit{background:#9a6b1f}.vbadge.same{background:#2563eb}.vbadge.proc{background:#7c3aed}
.vnum{position:absolute;right:10px;top:10px;background:rgba(15,23,42,.64);color:#fff;font-size:10.5px;font-family:Consolas,monospace;padding:2px 6px;border-radius:5px}
.vbody{padding:12px 14px 8px;display:flex;flex-direction:column;gap:7px;flex:1}
.vtitle{font-size:14.5px;font-weight:800;line-height:1.5;color:#17242f}
.vmeta{font-size:11.5px;color:var(--sub);line-height:1.5}
.vmetrics{font-size:11.5px;color:#0f766e;font-weight:700;line-height:1.55}
.vwhy{font-size:12.3px;line-height:1.68;color:#465562}
.vtake{font-size:12px;line-height:1.65;color:#6a4a28;background:#fbf4e8;border-left:2px solid #e1c089;padding:6px 8px;border-radius:0 6px 6px 0}
.vtake b{color:#9a5b1b}
.vtags{display:flex;flex-wrap:wrap;gap:5px}
.vtags span{font-size:10.5px;color:#596673;background:#f1f3ef;border-radius:5px;padding:1px 6px}
.vfoot{border-top:1px solid var(--line2);padding:8px 14px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.vfoot a{font-size:11.5px;text-decoration:none;color:var(--brand);font-weight:700}
.vfoot .sp{margin-left:auto}
.vnote-box{background:#eef4f2;border:1px solid #d3e3e0;border-radius:14px;padding:14px 16px;margin-top:24px;font-size:12px;line-height:1.8;color:#40525d}
.vnote-box b{color:#0f5d56}
@media(max-width:900px){.vtop{grid-template-columns:1fr}.vposter{max-width:440px}.vtoptext h3{font-size:21px}}
@media(max-width:1100px){.statgrid{grid-template-columns:repeat(4,1fr)}}
@media(max-width:1000px){.topbar .brand{display:none}.topbar .inner{gap:5px}.tab{font-size:12.5px;padding:7px 9px}}
@media(max-width:700px){.statgrid{grid-template-columns:repeat(2,1fr)}}
'''

# ---------- apply ----------
counts = {
    "title": s.count("<title>AI 爆款素材库 v2 · 121条高赞视频 + Claude 3D + 配乐 + 提示词</title>"),
    "h1": s.count("<h1>AI 爆款素材库 <span>v2 扩充版</span></h1>"),
    "tab_anchor": s.count('data-tab="shenhua">神话写作<em>7</em><span class="dot"></span></button>'),
    "voice_marker": s.count("<!-- 声音方案 -->"),
    "css_end": s.count("</style></head><body>"),
    "hash": s.count("['video','music','copy','shenhua','voice','prompts','data']"),
    "footer": s.count("采集时间 2026-12-21 · Bilibili 公开页面 · v2 浅色增强版"),
    "statgrid": s.count("grid-template-columns:repeat(6,1fr)"),
}
print(counts)
assert all(v == 1 for v in counts.values()), counts

s = s.replace(
    "<title>AI 爆款素材库 v2 · 121条高赞视频 + Claude 3D + 配乐 + 提示词</title>",
    "<title>AI 爆款素材库 v2 · 121条视频 + 神话写作 + 视觉二创 + 配乐 + 提示词</title>",
)
s = s.replace(
    "<h1>AI 爆款素材库 <span>v2 扩充版</span></h1>",
    '<h1>AI 爆款素材库 <span>v2 扩充版</span> <span style="font-family:Microsoft YaHei,sans-serif;font-size:16px;font-weight:700;color:#5f6b78;letter-spacing:0;vertical-align:middle;margin-left:10px">＋ 视觉二创 2026-12-22</span></h1>',
)
lede_end = s.find("</p>", s.find('<p class="lede">'))
add_lede = '\n <p class="lede" style="margin-top:10px"><b>视觉二创（2026-12-22 新增）</b>：十组对标拆成 38 张带出处的视觉参考卡、9 份文档（反向整理 / 十组拆解 / 生图逻辑 / P01–P20 提示词 / 高爆款清单 / 执行日志 / 下一轮开画单），补上《精卫填海》三集的“画风—角色—配色—构图—生图”这一半。</p>'
s = s[: lede_end + 4] + add_lede + s[lede_end + 4 :]

# add 7th stat
stat_add = '\n  <div class="stat" style="--c:#d97706"><div class="num">38</div><div class="lab">视觉二创参考卡</div><div class="sub">十组对标 · 含边界样本 2 张 · 9 份文档</div></div>'
stat_anchor = '  <div class="stat" style="--c:#7c3aed"><div class="num">5+10</div><div class="lab">提示词文档 + 文案/写作库</div><div class="sub">含 30 选题 / 46 条神话写作技法 / 3 集剧本</div></div>\n </div>\n</header>'
assert s.count(stat_anchor) == 1
s = s.replace(stat_anchor, stat_anchor.replace("\n </div>\n</header>", stat_add + "\n </div>\n</header>"))
s = s.replace("grid-template-columns:repeat(6,1fr);gap:13px;margin-top:26px", "grid-template-columns:repeat(7,1fr);gap:13px;margin-top:26px")

# add tab
tab_old = 'data-tab="shenhua">神话写作<em>7</em><span class="dot"></span></button>'
tab_new = tab_old + '\n <button class="tab" data-tab="visual">视觉二创<em>38</em><span class="dot"></span></button>'
s = s.replace(tab_old, tab_new)

# add css
s = s.replace("</style></head><body>", css + "\n</style></head><body>")

# add panel before voice
s = s.replace("<!-- 声音方案 -->", panel + "\n<!-- 声音方案 -->")

# hash allowlist
s = s.replace(
    "['video','music','copy','shenhua','voice','prompts','data']",
    "['video','music','copy','shenhua','visual','voice','prompts','data']",
)

# footer
s = s.replace(
    "采集时间 2026-12-21 · Bilibili 公开页面 · v2 浅色增强版",
    "采集时间 2026-12-21 · 视觉增量 2026-12-22 · Bilibili 公开页面/模型页实访 · v2 浅色增强版",
)

assert 'id="panel-visual"' in s and 'data-tab="visual"' in s
INDEX.write_text(s, encoding="utf-8")
print("UPDATED", INDEX, "chars", len(s), "backup", BACKUP)
print("cards", s.count('class="vcard'), "vgroup", s.count('class="vgroup"'), "vdoc", s.count('class="vdoc"'))
