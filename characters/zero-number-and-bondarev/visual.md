# 零号 & 邦达列夫 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`冰海白` / `铁灰` / `暗金` / `煤黑`
* **核心意象符号**：铁丝面罩与白麻拘束衣（零号）、铁灰背头与马卡洛夫手枪（邦达列夫）、极地红色破冰巨轮、天鹅之死燃烧港与 60 米苍青黑蛇
* **身高比例与演员选角锚点**：**零号**选用身高约 `156cm`、瘦削清秀的东亚少年演员（腕部有细密针痕勒印），受压制时如木偶，觉醒时熔金王权瞳光凛冽慑人；**邦达列夫**选用身高约 `183cm`、肌理分明且铁灰短发梳得一丝不苟的 30 岁俄罗斯男演员，无论穿短袖滑雪还是身披军大衣持枪都透着礼貌而冷酷的猎食者优雅。
* **英文短视觉锁（`short_anchor_en`）**：`1991 Black Swan Port duo: Zero Number (real-life slight 156cm East Asian teenage boy in torn white hemp straitjacket and wire-mesh mask with black hair over broad forehead, blazing golden king pupils, bone wings & 60m pale-cyan Black Serpent summons) alongside Bondarev (real-life handsome muscular 183cm Russian KGB Major around 30yo with neatly combed iron-grey hair, either skiing in sleeveless T-shirt & military shorts at -10°C or wearing a crisp grey Soviet officer greatcoat with Makarov pistol)`
* **视觉红线**：严禁将零号画成魁梧金发欧美反派；严禁邦达列夫在风雪中头发蓬乱；严禁“黑蛇”呈现低幼夸张怪兽感；严禁任何现代电子设备或非真人胶片实拍渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 1991 冰海往事双人历史实拍对照剧照（建议比例 `--ar 16:9`）

* **画面锚点**：1991 年西伯利亚极夜风雪与燃烧的黑天鹅港残骸前，左侧约 156cm 的清瘦黑发东亚少年零号撕开白麻拘束衣与铁丝面罩，眼燃熔金、白骨巨翼破背欲出，背后极地冰海涌出 60 米苍青古龙“黑蛇”；右侧 183cm 铁灰背头克格勃少校邦达列夫身穿笔挺深灰军大衣，在零下寒风中冷峻微笑手持马卡洛夫手枪立于冻结的低温储藏罐旁。

```text
Prestige historical dark-fantasy live-action film dual character still set in 1991 Arctic Russia, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens inside the burning snow-swept ruins of Black Swan Port. On the left, Zero Number—a slight, pale 156cm East Asian teenage boy tearing free from a strapped white hemp straitjacket and wire-mesh mask, dark hair over his broad forehead and blazing molten-gold king pupils igniting as frost-white bone wings begin unfurling behind him toward a rising 60-meter pale-cyan Black Serpent in dark Arctic waves. On the right, Bondarev—a handsome muscular 183cm Russian KGB Major around 30 years old with neatly combed iron-grey hair, wearing a crisp charcoal-grey Soviet-era wool officer greatcoat with vintage red star medal, holding a steel Makarov pistol beside a frosted cryo-capsule with a calm, coldly polite smile. Swirling real snowflakes, burning timber embers, cold steel blue twilight against golden firelight, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### B. 双人造型对照与四态核心微表情连戏表（建议比例 `--ar 16:9`）

* **画面锚点**：左半幅呈现零号（白麻拘束衣铁丝面罩 vs 黑风衣）与邦达列夫（零下十度背心短裤滑雪 vs 深灰军大衣）造型对比；右半幅四格情绪特写：零号小海豹狡黠笑、零号熔金神威瞳、邦达列夫隧道比 V 优雅笑、邦达列夫举枪冷血背刺。

```text
Live-action film production dual character costume comparison and expression reference sheet for Zero Number and Bondarev in 1991 Black Swan Port, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a matte slate-grey studio backdrop. Left half shows full-body standing comparisons: the slight 156cm East Asian boy Zero Number in strapped white hemp straitjacket with wire-mesh mask beside the 183cm muscular Russian KGB Major Bondarev with neatly combed iron-grey hair in charcoal military greatcoat (and secondary reference of his sleeveless white T-shirt and military shorts skiing gear). Right half shows a 2x2 close-up emotional continuity grid: (1) Zero Number peering slyly with bright teeth behind wire mesh like a pleading seal, (2) Zero Number with blazing molten-gold king pupils and merciless sovereign glare, (3) Bondarev flashing a polite Moscow salon smile making a casual V-sign, (4) Bondarev keeping an icy courteous smile while aiming a Makarov pistol. Crisp cold studio lighting, natural skin pores, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：1991 圣诞夜·黑蛇复苏与悬浮弹幕（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ·上》极夜终局实拍史诗长镜。1991 年圣诞午夜黑天鹅港升起百米真空炸弹橘红蘑菇云，破冰原尽头撕裂拘束衣展开惨白骨翼的零号仰望苍穹，四周空气重力悬停整圈 12.7mm 黄铜重机枪弹击落呼啸俯冲的双垂尾截击机，60 米独眼苍青古龙“黑蛇”撕裂百米海冰腾空咆哮。

```text
Live-action apocalyptic dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on the frozen Arctic sea at midnight 1991. Beyond a towering vacuum-bomb mushroom cloud rising in burning orange sparks over ruined Black Swan Port, the slight East Asian boy Zero Number stands on shattered sea ice with torn white hemp straitjacket, glowing golden king pupils, and massive white bone wings unfurled, levitating a halo of heavy 12.7mm brass machine-gun cartridges in midair to shoot down diving supersonic twin-tail fighter jets while a colossal 60-meter scarred pale-cyan Black Serpent dragon bursts upward through exploding ice floes behind him. Real practical snow blast, aviation explosions, freezing sea spray, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成实拍定妆剧照、造型对照表、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 1991 黑天鹅港零号与邦达列夫双人历史实拍对照剧照
* `images/turnaround.png`（`16:9`）— 零号与邦达列夫双人造型对照与四态核心微表情参考表
* `images/expression-sheet.png`（`16:9`）— 双人核心微表情高清特写对照参考表
* `images/storyboard-01.png`（`21:9`）— 1991 圣诞夜零号悬浮子弹击落战机与 60 米黑蛇破冰苏醒宽银幕分镜
