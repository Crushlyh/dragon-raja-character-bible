# 路明非 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`灰蓝` / `墨绿` / `暗金` / `赤金`
* **核心意象符号**：无商标老式商务笔记本（红色指点杆）、枯萎蒲公英、炼金短刀“贪婪”、生命刻度轮盘触屏手机
* **身高比例与演员选角锚点**：**18 岁（《龙族Ⅳ》20 岁）｜ 赤足 173cm / 着鞋 175cm**｜ 腰围二尺一、极度消瘦且平时略塌肩；严格按真正 **18 岁高三中国青春男主角** 选角（柯达 35mm 电影胶片直出质感、可见毛孔与窗光 1:3 侧颜阴影、零美颜滤镜、清瘦分明下颌线而不幼化亦无消瘦老气、自带微垂倦怠的衰仔松弛感、半长微乱碎黑发、眼角微垂），**全书日常与校服绝不戴眼镜**。
* **角色一致性锚点**：正宗 18 岁胶片实拍清瘦男主骨相与衰仔松弛感（零美颜磨皮）+ 半长微乱黑发 + 眼角微垂（无眼镜）+ 墨绿银边校服 + 玫瑰红领巾 + 暗金炼金短刀（贪婪）
* **英文短视觉锁（`short_anchor_en`）**：`Lu Mingfei (real-life genuinely 18yo 173cm very slender Chinese high-school senior male lead actor with unretouched raw 35mm film skin texture and pores, lean slim jawline, slightly slouched narrow shoulders, unkempt half-long messy black hair, heavy-lidded subtly downturned dark eyes with faint late-night teenage shadows and deadpan slacker aura, zero beauty filter, strictly no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat)`
* **视觉红线（DON'T）**：原著日常与校服阶段严禁佩戴任何眼镜；严禁美颜磨皮滤镜、冷白塑料假面感或无影棚拍打光；严禁过分幼化娃娃脸、肌肉猛男体型或消瘦沧桑老气面相；严禁任何非真人影视实拍的平涂绘画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：正宗 18 岁高三清瘦男主角 35mm 柯达胶片直出腰上中景剧照（自然暖黄皮质、可见毛孔与 1:3 窗光侧影、零美颜磨皮、清瘦少年下颌线而不显幼态亦无老气皱纹、杂乱碎发刘海、眼角微垂带些熬夜黑眼圈与斜眼自嘲的衰仔松弛感，原著不戴眼镜）；略塌窄肩身着卡塞尔学院墨绿色修身羊毛西装校服滚银色细边、哑光金扣、微松白衬衫、深玫瑰红领巾，左胸绣银色世界树校徽；左手懒散插兜，右手自然搭在腰间带鞘暗金蚀纹炼金短刀直柄上。

```text
Unretouched candid 35mm theatrical cinema film still, medium portrait from waist up, shot on Kodak Vision3 500T film with ARRI Alexa Mini LF and vintage 85mm f/1.8 Cooke cinema lens, raw realistic cinematography like a serious Chinese coming-of-age theatrical movie. A real-life 18-year-old slender Chinese high-school senior male lead actor (173cm, very thin narrow build) portraying Lu Mingfei with genuine 18-year-old bone structure and unmistakable slacker shuai-zai aura—neither a chubby 14-year-old baby-face nor a gaunt 23-year-old adult. Lean youthful 18-year-old oval face with a clean slim teenage jawline and natural youthful cheek fullness (not hollow or weathered), straight nose, natural untidy dark eyebrows, relaxed thin-medium lips settled into a candid deadpan, lazy, mildly self-deprecating crooked half-smirk (not a bright posed smile). Heavy-lidded, slightly downturned dark almond eyes with faint authentic late-night teenage shadows and natural window catchlight, glancing slightly sideways with weary slacker nonchalance hiding quiet leading-man depth. Strictly no glasses. Completely unretouched raw teenage boy skin with natural warm East Asian undertone, visible fine pores, faint natural skin-tone variation, slight natural sheen on the nose bridge, zero makeup and zero beauty filter. Unkempt half-long messy choppy black hair with uneven bangs falling naturally near his eyebrows. Noticeably slouched relaxed narrow shoulders in a candid un-posed three-quarter stance, wearing a slightly loose-draped tailored dark emerald-green wool Cassell academy blazer with fine silver lapel piping, matte brass buttons, small silver-embroidered World Tree crest on the left breast pocket, slightly eased white cotton shirt collar, and a loosely knotted deep rose-red silk cravat; left hand jammed lazily in pocket, right hand resting loosely on the straight etched antique dark-gold bronze hilt of a sheathed short dagger at his waist. Natural overcast afternoon window light from 45 degrees camera-left inside an old European gothic university library creating authentic 1:3 cinematic shadow modeling across the far side of his face and jaw, warm tungsten brass desk lamp softly glowing in the dark wood bokeh behind him, authentic wool fabric texture, organic 35mm Kodak film grain, raw unretouched movie frame, no beauty filter, no skin smoothing, no studio ring light, no eyeglasses, not baby-faced child, not gaunt 25-year-old, no waxy plastic skin, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### A2. 日常休闲无眼镜定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：与主定妆同款 18 岁清瘦高三少年胶片真实质感（可见毛孔、零美颜滤镜）、眼角微垂衰仔神态与乱糟糟黑发，**全程无眼镜**；身着宽大洗旧纯白纯棉 T 恤，坐在 2000 年代南方老城网吧或老旧楼道窗边，怀里抱一台无商标哑光黑旧式商务笔记本（键盘中央带一点红色指点杆），眼神发呆自嘲又流露微弱孤寂。

```text
Keep the exact same real-life 18-year-old slender Chinese high-school senior lead actor identity portraying Lu Mingfei from <Picture 1>, preserving his exact lean youthful 18-year-old jawline, natural unretouched warm teenage skin with visible fine pores, faint late-night under-eye shadows, lazy self-mocking slacker aura, unkempt messy choppy black bangs, heavy-lidded downturned dark eyes, zero beauty filter, and strictly no glasses. Change his outfit, pose, and setting into an unretouched candid 35mm theatrical cinema film still from waist up, shot on Kodak Vision3 500T film with ARRI Alexa Mini LF and vintage 85mm f/1.8 Cooke cinema lens: wearing a slightly oversized faded pure white crew-neck cotton T-shirt with slouched narrow shoulders, cradling a closed unbranded matte-black vintage boxy laptop on his lap inside a dimly lit early-2000s southern Chinese internet cafe corridor lit by natural directional cyan fluorescent bounce and warm amber late-afternoon window light creating real shadow depth across his face. Candid lazy daydreaming deadpan gaze with a slight crooked self-mocking half-smirk, organic 35mm Kodak film grain, raw unretouched movie frame, no beauty filter, no airbrushed smoothing, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人电影选角与连戏定妆参考板（左半部为墨绿银边校服正/侧/背三视图全身站姿，体现 173cm 消瘦塌肩比例且无眼镜；右半部为四格电影特写表情组：`slouch_numb` 塌肩麻木、`self_mocking_wry` 苦笑自嘲、`heartbreak_silent` 失声隐忍、`golden_awakening` 瞳孔燃起暗金微光）。

