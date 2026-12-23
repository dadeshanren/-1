# 提示词与 Skills 总览

> 配套：`D:\AI素材库\05_科技感3D动画`、`06_Claude_3D可爱动画`、`07_生活工具设备拆解动画`、`08_AE与AI_3D制作流程`
> 说明：公开提示词按原作者分享的原文照录并注明来源；带“【自拟模板】”的是为你的创作场景整理的可直接套用模板，不是任何作者的原话。

| 文件 | 解决什么问题 | 主要来源 |
|---|---|---|
| `01_Claude_5.5_3D动画_提示词与渲染流程.md` | Claude Opus 5.5 / Fable 5.5 怎么“用代码做 3D 动画”：核心提示词、分镜模板、逐帧渲染流程、可爱角色 / 产品拆解模板 | MuseAICode、JasonZhu.AI、ClaudeAnimationBase、Hugging Face 教程 |
| `02_爆款Opus5.5提示词合集.md` | 14 条已经在 X 上跑出高播放的原始提示词（动效 / 科普 / 3D / 游戏 / 产品） | MuseAICode 整理的 awesome-opus5-5-videos 公开提示词 |
| `03_Skills与AI_AE工作流.md` | Claude Skill、Remotion、p5.js、AE 脚本、GPT 操控 AE 的完整工作流；B 站高赞教程索引 | ClaudeAnimationBase、B 站 UP 主（我是阿众 / 太阳鸽鸽棒 / 阳子YoungZi / 灰渡 等） |
| `04_AE脚本与SKILL模板.md` | 可直接复制的 AE ExtendScript 生成提示词、Claude `SKILL.md` 模板、3D 产品拆解动画提示词、可爱角色动画提示词 | 【自拟模板】+ 公开工作流整理 |

## 三条先记住的结论

1. **Claude 5.5 / Opus 5.5 不直接生成视频**：它写代码（Three.js / Canvas / WebGL / Shader / SVG / GSAP / p5.js），再由无头浏览器逐帧截图、ffmpeg 编码成 MP4。所以“做 3D 动画”的关键是：**分镜先行 + 代码化资产 + 确定性渲染**。
2. **提示词要写“约束”而不是写“形容词”**：例如“1024×1024、1s hook、loop”“每一帧只能由时间 t 决定，不用 Math.random / Date.now / CSS 过渡”“先给分镜表，确认后再写每个场景的渲染器”。
3. **AE 的正确接入方式**是让模型生成 ExtendScript（.jsx）/AE 表达式，或生成可导入的 SVG / PNG 序列 / 分层素材，再由 AE 合成；不要让模型“直接剪 AE 工程”。

## 配套音频与文案

- 配乐：`D:\AI素材库\10_配乐库`（12 首 CC BY 4.0 纯音乐，含科技 / 可爱 / 国风 / 史诗 / 悬疑 / 治愈六类，附 `配乐清单.csv`）
- 文案：`D:\AI素材库\12_文案库`（AI 创作标题模板、开头 3 秒钩子、结尾互动、去 AI 味清单、真实高赞标题 121 条）
