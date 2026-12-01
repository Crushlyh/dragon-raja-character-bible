# 陈墨瞳（诺诺） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`葡萄酒红` / `深紫` / `银白` / `火焰红`
* **核心意象符号**：10cm 紫金玛丽珍高跟鞋、无标火焰红意式 V12 双门超跑、纯银嵌钻四叶草耳坠、极客风跑路小闹钟
* **身高比例与演员选角锚点**：**20 岁（《龙族Ⅳ》22 岁）｜ 赤足 170cm / 穿 10cm 高跟鞋 180cm ｜ 49kg（B34-W24-H34）**；按轰动卡塞尔学院的校花级正宗 **19–20 岁大二女生主角** 选角，柯达 250D 35mm 电影胶片直出（象牙暖调自然真实肌理与细腻可见毛孔、零美颜磨皮滤镜），严格呈现原著**希腊雕塑般立体清瘦鹅蛋瓜子小脸（绝非宽圆扁平大饼脸）**、利落纤细下颌线与直挺鼻梁，眼角眉梢兼具小狐狸般的冷俏妩媚与睥睨锋芒；略带男孩气修长眉形、**顺直葡萄酒暗红长发（绝非大波浪）**、**罕见偏暗红锐利瞳孔**。
* **角色一致性锚点**：170cm/49kg 纤瘦正宗 19–20 岁校花少女（希腊雕塑般立体小脸 + 35mm 胶片真实肤质、零美颜滤镜）+ 顺直微垂葡萄酒暗红长发（绝非大波浪）+ 偏暗红狐狸眼 + 略带男孩气修眉 + 窄肩修身深紫套裙 + 10cm 紫金玛丽珍高跟鞋 + 黄金嵌紫晶首饰 + 银色嵌钻四叶草耳坠
* **英文短视觉锁（`short_anchor_en`）**：`Nono / Chen Motong (real-life breathtaking 19-to-20yo 170cm 49kg slender Chinese sophomore college lead actress photographed on unretouched 35mm cinema film, narrow three-dimensional Greek-sculpture oval-V face with razor-slim tapered jawline and high straight nose bridge, natural ivory-warm skin with visible fine pores and zero beauty filter, glossy pin-straight deep burgundy wine-red long hair, crisp slightly boyish eyebrows, striking fox-like upturned dark wine-red tinted eyes and cool teasing little-witch smirk, slim narrow-shouldered tailored dark purple wool skirt suit, moon-white silk blouse, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels)`
* **视觉红线（DON'T）**：严禁宽圆扁平大饼脸、肥厚下颌与浮肿脸颊（必须保持狭长立体骨相）；严禁美颜磨皮滤镜、冷白塑料网红假面感或厚重粉底；严禁 26–30 岁成熟职场老气面相、黑眼圈法令纹与厚垫肩宽西装；常态发丝严禁大波浪或明显卷发；严禁普通纯黑瞳或非光学荧光红瞳；严禁臃肿体型；严禁任何非真人影视实拍的平涂绘画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（正式套裙装 · 建议比例 `--ar 2:3`）

* **画面锚点**：正宗 19–20 岁高挑纤瘦校花级女大学生（170cm / 49kg / 柯达 Vision3 250D 35mm 黄金时刻电影胶片平视机位实拍、零美颜磨皮与真实自然毛孔），**希腊雕塑般立体窄瘦鹅蛋瓜子脸**（利落纤细下颌线、精致尖窄下巴、直挺细鼻梁、绝非宽圆大饼脸），略带男孩气的修长眉、自带自然卧蚕与罕见偏暗红狐狸感锐利瞳孔；**顺直梳理整齐的葡萄酒暗红长发**（完全顺直，绝非大波浪）；身着窄肩轻薄修身款深紫色职业套裙、微敞领月白色真丝衬衣、10 厘米紫金色玛丽珍高跟鞋，搭配黄金嵌紫晶定制项链、纯银嵌钻四叶草耳坠与银色纤细腕表，平视三七分侧面展现立体下颌线与冷俏狡黠的“红发小巫女”抿唇浅笑。

