# 苏恩曦 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`奶白` / `水洗蓝` / `香槟金` / `暗夜青光`
* **核心意象符号**：无商标充气薯片袋、黑胶框眼镜、白衬衫牛仔裤夹脚拖、加密指挥耳麦、双联彭博风金融行情屏与导弹火海
* **身高比例与演员选角锚点**：选角锁定 26–28 岁（二十余岁）清丽灵动、接地气又自带老贵族慵懒气场的中国女演员，赤足身高约 `168cm`；微卷栗色长发自然披散遮住半侧脸颊，鼻梁架一副标志性黑色胶框眼镜；既演得出缩在沙发啃薯片的娇俏懒散，又镇得住高崖夜雨与百亿谈判桌。
* **英文短视觉锁（`short_anchor_en`）**：`Su Enxi (real-life pretty grounded Chinese woman in her late 20s, ~168cm, chestnut-brown long wavy hair shading half her face, black horn-rimmed glasses, wearing an oversized loose white cotton shirt, washed blue jeans and flat flip-flops or plush marble-suite bathrobe, holding a plain unbranded potato chip bag beside dual glowing financial monitors and a sleek comms headset)`
* **视觉红线**：严禁摘掉日常黑胶框眼镜；严禁使用悬浮魔法光环代替真实双联金融显示器与卫星控制屏；严禁薯片袋出现真实商业品牌 LOGO；严禁任何非真人胶片实拍渲染质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照：操盘手居家常服（建议比例 `--ar 2:3`）

* **画面锚点**：热海黑石官邸奢华昏暗的指挥书房内，28 岁左右清秀聪慧的中国女性戴黑胶框眼镜、栗色长发随意垂落半遮脸颊，穿着宽松白衬衫、水洗蓝牛仔裤与平底夹脚拖盘腿坐在深棕真皮扶手椅上，一手抓着纯色充气薯片袋、头戴轻巧单耳指挥耳麦，身旁双联高清金融行情屏幕与远海卫星追踪图映出幽蓝与香槟金光晕。

```text
Prestige Chinese urban-fantasy live-action cinema still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A poised, charmingly bright 26-year-old Chinese leading actress portraying Su Enxi: smooth luminous porcelain skin, loose softly tousled chestnut-brown wavy long hair draping naturally past one cheek, chic classic black horn-rimmed glasses, a sleek discreet single-ear wireless comms earpiece, and a sly relaxed lazy-heiress half-smile blending homebody comfort with quiet billionaire command. Wearing an oversized crisp white cotton button-down shirt with rolled cuffs and faded washed-blue jeans, lounging comfortably half-turned in a dark brown leather armchair inside a dimly lit cliffside mansion command study, casually holding one plain unbranded matte-foil potato chip bag in one hand, strictly waist-up framing with no feet or slippers in frame. Softly blurred dual financial candlestick trading monitors and warm tungsten desk lamp behind her, rich film contrast, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### A2. 豪华泡泡浴套房指挥造型（建议比例 `--ar 2:3`）

* **画面锚点**：芝加哥豪华酒店大理石烛光浴室中，刚出浴的她裹着奢华绒边白色浴袍、白毛巾盘起湿发、戴着黑胶框眼镜与单耳加密耳麦，端坐大理石浴缸边抓着薯片袋盯紧手边双联金融数据与加密笔记本电脑，神情慵懒却锐利。

```text
Prestige Chinese urban-fantasy drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. The same pretty late-20s Chinese woman with black horn-rimmed glasses and wet hair wrapped in a crisp white cotton bath towel, wearing a plush fur-trimmed silk bathrobe beside a steaming candlelit marble bubble-bath tub in a luxury hotel suite. She wears a compact tactical comms headset, holds a plain unbranded potato chip bag, and leans near dual glowing financial market screens and a sleek open laptop on a marble side table. Warm candlelit reflections on wet marble and bubbles, relaxed knowing half-smile, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位实拍中国女演员的白衬衫牛仔裤三视图与四格核心连戏微表情参考（吃薯片狡黠坏笑、“黑金天鹅”冷峻统帅令、惊闻龙王失控薯片跌落瞬间、清晨割腕救麻衣后持枪守望的惨白温柔）。

```text
Live-action film production character turnaround and expression reference sheet for the same pretty late-20s Chinese woman wearing her oversized white cotton shirt, washed blue jeans, flat flip-flops, black horn-rimmed glasses, and comms headset, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral matte warm-grey studio backdrop. Left half displays full-body front, side profile, and back turnaround views holding a plain foil potato chip bag. Right half displays a 2x2 close-up emotional continuity grid: (1) lazy playful chip-munching smirk with chestnut hair over one cheek, (2) icy commanding Black Swan financial empire gaze issuing a 500-million-dollar order, (3) shocked wide-eyed panic dropping chips during a sudden dragon crisis, (4) pale tear-held tender vigilance pointing a compact black pistol while guarding a wounded friend. Soft natural studio lighting, authentic skin texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：黑石官邸·风暴夜战斧导弹洗地（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ·中》热海黑石官邸暴雨高崖实拍长镜。狂风暴雨的海崖玻璃落地窗前，披着轻薄丝绸浴袍、鼻梁架黑胶框眼镜的苏恩曦一手端着微温陶瓷茶杯、另一手淡定持加密手机按下“0”键，窗外海平线乌云裂开，上百枚巡航导弹拖曳炽烈尾焰扑向下方海岸尸守群。

```text
Live-action dark-fantasy thriller blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a dark glass-walled cliffside mansion overlooking a raging stormy night ocean. In the foreground, the pretty late-20s Chinese woman wearing black horn-rimmed glasses and a thin wind-blown silk bathrobe stands calmly beside the rain-lashed floor-to-ceiling glass, holding a warm ceramic teacup in one hand and an encrypted windproof phone in the other, chestnut hair framing her poised face. Outside across the lightning-lit dark sea horizon, dozens of real-scale tactical cruise missiles streak downward through storm clouds with blazing orange rocket plumes to detonate across the monster-infested beach below. Cyan dashboard glow contrasting with distant orange fireball flashes and wet glass reflections, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成实拍定妆剧照、三视图、表情表与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 黑胶框眼镜白衬衫牛仔裤夹脚拖吃薯片操盘手实拍剧照
* `images/portrait-bubble-bath.png`（`2:3`）— 豪华泡泡浴套房绒边浴袍耳麦指挥实拍剧照
* `images/turnaround.png`（`16:9`）— 真人演员三视图与四态核心微表情连戏参考表
* `images/expression-sheet.png`（`16:9`）— 核心微表情高清特写对照参考表
* `images/storyboard-01.png`（`21:9`）— 黑石官邸玻璃窗前持茶杯观战斧导弹洗地宽银幕分镜
