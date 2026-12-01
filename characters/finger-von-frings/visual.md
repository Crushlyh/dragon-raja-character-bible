# 芬格尔·冯·弗林斯 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`脏绿` / `灰褐` / `荧光蓝`
* **核心意象符号**：蓬乱蒲公英乱发与浓密胡茬、哲学书纸条扎起的一叠美钞、发光电脑显示器、透明青铜城地图胶片、黑炎“暝杀炎魔刀”
* **身高比例与演员选角锚点**：真实 **192cm**（鞋高约 195cm）的高大精瘦 26 岁德国男演员，一头枯黄蓬松仿佛枯萎蒲公英的乱发、浓密打结的铁青络腮胡，拨开乱发下却是极具日耳曼雕塑感的英挺眉骨与精明狡黠的**银灰色眼眸**；日常穿皱巴墨绿格子旧衬衫与松垮长裤，慵懒痞气却暗藏顶级王牌底气。
* **英文短视觉锁（`short_anchor_en`）**：`Finger von Frings (real-life 26yo tall 192cm lanky German actor, wildly messy dandelion-like unkempt hair, thick scruffy beard over sharp handsome features, piercing silver-grey eyes, wrinkled dark green plaid shirt and baggy trousers)`
* **视觉红线**：严禁画成油腻矮胖谐星或彻底毁容的流浪汉，乱发胡茬下必须保有清晰英挺的日耳曼青年男演员骨相；全套设定与分镜严格锁定 35mm 真人胶片电影实拍质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：26岁高大瘦削德国男演员中近景实拍剧照，枯萎蒲公英般的蓬松长乱发、浓密未修整的络腮胡，下面透出英挺俊朗的眉骨与如烛火般精明狡黠的银灰色眼眸；身穿微皱的墨绿色格子旧衬衫与松垮裤子，懒散斜靠在堆满发光笔记本电脑、咖啡杯与纸条捆扎美钞的宿舍书桌旁，手里拿着半块炸鸡腿露出一脸没皮没脸的坏笑。

```text
Prestige international youth-fantasy live-action cinema still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A remarkably handsome, tall, athletic-lean 26-year-old 192cm German male film actor portraying Finger von Frings cleaned up: healthy, clear, smooth youthful European skin with subtle natural fine pores and zero harsh weathering or wrinkles, sculpted Germanic cheekbones, crisp neatly trimmed two-day designer stubble, bright sharp silver-grey eyes gleaming with clever charm, and lightly groomed effortlessly stylish sandy-blond wavy shoulder-length hair swept casually off his brow, flashing a dashing roguish movie-star half-smile. Wearing a slightly rumpled dark-green plaid flannel overshirt worn open over a clean fitted heather-grey crew-neck t-shirt and tailored dark jeans, leaning relaxed with one forearm on a warm-lit wooden college study desk with softly blurred glowing laptop, coffee mug, and paper-strapped bills behind him. Warm flattering golden-amber key light balancing cool monitor rim glow, crisp fabric and clean skin realism, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 26 岁 192cm 德国男演员的三视图与四联神态特写，对比邋遢蒲公英散发态、束发正装保镖态与暴走黑客/刀客状态。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 85mm Cooke cinema prime lens against a neutral warm-grey studio backdrop. Same tall, lanky 26-year-old 192cm German male actor with wildly messy dandelion-like hair, scruffy beard, and piercing silver-grey eyes in a wrinkled dark green plaid shirt and baggy trousers. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) shameless cheeky rogue grin holding cash, 2) sleek tied-back hair cold bodyguard stare, 3) sweat-drenched fiercely focused tactical hacker shouting, 4) weary defiant smirk lighting a cigar in pouring rain. Realistic beard hair, skin pores, and wrinkled cotton fabric texture, soft studio key light, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：午夜新闻室·黑客救场（建议比例 `--ar 21:9`）

* **镜头设计**：动态环绕中景。堆满老式电脑显示屏与杂乱网线的昏暗新闻社办公室，幽蓝屏幕光打在芬格尔汗湿紧绷的脸上；他褪去所有痞气、双目如炬，跃上书桌高举两张叠加的透明青铜城迷宫蓝图胶片对着刺目荧光顶灯怒吼指挥。

```text
Live-action dark-fantasy thriller film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a dimly lit, chaotic college newsroom packed with glowing CRT and LCD monitors and tangled black cables at midnight. A tall, scruffy 26-year-old bearded German actor with wild messy hair leaps onto a cluttered desk in his wrinkled plaid shirt, holding two overlapping transparent architectural blueprint slides of an ancient bronze labyrinth up against a harsh flickering overhead fluorescent light. All goofy demeanor is completely stripped away—his piercing silver-grey eyes are fiercely focused and his face glistens with cold sweat as he shouts urgent coordinates into a tactical headset mic. Cool cyan monitor glow clashing with harsh overhead fluorescent spill, high-stakes thriller cinematography, authentic practical office clutter, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：暴雨高架路·黑炎“暝杀炎魔刀”（龙族Ⅳ尾声）（建议比例 `--ar 21:9`）

* **镜头设计**：暴雨倾盆的夜间城市高架桥上，站在蒙面女忍者身旁的芬格尔嘴角叼着点燃的雪茄，拔出插在地上的“村雨”——刀身骤然漆黑扭曲延展、腾起蒸发雨水化作滚烫白雾的纯黑烈焰（暝杀炎魔刀），一刀斩断整座混凝土高架路。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on a torrential rain-lashed urban concrete highway overpass at night. Standing beside a masked East Asian female ninja assassin, a tall, scruffy 26-year-old bearded German actor with drenched wild hair windswept across his brow lights a glowing cigar while gripping a transformed ancient Japanese katana whose elongated, twisted pitch-black blade erupts with dense raging black flames that instantly vaporize falling rain droplets into billowing white steam, slicing the concrete highway bridge cleanly in two. Wet asphalt neon reflections, fiery cigar ember glow, and intense billowing steam contrasting with pitch-black flame VFX, Hollywood practical wet-down and pyrotechnic cinema photography, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 303 宿舍邋遢狗仔师兄定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与服化道定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪与战备反差表情表
* `images/storyboard-01.png`（`21:9`）— 午夜新闻室高举青铜城胶片黑客救场分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅳ》暴雨高架路拔刀化“暝杀炎魔刀”断桥分镜
