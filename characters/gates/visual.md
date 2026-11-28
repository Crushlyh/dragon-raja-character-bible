# Gates（“钥匙”） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`奶白` / `淡金` / `幽蓝`
* **核心意象符号**：黑白奶牛毛绒连身婴儿服、硅胶奶嘴、淡金黄金瞳、手指止血白绷带、水下青铜城门扉与两千吨人字钢闸
* **身高比例与演员选角锚点**：实拍约 **1 岁以内（几个月大）**真实人类婴儿（仅干棚安全戏份出镜；高危水下/特效镜头严格采用 **1:1 高仿真硅胶机械替身娃偶与数字合成**），身高约 **68–75cm**，头顶柔软稀疏胎毛，脸颊与四肢胖嘟嘟。日常叼着奶嘴无辜呆萌，但一旦面对青铜遗迹，奶嘴掉落、小身板挺直如神父，原本乌黑清澈的双眸瞬间燃起神秘庄严的**淡金色黄金瞳**。
* **英文短视觉锁（`short_anchor_en`）**：`Gates (real-life ~1-year-old baby toddler with wispy soft black baby hair and chubby cheeks, wearing a plush black-and-white cow-print infant onesie and silicone pacifier, dark eyes flaring luminous pale-gold dragon pupils with uncanny priest-like solemnity)`
* **视觉红线与实拍安全合规**：严禁画成 3 岁以上儿童或 Q 版动漫卡通婴儿；必须保留黑白奶牛毛绒连身衣、硅胶奶嘴与真实婴儿肉感细节；**制片安全红线**：水下 120 米潜水囊、划破手指渗血与暴风雨巨闸镜头严禁真人婴幼儿实拍，必须使用仿真硅胶替身偶配合无毒可食用血浆及实景/绿幕合成，绝不出现动漫、插画或 3D 游戏渲染感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：幽暗科考船钢制舱室暖黄与冷青交织的灯光下，真实 35mm 电影中近景特写：身穿黑白奶牛毛绒连身婴儿服的 1 岁左右小男婴坐在钢制海图桌或成年潜水员戴手套的手掌旁，头顶柔软稀疏胎毛，嘴边一枚刚掉落的白色硅胶奶嘴，幼小稚嫩的脸庞却摆出神父般绝无仅有的冷漠肃穆神情，双眸泛起幽微神圣的**淡金色黄金瞳**，指尖或身侧映着古老青铜舱门的微光。

```text
Prestige dark-fantasy live-action drama still, cinematic medium close-up portrait, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A real-life ~1-year-old East Asian baby toddler portraying Gates, with wispy soft black baby hair and chubby rosy cheeks, sitting upright with impossibly solemn priest-like poise inside a dimly lit metallic research vessel cabin. Dressed in a soft plush black-and-white cow-print cotton infant onesie with a white silicone pacifier resting on the steel chart table beside his tiny feet. His dark infant eyes flare with luminous pale-gold dragon pupils (subtle practical optical eye-light VFX) gazing calmly toward an ancient wet bronze vault hatch rimmed with faint warm amber reflection. Authentic plush cotton fleece texture, realistic baby skin translucency, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与安全替身定妆三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：实拍婴儿定妆三视图（安全影棚暖光下展示黑白奶牛毛绒连身衣、奶嘴与小号透明潜水腹囊服化道结构）与四联核心情绪特写（1. 叼奶嘴无辜四顾；2. 奶嘴掉落、淡金黄金瞳燃起的神父肃穆态；3. 盯着裹白绷带小手指委屈嚎啕大哭；4. 声呐屏前急切惊恐啼哭）。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral warm-grey studio cyclorama (utilizing safe dry studio portrait photography and 1:1 silicone toddler stand-in reference for stunt gear). Same ~1-year-old baby boy with wispy soft black hair wearing a plush black-and-white cow-print onesie and white silicone pacifier. Left half shows front, side profile, and back costume turnaround plus the miniature slate-grey pressurized diving suit inside a clear acrylic chest pouch; right half shows a 2x2 close-up expression grid: 1) wide innocent dark eyes sucking peacefully on pacifier, 2) pacifier dropped with impossibly solemn priest-like gaze and luminous pale-gold dragon pupils, 3) squinting tightly in a thunderous aggrieved wail while looking at a tiny bandaged finger, 4) tearful urgent panic gazing down at green sonar glow. Realistic plush cotton, natural infant skin, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影分镜：摩尼亚赫号声呐屏前“钥匙”指路（建议比例 `--ar 16:9`）

* **镜头设计**：暴风雨夜摩尼亚赫号狭小驾驶舱，绿色声呐屏幕映出青铜古城迷宫变化线；穿奶牛连身服的小婴儿被抱上钢桌，淡金色瞳孔倒映着幽绿声呐光影，用肉嘟嘟的小手指在玻璃屏幕上精准划出笔直向下的红色逃生路径，令周围满身雨水的执行部专员屏息凝神。

```text
Live-action dark-fantasy thriller film still, shot on ARRI Alexa 65 with 50mm Cooke cinema prime lens inside the cramped rain-lashed sonar bridge of the research vessel Moniah at night. Seated calmly on a brushed-steel chart table in front of a glowing green submarine sonar monitor, a real-life ~1-year-old baby boy in a plush black-and-white cow-print onesie extends one chubby finger onto the glass screen, pale-gold dragon pupils reflecting complex glowing red-and-green ancient bronze labyrinth lines across the sonar display. Around him in dark wet tactical rain gear, rugged European and Chinese divers watch in hushed breathless awe as heavy storm rain hammers the porthole glass. Authentic glowing CRT/LCD console spill, wet waterproof fabrics, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：水下百二米空气球·神父点眉开青铜门（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》长江水下 120 米漆黑江底，“言灵·无尘之地”撑开一片水壁清晰翻涌的空气球。成人潜水员戴着厚重潜水手套的手掌心上，超小号婴儿（使用 1:1 仿真替身娃偶实景/水下特效合成拍摄）腰背挺直如神父、淡金黄金瞳亮起，伸出缠着止血绷带的胖小手指轻轻点上巨型青铜门扉浮雕人脸的眉心。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens 120 meters beneath the dark muddy Yangtze River inside a clear shimmering spherical air pocket pushed back against swirling murky water walls (practical water-wall refraction and safe 1:1 silicone infant stand-in compositing VFX). Standing upright with eerie priest-like stillness upon the rugged gloved palm of an adult diver in a wet heavy tactical diving suit, the tiny ~1-year-old toddler in a plush cow-print onesie (or miniature open-collar slate dive pouch) lifts one chubby finger stained with a single bead of crimson blood to touch the brow of a towering corroded green-bronze carved human face set into a colossal submerged vault door. Pale-gold dragon eyes glow eerily against cold underwater dive-lamp beams and ancient bronze patina reflections. Hollywood practical lighting and optical refraction, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 奶牛毛绒连身衣+神父般淡金黄金瞳定妆剧照
* `images/turnaround.png`（`16:9`）— 奶牛婴儿服与透明潜水囊服化道三视图参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪与哭泣/黄金瞳特写表情表
* `images/storyboard-01.png`（`16:9`）— 摩尼亚赫号声呐屏前指路逃生分镜
* `images/storyboard-02.png`（`21:9`）— 长江水下120米空气球点眉开青铜门宽银幕分镜