```text
Live-action film costume fitting and continuity reference sheet on a neutral warm-grey studio backdrop, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens. Featuring the exact same genuinely 18-year-old slender Chinese teenage male actor portraying Lu Mingfei (173cm, very slim build, messy medium-short black hair, subtly downturned dark eyes, strictly no glasses). Left side shows full-body front, side profile, and back turnaround views in his tailored dark emerald-green wool academy blazer with silver piping, white shirt, deep rose-red cravat tie, dark trousers, and black derby shoes with slightly slouched shoulders. Right side shows a 2x2 grid of close-up cinematic headshots capturing four key expressions: slouched numb daydreaming, wry self-mocking half-smile, silent heartbroken restraint with glistening eyes, and fierce awakened calm with faint molten-gold rings igniting inside his dark pupils. Even soft cinema studio lighting, authentic fabric texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：三峡水底·孤身弑龙（建议比例 `--ar 21:9`）

* **镜头设计**：极宽银幕仰拍视角。深 80 米幽暗墨绿江水，银色气泡上升；路明非身穿紧身黑色战术潜水服（无眼镜），眼瞳骤现一圈熔融淡金龙火，双手紧握暗金弯曲短刀“贪婪”迎向深渊；下方漆黑水体中，青铜龙王庞大剪影伴随炽烈灼金龙瞳与水下热浪畸变撕裂黑暗扑面而来。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, dramatic low-angle underwater shot 80 meters beneath a murky dark emerald-green river. A slender 18-year-old Chinese teenage male actor in a tight black tactical wetsuit (no glasses, wet messy black hair floating in the current), glowing molten-gold dragon rings igniting in his dark pupils, gripping an ancient curved dark-gold bronze dagger tightly with both hands. Above him, a faint silver rescue cable ascends toward distant surface light; below him in the pitch-black abyss, the colossal silhouetted bronze dragon head with burning molten-gold eyes and underwater thermal heat distortion lunges upward. Swirling practical silver air bubbles, intense high-contrast chiaroscuro underwater cinema lighting, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### D. 跨卷高光电影宽银幕分镜：圣心医院雨夜硬接昆古尼尔（龙族Ⅳ · 建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅳ》终局宽银幕实拍分镜。暴雨夜医院庭院长廊外，剪着利落层次短发的 20 岁路明非身穿破损浸雨的黑色定制西装与黑风衣（无眼镜），张开双臂死死挡在顺直暗红长发的诺诺身前，以血肉胸膛硬接贯胸而过的炽烈黄金神枪；16 倍融合下脊背炸裂青黑龙鳞与暗金血纹，冷雨与飞溅红金电火花撕裂黑夜。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, rain-lashed hospital courtyard at night. A slender 20-year-old Chinese male lead actor with short layered wet black hair and no glasses, wearing a tattered rain-soaked tailored black wool trench coat over a dark suit, spreads both arms wide like a shield in front of a slender red-haired young woman with sleek straight dark burgundy hair. He takes a blazing cursed golden spear straight through his chest as dark bronze-black dragon scales and bruised crimson-gold bio-luminous veins erupt across his torn back under storm lightning, practical rain droplets, sparks, and flying debris backlit by cold blue moonlight and warm fiery gold reflections, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 卡塞尔墨绿校服定妆剧照（手持炼金短刀“贪婪”，无眼镜）
* `images/portrait-casual.png`（`2:3`）— 日常宽大白 T 恤怀抱黑框指点杆笔记本定妆剧照（无眼镜）
* `images/turnaround.png`（`16:9`）— 卡塞尔墨绿校服三视图全身参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪特写表情表
* `images/storyboard-01.png`（`21:9`）— 三峡水底孤身弑龙电影宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅳ》圣心医院雨夜硬接昆古尼尔宽银幕分镜
