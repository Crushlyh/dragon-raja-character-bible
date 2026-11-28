# 赫尔佐格（橘政宗 / 王将） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`纯白` / `公卿黑金` / `苍白电青`
* **核心意象符号**：能剧公卿面具、印第安催眠木梆子、白麻和服与复古苏式军装伪装、白王圣骸与神剑天丛云
* **身高比例与演员选角锚点**：实拍选角身高定标约 **178 cm**（穿皮靴/木屐约 **181 cm**，原著未明示具体厘米数值，按修长精干长者定标）；选角呈现极其诡异的矛盾感——**八十岁老人的沧桑深邃眼窝**与**二十岁青年般的挺拔英俊刀削轮廓**并存，纯银白发一丝不苟向后梳理，左胸留有 1991 年陈旧枪伤疤。橘政宗态为纯黑温厚眼瞳，新白王态化作融金熔岩光华。
* **英文短视觉锁（`short_anchor_en`）**：`Ageless silver-haired European-Japanese villain actor (178cm lean aristocratic build, paradoxical mix of deeply weathered elderly eye sockets and sharply chiseled youthful facial contours, neatly slicked-back pure silver hair, pure black eyes), wearing traditional white linen Japanese kimono under a black haori while holding a pale smiling Noh court-noble mask and an antique wooden clapper.`
* **视觉红线**：严禁画成臃肿和蔼老爷爷或普通反派大叔；“王将”能剧面具必须为嘴角含笑的苍白公卿面具，而非血腥恶鬼面具；严禁出现任何日系虚拟风格或手绘笔触。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 暗夜和室刀舍实拍中近景人像。银发一丝不苟后梳、兼备沧桑眼窝与俊美冷硬骨相的赫尔佐格（橘政宗态）身着素白麻布和服与黑色羽织，一手轻持嘴角含笑的苍白能剧公卿面具，一手握着印第安催眠木梆子，背后纸拉门透出冷冽电白微光。

```text
Prestige international live-action dark-fantasy thriller drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. An eerie, ageless silver-haired male villain actor (178cm lean aristocratic build) combining deeply weathered elderly eye sockets with sharply sculpted youthful facial contours, neatly slicked-back pure silver hair and cold pure-black eyes. Wearing an authentic crisp white linen Japanese kimono under a dark charcoal-black silk haori jacket inside a shadowy cedarwood tatami study. Holding a pale, subtly smiling antique Noh court-noble mask in his left hand and a carved wooden hypnotic clapper in his right hand. Faint cold electric-blue moonlight filtering through shoji paper screens behind him contrasts with warm flickering candle key light on his face, authentic linen weave and skin pores, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### A2. 赫尔佐格博士与“新白王”终局差分剧照（建议比例 `--ar 2:3`）

* **画面锚点**：北冰洋黑天鹅港暗灰实验室 / 红井登神破茧实拍差分。身着剪裁合体的复古深色呢子军服、领口塞着紫色丝巾（或破茧后覆盖苍白骨瓷肌理、炽金瞳孔紧握“天丛云”古剑），流露冷血科学疯子对“神性演化”的狂热凝视。

```text
Prestige international live-action sci-fi thriller drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. The same ageless silver-haired European actor (weathered hollow eyes over chiseled cheekbones) wearing a tailored vintage dark wool military coat with a deep purple silk ascot tucked into the collar, holding a crystal vodka glass as pale frost crystals cling to frosted steel bulkhead behind him, chillingly calm and narcissistic scientific gaze, cold Nordic arctic window light and subtle metallic rim reflections, realistic wool texture and skin pores, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚深灰中性幕布实拍三视图与四态情绪特写参考（正面/侧面/背面素白麻衣与白西装公卿造型 + 四组核心表情：橘政宗慈父笑、王将催眠冷视、赫尔佐格揭面狂热、新白王临终惊恐破防）。

```text
Live-action film costume and expression reference sheet for the same ageless silver-haired male villain actor (178cm lean build, weathered elderly eye sockets over sharp sculpted features), shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views in traditional white linen kimono with black haori and a sleek white linen Osho suit with a pale Noh courtier mask hanging at his side; right half shows four close-up headshots: warm benevolent Tachibana patriarch smile, cold abyssal Osho stare beside the wooden clapper, manic aristocratic Dr. Herzog reveal smirk, and frantic wide-eyed terrified panic under golden-lit aftermath. Clean cinema studio lighting, authentic linen and wool tailoring, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：红井揭面与新白王诞生（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：红井火山竖井深处实景摄影棚。巨量发着幽光的白色丝茧缠绕火山岩壁与石英血液交换机，赫尔佐格脱胎换骨为新白王，体表如苍白骨瓷，背后舒展巨大的半透明苍白膜翼，手持神代古剑“天丛云”于电弧气浪中升空，宛若冷酷降世的白色圣像。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a cavernous subterranean volcanic shaft wrapped in monumental translucent white silk cocoons and wet black basalt rock. Dr. Herzog ascends mid-air above a cracked quartz blood-transfusion apparatus as the newly reborn White King, his porcelain-pale dragon-scaled body framed by colossal backlit pale bone-white membrane wings spanning across the cavern like a terrifying cross, gripping the ancient bronze-and-bone katana Ame-no-Murakumo crackling with practical pale-blue electrical arcs. Swirling volcanic mist, tangled clear transfusion tubes, and stark volumetric overhead shafts of cold white light, authentic practical wirework and wet stone textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 白麻和服手提能剧公卿面具与木梆子定妆剧照
* `images/portrait-ascension.png`（`2:3`）— 黑天鹅港紫色丝巾复古军服差分剧照
* `images/turnaround.png`（`16:9`）— 橘政宗白麻和服与王将白西装三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态双面情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 红井底蜕变新白王手持天丛云升空宽银幕分镜
