# 樱井小暮 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`妃红` / `金绣` / `深紫`
* **核心意象符号**：十二重妃红紫金刺绣“十二单”和服、现代白色细高跟鞋、大阪极乐馆火海与水晶吊灯、深紫色“莫洛托夫鸡尾酒”药剂瓶
* **身高比例与演员选角锚点**：实拍选角身高定标约 **168 cm**（踏白色细高跟鞋约 **178 cm**，原著未明示具体厘米数值，按高挑曼妙、倾城绝色之 24 岁日本女性基准定标）；肌肤素白娇嫩如雪，乌黑长发高绾斜插一支山桃花，兼具京派艺伎老板娘的妖娆柔媚与赴死瞬间的孤绝冷艳。
* **英文短视觉锁（`short_anchor_en`）**：`Tragically alluring 24-year-old porcelain-pale Japanese actress (168cm tall slender hourglass figure, glossy jet-black hair pinned up with a mountain peach blossom hairpin, seductive sorrowful dark eyes), wearing an opulent twelve-layered crimson-purple-and-gold embroidered Junihitoe royal kimono unexpectedly paired with sleek modern white stiletto high heels, holding a glowing deep-purple glass serum vial.`
* **视觉红线**：必须保留**“十二单礼服 + 白色现代高跟鞋”**的冲突错位造型；十二单须呈现真实沉重的丝绸刺绣层叠质感；全篇严守 35mm 真人实拍电影美学，绝无动画或手绘插画笔触。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 烈焰初起的大阪极乐馆大厅实拍七分身剧照。素白娇美的 24 岁日本女子盘起黑发斜插山桃花，身披十二重妃红紫金云霞刺绣“十二单”宫廷和服、后领微低，繁复锦缎裙摆下意外踏着现代白色细高跟鞋；一手执白鞘长刀，一手举起透出深紫幽光的玻璃进化药针剂，在上方璀璨水晶大吊灯与漫天火星映照下露出既妩媚又解脱的微笑。

```text
Prestige Japanese live-action dark-fantasy drama still, cinematic medium-full portrait from mid-shin up showing her shoes, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A tragically alluring 24-year-old porcelain-pale Japanese actress (Sakurai Komure, 168cm slender graceful build) with glossy jet-black hair pinned in an updo with a delicate mountain peach blossom hairpin, wearing an opulent, museum-grade twelve-layered crimson, deep-purple, and gold-embroidered silk Junihitoe court kimono unexpectedly paired with sleek modern white stiletto high heels visible beneath the heavy layered hems. Holding a glowing deep-purple glass serum vial in one delicate hand and a white-sheathed katana in the other. Standing inside the burning Osaka Gokurakukan banquet hall beneath a dazzling ornate crystal chandelier and blazing crimson cedar rafters, fluttering embers and burning banknotes drifting through the warm amber firelight, bittersweet ecstatic farewell smile, authentic heavy silk brocade weave and luminous pale skin pores, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### A2. 极乐馆黑衣经理差分剧照（建议比例 `--ar 2:3`）

* **画面锚点**：《龙族Ⅲ·上》极乐馆赌场走廊实拍差分。发髻高耸、身着刻意保守却剪裁极贴身的黑色职业西装套裙，掌心捧着盛放彩虹玻璃药剂的暗红檀木盒，宛如微冰甜酒般温柔而危险。

```text
Prestige Japanese live-action neo-noir crime thriller still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. The same 24-year-old porcelain-pale Japanese actress with sleek high black updo and poised alluring gaze, wearing a severely conservative yet razor-sharp tailored jet-black business skirt suit and crisp ivory blouse, holding a dark rosewood box containing iridescent glass serum vials in a dimly lit luxury Osaka underground casino corridor lined with warm amber paper lanterns and dark lacquered wood, silky mysterious hostess smile, authentic wool suiting and natural skin texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚深灰中性幕布实拍三视图与四态核心情绪特写（正面/侧面/背面十二单配白色细高跟鞋与黑色职业套裙造型 + 四组表情：赌场红狐媚笑、和室赤足卑微顺从、对镜龙化落泪、临终腿边狐猫般快活微笑）。

```text
Live-action film costume and expression reference sheet for the same 24-year-old porcelain-pale Japanese actress (168cm slender build, black hair with mountain peach blossom pin), shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views wearing the opulent twelve-layered crimson-gold Junihitoe kimono paired with modern white high heels plus the sleek black skirt suit; right half shows four close-up headshots: silky seductive casino hostess smile, softly lowered submissive devotion, tearful anguished gaze seeing purple veins creep up her pale neck, and serene blissful catlike final smile. Clean cinema studio lighting, authentic layered silk brocade and skin detail, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：极乐馆火海·十二单之舞（龙族Ⅲ中）（建议比例 `--ar 21:9`）

* **镜头设计**：大阪极乐馆主殿轰然坍塌的烈焰炼狱。上方巨型水晶吊灯在滚滚浓烟中火光四溅，燃着的万元大钞化作火焰蝴蝶漫天飞舞；樱井小暮的十二单妃红金绣彩袖在气浪中如火凤舒展、白色细高跟鞋踏碎焦木，手提白鞘出鞘长刀迎向对面手持幽蓝名刀“蜘蛛切”的源稚生，绝望却如释重负地微笑赴死。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside the roaring inferno of the collapsing Osaka Gokurakukan palace hall. An ornate crystal chandelier blazes overhead amidst falling burning cedar beams while thousands of ignited banknotes swirl through the hot air like fiery moths. Sakurai Komure stands illuminated by towering orange practical flames, her twelve-layered crimson, purple, and gold Junihitoe kimono sleeves flaring dramatically like phoenix wings above sleek white stiletto heels as she raises her katana with a bittersweet, liberated smile opposite dark-coated Minamoto Chisei holding the gleaming blade Onikiri. Epic theatrical contrast between raging amber firelight and cool blue steel reflections, authentic stunt fire choreography and floating ash, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 十二单礼服配白高跟鞋与深紫药剂瓶极乐馆定妆剧照
* `images/portrait-manager.png`（`2:3`）— 极乐馆黑西装套裙老板娘捧檀木盒差分剧照
* `images/turnaround.png`（`16:9`）— 十二单配白高跟鞋与黑套裙三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 大阪极乐馆水晶吊灯火海盛装赴死宽银幕分镜
