# 富山雅史 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`炭灰西装 (#33373D)` / `福尔马林淡黄 (#D4BD78)` / `银白金属箱边 (#C6CCD4)`
* **核心意象符号**：两只银色金属包边黑皮手提箱、1900 年楼兰黑龙鳞、玻璃柱瓶中沉睡的印度红龙幼崽、古典木质心理辅导室
* **身高比例与选角锚点**：约 `173 cm`、40–48 岁精瘦端正的日本中年男性演员，眉眼温和谦谨、眼底藏着常年心理从业者的审慎与疲惫，举止带着剑道修习者的笔直仪态与日式深鞠躬习惯
* **英文短视觉锁（Short Anchor）**：`Toyama Masashi (real-life polite 45yo Japanese male psychological counselor, 173cm lean posture with neat short black hair lightly dusted silver at temples, tailored charcoal suit, white dress shirt, carrying two black hard briefcases with brushed silver metal corners)`
* **视觉红线（DON'T）**：严禁二次元、动漫、手绘插画或 3D CG 质感；不要画成戴厚框眼镜的白发老头（避免与古德里安混淆），也不要出现反派阴鸷眼神或动漫催眠光环。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：ARRI Alexa Mini LF + 85mm f/1.4 Cooke 电影人像镜头，古典学院书房暖光侧逆照亮，中年日本教员着合身炭灰西装双手稳提银边黑色手提箱，微微欠身致意。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, a real-life polite 45-year-old Japanese male academy psychological counselor with lean upright posture, neat short dark hair slightly greyed at the temples, gentle observant eyes with quiet weariness, dressed in a tailored charcoal wool single-breasted suit, crisp white dress shirt and muted slate tie, standing in an ivy-league wood-paneled study holding two sleek black hard cases reinforced with brushed silver metal corners, warm tungsten desk lamp mixing with cool overcast window light, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款演员面部骨相与西装剪裁，横向排布 6 格核心情绪特写（温和礼貌、躬身微笑、审慎记录、惊讶微震、枪声危机大喊、触及记忆愧痛的沉凝目光）与正/侧/背定妆三视图。

```text
Live-action film costume turnaround and 2x3 expression contact sheet of the exact same 45-year-old Japanese male actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral studio backdrop, showing full front/side/back tailoring of the charcoal suit and six emotional close-ups: gentle counselor composure, polite bow smile, clinical notebook scrutiny, startled shock, urgent crisis shout, and shadowed reluctant empathy, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜（建议比例 `--ar 21:9`）

* **镜头设计**：古典书房桌前宽银幕实拍，桌面铺开两只打开的银边黑色密码箱——一只暴露在泡沫槽中泛着钢质油光的黑龙鳞与紧凑型银黑半自动袖珍手枪（无商标），另一只竖立着透出淡黄光晕、内悬微型红龙幼崽的厚壁圆柱玻璃罐，富山雅史在暖冷交织的台灯光下向年轻新生推开禁忌世界之门。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, moody mahogany-paneled European academy study at dusk, the polite 45-year-old Japanese male counselor in a charcoal suit leaning calmly beside two opened black silver-edged specimen cases on a heavy oak desk; one case cradles a palm-sized matte-steel shield-shaped black dragon scale in dark foam beside an unbranded compact vintage pocket pistol, while a thick cylindrical glass jar glows pale amber with preserved liquid holding a tiny sleeping crimson winged reptile specimen catching subtle optical refraction inside the glass, warm practical library lamp glow vs cool evening window haze, authentic natural skin texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 真人主定妆剧照（2:3）
* `images/turnaround.png` — 真人角色三视图设定参考（16:9）
* `images/expression-sheet.png` — 核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 核心高光电影宽银幕分镜（21:9）
