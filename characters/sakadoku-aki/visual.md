# 酒德亚纪 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`幽蓝` / `青铜绿` / `暖金`
* **核心意象符号**：紧身纳米潜水服、脚蹼锚定钢爪、古代黄铜骨殖瓶、遗像前的白玫瑰
* **身高比例与演员选角锚点**：**163 cm**（穿制服鞋约 **165 cm**），22 岁清秀温润日本青年女演员；鹅蛋小脸柔和温婉，额前覆盖柔软直刘海，眉眼间自带邻家姐姐般宁静柔和的母性光辉，与明艳高挑的孪生姐姐酒德麻衣形成极强反差；水下危机中神色骤转为钢铁般的冷峻专注。
* **英文短视觉锁（`short_anchor_en`）**：`22-year-old gentle Japanese actress Sakadoku Aki (163cm, soft forehead bangs, warm modest East Asian features, tear-bright resolute eyes), wearing a sleek dark high-tech tactical diving wetsuit with clear visor helmet and metallic fin-claws.`
* **视觉红线**：严禁艳丽浓妆或御姐化造型；脚蹼锚定钢爪须精致写实，严禁夸张机甲外骨骼；保证面罩玻璃透光与内侧暖光可读性，严禁任何二维卡通或CG渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：深暗幽蓝的水下工作舱或长江暴雨甲板微光中，22 岁清秀温润的日本女专员身着紧身深色纳米战术潜水服，头盔透明面罩微启或内侧微光点亮她满含坚毅与泪光的清澈双眸、贴在额角湿润的柔软直刘海；怀中紧紧抱着斑驳沉重的古代黄铜骨殖瓶（龙卵），指尖磨破却绝不松手，展现外柔内刚的悲壮女武神气场。

```text
Prestige international youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A 22-year-old gentle, refined Japanese female actress portraying Sakadoku Aki (163cm, slender modest frame, natural soft skin, delicate forehead bangs dampened by river mist, quiet maternal warmth turning fiercely resolute in her tear-bright dark eyes). Wearing a form-fitting matte-black high-tech tactical diving wetsuit with streamlined silver neck ring, translucent pressurized helmet visor raised slightly with soft warm interior LED glow framing her face, tactical folding knife strapped at waist, clutching a heavy corroded ancient bronze urn tightly against her chest. Moody deep-teal storm river night lighting on a steel rescue launch deck, drifting rain spray and mist, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：真人演员定妆三视图（展示纳米潜水服全身比例与脚蹼金属锚定钢爪结构）及四向情绪表情特写（礼貌温婉微笑 / 水下专注戒备 / 触发龙文灵视迷离惊惧 / 密室举灯流泪告白）。

```text
Live-action film production character sheet and expression study shot on ARRI Alexa 65 with 50mm cinema prime lens, clean neutral dark slate studio backdrop. Same 22-year-old gentle Japanese actress in sleek matte-black tactical diving wetsuit (left: three-angle full-body costume turnaround clearly showing retractable metallic steel anchor claws on dive fins, waist tactical knife, and streamlined dive harness; right: four close-up cinema emotion stills: 1. warm polite sisterly smile in damp bangs, 2. razor-focused underwater alertness inside clear visor, 3. dazed pale horror during ancient script hallucination, 4. heartbreaking tear-streaked silent confession illuminated by interior helmet light). Natural skin texture, consistent facial proportions, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：青铜地宫·最后的唇语（与叶胜共镜）（建议比例 `--ar 21:9`）

* **画面锚点**：坍塌的古老青铜水下地宫深处，斑驳蛇首铜像与崩裂岩壁在浊流中倾颓。亚纪举起强光氙气潜水手电照亮头盔面罩内满是泪痕的清秀面庞，隔着冰冷江水无声吐露压抑五年的爱意，与对面露出熟悉安心坏笑的叶胜紧紧相拥道别。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, 50 meters underwater inside a collapsing ancient bronze subterranean city. Towering corroded bronze walls and serpent-headed reliefs fracture and crumble in turbulent silt-filled dark teal water behind them. A gentle Japanese female diver in a sleek dark tactical wetsuit holds her xenon dive flashlight upward to illuminate her tear-streaked face and damp bangs inside her clear helmet visor, silently mouthing a final five-year confession. Facing her, her handsome Chinese partner tilts his mouth into his familiar roguish, fiercely reassuring half-smile, silently mouthing 'I love you too' as he pulls her tightly into his arms amid rising silver air bubbles. Dramatic shafts of cold xenon light cutting through bronze dust, warm close helmet glow, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆立绘、三视图、表情表与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 深潜战术潜水服怀抱黄铜骨殖瓶真人定妆剧照
* `images/turnaround.png`（`16:9`）— 演员多角度定妆与脚蹼锚定钢爪三视图
* `images/expression-sheet.png`（`16:9`）— 核心情绪表情表与面罩内微光哭泣参考
* `images/storyboard-01.png`（`21:9`）— 青铜地宫最后的无声唇语告别宽银幕剧照（与叶胜共镜）
