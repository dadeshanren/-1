# Claude 5.5 / Opus 5.5 做 3D 动画：提示词与渲染流程

> 来源整理：
> - MuseAICode《Opus 5.5 影片：爆红提示词与制作教学》 https://museaicode.bid/zh-tw/models/claude-opus-5-5/video
> - JasonZhu.AI Claude 5.5 提示词库（Clawd 角色动画） https://jasonzhu.ai/zh/prompts/claude-opus-5-5/2110389810258968965
> - ClaudeAnimationBase（John Heibel，MIT） https://github.com/JohnHeibel/ClaudeAnimationBase
> - 对应 B 站素材：`06_Claude_3D可爱动画`（如 #81 BlackDawn《[opus5.5]千本樱》、#83 真寻Mahiro《Claude眼中的世界》、#88 Clawd 视角动画）

---

## 0. 先理解原理（这决定你的提示词怎么写）

Claude Opus 5.5 输出的是**文字/代码**，不是像素视频。典型流程：

1. **分镜**：先让模型写镜头表（每个场景起止时间、镜头运动、画面元素、字幕/旁白）。
2. **代码**：每个场景一个渲染器，画面是时间 `t` 的纯函数：`seek(t)` 画出第 t 秒那一帧。
3. **逐帧**：Playwright 驱动无头 Chrome，从 0 到 DURATION 逐帧截图到 `frames/`。
4. **编码**：ffmpeg 把帧序列压成 H.264 MP4；第二遍再加旁白/字幕。
5. **验收**：把几张关键帧/缩略图总览丢回给模型，让它自检“哪里丑、哪里抖、哪里不一致”，再改。

模型能力边界（官方/教程共识）：
- 擅长：动态图形、解说动画、图表、片头字卡、2D/3D 扁平卡通、Three.js/Shader 场景、代码生成的 3D 吉祥物。
- 不擅长：写实真人画面、直接生成配音/音乐（需要 TTS/Suno 等外部工具）、直接“看”视频（只能看图片/关键帧）。
- 成本参考：Opus 5.5 API 约 $4 / 百万输入 token、$20 / 百万输出 token；30 秒解说动画约几美分到 1 美元，渲染本地免费但耗时。
- 技巧：**先 10–15 秒起步**；**分镜确认后再写代码**；**坚持确定性**（不要随机、不要依赖真实时间）。

---

## 1. 开场提示词：最红的那条（15 秒动态设计 Showreel）

公开原文（被大量作品直接复用）：

```text
make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out.
```

中文改写版：

```text
做一支 15 秒的动态设计短片，像极了顶尖动态设计师投简历用的 Showreel：
1 秒内出现强钩子，全程高能，字体、图形、镜头节奏全部拉满，结尾定格成可循环的海报画面。
先给我分镜表（4 个场景，标出每个场景的时间区间与运动方式），我确认后再写代码。
```

> 复用方法：把主题换成你的产品/账号定位，加格式与时长，例如：
> `Make a dynamic 15-second motion graphics video that shows why [你的账号/产品] is the best at [价值], like a showreel. Go all out: 1080×1080, 1s hook, loop.`

---

## 2. 分镜先行的产品宣传片（15 秒）

```text
先为 [产品/账号] 写一份 15 秒宣传片的分镜：4 个场景、粗体大字、一个强调色、快速剪接。
每个场景包含：画面、镜头运动、屏幕文字（不超过 6 个字）、音效点。
等我确认后，再做成一个 HTML canvas 文件，包含 window.DURATION 和 window.seek(t)。
```

---

## 3. 确定性渲染契约（做 3D/长片必备，防止闪烁）

```text
写一个独立的 HTML 文件，1920x1080，在 <canvas> 上画一段 10 秒的动画。
设定 window.DURATION = 10，并定义 async window.seek(t)，画出第 t 秒的那一格画面。
每个像素都只能由 t 决定：不要用 Date.now()、不要用 requestAnimationFrame 循环、
不要用 CSS 转场、不要用没有固定种子的 Math.random()。
画面内容：[在这里描述你的场景、配色和动态风格]
```

渲染脚本（MuseAICode 提供的公开版本，Node + Playwright + ffmpeg）：

```js
// capture.mjs: node capture.mjs scene.html 30
import { chromium } from 'playwright';
import { mkdirSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { execFileSync } from 'node:child_process';

const [file, fpsArg = '30'] = process.argv.slice(2);
const fps = Number(fpsArg);
mkdirSync('frames', { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
await page.goto(pathToFileURL(resolve(file)).href);
const total = Math.round((await page.evaluate(() => window.DURATION)) * fps);
for (let i = 0; i < total; i++) {
  await page.evaluate((t) => window.seek(t), i / fps);
  await page.screenshot({ path: `frames/${String(i).padStart(5, '0')}.png` });
}
await browser.close();
execFileSync('ffmpeg', ['-y', '-framerate', String(fps), '-i', 'frames/%05d.png',
  '-c:v', 'libx264', '-pix_fmt', 'yuv420p', 'out.mp4'], { stdio: 'inherit' });
```

```bash
npm init -y
npm install playwright
npx playwright install chromium
node capture.mjs scene.html 30   # 输出 out.mp4
```

---

## 4. ClaudeAnimationBase：做“Clawd 角色动画”的最短路径

项目：John Heibel 开源，MIT 许可；p5.js + p5.brush + **31 种情绪的 Clawd 角色** + `ANIMATION_GUIDE.md`。

