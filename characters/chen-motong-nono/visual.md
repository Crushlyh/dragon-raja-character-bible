# 陈墨瞳（诺诺） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`葡萄酒红` / `深紫` / `银白` / `火焰红`
* **核心意象符号**：10cm 紫金玛丽珍高跟鞋、无标火焰红意式 V12 双门超跑、纯银嵌钻四叶草耳坠、极客风跑路小闹钟
* **身高比例与演员选角锚点**：**20 岁（《龙族Ⅳ》22 岁）｜ 赤足 170cm / 穿 10cm 高跟鞋 180cm ｜ 49kg（B34-W24-H34）**；按轰动卡塞尔学院的校花级中国一线女主演选角，希腊雕塑般清丽立体五官、略带男孩气修长眉形、**顺直葡萄酒暗红长发（绝非大波浪）**、**罕见偏暗红锐利瞳孔**。
* **角色一致性锚点**：170cm/49kg 纤瘦 20 岁少女 + 顺直微垂葡萄酒暗红长发（绝非大波浪）+ 罕见暗红偏色瞳 + 略带男孩气修眉 + 深紫职业套裙 + 10cm 紫金玛丽珍高跟鞋 + 黄金嵌紫晶首饰 + 银色嵌钻四叶草耳坠
* **英文短视觉锁（`short_anchor_en`）**：`Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels)`
* **视觉红线（DON'T）**：常态发丝严禁大波浪或明显卷发；严禁普通纯黑瞳或非光学荧光红瞳；严禁臃肿体型；严禁任何非真人影视实拍的平涂绘画或 3D CG 塑料质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（正式套裙装 · 建议比例 `--ar 2:3`）

* **画面锚点**：20 岁高挑纤瘦华裔少女（170cm / 49kg / 春竹纤腰与笔直长腿），希腊雕塑般清丽面容、略带男孩气的修长眉、罕见的偏暗红锐利瞳孔；**顺直梳理整齐的葡萄酒暗红长发**（发梢仅微带极轻自然弧度，非大波浪）；身着修身深紫色职业套裙、月白色真丝衬衣、紫丝袜、10 厘米紫金色玛丽珍高跟鞋，搭配黄金嵌紫晶定制项链手链、纯银嵌钻四叶草耳坠与银色嵌钻纤细腕表，嘴角噙着一抹骄傲狡黠的小巫婆笑意。

```text
Prestige Chinese youth-fantasy live-action drama still, cinematic medium three-quarter portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A breathtakingly gorgeous, effortlessly charismatic 20-year-old Chinese lead actress portraying Nono, campus-stopping beauty with natural harmonious delicate East Asian facial proportions, luminous clear porcelain skin, subtle fresh editorial makeup, crisp slightly boyish natural eyebrows, captivating bright dark eyes catching a subtle warm wine-red glint, and a relaxed, alluring, playfully confident half-smile as she turns gently three-quarters toward the camera. Neatly combed long silky straight dark burgundy wine-red hair falling smoothly past her shoulders with soft dusk breeze catching a few natural strands, completely straight with no big curls or waves. Wearing a sleek tailored dark purple wool blazer over a lustrous moon-white silk blouse and fitted dark purple skirt, a delicate custom gold-and-amethyst pendant necklace, sparkling sterling silver diamond four-leaf clover earrings, and a slim silver wristwatch, one hand resting naturally near her hip by a rooftop railing. Dreamy golden-violet twilight sky and soft glowing city skyline bokeh behind her, flattering soft golden-hour rim light and gentle cinematic fill on her face, relaxed natural pose, subtle organic 35mm film grain, creamy shallow depth of field, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### A2. 日常休闲定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：与正式定妆同款 20 岁清瘦真人女演员面容、偏红锐利眼眸、男孩气修眉与顺直暗红长发；日常素颜，头戴深色棒球帽，白色修身小背心外罩敞开浅蓝竖条纹短袖衬衫（领口挂大墨镜），贴身蓝牛仔裤与紫色暗纹慢跑鞋，佩戴四叶草耳坠与银表，漫步午后林荫河畔飘落白色槐花。

```text
Keep the exact same breathtakingly gorgeous 20-year-old Chinese lead actress from <Picture 1>, preserving her exact harmonious face, luminous fair skin, crisp slightly boyish eyebrows, captivating eyes, playful magnetic charm, and sleek straight dark burgundy wine-red long hair (no big curls, no waves). Change her outfit, pose, and setting into a candid medium three-quarter youth-cinema portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke prime lens: fresh bare-faced youthful radiance, wearing a casual dark cotton baseball cap with her sleek straight dark burgundy hair flowing smoothly over her shoulders, a crisp white fitted cotton tank top layered under an unbuttoned light-blue vertical-striped short-sleeve shirt with dark sunglasses hooked casually on the neckline, fitted slim blue denim jeans, her sterling silver diamond four-leaf clover earrings, and slim silver wristwatch. Caught candidly in a lively relaxed three-quarter turn with a bright mischievous smile on a sun-dappled southern Chinese tree-lined riverside street with soft drifting white locust blossoms and dreamy warm late-afternoon golden sunlight bokeh behind her, flattering soft cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视服装试装与连戏参考板（左半部为深紫套裙 + 月白丝绸衬衣 + 10cm 紫金玛丽珍高跟鞋三视图站姿，严格锁定顺直葡萄酒暗红长发与 170cm/49kg 纤瘦身形；右半部四格特写捕捉 `playful_smirk` 戏谑笑、`icy_avenging_angel` 冷冽推门、`profiling_detached` 侧写疏离、`lonely_hopscotch` 赤袜跳格子孤单微垂）。

