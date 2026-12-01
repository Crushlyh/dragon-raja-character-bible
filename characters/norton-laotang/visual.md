# 罗纳德·唐（老唐 / 龙王诺顿） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`焦黑` / `青铜绿` / `熔岩橙`
* **核心意象符号**：布鲁克林做旧皮夹克、青铜城巨型齿轮、燃烧的白帝木匾、熔岩裂隙青铜龙躯
* **身高比例与演员选角锚点**：**22–25 岁美籍华裔青年男演员**，身高 **176 cm**、体型精悍灵活；面庞带着天生亲和力与喜剧感的“喜相”，略微随意的黑短发，最核心五官锚点为一对极具辨识度的**标志性下塌八字眉**；龙王态则由实拍演员面部捕捉结合工业级青铜熔岩半人半龙特化造型实现。
* **英文短视觉锁（`short_anchor_en`）**：`Young Chinese-American male actor in his early 20s from Brooklyn (176cm agile streetwise build, warm approachable round-cheeked face with iconic drooping eyebrows, tousled casual black hair), wearing a worn dark brown leather jacket over a faded grey hoodie, gaming headset slung around his neck.`
* **视觉红线**：人类态必须保持随和亲切的喜剧下塌眉与市井青年质感，严禁画成阴冷精致偶像男；龙王态须具备实体青铜铜锈与灼热熔岩裂隙质感，严禁网游化或非实拍手绘涂抹风。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照：布鲁克林街头青年老唐（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 纽约布鲁克林夜暮实拍剧照。年轻华裔青年身着做旧深棕皮夹克与连帽卫衣，脖子上挂着游戏耳麦、手里拎着一罐冰汽水，标志性的下塌眉毛配着毫无机心的大哥式爽朗笑脸，身后是湿润反光的城市霓虹与红砖街景。

```text
Prestige international live-action urban-fantasy cinema still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. An agile, street-smart 23-to-25-year-old 176cm Chinese-American male actor portraying Ronald Tang (Lao Tang): casual tousled black short hair, warm expressive comedic face with his signature slightly drooping eyebrows, lively dark-brown eyes and a relaxed carefree roguish big-brother smirk. Wearing a worn-in distressed dark-brown leather bomber jacket layered over a faded heather-grey pullover hoodie, an unbranded plastic gaming headset resting casually around his neck, and both hands tucked casually into his jacket pockets holding nothing. Leaning near damp Brooklyn red-brick corner storefront glass at dusk with warm tungsten streetlamp glow and soft traffic lights bokeh behind him, authentic worn leather creases, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视定妆棚中性深灰幕布实拍参考图。左侧展示老唐现代布鲁克林皮夹克造型三视图（正/侧/背），右侧四格特写记录憨厚大哥笑、吓破胆惊慌脸、草坪逃亡崩裂愧疚以及龙王态青铜熔岩黄金瞳怒容。

```text
Live-action film costume and expression reference sheet for the same young Chinese-American male actor with iconic drooping eyebrows in a worn dark brown leather jacket over a grey hoodie, shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views highlighting his relaxed Brooklyn street posture; right half shows four close-up headshots: cheerful teasing buddy grin, wide-eyed panicked grimace, guilt-stricken horrified denial in rain, and awakened dragon-sovereign grief-filled glare with glowing molten-gold irises. Realistic skin pores and distressed leather grain, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：三峡江底·青铜熔岩巨龙觉醒（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》三峡幽暗江底实拍结合好莱坞实体特效级巨兽分镜。融合参孙后的青铜与火之王诺顿撕裂沸腾牛奶状水幕，下半身是十余米长满棘刺的青铜重甲巨龙，上半身保留老唐青灰色人类面孔与燃烧熔岩裂隙的黄金龙瞳，暴怒而悲怆地凝视前方渺小身影。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens deep underwater in the dark Yangtze River abyss. A colossal ancient bronze-and-lava dragon sovereign (Norton fused with Samson) built with Hollywood practical-scale monster VFX erupts through churning boiling water, milk-white steam bubbles, and submerged corroded bronze temple ruins—an upper ash-grey humanoid torso retaining the young Chinese-American actor's recognizable facial features fractured by glowing molten-orange lava fissures, blazing molten-gold dragon eyes filled with grief and fury, seamlessly joined to a massive ten-meter bronze-armored serpent dragon body and fiery wings. Violent orange-gold underwater firelight clashes with deep murky emerald river depths and drifting silt, realistic heat distortion ripples underwater, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

### D. 跨幕记忆对照分镜：白帝城·最后一场茶会（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》序章东汉白帝城历史电影实拍分镜。冷暖撕裂的古木亭台内，素白广袖长袍的哥哥（李熊）在静谧午后阳光下凝望伏案执笔的苍白幼弟（康斯坦丁），桌上是粗瓷白茶花瓶与青翠葡萄；半开木门外则是万箭齐落与烈焰吞噬中翻转坠落的“白帝”巨匾。

```text
Live-action historical dark-fantasy epic film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside an ancient Han-dynasty wooden pavilion in Baidi City. Split warm-and-apocalyptic lighting: inside the quiet pavilion, soft afternoon sunbeams illuminate a low timber table holding a coarse porcelain vase with a single white camellia and fresh green grapes, where a serene young Chinese lord in flowing pure white silk robes watches gently over a fragile pale younger brother in white robes writing with an ink brush. Outside the half-open carved wooden doors rages an inferno of practical gasoline flames, thousands of whistling fire arrows, and a massive burning timber plaque crashing down in embers. Tactile silk fabric, drifting ash and smoke, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 布鲁克林皮夹克华裔青年老唐现代定妆剧照
* `images/turnaround.png`（`16:9`）— 现代赏金猎人人类态全身三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 三峡江底青铜熔岩巨龙诺顿觉醒宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 东汉白帝城亭台茶会与城破火海记忆对照分镜
