# 苏茜 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`玄黑` / `暖棕` / `绯红`
* **核心意象符号**：无标哑光黑重型狙击步枪、暖色格子厨房围裙与热披萨、婴儿蓝温泉水汽、装着“爆血”影印件的牛皮纸信封袋
* **身高比例与演员选角锚点**：实拍 **21 岁**高挑清丽的中国青年女演员（约 **170–172cm**），身姿修长挺拔，一头乌黑顺滑秀发（战场时利落高束，居家时自然披肩），目光沉静果决而带有温润清醒的韧劲；兼具一线狙击手的干练冷峻与邻家大姐姐的温暖亲和力。
* **英文短视觉锁（`short_anchor_en`）**：`Su Xi (real-life poised 21-year-old 171cm Chinese female actor, sleek glossy jet-black hair, calm reserved dark eyes, wearing matte-black Lionheart tactical combat gear with heavy sniper rifle or cozy plaid kitchen apron baking pizza)`
* **视觉红线**：严禁画成性感暴露的网游女特工或柔弱哭泣的传统苦情女二；必须保持纯正中国女生面容与漆黑顺直发质；重型狙击枪严禁出现真实军火商商标；全片严格保持 35mm 真人电影摄影质感，绝不出现动漫、插画或 3D 游戏渲染感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：黄昏雨湿的哥特学院石砌阳台上，真实 35mm 电影中近景人像：21 岁高挑干练的中国女生苏茜，乌黑顺发利落束于脑后，沉静果决的深色眼眸中透着一抹温和坚韧，身穿修身哑光黑狮心会战术作战服，双手沉稳持握一杆无商标哑光黑重型反器材狙击步枪。

```text
Prestige Chinese/international youth-fantasy live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A poised, attractive 21-year-old Chinese female actress portraying Su Xi (Lionheart Vice President), natural harmonious East Asian features, sleek glossy jet-black hair tied neatly back in a clean ponytail with a few windblown damp strands, and calm reserved dark eyes radiating quiet resilience. Wearing a fitted matte-black tactical combat suit with subtle stitched utility harness and fingerless shooting gloves, holding an unbranded matte-black heavy .50-caliber anti-materiel sniper rifle with fluted barrel and precision optical scope along her side. Standing on a rain-damp carved limestone gothic academy balcony at twilight beneath cool slate-blue dusk skies and warm amber stone-sconce glow behind her. Authentic tactical fabric weave, rain droplets on gunmetal, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### A2. 日常宿舍围裙定妆差分（建议比例 `--ar 2:3`）

* **画面锚点**：诺顿馆暖阳午后宿舍小厨房内，同一位黑发中国女演员散发披肩、穿着舒适浅米色针织衫外系暖棕红格子厨房围裙，微笑端出一盘刚出炉的热气腾腾自制披萨，与战场形象形成温暖反差。

```text
Prestige Chinese youth-fantasy live-action drama still, candid medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. Same poised 21-year-old Chinese actress portraying Su Xi off-duty, glossy straight jet-black hair resting softly over her shoulders, natural glowing youthful skin, warm gentle open smile. Wearing a cozy cream knit sweater beneath a classic brown-and-crimson plaid cotton kitchen apron dusted lightly with flour, holding a wooden peel with a freshly baked bubbling homemade pizza emitting soft steam inside a sunlit vintage wooden dormitory kitchen. Golden late-afternoon window light, rich authentic knitwear and cotton textures, creamy bokeh, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 21 岁中国青年女演员的三视图定妆参考（哑光黑狮心会战术服+重型狙击枪）与四联核心情绪特写（1. 狙击镜后沉静专注眼神；2. 系格子围裙烤披萨温暖笑脸；3. 温泉池畔俏皮八卦遮嘴笑；4. 清晨九点阳光中体面放手的微涩浅笑）。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral warm-grey studio cyclorama. Same poised 21-year-old Chinese female actor with sleek jet-black hair, calm reserved dark eyes, wearing fitted matte-black tactical combat gear with an unbranded matte-black heavy sniper rifle. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) calm unblinking tactical sniper focus, 2) warm relaxed dorm smile in a plaid kitchen apron, 3) playful candid hot-spring teasing grin covering half her mouth, 4) bittersweet dignified closure smile glistening faintly in warm 9 a.m. golden sunlight. Realistic skin texture, authentic tactical nylon and matte metal, soft studio key light, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影分镜：狙击镜冷雨与厨房暖光对照（建议比例 `--ar 16:9`）

* **镜头设计**：冷暖双画幅实拍分镜研究：左幅为月夜暴雨哥特钟楼上冷静架起黑铁重狙扣动扳机的狮心会副会长；右幅为金色阳光透窗的诺顿馆厨房里穿着格子围裙端出热披萨温柔微笑的邻家学姐。

```text
Live-action youth-fantasy split-screen diptych film still, shot on ARRI Alexa 65 with 50mm Cooke cinema prime lens. Left half: in cold slate-blue moonlit gothic rain on a stone rooftop, the poised 21-year-old Chinese actress Su Xi in matte-black tactical combat gear lies prone behind an unbranded matte-black heavy sniper rifle, raindrops beading on the scope as her calm dark eyes lock on target. Right half: in warm golden afternoon sunlight inside a cozy wooden dorm kitchen, the exact same black-haired actress wears a classic plaid cotton apron over casual knitwear, holding a steaming freshly baked pizza with a gentle reassuring smile. Authentic rain splashes, warm oven steam, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：暗廊交出“爆血”残卷的清醒守望（龙族Ⅱ）（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》听证会风暴夜，卡塞尔学院幽暗石砌走廊门前，身着深色学院大衣的苏茜站在门外冷青逆光中，将一份装着“爆血”残缺羊皮卷影印件的厚重牛皮纸信封冷静递给门缝后方金发蓝眸的死敌恺撒，目光坦荡而倔强：“我喜欢他，跟他喜欢我，是没有关系的两件事。”

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a dimly lit stone gothic dormitory corridor at night. Framed in an atmospheric doorway, the tall 21-year-old black-haired Chinese actress Su Xi in a dark tailored coat holds out a thick unbranded manila envelope filled with photocopied ancient parchment pages toward a tall blonde European male student standing in warm golden room light. Her reserved dark eyes are fiercely steady, calm, and unyielding despite faint exhaustion, cold slate-blue hallway shadow contrasting against warm amber interior spill. Rich wool, paper, and stone textures, anamorphic lens flare, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆剧照、差分、三视图、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 狮心会哑光黑战术服重型狙击手定妆剧照
* `images/portrait-casual.png`（`2:3`）— 诺顿馆格子围裙烤披萨日常定妆差分
* `images/turnaround.png`（`16:9`）— 演员三视图与黑战术服狙击枪服化道定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪特写表情参考表
* `images/storyboard-01.png`（`16:9`）— 冷雨狙击手与暖光厨房围裙双面对照分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅱ》走廊交出“爆血”残卷信封宽银幕分镜