```text
Live-action film costume fitting and continuity reference sheet on a neutral cool-grey studio backdrop, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens. Featuring the exact same breathtaking 20-year-old slender Chinese actress portraying Nono (170cm, 49kg, sleek straight dark burgundy wine-red long hair with zero waves or curls, crisp slightly boyish eyebrows, subtle wine-red tinted sharp dark eyes). Left side shows full-body front, side profile, and back turnaround views in her tailored dark purple wool skirt suit, moon-white silk blouse, sheer purple tights, and 10cm purple-gold Mary Jane heels with silver clover earrings. Right side shows a 2x2 grid of close-up cinematic headshots capturing four key expressions: playful mischievous smirk, icy commanding glare, detached profiling concentration, and unexpectedly soft lonely vulnerability. Even soft cinema lighting, authentic wool and silk fabric texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：放映厅·天使之门洞开（建议比例 `--ar 21:9`）

* **镜头设计**：低机位逆光推镜头。昏暗老旧的电影院放映厅大门被推开，刺眼暖金白体积光如天使之门倾泻而入；诺诺顺直暗红长发飞扬、气场凌厉地大步走入，身后门外雨夜停着一辆火焰般耀眼的无标红色意式超跑，全场喧闹的同学在暗影中集体失声惊愕。

```text
Live-action urban-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, dramatic low-angle backlit entrance shot inside a dim early-2000s Chinese movie theater. Double doors swing wide open as blinding warm golden-white volumetric god rays flood the dark aisle through swirling airborne dust motes. A tall slender 20-year-old Chinese actress with sleek straight dark burgundy wine-red long hair, crisp slightly boyish eyebrows, and sharp wine-red tinted eyes in a tailored dark purple wool skirt suit and 10cm heels strides inward like a descending avenging angel with a fierce commanding gaze. Outside the glass doors in the rain-slicked night, the glowing silhouette of an unbadged flame-red Italian V12 supercar cuts through the mist. Shocked high school students freeze in cold blue foreground shadow, Hollywood practical atmospheric lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### D. 跨卷高光电影宽银幕分镜：婚庆大厦大红喜服双管拒镰鼬（龙族Ⅱ · 建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》北京王恭厂婚庆大厦宽银幕动作实拍分镜。昏暗大理石长廊内，身穿鲜红刺绣中式喜服、红丝带束发髻的诺诺脚踩红漆皮踝靴，双手紧握两根粗壮破拆镀锌钢管背水迎敌，金属火花与飞羽在冷冽侧逆光中炸裂飞舞。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, tense wide action shot inside a dimly lit marble wedding hall corridor under swarming pale winged humanoid silhouettes. A striking 21-year-old Chinese actress portraying Nono, with sleek dark burgundy hair tied in a taut bun with a crimson silk ribbon and fierce wine-red tinted eyes, wears an embroidered crimson Chinese bridal dress and red patent ankle boots, standing in defiant combat stance dual-wielding two heavy galvanized steel demolition pipes like twin blades. Practical sparks, shattered glass, and drifting pale feathers erupt in moody high-contrast volumetric lighting, authentic fabric and wet marble reflections, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 深紫套裙正式定妆剧照
* `images/portrait-casual.png`（`2:3`）— 棒球帽+白背心+蓝条纹短袖+牛仔裤+紫色慢跑鞋日常装
* `images/turnaround.png`（`16:9`）— 深紫套裙与 10cm 玛丽珍高跟鞋三视图全身参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪特写表情表
* `images/storyboard-01.png`（`21:9`）— 放映厅逆光推门“天使之门”名场面宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅱ》婚庆大厦大红喜服双铁管战斗宽银幕分镜

