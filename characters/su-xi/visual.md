# 苏茜 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`玄黑` / `暖棕` / `绯红`
* **核心意象符号**：战术狙击步枪、格子厨房围裙与披萨
* **角色一致性锚点**：高挑黑发中国女生 + 黑色战术服狙击枪 / 日常格子围裙暖笑

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：21岁高挑干练的黑发中国女生，身着修身黑色战术作战服手握狙击步枪，眼神沉静果断；亦可对照日常暖光下穿格子厨房围裙微笑烤披萨的温柔形象。

```text
Character concept portrait of a tall, poised 21-year-old Chinese female elite student (Su Xi), sleek black hair tied neatly back, calm decisive dark eyes with a subtle warm resilience. Wearing sleek matte-black tactical combat gear holding a precision sniper rifle on a rain-damp gothic academy balcony at dusk, dark urban fantasy semi-realistic anime painting style, 8k --ar 2:3 --v 6.1
```

### B. 双面反差分镜：狙击镜与厨房暖光（建议比例 `--ar 16:9`）

* **镜头设计**：冷暖对照双画幅概念图：左幅是自由一日/学院暗夜中冷静扣动狙击扳机的狮心会副会长；右幅是系着格子围裙端出热气腾腾披萨微笑的温柔恋人。

```text
Split-screen cinematic character study of a sleek black-haired Chinese female college student: left half shows her as a sharp focused sniper in black tactical gear aiming through a scope in blue moonlit gothic rain; right half shows her with a warm gentle smile wearing a cozy plaid kitchen apron holding a fresh homemade pizza in golden sunlit dorm light. Semi-realistic cinematic anime painting --ar 16:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 狮心会黑色战术服狙击手定妆立绘
* `images/storyboard-01.png`（`16:9`）— 战场狙击手与日常围裙反差对照图
