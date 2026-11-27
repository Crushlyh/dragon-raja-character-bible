# 帕西·加图索 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`冰蓝` / `暗金` / `银白`
* **核心意象符号**：遮眼长刘海、左冰蓝右暗金异色瞳、黑色猎刀“奥古斯都”、燧发枪与贤者之石弹
* **角色一致性锚点**：柔和清秀银灰/浅发青年 + 拨开长刘海的冰蓝/暗金异色瞳 + 黑猎刀“奥古斯都”

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：修身黑色复古正装的清秀青年站在幽暗回廊中，指尖轻拨额前长刘海，露出一只冰蓝与一只暗金的摄人异色双瞳，另一手反握黑色炼金猎刀“奥古斯都”与老式燧发手枪。

```text
Character concept portrait of a gentle, refined young Italian aristocratic secretary (Pacy Gattuso) in a sharp black formal suit, brushing aside long bangs to reveal striking heterochromatic eyes—one ice-blue, one glowing molten dark-gold—holding a matte-black twin hunting knife Augustus and an antique flintlock pistol loaded with glowing Philosopher's Stone ammunition, dark Baroque luxury gothic painting style, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：无尘之地与燧发枪击碎黑暗（龙族Ⅱ）（建议比例 `--ar 21:9`）

* **镜头设计**：卡塞尔湮没之井与北京婚庆大厦交锋中，帕西张开球形无尘之地斥力障壁护住恺撒，手中老式燧发枪射出穿透言灵领域的贤者之石银焰弹丸。

```text
Cinematic wide action still inside a dark marble hall under storming razor monsters: Pacy Gattuso stands calmly back-to-back with golden-haired Caesar, expanding a shimmering spherical invisible barrier (Dust-Free Land) while firing an antique flintlock pistol whose glowing Philosopher's Stone bullet tears a blinding blue-gold streak through darkness, dark urban fantasy cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 拨刘海露异色瞳手持奥古斯都立绘
* `images/storyboard-01.png`（`21:9`）— 无尘之地护住恺撒开火分镜
