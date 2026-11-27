# 康斯坦丁 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`炽白` / `灰烬黑` / `熔岩橙`
* **核心意象符号**：白帝城白衣与毛笔、白茶花、弹痕累累的残破龙翼、炼钢炉般的燃烧躯体
* **角色一致性锚点**：苍白瘦削少年 + 弹痕化灰的残破龙翼 / 白帝城纯白古袍与毛笔

## 二、AI 绘图提示词

### A. 角色立绘人设卡（白帝城白衣幼童 / 燃烧残翼形态）（建议比例 `--ar 2:3`）

* **画面锚点**：瘦削苍白、眼神怯懦而澄澈的东亚少年，身着洁白古袍或周身萦绕飘散火烬；既可表现白帝城伏案执笔的静谧幼童，也可表现残破龙翼燃烧化灰的殉道瞬间。

```text
Character concept art of a fragile, gaunt, pale teenage boy (Dragon Lord Constantine), delicate sorrowful eyes filled with childlike fear and longing. Wearing tattered translucent white ancient robes glowing faintly with internal molten-orange embers like a furnace, fragile dark leathery dragon wings unfolding behind him dissolving into glowing ash. Floating white camellia petals burning at the edges, dark poetic Eastern gothic fantasy painting, heartbreaking atmosphere, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：残破双翼·最后的守护（建议比例 `--ar 21:9`）

* **镜头设计**：焦黑的夜间学院草坪，后方硝烟与上百支步枪火光闪烁；瘦削苍白的少年如殉道圣徒般挺立，弹痕累累、正在化作发光灰烬的残破龙翼将身后惊恐倒地的普通华裔青年严严实实护住，在漫天曳光弹与火星中回头露出疲惫而温柔的微笑。

```text
Heartbreaking cinematic wide still on a scorched dark campus lawn at night, heavy gunsmoke and glowing orange muzzle flashes from hundreds of rifles in the background. A gaunt, pale teenage boy with torn, bullet-riddled leathery dragon wings disintegrating into glowing ash stands tall like a martyred saint, shielding a terrified ordinary Chinese man slumped on the ground behind him. Through the hail of tracers and embers, the pale boy turns back with a faint, exhausted, tender smile. Extreme emotional tragedy, dark gothic fantasy cinema, high contrast --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 苍白燃烧残翼少年定妆立绘
* `images/storyboard-01.png`（`21:9`）— 卡塞尔草坪残破双翼守护哥哥殉道名场面分镜
