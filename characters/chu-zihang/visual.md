# 楚子航 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`墨黑` / `熔金` / `炽白`
* **核心意象符号**：永不熄灭的黄金瞳、日本名刀“村雨”、君焰火风暴
* **角色一致性锚点**：黑发低眉 + 永不熄灭的熔金黄金瞳 + 墨绿校服 + 名刀“村雨”

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：20岁中国青年，略长的碎黑发微遮眉眼，面无表情、气质冷硬清冽；最摄人心魄的是永不熄灭的炽烈淡金色黄金瞳；身着卡塞尔学院墨绿色校服，反手提着一柄狭长典雅的日本名刀“村雨”，周身隐有细微热浪与火星浮动。

```text
Character illustration of a stoic 20-year-old Chinese young man, slightly long dark black hair partially shading his sharp cold face, emotionless composed expression, intensely glowing eternal molten-gold eyes (dragon pupils). Wearing a crisp dark green gothic academy uniform. Holding a sleek traditional Japanese katana Murasame vertically at his side, faint embers and heat shimmer rising subtly around him. Rain-streaked gothic cathedral archway background, cold blue-grey tone contrasting sharply with golden eyes, dark urban fantasy semi-realistic anime style --ar 2:3 --v 6.1
```

### B. 高光电影分镜：教堂废墟·言灵君焰（建议比例 `--ar 21:9`）

* **镜头设计**：对称式广角中景。卡塞尔学院古老的哥特小教堂内部，楚子航独身立于忏悔室前，长发被狂暴气流吹起，黄金瞳如熔炉燃烧；电焊般刺目炽白的烈焰风暴（言灵·君焰）骤然炸裂，轰碎两侧彩绘玻璃，尘埃与火花向四周疯狂扩散。

```text
Epic cinematic wide shot inside a historic gothic chapel at night. A solitary dark-haired young man stands calmly in the center aisle holding a katana, black hair whipping upward, blazing golden eyes piercing the dark. Suddenly an apocalyptic blinding welding-arc white-gold flame shockwave erupts outward, shattering stained-glass windows into flying shards and turning oak pews into ash. Intense contrast of blinding white-orange core fire and deep charcoal shadows, slow-motion debris, high-budget dark fantasy cinema --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：格陵兰阿瓦隆·双刀迎战死神（龙族Ⅳ楔子）（跨卷高光补充 · `--ar 21:9`）

```text
Epic cinematic wide shot under glowing green northern aurora lights on a frozen surreal island coast in the Greenland Sea. A solitary stoic Chinese young man with long black hair, tearing off his contact lenses to reveal blazing eternal crimson-gold eyes, dual-wields two legendary Japanese katanas (Onikiri and Doujikiri) and leaps fearlessly across dark water toward an approaching lantern-lit boat carrying a white-shrouded Death god figure, freezing mist and embers swirling, IMAX dark fantasy cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 卡塞尔校服持刀“村雨”+黄金瞳定妆立绘
* `images/storyboard-01.png`（`21:9`）— 哥特小教堂释放言灵·君焰电影分镜
