# 奥丁（Odin） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`白银` / `深宝蓝` / `熔岩橙` / `裹尸布白`
* **核心意象符号**：光滑白银面具（眼嘴孔隙喷薄熔岩金光）、深宝蓝风氅与血符白裹尸布、八足金鳞天马斯莱普尼尔、粗糙枯枝神枪昆古尼尔
* **身高比例与演员选角锚点**：具备古神祇压迫感的宏阔高大身形（步战立姿约 `205cm`，骑乘八足天马斯莱普尼尔时整体视觉高度逾 `310cm`），肢体静如青铜神像；全脸覆戴光滑反冷光的**白银铁面具**，面具眼孔与嘴孔同时喷薄如成吨熔岩般的赤金色刺眼光焰；全身裹紧写满血红色古老咒符的白色裹尸布，外披暗金重甲与猎猎飞扬的深宝蓝色长风氅。
* **英文短视觉锁（`short_anchor_en`）**：`Odin (towering mythic Dragon King presence, smooth cold silver iron mask pouring blinding molten orange-gold lava light from eye and mouth slits, blood-runed white mummy wrappings beneath tarnished dark-gold armor and a billowing deep royal-blue cape, wielding the rough gnarled glowing branch spear Gungnir)`
* **视觉红线**：严禁摘下面具露出凡人面孔；白银面具须呈现冷硬锻打金属质感而非塑料道具；严禁夸张浮夸的廉价游戏光效、动漫线条或数字插画涂抹感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：暴雨蒸腾成滚滚浓白热雾的深夜实景高架桥中央，威严如神魔降世的奥丁骑乘在鼻孔喷吐蓝白电弧的八足金鳞天马斯莱普尼尔背上；暗金战甲外披深宝蓝长风氅、内缠写满血红符文的紧身白色裹尸布，光滑白银面具的眼孔与嘴孔喷薄出炽烈赤金熔岩光芒，手中斜指一截粗糙世界树枯枝般流转微光的神枪昆古尼尔。

```text
Prestige dark-fantasy epic live-action blockbuster film still, cinematic medium-full portrait from knees up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. The towering 205cm mythic Dragon King Odin standing alone motionless in torrential midnight rain on a concrete highway overpass, the downpour flash-vaporizing around his figure into dense churning white steam fog with zero horse in frame. Wearing an austere, completely smooth, expressionless cold hammered sterling-silver full face mask with zero mouth opening and zero grin, from whose single right eye-slit beams a fierce blinding molten-gold solitary eye glow piercing the steam. Draped in a heavy rain-darkened deep royal-blue coarse wool cloak over tarnished dark-gold bronze plate armor, his forearms and hands tightly bound in aged white linen mummy shrouds marked with dried blood-red archaic runes, one wrapped hand holding upright the rough gnarled charred-black ancient ashwood spear Gungnir. Stark stormy moonlight and churning backlit steam clouds, Hollywood practical metalwork and linen textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 造型四态与面具光焰表情参考表（建议比例 `--ar 16:9`）

* **画面锚点**：冷灰实景棚拍灯光下，展示神王奥丁的全身战甲三视图与四联面具光焰特写（含高架桥雨夜神威态、低首凝视昆古尼尔的千年缅怀态、阿瓦隆白衣死神冷笑侧首态、天马折戟后面具暴怒喷薄熔岩焰流态）。

```text
Live-action film wardrobe and creature reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral dark slate-grey studio backdrop. Same towering Dragon King Odin in tarnished dark-gold armor, blood-runed white mummy wrappings, and deep royal-blue cape holding the rough branch spear Gungnir and iron-grey curved greatsword. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up mask and lighting grid: 1) impassive upright silver mask pouring steady searchlight-bright molten gold from eye slits in rain steam, 2) mask tilted slightly downward staring at Gungnir with subdued dim embers in ancient wistful stillness, 3) white-hooded Avalon shroud framing a subtle cold side-tilt with razor-sharp gold glinting behind the slits, 4) furious battle eruption with blinding molten-orange lava light and superheated white steam pouring violently from both eye and mouth slits. Authentic forged metal patina, coarse linen wrappings, clean cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：圣心仁爱医院花坛黑枯·昆古尼尔投枪对撞（龙族Ⅳ）（建议比例 `--ar 21:9`）

* **镜头设计**：圣心仁爱医院暴雨夜玻璃暖房与花园实景，红黄郁金香与常青松柏在奥丁逼近瞬间褪色黑枯碎落狂风；骑乘八足金鳞天马的奥丁在滚滚蒸汽白雾中投出神枪昆古尼尔，一道炽白金因果律命运丝线直穿雨幕射向红发少女诺诺，而张开黑翼与双臂的少年路明非迎面扑入枪尖轨迹硬接必杀一击。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens in a torrential rainstorm outside a historic stone hospital glass conservatory at night. Garden red-and-yellow tulips and evergreen pines instantaneously drain of color, blacken, wither, and shatter into swirling dead ash petals as the Dragon King Odin advances amid billowing superheated white steam fog astride his eight-legged golden-scaled warhorse Sleipnir. Odin hurls the rough glowing spear Gungnir, trailing a taut blinding crimson-gold causal thread straight toward a sleek dark-red-haired young woman, while a black-winged 18-year-old boy leaps arms-outstretched directly into the spear's path taking the catastrophic impact head-on. Blinding gold-crimson practical pyrotechnic flare, flying rain droplets frozen in storm light, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成实拍定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 白银面具熔岩瞳深蓝风氅与八足天马执昆古尼尔定妆剧照
* `images/turnaround.png`（`16:9`）— 战甲三视图与四联面具光焰变化参考表
* `images/expression-sheet.png`（`16:9`）— 面具光焰四态特写参考表
* `images/storyboard-01.png`（`21:9`）— 圣心仁爱医院花坛黑枯与昆古尼尔贯胸对撞宽银幕分镜
