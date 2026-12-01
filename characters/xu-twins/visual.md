# 徐岩岩 & 徐淼淼（仕兰中学双胞胎） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm / 50mm 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`西装炭黑` / `条纹T恤蓝白` / `影院聚光白` / `披萨馆暖橙`
* **核心意象符号**：一模一样的蓝白条纹T恤、如两只篮球或保龄球瓶般的圆胖黑西装（高中期）、白色“o”字表白牌、四年后瘦身长脸小帅哥（《龙族Ⅳ》）
* **身高比例与选角锚点**：
  * **徐岩岩（`xu-twins:xu-yanyan`）& 徐淼淼（`xu-twins:xu-miaomiao`）**：高中《龙族Ⅰ–Ⅱ》阶段选用约 **171cm** 圆胖憨厚、相貌一模一样的中国青年孪生男演员（并肩站立如两只保龄球瓶，穿略微紧绷黑西装或同款条纹T恤）；《龙族Ⅳ》校友重逢阶段则演进为约 **175cm** 瘦身抽条的瘦长脸清秀青年男演员。
* **英文短视觉锁（Short Anchor）**：`Identical 18yo Chinese twin brothers Xu Yanyan and Xu Miaomiao (171cm round chubby teen build standing like twin bowling pins in Shilan High arcs, wearing slightly tight black graduation suits or identical blue-white striped T-shirts; slimming down years later in Book IV into lean long-faced neat alumni).`
* **视觉红线（DON'T）**：严禁把高中《龙族Ⅰ–Ⅱ》期双胞胎画成瘦削男团，亦不可把《龙族Ⅳ》期校友重逢画成大胖子；严禁出现奇幻兵器或超自然发光瞳孔；全套严格锁定 35mm 真人青春电影实拍美学，绝无二次元动漫、插画、卡通或 3D CG 笔触。

## 二、AI 实拍电影绘图提示词

### A. 双人定妆剧照（建议比例 `--ar 16:9`）

* **画面锚点**：`ARRI Alexa Mini LF + 50mm Cooke` 2009 年南方城市旧电影院走廊暖光实拍双人七分身剧照。身穿略紧绷同款黑西装与白衬衫的 18 岁圆胖孪生兄弟徐岩岩和徐淼淼并肩而立（如同两只圆滚的保龄球瓶），哥哥徐岩岩怀抱一枚写着白色字母“o”的表白灯牌露出无辜憨笑，弟弟徐淼淼手拿一袋无标汉堡快餐正坏笑着往哥哥肚子上轻拍一下，青春喜剧气息满满。

```text
Prestige Chinese 2000s youth coming-of-age live-action drama still, cinematic dual portrait from knees up, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens inside a vintage warmly lit Chinese movie theater lobby hallway. Identical 18-year-old round, chubby 171cm Chinese twin brothers portraying Xu Yanyan and Xu Miaomiao, standing side by side like twin bowling pins with matching round cheerful faces and short dark hair, both wearing slightly snug tailored black formal suits over white dress shirts. Left twin Xu Yanyan holds a large glowing white letter 'o' placard with an innocent deadpan shrug; right twin Xu Miaomiao grins playfully holding an unbranded brown paper fast-food takeout bag while tapping his brother's round belly. Warm tungsten lobby sconce lighting, natural teenage skin texture, authentic wool suit creases, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not cartoon, not 3D CGI render, no text, no watermark --ar 16:9
```

### B. 核心情绪表情表与双人三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款中国孪生兄弟演员面容轮廓，在中性浅灰摄影棚展示高中圆胖期（黑西装/同款条纹T恤）的正面/侧面/背面三视图对照，以及四组核心情绪特写（无辜耸肩摊手称只是拿工资的群众演员、互相拍肚子憋笑、必胜客餐桌前盯着马桶圈惊恐吞咽、四年后瘦身校友咬耳朵递八卦）。

```text
Live-action film costume turnaround and expression contact sheet of the exact same identical Chinese twin actors from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral light-gray studio backdrop. Left half shows paired front, side profile, and back turnaround views of the 171cm chubby twin brothers in identical blue-white horizontal striped T-shirts and snug black suits; right half shows four paired close-up emotional expressions: innocent paid-extra shrug, mischievous belly-patting twin giggles, wide-eyed nervous sweat staring at an unseen classmate holding a toilet seat, and their visibly slimmer long-faced Book IV reunion whisper nudging each other with elbows. Natural skin texture and fabric detail, subtle 35mm film grain, not anime, not illustration, not digital painting, not cartoon, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：必胜客餐桌对峙“马桶圈神人”（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》经典喜剧名场面实拍宽银幕分镜。暖光西式披萨餐厅卡座里，桌面上摆着冒热气的海陆披萨与无限续杯大冰可乐罐；穿一模一样条纹T恤的圆胖双胞胎徐岩岩与徐淼淼僵硬地屁股蹭着椅子边，满脸冷汗又敬畏地偷瞄对面穿着大白T恤大裤衩、手握一枚白瓷马桶圈练习诡异微笑的“此獠当诛榜”榜首路明非。

```text
Live-action Chinese youth comedy-drama film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a bright cozy 2010s Western-style casual pizza diner booth bathed in warm overhead pendant lighting. On the near side of the table laden with steaming seafood-and-meat pizza and tall unlimited dark cola pitchers, identical round chubby 19yo twin brothers Xu Yanyan and Xu Miaomiao in matching blue-white striped T-shirts perch nervously on the very edge of the vinyl bench, sweating slightly as they exchange horrified sidelong glances toward the boy across from them (seen over-the-shoulder in an oversized white T-shirt holding a white ceramic toilet seat while practicing a stiff eerie smile). Rich nostalgic 2010s color grading, authentic glass condensation and diner details, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not cartoon, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 影院走廊黑西装双胞胎定妆剧照（16:9）
* `images/turnaround.png` — 同款条纹T恤与黑西装双人三视图参考（16:9）
* `images/expression-sheet.png` — 跨卷体型演变与四态核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 披萨餐厅惊恐偷瞄“马桶圈神人”宽银幕分镜（21:9）
