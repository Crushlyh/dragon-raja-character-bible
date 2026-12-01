# 安德鲁·加图索 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）  
> **人物考据锚点**：微胖白皙的意大利加图索家族中年贵族法务官僚，端正严整的贵族西装下藏着随时被“不按套路出牌”气到脸颊抽搐的喜剧反差感。

## 一、视觉色板与实拍锚点

* **视觉主色调**：`象牙白` / `官僚炭灰` / `尴尬绯红`
* **核心意象符号**：精装皮面《亚伯拉罕血统契》法典、成叠校董会弹劾调查报告、夏威夷花环与加冰透明烈酒杯、泳裤躺椅
* **身高比例与选角锚点**：原著未明示精确厘米数，选角采用身高约 172–175 cm、体型微胖、面部皮肤白皙的中年欧美性格演员，自带“严肃认真却老被捉弄的教导主任/家族律师”喜剧气质。
* **英文短视觉锁（Short Anchor）**：`Andrew Gattuso (real-life middle-aged European character actor, slightly chubby build, fair pale skin, neat swept-back brown-grey hair, pompous aristocratic legal demeanor, wearing a crisp tailored dark charcoal three-piece suit, white dress shirt, silk tie, clutching a leather-bound Abraham Bloodline Covenant book and thick investigation dossiers)`
* **视觉红线（DON'T）**：严禁画成高大帅气冷酷型男或阴森反派魔头；严禁出现任何商业酒瓶商标、流行巨星具象肖像或版权超级英雄图案；严格保持 35mm 欧洲律政轻喜剧与暗黑奇幻交织的电影摄影质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：卡塞尔学院英灵殿哥特听证会大厅内，微胖白皙的中年贵族安德鲁·加图索身穿剪裁板正的深炭灰三件套西装与白衬衫，一脸严肃地用手指轻整领口，另一只手按在红木桌面上厚厚一叠弹劾报告与皮面《亚伯拉罕血统契》上，微胖白皙的脸颊因隐忍怒火微微抽动，神态既自负又带着几分即将被气炸的喜剧紧绷感。

```text
Prestige international dark-fantasy legal-comedy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A slightly chubby, fair-skinned middle-aged European character actor portraying Gattuso family legal envoy Andrew Gattuso, with neatly combed dark-grey hair, rounded aristocrat cheeks twitching slightly in suppressed indignation, adjusting his crisp white collar with one hand while pressing the other onto a thick leather-bound legal tome and stacked investigation dossiers on a gothic oak hearing desk. Wearing an immaculate tailored charcoal-grey three-piece wool suit and muted silk tie inside a dimly lit stone gothic assembly hall. Balanced warm tungsten overhead and cool stained-glass rim light, realistic fine wool weave and natural skin pores, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款微胖白皙中年欧陆男演员的面孔特征、板正炭灰三件套西装与手持法律典籍道具，左半幅排布全身正/侧/背定妆三视图，右半幅展示四联喜剧与破防情绪特写。

```text
Live-action film costume turnaround and 2x2 expression contact sheet of the exact same slightly chubby, fair-skinned middle-aged European actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral light-grey studio backdrop. Left half shows full-body front, side profile, and back tailoring of his crisp charcoal-grey three-piece aristocratic suit, polished leather shoes, and leather-bound legal code book; right half shows a 2x2 emotional close-up grid: 1) pompous chin-up collar-adjusting arrogance, 2) dizzy bewildered stare after downing an unfamiliar iced clear spirit wearing a bright flower lei, 3) furious face flushing red while slamming dossiers on a desk, 4) stunned eye-bulging humiliation during roaring mocking applause. Realistic skin pores and tailored wool texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：英灵殿听证会惨遭嘲讽与“社死”溃败（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》英灵殿公审高潮。画面前景右侧，微胖白皙的安德鲁站在长桌后拍案怒视，脚边散落被摔开的报告、西餐厅消费底单与大屏幕虚假超级英雄滑稽新闻；而画面对面席位上，身穿红花衬衫的副校长正笑眯眯扭胯挤眉弄眼挑衅，听众席上一众身穿墨绿校服的学生爆发出震耳欲聋的讽刺掌声，令安德鲁涨红了脸瞪得眼眶几乎裂开。

```text
Live-action dark-fantasy satirical courtroom film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside the grand stone gothic Valhalla assembly hall. In the foreground right behind a polished oak council table strewn with scattered dossiers and an unbranded luxury restaurant receipt, slightly chubby fair-skinned middle-aged envoy Andrew Gattuso in his immaculate charcoal three-piece suit stands stiffly, his face flushed deep crimson with bulging eyes and trembling cheeks in utter humiliated outrage. Across the aisle, blurry out-of-focus rows of uniformed college students erupt into thunderous mocking applause while a scruffy red-Hawaiian-shirted vice principal winks outrageously from afar. Rich gothic stone architecture lit by warm theater chandeliers and projector screen glow, authentic fabric and wood reflections, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照、三视图与电影宽银幕分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 英灵殿炭灰三件套钦差正装定妆剧照（2:3）
* `images/turnaround.png` — 微胖体型与法务正装全身三视图（16:9）
* `images/expression-sheet.png` — 四联自负、宿醉、暴怒与社死表情表（16:9）
* `images/storyboard-01.png` — 《龙族Ⅱ》英灵殿听证会遭全场嘲笑社死宽银幕分镜（21:9）
