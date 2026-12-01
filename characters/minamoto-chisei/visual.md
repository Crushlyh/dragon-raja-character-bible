# 源稚生 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`墨黑` / `鎏金` / `血红`
* **核心意象符号**：浮世绘彩绣内衬黑色长风衣、龙胆纹银戒、传世双刀“蜘蛛切”与“童子切安纲”、无品牌防晒油与象龟
* **身高比例与演员选角锚点**：真实约 `181cm`（穿皮鞋约 `184cm`）的 26 岁冷峻俊美日系男演员；肤色白净如上等大理石、五官精致微带东方贵气，平日目光冷锐避人直视，掌心与指节却因常年握刀磨砺得粗糙如砂岩；身披剪裁冷冽的黑色长风衣（拔刀振开衣襟时方显露绚丽浮世绘女神太阳内衬）。
* **英文短视觉锁（`short_anchor_en`）**：`Minamoto Chisei (real-life 26yo 181cm strikingly handsome pale marble-skinned Japanese lead actor, stoic cold gaze, tailored black long trench coat with vivid Ukiyo-e silk lining depicting a golden-haired goddess holding the sun, gentian-crest silver ring on left hand, twin Japanese katanas Onikiri and Doujikiri)`
* **视觉红线**：严禁画成浮夸油腻的黑帮打手或柔弱失真美人；浮世绘内衬只在拔刀风起时微敞显露，不可日常招摇大敞；严禁非真人风格化线条、游戏 CG 脸或数字手绘涂抹质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：东京暴雨夜霓虹摩天大楼天台实景，皮肤冷白如大理石的 26 岁俊美冷峻黑道大家长微敞黑色长风衣——风吹衣襟瞬间露出一角绚丽浮世绘金发太阳女神刺绣内衬；左手戴龙胆纹银戒轻夹燃烧的无品牌细支香烟，腰际与手中紧握一红一暗传世双刀“蜘蛛切”与“童子切”，霓虹冷蓝与湿润雨丝勾勒孤皇轮廓。

```text
Prestige Japanese neo-noir live-action cinema still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A stunningly handsome, coldly aloof 26-year-old 181cm Japanese leading male film actor portraying Minamoto Chisei: pale marble complexion, refined slightly delicate aristocratic East Asian bone structure, razor-sharp cold dark eyes, damp neat layered jet-black hair swept back off his brow by midnight rain. Wearing a sharp tailored pitch-black long wool trench coat buttoned cleanly over a black suit and crisp white shirt with the hem falling naturally, his left hand wearing a carved gentian-crest silver ring resting steadily on the wrapped hilt of one single dark-crimson-lacquered Japanese katana sheathed cleanly at his hip, right arm resting naturally at his side with empty hand. Standing on a rain-drenched Tokyo high-rise rooftop at midnight with distant blurred neon bokeh and fine falling rain streaks, cold moody cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 造型三视图与四联核心情绪表情参考表（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 26 岁冷峻日系男演员的三视图与四联情绪特写：1）避人直视的冷面天照大家长态、2）提起去法国海滩卖防晒油时眼角泛起半秒倦怠温柔的苦笑态、3）解放言灵·王权时暗金瞳燃烧且皮肤浮现微血管张力的威严爆发态、4）红井骨甲碎裂流下血泪的绝境破碎态。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral cool-charcoal studio backdrop. Same strikingly handsome pale-skinned 26-year-old 181cm Japanese male actor in a tailored black long trench coat revealing a glimpse of Ukiyo-e silk lining, black suit, gentian-crest silver ring, and twin katanas Onikiri and Doujikiri. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) stoic cold averted gaze as Yakuza patriarch, 2) rare weary wistful half-smile dreaming of French beach sunshine, 3) fierce blazing golden-pupil authority with subtle dark capillaries during Word Spirit King's Authority, 4) devastated cracked-bone grief with crimson blood tears in his final moment. Authentic skin pores, wool drape, clean directional cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：壁画厅·言灵“王权”百倍重力崩裂（龙族Ⅲ中）（建议比例 `--ar 21:9`）

* **镜头设计**：地下深红灯火映照的古代壁画石殿内，源稚生甩开浮世绘黑长风衣、双持“蜘蛛切”与“童子切”，暗金皇血眼眸炽亮如熔铁，皮肤血管隐现紫黑，发动序列号 91 **言灵·王权**——无形百倍超重力冲击波将周围巨型石砖向地心压碎呈蛛网状塌陷，雨点般飞溅的碎石与扑来的死侍群全数被死死钉跪在地。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a vast subterranean ancient stone mural temple lit by flickering crimson-amber firelight. The stoic 26-year-old Japanese actor portraying Minamoto Chisei stands at the center with his black trench coat billowing open to reveal the Ukiyo-e golden goddess lining, blazing molten-gold royal pupils flaring and dark capillaries surfacing along his neck as he draws twin katanas Onikiri and Doujikiri. Unleashing Yanling 91 King's Authority, a massive invisible gravity pressure shockwave cracks and flattens the heavy stone floor tiles radially downward in realistic slow-motion fracture ripples, forcing dozens of monstrous subterranean creatures and flying debris violently onto their knees in swirling dust and ember sparks. Hollywood practical physical destruction VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成实拍定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 浮世绘内衬黑风衣双刀大家长天台雨夜定妆剧照
* `images/turnaround.png`（`16:9`）— 黑风衣双刀演员全身三视图定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联情绪与王权/血泪特写表情表
* `images/storyboard-01.png`（`21:9`）— 壁画厅言灵·王权重力碎地压制宽银幕分镜
