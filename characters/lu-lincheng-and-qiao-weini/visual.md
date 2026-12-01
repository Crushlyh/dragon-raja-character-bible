# 路麟城 & 乔薇尼（路明非父母） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm / 50mm 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`纯白亚麻` / `蔓墙墨绿` / `晚霞暖金` / `火漆暗红`
* **核心意象符号**：卡塞尔夏日蔓墙合影、火漆封口无邮戳白信封、篝火烤野兔油手、产前听证会上并肩赴死的决绝身影
* **身高比例与选角锚点**：
  * **路麟城（`lu-lincheng-and-qiao-weini:lu-lincheng`）**：实拍选角约 **178–180cm** 潇洒修长、俊朗带点雅痞松弛感的三十余岁中国男演员，穿宽松大白衬衣、洒腿裤与木板拖鞋；
  * **乔薇尼（`lu-lincheng-and-qiao-weini:qiao-weini`）**：实拍选角约 **166–168cm** 端庄知性、温柔而具神圣母性威仪的三十余岁中国女演员，穿素净纯白居家棉裙。
* **英文短视觉锁（Short Anchor）**：`Poised late-30s Chinese S-rank hybrid couple in sunset light: easygoing handsome 179cm Lu Lincheng in a loose white shirt, wide-leg trousers, and wooden clogs holding hands with graceful 167cm scholarly beauty Qiao Weini in a simple pure white cotton summer dress beside deep green ivy walls.`
* **视觉红线（DON'T）**：严禁引入任何《龙族Ⅰ–Ⅳ》考据范围之外的后续未收录卷次剧情造型；严禁把路麟城画成油腻臃肿大叔；保留宽松白衬衣配木板拖鞋与纯白棉裙的浪漫反差；全套严格锁定 35mm 真人胶片实拍质感，绝无二次元动漫、插画、厚涂或 3D CG 笔触。

## 二、AI 实拍电影绘图提示词

### A. 双人定妆剧照（建议比例 `--ar 16:9`）

* **画面锚点**：`ARRI Alexa Mini LF + 50mm Cooke` 卡塞尔学院夏日夕阳蔓墙实拍双人中景剧照。深绿沉郁爬藤蔓墙旁，远景隐约可见暖金夕阳下的欧式石砌尖顶学院；身穿宽松大白衬衣、洒腿裤和木板拖鞋的路麟城与一袭纯白居家棉裙的乔薇尼携手并立，相互凝望微笑，散发宛如二人世界般温暖浪漫的胶片质感。

```text
Prestige Chinese live-action youth-fantasy drama still, cinematic dual medium portrait from shins up showing footwear, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens on a warm late-summer evening beside dense deep-green ivy-covered stone garden walls with distant European gothic college spires in golden sunset haze. Left: Lu Lincheng (late-30s 179cm handsome easygoing Chinese actor with slightly tousled dark hair and warm teasing smile), wearing a loose oversized white cotton shirt, relaxed wide-leg linen trousers, and traditional wooden clogs. Right: Qiao Weini (late-30s 167cm poised scholarly Chinese actress with radiant gentle features and soft low chignon), wearing a simple pure white cotton summer dress, holding hands with him and gazing into each other's eyes with serene affection. Dappled golden-hour sunlight, rich natural skin texture, subtle organic 35mm Kodak film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### B. 核心情绪表情表与双人三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款男女演员面部与身材比例，在中性暖灰摄影棚内横向展示路麟城与乔薇尼的正面/侧面/背面服装三视图（含宽松白衬衣、木板拖鞋与纯白棉裙）及四组核心情绪特写（蔓墙相视含笑、营火旁满手油烤兔打趣、火漆封信思念微酸、听证会上赌命护子的圣洁凛然）。

```text
Live-action film costume turnaround and expression contact sheet of the exact same Chinese couple actors from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral warm-slate studio backdrop. Left half shows full front, side profile, and back tailoring turnaround of 179cm Lu Lincheng in loose white shirt, wide-leg trousers, and wooden clogs beside 167cm Qiao Weini in pure white cotton summer dress; right half shows four paired emotional close-ups: warm romantic garden gaze, humorous campfire banter while roasting a rabbit with oily hands, tender maternal longing sealing a red wax envelope, and fierce dignified resolve during a secret council hearing. Authentic linen and cotton textures, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：黄昏营火火漆家书与烤兔夜话（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》书信彩蛋实拍宽银幕分镜。无人荒野高地黄昏帐篷外，暖橙炭火与煤油提灯交织；穿素雅长风衣的乔薇尼在木箱桌前用钢笔落款并用暗红火漆封好写着收件字的白色信封，眼中满含对十八岁儿子的温柔亏欠；身旁卷起白袖口、套着野外背心的路麟城一边烤着滋滋冒油的野兔，一边笑着满手油污嘴碎叮嘱儿子交女朋友的事。

```text
Live-action dark-fantasy drama film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens at twilight in a windswept remote mountain expedition camp. Beneath a warm glowing canvas awning and flickering wood-fire sparks, Qiao Weini in an unbranded muted camel wool coat sits at a weathered wooden crate table, gently pressing a red wax seal onto an unstamped white paper envelope with tender maternal longing in her eyes. Beside the glowing charcoal pit, Lu Lincheng in a rolled-sleeve white shirt and rugged utility vest laughs casually while turning a roasting rabbit over the embers with glistening oily hands, dictating playful fatherly advice. Warm lantern amber clashing against deep cobalt mountain dusk, authentic sparks, smoke, and natural skin texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 卡塞尔夏日蔓墙双人定妆剧照（16:9）
* `images/turnaround.png` — 双人身高比例与服饰三视图参考（16:9）
* `images/expression-sheet.png` — 四态核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 黄昏营火火漆家书与烤兔夜话宽银幕分镜（21:9）
