# 矢吹樱 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`玄黑` / `樱粉` / `冷银`
* **核心意象符号**：高马尾黑西装平光镜、特细纤维金属丝连身忍者内甲、≤30 克涂毒银蝶飞刃、卧底“绪方圆”与陶瓷小猫骨灰罐、东京塔 250 米塔尖避雷针
* **身高比例与演员选角锚点**：实拍选角身高定标约 **172 cm**（日本女性中罕见的高挑修长，体重严格控制在 **≤ 50 kg**，穿短靴约 **176 cm**）；肤色素白如雪近乎毫无血色，眼瞳隐约泛冷蓝色，平时束利落漆黑高马尾、戴细框无度数平光眼镜、全身不戴任何首饰，掌心因自幼握刀而微显粗糙。
* **英文短视觉锁（`short_anchor_en`）**：`Tall, slender, snow-pale Japanese actress (172cm under 50kg lithe ninja build, high crisp black ponytail, thin-rimmed clear non-prescription glasses, faint cool-blue tint in dark eyes, zero jewelry), wearing a sharp tailored black pantsuit and open long black trench coat over a sleek dark metallic-weave ninja stealth undersuit, with <=30g poisoned silver butterfly throwing blades floating in subtle 20-meter wind currents.`
* **视觉红线**：严禁佩戴耳环项链等首饰；必须维持 ≤ 50 kg 纤细干练体型与高马尾细框镜冷艳秘书质感；飞刃薄如蝉翼（≤30 克），不可放大成奇幻大刀；全篇保持 35mm 真人电影实拍美学，绝无动画或数字插画笔触。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 东京暴雨霓虹夜实拍七分身剧照。身高修长纤瘦、肤色冷白的日本女忍者助理束起漆黑高马尾、佩戴黑色细框平光眼镜，身穿剪裁极利落的黑色西装套裤与敞开黑风衣，微露内层紧贴肌肤的特细纤维金属丝忍者内甲；十余枚薄如蝉翼（≤30 克）的涂毒银色蝴蝶飞刃在身周 20 米微风气流中悬停绕指飞舞。

```text
Prestige Japanese live-action neo-noir action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A tall, slender, snow-pale young Japanese actress in her early 20s (Yabuki Sakura, 172cm under 50kg lithe frame) with a sleek high black ponytail, thin-rimmed clear non-prescription glasses, faint cool-blue tint in calm dark eyes, and zero jewelry. Wearing a sharp tailored black pantsuit and open long black trench coat layered cleanly over a dark metallic-weave stealth ninja undersuit visible at the collarbone. Dozens of razor-thin, featherweight (under 30g) poisoned silver butterfly throwing blades hover realistically in swirling practical wind currents around her fingertips, catching cold plum-blossom moonlight and wet Tokyo alley neon reflections, authentic wool tailoring and fine metal-mesh texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### A2. 卧底少女“绪方圆”差分剧照（建议比例 `--ar 2:3`）

* **画面锚点**：《龙族Ⅲ·上》日本电车站台薄雾实拍差分。披肩长发别着一只不起眼的小猫发饰，化作十八岁自闭症高中少女“绪方圆”，身穿日系深蓝校服短裙与白色袜套（裙下隐蔽贴身甲胄），怀中小心翼翼抱着装有虚构小猫“小黏”骨灰的手工素陶罐，眼神清澈微怯。

```text
Prestige Japanese live-action suspense drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. The same snow-pale Japanese actress disguised as an 18-year-old shy high-school girl (Ogata Madoka), loose shoulder-length black hair with a tiny cat hairpin, wearing a modest navy Japanese school uniform pleated skirt and white leg warmers over hidden dark stealth layer, delicately cradling a handmade matte ceramic cat-shaped ash urn in both hands on a misty rural Japanese train platform at dawn. Fragile, quiet expression with tear-bright eyes, subtle Iwai-style cool nostalgic film palette, authentic fabric and unglazed ceramic texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚深灰中性幕布实拍三视图与四态情绪特写参考（正面/侧面/背面黑西装长风衣、贴身金属丝忍者内甲与“绪方圆”校服造型 + 四组核心表情：冷面精准女助理、“绪方圆”含泪怯意、极乐馆敷药耳根泛红羞怯、东京塔暴雨含笑鞠躬告别）。

```text
Live-action film costume and expression reference sheet for the same tall slender snow-pale Japanese actress (172cm, high black ponytail, thin-rimmed clear glasses), shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views wearing the sharp black pantsuit over metallic-weave ninja undersuit plus the Ogata Madoka school uniform disguise with ceramic cat urn; right half shows four close-up headshots: stoic composed secretary gaze behind glasses, fragile tearful Ogata Madoka teenage disguise, rare flustered pale-cheek blush of hidden tenderness, and serene storm-drenched farewell smile. Clean cinema studio lighting, authentic suiting and stealth mesh weave, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：东京塔 250 米·最后的鞠躬（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：暴雨夜高耸入云的东京塔 250 米高空避雷针钢架顶端。浑身沾满源稚生皇血与暴雨的矢吹樱长发散乱狂舞、黑色风衣猎猎翻飞，握着打空子弹的银色“西部守望”左轮，无视四周扑咬而来的狰狞死侍阴影，朝向远处摩天大楼天台狙击点深深按膝鞠躬、含笑唇语道出 `ありがとうございます`，随即张开双臂坠向万丈东京霓虹灯火。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens high atop the storm-lashed 250-meter steel spire and lightning-rod truss of Tokyo Tower at night. Wounded and soaked in torrential rain and crimson blood, black-suited Yabuki Sakura stands balanced on the narrow wet steel girder with her long black hair and trench coat whipping violently in the gale, an unbranded silver heavy revolver in one hand. Surrounded by lunging monstrous reptilian silhouettes, she bends forward in a graceful, dignified Japanese farewell bow toward a distant skyscraper rooftop, wearing a serene liberated smile as she whispers thank you before falling backward into the vast glowing neon Tokyo sea of clouds far below. Practical wind and torrential rain spray, cold steel storm lighting clashing with distant warm orange city bokeh, authentic stunt harness framing, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 高马尾黑西装内衬金属丝内甲操控 ≤30g 银蝶飞刃定妆剧照
* `images/portrait-ogata-madoka.png`（`2:3`）— 列车卧底“绪方圆”校服抱陶猫骨灰罐差分剧照
* `images/turnaround.png`（`16:9`）— 黑西装忍者内甲与“绪方圆”校服三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 东京塔 250 米塔尖暴雨含笑鞠躬殉道宽银幕分镜