```bash
git clone https://github.com/JohnHeibel/ClaudeAnimationBase.git
cd ClaudeAnimationBase
npm install
# 启动 Claude Code，/model 选 Opus 5.5
claude
```

第一句提示词（公开原文）：

```text
Read ANIMATION_GUIDE.md, then make a 15-second video of Clawd trying to catch a butterfly.
```

渲染：

```bash
node render.mjs --clip --out=out/video.mp4
```

修改不必重写代码，直接口语提要求（“跳慢一点”“天空改粉色”），再渲染一次即可。

---

## 5. Clawd 1 分钟 3D 动画提示词（JasonZhu.AI 收录的公开原文）

> 作者使用 Claude Opus 5.5 的 Ultracode 模式跑了约 12 小时生成。适合做“吉祥物 / 品牌角色 3D 短片”。

```text
Make a one-minute video about the Claude mascot, Clawd. You can find assets online, like SVGs, then recreate and animate them yourself. Be as creative as you possibly can. Render 3D objects: Claude Code terminals, nature, whatever fits, and make it as good as you can. I don't want any text, just animation, and I mean a real video, not just motion graphics. Think of crazy ideas I would never come up with, and make every scene look phenomenal: clean and detailed. I want people to watch it and think "yo, this is crazy, how did AI make this?" You can take inspiration from things online, but don't copy anything. Invent your own stuff. For the sound, no sounds made in code. Only use free, professional sounds and assets from online. Make it satisfying and high quality. don't create slop, I want to see art and creativity. No fonts, no text, only clean animations of Clawd.
```

中文要点拆解（为什么这条 prompt 有效）：
- **角色与资产来源**：指定 Clawd，并允许“找 SVG 再重建”，避免模型凭空画错角色。
- **风格边界**：No text / no fonts / only animation —— 排除模型最爱偷懒的“大字报”。
- **质量形容词具体化**：clean and detailed / phenomenal / not slop / real video, not motion graphics。
- **声音外包**：不要代码合成音，只用免费专业素材（避免难听的蜂鸣）。
- **心理目标**：让观众产生“这居然是 AI 做的？”的惊呼。

---

## 6.【自拟模板】可爱 3D 角色 / Claude 拟人短片（15–30 秒）

```text
你是一位 3D 角色动画导演 + Three.js 工程师。请做一个 15 秒的可爱 3D 角色短片：
- 角色：[Claude 拟人少女 / 一只圆滚滚的小生物 / 品牌吉祥物]，大头小身比例 1:2.5，材质为磨砂软塑 + 轻微次表面散射，颜色 [主色 + 点缀色]。
- 场景：[奶油色房间 / 微缩书桌 / 云端小岛]，柔和三点布光，浅景深，背景干净。
- 动作：0–3s 角色探头张望；3–8s 发现 [小道具] 后眼睛发光、耳朵/尾巴抖动；8–13s 做出夸张的开心反应（挤压-拉伸 squash & stretch）；13–15s 定格成表情包式 loop。
- 镜头：50mm 感，轻微手持晃动；至少一次推近到脸部特写。
- 风格：Pixar 软萌 + 日系可爱，禁止恐怖谷、禁止写实人脸、禁止文字。
- 输出：先给 4 个场景的分镜表；确认后输出单文件 HTML（Three.js），实现 window.DURATION 与 window.seek(t)，所有随机数带固定种子。
```

## 7.【自拟模板】科技感 3D 产品 / 设备拆解动画（15–20 秒）

```text
你是一位工业可视化导演 + 3D 动效师。请为 [产品/设备：如机械键盘 / 手机 / 咖啡机 / 手摇计算器] 做一支 15 秒科技感拆解动画：
- 结构准确：先按真实结构列出 8–12 个零件（外壳、主板、电机、齿轮、轴承、螺丝…），标注材质（阳极铝 / 磨砂塑料 / 黄铜 / 玻璃）。
- 0–2s：成品在黑色影棚中缓慢旋转，轮廓光勾边，1 秒钩子。
- 2–8s：爆炸图 —— 零件沿 X/Y/Z 轴分层展开，细线标注名称与数量，镜头穿过零件缝隙。
- 8–13s：透明剖切 + 运行动画 —— 电机转动、齿轮咬合、气流/电流路径用发光粒子表示。
- 13–15s：零件回收合体，定格 logo/标题。
- 视觉：深空黑底 + 冷青/电光蓝点缀 + 体积光，金属反射清晰，节奏干脆；禁止写实爆炸、禁止文字乱码。
- 输出：先列零件清单与分镜；确认后输出 HTML（Three.js）单文件，包含 window.seek(t)，或输出分镜 + 可导入 AE 的分层 SVG。
```

---

## 8. 导出与效率清单

- [ ] 先用 10–15 秒测试，不要一上来 60 秒。
- [ ] 分镜表确认后再写渲染代码。
- [ ] 帧率 30fps 起步，动作大再上 60fps；4K 只是把 viewport 调大，成本约 4 倍。
- [ ] 第一轮关闭旁白和字幕，只调节奏与镜头；定了再加。
- [ ] 每轮渲染后抽 3 张关键帧（或联系表）给模型自查。
- [ ] 配音用 TTS（如 edge-tts）拿到每词时间戳，再让模型把字幕和动效对齐。
- [ ] 长片（>30 秒）改用 Remotion / HyperFrames，别手写时间轴。
- [ ] 最后用 ffmpeg 做 H.264 + AAC；封面单独导出 1080×1920（抖音竖屏）或 1280×720（B站）。
