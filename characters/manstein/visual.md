# 曼施坦因教授 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`铁灰` / `暗金` / `煤黑`
* **核心意象符号**：锃亮光头、复古金属圆框眼镜、老式木质烟斗、风纪罚单与财务账簿、母亲遗物金十字架
* **身高比例与演员选角锚点**：真实 **39 岁**却因常年操劳谢顶与刚毅气场显得沉稳似 **45–50 岁**的德国男演员（视觉身高约 **180–182cm**），一尊剃得干干净净的锃亮光头，架着复古金属圆框眼镜，冰冷理智的雅利安蓝灰双眸，嘴角习惯抿成严苛直线，手执老式木质烟斗，身穿笔挺得找不出一丝褶皱的铁灰色羊毛三件套西装。
* **英文短视觉锁（`short_anchor_en`）**：`Professor Manstein (real-life stern 39-year-old German actor appearing seasoned near late 40s with a gleaming bald head, vintage round wire-rimmed spectacles, deadpan tight-lipped poker face, classic wooden smoking pipe, and razor-neat charcoal wool three-piece suit)`
* **视觉红线**：严禁出现浓密头发或胡乱蓄须；严禁摘除金属圆框眼镜（除非情绪表或特定私密卸防时刻）；严禁花哨休闲服饰，必须保持严谨教务官三件套西装与 35mm 实拍电影胶片质感，绝不出现动漫、插画或 3D 游戏渲染感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：卡塞尔学院财务与风纪委员会办公室内，真实 35mm 电影中近景人像：39 岁却显露近五十岁沧桑沉稳气场的德国教授曼施坦因，光头锃亮、戴金属圆框眼镜、嘴角抿紧保持不动声色的扑克脸，右手稳稳握着冒着微弱青烟的老式木质烟斗，身着笔挺铁灰色三件套羊毛西装，身后是堆满账簿与风纪罚单的实木书架与幽暗哥特彩绘玻璃窗。

```text
Prestige dark-fantasy live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A real-life stern 39-year-old German character actor appearing seasoned near his late 40s portraying Professor Manstein, featuring a gleaming clean-shaved bald head, sharp Aryan blue-grey eyes with subtle shrewd warmth hidden behind vintage round wire-rimmed spectacles, and an immaculate tight-lipped poker face. Holding a classic carved wooden smoking pipe exhaling a faint wisp of smoke in one hand, dressed in a razor-neat charcoal grey wool three-piece suit, waistcoat, crisp white collar, and dark tie inside a wood-paneled gothic university Discipline and Finance office lined with heavy ledgers, stamp pads, and stained-glass windows. Moody chiaroscuro directional key light sculpting the crown of his bald head and spectacle rims, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位光头德国男演员的三视图定妆参考与四联核心情绪特写（1. 咬烟斗铁面扑克脸；2. 编造学术谎言时眼神向右下角微飘；3. 看到七万美元报销单摘镜揉眉心；4. 深夜中控室卸下冷硬、交出黑卡时的疲惫悲悯）。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral warm-grey studio cyclorama. Same stern German male actor with gleaming bald head, vintage round wire-rimmed spectacles, wooden smoking pipe, and razor-neat charcoal grey wool three-piece suit. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) tight-lipped deadpan poker face clenching a wooden pipe stem, 2) straight-faced expression with eyes subtly darting down-right mid-lie, 3) removing spectacles to pinch nose bridge in exasperated fury over expense reports, 4) weary quiet moral resolve with bare tired eyes in dim light. Realistic skin pores, fine wool suit weave, soft studio lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：图书馆深夜教授铁三角对峙（共享）（建议比例 `--ar 21:9`）

* **镜头设计**：十米高的哥特图书馆深夜对峙群像。曼施坦因居中叼着木烟斗强装扑克脸圆场，左侧阴影中是戴黑色战术呼吸面罩、推着输氧钢瓶小车步出的施耐德，右侧则是紧张抓挠花白乱发、怀抱古籍的 190cm 古德里安。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a real grand ten-meter-tall gothic library hall at midnight, lit by dim warm iron wall sconces and deep slate-blue shadows. On the left, stepping out of shadow, a gaunt menacing 37-year-old German actor appearing near 50 in a tailored black suit wearing a full lower-face black respirator gas mask tethered to a small wheeled steel oxygen tank cart, razor-cold steel-blue eyes (Professor Schneider). Center, a stern bald German professor actor with round wire spectacles smoking a wooden pipe, straining to keep an immaculate poker face (Professor Manstein). On the right, a burly 190cm late-50s German actor with wild salt-and-pepper hair and thick round spectacles nervously scratching his messy hair while clutching antique leather books (Professor Guderian). Hitchcockian film-noir suspense lighting, rich authentic oak wood, tweed, wool, and brass textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：中控室“噬罪者”黑卡移交（龙族Ⅲ）（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ·上》卡塞尔图书馆地下中控室，巨大的 5 米全息蓝光地球悬浮在深蓝夜色中；摘下眼镜的曼施坦因将一枚无标哑光黑金权限卡稳稳推向身旁摘下面罩、胸口尚留冷汗与伤痕的施耐德，两个中年男人以凡人之躯共吞血罪。

```text
Live-action dark-fantasy thriller film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside Cassell College's cavernous dark control room beneath a towering five-meter glowing sapphire-blue 3D holographic globe. On the right, a stern bald German professor in a charcoal three-piece suit, spectacles resting beside a wooden pipe on the console, calmly slides an unbranded matte-black metallic privilege card across the desk with weary quiet dignity. Beside him in harsh cool console light sits his scarred German colleague in a black suit with lower respirator mask unclipped, revealing dark frostbitten necrotic facial scars and cold steel-blue eyes. Deep blue holographic glow clashing with warm amber terminal light, anamorphic lens flare, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 光头圆眼镜叼烟斗铁灰西装定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与三件套西装服化道定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪特写表情参考表
* `images/storyboard-01.png`（`21:9`）— 图书馆深夜教授铁三角对峙群像宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅲ》中控室交出黑卡“噬罪者”誓约宽银幕分镜
