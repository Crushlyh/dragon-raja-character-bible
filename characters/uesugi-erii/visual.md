# 上杉绘梨衣 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`绯红` / `纯白` / `樱粉` / `暗褐`
* **核心意象符号**：手写小本子、红白巫女服 / 白塔夫绸裙、橡皮小黄鸭、樱红色长刀、东京天空树明信片
* **角色一致性锚点**：暗红/淡褐长发 + 深红镜面瞳 + 红白巫女服或白塔夫绸裙 + 小黄鸭与手写本

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：身着精致红白传统巫女礼服的高挑少女站在夜雨神社廊下，暗红色及膝长发垂落肩头，深红眼瞳清澈如静湖却带着一丝落寞；左手抱着写满字迹的小本子，右手捏着一只亮黄色橡皮小鸭，身旁斜倚樱红色长刀。

```text
Character concept portrait of a breathtakingly delicate yet haunting 19-year-old Japanese maiden (Uesugi Erii) standing on an ancient wooden Shinto shrine veranda in rain, ankle-length dark crimson hair, deep ruby-red glasslike eyes with faint innocent sorrow, wearing ornate crimson-and-white traditional Miko priestess robes, holding a small handwritten notebook and a tiny yellow rubber duck while a cherry-red katana leans beside her, soft lantern light, semi-realistic anime cinematic painting style, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：海面冰山·言灵“审判”（龙族Ⅲ上）/ 东京天空树雨夜（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：东京大雨与夕阳交替：白色露肩裙的绘梨衣站在东京天空树下或海面冰山之上，回眸望向身边的 Sakura，背后是粉灯光柱刺破云层的东京夜景与漂浮小黄鸭。

```text
Heartbreaking poetic cinematic wide shot overlooking glowing neon Tokyo and the pink-lit Tokyo Skytree at twilight after rain: Uesugi Erii in a white off-shoulder taffeta dress and white ribbon headband smiles softly while holding up a small notebook toward Lu Mingfei, glowing pink clouds and distant cherry blossom petals drifting in warm sunset rim light, Makoto Shinkai meets dark urban fantasy cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 红白巫女服手写本与小黄鸭定妆立绘
* `images/portrait-date.png`（`2:3`）— 淡褐短刘海+白色露肩塔夫绸裙东京约会装（可选）
* `images/storyboard-01.png`（`21:9`）— 东京天空树下“世界上最暖和的地方”电影分镜
