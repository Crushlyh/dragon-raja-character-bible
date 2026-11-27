# 曼斯·龙德施泰特 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`深海蓝` / `烟褐` / `炽橙`
* **核心意象符号**：点燃的昂贵雪茄、L115A3 狙击步枪、红漆灰锡瓶、摩尼亚赫号
* **角色一致性锚点**：剃刀般锋利细眉 + 叼雪茄硬汉大叔 + 深蓝旧船长大衣 + L115A3 狙击枪与灰锡瓶

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：45岁粗犷威严的德国船长兼教授，剃刀般锋利的细眉，风霜坚毅的下颌，嘴角叼着点燃的昂贵雪茄；身着风化深海蓝船长大衣内搭战术装备，肩扛英制 L115A3 狙击步枪，另一手提着红漆斑驳的古朴灰锡炼金瓶。

```text
Character portrait of a rugged, commanding 45-year-old German sea captain and professor. Razor-thin sharp eyebrows, weathered resolute jaw, clenching a lit expensive cigar between his teeth. Wearing a dark navy weathered captain's greatcoat over tactical gear, resting a heavy British L115A3 sniper rifle over his shoulder, holding an antique red-painted grey-tin alchemical bottle in his other hand. Rain-lashed wheelhouse window glowing with green sonar screens behind him, gritty realistic thriller painterly style --ar 2:3 --v 6.1
```

### B. 高光电影分镜：三峡船闸·言灵无尘之地（建议比例 `--ar 21:9`）

* **镜头设计**：三峡大坝暴雨狂雷夜，重武装拖船冲过二十米轰鸣瀑布腾空跃起，身后两千吨巨型钢制船闸轰然合拢；船尾甲板上，曼斯船长怒吼龙文释放球形无形护盾（言灵·无尘之地），硬撼从激流扑出的十五米黑鳞龙侍口中喷射的刺目爆燃火柱。

```text
Apocalyptic cinematic wide shot in a raging thunderstorm at the Three Gorges Dam. A heavily armed tugboat launches airborne over a twenty-meter roaring waterfall as massive 2000-ton steel lock gates begin slamming shut behind it. Standing fearlessly on the stern deck, a bearded German captain roars an ancient incantation, generating a shimmering spherical invisible force-field that deflects a blinding blowtorch jet of orange explosion fire erupting from the jaws of a 15-meter black-scaled serpentine dragon lunging out of the foaming rapids. Lightning forks across pitch-black clouds, epic blockbuster disaster cinematography --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 驾驶室声呐屏前叼雪茄扛狙击枪定妆立绘
* `images/storyboard-01.png`（`21:9`）— 三峡暴雨船闸释放言灵·无尘之地硬撼龙侍分镜
