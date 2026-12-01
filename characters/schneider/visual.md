# 冯·施耐德教授 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`煤黑` / `铁灰` / `冰钢蓝`
* **核心意象符号**：全覆盖下半脸黑色防毒呼吸面罩、输氧呼吸管与带滚轮钢制氧气瓶推车、冷峻钢蓝/钢灰瞳孔、十一年格陵兰冻伤暗色旧疤、老手卷烟丝盒
* **身高比例与演员选角锚点**：实际 **37 岁**但因十一年前格陵兰零下两百度龙血重度冻伤而显得枯瘦沧桑如 **50 岁左右**的德国男演员（视觉身高约 **183–185cm**），身形削瘦凌厉；常年佩戴黑色战术防毒呼吸面罩遮住下半张干枯疤痕脸，面罩呼吸软管连接身旁拖行的带滚轮小型钢制氧气瓶车，唯有一双**钢蓝色/钢灰色冷眸**从眼眶旧疤阴影中刺出，身着一尘不染的漆黑剪裁西装。
* **英文短视觉锁（`short_anchor_en`）**：`Professor von Schneider (real-life gaunt scarred 37-year-old German actor appearing seasoned near 50, razor-cold steel-blue-grey eyes framed by dark frostbite scar tissue, wearing a full lower-face black tactical respirator gas mask tethered by a breathing tube to a small wheeled steel oxygen tank cart, tailored pitch-black suit)`
* **视觉红线**：严禁画成面容完好的俊朗中年男子或摘除呼吸管与氧气小车（仅《龙族Ⅲ》中控室自白态允许摘下面罩露出下半脸深褐色干枯冻伤旧疤）；严禁任何科幻星战风头盔造型，必须保持真实医疗战术呼吸面罩与 35mm 实拍电影质感，绝不出现动漫、插画或 3D 游戏渲染感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：哥特学院幽暗长廊内，真实 35mm 电影中近景人像：实际 37 岁却显老如五十岁的削瘦德国执行部长施耐德，身穿漆黑笔挺三件套西装，下半张脸戴着连接黑色波纹呼吸软管的战术防毒呼吸面罩，单手紧握身侧小型带滚轮钢制输氧瓶推车拉杆，一双冰冷如刀刃的钢蓝色眼眸从暗色冻伤旧疤阴影中直视前方，呼吸阀周围飘散着一丝微弱冷雾。

```text
Prestige international dark-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A gaunt, fiercely disciplined 37-year-old German male lead actor weathered to appear mid-40s portraying Executive Director von Schneider: short neatly slicked dark slate-grey hair, restrained subtle dark healed arctic frostbite scarring strictly beneath his eyes and cheekbones, and razor-cold piercing steel-grey eyes locked onto the camera with austere commander authority. Over his nose and mouth he wears a sleek industrial low-profile matte-black carbon-and-steel tactical half-face respirator mask with a slim understated black braided micro-oxygen tube curving neatly from the mask side around his collar edge rather than hanging down his chest. Dressed in a razor-sharp immaculate pitch-black three-piece wool suit, black shirt, and black tie, his black-gloved hand resting steadily at the far right edge of the frame on the brushed chrome handle of a small wheeled oxygen tank cart tucked cleanly at his side. Standing inside a cold steel-blue shadowed gothic academy command corridor, crisp wool and matte-metal textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位削瘦德国男演员的三视图定妆参考（包含呼吸面罩与随行滚轮钢制氧气瓶车全貌）与四联核心情绪特写（1. 面罩上方钢蓝冷眸死亡审视；2. 指挥屏前微眯冷眼、呼吸阀渗出白雾；3. 罕见摘下面罩暴露格陵兰冻伤干枯疤痕的悲怆坚毅；4. 听说楚子航也会有蛀牙时眼角极短暂柔和半分）。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral cool-grey studio cyclorama. Same gaunt scarred German male actor appearing near 50 with cold steel-blue eyes, pitch-black tailored three-piece suit, full lower-face black respirator gas mask tethered by breathing tube to a small wheeled steel oxygen tank cart. Left half shows full-body front, side profile, and back turnaround clearly detailing the hose connection and wheeled oxygen cylinder cart; right half shows a 2x2 close-up expression grid: 1) unblinking razor-cold steel-blue eyes staring over the respirator mask, 2) narrowed tactical command gaze with faint respirator valve mist, 3) rare mask-off grim confession revealing dark Greenland frostbite necrotic lower-face scars and withered jaw, 4) subtle barely-perceptible softening around cold eyes above the mask. Realistic skin scars, matte rubber and steel textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：图书馆深夜教授铁三角对峙（共享）（建议比例 `--ar 21:9`）

* **镜头设计**：十米高的哥特图书馆深夜对峙群像。左侧阴影中，身穿漆黑西装、戴黑色呼吸面罩推着氧气瓶小车的施耐德如死神般无声步出，钢蓝冷瞳锁定居中叼烟斗硬撑扑克脸的曼施坦因与右侧紧张抓发的古德里安。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a real grand ten-meter-tall gothic library hall at midnight, lit by dim warm iron wall sconces and deep slate-blue shadows. On the left, stepping out of shadow, a gaunt menacing 37-year-old German actor appearing near 50 in a tailored black suit wearing a full lower-face black respirator gas mask tethered to a small wheeled steel oxygen tank cart, razor-cold steel-blue eyes (Professor Schneider). Center, a stern bald German professor actor with round wire spectacles smoking a wooden pipe, straining to keep an immaculate poker face (Professor Manstein). On the right, a burly 190cm late-50s German actor with wild salt-and-pepper hair and thick round spectacles nervously scratching his messy hair while clutching antique leather books (Professor Guderian). Hitchcockian film-noir suspense lighting, rich authentic oak wood, tweed, wool, and steel textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：中控室摘面罩“噬罪者”餐刀自刺（龙族Ⅲ）（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ·上》卡塞尔中控室强光下，施耐德生平第一次对着挚友曼施坦因摘下黑色呼吸面罩，暴露出十一年前格陵兰零下两百度冻伤毁容的暗褐枯皮下半张脸，反手将一柄银质餐刀深深刺入自己左胸心脏并面不改色拔出，用物理自愈与必死决心震撼全场。

```text
Live-action dark-fantasy thriller film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a dimly lit high-tech gothic control room bathed in cold sapphire console glow and a harsh stark overhead lamp. Stepping directly into the bright light with his black respirator mask unclipped and dangling beside his wheeled oxygen tank cart, the gaunt scarred 37-year-old German director Schneider reveals his dark Greenland frostbite necrotic lower-face scars and withered jaw, steel-blue eyes burning with grim self-sacrificing resolve as he calmly grips a silver table knife embedded into his chest over his black suit shirt stained dark crimson (practical prosthetic scar makeup and practical blood VFX). Across the console, his bald bespectacled colleague Manstein stares in horrified shock. Stark chiaroscuro cinema lighting, anamorphic lens flare, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 黑呼吸面罩+滚轮氧气瓶小车执行部长定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与呼吸管氧气推车服化道定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪与摘面罩旧疤特写表情参考表
* `images/storyboard-01.png`（`21:9`）— 图书馆深夜教授铁三角对峙群像宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅲ》中控室摘面罩餐刀刺心“噬罪者”宽银幕分镜
