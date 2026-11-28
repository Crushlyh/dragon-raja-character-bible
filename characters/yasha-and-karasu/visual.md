# 夜叉 & 乌鸦 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`浮世绘黑` / `鳄鱼皮棕` / `火药灰`
* **核心意象符号**：浮世绘丝绸内衬黑西装、45 码棕色鳄鱼皮鞋与双管霰弹猎枪（夜叉）、细框眼镜与黑胶带正反捆绑双弹匣冲锋枪（乌鸦）、玻璃瓶装海滩防晒油与名刀刀袋
* **身高比例与演员选角锚点**：
  * **夜叉（`yasha-and-karasu:yasha`）**：实拍选角约 **192 cm**（穿 45 码定制鳄鱼皮鞋约 **195 cm**），宽肩厚背如门板的极魁梧日本男演员，极短平头/寸头，粗犷面容带疤，常叼雪茄或露出狂放逗比大笑；
  * **乌鸦（`yasha-and-karasu:karasu`）**：实拍选角约 **177 cm**（穿皮鞋约 **180 cm**），瘦削苍白、眼神阴冷狡黠的日本男演员，佩斯文细框眼镜，常带滑稽关西腔神态。
* **英文短视觉锁（`short_anchor_en`）**：`Contrasting Japanese Yakuza enforcer duo in tailored black suits and trench coats lined with vibrant Ukiyo-e silk: massive 192cm short-cropped brute Yasha in glossy size-45 brown crocodile leather loafers cradling a double-barreled shotgun with a rugged grin, beside lean pale 177cm sharp-eyed tactician Karasu in thin-rimmed glasses holding a submachine gun with dual magazines taped back-to-back in black electrical tape.`
* **视觉红线**：严禁画成外形接近的普通双胞胎龙套；夜叉必须保持极魁梧巨汉与 45 码鳄鱼皮鞋，乌鸦冲锋枪必须体现“黑胶带正反捆绑两枚长弹匣”特征；全篇保持 35mm 真人实拍电影质感，绝无动画或数字绘画笔触。

## 二、AI 实拍电影绘图提示词

### A. 双人对照定妆剧照（建议比例 `--ar 16:9`）

* **画面锚点**：`50mm / 85mm` 新宿暴雨夜霓虹暗巷实拍双人全身/七分身剧照。背景停着一辆无商标哑光黑重型战术越野车；左侧极魁梧短寸极道汉子“夜叉”敞开浮世绘丝绸内衬黑西装，露出 45 码棕色鳄鱼皮鞋，肩扛双管霰弹猎枪咧嘴狂笑；右侧精瘦苍白、佩细框眼镜的“乌鸦”微敞风衣，一手提着黑胶带正反缠绕双弹匣冲锋枪，一手拿长刀擦拭布，神情痞气冷静。

```text
Prestige Japanese live-action yakuza crime-thriller drama still, cinematic dual portrait from shins up showing footwear, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens on a rain-slicked Shinjuku neon alley beside an unbranded matte-black armored SUV at night. Left: Yasha (192cm massive broad-shouldered muscular Japanese brute actor with a very short cropped buzzcut, scarred rugged face, and wild boisterous grin), wearing an open black yakuza suit and trench coat revealing vibrant Ukiyo-e demon silk lining, size-45 glossy brown crocodile leather dress shoes, resting a classic double-barreled shotgun over his shoulder with a cigar tucked at his lip. Right: Karasu (177cm lanky pale sharp-eyed Japanese actor wearing thin-rimmed clear glasses and a sly Kansai smirk), dressed in a matching tailored black suit lined with Ukiyo-e silk, gripping a submachine gun with two long magazines taped back-to-back in black electrical tape and a folded katana cleaning cloth. Wet asphalt neon reflections, authentic wool tailoring and wet leather texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### B. 核心情绪表情表与双人三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚深灰中性幕布实拍双人身高体格对照三视图（正面/侧面/背面展示夜叉 192cm vs 乌鸦 177cm 比例落差、45 码鳄鱼皮鞋与浮世绘西装衬里）及四组核心搭档表情特写（漫才打赌吐槽、水泥刑讯冷笑、战场拼命血吼、战后乌鸦独持防晒油木盒克制悲怆）。

```text
Live-action film costume and expression reference sheet for the contrasting Japanese yakuza duo Yasha (192cm massive short-cropped brute) and Karasu (177cm lean pale tactician in thin-rimmed glasses), shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows paired full-body front, side profile, and back turnaround views highlighting their dramatic height and build contrast in black yakuza suits with subtle Ukiyo-e silk lining, size-45 brown crocodile shoes, double-barreled shotgun, and black-taped dual-magazine submachine gun; right half shows four paired close-up headshots: comedic manzai arcade banter smirks, ruthless yakuza interrogation grin and sly glare, fierce bloodshot combat fury, and Karasu's somber restrained post-war grief holding glass sunscreen bottles. Clean cinema studio lighting, authentic suiting and skin pores, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：夜叉死守辉夜姬机房自爆（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：源氏重工深处被二十吨水泥砂浆封死入口的幽蓝“辉夜姬”超级主机房。浑身浴血淤青的夜叉嘴角叼着点燃的雪茄，对着涌入机房的狰狞死侍与蒙面枪手放声大笑，手指按下 C4 炸药引爆开关，整面发光服务器机柜在橙蓝交错的炽烈实拍火球中轰然炸裂。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside the claustrophobic blue-lit Kaguyahime supercomputer server vault buried under Genji Heavy Industries, its heavy steel doors sealed outside by poured wet concrete. Bruised, blood-streaked giant Yasha leans against towering server racks with a lit cigar clenched between his teeth, laughing defiantly as he triggers strapped C4 explosive charges; blinding orange-white practical explosion fireballs erupt across blinking blue server cabinets, engulfing lunging reptilian monsters and armed intruders in shockwave debris and smoke. Visceral heroic sacrifice lighting clashing icy server blue against molten blast orange, authentic practical pyro effects, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

### D. 战后余生分镜：乌鸦代局长停机坪转交防晒油与双刀（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：暴雨洗刷后的东京停机坪阴天实拍宽银幕镜头。曾经嬉皮笑脸的“执行局双宝”唯余乌鸦一人，换上整肃纯黑代理局长西装立于直升机旋翼掀起的狂风中，怀抱盛放玻璃瓶防晒油的木盒与包裹“蜘蛛切”“童子切”的丝绸长刀袋，摘去往日轻佻，眼神沧桑克制。

```text
Live-action dark-fantasy drama epilogue still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on a windswept overcast Tokyo rooftop helipad beneath spinning helicopter rotor wash. Standing alone in a sober tailored black Acting Bureau Chief suit with wind whipping his dark coat, pale thin-glassed Karasu holds a wooden tray of clear glass sunscreen bottles in one arm and a long silk katana bag containing Onikiri and Dojikiri in the other, looking toward parting allies with quiet, dignified sorrow devoid of his former jokes. Cool muted slate daylight, authentic mist and fabric flutter, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 新宿街头夜叉（45 码鳄鱼皮鞋+双管猎枪）与乌鸦（细框镜+胶带双弹匣冲锋枪）双人定妆剧照
* `images/turnaround.png`（`16:9`）— 双人身高比例差、浮世绘西装内衬与武器三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态搭档情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 夜叉死守辉夜姬机房叼雪茄自爆宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 乌鸦停机坪转交防晒油与双刀宽银幕分镜
