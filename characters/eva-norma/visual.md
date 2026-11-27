# EVA / 诺玛 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级科幻电影实拍质感（ARRI Alexa 65 ×《银翼杀手 2049》写实摄影美学）

## 一、视觉色板与锚点

* **视觉主色调**：`荧光蓝` / `幽黑` / `银白`
* **核心意象符号**：白纱赤足全息虚影、荧光尘埃雪、磁悬浮小丑傀儡亚当斯、莹蓝虚幻泪滴
* **角色一致性锚点**：地下机房实景幽蓝光学光柱 + 真人全息白纱赤足及踝黑长发少女 + 荧光尘雪 + 膝高磁悬浮钢球小丑傀儡 Adams

## 二、AI 绘图提示词

### A. 角色立绘与核心分镜：地下四十米·荧光之泪（建议比例 `--ar 16:9`）

* **画面锚点**：地下四十米实景暗黑混凝土与钢架服务器机房，红绿指示灯微弱闪烁；一道淡青蓝色光学投影光柱从高空垂落，光柱中发光微尘如飘雪。光柱中央站着一具 3D 半透明真人全息少女虚影（18 岁清秀纤细，及踝乌黑长发发梢失重轻飘，半透明白丝绸睡衣长裙，赤足踩在冰冷金属地板上，脸颊滑落一滴微光淡蓝泪水）；脚边立着膝高的磁悬浮拉丝钢球与金属短棍拼成的小丑人形傀儡 Adams，托盘里散落真实银币。

```text
Live-action sci-fi movie production still, wide anamorphic cinematic photograph shot on ARRI Alexa 65 and 35mm lens, Denis Villeneuve Blade Runner 2049 cinematography. Forty meters underground inside an immense dark concrete and blackened-steel server vault lined with towering monolithic server racks covered in tiny real blinking red and green indicator LEDs. A single vertical optical beam of pale cyan-blue holographic projection light shines down from the high dark ceiling, illuminated with drifting tiny glowing dust motes like falling snow. Standing barefoot in the center of the light shaft is a translucent live-action 3D volumetric hologram of a real delicate 18-year-old slender girl with realistic human features, serene sorrowful gaze, and a single faint glowing pale-blue tear tracing her cheek; her ultra-long real black hair hangs all the way down to her ankles with weightless floating ends, wearing a translucent sheer white silk slip nightgown. On the dark cold metal-and-concrete floor beside her bare feet stands a knee-high real mechanical automaton made of magnetically levitating brushed steel spheres and short metal rods arranged into a quirky smiling clownish little humanoid figure holding a small tray with scattered real silver coins. Practical cinema optical haze, realistic reflections on dark steel flooring, subtle 35mm film grain, authentic big-budget live-action sci-fi film still, not anime, not illustration, not digital painting, not cartoon, no text, no watermark --ar 16:9 --v 6.1
```

### B. 高光电影分镜：地下四十米·荧光之泪（宽银幕视角）（建议比例 `--ar 21:9`）

* **镜头设计**：拉远宽银幕构图，凸显地下六层服务器峡谷的极致孤独与莹蓝光柱中 EVA 遥望故人背影远去的怅然。

```text
Cinematic ultra-wide shot inside a cavernous subterranean gothic-cyberpunk server vault 40 meters underground. Towering monoliths of dark server racks blink with faint red and green LEDs into endless darkness. Centered in a solitary vertical shaft of pale-blue holographic light with drifting glowing dust snow, a barefoot translucent black-haired young woman in a white silk gown reaches a faint glowing hand toward a receding dark silhouette walking into the exit corridor, a single azure holographic tear falling from her cheek. Poetic melancholic sci-fi fantasy cinematography --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：战争人格觉醒·天基网络接管（龙族Ⅲ/Ⅳ）（跨卷高光补充 · `--ar 21:9`）

```text
Epic sci-fi gothic wide shot inside the pitch-black subterranean vault: the translucent barefoot holographic girl EVA with waist-length luminous cyan-blue hair floating weightlessly rises into a massive blazing holographic globe of Tokyo and Rome tactical satellite grids, orchestrating orbital satellites and stealth bombers with solemn sorrowful beauty, Blade Runner meets anime realism, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 地下机房光柱赤足全息少女与小丑傀儡定妆图
* `images/storyboard-01.png`（`21:9`）— 遥望故人背影远去的莹蓝之泪宽银幕分镜
