# 奇兰 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`黑金校服 (#1C1D21)` / `石榴暗红 (#8A2932)` / `炭铅灰白 (#C9C6BE)`
* **核心意象符号**：黑色卷发与黑白分明的英俊眼眸、卡塞尔黑底银边校服、3E 试卷纸上沙沙生长的狂乱炭笔暗林、童年外婆未熟石榴树回忆
* **身高比例与选角锚点**：约 `178 cm`、18–20 岁印度裔青年男性演员，五官立体深邃宛如经典南亚影坛俊朗小生，浓密乌黑自然微卷发，清亮黑白分明的眼睛在常态下温和有礼、灵视时透出穿透时间的绝望悲哀
* **英文短视觉锁（Short Anchor）**：`Qilan (real-life handsome 19yo Indian-heritage male college freshman, 178cm lean build, jet-black wavy curls, striking clear black-and-white expressive eyes, warm tan skin, tailored dark academy wool blazer with silver piping over white shirt, holding a notebook or charcoal drawing pencil)`
* **视觉红线（DON'T）**：严禁二次元、动漫、插画或 3D CG 质感；严禁画成包头巾大胡子的中年大叔，也不要在灵视镜头里添加奇幻荧光魔法阵或彩色光粒。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：ARRI Alexa Mini LF + 85mm f/1.4 Cooke 电影人像镜头，古典欧式木质阶梯教室自然窗光侧照，19 岁印度裔英俊新生穿卡塞尔学院黑底银边西装校服转身伸出握手的礼貌姿态，手执皮面新生记录本与签字笔。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, a real-life handsome 19-year-old Indian-heritage male university freshman with classic South Asian cinema leading-man features, 178cm lean graceful build, thick jet-black curls, striking clear black-and-white eyes with warm polite charisma, wearing a tailored dark obsidian academy blazer with silver collar piping, crisp white dress shirt and dark tie, gently extending a leather-bound student notebook and fountain pen inside a sunlit wood-paneled European lecture hall, soft overcast gothic window sidelight, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款印度裔男青年演员骨相与黑银校服剪裁，横向排布 6 格核心情绪特写（温和社交微笑、诚恳托付大局、灵视骤起时的无声落泪、凄凉淡淡苦笑、复试冥想紧锁眉头、献花拥抱祝贺）与正/侧/背定妆三视图。

```text
Live-action film costume turnaround and 2x3 expression contact sheet of the exact same 19-year-old Indian-heritage male actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral studio backdrop, showing full front/side/back tailoring of the dark silver-piped academy blazer suit alongside six emotional close-ups: charming student leader smile, earnest sincere plea, silent weeping Spirit Vision stare, wistful bittersweet smile through tears, intense forehead-resting concentration, and bright celebratory warmth, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜（建议比例 `--ar 21:9`）

* **镜头设计**：3E 考场木桌前宽银幕近中景实拍，窗外阴郁天光映在奇兰挂着无声泪珠、却露出一抹穿越时间般悲凉微笑的英俊侧脸；白皙纸面上炭笔疾速划过，留下宛如疯狂蔓生扭曲黑林般的凌乱素描线条，与周围同学的沉闷考场气氛构成极致张力。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, moody classical tiered wooden examination hall bathed in cold blue-grey skylight from tall arched windows, the 19-year-old Indian-heritage freshman seated at a dark oak desk in his academy blazer, silent crystalline tears rolling down his warm tan cheeks while his mouth holds a quiet heartbreaking smile and ancient sorrow fills his clear eyes; his ink-and-graphite stained fingers frantically sketch twisted forest-like dark charcoal lines across white exam paper as if writing a farewell testament, subtle shallow depth of field across neighboring seated freshmen, realistic 35mm optical melancholy without fantasy glow, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 真人主定妆剧照（2:3）
* `images/turnaround.png` — 真人角色三视图设定参考（16:9）
* `images/expression-sheet.png` — 核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 核心高光电影宽银幕分镜（21:9）
