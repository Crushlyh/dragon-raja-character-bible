# 路明非 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`灰蓝` / `墨绿` / `暗金` / `赤金`
* **核心意象符号**：无商标老式商务笔记本（红色指点杆）、枯萎蒲公英、炼金短刀“贪婪”、生命刻度轮盘触屏手机
* **身高比例与演员选角锚点**：**18 岁（《龙族Ⅳ》20 岁）｜ 赤足 173cm / 着鞋 175cm**｜ 腰围二尺一、极度消瘦且平时略塌肩；严格按真正 18 岁中国青春男主角选角（柔和少年下颌线、清澈无皱纹肌肤、半长微乱黑发、眼角微微下垂），**全书日常与校服绝不戴眼镜**。
* **角色一致性锚点**：18 岁清澈少年感 + 半长微乱黑发 + 眼角微垂（无眼镜）+ 墨绿银边校服 + 玫瑰红领巾 + 暗金炼金短刀（贪婪）
* **英文短视觉锁（`short_anchor_en`）**：`Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat)`
* **视觉红线（DON'T）**：原著日常与校服阶段严禁佩戴任何眼镜；严禁肌肉猛男体型或苍老皱纹面相；严禁任何非真人影视实拍的平涂绘画或 3D CG 塑料质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：真正 18 岁高中少年感中国青年男演员中景剧照（柔和少年下颌线、清澈无皱纹肌肤、略乱碎发刘海、眼角微垂带些倦怠自嘲却不显老气，原著不戴眼镜）；身着剪裁合体的卡塞尔学院墨绿色修身羊毛西装校服滚银色细边、金色衣扣、白衬衫、深玫瑰红领巾，左胸绣银色世界树校徽；左手插兜，右手自然搭在身侧暗金古铜炼金短刀（贪婪）刀柄上。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A fresh-faced, genuinely 18-year-old slender Chinese teenage male lead actor portraying Lu Mingfei, authentic high-school boy youthfulness with soft boyish jawline, smooth clear teenage skin with zero wrinkles, natural harmonious East Asian facial proportions, soft slightly messy medium-short black hair with natural wispy bangs across his forehead, no glasses, expressive slightly downturned dark teenage eyes mixing quiet daydreaming melancholy with gentle hidden resolve, and a relaxed, endearing, slightly wry teenage half-smile as he turns three-quarters toward the camera with slim relaxed shoulders. Wearing a sharp tailored dark emerald-green wool academy blazer with fine silver lapel piping, brass buttons, and a small silver-embroidered World Tree crest on the left breast pocket, crisp white shirt, and deep rose-red silk cravat tie, left hand casually tucked in pocket, right hand resting naturally on the hilt of a weathered curved dark-gold antique dagger at his side. Soft cool afternoon window light and warm glowing brass desk lamps inside an atmospheric European gothic university library melting into creamy shallow bokeh behind him, flattering youth-cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### A2. 日常休闲无眼镜定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：与主定妆同款 18 岁清瘦少年演员面容、眼角微垂与乱糟糟黑发，**全程无眼镜**；身着宽大洗旧纯白纯棉 T 恤，坐在 2000 年代南方老城网吧或老旧楼道窗边，怀里抱一台无商标哑光黑旧式商务笔记本（键盘中央带一点红色指点杆），眼神发呆自嘲又流露微弱孤寂。

```text
Keep the exact same genuinely 18-year-old slender Chinese teenage lead actor portraying Lu Mingfei from <Picture 1>, preserving his exact soft boyish jawline, smooth clear teenage skin, messy medium-short black hair with wispy bangs, subtly downturned dark eyes, and strictly no glasses. Change his outfit, pose, and setting into a candid medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens: wearing a slightly oversized faded pure white crew-neck cotton T-shirt with relaxed slouched shoulders, cradling a closed unbranded matte-black vintage boxy laptop on his lap inside a dimly lit early-2000s southern Chinese internet cafe corridor bathed in soft cool cyan fluorescent bounce and warm amber late-afternoon window light. Relaxed candid daydreaming expression with a subtle self-mocking half-smile, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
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
