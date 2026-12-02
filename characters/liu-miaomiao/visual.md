# 柳淼淼 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`象牙白纱 (#F4EFE6)` / `钢琴黑漆 (#16171A)` / `细雨银灰 (#8D98A4)`
* **核心意象符号**：三角钢琴黑白琴键与玉色蝴蝶般翻飞的纤白十指、暴雨下撑开的巨大黑伞、黑夜里亮着双圆灯的豪华黑色轿车、高楼夜景玻璃酒吧
* **身高比例与选角锚点**：约 `165 cm`、17–22 岁清秀恬静的中国年轻女性演员，标准东方大家闺秀端庄清丽五官，柔顺乌黑长直发、白皙肤质与极富雕塑美感的修长弹琴双手
* **英文短视觉锁（Short Anchor）**：`Liu Miaomiao (real-life graceful 18yo Chinese young woman pianist, 165cm slender build, fair porcelain skin, sleek long straight black hair, gentle classic East Asian features, exceptionally slender graceful piano-playing hands, wearing an understated ivory knee-length silk dress)`
* **视觉红线（DON'T）**：严禁二次元、动漫、夸张网红脸或浓艳风尘妆容；保持真实中国都市青春文艺片质感，并注意区分黑发混血美艳的苏晓樯（柳淼淼气质更恬静温婉）。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：ARRI Alexa Mini LF + 85mm f/1.4 Cooke 电影人像镜头，暮色礼堂或高雅练琴室柔光实拍，18 岁清丽中国女生着象牙白轻丝连衣裙坐于光洁黑漆大三角钢琴前，双手轻落黑白琴键，侧眸微露羞怯温婉神情。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, a real-life graceful 18-year-old Chinese young woman pianist, 165cm slender build, fair porcelain skin, long straight jet-black hair tucked softly behind one ear, delicate refined East Asian features with quiet gentle eyes, wearing an understated tailored ivory silk midi dress, seated beside a glossy black grand piano with her exceptionally slender graceful fingers resting lightly on the ivory keys, soft warm afternoon window rays drifting through subtle dust motes in a moody rehearsal hall, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款清秀女生五官与乌黑长发、象牙白裙装气质，横向排布 6 格核心情绪特写（温婉端庄浅笑、雨夜怯声搭讪的羞涩、面试十分钟落榜红眼强撑礼貌、聚会突见旧爱瞬间的定格心慌、医院外焦急求助、高楼酒吧微醺潇洒笑意）与正/侧/背定妆三视图。

```text
Live-action film costume turnaround and 2x3 expression contact sheet of the exact same 18-year-old Chinese young woman actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral studio backdrop, showing full front/side/back tailoring of the understated ivory dress and slender silhouette alongside six emotional close-ups: poised gentle smile, shy whispered crush hesitation, red-eyed polite disappointment, frozen startled encounter, urgent anxious rescue plea, and relaxed tipsy piano euphoria, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》仕兰暴雨夜校门外实拍宽银幕镜头（兼顾《龙族Ⅳ》玉蝶弹琴意境备用），暴雨倾盆下黑色大伞笼罩着穿象牙白裙的柳淼淼，身后停着亮起双圆形环状光晕车灯的纯黑豪华轿车（无商标），她从伞下微微探身、声音如蚊般怯生生看向不远处淋雨伫立的冷峻黑衣少年。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, torrential rainy evening outside a Chinese high school gate reflecting warm amber streetlights and cool cobalt rain puddles; under a large matte black umbrella held by a chauffeur, the delicate 18-year-old Chinese girl in an ivory dress gazes hesitantly with shy hopeful eyes toward a solitary silhouette waiting in the downpour, while behind her a glossy black luxury German sedan idles in the mist with glowing twin circular halo headlights (no logos or badges), wet asphalt sheen, atmospheric falling rain streaks, romantic urban melancholy, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 真人主定妆剧照（2:3）
* `images/turnaround.png` — 真人角色三视图设定参考（16:9）
* `images/expression-sheet.png` — 核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 核心高光电影宽银幕分镜（21:9）
