# 帕西·加图索 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`冰蓝` / `暗金` / `哑黑`
* **核心意象符号**：遮眼丝绸感淡金色长刘海、左冰蓝右暗金异色双瞳、黑色炼金猎刀“奥古斯都”、老式燧发手枪与暗红贤者之石弹丸、白衬衣黑色战术刀鞘绑带
* **身高比例与演员选角锚点**：真实 **178cm**（着意大利皮鞋约 180cm）的修长清瘦 20 余岁意大利青年男演员，面容柔顺秀气如温顺猫咪、毫无攻击性，额前垂落一头**丝绸般的淡金色偏长刘海**；当指尖撩开长刘海时，显露出惊心动魄的**左眼冰蓝、右眼暗金**异色双瞳。
* **英文短视觉锁（`short_anchor_en`）**：`Pacy Gattuso (real-life slender 20-something 178cm refined Italian male actor, soft gentle features, silky long pale-blond bangs partially covering his heterochromatic eyes—left eye ice-blue, right eye molten dark-gold—wearing a slim bespoke dark Italian suit or white dress shirt with black tactical blade harness, wielding matte-black hunting blade Augustus)`
* **视觉红线**：**头发严格锁定淡金色长刘海（非银白亦非黑发），异色瞳严格锁定左冰蓝、右暗金**；严禁画成油滑恶毒的反派小人或夸张阴柔花美男；全套设定与分镜严格锁定 35mm 真人电影实拍质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：幽暗欧洲古堡石廊中，身穿剪裁利落的修身黑色高定西装与雪白衬衣的清秀青年帕西·加图索微微侧身，指尖优雅而克制地拨开遮眼的丝绸般淡金色长刘海，露出左冰蓝、右暗金的妖异双瞳，另一手反握哑光黑色炼金猎刀“奥古斯都”与老式黄铜燧发手枪。

```text
Prestige international dark-fantasy live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A slender, refined 20-something 178cm Italian aristocratic male actor portraying Pacy Gattuso, with delicate catlike gentle facial features, pale complexion tinged with faint weary fragility, and silky long pale-blond bangs cascading over his forehead. His fingers gracefully brush aside the blond bangs to reveal striking heterochromatic eyes—left eye luminous ice-blue, right eye glowing molten dark-gold. Wearing a razor-sharp slim bespoke black Italian suit over a crisp white dress shirt, holding the matte-black twin alchemical hunting blade Augustus in one hand and an antique brass-trimmed flintlock pistol in the other. Inside a shadowed baroque marble corridor lit by cool steel-blue skylight and warm amber wall sconces, authentic tailored wool and blued-steel textures, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 178cm 淡金色长刘海异色双瞳意大利青年演员的三视图与四联神态表，精确锁定黑高定西装、白色战术刀鞘绑定形态及左冰蓝右暗金异色瞳。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral stone-grey studio backdrop. Same slender 20-something 178cm Italian male actor with silky long pale-blond bangs and heterochromatic eyes (left ice-blue, right dark-gold), wearing a slim bespoke black Italian formal suit, white shirt, and matte-black hunting blade Augustus sheathed at his side. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) polite gentle downcast face with blond bangs veiling his eyes, 2) coldly composed gaze as fingers part bangs revealing left ice-blue and right dark-gold eyes, 3) stoic focused assassin calm in battle readiness, 4) soft fragile heartbreak whispering a private vow. Natural skin texture, crisp tailored suiting creases, soft directional studio light, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：北京婚庆大厦·无尘之地与吸血镰共鸣（龙族Ⅱ）（建议比例 `--ar 21:9`）

* **镜头设计**：崩塌黑暗的北京西单婚庆大厦大理石废墟中，帕西脱去西装外套，身穿紧缚黑色战术胸背带的白衬衣，与金发爆血的恺撒背靠背并肩而立；球形空气折射障壁“无尘之地”与恺撒的序列号 71“吸血镰”高压风刃合二为一激射万千无形气矢，“奥古斯都”与“狄克推多”双刀碰撞炸开狂暴的深紫色炼金电弧穹顶。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a collapsing Beijing marble wedding banquet hall at night amidst flying stone debris and shadowy winged monsters. A slender 20-something pale-blond Italian male actor portraying Pacy Gattuso—jacket discarded, wearing a crisp white dress shirt strapped tightly with matte-black leather tactical shoulder holsters and scabbards, bangs parted to expose his left ice-blue and right dark-gold eyes—stands calmly back-to-back with golden-haired Caesar Gattuso. Expanding around them is a shimmering spherical atmospheric lensing barrier (Dustless Field) fused with razor-sharp high-pressure silver wind shockwaves (Vampire Sickle Sequence 71) slicing marble columns, while their twin matte-black blades Augustus and Dictator clash to erupt a crackling deep-violet high-voltage electric arc dome. Hollywood practical stunt debris, atmospheric refraction, and electrical VFX lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成真人定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 拨淡金刘海露左冰蓝右暗金异色瞳手持奥古斯都定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与高定黑西装服化道参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪表情参考表
* `images/storyboard-01.png`（`21:9`）— 北京婚庆大厦无尘之地融合吸血镰与双刀紫电领域宽银幕分镜