```text
Authentic 35mm theatrical cinema film still, medium portrait from waist to mid-thigh, shot on Kodak Vision3 250D film with ARRI Alexa Mini LF and 85mm f/1.4 Cooke cinema prime lens, eye-level camera angle, prestige Chinese theatrical film cinematography. A breathtakingly beautiful, campus-stopping real-life 19-to-20-year-old Chinese sophomore college lead actress (170cm, 49kg, ultra-slender narrow frame, slender graceful neck) portraying Chen Motong / Nono with exquisite three-dimensional Greek-sculpture East Asian facial beauty. Narrow, slender, finely chiseled oval-V face with a razor-clean slim tapered jawline, refined delicate narrow chin, high straight slender nose bridge, subtly sculpted brow bone and defined refined cheekbones—strictly slim sculptural bone structure with zero wide cheeks, zero flat round pancake face, and zero chubby jaw. Crisp slightly boyish straight-angled dark eyebrows, striking large fox-like upturned almond eyes with narrow double eyelids, clean rested bright under-eyes with subtle natural aegyo-sal, individual dark lashes, and rare deep dark burgundy wine-red tinted irises catching sharp golden dusk catchlights. Natural fair ivory-warm real human skin (canon ivory complexion, not bleached white) with realistic fine pores, delicate vellus hair catching side rim light, subtle natural sheen on the nose bridge, completely unretouched raw 35mm cinema skin texture with zero beauty filter and zero airbrushing. Poised in a candid eye-level three-quarter turn with her head angled slightly so her slim sculpted jawline is crisply defined, looking toward the camera with cool, proud, haughty little-fox allure and a subtle teasing closed-lip half-smirk. Neatly combed glossy pin-straight dark burgundy wine-red long hair falling smoothly along both sides of her narrow face and past her chest with a few wind-caught strands, completely straight with zero big curls or waves. Wearing a youthful ultra-slim narrow-shouldered tailored dark-purple wool blazer (no boxy padded shoulders) over a slightly unbuttoned moon-white silk blouse showing her delicate collarbones, fitted dark-purple skirt, custom gold-and-amethyst pendant necklace, sparkling sterling silver diamond four-leaf clover earrings, and slim silver wristwatch, standing candidly near a rooftop railing. Clean directional golden-hour twilight key light from 45 degrees camera-left creating sculptural 1:2.5 natural shadow modeling along the far side of her slim jaw and neck, warm sunset rim light grazing her straight burgundy hair against softly blurred city dusk bokeh, authentic wool and silk fabric grain, organic 35mm Kodak film grain, raw theatrical movie frame, no wide face, no round pancake face, no broad jaw, no puffy cheeks, no beauty filter, no skin smoothing, no mature 28-year-old corporate look, no wavy or curly hair, no waxy plastic skin, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### A2. 日常休闲定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：严格锁定新版 19–20 岁 35mm 胶片正式定妆同款希腊雕塑般立体窄瘦脸型与真实未经磨皮自然毛孔肤质（绝非宽圆脸、男孩气修眉、偏红狐狸眼眸与顺直暗红长发）；午后自然斜阳与树荫 1:2.5 反差光影下的素颜大学生朝气，头戴深色棒球帽，白色修身小背心外罩敞开浅蓝竖条纹短袖衬衫（领口挂大墨镜），贴身蓝牛仔裤，佩戴四叶草耳坠与银表，眼眸睫毛与真实肤质锐利对焦，背景林荫河畔与白槐花自然虚化。

```text
Keep the exact same breathtaking real-life 19-to-20-year-old Chinese college lead actress identity from <Picture 1>, strictly preserving her exact narrow sculpted Greek-sculpture oval-V face, razor-slim tapered jawline, refined narrow chin, high straight nose bridge, crisp slightly boyish eyebrows, striking fox-like upturned dark burgundy-tinted eyes, glossy pin-straight dark burgundy wine-red long hair (completely straight with no curls or waves), and completely unretouched raw 35mm film ivory-warm skin texture (visible fine pores, zero beauty filter or skin smoothing). Change her outfit, pose, and setting into an unretouched candid 35mm theatrical cinema film still from waist to mid-thigh, shot on Kodak Vision3 250D film with ARRI Alexa Mini LF and 85mm f/1.4 Cooke cinema prime lens at eye level: fresh minimal-makeup 19-to-20-year-old college beauty wearing a casual dark cotton baseball cap with her sleek straight dark burgundy hair framing her narrow sculpted cheeks and flowing over her shoulders, a plain fitted white cotton tank top layered under an unbuttoned light-blue vertical-striped short-sleeve shirt with dark sunglasses hooked casually on the neckline, fitted slim blue denim jeans, sterling silver diamond four-leaf clover earrings, and slim silver wristwatch. Caught candidly turning three-quarters at eye level with a cool teasing little-fox closed-lip half-smirk along a sun-dappled southern Chinese tree-lined riverside walkway; real directional late-afternoon sunlight sculpting natural 1:2.5 shadows across one side of her slim jaw, shallow depth of field at f/1.4 with razor-sharp focus locked strictly onto her eyes, crisp eyelashes, eyebrows, and fine natural facial skin pores while keeping the striped shirt folds, distant sunlit trees, stone river railing, and white locust blossoms noticeably softer out of focus in creamy bokeh around her, authentic cotton and denim, organic 35mm Kodak film grain, raw theatrical movie frame, no wide face, no round pancake face, no beauty filter, no skin smoothing, no wavy or curly hair, no waxy plastic skin, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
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
