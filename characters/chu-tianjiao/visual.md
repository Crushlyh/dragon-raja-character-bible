# 楚天骄（楚子航生父） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`鸦黑` / `暴雨银` / `赤金`
* **核心意象符号**：超长防爆黑色加长豪车（迈巴赫 62 原型）、长柄黑伞（御神刀·村雨）、地下室红线命运墙（`Nidhogg`）、古巴雪茄与老式胶片机
* **身高比例与演员选角锚点**：**182 cm**（穿皮鞋约 **184 cm**），40 岁上下英俊却刻意沾染市井沧桑的中国中年男演员；梳讲究的油光大背头，西装或紧身 T 恤下暗藏如猎豹般精悍贲张的肌肉体魄；平时嘴角挂着吹牛不打草稿的混不吝痞笑，暴雨拔刀瞬间化作目光如炬、孤狼般铁血冷酷的顶级武士。
* **英文短视觉锁（`short_anchor_en`）**：`Ruggedly handsome 40-year-old Chinese actor Chu Tianjiao (182cm, oiled slick-back dark hair, lean cheetah-muscular build, fearless rogue smirk), in a rain-damp black chauffeur suit or tight charcoal T-shirt drawing the katana Murasame from a black umbrella sheath.`
* **视觉红线**：严禁中年发福油腻感，必须呈现猎豹般紧实强悍体态；严禁夸张西式风衣墨镜；严格保持暴雨夜与地下暗房的 35mm 电影胶片颗粒质感，严禁任何二维卡通或CG渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：暴雨倾盆的夜色高架路或城市街角，四十岁上下英俊沧桑的中国男人站在黑色防爆加长豪车车门前，油光背头被雨水淋湿垂落几缕碎发；微湿黑色司机西装领口微敞，贴合出猎豹般结实的胸肩轮廓，嘴角挂着浑不吝又狂放的笑意，单手正从黑色长柄雨伞鞘中缓缓拔出寒光凛冽的白木柄日本名刀“村雨”，眼底暗金光芒微闪。

```text
Prestige Chinese urban-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A ruggedly handsome 40-year-old Chinese male actor portraying Chu Tianjiao (182cm, oiled slick-back dark hair dampened with rain-wet strands across forehead, light masculine stubble, lean cheetah-like muscular physique beneath a rain-soaked tailored black chauffeur suit and open-collar dark shirt). Standing beside the glossy wet fender and glowing headlights of an ultra-long black armored luxury chauffeur sedan at night, drawing a gleaming white-wood-hilted Japanese katana Murasame halfway out of a sleek black long-umbrella sheath with a fearless, streetwise rogue half-smirk, subtle warm gold glint igniting in his fierce eyes. Torrential rain streaks backlit by cold white headlights and wet asphalt neon reflections, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：真人演员双造型三视图（左侧展示市井黑色司机西装与地下室紧身 T 恤猎豹肌肉轮廓）及四向情绪表情切片（豪车旁叼烟吹牛痞笑 / 暗房凝视妻儿照片深沉温柔 / 暴雨高架“时间零”冷酷杀意 / 昆古尼尔贯背飙血仍咬牙大笑吼出“跑！”）。

```text
Live-action film production character sheet and expression study shot on ARRI Alexa 65 with 50mm cinema prime lens, clean neutral dark charcoal studio backdrop. Same ruggedly handsome 40-year-old Chinese actor (182cm, oiled slick-back hair, lean muscular build): on the left, three-angle turnaround comparing his tailored black chauffeur suit (holding black umbrella-sheathed katana) and his basement form-fitting dark tight T-shirt highlighting athletic cheetah muscle contours; on the right, four close-up cinema emotion stills: 1. relaxed streetwise boasting grin smoking a cigarette, 2. quiet melancholic tenderness in warm red darkroom light, 3. ice-cold golden-eyed warrior glare in heavy rain, 4. blood-stained defiant fatherly roar refusing to yield. Authentic pores and weathered maturity, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：2004 年台风高架·时间零迎战奥丁（《龙族Ⅱ》序幕）（建议比例 `--ar 21:9`）

* **画面锚点**：2004 年台风“蒲公英”狂暴倾盆的无限高架桥尽头，黑色防爆加长轿车雪亮前大灯刺破浓重白雾；一身黑衣湿透蒸腾出血红色高热雾气的楚天骄独自横刀挡在车前，开启“时间零”将漫天暴雨与黑色血滴悬滞半空，正面迎击浓雾中骑乘八足金鳞天马、高举发光神枪昆古尼尔的独眼奥丁。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, epic tragic wide shot on an endless rain-swept elevated highway during a raging typhoon at night. Blinding white headlights of a matte-black armored luxury Maybach-style limousine pierce swirling storm mist where an intimidating armored silhouette of Odin atop an eight-legged golden-scaled stallion raises the glowing spear Gungnir. Standing defiantly alone in front of the car, Chu Tianjiao in a drenched black chauffeur suit grips his silver katana Murasame amidst thousands of Time-Zero suspended raindrops frozen midair and faint crimson heat-mist steaming from his shoulders, shielding his teenage son's escape. High-contrast storm backlight, wet asphalt reflections, Hollywood practical rain-and-bullet-time VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆立绘、三视图、表情表与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 暴雨加长豪车旁黑伞拔刀村雨真人定妆剧照
* `images/turnaround.png`（`16:9`）— 司机黑西装与地下室紧身 T 恤猎豹身形对比三视图
* `images/expression-sheet.png`（`16:9`）— 痞气吹牛、暗房柔情与暴雨死战情绪表情表
* `images/storyboard-01.png`（`21:9`）— 2004 年台风高架桥时间零独自迎战奥丁宽银幕剧照
