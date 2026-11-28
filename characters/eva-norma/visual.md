# EVA / 诺玛 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 唯美科幻电影剧照，严禁恐怖阴森感）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`荧光蓝` / `深海蓝` / `珍珠白`
* **核心意象符号**：星尘光柱、明净如霜雪的温柔微笑、后掠漂浮长黑发、珠光白丝裙、磁悬浮小丑傀儡 Adams
* **身高比例与演员选角锚点**：**165cm** 纤细秀丽的 18 岁东亚/欧亚青年女演员全息光学成像，容貌清丽温柔、带有圣洁诗意感，及踝乌黑直发向后优雅轻飘不遮面庞，赤足着半透明珠光白丝绸长裙；身旁伴随膝高（约 45cm）拉丝银钢球磁悬浮小丑傀儡 Adams。
* **英文短视觉锁（`short_anchor_en`）**：`Norma / EVA (translucent live-action 3D holographic 18yo delicate girl with warm serene frost-bright smile, ankle-length backward-floating black hair and sheer pearlescent white silk gown in a luminous sapphire-blue light column, accompanied by knee-high levitating silver-sphere automaton Adams)`
* **视觉红线**：**绝对禁止恐怖片、女鬼或阴森惊悚氛围**（黑发不得遮脸，眼神必须清澈温柔）；所有分镜与设定图严格锁定 35mm 真人电影光学全息质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照：地下四十米·星尘之泪（建议比例 `--ar 16:9`）

* **画面锚点**：深邃优雅的深海蓝地下机房中，柔和的宝石蓝、祖母绿与暖琥珀光纤光点如星海虚化；一道梦幻般的宝蓝青光柱伴随闪烁荧光星尘自上方垂落。光柱中微侧身赤足站立的 18 岁全息少女 EVA 容貌明艳清丽、面庞被柔和光晕温柔照亮、眼角噙着一抹微小晶蓝泪光并带着温柔释然如霜雪般明净的微笑；及踝乌黑长发向后优雅轻飘、完全不遮面颊，半透明珠光白丝绸长裙泛着细碎蓝银微光；脚边磁悬浮拉丝钢球小丑傀儡 Adams 露着逗趣笑脸端着闪亮银币托盘逗她开心。

```text
Prestige Chinese live-action sci-fi drama film still, cinematic medium-wide anamorphic shot from knees up, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens, poetic luminous sci-fi aesthetics inspired by Blade Runner 2049. Inside a sleek deep-navy subterranean high-tech server room lined with softly glowing sapphire, emerald, and warm-amber server rack light bokeh. A soft vertical optical beam of pale sapphire-cyan projection light descends from above, filled with subtle drifting luminous dust motes. Standing inside the soft blue optical projection beam in a graceful three-quarter turn is a real-life 20-year-old tall slender Chinese lead actress (normal 170cm adult human proportions, photorealistic real human face and skin texture) portraying the AI hologram EVA, her translucent optical projection subtly glowing at the edges of her silhouette while preserving natural harmonious East Asian facial proportions, clear expressive eyes with a tiny subtle crystal-blue tear catchlight, and a tender, serene, frost-bright half-smile. Her silky straight jet-black long hair sweeps gently backward in a soft breeze cleanly away from her face, wearing a flowing translucent pearlescent white silk slip dress. Beside her at knee height hovers a real brushed-aluminum mechanical spherical automaton gadget with small articulated metal arms holding a metallic tray of silver coins. Flattering soft cinema key light on her face, realistic dark metal reflections, creamy shallow depth of field, subtle organic 35mm film grain, not child, not doll, not 3D CGI render, not Pixar, not horror, not ghost, not anime, not illustration, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 18 岁真人演员光学全息投影的三视图与四联神态参考，严格锁定温柔清丽的面庞、向后飘浮的黑发与珠光白丝裙（以及《龙族Ⅱ》墨绿校服差分）。

```text
Prestige live-action sci-fi film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 85mm Cooke cinema prime lens against a sleek deep-navy studio backdrop illuminated by soft sapphire holographic light. Same delicate 18-year-old live-action actress portrayed as a luminous translucent 3D optical hologram with silky ankle-length black hair floating gently backward away from her face, barefoot in a sheer pearlescent white silk gown. Left half shows full-body front, side profile, and back turnaround inside a gentle glowing cyan light column; right half shows a 2x2 close-up expression grid: 1) serene calm concierge AI smile, 2) warm tender bittersweet frost-bright smile, 3) gentle crystalline sapphire tear catchlight, 4) focused solemn war-protocol gaze with faint cyan data reflections in clear irises. Luminous skin texture, authentic optical refraction, poetic lighting, subtle organic 35mm film grain, not horror, not ghost, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：地下四十米·荧光之泪（建议比例 `--ar 21:9`）

* **镜头设计**：拉远宽银幕构图，凸显地下六层服务器峡谷的宏伟深邃与宝石蓝光柱中 EVA 带着温柔浅笑遥望故人背影远去的诗意惆怅，脚边 Adams 静静伴随。

```text
Live-action dark-fantasy sci-fi blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a cavernous high-tech subterranean server vault 40 meters underground. Towering monoliths of sleek dark server racks glow softly with sapphire, emerald, and faint warm-amber fiber-optic bokeh receding into depth. Centered in a solitary radiant vertical shaft of sapphire-blue holographic light filled with drifting luminous stardust snow, a barefoot translucent 18-year-old girl in a pearlescent white silk gown with silky black hair floating gracefully behind her extends a gentle glowing hand toward a receding dark male silhouette in the lit exit corridor, wearing a tender bittersweet smile as a single luminous azure tear falls from her cheek beside her small levitating silver-sphere automaton Adams. Poetic luminous cinema lighting, rich practical floor reflections, subtle organic 35mm film grain, not horror, not ghost, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：战争人格觉醒·天基网络接管（龙族Ⅲ/Ⅳ）（建议比例 `--ar 21:9`）

* **镜头设计**：地下超算大厅全面唤醒 14 万倍战争人格，全息星图与东京、罗马全球卫星轨道光学网格环绕悬浮，EVA 赤足凌空、清丽面庞冷冽如霜雪却依旧自带宝石蓝圣洁微光。

```text
Live-action sci-fi blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside the colossal dark-navy subterranean supercomputer chamber. The translucent barefoot 18-year-old holographic young woman EVA, wearing a glowing pearlescent white silk gown with waist-length silky black hair floating gracefully backward, stands suspended inside a vast luminous sapphire holographic globe of Tokyo and Rome orbital satellite grids and tactical flight trajectories. Her serene luminous face is solemn and frost-clear with tiny glowing cyan script reflected in her clear eyes as she orchestrates global satellite links with a poised gentle gesture, surrounded by hovering brushed-silver steel spheres of Adams and shimmering fiber-optic bokeh. Hollywood practical optical VFX and anamorphic lens flare, subtle organic 35mm film grain, not horror, not ghost, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 地下机房光柱赤足全息少女与小丑傀儡定妆剧照
* `images/turnaround.png`（`16:9`）— 全息光学投影三视图定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联神态与泪光表情参考表
* `images/storyboard-01.png`（`21:9`）— 遥望故人背影远去的莹蓝之泪宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅲ/Ⅳ》战争人格觉醒天基网络接管宽银幕分镜
