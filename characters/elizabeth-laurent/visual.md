# 伊丽莎白·洛朗 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）  
> **人物考据锚点**：严格对应 22–24 岁法兰西/欧洲女爵兼秘党二号校董**伊丽莎白·洛朗（丽莎）**（与学生会系统无关）。

## 一、视觉色板与实拍锚点

* **视觉主色调**：`冷银` / `黑曜石` / `深天鹅绒黑`
* **核心意象符号**：黑色透视蕾丝与天鹅绒哀悼晚礼服、银质洛朗家族徽章、黑色薄纱面纱、校董会黄铜小铃、群老“坟堆”上绽放的娇嫩鲜花
* **身高比例与演员选角锚点**：真实 **168cm**（着细高跟约 175cm）的 22 岁法兰西/欧洲名门女演员，面容精致如古希腊大理石雕塑、瓷白冷艳，自带“二十岁的外貌与三十多岁清醒克制的眼神”，夹在干枯年迈的百岁男性元老之中宛如“坟堆上开出的娇嫩鲜花”。
* **英文短视觉锁（`short_anchor_en`）**：`Elizabeth Laurent (real-life 22yo 168cm poised French noblewoman actress with classical Greek-sculpture facial features, porcelain skin, and older-than-her-years aloof intelligent eyes, wearing a bespoke sheer black lace and velvet mourning-gala gown pinned with a silver Laurent family crest brooch and optional sheer black mourning veil)`
* **视觉红线**：严禁画成普通校园学生造型、艳俗露骨礼服或现代职场职业装；无任何近战兵器或黄金瞳设定；全套设定与分镜严格锁定 35mm 真人欧洲古典名流电影实拍质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：幽暗庄严的英灵殿哥特议会大厅内，身后虚化着白发苍苍的垂暮元老剪影，年仅 22 岁的法兰西女爵伊丽莎白·洛朗宛如“坟堆上开出的娇嫩鲜花”般冷艳端坐——身着剪裁极致的黑色天鹅绒与半透明黑蕾丝哀悼晚礼服，胸前别着一枚冷银铸造的洛朗家族纹章胸针，目光清冷而深沉克制。

```text
Prestige international dark-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A poised, breathtakingly refined 22-year-old 168cm French noblewoman actress portraying Baroness Elizabeth Laurent, possessing classical Greek-sculpture facial proportions, flawless porcelain skin, dark swept-up chignon hair, and aloof intelligent eyes carrying a sorrowful maturity beyond her years. Seated gracefully inside the shadowy gothic Valhalla elder council chamber amidst out-of-focus silhouettes of ancient white-haired board elders like a delicate living flower blooming atop a graveyard. Wearing a bespoke couture sheer black lace and deep black velvet mourning-gala gown adorned with an ornate sculpted silver Laurent family crest brooch, a delicate sheer black mourning veil resting softly over her hair, and a small antique brass council bell on the dark oak table before her. Cool blue cathedral window light contrasting with warm distant candelabra bokeh, authentic velvet and lace fabric textures, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 22 岁法兰西贵族女演员的服装三视图与四联情绪特写表，精确锁定黑天鹅绒与黑蕾丝哀悼礼服、银质洛朗家徽胸针及清冷克制的贵族神态。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral cool stone-grey studio backdrop. Same poised 22-year-old 168cm French noblewoman actress with classical features, porcelain complexion, and swept-up dark hair in a tailored sheer black lace and velvet mourning-gala gown pinned with a silver Laurent crest brooch. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) coolly detached aristocratic salon poise, 2) rare tender filial warmth looking toward an elder mentor, 3) stern commanding brow ringing a brass council bell, 4) quiet tragic sorrow softly revealing a buried secret. Natural luminous skin texture, fine lace and velvet sheen, soft directional studio light, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：英灵殿元老听证会揭破《尼伯龙根计划》（龙族Ⅳ）（建议比例 `--ar 21:9`）

* **镜头设计**：昂热重伤垂危之夜，英灵殿半圆形黑橡木长桌旁，一众白发枯槁的男性老校董阴沉环伺，唯有身着黑蕾丝与天鹅绒哀悼礼服的伊丽莎白如坟堆鲜花般端坐，面对桌心浮现的冷青色 EVA 全息监控与代理家长恺撒，轻声冷冽地道出“有的，尼伯龙根计划”。

```text
Live-action dark-fantasy political thriller film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside the towering gothic Valhalla council hall at night. Seated along a curved antique black oak table amidst weathered ancient white-haired elders and young acting patriarch Caesar Gattuso, 22-year-old French Baroness Elizabeth Laurent in her sheer black lace and velvet mourning-gala gown with a silver Laurent crest shines like a delicate dark flower in the gloom. Hovering above the center of the table, translucent cyan optical holographic projections from EVA replay blurred assassination footage and classified Nibelungen Project schematics, casting icy blue light across her calm sorrowful face as she speaks softly. High-contrast gothic stone architecture, practical holographic optical VFX lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成真人定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 英灵殿黑蕾丝天鹅绒哀悼礼服与银家徽定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与哀悼礼服服化道参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪表情参考表
* `images/storyboard-01.png`（`21:9`）— 《龙族Ⅳ》英灵殿长桌全息揭破尼伯龙根计划宽银幕分镜
