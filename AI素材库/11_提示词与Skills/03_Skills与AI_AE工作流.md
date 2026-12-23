# Skills 与 AI + AE 3D 工作流

> 目标：把“AI 生成 3D 动画”拆成能照着做的流水线：**分镜 → 资产/脚本 → AE 合成或代码渲染 → 逐帧输出 → 音效/配乐**。
> 配套视频：`05_科技感3D动画`、`06_Claude_3D可爱动画`、`07_生活工具设备拆解动画`、`08_AE与AI_3D制作流程`

---

## 一、四条主流路线对比

| 路线 | 适合 | 工具 | 优点 | 缺点 |
|---|---|---|---|---|
| A. Claude 写网页动画 | 动态图形、科普、扁平/3D 吉祥物、产品演示 | Claude Opus 5.5 + Three.js / Canvas / Shader + Playwright + ffmpeg | 无素材也能做；可精确逐帧；可版本管理 | 写实能力弱；代码长；需要渲染时间 |
| B. Claude + p5.js 角色动画 | 可爱角色、情绪短片、表情包 | ClaudeAnimationBase + p5.brush + Claude Code | 有 31 种情绪角色与指南；上手最快 | 偏 2D 手绘质感，不是真 3D 引擎 |
| C. AI + AE 脚本 | 产品广告、3D 卡片、MG 动画、后期包装 | GPT/Claude/DeepSeek 写 ExtendScript + AE；素材由 AI 生成 | 直接复用 AE 模板与字体；可控性强 | AE 本身需装；脚本需调试 |
| D. AI 视频模型 + 剪辑 | 写实镜头、角色动作、打戏、氛围镜头 | 即梦 / 可灵 4.5 / GPT 6.3 Astra / Kling + Kling / 剪映 | 画面质感高、动作强 | 一致性难；镜头短；逐镜头抽卡 |

**实战最优解：C / D 混用** —— AI 视频模型出“高质感镜头”，AE 做“精确的动态图形/文字/包装”，Claude 负责脚本、分镜、字幕、批量处理和自动化。

---

## 二、Claude Skill / 工具链

### 1. ClaudeAnimationBase（MIT，最推荐先跑通）
- 仓库：https://github.com/JohnHeibel/ClaudeAnimationBase
- 安装：`git clone … && cd … && npm install` → `claude`（选择 Opus 5.5）→ 输入“Read ANIMATION_GUIDE.md, then make a 15-second video of Clawd trying to catch a butterfly.” → `node render.mjs --clip --out=out/video.mp4`
- 核心：p5.js + p5.brush + Clawd 角色 31 种情绪 + `ANIMATION_GUIDE.md`。

### 2. 自建“3D 动画导演” Skill（思路）
在 Claude Code 中放一个 `SKILL.md`（模板见 `04_AE脚本与SKILL模板.md`），写清：
- 触发条件：用户要做“3D 动画 / 产品拆解 / 动态设计”；
- 工作流：先分镜 → 列资产 → 写代码 → 渲染 → 抽帧自检；
- 硬约束：确定性、尺寸、时长、禁止文字乱码；
- 模板：3D 吉祥物 / 产品爆炸图 / 科技感 MG 三套 prompt；
- 验收清单：镜头、节奏、角色一致性、穿帮检查。

### 3. Remotion / HyperFrames（长片）
- Remotion：React 写视频，适合 30 秒以上、多场景、字幕时间轴（教程：`BV1wvJB6aEp5`）。
- HyperFrames：HTML 渲染视频，HeyGen 出品。
- 流程：Claude 先出逐场景分镜 → 一次写一个场景 → 半分辨率草稿 → 全分辨率成品。

### 4. 渲染管线（HTML/SVG/Canvas 通用）
```text
[提示词/分镜] → Claude Code 生成 scene.html（window.DURATION / seek(t)）
→ Playwright 逐帧截图 0..N → ffmpeg 合帧 + 音轨 → 抽关键帧给模型自检 → 修改重渲
```

