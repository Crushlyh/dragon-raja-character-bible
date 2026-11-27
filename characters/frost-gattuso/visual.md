# 弗罗斯特·加图索 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`寒霜银` / `暗灰` / `熔钻白`
* **核心意象符号**：银柄手杖、冰封肃穆神情、罗马地下800米金库、碳晶格化白雕像
* **角色一致性锚点**：秃顶严峻老贵族 + 黑色高定长风衣 + 银柄手杖 + 罗马幽暗地下金库

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：哥特古典大厅柱影下，秃顶而眉眼如霜刃般冷酷的意大利老贵族身披黑色丝绒暗纹大衣，双手扶着银柄手杖，目光沉静审视着整个棋局。

```text
Character concept portrait of a stern, frost-faced balding elderly Italian aristocrat (Frost Gattuso) leaning on an ornate silver-headed walking cane, dressed in an immaculate dark charcoal velvet-trimmed formal coat inside a shadowy Baroque marble hall, cold calculating steel eyes, severe noble authority, dark luxury gothic painting style, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：罗马地下800米·锁定金库最后指令（龙族Ⅳ）（建议比例 `--ar 21:9`）

* **镜头设计**：地下 800 米堆满金砖的罗马巨型金库内，面对步步逼近的炽热白衣“死神”，弗罗斯特拄杖纹丝不动，用最后的通讯授权 EVA 永久封死金库。

```text
Dramatic tragic wide shot 800 meters underground inside a colossal gold-bullion bank vault in Rome: elderly Frost Gattuso stands calmly leaning on his cane against blinding supernatural heat waves radiating from an approaching white-shrouded Death god figure, speaking into a glowing terminal to lock the vault forever as golden dust swirls around him, dark thriller cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 扶银柄手杖冷峻贵族定妆立绘
* `images/storyboard-01.png`（`21:9`）— 罗马金库直面死神锁死通道分镜
