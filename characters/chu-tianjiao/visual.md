# 楚天骄（楚子航生父） — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`鸦黑` / `暴雨银` / `赤金`
* **核心意象符号**：900万迈巴赫62、长黑伞（御神刀·村雨）、红线命运墙、卤大肠与古巴雪茄
* **角色一致性锚点**：暴雨迈巴赫旁西装司机 + 抽出黑伞化出长刀“村雨” + 淡然点烟的侧脸

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：四十岁上下英俊却带着市井沧桑的男人，身着微湿的黑色司机西装站在黑色防爆迈巴赫62车门旁，嘴角挂着一点嚣张笑意，单手将长柄黑伞拔出，露出寒光凛冽的日本名刀“村雨”。

```text
Character concept portrait of a ruggedly handsome 40-year-old Chinese man in a rain-damp black chauffeur suit standing beside a sleek black Maybach 62 luxury sedan at night, drawing a gleaming Japanese katana Murasame out of a black umbrella sheath with a fearless rogue smirk, storm rain dripping from his hair, golden eyes glowing faintly, dark urban gothic fantasy painting style, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：2004年雨夜高架·迎战奥丁（龙族Ⅱ序幕）（建议比例 `--ar 21:9`）

* **镜头设计**：台风倾盆的无限高架路尽头，迈巴赫车灯刺破白雾，身披蓝色风氅、骑着八足金鳞天马、手持昆古尼尔的奥丁矗立前方；楚天骄独自持刀挡在车前让儿子猛踩油门冲出雨幕。

```text
Epic tragic cinematic wide shot on an endless rain-swept elevated highway in a raging typhoon at night: blinding headlights of a black Maybach 62 illuminate towering white storm mist where a terrifying armored god Odin atop an eight-legged golden-scaled stallion Sleipnir raises a glowing spear, while a lone Chinese father in a drenched black suit stands defiantly in front of the car gripping a katana to buy time for his son's escape, IMAX dark fantasy cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 暴雨迈巴赫旁拔出长伞村雨定妆立绘
* `images/storyboard-01.png`（`21:9`）— 2004年雨夜高架桥独自迎战奥丁分镜
