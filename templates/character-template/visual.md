# {{角色中文名}} — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`{{色板1}}` / `{{色板2}}` / `{{色板3}}`
* **核心意象符号**：{{核心意象}}
* **身高比例与选角锚点**：{{净身高、体型、年龄感与真人演员气质基准}}
* **英文短视觉锁（Short Anchor）**：`{{short_anchor_en}}`
* **视觉红线（DON'T）**：{{角色专属视觉禁忌 + 严禁二次元、插画、厚涂与 3D CG 质感}}

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：{{ARRI Alexa Mini LF + 85mm f/1.4 Cooke 实拍中景人像描述}}

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, {{English live-action actor & outfit description}}, flattering directional cinema lighting, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款演员面部与服装质感，横向排布 4–6 个核心情绪特写与正/侧/背定妆三视图。

```text
Live-action film costume turnaround and 2x3 expression contact sheet of the exact same actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral studio backdrop, showing full front/side/back tailoring and key emotional close-ups, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜（建议比例 `--ar 21:9`）

* **镜头设计**：{{宽银幕景别、实拍光影、物理特效与情绪张力}}

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, {{English widescreen scene, practical lighting & Hollywood VFX description}}, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 真人主定妆剧照（2:3）
* `images/turnaround.png` — 真人角色三视图设定参考（16:9）
* `images/expression-sheet.png` — 核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 核心高光电影宽银幕分镜（21:9）