# 梅涅克·卡塞尔 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`暗金` / `铁青` / `炭黑`
* **核心意象符号**：茶色眼镜与金色眼瞳、冷缎花纹钢亚特坎长刀、古银狮心会戒指、1900 年长风衣与焦土庄园
* **身高比例与演员选角锚点**：**180 cm**（着军靴约 183 cm）25 岁德国青年男演员，体型修长精干如青年骑兵军官，五官深邃英挺却带着阳光玩世不恭的大学棒球手笑意；戴茶色遮光圆框眼镜遮住灼亮**黄金瞳**，脱下黑皮手套的右手食指佩戴**古银狮心会戒指**。
* **英文短视觉锁（`short_anchor_en`）**：`Menelik Cassell (real-life 25yo 180cm slender dashing German aristocratic male actor in 1900s period tailoring, dark charcoal Edwardian overcoat over a dark wool suit, amber-tinted round spectacles partially hiding glowing golden eyes, antique silver Lionheart ring on his right index finger, holding an Ottoman Damascus-steel curved Yataghan saber).`
* **视觉红线**：严禁出现任何现代塑料扣件、拉链或奇幻网游铠甲；必须严守 1900 年代欧洲贵族毛呢剪裁、茶色遮光眼镜、古银戒指与微弧“亚特坎”长刀；全篇保持 35mm 真人电影实拍质感，绝不出现动漫或手绘笔触。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 中近景/七分身雨夜汉堡庄园石阶实拍剧照。1900 年爱德华时代剪裁的深炭黑长风衣立领，25 岁德国青年贵族摘下一只黑皮手套露出食指古银戒指，茶色圆框眼镜后隐约透出淡金眼瞳，一手轻按冷缎花纹钢铸造的“亚特坎”弯刀，唇角噙着“只出八分力”的洒脱微笑。

```text
Prestige international period dark-fantasy live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A slender, dashing 25-year-old German aristocratic young male actor (180cm) portraying Menelik Cassell standing on rain-slicked granite steps outside a 1900 gothic Hamburg manor, wearing a vintage tailored dark charcoal Edwardian long wool trench coat with upturned collar over a crisp black three-piece period suit and stiff white collar, amber-tinted round spectacles partially hiding faintly luminous golden eyes, one black leather glove removed to reveal an antique silver Lionheart signet ring on his right index finger, resting his hand naturally on the silver-inlaid hilt of a curved Damascus-steel Ottoman Yataghan saber. Cool misty North Sea evening drizzle mixed with warm amber gas-lantern bounce, creamy shallow depth of field, authentic wet wool fabric texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视定妆摄影棚中性深灰幕布实拍三视图与四组情绪表情特写（1900 年代三件套与长风衣穿脱结构 + 八分力戏谑微笑、雨夜告别血泪温柔、断臂冷厉决绝、爆血神性傲骨）。

```text
Live-action film costume and expression reference sheet for the same 25-year-old slender German aristocratic male actor in a 1900s dark charcoal Edwardian wool trench coat, dark three-piece suit, amber-tinted spectacles, antique silver ring, and curved Damascus-steel Yataghan saber, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views detailing authentic 1900 period tailoring and saber scabbard drape; right half shows four close-up headshots: playful ironic half-smile behind amber glasses, rain-streaked tender grief hiding tears, icy golden-eyed combat resolve, and fierce Blood-Burst defiance without glasses. Clean studio cinema lighting, natural human skin pores and wool weave, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：1900 年汉堡庄园焦土·爆血迎战李雾月（建议比例 `--ar 21:9`）

* **镜头设计**：1900 年 9 月 21 日深夜燃烧坍塌的卡塞尔庄园废墟。右臂重伤垂落、长风衣破损染血的梅涅克，在碎裂的眼镜下燃起如古龙般的灼目金瞳，背后撕裂展开铁青色龙类膜翼，左手反握亚特坎长刀冲向空中盘踞的古代党项龙王李雾月，刺目白炽高爆级强光正从庄园中心炸裂吞噬黑夜。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, apocalyptic low-angle wide shot in the burning, rain-drenched ruins of 1900 Cassell Manor in Hamburg. One-armed Menelik Cassell in a tattered blood-stained dark wool trench coat, broken amber spectacles gone to reveal blazing pure golden eyes, leaps midair as dark iron-blue leathery draconic membrane wings tear from his back under Blood Burst, gripping his patterned Damascus-steel Yataghan saber fiercely in his left hand against the airborne pale Tangut ancient dragon Li Wuyue. A blinding incandescent white shockwave combustion begins erupting across the manor courtyard like an airborne detonation, heavy practical rain, flying ash, fiery orange sparks clashing with stark overexposed white light, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 1900 年茶色眼镜亚特坎长刀初代领袖实拍定妆剧照
* `images/turnaround.png`（`16:9`）— 1900 年代贵族礼服与亚特坎佩刀三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 断臂爆血迎战李雾月·汉堡庄园焦土引爆宽银幕分镜
