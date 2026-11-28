# 路山彦 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`鸦黑` / `青铁` / `赤红`
* **核心意象符号**：盘藏于西洋高礼帽内的红绳长辫、黑丝绸蒙眼布、40 发特制克虏伯银色双左轮、空气风刃扭曲与铁青爆血龙鳞
* **身高比例与演员选角锚点**：**178 cm** 25 岁清末中国青年男演员，面颊线条柔和而方正刚毅、轮廓清朗沉静；日常穿着 1900 年代紧身黑色西装礼服外罩长鹿皮风衣、头戴**西洋高顶礼帽**将束着红绳的长辫完美盘藏帽内；战时甩帽散辫或以**黑丝绸蒙眼布**蒙住双目，双手持两支带腕载弹匣的银色大口径克虏伯左轮。
* **英文短视觉锁（`short_anchor_en`）**：`Lu Shanyan (real-life 25yo 178cm resolute square-jawed 1900s Qing Chinese gentleman warrior actor wearing a tailored period Western black suit under a dark suede trench coat and tall black top hat concealing his coiled red-cord long braid, optional black silk blindfold, dual-wielding bespoke 40-shot silver Krupp revolvers with wrist-mounted magazines amidst subtle Kamaitachi wind-blade optical air distortion).`
* **视觉红线**：日常西装造型必须保留盘发高礼帽（战斗态才甩帽散开红绳长辫）；严禁出现彩色魔法风刃特效，言灵“镰鼬/吸血镰”一律以真实空气高速光学折射波纹与雨滴碎雾表现；全篇保持 35mm 真人电影实拍质感，绝不出现动漫或手绘笔触。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 中近景/七分身汉堡码头雨雾实拍剧照。25 岁方正刚毅的中国青年外交随员身着 1900 年代剪裁的纯黑西式礼服与深色长鹿皮风衣、头戴黑色高顶绅士礼帽（帽檐隐现微隆起的盘辫轮廓），沉静漆黑双眸微泛淡金暗芒，双手端起两支沉重闪亮的克虏伯特制 40 发腕载弹匣银色大口径左轮，周身衣角与雨丝出现无形风刃切过的轻微空气折射波纹。

```text
Prestige international period dark-fantasy live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A poised, square-jawed, resolute 25-year-old 1900s Qing Chinese gentleman warrior actor (178cm) portraying Lu Shanyan on misty gas-lit Hamburg docks at night, wearing a tailored period Western black wool suit beneath a long dark suede trench coat and a tall black silk top hat concealing his coiled long black braid, calm deep dark eyes sparking with subtle golden warmth, dual-wielding two heavy bespoke 40-shot silver Krupp large-caliber revolvers with mechanical wrist-mounted magazines. Subtle optical air-refraction distortion of Kamaitachi wind blades slicing ambient drizzle droplets around his sleeves, cool North Sea mist against warm amber dock lamp bounce, creamy shallow depth of field, authentic suede and wool texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视定妆摄影棚中性深灰幕布实拍三视图与四组情绪表情特写（高顶礼帽隐辫西装/鹿皮长风衣/蒙眼布状态 + 温雅书生克制、甲板兄长温情、革命怒吼、自毁双目洒脱告别）。

```text
Live-action film costume and expression reference sheet for the same 25-year-old Chinese gentleman warrior actor wearing a 1900s tailored Western black suit, long dark suede trench coat, tall black top hat concealing his coiled braid, and bespoke 40-shot silver Krupp revolvers, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views detailing the tailored period suit, coat drape, wrist magazines, and optional black silk blindfold; right half shows four close-up headshots: calm scholarly restraint, gentle brotherly warmth, fierce revolutionary roar with unbound braid flying, and blindfolded serene farewell smile. Clean studio cinema lighting, realistic skin pores and fabric weave, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：蒙眼布破·自毁双目抱龙翼（建议比例 `--ar 21:9`）

* **镜头设计**：1900 年银汞齐毒雾弥漫的卡塞尔庄园雨夜草坪。开启“爆血”生出五马克银币大小铁青龙鳞与红青血管的路山彦，在黑丝绸蒙眼布被龙爪割断后拔短刀横切自毁双目，敞开染血鹿皮长风衣死死箍住古龙李雾月狰狞的铁青骨翼，周遭“吸血镰”引发剧烈空气折射风暴切碎漫天雨幕，为远方狙击手“鬼”争取出决定胜负的一秒钟。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, tragic hero wide shot on mercury-mist-shrouded Hamburg manor lawns in torrential 1900 night rain. Under Blood Burst, coin-sized iron-blue dragon scales and vivid crimson-cyan veins erupt across Lu Shanyan's resolute face and hands; his torn black silk blindfold flutters away, revealing a fresh horizontal crimson blade slash across his self-blinded eyes as he throws open his drenched suede trench coat and locks both arms fiercely around the spiked iron-blue bone wings of the ancient dragon Li Wuyue. Violent Vampire Sickle wind-blade optical air-refraction waves shred incoming raindrops into fine white spray around them while toxic silver-mercury fog glows starkly in cold lightning and flickering manor firelight, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 1900 年西装风衣高礼帽持克虏伯双左轮实拍定妆剧照
* `images/turnaround.png`（`16:9`）— 隐辫礼帽西装与腕载双左轮三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 蒙眼布裂自毁双目抱住古龙双翼宽银幕分镜
