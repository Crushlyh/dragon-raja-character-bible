# 酒德麻衣 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`漆黑` / `绯红` / `银灰` / `紫电炽金`
* **核心意象符号**：高马尾与两尺长漆黑发鬓、雕花银蝶发箍、桃花笑靥与清透自然妆、紧身黑忍者战衣、加长弹匣双枪与神代双灵剑
* **身高比例与演员选角锚点**：选角锁定身高约 `176cm`（穿高跟鞋可达 `184–189cm`）、具健美修长双腿与东亚顶尖敏捷体态的 24 岁日本女性武打女演员；尖俏下颌、冷艳狡黠眼波配浓艳清透自然妆与修长美腿，头顶束高马尾并在脸侧蓄留垂落胸前的两尺长直黑发鬓，发梢扣有精致雕花银蝶发卡。
* **英文短视觉锁（`short_anchor_en`）**：`Sakadoku Mai (real-life breathtaking glamorous 176cm 24yo Japanese supermodel actress, fraternal twin sister of Sakadoku Aki yet noticeably more dazzling, jet-black hair in a high ponytail with two slender long temple sidelocks tipped with tiny carved silver butterfly hairpins, radiant blooming peach-blossom smile, clean natural refined eye makeup with zero red eyeshadow, hourglass supermodel curves and remarkably long legs in sleek matte-black tailored tactical outfit)`
* **视觉红线**：严禁遗漏两尺长黑鬓与银蝶发箍；严禁淡妆削弱桃花笑靥与清透自然妆；严禁将“言灵·冥照”画成鬼魂透明感（应为真实空气光学折射波纹）；严禁任何非真人胶片实拍渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：欧洲哥特石厅阴影边缘的冷冽光影中，身高 176cm 的冷艳日本女忍者侧身站立，高马尾与两尺长黑鬓末端银蝶发箍垂落胸前，清透自然妆与修长美腿衬托锐利挑衅眸光；身着极致贴合线条的哑光黑战术忍者服，大腿枪套配加长弹匣战术手枪，手中紧握冷冽双直刃短刀。

```text
Prestige Japanese action-glamour live-action cinema still, cinematic three-quarter fashion portrait from mid-calf up shot from a flattering slightly low angle, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens inside a sleek softly backlit modern Tokyo dark stone-and-glass night gallery. An extraordinarily gorgeous, breathtakingly radiant 24-year-old 176cm Japanese top supermodel actress portraying Sakadoku Mai (sharing subtle natural sisterly features with fraternal twin Sakadoku Aki, yet unmistakably more dazzling, alluring, and glamorous): luminous smooth porcelain skin, clean refined editorial natural eye makeup with crisp fine black eyeliner and ZERO red eyeshadow, fresh petal-pink lips, and an enchanting radiant peach-blossom smile blooming warmly across her face. Glossy jet-black hair tied in a high ponytail with two long slender temple strands draping past her collarbones, each tipped with one tiny sterling-silver butterfly pin. Showcasing stunning hourglass supermodel curves and remarkably long toned legs in a bespoke sleek matte-black tailored zip jacket, ultra-fitted dark tactical trousers, and sleek black heeled boots, one hand poised effortlessly on her curvy hip with a matte-black ninja katana hilt angled cleanly behind her waist. Warm subtle amber and cool slate architectural lighting, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位实拍日本女演员的忍者战术服三视图及四格核心连戏微表情参考（日常女王坏笑、奥丁厅拼刀冷艳战意、湮没之井烈焰黄金瞳、英灵殿凝望妹妹遗像的刹那失神叹息）。

```text
Live-action film production character turnaround and expression reference sheet for the same glamorous athletic 176cm Japanese actress in her matte-black tactical kunoichi bodysuit with high ponytail, two-foot-long temple sidelocks, silver butterfly hairpins, and crimson eyeshadow, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral matte charcoal studio backdrop. Left half displays full-body front, side profile, and back turnaround views showcasing her tall proportions, thigh holsters, and dual straight sword sheaths. Right half displays a 2x2 close-up emotional continuity grid: (1) lazy arrogant femme-fatale smirk, (2) intense blade-clash mocking grin with sparks reflecting in her eyes, (3) blazing molten golden dragon pupils during blood empowerment, (4) quiet sorrowful sigh looking toward a memorial portrait with softened unguarded eyes. Crisp studio rim lighting, real skin pores, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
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

* `images/portrait-main.png`（`2:3`）— 黑色忍者战术服+银蝶长鬓双刀实拍定妆剧照
* `images/turnaround.png`（`16:9`）— 真人演员三视图与四态核心微表情连戏参考表
* `images/expression-sheet.png`（`16:9`）— 核心微表情高清特写对照参考表
* `images/storyboard-01.png`（`21:9`）— 漆黑奥丁厅刀光迸火枪抵额心宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 湮没之井黄金瞳双灵剑轰碎死神巨镰宽银幕分镜
