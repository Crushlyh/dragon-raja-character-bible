# 上杉绘梨衣 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`绯红` / `纯白` / `樱粉` / `暗褐`
* **核心意象符号**：手写小本子、红白巫女礼服 / 白塔夫绸裙、无品牌亮黄色橡皮小鸭、樱红色长刀、东京夜景明信片
* **身高比例与演员选角锚点**：真实约 `168cm`（穿白色高跟羊皮短靴后约 `173cm`），具有极度纤柔空灵骨相的 19 岁日系美少女演员；瓷白肌肤、天鹅颈与清晰蝴蝶骨；初登场为一头未修剪的顺直及踝/及膝暗红长发，后于银座剪染成层次感斜刘海淡褐色长发；天生深玫瑰红琉璃镜面瞳孔，无悲无喜时如玻璃人偶，开心时眼波清亮如小鹿。
* **英文短视觉锁（`short_anchor_en`）**：`Uesugi Erii (real-life 19yo 168cm ethereal porcelain-skinned Japanese actress, sleek straight ankle-length dark crimson hair or layered light-brown bangs, deep ruby-red glasslike eyes, wearing traditional crimson-and-white Miko robes or white off-shoulder taffeta dress, holding a small handwritten notebook and an unbranded yellow rubber duck)`
* **视觉红线**：严禁画成夸张幼态萌娘或尖下巴网红脸；所有玩具与地标道具必须去除商业版权商标（仅用无品牌小黄鸭、无标毛绒熊与通用游乐园城堡）；严禁非真人实拍线条、手绘涂抹质感或 CGI 塑料感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照：传统红白巫女礼服态（建议比例 `--ar 2:3`）

* **画面锚点**：实景古旧日本神社木廊夜雨中，身穿精致红白传统巫女礼服的 19 岁清冷日系美少女，顺直暗红色长发垂落脚踝与肩头，深玫瑰红琉璃眼眸带着一丝孤单与天真；左手抱着写满字迹的小本子，右手轻轻捏着一只无品牌亮黄色橡皮小鸭，身旁斜倚樱红色刀鞘长刀，暖黄纸灯笼光影映照细雨与木质廊柱。

```text
Prestige Japanese live-action cinema still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. An exquisitely breathtaking, porcelain-skinned 19-year-old 168cm Japanese top film actress portraying Uesugi Erii: graceful slender swan neck, pure ethereal features with delicately arched quiet eyebrows, innocent mirror-still expression, and deep rose-crimson glasslike eyes catching soft lantern light. Natural sleek waist-length straight dark-crimson hair parted softly with light wispy framing strands and zero heavy blunt wig bangs. Wearing museum-authentic pristine traditional Japanese Miko shrine maiden robes with unpatterned high-grade white silk kosode sleeves, red collar ties, and vibrant scarlet pleated hakama, both slender hands quietly hugging a clean off-white handwritten small notebook and slender pen against her chest with zero toys. Standing beneath a rain-misted ancient cedar Shinto shrine veranda at night with warm paper lantern glow and cool midnight rain bokeh, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### A2. 角色差分剧照：银座白塔夫绸裙约会态（建议比例 `--ar 2:3`）

* **画面锚点**：东京黄昏雨后霓虹街道实景，修剪出柔美斜刘海的淡褐色披肩长发搭配白色发带，露出优美肩线与天鹅颈的白色露肩高腰塔夫绸裙与白色羊皮短靴，手里举起写着感叹号的手写本露出罕见的纯真小鹿般浅笑。

```text
Prestige Japanese youth-fantasy live-action drama still, cinematic medium portrait from knees up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens on a rain-glistened Tokyo twilight street. Same delicate 19-year-old porcelain-skinned Japanese actress portraying Uesugi Erii with newly styled layered light-brown shoulder-length hair and angled bangs, wearing a white ribbon headband and an off-shoulder high-waisted white taffeta dress with white leather ankle boots, beaming with shy genuine deer-like delight as she holds up a small handwritten notebook. Warm golden sunset rim light blending with soft bokeh city reflections, luminous natural skin, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 造型三视图与四联核心情绪表情参考表（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 19 岁日系女演员的全身服装三视图与四联情绪特写：1）人偶般静默镜面瞳态、2）照镜子试裙时的小鹿欣喜微羞态、3）浴室耳语“我们都是小怪兽”的脆弱悲伤态、4）高天原发动言灵·审判时燃起冷酷黄金瞳的女皇神谕态。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral soft warm-grey studio backdrop. Same delicate 19-year-old porcelain-skinned Japanese actress with sleek dark crimson hair and deep ruby-red glasslike eyes wearing authentic crimson-and-white Miko robes holding a small notebook and unbranded yellow rubber duck. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) blank emotionless glass-doll gaze reflecting light, 2) luminous bright-eyed innocent delight and shy smile, 3) fragile tear-brimmed sorrow whispering softly, 4) chilling cold golden-pupil activation during Word Spirit Judgment. Natural skin texture, tailored silk fabric folds, clean directional cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：东京铁塔/展望高塔雨后黄昏（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ下》“世界上最暖和的地方”。东京雨后初霁的高空观景台或暮色天台，穿白色露肩塔夫绸裙、系白色发带的淡褐发少女在柔和粉色与金橙晚霞映照下回眸举起手写本，背后是粉紫灯柱直插云层的东京地标高塔与城市灯海，手中轻捏小黄鸭，画面定格王家卫与岩井俊二式的凄美青春电影质感。

```text
Live-action poetic youth-fantasy drama film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on a wet open-air Tokyo observation deck at twilight just after rain. The delicate 19-year-old Japanese actress portraying Uesugi Erii, with layered light-brown angled bangs, white ribbon headband, and white off-shoulder taffeta dress, turns back softly smiling toward camera holding up her handwritten notebook and tiny unbranded yellow rubber duck. Behind her rises the iconic illuminated observation tower glowing in soft sakura-pink and amber against vast rain-washed purple-gold sunset clouds and shimmering city lights, faint cherry-blossom petals drifting in the wind. Nostalgic 35mm theatrical cinema look with warm halation and shallow focus, Hollywood practical production design, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成实拍定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 神社红白巫女服手写本与小黄鸭定妆剧照
* `images/portrait-date.png`（`2:3`）— 淡褐斜刘海+白色露肩塔夫绸裙东京约会装剧照
* `images/turnaround.png`（`16:9`）— 巫女服演员全身三视图定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联情绪与红瞳/黄金瞳变化表情表
* `images/storyboard-01.png`（`21:9`）— 东京高塔暮色“世界上最暖和的地方”电影宽银幕分镜
