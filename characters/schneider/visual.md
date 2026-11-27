# 冯·施耐德教授 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`煤黑` / `铁灰` / `冰钢蓝`
* **核心意象符号**：黑色防毒呼吸面罩、输氧钢瓶小车、破风箱般的呼吸声、旧伤疤痕
* **角色一致性锚点**：黑色呼吸面罩 + 暗色旧伤疤痕 + 输氧钢瓶小车 + 钢灰冷瞳 + 漆黑西装

## 二、AI 绘图提示词

### A. 角色立绘人设卡（单人立绘）（建议比例 `--ar 2:3`）

* **画面锚点**：削瘦威慑感十足的五十岁德国男性，穿漆黑笔挺西装，戴黑色金属呼吸面罩遮盖暗色旧疤，手握拉杆拖着小型输氧钢瓶滚轮小车，一双钢灰色瞳孔冷冽如刃，立于蓝黑阴影笼罩的哥特长廊中。

```text
Character portrait of a gaunt, deeply menacing 50-year-old German commander and professor (Professor von Schneider). Wearing a sharp pitch-black suit and a sleek black tactical breathing mask over dark scarred skin, pulling a small wheeled steel oxygen tank cart beside him. Razor-cold steel-grey eyes piercing out of deep blue gothic corridor shadows, faint mist from respirator, noir dark fantasy thriller painting --ar 2:3 --v 6.1
```

### B. 教授铁三角合传分镜：图书馆深夜对峙（共享）（建议比例 `--ar 21:9`）

* **镜头设计**：十米高的哥特图书馆深夜对峙群像。施耐德自左侧阴影中拖着输氧小车缓步逼近，带来希区柯克式的悬疑压迫感。

```text
Cinematic three-character noir still inside a grand ten-meter-tall gothic library hall at midnight, lit by dim warm iron wall sconces and deep blue shadows. On the left, stepping out of shadow, a gaunt menacing 50-year-old German man in a black suit wearing a black breathing mask over dark scarred skin, pulling a small wheeled oxygen tank cart, razor-cold steel-grey eyes (Professor Schneider). Center, a bald stern professor with round glasses smoking a pipe, trying to keep a poker face (Professor Manstein). On the right, a burly 190cm silver-haired eccentric professor scratching his messy hair nervously (Professor Guderian). Hitchcockian suspense atmosphere, rich wood and leather textures --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 黑面罩+氧气小车冷血执行部长定妆立绘
* `images/storyboard-01.png`（`21:9`）— 图书馆深夜教授铁三角对峙群像分镜
