# 路鸣泽（小魔鬼） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`漆黑` / `鎏金` / `夕阳血红`
* **核心意象符号**：纯黑小礼服西装、白丝绸领巾、白方口皮鞋、黑海白帆、血色残阳、北极罂粟
* **身高比例与演员选角锚点**：实拍选角锁定 **13–14 岁**清瘦俊美华裔少年演员（身高约 **155–160 cm**），肤白如瓷、五官精致清冷却自带跨越时光的古旧优雅；着裁剪极度考究的纯黑小西装、挺括立领白衬衫、洁白真丝领巾、雪白袜与**白色方口皮鞋**，瞳孔呈罕见清澈却隐含威严的**淡金色虹膜**。
* **英文短视觉锁（`short_anchor_en`）**：`13-to-14-year-old pale delicate Chinese boy actor (158cm slender aristocratic frame, luminous porcelain skin, jet-black neatly parted hair, pale-gold irises), wearing an immaculate tailored jet-black miniature evening suit, crisp white silk cravat, white socks, and vintage white square-toe leather shoes.`
* **视觉红线**：严禁偏胖体态；严禁动画大眼漫画感或人偶僵硬感；黑小西装、白丝绸领巾、白方口皮鞋、淡金瞳孔为全片绝对视觉锁。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 实拍影视剧照。13–14 岁苍白精致的华裔少年演员优雅坐于爬满常春藤的古旧哥特石台上，黑发梳理一丝不苟，纯黑小礼服配洁白真丝领巾与白色方口小皮鞋，淡金色虹膜倒映黄昏余晖，嘴角带着既纯良又忧伤戏谑的微笑。

```text
Prestige Chinese dark-fantasy live-action drama still, cinematic medium portrait from thighs up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. An extraordinarily delicate, porcelain-skinned 10-to-12-year-old Chinese boy actor portraying the little devil Lu Mingze: finely sculpted youthful round-cheeked aristocratic face, straight jet-black eyebrows, immaculately slick-combed glossy jet-black short hair, clear luminous pale-gold irises gazing straight into the camera lens with an angelic yet subtly mocking omniscient half-smile. Wearing an immaculate bespoke jet-black miniature evening suit, crisp white stand-collar shirt, neat crisp white silk bow tie, and a fine white lace-edged handkerchief neatly folded in the breast pocket, leaning gracefully against a weathered ivy-draped gothic stone balustrade while lightly holding one single pure white rose in one hand, clean framing above the knees with no shoes visible. Late afternoon golden sunlight slicing across cool gothic stone shadows, authentic wool and silk textures, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：影视定妆棚中性深灰幕布实拍参考图。左侧展示纯黑小礼服+白方口皮鞋全身正/侧/背三视图（呈现少年修长纤细比例），右侧四格特写记录纯真戏谑、夕阳落泪、熔金君王怒相与临终破碎微笑。

```text
Live-action film costume and expression reference sheet for the same 13-to-14-year-old pale delicate Chinese boy actor in an immaculate tailored jet-black miniature suit, white silk cravat, and white square-toe leather shoes, shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark charcoal studio backdrop. Left half shows full-body front, side profile, and back turnaround views revealing the crisp tailoring and white square-toe shoes; right half shows four close-up headshots: mischievous playful contract smile, quiet melancholic tears under sunset light, fierce golden-eyed ancient sovereign authority, and fragile exhausted farewell smile. Natural skin texture, authentic silk and wool weave, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：血色夕阳与尖塔告别（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》3E 考试灵视梦境实拍宽银幕关键帧。高耸入云的哥特钟塔顶尖背靠巨大血红残阳，小魔鬼背光站在石檐边缘微笑挥手告别，眼角微弱泪痕在暖红逆光中反光，脚下是实景微缩与航拍合成的深渊雾海与尖塔林立。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens. Surreal wide shot at the summit of a towering gothic stone clocktower backlit by an impossibly large blood-red setting sun hanging low on the horizon. The 13-to-14-year-old pale Chinese boy actor in his tailored jet-black miniature suit and white silk cravat stands poised on the weathered stone ledge, dark coat hem fluttering in high-altitude wind, waving goodbye calmly while two faint glistening tear tracks catch the crimson rim light on his cheeks. Far below stretches an endless abyss of jagged gothic rooftops and drifting storm mist. Anamorphic crimson lens flare, tactile weathered stone and wet windblown hair, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

### D. 跨卷高光分镜：三万米平流层·骨白与黑翼融合空战（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ·下》三万米高空实拍特效大场面。100% 融合态少年背生骨白脊刺与撕裂黑翼，于发光东京夜景与漆黑平流层之间迎战巨型惨金白王古龙，天空六道轨道“天谴”钨棒白炽光柱刺破黑夜俯冲而下。

```text
Live-action dark-fantasy sci-fi blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens in the pitch-black upper stratosphere 30,000 meters above the curved horizon and glowing city grid of night Tokyo far below. The pale Chinese teenage boy in a 100-percent dragon fusion state—bone-white dorsal spines and translucent tattered jet-black dragon wings erupting from torn black formalwear, subtle dark-gold scale patterns across cheeks and pale-gold eyes blazing—locks in high-speed midair combat against a colossal pale-gold winged serpent dragon rendered with hyper-realistic practical-scale textures. Six blinding white-hot orbital kinetic tungsten rods streak downward from space like incandescent judgment spears lighting up ice clouds. High-altitude atmospheric scattering, IMAX practical explosion embers, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 纯黑小礼服+白丝绸领巾+白方口皮鞋哥特石台定妆剧照
* `images/turnaround.png`（`16:9`）— 角色全身三视图定妆参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 血色残阳与尖塔含泪挥别梦境宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 三万米平流层骨白与黑翼融合斩白王跨卷分镜
