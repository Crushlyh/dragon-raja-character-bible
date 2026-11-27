# 古德里安教授 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`铁灰` / `暗金` / `暖褐`
* **核心意象符号**：一米九魁梧身形、凌乱银发、咖啡与甜点、龙族谱系典籍
* **角色一致性锚点**：一米九魁梧银发怪老头 + 蓬乱银发 + 复古粗花呢西装

## 二、AI 绘图提示词

### A. 角色立绘人设卡（单人立绘）（建议比例 `--ar 2:3`）

* **画面锚点**：身高一米九的魁梧银发欧洲老教授，神情急切又憨厚地抓挠蓬乱银发，穿略显褶皱的暖褐色复古粗花呢教授西装，怀里抱着厚重龙族谱系羊皮卷典籍，背景是高耸温暖的哥特图书馆书架。

```text
Character portrait of a burly 190cm eccentric silver-haired German university professor in his late 50s (Professor Guderian). Messy tousled silver hair he nervously scratches with one hand, warm expressive eyes behind crooked spectacles, wearing a slightly rumpled brown tweed academic suit and bowtie, cradling thick ancient leather-bound dragon genealogy tomes. Grand gothic library shelves bathed in warm amber sconce light behind him, semi-realistic cinematic painting style --ar 2:3 --v 6.1
```

### B. 教授铁三角合传分镜：图书馆深夜对峙（建议比例 `--ar 21:9`）

* **镜头设计**：十米高的哥特图书馆深夜对峙群像。左侧阴影中走出戴黑色呼吸面罩、拉氧气小车的施耐德；中央是光头戴圆眼镜抽烟斗硬撑扑克脸的曼施坦因；右侧则是抓挠乱发满脸紧张的一米九银发教授古德里安。

```text
Cinematic three-character noir still inside a grand ten-meter-tall gothic library hall at midnight, lit by dim warm iron wall sconces and deep blue shadows. On the left, stepping out of shadow, a gaunt menacing 50-year-old German man in a black suit wearing a black breathing mask over dark scarred skin, pulling a small wheeled oxygen tank cart, razor-cold steel-grey eyes (Professor Schneider). Center, a bald stern professor with round glasses smoking a pipe, trying to keep a poker face (Professor Manstein). On the right, a burly 190cm silver-haired eccentric professor scratching his messy hair nervously (Professor Guderian). Hitchcockian suspense atmosphere, rich wood and leather textures --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 复古粗花呢西装抓头憨厚定妆立绘
* `images/storyboard-01.png`（`21:9`）— 图书馆深夜教授铁三角对峙群像分镜
