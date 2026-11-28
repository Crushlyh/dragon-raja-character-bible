# 古德里安教授 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`铁灰` / `暗金` / `暖褐`
* **核心意象符号**：一米九魁梧身形、蓬松花白乱发与短胡须、深度圆眼镜、龙族谱系典籍、红睡帽
* **身高比例与演员选角锚点**：真实 **190cm** 高大魁梧的 50 多至 60 岁德国老戏骨，身形厚实如笨拙大熊，自然皱纹满面，一头蓬松未梳的花白乱发配未修整的花白短须，鼻梁上架着厚镜片深度金属圆框眼镜（常略微歪斜），表情热烈、脱线又慈爱。
* **英文短视觉锁（`short_anchor_en`）**：`Professor Guderian (real-life late-50s burly 190cm German actor, wild uncombed salt-and-pepper white-grey hair and short greying beard, thick-lens round metal-framed spectacles, rumpled brown herringbone tweed suit)`
* **视觉红线**：严禁年轻化帅大叔、严禁整洁油头、严禁摘掉深度圆框眼镜；所有分镜必须维持 35mm 真人摄影胶片质感，绝不出现动漫、插画或游戏 CG 渲染感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：190cm 魁梧德国老戏骨实拍剧照，满头蓬松未梳的花白乱发、花白短须与皱纹，鼻梁上架着厚镜片金属圆框眼镜（略歪），右手紧张抓挠花白头发，身穿微皱的棕色人字纹粗花呢学术西装、解扣马甲与肥大西裤，左臂夹着厚重古旧皮面参考典籍，置身实景欧洲古老哥特大学图书馆暖黄壁灯前。

```text
Live-action movie production still, three-quarter portrait photograph shot on 35mm Kodak Vision3 500T film with a 50mm prime lens. A real-life late-50s burly 190cm tall German character actor portraying Professor Guderian, standing inside a real historic European gothic university library. Weathered warm expressive face with natural wrinkles, short untrimmed salt-and-pepper greying beard and mustache, thick-lens round metal-framed eyeglasses sitting slightly crooked on his nose, warm enthusiastic kindly eyes, and wild uncombed puffy salt-and-pepper white-grey hair that he nervously scratches with his right hand. Wearing a slightly rumpled, travel-worn brown herringbone tweed academic jacket, unbuttoned waistcoat, slightly askew dark tie over a crinkled off-white shirt, and loose baggy wool trousers, cradling two thick battered antique leather-bound reference volumes under his left arm. Towering real dark wooden library bookshelves receding into warm amber sconce light and cool shadow behind him. Authentic live-action cinema photography, rich realistic tweed wool, paper and skin textures, subtle 35mm film grain, shallow depth of field, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 190cm 德国老戏骨实拍演员的四联情绪特写与正/侧/背定妆参考，严格锁定花白蓬松乱发、短胡须、厚圆框眼镜与人字纹粗花呢西装。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 85mm Cooke cinema prime lens against a neutral warm-grey studio cyclorama. Same late-50s burly 190cm German male character actor with wild salt-and-pepper grey hair, short greying beard, and crooked thick-lens round metal spectacles in rumpled brown herringbone tweed suit cradling leather books. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) nervous hair-scratching guilty grin, 2) starry-eyed scholarly excitement, 3) overjoyed tearful relief holding a phone, 4) pale solemn protective resolve. Realistic skin pores, wool tweed fibers, soft studio key light, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：图书馆深夜教授铁三角对峙（建议比例 `--ar 21:9`）

* **镜头设计**：十米高的哥特图书馆深夜对峙群像。左侧阴影中走出戴黑色呼吸面罩、拉氧气小车的施耐德；中央是光头戴圆眼镜抽烟斗硬撑扑克脸的曼施坦因；右侧则是抓挠乱发满脸紧张的一米九银发教授古德里安。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a real grand ten-meter-tall gothic library hall at midnight, lit by dim warm iron wall sconces and deep slate-blue shadows. On the left, stepping out of shadow, a gaunt menacing 50-year-old German actor in a tailored black suit wearing a black medical breathing mask over dark scarred skin, pulling a small wheeled oxygen cylinder cart, razor-cold steel-grey eyes (Professor Schneider). Center, a bald stern professor actor with round glasses smoking a wooden pipe, straining to keep a poker face (Professor Manstein). On the right, a burly 190cm late-50s German actor with wild salt-and-pepper hair and thick round spectacles scratching his messy hair nervously while clutching antique books (Professor Guderian). Hitchcockian film-noir suspense lighting, rich authentic oak wood, tweed, and leather textures, Hollywood practical cinema photography, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：红睡帽焚毁秘档的共犯之夜（龙族Ⅱ）（建议比例 `--ar 21:9`）

* **镜头设计**：卡塞尔学院深夜办公室，头戴红色睡帽的一米九古德里安满脸焦急地将冒烟字典塞进铁皮垃圾桶替门外遮掩，与身旁冷静烧毁胶片的曼施坦因、施耐德形成荒诞又悲壮的“护犊共犯”定格。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a cluttered wood-paneled gothic faculty office at night. A burly 190cm German professor wearing a bright red cotton sleeping nightcap over his wild salt-and-pepper hair and thick round spectacles anxiously stuffs a heavy smoldering dictionary into a smoking metal wastebasket while whistling awkwardly toward the door, warm amber desk lamp and drifting grey smoke catching the anamorphic lens flare, alongside a bald professor and a masked scar-faced colleague burning secret film negatives. Authentic period fabric and paper textures, rich chiaroscuro cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 复古粗花呢西装抓头憨厚定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与服化道定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪表情参考表
* `images/storyboard-01.png`（`21:9`）— 图书馆深夜教授铁三角对峙群像分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅱ》红睡帽焚毁秘档共犯之夜分镜
