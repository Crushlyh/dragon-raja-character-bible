# 帕西诺 & 兰斯洛特 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）  
> **防混淆提醒**：帕西诺（Pacino，学生会黑西装礼仪干部/二期三副）绝非《龙族Ⅱ–Ⅳ》异色瞳秘书帕西·加图索，严禁画成遮眼刘海与异色瞳！

## 一、视觉色板与实拍锚点

* **视觉主色调**：`学生会暗红黑西装 (#231C20)` / `狮心会战术黑 (#1B1D22)` / `郁金香明黄与绯红玫瑰 (#E8C547 / #B0242B)`
* **核心意象符号**：学生会预印会员证信封与二期鱼雷舱仪表（帕西诺）、黑色模块化突击卡宾枪与整温室黄白郁金香＋红玫瑰（兰斯洛特）
* **身高比例与选角锚点**：两位均约 `181–182 cm`、20–22 岁欧美高年级学院精英男性演员。帕西诺清爽热情、西装笔挺毫无遮眼刘海；兰斯洛特具法兰西贵气轮廓与战地指挥官干练锐气
* **英文短视觉锁（Short Anchor）**：`Pacino & Lancelot (two real-life handsome 21yo European male senior elite academy officers: Pacino 181cm neat short brown hair with normal warm eyes in a sharp charcoal Student Union suit holding a crisp white membership envelope; Lancelot 182cm refined French jawline in a dark tailored Lionheart coat or black tactical vest holding either a modular assault carbine or a huge bouquet of yellow-white tulips and red roses)`
* **视觉红线（DON'T）**：严禁二次元、动漫、手绘或 3D CG；严禁给帕西诺加上长刘海遮眼或冰蓝/暗金异色瞳（那是另一角色帕西·加图索）。

## 二、AI 实拍电影绘图提示词

### A. 双人学长定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：ARRI Alexa Mini LF + 85mm f/1.4 Cooke 电影人像镜头，卡塞尔学院古典拱廊侧光下双人站姿定妆——左侧帕西诺穿学生会黑西装微带暗红领带礼貌微笑持会员证信封，右侧兰斯洛特穿狮心会黑大衣与白衬衫气质沉稳略带法兰西绅士锐意，一动一静展现两大社团实务核心。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic dual-character medium portrait from thighs up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, two real-life 21-year-old European male elite college officers standing inside an ivy-league stone colonnade: on the left, Pacino (181cm, neatly parted light-brown hair clearly showing both normal friendly hazel eyes, crisp black tailored suit with muted crimson tie, extending a thick white membership envelope with a courteous smile); on the right, Lancelot (182cm, refined French features, swept dark chestnut hair, sharp tailored black Lionheart wool overcoat over white collared shirt holding a dark leather society ledger with calm poised authority), soft overcast afternoon sidelight, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no heterochromia, no hair covering eyes, no text, no watermark
```

### B. 双子角色造型与核心情绪表情表（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定两位演员截然不同的面孔特征与服饰体系，横向排布 2×3 表情与双场景切换对照（帕西诺：宿舍礼貌迎新微笑、二期声呐失踪惊呼、鱼雷舱紧张值守；兰斯洛特：夜袭指挥冷峻呐喊、直面君焰的惊震喃喃、推开一温室黄白郁金香与红玫瑰病房时“这样好些了”的优雅微挑眉）。

```text
Live-action film dual costume study and 2x3 expression contact sheet of the exact same two European male actors from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral studio backdrop: top row shows Pacino in charcoal Student Union suit and navy shipboard deck jacket across three states (warm diplomatic welcome smile, shipboard sonar-loss shock, torpedo-bay intense focus); bottom row shows Lancelot in dark tactical assault vest and smart French smart-casual coat across three states (gritted battlefield withdrawal shout, fire-lit awe witnessing ancient flames, and satisfied wry French smile holding yellow-white tulips and red roses), subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》第八幕卡塞尔暗夜草坪石墙战术掩体宽银幕实拍（主焦兰斯洛特指挥双组交叉火力迎击君焰爆发瞬间）——兰斯洛特身穿黑色凯夫拉战术背心单膝隐在矮石墙后，手持加装 40mm 榴弹发射器的无标黑卡宾枪大吼全员避险，前方百米处橘白高温真火爆炸气浪掀翻草皮与夜雾，火光将这位法国副会长冷峻坚毅的脸庞骤然映亮。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, tense rainy midnight ambush across a sprawling gothic academy lawn; behind a low mossy stone parapet in the left foreground, 21-year-old French Lionheart vice-president Lancelot in matte black tactical vest and headset crouches holding an unbranded matte-black modular tactical assault carbine with an under-barrel 40mm launcher, turning his head to shout an urgent withdrawal warning as hot orange-white explosive firelight erupts across the distant chapel yard, illuminating flying shell casings, damp grass, and sharp determination across his face while teammate tactical silhouettes break for cover, gritty practical pyrotechnic glow, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 双人真人主定妆剧照（2:3）
* `images/turnaround.png` — 双人服饰与造型三视图参考（16:9）
* `images/expression-sheet.png` — 双人核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 夜袭交叉火力与君焰照亮宽银幕分镜（21:9）
