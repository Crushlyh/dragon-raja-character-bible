# 塞尔玛 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`海军灰蓝 (#253B52)` / `荧光心电绿 (#3CD087)` / `江雾暗青 (#1B2C33)`
* **核心意象符号**：心电与氧气监护仪表盘、单边船载耳麦、风雨中抱紧的反器材狙击枪弹匣、没来得及拿到的实习满分
* **身高比例与选角锚点**：约 `165 cm`、19–22 岁拉丁裔年轻女性演员，浅橄榄健康肤色，深棕微卷发扎成利落马尾，清亮纯挚的棕色双眸带有大学低年级实习生的青涩与勇敢
* **英文短视觉锁（Short Anchor）**：`Selma (real-life 20yo Latin-heritage young female academy intern, 165cm slim athletic build, warm olive skin, dark brown wavy hair in a practical ponytail, wearing a dark navy waterproof expedition jacket over grey knit top with a single-ear wired ship comms headset)`
* **视觉红线（DON'T）**：严禁二次元、动漫、手绘或 3D CG 质感；严禁浓妆艳抹或暴露着装，必须贴近暴雨内河科考船上湿冷真实的实习舰员质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：ARRI Alexa Mini LF + 85mm f/1.4 Cooke 电影人像镜头，摩尼亚赫号狭窄前舱实拍，荧光绿监护屏幕微光映在拉丁女孩专注紧张的脸庞，单耳戴船用耳麦。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, a real-life 20-year-old Latin-heritage female research vessel intern, 165cm slim build, warm olive skin with subtle freckles, dark brown wavy hair tied back in a neat ponytail with loose wispy strands, big expressive dark brown eyes filled with earnest rookie concentration, wearing a dark navy weatherproof shipboard utility jacket over a grey crewneck knit sweater and a single-ear wired communications headset, soft eerie green glow from off-screen sonar and vital-signs monitors against cool steel ship cabin shadows, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款演员面部特征与船用工装外套，横向排布 6 格核心情绪特写（认真值守、发现水下奇迹的欣喜、断绳瞬间的失血惊惶、目睹巨龙跃起时的呆滞震骇、咬牙抱弹冲上甲板的勇毅、温柔苦笑说宁愿换回学长学姐）与正/侧/背定妆三视图。

```text
Live-action film costume turnaround and 2x3 expression contact sheet of the exact same 20-year-old Latin female actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral studio backdrop, showing full front/side/back navy expedition jacket, cargo trousers and deck boots alongside six emotional close-ups: attentive intern watch, excited wonder, drained pale alarm, wide-eyed stunned terror, gritted storm-deck resolve, and gentle bittersweet smile, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜（建议比例 `--ar 21:9`）

* **镜头设计**：三峡暴雨夜摩尼亚赫号颠簸后甲板宽银幕实拍，塞尔玛浑身湿透、救生背心被江风吹掀，怀里紧紧抱住沉重长狙弹匣箱跑向手持长狙的船长，船灯刺破雨幕，船尾浑浊江水暗潮翻涌藏着致命杀机。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, rain-lashed steel deck of a river research vessel at stormy night in the Three Gorges canyon, the rain-soaked 20-year-old Latin female intern in a dark navy waterproof jacket and utility harness bracing against rolling waves while tightly clutching a heavy matte-green metal sniper ammunition case and large magazines toward an older bearded captain with a long-range bolt-action rifle, harsh tungsten ship floodlights slicing through torrential rain spray and mist, churning dark river swells lurking ominously right behind the stern rail, intense practical weather atmosphere, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 真人主定妆剧照（2:3）
* `images/turnaround.png` — 真人角色三视图设定参考（16:9）
* `images/expression-sheet.png` — 核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 核心高光电影宽银幕分镜（21:9）
