# 希尔伯特·让·昂热 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`鸦黑` / `银白` / `猩红`
* **核心意象符号**：胸袋鲜红玫瑰、英伦长柄黑伞、梅涅克断刀重铸花纹钢折刀、《诸界之暴恶》刺青
* **身高比例与演员选角锚点**：**185 cm** 英国老派贵族男演员（外观约 60–70 岁精悍英伦绅士，身姿如猎豹般修长挺拔，面容深邃刻痕却无大胡子），梳一丝不苟的**银白发**，眼神如青年猎豹般犀利冷冽的**银灰色瞳孔**（非近视老花，偶戴无度数玳瑁框眼镜掩锋芒）。
* **英文短视觉锁（`short_anchor_en`）**：`Distinguished century-old British gentleman actor (185cm, athletic panther-poised build, cleanly shaved weathered face with sharp silver-grey eyes, impeccably combed silver-white hair), wearing a bespoke jet-black three-piece British wool suit with a single fresh crimson rose pinned in the left breast pocket and holding an antique brass-inlaid Damascus folding knife.`
* **视觉红线**：严禁臃肿老态或圣诞老人式大胡子；左胸袋鲜红玫瑰与袖内花纹钢折刀不可缺席；全篇保持 35mm 真人实拍电影质感，绝不出现动画或手绘插画笔触感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 中近景/七分身红木书房实拍剧照。银白发梳理一丝不苟的英国绅士校长，面容有岁月雕刻的棱角，银灰眼眸却透着猎豹般的冷静与致命锋芒；着定制纯黑英伦三件套西装、胸袋别鲜红玫瑰，指间沉稳握持古朴嵌铜木柄花纹钢折刀。

```text
Prestige international live-action thriller cinema still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A dashing, dangerously charismatic 55-to-60-year-old 185cm British silver-fox gentleman lead actor portraying Principal Hilbert Jean Anjou: lean panther-like aristocratic posture, impeccably swept silver-white hair, razor-sharp calculating silver-grey predator eyes behind delicate thin-rimmed tortoiseshell non-prescription eyeglasses, wearing a poised polite yet lethally composed gentlemanly smile. Dressed in a razor-sharp bespoke jet-black British three-piece wool suit, crisp white shirt, slate-grey silk tie, and a single fresh crimson rose pinned cleanly in his left lapel buttonhole, one hand resting naturally near a polished black ebony umbrella handle at his side with zero knives. Standing inside a mahogany antique library study lined with leather-bound books, dramatic warm directional window chiaroscuro, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### A2. 玉藻前刺青战备差分剧照（建议比例 `--ar 2:3`）

* **画面锚点**：《龙族Ⅲ·中》褪去西装外套与衬衫的实拍造型，显露从脊背延伸至双臂的写实级朱砂红夜叉与靛青猛虎搏杀刺青《诸界之暴恶》，呈现百岁绅士之下最原始暴虐的屠龙者体魄。

```text
Prestige international live-action action thriller still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A lean, muscular silver-haired British gentleman actor turned three-quarters to show his bare back and shoulders covered in intricate traditional Japanese-style irezumi tattoos of vermilion yaksha demons and indigo tigers clashing amidst fire clouds, wearing tailored black wool trousers, holding a folded Damascus pocketknife in his right hand. Atmospheric warm wooden kendo dojo interior with rain mist outside sliding shoji doors, high-contrast directional rim lighting highlighting lean muscle scars and tattoo ink, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视定妆摄影棚中性深灰幕布实拍九宫格/三视图参考（正面/侧面/背面三件套西装与玫瑰细节 + 四组核心情绪表情特写）。

```text
Live-action film costume and expression reference sheet for the same silver-haired British gentleman actor in a bespoke jet-black three-piece suit with a fresh crimson rose in the breast pocket, shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views highlighting his 185cm upright panther posture and tailored suit drape; right half shows four close-up headshots: warm salon gentleman smile, cold silver-grey predator glare over tortoiseshell glasses, stoic focused Time-Zero strike expression, and quiet mournful grief with lowered eyes. Clean cinema studio key lighting, realistic skin pores and wool fabric weave, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：雨夜船腹·孤王撑伞（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》三峡暴雨船闸大远景压迫构图。倾翻的钢铁船腹漂浮在漆黑狂涌的江水里，昂热身着黑西装孤身稳立船底，单手撑开黑伞、另一臂温柔怀抱啼哭婴儿“钥匙”，周围数架直升机与巡逻艇的刺目白光探照灯穿透暴雨聚焦其身。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens. Epic wide shot on a torrential stormy night at the Three Gorges Dam lock. A colossal capsized steel ship hull floats in churning pitch-black river water. Standing completely alone and composed atop the slick wet hull is the slender silver-haired British gentleman in a soaked bespoke black three-piece suit holding a long black British umbrella, gently cradling a crying swaddled infant against his chest. Dozens of blinding cool-white searchlight beams from hovering helicopters and patrol boats cut through sheets of heavy practical rain to converge on him. Stark noir high contrast, anamorphic lens flares, authentic wet fabric and water spray, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

### D. 跨卷高光分镜：玉藻前剑决“时间零 vs 九阶刹那”（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ·中》传统木构道场雨夜实拍对决。昂热启动“时间零”化作极速残影，以花纹钢折刀正面架住白发剑圣犬山贺挥出的九阶“刹那”居合斩，高速摄影定格半空中悬停的飞溅木屑与雨滴。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a grand traditional Japanese cedar kendo hall as night rain pours outside open veranda doors. The silver-haired British gentleman in a bespoke black three-piece suit with a crimson rose in his breast pocket steps forward inside a subtle optical air-refraction distortion of Time Zero, parrying a blistering katana strike from an elderly white-haired Japanese swordmaster with an antique Damascus folding knife. Thousands of rain droplets and shattered cedar wood splinters hang frozen midair as if captured on a 1000fps high-speed camera, dramatic warm lantern light clashing with cold steel moonlight, practical wirework stunt choreography, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 红木书房纯黑三件套西装+鲜红玫瑰+花纹钢折刀定妆剧照
* `images/portrait-tattoo.png`（`2:3`）— 玉藻前赤膊显露《诸界之暴恶》刺青差分剧照
* `images/turnaround.png`（`16:9`）— 角色三视图与服化道定妆参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 三峡暴雨船闸倾翻船腹撑伞孤立宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 玉藻前道场“时间零 vs 九阶刹那”高速对决分镜
