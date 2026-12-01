# 万博倩 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`隧道水泥灰` / `短裙象牙白` / `筹码暗金` / `钨丝灯暖黄`
* **核心意象符号**：1977年“福寿岭站”残破绿瓷砖月台、白色短裙与黑色丝袜、暗金筹码与“3、4”扑克牌、黑隧道中奔跑的白裙独角兽剪影
* **身高比例与选角锚点**：实拍选角约 **166cm**（穿低跟鞋约 **170cm**）23 岁清秀却因被困地铁半月而显得干瘦苍白的中国女演员；锁骨微凸、脸颊微凹、穿白色短裙与透肉丝袜显出如秀场超模般极细小腿，眼神从疲惫戒备转为临别含笑时的妩媚温柔。
* **英文短视觉锁（Short Anchor）**：`Wan Boqian (real-life 23yo 166cm Chinese female Executive Bureau specialist actress, gaunt and pale from half a month trapped underground yet retaining striking delicate charm, tousled shoulder-length black hair, wearing a dusty fitted dark jacket over a crisp white short skirt and sheer black stockings at a shadowy 1977 subway platform).`
* **视觉红线（DON'T）**：严禁穿重甲或持大刀；严禁画成圆润健康、浓妆艳抹模样；必须保留“白色短裙 + 丝袜 + 历经半月饥饿后的瘦削感与妩媚笑意”；全套严格锁定 35mm 真人实拍电影质感，绝无二次元动漫、插画、厚涂或 3D CG 笔触。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`ARRI Alexa Mini LF + 85mm f/1.4 Cooke` 1977 年残旧北京地铁站“福寿岭站”实拍中景人像。绿瓷砖斑驳脱落的水泥月台边，头顶一盏结满蛛网的老式白炽灯洒下微弱暖黄光晕；23 岁中国女演员微侧身立于幽暗牌桌旁，面容干瘦苍白却双眸晶亮带着一丝洒脱妩媚的微笑，身穿微旧深色短外套、白色短裙与丝袜，手指轻轻按在两张扣着的扑克暗牌和暗金色筹码堆上。

```text
Prestige Chinese urban dark-fantasy live-action drama still, cinematic medium portrait from thighs up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens inside a derelict 1977 Beijing subway station platform with peeling whitewash walls and aged green ceramic tiles beneath a single dusty cobwebbed tungsten bulb. A 23-year-old 166cm Chinese actress portraying Wan Boqian, gaunt and pale from weeks trapped underground yet radiating sudden quiet poise and delicate charm, tousled shoulder-length dark hair framing hollow cheekbones and bright intelligent dark eyes curving into a serene faint smile. She wears a weathered fitted dark jacket over a crisp white short skirt and sheer black stockings, one slender hand resting over two face-down playing cards and a stack of dull-gold chips on a battered table. Moody low-key tungsten overhead light against cold concrete shadows, authentic fabric and skin pore texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款 23 岁中国女演员面容与超模般纤细身材，在中性深灰摄影棚中横向排布正面/侧面/背面三视图（深色短外套、白色短裙、丝袜与纤细小腿比例）以及四联情绪特写（被误认男鬼时恼怒护衣、目送恋人自我牺牲时含泪紧绷、盲推全部筹码后轻笑妩媚、微侧回眸嘱咐“别在原地等哦”）。

```text
Live-action film costume turnaround and 2x2 expression contact sheet of the exact same 23yo Chinese actress from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral dark-slate studio backdrop. Left half shows full front, side profile, and back tailoring turnaround highlighting her slender gaunt build, fitted dark jacket, white short skirt, sheer black stockings, and low-heeled shoes; right half shows four close-up emotional expressions: feisty defensive glare clutching her collar, silent glistening tears watching a loved one sacrifice himself, serene alluring half-smile pushing all poker chips forward without checking her cards, and a gentle backward glance of warm encouragement before stepping into darkness. Authentic skin texture and cotton wool detail, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：扣牌盲推 `Show hand` 与奔入黑隧道的白色裙影（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》福寿岭站赌桌死局实拍宽银幕分镜。昏暗蛛网白炽灯下，万博倩毫不犹豫地扣住未翻看的“3、4”暗牌将所有暗金筹码推向桌心，对面是九颗骷髅头蛇颈骨扭动、眼眶冒着暗金微光的悚然骨骸荷官与满桌铁皮瓶盖；她干瘦苍白的脸上却漾开温暖微光，仿佛准备起身奔入后方看不到尽头的漆黑地铁隧道。

```text
Live-action dark-fantasy thriller blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on a gritty 1977 abandoned underground subway platform lit by a single swaying cobwebbed tungsten lamp. At a weathered poker table, gaunt 23yo Wan Boqian in her dark jacket and white short skirt calmly pushes every last dull-gold chip forward without peeking at her two face-down cards, a soft glowing smile warming her hollow cheeks as she prepares to walk back into the endless pitch-black train tunnel behind her. Across the table in shadowy practical light, a terrifying nine-skulled skeletal dealer with faint golden ember eyes hovers hungrily over scattered vintage crimped orange-soda bottle caps and playing cards. Stark chiaroscuro shadows, swirling subway dust, authentic horror-meets-tenderness cinematography, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 福寿岭站赌桌旁白短裙丝袜主定妆剧照（2:3）
* `images/turnaround.png` — 干瘦体态与短裙丝袜三视图参考（16:9）
* `images/expression-sheet.png` — 四态核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 盲推全筹码对峙九头荷官宽银幕分镜（21:9）
