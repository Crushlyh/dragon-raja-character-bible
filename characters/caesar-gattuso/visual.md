# 恺撒·加图索 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`璨金` / `纯白` / `冰蓝`
* **核心意象符号**：双银色沙漠之鹰、黑色炼金猎刀“狄克推多”、红玫瑰、布加迪威龙
* **角色一致性锚点**：璨金长发 + 冰蓝瞳孔 + 纯白高定礼服 / 双持银色沙漠之鹰与黑猎刀

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：20岁意大利贵族青年，耀眼如黄金的蓬松长发、冷冽冰蓝色眼眸、古希腊雕塑般立体凌厉的五官；身着剪裁极致的纯白色高定礼服西装，领口系镶水钻蕾丝领巾；双手持乌木镶象牙与银色家徽的定制“沙漠之鹰”，腰间佩黑色炼金猎刀“狄克推多”。

```text
Character portrait of a regal 20-year-old Italian aristocratic young man, radiant flowing golden hair, piercing ice-blue eyes, sculpted Greco-Roman facial features with a proud composed expression. Wearing an immaculate bespoke white formal suit with a crystal-embellished lace cravat. Dual-wielding customized silver Desert Eagle pistols with ebony and ivory grips, a matte black tactical hunting knife Dictator sheathed at his waist. Baroque gothic palace hall background with warm chandelier bokeh, dark luxury fantasy concept art, ultra-detailed --ar 2:3 --v 6.1
```

### B. 高光电影分镜：暴风雨甲板·蒙眼听风（建议比例 `--ar 21:9`）

* **镜头设计**：中近景特写。倾侧燃烧的摩尼亚赫号船头，白雾与暴雨交织；恺撒身穿湿透的黑色作战服，用一块白手帕蒙住双眼，金色湿发紧贴额头，手持巴雷特狙击步枪指向漆黑沸腾的江面，无形的风流（言灵·镰鼬）在他周身卷起细碎水珠与蓝色枪口焰。

```text
Cinematic wide action still on the tilting deck of a burning ship in a torrential night storm on the Yangtze River. A handsome blonde young man in a drenched black tactical suit, a white silk handkerchief tied tightly over his eyes as a blindfold, golden hair plastered to his forehead. Standing fearlessly against roaring wind and dense white steam, aiming a heavy Barrett sniper rifle into the glowing boiling water. Subtle swirling wind currents and blue tracer rounds streaking into the dark waves, explosive orange firelight behind him, epic dark fantasy blockbuster --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：暴血“吸血镰”与双刀共鸣（龙族Ⅱ） / 罗马校董会议（龙族Ⅳ）（跨卷高光补充 · `--ar 21:9`）

```text
Cinematic wide shot inside a collapsing Beijing marble hall filled with swirling razor wind blades (Vampire Sickle). A regal golden-haired young aristocrat in a drenched white bespoke suit stands with blazing ice-blue eyes alongside a silver-haired secretary, crossing two twin black alchemical hunting knives (Dictator and Augustus) that erupt with crackling violet lightning domes, dark luxury fantasy painting, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 纯白高定礼服+双沙鹰贵族定妆立绘
* `images/storyboard-01.png`（`21:9`）— 暴风雨摩尼亚赫号甲板蒙眼听风狙击分镜
