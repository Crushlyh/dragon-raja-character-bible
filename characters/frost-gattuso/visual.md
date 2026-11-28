# 弗罗斯特·加图索 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`寒霜银` / `暗灰` / `熔钻白`
* **核心意象符号**：银柄手杖、深红色胸袋真丝手帕、万年冰封肃穆神情、罗马地下 800 米花岗岩金库、碳晶格化白色粉末
* **身高比例与演员选角锚点**：真实 **180cm**（着皮鞋约 182cm）的消瘦严峻老年欧洲贵族男演员，两鬓银灰花白、头顶微秃，面部骨骼深邃冷削如寒霜大理石，常年披黑色丝绒领高定长风衣或深炭黑西装，单手紧扶银柄手杖。
* **英文短视觉锁（`short_anchor_en`）**：`Frost Gattuso (real-life gaunt austere elderly 180cm Italian aristocrat actor, receding silver-grey hair, cold steel-grey eyes, immaculate dark charcoal Italian formal suit with a crimson silk pocket square and velvet-collared dark overcoat, gripping an ornate silver-headed walking cane)`
* **视觉红线**：严禁画成滑稽贪婪老头或臃肿阴险反派；必须体现欧洲百年贵族议会实权大管家的冷硬威仪与克制悲壮；全套设定与分镜严格锁定 35mm 真人电影实拍质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：哥特与巴洛克石柱大厅阴影下，秃顶而鬓角银灰、面容消瘦如万年冰封的老年意大利贵族弗罗斯特·加图索身穿剪裁极致的深炭黑丝绒领正式大衣，胸袋点缀一枚深红色真丝手帕，双手或单手扶着雕花银柄手杖，眼神冷峻审视着整个秘党棋局。

```text
Prestige international dark-fantasy live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A stern, gaunt, frost-faced elderly 180cm Italian aristocratic male actor portraying Frost Gattuso, with receding silver-grey hair at the temples, deep-set cold steel-grey eyes, severe noble facial bone structure, and marble-like frozen composure. Wearing an immaculate tailored dark charcoal Italian formal suit beneath a black velvet-collared formal overcoat with a neatly folded deep crimson silk pocket square, gripping an ornate brushed-silver-headed walking cane. Set inside a shadowy European baroque marble council hall with soft cool north-window light and distant warm candlelight bokeh, authentic heavy wool and velvet textures, natural aged skin detail, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 180cm 银灰鬓角秃顶意大利老贵族演员的三视图与四联神态表，锁定深黑高定西装大衣、深红胸袋手帕与银柄手杖比例。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral dark slate-grey studio backdrop. Same gaunt austere elderly 180cm Italian male actor with receding silver-grey hair and cold steel-grey eyes in a tailored dark charcoal suit, black velvet-trimmed coat, crimson pocket square, and silver-headed walking cane. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) icy frozen parliamentary glare judging from across a table, 2) weary closed-eye patriarch sigh with subtle exhaustion, 3) rare explosive rage with tightened jaw and flared nostrils, 4) stunned tragic recognition shifting into fearless resolve facing blinding white light. Natural aged skin texture, authentic tailored wool creases, soft directional studio light, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：罗马地下 800 米金库锁死绝唱（龙族Ⅳ）（建议比例 `--ar 21:9`）

* **镜头设计**：罗马银行地下 800 米堆满黄金与花岗岩防弹门的巨型金库长廊内，面对步步逼近的炽白热浪与白袍“死神”模糊身影，弗罗斯特拄杖纹丝不动，最后一秒用加密手机终端向 EVA 移交权限永久锁死金库，周身空气热畸变与白色碳晶飞灰如风雪飘散。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens 800 meters underground inside a colossal granite-and-steel bank vault corridor in Rome lined with stacked gold bullion. Elderly Frost Gattuso in his dark formal coat stands unflinchingly leaning on his silver-headed cane against blinding white supernatural heat-haze distortion radiating from an indistinct white-shrouded silhouette down the corridor. Holding an unbranded glowing encrypted mobile terminal in one hand to lock the vault with EVA while reaching calmly inside his coat, sparkling white carbon-crystal ash and fine metallic dust swirl through harsh fluorescent ceiling lights and searing white backlight. Hollywood practical pyrotechnic heat distortion and debris VFX, anamorphic lens flares, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷电影宽银幕分镜：Splendid 酒店校董会发难（龙族Ⅱ）（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》高档酒店烛火黑橡木长桌旁，弗罗斯特冷冷扶杖注视对面从容优雅的昂热校长，身后百叶窗投下冷峻线条，将巨额财务账单与“尼伯龙根计划”的政治压迫感推向极致。

```text
Live-action dark-fantasy political thriller film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside the shadowy candlelit boardroom of the Splendid Hotel. Frost Gattuso sits rigid and commanding in his tailored dark suit with crimson silk pocket square, gripping his silver-headed cane and resting one hand beside a brass table bell and thick budget dossiers across the long dark oak table from Hilbert Jean Anjou. Venetian-blind twilight streaks cut through warm amber candelabra shadows, intense boardroom power tension, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成真人定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 扶银柄手杖冷峻老贵族定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与高定黑西装/银杖服化道参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪表情参考表
* `images/storyboard-01.png`（`21:9`）— 罗马地下 800 米金库直面死神锁死通道宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅱ》Splendid 酒店校董会对峙宽银幕分镜
