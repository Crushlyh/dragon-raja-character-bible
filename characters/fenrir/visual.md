# 芬里厄（Fenrisulfr） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa 65 50mm 电影质感生物特效剧照 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`青黑` / `熔金` / `赤铜`
* **核心意象符号**：半石化岩壁巨龙躯（全长约 30–40 米）、18 吋老式彩色电视机、蓝色薯片袋、复古橘子汽水瓶盖、指南针、言灵·湿婆业舞
* **体量比例与生物特效选角锚点**：非人形太古巨龙，全长约 **30–40 米**（`height_cm: null`，`scale_note: "太古巨龙全长约30–40米"`）；体型庞大如座头鲸，全身披覆开合时带有金属质感碰撞声的青黑色铁鳞，双瞳为随情绪剧烈收缩的**熔金色竖瞳**，颌骨可呈巨蟒般 180 度极限张开；后半身自脊椎起彻底石化与地下铁库山壁融为一体，衬以身前一台发出微光的 18 吋老式 CRT 电视与人类小物件，形成极具电影荒诞孤寂感的神兽反差。
* **英文短视觉锁（`short_anchor_en`）**：`35-meter slate-black iron-scaled ancient dragon Fenrir (half-petrified lower torso fused into subterranean Beijing subway cave rock, vertical molten-gold slit cat-pupils), resting beside a glowing 18-inch vintage CRT TV, blue chip bag, compass, and scattered retro orange-soda bottle caps.`
* **视觉红线**：严禁欧美奇幻廉价红龙/呆板蜥蜴质感；必须保留半身石化融入山壁的宗教祭坛式构图与身边老式电视、瓶盖等孤独细节；严禁任何二维卡通或CG渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 巨龙角色实拍概念剧照（尼伯龙根王座）（建议比例 `--ar 16:9`）

* **画面锚点**：潮湿幽暗的北京地下 000 号废弃军用铁库尽头，一条长达 35 米、身披青黑色金属铁鳞的太古巨龙，其后半身自脊椎起已化作灰黑磐石与山洞岩壁长成一体；它温顺又孤独地将生有角质骨突的庞大龙首轻轻伏在水泥月台边，熔金色竖瞳像巨型猫科一样天真又寂寞地盯着眼前发着雪花蓝光的 **18 吋老式彩色电视机**，爪旁散落着一袋蓝色薯片、指针乱转的指南针与几十枚复古橘子汽水铁皮瓶盖。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with 50mm cinema prime lens, photorealistic Hollywood creature-VFX inside a colossal damp subterranean concrete military subway cavern. A 35-meter slate-black iron-scaled ancient dragon (Fenrir) with serpentine horned neck and lower body half-petrified and fused seamlessly into ancient cave rock walls gently rests his massive chin near a tiny flickering 18-inch vintage CRT television on the platform floor, surrounded by a plain blue potato-chip bag, a brass spinning compass, and scattered embossed orange-soda bottle caps. His bright vertical molten-gold slit pupils glow with childlike innocence and profound subterranean loneliness. Moody damp cyan cavern mist contrasted with warm snowy CRT screen glow illuminating dark metallic scales, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 巨龙体貌比例与局部结构参考（建议比例 `--ar 16:9`）

* **画面锚点**：实拍特效级巨龙多角度比例参考卡与四向头面部情绪切片（呆萌盯电视竖瞳微圆 / 受惊挥翼护住小破烂 / 失明流血空洞眼眶怒啸 / 死神海拉腾空展开巨翼）。

```text
Live-action Hollywood creature-VFX production turnaround and expression sheet shot on ARRI Alexa 65 with 50mm lens, neutral dark subterranean slate background. Left side: three-angle full-scale proportion chart of the 35-meter slate-black iron-scaled half-petrified dragon showing 180-degree python-like jaw hinges, massive clawed forelimbs, and giant folded obsidian wings against a tiny 1.7m human silhouette scale bar. Right side: four close-up VFX head studies: 1. curious wide molten-gold cat-slit eyes staring at TV static, 2. panicked pupil-narrowed flinch shielding bottle caps, 3. blinded blood-stained empty sockets roaring in grief, 4. raging Death Goddess Hela golden fire reflections across metallic snout scales. Subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：死神海拉·湿婆业舞（建议比例 `--ar 21:9`）

* **画面锚点**：崩塌中的北京地下 000 号尼伯龙根穹顶下，吞入妹妹却不忍咬碎的芬里厄撕裂岩壁枷锁腾空振翅，以“死神海拉”之姿旋转起舞释放灭世言灵“湿婆业舞”——漫天熔金火海、拧成螺旋的烧红地铁铁轨与化作光雨的骨鸟狂乱翻涌，背负“七宗罪”大剑的少年路明非逆光跃入火海迎击。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, apocalyptic wide shot inside a collapsing subterranean Nibelungen vault. A colossal 35-meter winged slate-black iron-scaled dragon fused into Death Goddess Hela tears free from stone and dances suspended midair like an ancient temple deity, unleashing Shiva's Dance—blinding molten-gold firestorms, glowing crimson-hot twisted subway steel rails, and thousands of white bone-birds dissolving into golden ash—while a tiny glowing-eyed teenage boy dragging an enormous bronze greatsword leaps upward through the inferno. Massive IMAX-scale depth, practical fire-and-debris VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成概念剧照、生物比例参考、情绪表情切片与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 尼伯龙根尽头半石化巨龙守着 18 吋老电视与瓶盖实拍剧照
* `images/turnaround.png`（`16:9`）— 35 米巨龙结构比例尺与人类同框对比参考图
* `images/expression-sheet.png`（`16:9`）— 巨龙竖瞳呆萌、受惊与失明悲恸情绪切片参考
* `images/storyboard-01.png`（`21:9`）— 死神海拉腾空释放湿婆业舞宽银幕剧照