---

## 三、AE + AI 3D 工作流（重点）

### 3.1 标准流程
1. **Brief**：产品卖点、时长（10/15/20 秒）、平台（竖屏 1080×1920 / 横屏 1920×1080）、参考片。
2. **脚本/分镜**：让 GPT/Claude 写 3–5 个镜头表（画面、镜头运动、屏幕文字、节奏点、转场）。
3. **AI 资产**：
   - 静帧/材质：即梦 / Midjourney / Nano Banana Pro / Seedream；
   - 视频镜头：可灵 4.5 / Seedance 2.0 / Kling / GPT 6.3 Astra（按镜头生成 5–10 秒）；
   - 配音/配乐：Suno / 天工 / ElevenLabs / edge-tts；或用本库 `10_配乐库`。
4. **AE 合成**：
   - 用 GPT 生成 **ExtendScript（.jsx）** 自动搭建合成/图层/表达式；或生成 SVG/PNG 序列/透明 WebM；
   - 3D 镜头在 AE 里用 Element 3D / 3D 图层 / 摄像机跟踪 / 深度图合成，或用 Blender 渲染后再进 AE 包装；
   - 用表达式（`loopOut()`、`wiggle()`、`timeRemap`）+ 曲线做丝滑缓动。
5. **导出**：ME/H.264 30/60fps；竖屏/横屏两套；封面单出。
6. **配乐与音效**：按“科技 / 可爱 / 拆解机械”三类选曲（见 `10_配乐库`），在钩子、爆炸图展开、合体处加 whoosh/click/riser。

### 3.2 可直接学习的 B 站高赞流程视频（均已在素材库）

| 视频 | UP 主 | 数据 | 你该学什么 |
|---|---|---|---|
| 《手把手教你在 Claude Code 中熟练使用 SKILL 技能！》`BV1BFouBYERu` | 我是阿众 | 2.16 万赞 / 46.2 万播放 | Skill 的安装、触发与工作流拆解 |
| 《Gpt 操控 Ae 做视频是真的强大还是虚假宣传？！》`BV1rRmZzqEyf` | 阳子YoungZi | 5825 赞 / 8.5 万播放 | GPT 写 AE 脚本的真实效果与边界 |
| 《Deepseek+AE=脚本自由！保姆级教程！》`BV1yi9NYwE5m` | 太阳鸽鸽棒 | 1.02 万赞 / 24.4 万播放 | 用 DeepSeek 写 AE 脚本的完整流程 |
| 《小伙子，懂不懂什么叫做张力？（附提示词 Skill）》`BV14rUTzMEyD` | 灰渡丨Simon | 9442 赞 / 15.9 万播放 | 可灵 4.5 + 提示词 Skill，张力镜头 |
| 《AI 味儿是哪来的？3 个分镜小技巧帮你降低 ai 味儿》`BV1EdQEBEEYz` | 半吊子Bill_ | 6142 赞 / 13.9 万播放 | 分镜、节奏、去 AI 味 |
| 《3 小时搞定 8 分钟西游动画，GPT6.3 碰上 Kling 4.5》`BV1vvUVziEht` | 爱神北海 | 1.98 万赞 / 35.9 万播放 | AI 独立完成长片的拆解流程 |
| 《用 AI 制作建筑生长动画的正确方式》`BV11LcjzgEJF` | 吟游诗人-阿克曼 | 1.49 万赞 / 26.4 万播放 | 3D 建筑生长/线框动画的提示词 |
| 《Remotion 教程：从装 skill 到案例实操》`BV1wvJB6aEp5` | 言说新事 | 5400 赞 / 12.5 万播放 | Remotion + Skill 做视频 |
| 《狂烧 86 亿 Token！Claude 纯代码建模〈流浪地球〉长镜头和制作过程》`BV1wY1gzhEFo` | 猫洺不是猫 | 7.37 万赞 / 104 万播放 | Claude Opus 5.5 + Fable 5.2 做 3D 影视级镜头 |
| 《我和 Claude 花 35 天做的链接下载器｜4K60》`BV1nAkrz6EPR` | 魔师帝 | 10.27 万赞 / 52.6 万播放 | 零基础用 Claude 做产品 + 宣传片 |
| 《用 10 亿 token 13017 帧画出 Claude 眼中的世界》`BV186pc65E68` | 真寻Mahiro | 7.19 万赞 / 127 万播放 | 每一帧都是代码的 3D/2D 混合 MV |
| 《[opus5.5] 千本樱》`BV16MJY6yEKq` | BlackDawn | 23.86 万赞 / 144 万播放 | Claude 做 MV 的上限参考 |
| 《同一套提示词分别交给 GPT 和 Claude 做动画》`BV1kVCyzWEAd` | 永夜温柔 | 9.36 万赞 / 111.6 万播放 | 同提示词模型对比，适合做测评 |
| 《手绘番剧质感的 AI 动画到底怎么做？附完整开源 skill》`BV1vsyUzxEtq` | 是古手梨花sama | 2885 赞 / 5.1 万播放 | 开源 Skill + 全流程精讲 |

