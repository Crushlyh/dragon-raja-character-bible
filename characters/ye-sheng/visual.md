# 叶胜 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`幽蓝` / `青铜绿` / `暖金`
* **核心意象符号**：纳米战术潜水服、淡金黄金瞳、幽蓝生物电流“蛇”、最后一瓶氧气、“七宗罪”铁匣
* **身高比例与演员选角锚点**：**180 cm**（穿战术靴约 **182 cm**），24 岁中国青年男演员；英挺阳光、宽肩长臂游泳健将身形，生着浓重飞扬的剑眉，笑起来嘴角略撇带一点让人莫名安心的少年坏笑，**全书不戴眼镜**。
* **英文短视觉锁（`short_anchor_en`）**：`24-year-old athletic Chinese male actor Ye Sheng (180cm, sharp flying eyebrows, roguish reassuring half-smile, no glasses), wearing a sleek dark high-tech tactical diving wetsuit with translucent visor helmet and glowing pale-gold pupils.`
* **视觉红线**：严禁佩戴眼镜；严禁笨重复古铜潜水头盔；言灵“蛇”须呈极细微高频水下生物电流折射光丝，严禁廉价霓虹光柱；绝不出现任何二维卡通或CG渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：三峡深潜作业船甲板夜雨或水下气密舱内，24 岁英挺中国男专员身着流线型深色纳米战术潜水服，单臂夹着透明战术潜水头盔（或面罩掀起），浓眉微挑、嘴角扯起略带痞气却令人无比安心的坏笑；水滴沿下颌滑落，眼底深处隐约闪过一缕极淡的淡金色光晕，指尖边缘游走一丝微弱幽蓝生物电流。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A handsome, athletic 24-year-old Chinese male actor portraying Ye Sheng (180cm, broad swimmer shoulders, natural healthy wheat-toned skin, sharp expressive black eyebrows, no glasses), turning three-quarters toward camera with a relaxed, endearing roguish half-smile and white teeth hinting at quiet steel beneath. Wearing a sleek matte-black high-tech tactical neoprene-and-carbon diving wetsuit with metallic chest seals, subtle silver World Tree emblem on shoulder, and holding a streamlined translucent pressurized dive helmet under one arm. Rain droplets glistening on damp short black hair and collarbone inside a steel river research vessel airlock at night, cool cyan-teal ambient deck lighting contrasted with warm tungsten cabin lamp, faint realistic hint of pale-gold reflection in pupils and subtle delicate bio-electric spark at his fingertips, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：真人演员定妆三视图与四向情绪表情切片（正装面试官坏笑态 / 职业礼貌微笑 / 水下释放“蛇”失温死灰苍白态 / 组长冷峻决断态 / 青铜密室最后的温柔痞笑诀别态），统一实拍棚拍打光与面部比例一致。

```text
Live-action film production character sheet and expression study shot on ARRI Alexa 65 with 50mm cinema prime lens, clean neutral dark slate studio backdrop. Same 24-year-old athletic Chinese male actor in sleek matte-black tactical diving wetsuit (upper-body multi-angle turnaround on left: front, 3/4 profile, back showing dual oxygen cylinders; four close-up cinema emotion stills on right: 1. bright roguish half-smirk, 2. polite restrained interviewer smile, 3. ash-pale hypothermic underwater strain with faint pale-gold eyes, 4. fierce tender reassuring smile through wet visor glass). Natural skin pores, consistent facial structure, no glasses, crisp directional cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：青铜地宫·最后的唇语（与酒德亚纪共镜）（建议比例 `--ar 21:9`）

* **画面锚点**：深水 50 米即将注水封死的诺顿青铜地宫密室，坍塌的蛇首铜柱与斑驳锈蚀岩壁在浊流中震颤。酒德亚纪举起潜水手电照亮头盔面罩内泪痕交错却温柔凝望的脸，无声吐露五年爱意；叶胜隔着冰冷江水扯起熟悉而令人安心的坏笑，口型无声回应“我也爱你”并将她死死拥入怀中。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, 50 meters underwater inside a collapsing ancient bronze subterranean palace. Towering corroded bronze walls and serpent-headed bas-relief pillars crack and crumble behind swirling river silt. Facing each other in sleek dark tactical wetsuits and clear pressurized helmets, a gentle tear-streaked Japanese female diver holds her xenon dive light up to illuminate her own wet face inside the visor, silently mouthing a final confession. Opposite her, her handsome Chinese partner Ye Sheng tilts his lips into a fierce, roguish, deeply reassuring half-smile, silently mouthing 'I love you too' before pulling her tight against his chest as fine silver air bubbles stream past. High-contrast volumetric dive-light beams, warm interior helmet face-glow against abyssal teal water, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆立绘、三视图、表情表与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 三峡气密舱战术潜水服真人定妆剧照
* `images/turnaround.png`（`16:9`）— 演员多角度定妆与背负氧气瓶三视图
* `images/expression-sheet.png`（`16:9`）— 核心情绪表情表与言灵失温状态参考
* `images/storyboard-01.png`（`21:9`）— 青铜地宫坍塌前最后的无声唇语告别宽银幕剧照
