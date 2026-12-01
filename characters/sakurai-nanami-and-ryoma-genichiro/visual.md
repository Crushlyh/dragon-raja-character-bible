# 樱井七海 & 龙马弦一郎 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 50mm / 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`深红镜框褐` / `留袖黑金` / `空佐军装橄榄灰`
* **核心意象符号**：深红色粗框眼镜与华贵“黑留袖”和服、怀剑（樱井七海）；航空自卫队一等空佐军装、纸烟与沾血岩石旁的对讲机（龙马弦一郎）
* **身高比例与演员选角锚点**：
  * **樱井七海（`sakurai-nanami-and-ryoma-genichiro:sakurai-nanami`）**：实拍选角约 **168 cm**（穿细高跟鞋约 **175 cm**，木屐约 **171 cm**），40 余岁风韵犹存、曲线火热的优雅日本女演员；常戴**深红色粗框眼镜**，微笑如十几岁少女般动人，穿保守套装裙、白色制服裙或黑留袖和服皆极具存在感。
  * **龙马弦一郎（`sakurai-nanami-and-ryoma-genichiro:ryoma-genichiro`）**：实拍选角约 **176 cm**（穿皮鞋/军靴约 **179 cm**），40 余岁敦实微带疲惫的中年日本男演员，头发梳理得十分精心，穿一丝不苟西装或一等空佐军装，透出默默扛责的中年稳重与沧桑。
* **英文短视觉锁（`short_anchor_en`）**：`Middle-aged Japanese Snake-Eight clan duo: Sakurai Nanami (168cm voluptuous yet poised 40s actress wearing signature thick dark-crimson framed glasses, youthful radiant smile, wearing conservative tailored skirt suit or luxurious Kurotomesode black kimono), beside Ryoma Genichiro (176cm sturdy weary-looking 40s Japanese officer with neatly combed hair in an immaculate dark suit or olive-grey air self-defense force colonel uniform holding a cigarette and radio).`
* **视觉红线**：樱井七海日常职场造型必戴深红粗框眼镜且绝不可走低俗媚俗路线；龙马弦一郎必须保留“中年上班族式倦容+一丝不苟发型+敦实可靠军官气质”；全篇保持 35mm 真人电影实拍美学，严禁任何非写实动画、手绘插画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 双人主定妆剧照（建议比例 `--ar 16:9`）

* **画面锚点**：`ARRI Alexa Mini LF + 50mm Cooke` 实拍源氏重工高空神道露台“醒神寺”朱红鸟居旁双人半身至膝上同框剧照。左侧樱井七海身穿剪裁保守却掩不住丰腴优雅曲线的白色制服裙套裙，戴醒目深红色粗框眼镜，神情从容冷艳；右侧龙马弦一郎身穿一丝不苟深色西装，发丝梳得一丝不苟却眼角带着克制疲惫，二人站在阴云东京天际线与枯山水前暗暗相守。

```text
Prestige Japanese live-action yakuza political thriller still, cinematic dual portrait from knees up, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens on an overcast high-rise rooftop Shinto shrine terrace overlooking Tokyo skyscrapers beside a vermilion torii gate and stone water basin. Left: Sakurai Nanami, a captivating 40s Japanese actress (168cm voluptuous yet dignified build) wearing signature thick dark-crimson framed glasses and an immaculate tailored white-and-charcoal conservative executive skirt suit with subtle restrained authority. Right: Ryoma Genichiro, a sturdy 176cm 40s Japanese actor with neatly combed hair and quiet weary middle-aged salaryman gravitas, wearing an immaculate tailored dark charcoal suit and tie with hands clasped respectfully. Cool overcast daylight, authentic wool tailoring, damp granite stone and distant steel cityscape, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### B. 核心情绪表情表与双人三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚中性深灰幕布实拍双人三视图（正面/侧面/背面展示樱井七海白色套装裙及黑留袖和服挽袖持怀剑、龙马弦一郎精裁西装与航空自卫队一等空佐军装）及四组核心表情特写（红镜框少女笑、21层右雉耳光冷怒、樱花树下跪别无声哀恸、龙马疲惫倦容与碎喉执念敲石）。

```text
Live-action film costume turnaround and expression contact sheet for Snake-Eight elders Sakurai Nanami (168cm poised 40s actress in dark-crimson glasses) and Ryoma Genichiro (176cm sturdy weary 40s Japanese officer), shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows paired full-body front, side profile, and back turnaround views featuring Nanami in both her conservative executive skirt suit and formal Kurotomesode kimono (sleeves tied back with tanto dagger), alongside Ryoma in his neat dark suit and olive-grey air self-defense force colonel uniform; right half shows four close-up headshots: Nanami's youthful radiant smile behind crimson glasses, cold fury delivering a disciplined slap, silent devastated widow grief beneath cherry blossoms, and Ryoma's tired everyday stoicism vs bloodied dying grit. Clean studio lighting, real skin texture and fabric folds, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：红井血夜敲石与樱花树下无声告别（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：乌云压顶的红井荒野简易公路旁，龙马弦一郎身着沾满血污的航空自卫队军装倒在砾石路边，喉咙重伤无法发声，颤抖沾血的手指仍死死抓着军用对讲机敲击石块发出最后摩斯警讯；远景或对照光影呼应着黎明樱花树下跪坐凝望黑色尸袋的樱井七海无声背影。

```text
Live-action dark-fantasy crime thriller film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on a windswept mountain gravel road beside dark pine woods under storm clouds at night. Gravely wounded and bleeding at the throat in his dirtied olive-grey Japanese air self-defense force colonel uniform, sturdy middle-aged Ryoma Genichiro lies collapsed against dark roadside rocks, his trembling blood-stained hand clutching a rugged military walkie-talkie and tapping Morse signals desperately against a flat stone beside abandoned roadblocks and distant glowing car headlights. Visceral cold blue twilight clashing with faint amber warning flares, zero magic glow, authentic wet gravel and wool uniform texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 醒神寺露台樱井七海与龙马弦一郎双人定妆剧照
* `images/turnaround.png`（`16:9`）— 职场套装/黑留袖和服与西装/航空自卫队军装三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 红井公路血夜龙马弦一郎死握对讲机敲石发讯宽银幕分镜