### 3.3 组装一条“AI + AE 3D 动画”流水线（可执行）

```text
第 1 步  选题/脚本：用 12_文案库 的标题模板 + 开头钩子；让 LLM 输出 3 个 15 秒版本。
第 2 步  分镜：每个镜头写“画面 / 镜头运动 / 屏幕字 / 时长 / 音效”；先做 3D 分镜草图。
第 3 步  资产：
        - 3D 产品/设备：Claude 写 Three.js 或 Blender 脚本；或直接用 AE 的 3D 图层 + 形状图层
        - 角色/场景：ClaudeAnimationBase / 即梦 / Midjourney
        - 视频镜头：可灵 4.5 / Seedance 2.0（每镜 5s，抽卡 3–4 次）
第 4 步  AE：
        - 用 04 文档的 JSX 提示词让 Claude/GPT 生成脚本搭好 30% 基础层
        - 手动精修：摄像机、景深、反射、光晕、粒子、转场
        - 表达式：easeOutBack、loopOut、wiggle(2,15) 控呼吸感
第 5 步  输出：AE 渲染队列 → H.264；全片+封面+竖屏版
第 6 步  配乐：科技→17_Neon Laser Horizon；可爱→05_Monkeys Spinning Monkeys；机械→06_Fluffing a Duck/09_Shenyang；史诗→10_Heroic Age
第 7 步  发布：标题用“成本数字 + 身份反差 / 文化母体 + 提问”；评论区放清单/源码获取方式
```

---

## 四、模型选择建议（2026-12 时点）

| 任务 | 优先模型/工具 | 备注 |
|---|---|---|
| 3D 代码动画、Three.js/Shader、分镜 | Claude Opus 5.5 / Fable 5.5（Claude Code） | 代码与审美稳定性最好；B 站爆款多 |
| 视频镜头/角色动作 | 可灵 4.5 Preview、Seedance 2.0、GPT 6.3 Astra（视频能力） | 可灵 4.5 单次直出更长、跨风格一致性更好 |
| AE 脚本、批量自动化 | GPT + DeepSeek + Claude 均可 | 让模型只输出 .jsx，先小合成测试 |
| 可爱吉祥物动画 | Clawd / ClaudeAnimationBase / Three.js | 用固定角色 guide 保证一致性 |
| 配音 | edge-tts（免费）、ElevenLabs | TTS 时间戳用于字幕对齐 |
| 配乐 | Suno / 本库 CC-BY 曲 | `BV1ySaf69EAp`、`BV1tQ4y1i7mk` 可参考 |

> 数据说明：以上模型版本与效果描述来自 2026-12-21 检索到的公开视频与教程，模型迭代快，使用前请以官方最新版本为准。
