# 康斯坦丁 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`炽白` / `灰烬黑` / `熔岩橙`
* **核心意象符号**：半透残破素白古袍、皮下熔岩微光、弹痕化灰的暗色膜翼、焦边白茶花、白帝城毛笔
* **身高比例与演员选角锚点**：**15–17 岁极度瘦削清秀的中国少年演员**，身高约 **160 cm**、面庞小巧、眉色极淡、皮肤苍白得近乎透明且可见胸骨肋痕，黑瞳纯澈却空洞茫然；实拍采用电影级实体特效妆在苍白皮下与残破半透白袍间呈现如炼钢炉般的炽橙余烬微光，身后展开正在化作发光灰烬的暗色皮革膜翼。
* **英文短视觉锁（`short_anchor_en`）**：`Fragile gaunt 16-year-old Chinese boy actor (160cm frail collarbones visible, translucent pale skin with faint molten-orange furnace embers glowing beneath the surface, light eyebrows, hollow dark eyes), wearing ancient tattered translucent white linen robes with dark leathery dragon wings dissolving into glowing ash.`
* **视觉红线**：严禁变成凶神恶煞的反派怪物或强壮肌肉体格；额心第三只赤金龙眼仅在昂热破额后出现；全片保持 35mm 电影实拍人体与烟火物理质感，绝不出现动画笔触或游戏原画质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 实拍影视剧照。极度瘦削苍白的 16 岁中国少年演员立于焦黑烟雾之中，眼神带着孩童般的恐惧与迷茫依恋；身着残破半透的古朴素白麻纱长袍，苍白皮下透出仿佛过载熔炉般的炽橙余烬微光，身后暗色皮革膜翼边缘正悄然烧成发光灰烬随风飘散，几片焦边白色茶花瓣在逆光中悬停。

```text
Prestige Chinese historical-fantasy live-action cinema still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. An extremely slender, frail, delicate 16-year-old 160cm porcelain-pale Chinese teenage boy actor portraying Constantine: narrow fragile shoulders, damp sleek jet-black short hair clinging lightly to his pale forehead, very faint eyebrows, and large haunting hollow obsidian-black eyes filled with vulnerable fawn-like fear and lonely quiet devotion. Wearing an oversized ancient pale ivory-white coarse woven linen-silk wide-sleeved Chinese robe loosely draping his thin collarbones, standing completely human without wings and without chest markings inside a dim rain-chilled ancient dark timber and bronze pavilion. Softly blurred beside a timber column sits a rough antique ceramic vase holding a single real white camellia blossom, faint wisps of cold mist and subtle practical tiny floating embers drifting in shadowed slate light, shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视定妆棚中性深灰幕布实拍参考图。左侧展示 160 cm 苍白瘦削少年着残破白袍与收敛残翼的全身正/侧/背三视图，右侧四格特写记录泳池空洞寻亲、白帝城怯懦依恋、屋顶血雾嘶喊与草坪殉道终末微笑。

```text
Live-action film costume and expression reference sheet for the same fragile gaunt 16-year-old pale Chinese boy actor in tattered translucent white ancient robes with ash-fraying dark leathery wings, shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views emphasizing his 160cm frail posture and scorched barefoot stance; right half shows four close-up headshots: hollow polite lost-child stare in steam, frightened clinging gaze from Baidi City memories, agonized desperate rooftop scream calling for his brother, and peaceful exhausted tender farewell smile streaked with ash. Authentic pale skin texture and subtle warm subsurface ember glow, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：残破双翼·最后的守护（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》卡塞尔夜间焦黑草坪殉道名场面实拍宽银幕关键帧。后方浓重硝烟中数百支步枪枪口吐出实拍焰火与曳光弹雨，苍白瘦削的少年放弃茧化挺立如殉道圣徒，千疮百孔、正在坍塌化灰的残破膜翼化作人肉盾牌，将跌坐在地的普通华裔青年（老唐）严实护在身后，在漫天火星与弹雨中回头露出疲倦而温柔的微笑。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on a scorched dark university lawn at night. Thick practical gunsmoke and bright orange muzzle flashes from hundreds of rifles erupt across the misty background as glowing tracer rounds streak through the air. In the foreground, the gaunt pale 16-year-old Chinese boy in tattered white robes spreads his torn, bullet-riddled leathery dragon wings—crumbling and disintegrating into glowing incandescent ash and embers like burning parchment—standing tall like a martyred saint to shield the terrified young Chinese-American man in a leather jacket slumped on the grass behind him. Amidst flying sparks and drifting ash, the frail boy turns his head back with a faint, exhausted, tender smile. Heartbreaking tragic cinematography, high-contrast cold moonlight versus warm tracer sparks, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 苍白半透古袍+皮下余烬+化灰残翼少年定妆剧照
* `images/turnaround.png`（`16:9`）— 角色全身三视图定妆参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 卡塞尔草坪残破双翼挡实弹守护哥哥殉道宽银幕分镜
