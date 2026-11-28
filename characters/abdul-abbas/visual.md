# 阿卜杜拉·阿巴斯 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`翡翠绿` / `沙金` / `纯白`
* **核心意象符号**：波斯猫般晶莹碧绿的眼瞳、精致修剪的阿拉伯髭须、翡翠绿与沙金纹样手工波斯地毯、柑橘薄荷黄铜水烟壶、无标私人公务喷气机
* **身高比例与演员选角锚点**：真实 **188cm**、体格魁梧健硕如丛林猛虎的 20 余岁阿拉伯/中东裔精英男演员，肩背宽厚、肌肉块垒分明，面庞俊美硬朗、留着修剪讲究的阿拉伯髭须，最摄人心魄的是一双如波斯猫般晶莹澄澈、又如猛虎般锐利灼人的**翡翠碧绿双眸**。
* **英文短视觉锁（`short_anchor_en`）**：`Abdul Abbas (real-life handsome powerfully built muscular 188cm young Arab elite warrior actor, neatly trimmed Arab mustache, piercing emerald Persian-cat green eyes, lounging in a loosely draped ivory-gold tunic on emerald-and-gold Persian carpets beside a citrus-mint hookah or wearing a dark tactical trench coat carrying an aluminum weapon case)`
* **视觉红线**：严禁画成粗野暴躁的反派打手或白人欧洲脸；必须兼具中东王室的慵懒贵气与顶级战士的强悍体魄；碧绿眼瞳与精致髭须不可丢失；全套设定与分镜严格锁定 35mm 真人电影实拍质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：卡塞尔英灵殿如波斯王子行宫般华丽的金绿寝室内，20余岁体格健硕如猛虎的阿拉伯精英战士阿卜杜拉·阿巴斯微敞象牙白镶金丝质长袍露出古铜色结实胸肩肌肉，留着精致阿拉伯髭须，一双波斯猫般晶莹碧绿的眼眸平静锐利，优雅斜倚在翡翠绿与沙金纹样的波斯手工地毯与绣金软枕间，身旁黄铜水烟壶升起柑橘薄荷的细柔青烟。

```text
Prestige international dark-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A handsome, powerfully built muscular 20-something 188cm Arab elite warrior actor portraying Abdul Abbas, with sculpted bronzed shoulders, a neatly trimmed Arab mustache, sharp regal features, and piercing emerald Persian-cat green eyes radiating poised desert-tiger calm. Lounging gracefully atop ornate emerald-and-gold Persian carpets and white gold-embroidered silk cushions inside his luxurious Valhalla suite, wearing a loosely draped ivory-and-gold silk tunic open at his muscular chest. Beside him, an ornate brass citrus-mint hookah emits delicate drifting wisps of translucent smoke through warm golden chandelier light and emerald mosaic reflections. Authentic woven carpet, silk, and skin textures, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 188cm 碧绿眼瞳阿拉伯战士演员的三视图与四联神态表，清晰呈现英灵殿贵族丝袍/战术长风衣造型与从禅定闭目到猛虎睁眼的瞬间气场转换。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral warm stone-grey studio backdrop. Same handsome powerfully built muscular 188cm young Arab male actor with neatly trimmed mustache and piercing emerald Persian-cat green eyes, wearing a tailored dark desert-tactical trench coat over a fitted black turtleneck (with secondary tunic reference). Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) serene eyes-closed meditative calm with a faint knowing smile, 2) piercing emerald catlike eyes snapping open with desert-tiger focus, 3) bold chivalrous smile accepting a dragon-slaying challenge, 4) stoic respectful nod toward a worthy rival. Natural bronzed skin texture, crisp fabric folds, soft directional studio light, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：夜雨停机坪·双强并肩登机赴华（龙族Ⅳ）（建议比例 `--ar 21:9`）

* **镜头设计**：暴雨夜湿滑如镜的私人停机坪上，身穿深色战术长风衣、手提银色航空铝制武器箱的阿卜杜拉·阿巴斯与纯白/深色正装的金发恺撒·加图索在私人公务喷气机舷梯口汇合，两位昔日宿敌相视一笑尽显侠客默契，准备飞赴元素乱流肆虐的中国战场。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on a rain-slicked private airfield tarmac at night. Powerfully built emerald-eyed Arab warrior Abdul Abbas in a dark tailored tactical coat carrying a brushed-aluminum weapon case meets golden-haired Caesar Gattuso in a sharp dark formal suit at the illuminated boarding stairs of a sleek unbranded silver-white twin-engine private business jet. Swirling night rain droplets and jet exhaust mist catch cold cyan tarmac floodlights and warm cabin stair lights as the two former rivals exchange a sharp, chivalrous nod of mutual respect before flying into the storm. Hollywood practical wet-down rain and aircraft lighting, anamorphic lens flares, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成真人定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 金绿波斯地毯与柑橘薄荷水烟壶英灵殿定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与服化道参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪表情参考表
* `images/storyboard-01.png`（`21:9`）— 夜雨停机坪与恺撒并肩登机飞往中国宽银幕分镜
