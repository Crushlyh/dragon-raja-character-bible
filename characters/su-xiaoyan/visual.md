# 苏小妍 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）  
> **人物考据锚点**：曾任《丝路花雨》舞团台柱的四十余岁冻结龄美人，普通人类母亲；素颜鹅蛋脸、舞者修长白腻双腿、怀抱捆扎小枕头对抗神明记忆抹除。

## 一、视觉色板与实拍锚点

* **视觉主色调**：`柔白真丝` / `葡萄酒暗红` / `暖暮金`
* **核心意象符号**：米白花边真丝睡裙、怀中捆扎的小枕头、床头酒心巧克力与玩偶、水钻高跟拖鞋、圣心仁爱医院滚烫蒸汽走廊、落日河畔母子旧照
* **身高比例与选角锚点**：原著未明示精确厘米数，选角采用身高约 166–168 cm、舞者出身拥有修长白皙双腿与纤美身段的 40 岁上下中国冻龄女演员；清秀鹅蛋脸自带“二十余岁少女娇憨感”，切忌显老或憔悴。
* **英文短视觉锁（Short Anchor）**：`Su Xiaoyan (real-life ageless 40yo Chinese woman actress looking remarkably youthful like a former classical dancer, delicate oval face, luminous fair skin, medium-length soft black hair, slender long legs, wearing a loose lace-trimmed ivory silk nightgown with a knit throw and rhinestone-studded heeled slippers while hugging a small tied pillow in a quiet private hospital room)`
* **视觉红线（DON'T）**：严禁将其表现为苍老疲惫的普通中年妇人或阴森恐怖的精神病人；严禁赋予任何混血种黄金瞳、刀剑武器或超自然光效；严格保持 35mm 华语现实主义与暗黑奇幻交汇的电影摄影写实质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：深夜落雨的圣心仁爱医院单人病房内，窗外雨丝与薰衣草香氛台灯的暖黄光线交织。冻龄美貌宛如二十余岁少妇的苏小妍穿着柔和的米白色花边真丝睡裙、肩披薄绒毯坐在床边，怀里小心抱着一只用丝带捆好的小枕头，床头柜边放着半盒金箔酒心巧克力，脸上带着既天真娇憨又微微失神的忧郁神情。

```text
Prestige Chinese urban-fantasy live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A remarkably youthful, ageless 40-year-old Chinese actress portraying former classical dancer Su Xiaoyan, possessing a delicate classical oval face, luminous fair skin, soft medium-length dark hair framing her cheeks, and slender dancer limbs, wearing a relaxed lace-trimmed ivory silk nightgown with a thin wool blanket draped over her shoulders while cradling a small white pillow tied carefully with a ribbon against her lap inside a quiet, softly lit upscale private hospital bedroom. On the nightstand beside plush dolls sits an open unbranded box of gold-foil liqueur chocolates and a warm glass of milk; cool rain streaks down the dark glass window behind her contrasting with warm amber bedside lamp light. Authentic silk sheen, natural skin pores, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款冻龄舞者女演员的面部骨相、柔顺黑发与米白花边真丝睡裙/薄毯质地，左半幅排布正面、侧面与背面全身造型三视图（含镶水钻高跟拖鞋与赤足切换对照），右半幅排布四联情绪特写。

```text
Live-action film costume turnaround and 2x2 expression contact sheet of the exact same ageless 40-year-old Chinese actress from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral warm grey studio backdrop. Left half shows full-body front, side profile, and back tailoring of her ivory lace-trimmed silk nightgown, draped knit throw, slender dancer legs, and rhinestone-studded heeled slippers; right half shows a 2x2 emotional close-up grid: 1) playful sheepish smile hiding chocolate like a young girl, 2) tipsy playful pouting while flipping a magazine, 3) vacant stunned silence as bright tears spill down her cheeks, 4) trembling raw maternal heartbreak crying out her missing son's name. Natural luminous skin texture, fine silk creases, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：滚烫走廊觉醒唤出“楚子航”（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅳ》医院尼伯龙根逃亡高潮，无穷尽扭曲医院走廊的地板在奥丁降临的威压下炽热如蒸汽熨斗，水钻拖鞋早已被丢在后方楼梯。光着双脚跑到满脚水泡的苏小妍倚在昏暗长椅边，任由诺诺替她套上作战靴，高温热浪将她脸上的泪水迅速蒸腾成细微水雾，在绝对寂静与远方隐约雷蹄声中终于哭着喊出被神明抹除的名字：“他叫楚子航”。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a dimly lit, endlessly warping hospital corridor Nibelungen at night. Barefoot with blistered feet after abandoning her rhinestone slippers, Su Xiaoyan in her ivory silk nightgown and draped blanket sits breathless beside a corridor bench as Nono's hands kneel out of frame to slip tactical boots onto her feet. Practical invisible heat-shimmer waves rise off the scorching linoleum floor, evaporating rain puddles into swirling backlit white mist while distant amber-gold firelight from Odin's approaching presence flickers down the misty hallway. Tears glisten on Su Xiaoyan's delicate oval face and vanish in the dry heat as she sobs softly in desperate maternal clarity. High-contrast cinematic storm-and-fire lighting, authentic practical steam VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照、三视图与电影宽银幕分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 圣心仁爱医院病房真丝睡裙抱枕定妆剧照（2:3）
* `images/turnaround.png` — 舞者体型与睡裙/水钻拖鞋全身三视图参考（16:9）
* `images/expression-sheet.png` — 四联核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 《龙族Ⅳ》炽热医院走廊尼伯龙根唤出楚子航宽银幕分镜（21:9）
