# 犬山贺 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`素白` / `暗金` / `靛青`
* **核心意象符号**：花白头发黑丝和服与《能战阎魔图》背脊刺青、传世名刀“鬼丸国纲”、玉藻前金粉舞姬、九阶极速“刹那”残影
* **身高比例与演员选角锚点**：实拍选角身高定标约 **180 cm**（穿木屐/皮履约 **183 cm**，原著未明示具体厘米数值，按八旬却体格矫健如巨熊的东亚老派黑道剑圣定标）；面部带 1945 年皮带钢扣抽伤的陈旧疤痕，发色花白，眉心战时紧锁深重“川字纹”，脊背纹有全背《能战阎魔图》刺青。
* **英文短视觉锁（`short_anchor_en`）**：`Venerable, bear-built 80-year-old scarred white-haired Japanese yakuza swordmaster actor (180cm muscular vigorous frame, weathered facial scars from 1945 leather-buckle lashes, deep brow crease), wearing a sleek black silk kimono with subtle dark indigo hakama loosely draped at the collar concealing a full traditional Enma back tattoo, gripping the crimson-hilted katana Onimaru Kunitsuna.`
* **视觉红线**：严禁画成瘦弱驼背老头；“鬼丸国纲”须保持深红色木柄；《能战阎魔图》须呈传统日式刺青实拍质感；全篇严守 35mm 真人电影摄影质感，绝不偏向日系夸张手绘或虚拟质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 玉藻前俱乐部奢华和室实拍中近景人像。花白头发、面颊留有陈旧伤疤的老派日本黑道剑圣身着黑色真丝和服与深靛青剑道袴，微敞领口隐约透出脊背与肩部的传统《能战阎魔图》刺青边缘，双手沉稳按着深红木柄太刀“鬼丸国纲”；背景玻璃舞池与暖金柔焦光影中，涂遍身金粉的玉藻前舞姬正若隐若现起舞。

```text
Prestige Japanese live-action yakuza dark-fantasy drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A formidable, bear-built 80-year-old white-haired Japanese yakuza swordmaster actor (Inuyama Ga, 180cm muscular vigorous build) with weathered facial scars, bushy brows, and a rugged charismatic half-smile masking lethal kendo authority. Wearing a tailored black silk kimono over dark indigo hakama trousers, collar slightly loosened to hint at traditional Japanese irezumi Enma demon tattoo ink across his shoulders and back, gripping the deep crimson-hilted legendary katana Onimaru Kunitsuna. Standing inside the opulent Tamamo-no-Mae club cedar gallery with seamless glass floor and blurred silhouettes of golden-painted female dancers glowing softly in warm amber bokeh behind him, authentic heavy silk weave and skin texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### A2. 《能战阎魔图》半裸决斗差分剧照（建议比例 `--ar 2:3`）

* **画面锚点**：玉藻前决战脱衣态实拍差分。在飘落竹叶与纸灯笼火光中褪去黑色真丝和服上衣，三分之二背转身露出雄浑体魄与整幅狰狞怒目的传统日式《能战阎魔图》背脊刺青，拔出“鬼丸国纲”蓄势踏步。

```text
Prestige Japanese live-action action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. The same scarred white-haired Japanese elder swordmaster turned three-quarters to show his broad muscular bare back and shoulders covered in an intricate traditional Japanese irezumi tattoo of the wrathful underworld king Enma amid dark flames, wearing dark indigo hakama trousers around his waist, holding the drawn katana Onimaru Kunitsuna with crimson wood hilt and an ivory paper fan tucked at his sash. Warm lantern light and drifting bamboo leaves inside a cedarwood hall, realistic muscle scars and tattoo ink texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚深灰中性幕布实拍三视图与四态核心情绪特写（正面/侧面/背面黑丝和服与赤膊《能战阎魔图》刺青造型 + 四组表情：玉藻前老板豪爽笑颜、眉锁川字纹剑圣威压、九阶刹那黄金瞳聚焦、临终伏膝温柔释然）。

```text
Live-action film costume and expression reference sheet for the same scarred white-haired Japanese elder yakuza swordmaster actor (180cm muscular build), shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views in black silk kimono and dark indigo hakama with crimson-hilted Onimaru Kunitsuna plus bare-backed view displaying the traditional Enma irezumi tattoo; right half shows four close-up headshots: jovial worldly club-owner laugh, stern deep-brow-creased kendo lion glare, blazing golden-eyed 9th-order Setsuna focus, and breathless peaceful final smile with lowered eyes. Clean cinema studio lighting, authentic silk weave and facial scar texture, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：玉藻前之夜·九阶刹那护友（龙族Ⅲ中）（建议比例 `--ar 21:9`）

* **镜头设计**：玉藻前俱乐部水晶玻璃穹顶轰然碎裂的暴雨夜。红牙飞檐隐匿的二联装高射机枪倾泻出两倍音速炽橙曳光弹幕，背景隐约可见惊慌散落的金粉舞姬；犬山贺强开九阶“刹那”（512 倍速）化作高速光学多重残影飞身跃至半空，将“鬼丸国纲”横挡左胸护心，替身下的银白发黑西装昂热硬生生接下满空暴雨般的子弹与迸溅火星。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside the shattered crystal-glass-roofed Tamamo-no-Mae club hall during a torrential night storm. Heavy twin anti-aircraft machine guns hidden along the crimson eaves pour blazing orange tracer rounds downward as golden-painted dancers scatter in blurred shadows behind. White-haired swordmaster Inuyama Ga triggers 9th-order Setsuna at 512x speed, leaving subtle optical motion-blur afterimages in midair as he dives across the rain-drenched glass floor with crimson-hilted katana Onimaru Kunitsuna pressed across his own heart to shield silver-haired Principal Anjou in a black suit beneath him. Hundreds of white-hot sparks explode off the steel blade amid heavy practical rain, splintered cedar wood, and shattering glass shards, high-contrast noir storm lighting, authentic stunt wirework, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 黑丝和服按刀“鬼丸国纲”与玉藻前背景定妆剧照
* `images/portrait-tattoo.png`（`2:3`）— 褪衣显露《能战阎魔图》背脊刺青半裸差分剧照
* `images/turnaround.png`（`16:9`）— 黑丝和服剑道服与阎魔刺青三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 九阶刹那残影横刀护心替昂热挡尽机枪弹雨宽银幕分镜