## 四、全书 14 套原著造型视觉速查（龙族Ⅰ–Ⅳ）

| 卷次 | 造型名称 | 核心服饰与发型锚点 | 关键配饰 / 武器 |
| :--- | :--- | :--- | :--- |
| 龙族Ⅰ | 初遇日常运动装 | 棒球帽 + 白背心 + 蓝竖条纹短袖 + 贴身牛仔裤 + 紫暗纹慢跑鞋 | 大墨镜、银四叶草耳坠、银嵌钻欧米茄表 |
| 龙族Ⅰ | 天使降临深紫套裙 | 顺直暗红长发 + 深紫套裙 + 月白丝绸衬衣 + 紫丝袜 + 10cm 紫金玛丽珍 | 黄金嵌紫晶定制首饰、雨夜黑伞 |
| 龙族Ⅰ | 自由一日深红作战服 | 深红色作战服 + 高束马尾 | 四叶草耳钉、腰间柯尔特手枪 |
| 龙族Ⅰ | 3E 考试混搭监考装 | 牛仔裤 + 紫金色玛丽珍高跟鞋 | 坐讲桌晃腿监考 |
| 龙族Ⅰ | 卡塞尔学院校服裙 | 深绿学院西装校服裙 | 银色世界树校徽 |
| 龙族Ⅰ | 三峡深潜 / 火红比基尼 | 重型密封潜水服；脱下后内着火红色三点式比基尼 | 水中如海藻散开的暗红长发 |
| 龙族Ⅰ | 尾声病愈热裤装 | 紧身白 T 恤 + 热裤 + 绷带纱布 | 四叶草耳坠、金色包装情人节巧克力 |
| 龙族Ⅱ | 温泉白泳衣 & 昆明湖夜泳 | 白色露肩泳衣（胸口留三峡伤疤）；长衣长裤脱袜夜泳 | 纯银四叶草耳坠 |
| 龙族Ⅱ | 学术妞 / 街巷私服 | 黑胶框眼镜 / 棒球帽牛仔裤吹泡泡糖 / 吧台披发 | 随场景切换 |
| 龙族Ⅱ | 中式大红喜服战斗装 | 鲜红中式喜服 + 红丝带束发髻 + 红漆皮踝靴 | 双持粗破拆钢管（逃出后披警用大衣） |
| 龙族Ⅲ | 旧影集造型 | 印度纱丽 / 雨夜湿透红裙 / 黑色芭蕾黑天鹅纱裙 | 私人相册留存 |
| 龙族Ⅳ | 马耳他淑媛学院系列 | 银簪盘发留 C 形长鬓角 + 白露背夏礼服 / 白沙滩裙 / 白芭蕾纱裙 / 围裙 / 超薄蕾丝睡袍 | 海藻风信子檀木香、白泳衣打底 |
| 龙族Ⅳ | 仕兰校服 & 高架雨夜战 | 白细羊毛罩衫（仕兰校徽）+ 红格子短裙 + 黑长袜 + 方口皮鞋（开战束高马尾） | 双持沙漠之鹰 / 双短弧刀 |
| 龙族Ⅳ | 全红机车皮衣雨战装 | 深红短皮衣 + 高领白衬衫 + 深红修身长裤 + 高筒雨靴 + 深红马尾 | 大伞、沙漠之鹰、双短弧刀 |
