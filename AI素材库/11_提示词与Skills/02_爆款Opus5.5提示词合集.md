# 爆款 Opus 5.5 提示词合集（公开原帖摘录）

> 来源：MuseAICode 根据 GitHub `awesome-opus5-5-videos` 整理的公开提示词清单
> https://museaicode.bid/zh-tw/models/claude-opus-5-5/video
> 说明：以下英文为作者公开发布的提示词原文，照录用于学习；中文为使用场景说明。带“【自拟】”的为适配模板。

| # | 类型 | 提示词原文 | 适合借鉴 |
|---|---|---|---|
| 1 | 动态设计 Showreel | `make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out.` | 账号/作品集 15 秒高能混剪 |
| 2 | 产品宣传 | `Make a dynamic 15-second motion graphics video that shows why [your product] is the best at [what it does], like a showreel. Go all out: 1080×1080, 1s hook, loop.` | 1 秒钩子 + 方形循环 |
| 3 | 氛围场景 | `4 seasons passing outside a train window, a cozy carriage, a cup of coffee on the table, Grand Budapest Hotel style` | 韦斯·安德森式配色 + 时间流逝 |
| 4 | 海报破框 | `create a motion design video of a poster breaking out of its own frame.` | 平面设计转 3D 转场，适合封面 |
| 5 | 递归解说 | `A video explaining recursion, where every explanation about recursion has a radically different video style, make this self-referential & clever & fast moving.` | 形式即内容的元设计 |
| 6 | AI 历史 | `make a video highlighting key moments in the history of AI.` | 科技史时间线动画 |
| 7 | 数学解说（中文） | `请用Manim给我制作一个导数概念学习的视频，要求通俗易懂，并且有例子，引人思考。配音使用edge-tts` | 教育/知识类 3D 动画 |
| 8 | 沙画历史 | `Make a 2-minute sand animation that tells the story of 250 years of U.S. history. Keep it lively, engaging, and tasteful. Add appropriate background music and sound design.` | 颗粒/材质风格历史叙事 |
| 9 | 数据中心 | `Show me what goes on inside an AI data centre.` | 科技感内部结构拆解 |
| 10 | 3D 游戏 | `can you make a 3d game where you walk around and spot cats inside a van gogh painting? we can start with stary night and its town` | 名画 + 3D 可探索场景 |
| 11 | 卡牌游戏 | `Create a 1-on-1 card game like Hearthstone. Just make it. As best you can. In pixel art style.` | 游戏化互动内容 |
| 12 | Clawd 角色 | `Read ANIMATION_GUIDE.md, then make a 15-second video of Clawd trying to catch a butterfly.` | 可爱角色追逐/日常 |
| 13 | Clawd 1 分钟 | 见 `01_Claude_5.5_3D动画_提示词与渲染流程.md` 第 5 节 | 品牌吉祥物 3D 短片 |
| 14 | 数据动画 | `把这份数据做成 20 秒的长条图竞赛动画：[贴 CSV]。每一格都重新排序长条，在角落显示年份，所有变化都加上缓动。每一格画面都只能由 t 决定。` | 数据可视化短视频 |

---

## 可套用的 6 个改写骨架【自拟】

### A. 科技感 15 秒
```
做一支 15 秒的科技感动态短片，主题是 [主题]。
要求：深空黑底、冷青与电光蓝主色、网格/扫描线/粒子路径元素、镜头有穿模感；1 秒内出现标题钩子，结尾定格。
先给 4 个场景的分镜表；确认后用 Three.js 写单文件 HTML，实现 window.DURATION 和 window.seek(t)。
```

### B. 可爱 3D 15 秒
```
做一支 15 秒的可爱 3D 角色短片，角色是 [圆滚滚的小生物/Claude 拟人]。
要求：软塑材质、奶油色背景、三点柔光、三次 squash & stretch 弹性反应，最后 2 秒做成循环表情包；不要文字。
先给分镜，再写 Three.js 单文件，保证同一个角色的颜色和比例在任何镜头都不变。
```

### C. 设备拆解 20 秒
```
做一支 20 秒的 [设备] 拆解动画：成品旋转 → 爆炸图展开 → 透明剖切看运行动画 → 合体。
零件不少于 10 个，标出名称与材质，用细线标注；黑底 + 轮廓光 + 少量荧光粒子。
先给零件清单与分镜表，确认后写 HTML 或输出分层 SVG。
```

### D. 科普解说 30 秒
```
用 5 个场景做一段 30 秒的 [主题] 解说动画。用 SVG 画简单扁平图标，画面底部逐句显示字幕，节奏平稳。先写分镜，再写代码。
```

### E. 产品宣传 15 秒
```
先为 [产品] 写一份 15 秒宣传片的分镜：4 个场景、粗体大字、一个强调色、快速剪接。等我确认后，再做成一个 HTML canvas 文件，包含 window.DURATION 和 window.seek(t)。
```

### F. AE 脚本动画 10 秒【自拟，配合 AE】
```
你是一名 After Effects 脚本工程师。请写一段 ExtendScript（.jsx），在当前合成中生成 10 秒 [产品名称] 的 3D 卡片展示：
- 合成 1920×1080，30fps，10 秒
- 6 个圆角卡片从中心依次弹出，带弹性缓动（关键帧用 easeOutBack 手感），围绕 Y 轴缓慢旋转成环
- 背景是深空渐变 + 细网格，卡片边缘有 1px 高光
- 所有图层命名规范（CTRL_ / CARD_ / BG_），文字可后期替换
只输出完整 .jsx 代码 + 在 AE 中“文件 > 脚本 > 运行脚本文件”的使用说明，不要解释。
```

---

## 使用提示

1. **把“否”写清楚**：不要文字、不要随机、不要 CSS 过渡、不要写实人脸——每条禁令都能省一轮返工。
2. **指定格式**：`1080×1920`（抖音竖屏）、`1920×1080`（B站横屏）、`1080×1080`（循环封面）。
3. **指定交付物**：单文件 HTML / `.jsx` / 分层 SVG / 分镜表 + 代码，避免模型只给“思路”。
4. **要求先给分镜**：改分镜表便宜，改几千行渲染代码很贵。
5. **验收关键帧**：渲染完成后抽 3–5 张关键帧让模型看图找问题，通常能修掉 80% 的穿帮。
