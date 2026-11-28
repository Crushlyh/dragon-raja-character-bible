# 尼古拉斯·弗拉梅尔（副校长） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`绯红花格` / `暗金` / `烟褐`
* **核心意象符号**：大红夏威夷花衬衫、啤酒肚与廉价塑料墨镜、破洞牛仔裤与牛仔靴、钟楼阁楼杂物堆、无标陈年单麦威士忌、苏美尔青铜“龙之束缚者”锁链
* **身高比例与演员选角锚点**：实拍 55–65 岁表象的欧美老戏骨演员，中等健硕身材（约 **178cm**，着牛仔靴约 **182cm**），挺着明显啤酒肚，棕色斑白头发乱翘、嘴唇厚实留着未修整的胡茬；鼻梁架一副廉价黑框或深色塑料太阳镜，浑身散发着刚喝完威士忌的西部老流氓慵懒痞气，但一旦压低墨镜便露出百岁宗师般冻结空气的锐利双眸。
* **英文短视觉锁（`short_anchor_en`）**：`Vice Principal Flamel / Night Watch (real-life scruffy late-50s European actor with beer belly, wild messy salt-and-pepper hair and stubble, cheap plastic-frame sunglasses, loud bright red Hawaiian floral shirt unbuttoned over jeans and worn leather cowboy boots, carrying an unbranded aged single-malt whisky bottle)`
* **视觉红线**：严禁年轻化帅大叔或正统古典长袍法师形象；必须保持啤酒肚、大红夏威夷花衬衫、破洞牛仔裤、牛仔靴与塑料墨镜核心锚点；严禁出现真实品牌酒标或商业海报版权字样；绝不出现动漫、插画或 3D 游戏渲染感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：哥特小教堂钟楼顶层凌乱阁楼内，真实 35mm 实拍中近景人像：乱发胡茬、挺着啤酒肚的老欧洲牛仔炼金师戴着廉价塑料太阳镜、穿着刺眼的大红夏威夷花衬衫与破洞牛仔裤，单手拎着一瓶无商标琥珀色陈年威士忌咧嘴坏笑，身后堆满无字复古西部电影海报、闪烁的电脑屏幕与黄铜炼金天平仪器。

```text
Prestige dark-fantasy live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A real-life scruffy, roguish late-50s European character actor portraying Vice Principal Flamel (Night Watch), with wild uncombed grey-streaked brown hair, unshaven stubble, a noticeable beer belly, and cheap black plastic-frame sunglasses perched crookedly on his nose, flashing a shameless sly grin. Wearing a loud bright red tropical Hawaiian floral shirt slightly unbuttoned at the stomach, worn faded ripped blue jeans, and scuffed leather cowboy boots, lazily holding an unbranded dark-glass bottle of aged amber single-malt whisky with a weathered blank cream label in one hand. Standing inside a cluttered authentic stone gothic bell-tower attic packed with vintage unbranded western movie posters, glowing retro computer monitors, brass alchemical scales, and stacks of old VHS/DVD cases. Moody warm amber desk-lamp light contrasting with cool dusk blue window light, realistic skin pores and fabric weave, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位欧美老牛仔戏骨实拍演员的三视图定妆参考与四联核心情绪特写（1. 咧嘴坏笑咬冰块耍赖；2. 听证会挤眉弄眼讲冷笑话挑衅；3. 压低塑料墨镜露出冻结空气的宗师寒眸；4. 冰窖青铜锁链缠身下平静举杯微笑）。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral warm-grey studio cyclorama. Same scruffy late-50s European male actor with wild messy grey-brown hair, stubble, beer belly, cheap plastic sunglasses, unbuttoned bright red Hawaiian floral shirt, torn blue jeans, and worn cowboy boots holding an unbranded whisky bottle. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) sly shameless roguish grin behind plastic sunglasses, 2) theatrical mocking wink and raised eyebrow mid-joke, 3) lowering sunglasses slightly to reveal piercing bone-chilling century-old alchemist eyes, 4) serene unbothered half-smile raising a whisky toast in cold shadow. Authentic fabric creases, realistic weathered skin texture, soft directional studio lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：冰窖“龙之束缚者”自囚举杯（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅳ》终局极寒地下冰窖实拍宽银幕电影帧。霜雪凝结的古老石阶上，身穿大红夏威夷花衬衫的老副校长坦然端坐，任由自己亲手掘出的古苏美尔青铜炼金锁链“龙之束缚者”泛着幽微热光紧紧缠绕胸膛与双臂，他却淡然举起半瓶无标 30 年单麦威士忌，对着阴影中惊愕的年轻校董从容致意。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a cavernous frost-rimmed subterranean limestone ice vault. Seated composedly on ancient frozen stone steps in his loud red Hawaiian floral shirt, ripped jeans, and cowboy boots, the scruffy older European alchemist Flamel is tightly coiled from chest to forearms in heavy ancient bronze Sumerian chains etched with faintly glowing amber-orange alchemical script (practical metal and subtle practical ember-light VFX), faint cold mist curling off his skin and the warm metal links. He calmly raises a half-empty unbranded bottle of 30-year amber single-malt whisky in an unbothered stoic toast toward the shadowed silhouette of stunned young board members in the doorway, plastic sunglasses dangling from his shirt collar as his clear piercing eyes shine with serene century-old gravitas. Icy cyan overhead shaft light clashing with the warm amber whisky bottle and faint bronze chain glow, anamorphic lens flare, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 夏威夷花衬衫钟楼老牛仔定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与花衬衫牛仔靴服化道定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪特写表情参考表
* `images/storyboard-01.png`（`21:9`）— 《龙族Ⅳ》冰窖自锁龙之束缚者从容举杯宽银幕分镜
