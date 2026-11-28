# 夏弥（耶梦加得） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`青碧` / `纯白` / `暗金` / `玄黑`
* **核心意象符号**：白衬衣天蓝色校服裙、黄色蝴蝶结发带、白色蕾丝波西米亚长裙与赤足、言灵·风王之瞳、十米电离死神巨镰、201 室铜钥匙
* **身高比例与演员选角锚点**：**166 cm**（穿平底鞋约 **168 cm**），准确体重 **49 kg（98 斤）**、体脂率约 **23%**；17–18 岁清丽灵动中国美少女演员，生着精致小巧的瓜子脸并带有一丝自然甜美婴儿肥，肤白胜雪、长睫毛清亮双眸，及腰顺滑黑发可系明黄蝴蝶结发带。
* **英文短视觉锁（`short_anchor_en`）**：`18-year-old slender Chinese actress Xia Mi (166cm, 49kg, delicate melon-seed face with faint baby fat, long eyelashes, sleek waist-length dark hair with yellow butterfly ribbon, mischievous bright smile), wearing white collared shirt and sky-blue pleated skirt or flowing white lace bohemian dress.`
* **视觉红线**：严禁网红锥子脸或成熟性感化；严格保持 17–18 岁清纯灵动少女比例与些许婴儿肥；战斗赤足白裙戏份须兼顾唯美史诗质感，严禁廉价网游光效或任何二维卡通或CG渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：傍晚金色夕阳笼罩的哥特钟楼天台边缘，18 岁纤细灵动的中国少女（49 kg、精致微带婴儿肥的瓜子脸、清亮大眼与长睫毛）身穿剪裁简约的纯白刺绣领口衬衣与天蓝色百褶校服裙，及腰顺滑深棕黑长发系着明黄色蝴蝶结发带，随无形清风轻扬；她微微侧身回头露出狡黠俏皮的傲娇半笑，眼底暗瞳深处似有若无地闪过一丝微弱暖金反光，宛若最鲜活的邻家少女却藏着太古风暴。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A dazzling, slender 18-year-old Chinese actress portraying Xia Mi (166cm, 49kg, delicate melon-seed face with a trace of youthful baby fat, luminous jade-fair skin, long distinct eyelashes, waist-length sleek dark-brown hair tied with a fluttering yellow butterfly ribbon and wispy forehead strand). Turning playfully over her shoulder with a bright, mischievous tsundere half-smile, a fleeting subtle pinpoint of molten-gold reflection glinting quietly in her dark eyes. Wearing a crisp white cotton collared shirt with delicate embroidered trim tucked into a high-waisted sky-blue pleated academy skirt. Standing on a weathered stone gothic clocktower terrace at golden sunset twilight as an invisible cool breeze lifts her hair strands and skirt hem, natural autumn leaves drifting past, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：真人演员定妆三视图（展示白衬衣天蓝色校服裙青春身形与白裙造型比例）及四向高反差表情切换（元气吐舌俏皮笑 / 病房熬汤月下孤寂垂眸 / 冰窖遇强敌惊骇三问 / 000 地铁含泪嘶吼“他是我哥哥啊”与临终含匙微笑）。

```text
Live-action film production character sheet and expression study shot on ARRI Alexa 65 with 50mm cinema prime lens, clean neutral dark charcoal studio backdrop. Same 18-year-old slender Chinese actress (delicate melon-seed face with subtle baby fat, 49kg frame): on the left, three-angle full-body costume turnaround in crisp white collared shirt, sky-blue pleated skirt, and flat canvas shoes showing yellow butterfly ribbon in waist-length dark hair; on the right, four close-up cinema emotion stills: 1. bright playful Beijing-girl wink and mischievous smirk, 2. quiet lonely wistful gaze in soft moonlight, 3. shocked pale terror with slit golden pupils, 4. heartbreaking tear-streaked wrathful cry as Dragon Queen Jormungandr. Natural skin texture, consistent facial identity, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 彩蛋伏笔实拍分镜：风起之时（建议比例 `--ar 16:9`）

* **画面锚点**：黄昏老式钟楼露台宽银幕中远景，看似无害回眸微笑的少女身后骤然卷起半透明青碧与流金风暴气流（言灵·风王之瞳），秋叶与碎石被无形气压托起悬浮，在夕阳砖墙上投下一道隐约带有巨龙双翼轮廓的修长阴影。

```text
Live-action dark-fantasy film still, shot on ARRI Alexa 65 with 50mm cinema prime lens, sweeping wide shot on a windswept gothic clocktower terrace at dusk. The 18-year-old Chinese actress Xia Mi in white shirt and sky-blue skirt glances back with an effortless bright girl-next-door smile, yet behind her swirling translucent cyan-gold storm currents of Eye of the Wind King whip autumn leaves and dust into a rising vortex, casting a subtle towering dragon-winged shadow across the aged stone wall. Moody poetic urban-fantasy cinema lighting, Hollywood practical wind-and-atmosphere VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### D. 跨卷高光电影宽银幕分镜：000 号尼伯龙根·红热铁轨与死神巨镰（《龙族Ⅱ》终局）（建议比例 `--ar 21:9`）

* **画面锚点**：崩塌中的北京地下 000 号尼伯龙根深处，一袭白色蕾丝波西米亚风长裙、赤足沾血的夏弥凌空悬浮于青碧飓风眼中央，背后展开微现的黑色骨翼阴影，双手紧握由红热铁轨碎屑淬炼而成的十米白紫电离金属死神巨镰；脚下钢铁轨道烧熔成赤红铁水拧曲腾空，漫天飞舞血红玫瑰花瓣与灼热火星，正面对峙满身鲜血、紧握断裂残刀的少年楚子航。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, apocalyptic wide shot inside a collapsing subterranean 000 Nibelungen subway tunnel. A slender 18-year-old Chinese girl Xia Mi wearing a flowing tattered white lace bohemian maxi dress, barefoot with faint blood on pale ankles, hovers amidst raging translucent cyan-gold wind currents and faint dark skeletal dragon wings flaring behind her silhouette, gripping a colossal ten-meter jagged magnetic iron reaper scythe crackling with white-violet static lightning. Below her, twisted crimson-hot glowing steel subway rails rip upward through shattered concrete alongside drifting scarlet rose petals and incandescent sparks, facing a blood-drenched black-haired young man holding a shattered katana hilt. Dramatic chiaroscuro volcano-orange and storm-cyan rim lighting, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆立绘、三视图、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 夕阳天台清风傲娇少女+隐现黄金瞳真人定妆剧照
* `images/turnaround.png`（`16:9`）— 演员多角度校园伪装定妆三视图
* `images/expression-sheet.png`（`16:9`）— 软妹伪装与龙王撕裂双面情绪表情表
* `images/storyboard-01.png`（`16:9`）— 风起之时言灵伏笔实拍剧照
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅱ》000 号尼伯龙根白裙赤足死神巨镰终战宽银幕分镜
