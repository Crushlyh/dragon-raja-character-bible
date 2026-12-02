# 酒德麻衣 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`漆黑` / `玫瑰红` / `暗银` / `紫电炽金`
* **核心意象符号**：利落高马尾与锁骨轻弧碎发、高马尾暗银雕花小蝴蝶发扣、高定猫眼黑线配丝绒玫瑰红唇、极细沙漏腰臀比、修长逆天美腿与细高跟短靴、神代双灵剑
* **身高比例与演员选角锚点**：独立选角锁定身高 `176cm`（穿细高跟可达 `184–189cm`）、拥有九头身黄金头身比、巴掌小 V 脸、尖削精致下颌、立体高颧骨与顶级超模沙漏身材曲线的 24 岁日本冷艳超模系一线女演员；摒弃违和的大块红眼影与僵硬直垂双鬓，改用**上扬猫眼细黑眼线 + 高级丝绒玫瑰红唇**与**高马尾配轻盈锁骨长碎发 + 单枚暗银蝴蝶发扣**，神态呈现**眼波流转、唇角微翘的魅惑桃花含笑**。
* **英文短视觉锁（`short_anchor_en`）**：`Sakadoku Mai (real-life breathtaking 24yo 176cm Japanese supermodel actress, sculpted delicate small V-shaped jawline, high cheekbones, glossy jet-black high ponytail with face-framing collarbone wisps and one delicate silver butterfly hair clip, sharp winged black cat-eyeliner with zero red eyeshadow, velvet rose-crimson lips, sultry captivating peach-blossom half-smile, dramatic hourglass waist-hip curves and remarkably long legs in form-fitting matte-black leather-paneled tactical suit and stiletto ankle boots)`
* **视觉红线**：严禁圆润宽脸（大饼脸）、咧嘴露齿大笑或宽松外套遮盖腰臀曲线；严禁红色或粉色眼影；严禁多余杂乱发夹；严禁将“言灵·冥照”画成鬼魂透明感（应为真实空气光学折射波纹）；严禁任何非真人胶片实拍渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：暗调奢华东京夜间玻璃黑大理石长廊中，低机位膝下全景实拍身高 176cm、九头身巴掌小 V 脸冷艳日本超模女演员：高马尾配修饰颧骨至锁骨的轻弧长碎发（束口仅 1 枚精致暗银雕花小蝴蝶发饰），猫眼细黑眼线零红眼影配高级丝绒玫瑰红唇，眼神魅惑带自信微扬桃花含笑；身着极其贴合剪裁的哑光黑软羊皮拼接紧身战术战衣、超修身黑皮质战术紧身长裤与黑色尖头细高跟短靴，微侧猫步挺腰展露极细蚂蚁腰与逆天修长美腿，一手优雅轻搭细腰，腰后低调隐现一柄素黑短刀刀柄。

