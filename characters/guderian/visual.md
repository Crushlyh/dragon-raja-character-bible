# 古德里安教授 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍质感 × 哥特学院电影（35mm Kodak Vision3 500T 实拍风格）

## 一、视觉色板与锚点

* **视觉主色调**：`铁灰` / `暗金` / `暖褐`
* **核心意象符号**：一米九魁梧身形、蓬松花白乱发与短胡须、深度圆眼镜、龙族谱系典籍
* **角色一致性锚点**：190cm 魁梧德国老演员 + 须发花白乱发 + 深度圆框眼镜 + 邋遢微皱粗花呢西装与肥大西裤

## 二、AI 绘图提示词

### A. 角色立绘人设卡（单人立绘）（建议比例 `--ar 2:3`）

* **画面锚点**：190cm 魁梧德国老戏骨实拍剧照，满头蓬松未梳的花白乱发、花白短须与皱纹，鼻梁上架着厚镜片金属圆框眼镜（略歪），右手紧张抓挠花白头发，身穿微皱的棕色人字纹粗花呢学术西装、解扣马甲与肥大西裤，左臂夹着厚重古旧皮面参考典籍，置身实景欧洲古老哥特大学图书馆暖黄壁灯前。

```text
Live-action movie production still, three-quarter portrait photograph shot on 35mm Kodak Vision3 500T film with a 50mm prime lens. A real-life late-50s burly 190cm tall German character actor portraying Professor Guderian, standing inside a real historic European gothic university library. Weathered warm expressive face with natural wrinkles, short untrimmed salt-and-pepper greying beard and mustache, thick-lens round metal-framed eyeglasses sitting slightly crooked on his nose, warm enthusiastic kindly eyes, and wild uncombed puffy salt-and-pepper white-grey hair that he nervously scratches with his right hand. Wearing a slightly rumpled, travel-worn brown herringbone tweed academic jacket, unbuttoned waistcoat, slightly askew dark tie over a crinkled off-white shirt, and loose baggy wool trousers, cradling two thick battered antique leather-bound reference volumes under his left arm. Towering real dark wooden library bookshelves receding into warm amber sconce light and cool shadow behind him. Authentic live-action cinema photography, rich realistic tweed wool, paper and skin textures, subtle 35mm film grain, shallow depth of field, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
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
