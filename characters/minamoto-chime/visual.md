# 源稚女（风间琉璃） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`雪白` / `曼珠沙华绯红` / `幽紫`
* **核心意象符号**：歌舞伎白粉浓妆、血红彼岸花（曼珠沙华）广袖和服、未绽放春桃花枝发簪、樱红色刀鞘长刀、白纸折扇、乌木嵌银细长烟袋
* **身高比例与演员选角锚点**：真实约 `176cm`、腰如束素且肩背伶仃消瘦的 26 岁精致清秀日系男演员（面容轮廓与孪生兄长源稚生一致，但更显清俊纤柔）；分饰双重人格状态——“风间琉璃”态为瓷白敷粉、朱唇樱眉的绝代歌舞伎花魁；褪妆“源稚女”态则为黑发微乱、苍白脆弱如 17 岁山中少年的邻家面庞。
* **英文短视觉锁（`short_anchor_en`）**：`Minamoto Chime / Kazama Ruri (real-life 26yo 176cm fragile slender Japanese actor playing dual roles: either alluring porcelain white-powdered male Kabuki Onnagata Kazama Ruri with crimson lips, flowing jet-black hair pinned with an unopened spring peach-blossom branch, blood-red spider-lily silk kimono, white folding fan, and cherry-red scabbard katana; or barefaced pale vulnerable 17yo-looking boy Minamoto Chime holding a slender silver-inlaid ebony smoking pipe)`
* **视觉红线**：严禁画成夸张滑稽的粗俗男扮女装或塑料娃娃脸；须严格呈现正统日本歌舞伎男旦的悲剧古典美学与红颜凄厉感；春桃花发簪必须为“未绽放”的含苞花枝；严禁非真人手绘线条、油彩涂抹或 3D CGI 渲染感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照：素颜双生弟弟源稚女和室月下态（建议比例 `--ar 2:3`）

* **画面锚点**：清冷月光洒落的传统和室榻榻米与白纸障子门前，未施浓妆、容貌轮廓与孪生兄长源稚生几乎一模一样的素颜源稚女，换上柔顺碎发披肩长发，眼神温柔脆弱带着邻家清秀少年气，肩膀比兄长明显更加伶仃消瘦，身着暗炭绯红彼岸花纹真丝和服、轻执素白和纸折扇。

```text
Prestige Japanese live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens inside a moonlit traditional Japanese tatami chamber with shoji paper screens. A strikingly handsome yet delicate, boyishly refined 26-year-old 176cm Japanese male actor portraying barefaced twin brother Minamoto Chime: nearly identical facial bone structure, nose, and jawline to his twin Minamoto Chisei, yet possessing an utterly opposite gentle, approachable, fragile neighbor-boy tenderness and quiet wistful melancholy in his clear dark eyes, with noticeably narrower slender delicate sloping shoulders and willow-slim waist. No white stage powder—natural pale porcelain bare skin, silky long layered jet-black hair gently parted with soft airy bangs framing his temples, wearing an understated charcoal-and-deep-crimson silk kimono subtly woven with dark spider-lily patterns, slender pale fingers lightly holding a plain crisp white paper folding fan. Soft cool silver moonlight slicing gently across tatami mats, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### A2. 角色差分剧照：素颜源稚女安全屋少年态（建议比例 `--ar 2:3`）

* **画面锚点**：东京阴雨黄昏的安全屋窗边，同一位清秀瘦削的演员彻底卸下歌舞伎白粉，纯黑碎发垂落苍白额前，仿佛重新退回十七岁怯懦怕黑的山中少年，裹着浅色薄毯缩坐在榻榻米窗台边，细长苍白手指握着乌木嵌银传统长烟袋，眼神迷蒙脆弱望向窗外细雨。

```text
Prestige Japanese youth-drama live-action film still, cinematic medium portrait, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens beside a rain-streaked apartment window at dusk. Same fragile, slender 26-year-old Japanese male actor completely barefaced as the innocent boyish Minamoto Chime: no stage makeup, soft messy black bangs shading pale vulnerable 17-year-old-looking features, dark weary haunted eyes. Wrapped loosely in a soft knit blanket hugging his knees, thin pale fingers holding a slender silver-inlaid ebony traditional smoking pipe with a wisp of smoke curling into cool twilight gloom, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 造型三视图与双人格四联情绪表情参考表（建议比例 `--ar 16:9`）

* **画面锚点**：同一位纤细清秀日系男演员的彼岸花和服全身三视图与四联双面人格特写：1）风间琉璃白面朱唇、白扇半遮面的戏台幽魂态、2）卸妆素颜源稚女怕黑抱膝微颤的少年怯弱态、3）红井踩碎圣骸时瞳孔染血、疯魔狂笑的恶鬼态、4）梦貘崩塌弑兄后吐血崩毁号啕痛哭态。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral cool-grey studio backdrop. Same slender 26-year-old 176cm Japanese male actor in ornate blood-red spider-lily silk kimono with unopened peach-blossom hair branch, white folding fan, and cherry-red scabbard katana. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up dual-persona expression grid: 1) Kazama Ruri in porcelain Kabuki makeup smiling eerily behind a white folding fan, 2) barefaced Minamoto Chime with messy black bangs trembling in quiet boyish vulnerability, 3) manic blood-streaked Demon King laughter during battle, 4) raw heartbroken sobbing with bloodstained lips as his mask shatters. Authentic silk embroidery texture, real theatrical makeup grain, clean studio lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：梦貘迷宫崩塌·红井兄弟死别（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ下》全卷情感终极爆破。鹿取小镇雨夜无限回廊的木质障子门轰然碎裂坍塌，绯红彼岸花和服撕裂染血的风间琉璃在弑兄瞬间彻底剥落鬼格，化回绝望哭泣的十七岁少年源稚女，跪在暴雨血泊中紧紧抱住面部骨甲裂开流出血泪的孪生兄长源稚生，飘散的白色纸灯笼残片与血色彼岸花瓣漫天坠落。

```text
Live-action dark-fantasy tragedy film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a collapsing surreal rain-swept Japanese wooden corridor dreamscape (Yanling Baku illusion). Torn, blood-soaked crimson spider-lily kimono sleeves billowing around his slender frame, Minamoto Chime—makeup streaked away by rain and tears into his barefaced fragile boyish self—kneels in dark blood-stained water cradling his dying twin brother Minamoto Chisei whose cracked pale bone armor weeps crimson blood tears. Shattered wooden shoji doors, drifting white paper lanterns, and swirling blood-red spider-lily petals collapse into mist and darkness. Devastating operatic backlighting through torrential rain, Hollywood practical set destruction VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成实拍定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 风间琉璃白面彼岸花和服执白扇樱红长刀定妆剧照
* `images/portrait-boy.png`（`2:3`）— 素颜源稚女抱膝持乌木烟袋安全屋少年态剧照
* `images/turnaround.png`（`16:9`）— 曼珠沙华和服全身三视图定妆参考
* `images/expression-sheet.png`（`16:9`）— 双人格四联情绪与崩溃痛哭表情表
* `images/storyboard-01.png`（`21:9`）— 梦貘迷宫崩塌后抱兄痛哭红井死别宽银幕分镜