```text
Prestige international action-glamour cinema film still, dramatic low-angle three-quarter fashion portrait from below knees up, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens inside a dark luxury Tokyo black-marble and glass night corridor. A breathtakingly glamorous, dangerously alluring 24-year-old 176cm Japanese top supermodel actress portraying Sakadoku Mai with nine-head fashion proportions: sculpted tiny oval V-shaped face, refined narrow pointed chin, defined high cheekbones, slender swan neck, smooth luminous porcelain skin, sharp refined winged black cat-eyeliner with zero red or pink eyeshadow, rich velvet rose-crimson lips, and a captivating, confident, eye-smiling peach-blossom half-smile (lips gently parted, never a wide grin). Glossy jet-black hair pulled up in a sleek high ponytail accented at the tie by a single delicate carved dark-silver butterfly hair clip, with light airy face-framing dark strands curving gracefully to her collarbones. Dressed in an ultra-sleek bespoke form-fitting matte-black tactical suit crafted from sculpted soft leather panels and structured dark technical fabric cinching a tiny hourglass waist, paired with skin-tight matte-black tactical trousers and sharp black stiletto heeled ankle boots that showcase dramatically long toned supermodel legs. Standing in a poised runway three-quarter stance with weight shifted onto one leg, one slender hand resting effortlessly on her cinched hip while a clean matte-black straight katana hilt angles subtly behind her waist. Cool slate architectural light and warm rim highlight tracing her silhouette, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位巴掌小 V 脸 176cm 冷艳超模日本女演员的贴身黑皮质拼接战术战衣三视图与四格微表情参考（魅惑桃花含笑、奥丁厅拼刀冷艳战意、湮没之井烈焰黄金瞳、英灵殿凝望妹妹遗像的刹那失神叹息）。

```text
Live-action film production character turnaround and expression reference sheet for the same glamorous small-V-face 176cm Japanese supermodel actress in her form-fitting matte-black leather-paneled tactical suit with high ponytail, light collarbone wisps, single silver butterfly hair clip, sharp black cat-eyeliner (zero red eyeshadow), and rose-crimson lips, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral matte charcoal studio backdrop. Left half displays full-body front, side profile, and back turnaround views showcasing her hourglass curves, long supermodel legs, stiletto ankle boots, and katana sheath. Right half displays a 2x2 close-up emotional continuity grid: (1) lazy captivating peach-blossom half-smile, (2) intense blade-clash mocking grin with sparks reflecting in her eyes, (3) blazing molten golden dragon pupils during blood empowerment, (4) quiet sorrowful sigh looking toward a memorial portrait with softened unguarded eyes. Crisp studio rim lighting, real skin pores, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：黑暗奥丁厅·刃旋岚与冰冷枪口（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》极暗高反差实拍定格。漆黑奥丁厅中央，无形蛛丝上的银蝶发箍微弱闪光；黑色猎刀与忍者直刀猛烈撞击迸出橘红真实火星，照亮她近在咫尺的尖俏冷艳面孔与清透自然妆与修长美腿，左手已将黑色手枪枪口冰冷抵在金发青年的额心。

```text
Live-action dark-fantasy action blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens in a pitch-black gothic cathedral hall. Ultra-high-contrast freeze-frame: a shower of bright practical orange steel sparks erupts where a matte-black hunting knife clashes against a straight Japanese tactical blade, illuminating the sharp smirking face, crimson eyeshadow, and flying two-foot black sidelocks of the tall Japanese kunoichi leaning inches away from a handsome blonde aristocratic young man. While her right hand locks his blade, her left hand presses the cold steel muzzle of an unbranded extended-barrel black pistol flush against his forehead. Eight carved silver butterfly hairpins glint faintly in the surrounding pitch darkness suspended on nearly invisible fine wires, subtle optical air-refraction distortion nearby. Hollywood practical pyrotechnics and neo-noir cinematography, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷高光电影分镜：湮没之井·黄金瞳双剑战龙王（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》水银冰窖神战实拍。注满一千二百吨液态水银的炼金密室中，两尺黑鬓狂舞、双瞳燃起烈焰黄金瞳的酒德麻衣踏水银跃起，双手挥舞熔金赤焰“天羽羽斩”与绽放真实紫电电弧的“布都御魂”，正面斩碎十米猩红死神巨镰。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a vast flooded subterranean chamber filled with 1,200 tons of shimmering liquid mercury. The tall Japanese kunoichi actress in her black tactical suit with flying two-foot-long sidelocks, silver butterfly hairpins, and blazing molten-gold dragon pupils leaps through splashed droplets of silver mercury, dual-wielding two radiant Japanese spirit swords—her left hand slashing a curved crimson-gold blazing blade (Ame-no-Habakiri) and her right hand sweeping a long straight blade (Futsunomitama) emitting crackling high-voltage violet lightning arcs—shattering a colossal ten-meter crimson bone scythe midair. Dramatic mercury reflections, practical sparks and electric plasma glow, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成实拍定妆剧照、三视图、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 超模巴掌小 V 脸 + 高定黑皮质拼接战术战衣与修长美腿实拍定妆剧照
* `images/turnaround.png`（`16:9`）— 真人演员三视图与四态核心微表情连戏参考表
* `images/expression-sheet.png`（`16:9`）— 核心微表情高清特写对照参考表
* `images/storyboard-01.png`（`21:9`）— 漆黑奥丁厅刀光迸火枪抵额心宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 湮没之井黄金瞳双灵剑轰碎死神巨镰宽银幕分镜
