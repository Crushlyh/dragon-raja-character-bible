# 恺撒·加图索 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`璨金` / `纯白` / `冰蓝`
* **核心意象符号**：双银色定制沙漠之鹰、黑色炼金猎刀“狄克推多”、纯白高定西装礼服、白手帕蒙眼、鲜红玫瑰
* **身高比例与演员选角锚点**：真实 **186cm**（鞋高约 189cm）的 20 岁意大利贵族青年男演员，肩宽挺拔如古希腊罗马大理石雕塑，灿金色蓬松长发、冷冽如地中海寒冰的**冰蓝色眼眸**（爆血时化作炽亮黄金瞳），下颌微扬、自带松弛骄傲的古典骑士气质。
* **英文短视觉锁（`short_anchor_en`）**：`Caesar Gattuso (real-life 20yo 186cm handsome youthful Italian aristocratic male actor, smooth clean-shaven youthful jaw, radiant shoulder-length flowing golden blond hair, piercing ice-blue eyes, bespoke white formal suit with crystal-embellished ivory lace cravat)`
* **视觉红线**：严禁油腻油头、显老胡茬或纤细阴柔花美男画风；日常必须锁定**20岁青年骨相 + 灿金及肩长发 + 冰蓝眼眸**，不得画成短寸、大叔相或手部武器穿模；全套设定与分镜严格锁定 35mm 真人胶片电影摄影质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：20岁意大利贵族青年演员中近景实拍剧照，灿金色及肩蓬松长发、冰蓝色眼眸、干净青涩却雕塑般立体的年轻五官与自信克制的微扬嘴角；身着剪裁极致的纯白色高定三件套礼服西装配镶水钻象牙白蕾丝领巾，礼服自然合体、双手轻松垂放或插袋无杂乱漂浮道具，置身欧洲实景巴洛克宫廷大厅暖色水晶吊灯虚化背景前。

```text
Prestige international youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A breathtakingly handsome, youthful 20-year-old 186cm Italian aristocratic college student lead male actor portraying Caesar Gattuso: smooth youthful clean-shaven classical Greco-Roman jawline with zero aging creases, radiant shoulder-length flowing golden blond hair catching warm sunlight, piercing ice-blue eyes, chin slightly raised with a relaxed proud aristocratic knightly half-smile. Wearing an immaculate razor-tailored pure ivory-white bespoke three-piece formal wool suit, crisp white shirt, and crystal-embellished ivory silk lace cravat with a single small fresh crimson rose tucked cleanly in his left lapel buttonhole, both hands resting casually in his white trouser pockets with zero props or weapons. Set inside a grand European baroque marble hall with soft warm golden crystal chandelier bokeh and velvet shadows, flattering directional cinema key light, natural youthful skin pores and crisp tailored wool texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 20 岁灿金长发冰蓝瞳意大利男演员的三视图与四联神态特写，精确锁定纯白高定西装、水钻蕾丝领巾与双持武器比例。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 85mm Cooke cinema prime lens against a neutral stone-grey studio backdrop. Same sculpted 20-year-old 186cm Italian male actor with radiant flowing golden hair and piercing ice-blue eyes in a bespoke white formal suit with crystal lace cravat and black hunting knife Dictator at waist. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) relaxed confident aristocratic smirk, 2) calm stoic eyes-closed concentration, 3) fierce blazing rage with teeth clenched and golden-amber bloodline eye glow, 4) quiet solitary melancholy gazing downward. Natural skin texture, authentic tailored fabric creases, soft directional studio light, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：暴风雨甲板·蒙眼听风（建议比例 `--ar 21:9`）

* **镜头设计**：中近景特写推镜。倾侧燃烧的摩尼亚赫号船头，白雾与暴雨交织；恺撒身穿湿透的黑色作战服，用一条纯白丝绸手帕紧蒙双眼，金色湿发紧贴额头，手持巴雷特重型狙击步枪指向漆黑沸腾的江面，无形风流（言灵·镰鼬）在他周身卷起细碎水珠与枪口火光。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on the tilting wet steel deck of a burning vessel during a torrential midnight rainstorm on the Yangtze River. A sculpted 20-year-old Italian actor portraying Caesar Gattuso in a drenched black tactical combat suit, golden hair plastered wet to his forehead, a crisp white silk handkerchief tied tightly over his eyes as a blindfold with faint blood trickling near his ear. Standing fearlessly amidst howling wind, dense white steam, and practical pyrotechnic orange firelight behind him, he shoulders and aims a heavy matte-black Barrett anti-materiel sniper rifle toward the glowing boiling river waves. Subtle realistic atmospheric air-refraction ripples (Sickle Weasel wind currents) swirl rain droplets around him as blue-white muzzle tracers streak across the storm. Hollywood practical wet-down and pyrotechnic VFX, anamorphic lens flares, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：暴血“吸血镰”与双刀共鸣（龙族Ⅱ）（建议比例 `--ar 21:9`）

* **镜头设计**：崩塌的北京大理石大厅内，狂暴高速气压风刃（吸血镰）切割大理石柱碎屑四溅；白西装沾满泥尘血迹、双瞳化为炽烈黄金瞳的恺撒与银发秘书帕西并肩而立，黑色双刀“狄克推多”与“奥古斯都”交击炸开噼啪闪烁的深紫色炼金电弧半球领域。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a collapsing Beijing marble banquet hall filled with swirling high-pressure air-refraction shockwaves and shattered stone debris (Vampire Sickle). A 20-year-old golden-haired Italian actor in a tattered dust-and-blood-stained bespoke white suit stands defiantly with blazing molten-gold dragon pupils beside a sleek silver-haired male secretary in a dark suit, crossing two twin matte-black alchemical hunting knives (Dictator and Augustus) that erupt with crackling deep-violet high-voltage electric arc domes illuminating the dusty hall. High-contrast Hollywood practical stunt debris and electrical VFX lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 纯白高定礼服 + 双沙鹰贵族定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与高定服化道参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪表情参考表
* `images/storyboard-01.png`（`21:9`）— 暴风雨摩尼亚赫号甲板蒙眼听风狙击分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅱ》暴血“吸血镰”与双刀紫电领域共鸣分镜
