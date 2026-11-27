# 希尔伯特·让·昂热 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`鸦黑` / `银白` / `猩红`
* **核心意象符号**：胸袋鲜红玫瑰、黑伞、梅涅克断刀打造的花纹钢折刀
* **角色一致性锚点**：一丝不苟银白发 + 纯黑三件套西装 + 胸袋红玫瑰 + 花纹钢折刀

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：银白发梳理一丝不苟的百岁老人，面容刻满岁月皱纹，银灰瞳孔却如青年猎豹般锐利；身姿笔挺修长，着纯黑英伦三件套西装、胸袋插鲜红玫瑰，手中把玩古朴嵌铜木柄花纹钢折刀。

```text
Character portrait of a distinguished century-old British gentleman, impeccably combed silver-white hair, deeply weathered face like carved stone yet possessing fiercely luminous silver-grey eyes and the poised posture of a lethal predator. Wearing a razor-sharp bespoke black three-piece suit with a single fresh crimson rose pinned in the breast pocket. Holding an antique Damascus-steel folding knife with brass-inlaid wooden handle. Dim mahogany study filled with floor-to-ceiling antique books and amber afternoon light, aristocratic dark thriller aesthetic --ar 2:3 --v 6.1
```

### B. 高光电影分镜：雨夜船腹·孤王撑伞（建议比例 `--ar 21:9`）

* **镜头设计**：大远景压迫感构图。暴雨倾盆的三峡船闸，昂热撑黑伞、怀抱啼哭婴儿孤峭立于倾翻船腹之上，四周军用探照灯光束如囚笼聚焦。

```text
Epic cinematic wide shot on a stormy night at the Three Gorges Dam lock. A capsized ship hull floats in churning black rainwater. Standing completely alone and composed on the slick hull is a slender silver-haired old gentleman in a black suit holding a black umbrella, cradling a crying infant gently against his chest. Dozens of blinding white searchlights from surrounding military helicopters and patrol boats converge on him through sheets of driving rain. Stark noir contrast, majestic solitude, masterpiece film cinematography --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：玉藻前剑决“时间零 vs 九阶刹那”（龙族Ⅲ中）（跨卷高光补充 · `--ar 21:9`）

```text
Dramatic cinematic wide duel shot inside an opulent wooden Japanese kendo hall as rain falls outside. A century-old silver-haired British gentleman in a bespoke black three-piece suit with a crimson rose in his breast pocket moves like a phantom blur (Time Zero), parrying a lightning-fast Iaido slash from a white-haired old Japanese swordmaster wielding Onimaru Kunitsuna, suspended raindrops and flying wood splinters frozen in midair, IMAX neo-noir action, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 红木书房英伦黑西装+红玫瑰定妆立绘
* `images/storyboard-01.png`（`21:9`）— 三峡暴雨船闸倾翻船腹撑伞孤立分镜
