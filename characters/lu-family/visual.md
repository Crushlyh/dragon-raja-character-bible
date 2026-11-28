# 路明非亲属组（叔叔、婶婶 & 堂弟路鸣泽） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`暖米黄` / `棕褐` / `荧光白`
* **核心意象符号**：无商标复古黑色手机/机械表/重型金属打火机三件套、经济适用房拥挤餐桌与一盏节能灯、网名“寂寞的贪吃蛇”台式电脑屏幕
* **身高比例与演员选角锚点**：
  * **叔叔路谷城**（`uncle`）：**174 cm**，40 岁末微发福带小肚腩的中国普通中年父亲，梳油亮小分头，手里把玩复古黑手机、腕表与金属打火机；
  * **婶婶**（`aunt`）：**162 cm**，40 岁末微胖精明的中国市井家庭主妇，一双挑剔锐利的眼睛，穿居家碎花围裙或普通针织衫坐在拥挤饭桌旁；
  * **堂弟路鸣泽**（`cousin`）：**160 cm / 80 kg（160 斤）** 敦实肥胖的 17 岁少年，满脸**青春期痤疮**、戴亮银梅花风机械表，常窝在老式台式电脑显示器前敲字。
* **英文短视觉锁（`short_anchor_en`）**：`Lu Family trio in 2000s southern China: late-40s slightly chubby ordinary dad Lu Gucheng (174cm, slick side-parted hair) clutching an unbranded vintage black mobile phone, silver wristwatch, and heavy metal lighter; late-40s calculating Chinese aunt (162cm) in everyday house clothes and apron at a crowded dining table; and 17yo 160cm/80kg chubby acne-faced cousin Lu Mingze glued to a desktop monitor wearing a silver mechanical watch.`
* **视觉红线**：严禁把堂弟画成高瘦俊美的小魔鬼路鸣泽（绝对禁止白丝绸领巾或黄金瞳）；全员严格维持 2000 年代中国普通工薪中产家庭真实生活服化道质感，绝不出现动漫、手绘或悬浮游戏 UI。

## 二、AI 实拍电影绘图提示词

### A. 家庭群像定妆剧照：客厅餐桌三口之家（建议比例 `--ar 16:9`）

* **画面锚点**：`50mm Cooke` 实拍电影质感 2000 年代中国南方城市经济适用房客厅实景。头顶只开了一盏略显泛白的节能吸顶灯，灯光混杂傍晚窗外微弱暖光。精明唠叨的婶婶穿着家常针织衫与碎花围裙端坐拥挤饭桌主位，手里正指点家务；略带发福肚腩、梳小分头的叔叔颇为自得地把玩着无商标黑色复古手机与沉重金属打火机；一旁 160cm/80kg 满脸痤疮的胖堂弟正盯着老式台式电脑显示器发呆，烟火气与市井压迫感扑面而来。

```text
Prestige Chinese slice-of-life realistic live-action drama still, cinematic medium-wide group shot inside an authentic 2000s Chinese middle-class apartment living room, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens. Illuminated by a single slightly stark cool-white ceiling fluorescent lamp mixing with faint warm late-afternoon window light. A late-40s calculating Chinese aunt (162cm) in everyday house knitwear and a floral apron sits assertively at a crowded wooden family dining table; beside her, late-40s slightly chubby ordinary Chinese dad Lu Gucheng (174cm) with slick side-parted hair proudly inspects an unbranded vintage black slide phone, silver wristwatch, and heavy metal flip lighter; in the background, a 17-year-old 160cm/80kg chubby acne-faced teenage cousin Lu Mingze in an oversized cotton home T-shirt sits hunched closely glued to a boxy desktop monitor wearing a silver mechanical watch. Authentic cluttered 2000s Chinese home props, natural human skin textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### B. 家庭三口核心情绪表情对照参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视定妆摄影棚中性暖灰幕布实拍三人组服化道与核心情绪表情特写（叔叔“三件套”得意 vs 东京塞钱慌张护短；婶婶算计训斥 vs 丽晶酒店惊骇掉下巴；堂弟桌前中二忧郁 vs 偷瞄女神呆滞）。

```text
Live-action film ensemble costume and expression reference sheet for three 2000s Chinese middle-class family actors shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral warm-grey studio backdrop: (1) late-40s dad Lu Gucheng in casual polo/banquet suit with slick side-parted hair showing smug boastful pride holding his vintage phone and lighter, and urgent panicked protective worry; (2) late-40s aunt in house apron/banquet dress showing sharp nagging matriarch scrutiny and jaw-dropped comedic disbelief; (3) 17yo 160cm/80kg chubby acne-faced teenage cousin in home T-shirt/tight suit showing pretentious internet-poet melancholy and stunned gaping awkwardness. Realistic skin pores, natural blemishes, and authentic 2000s fabrics, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：丽晶酒店 VIP 餐吧大反转（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》五星级豪华酒店包厢暖金水晶吊灯下，原本傲慢挑剔的婶婶与肥硕满脸痤疮的堂弟呆若木鸡、张大嘴巴看着桌面上的卡塞尔墨绿烫金录取通知书与 36000 美元全额奖学金支票；一旁穿着定制深紫套裙的酒红顺直长发校花诺诺与 190cm 白发花白胡须的古德里安教授神态从容，衬托着身穿廉价白T恤呆立原地的 18 岁路明非（不戴眼镜），构成全片最痛快的市井反转喜剧高潮。

```text
Live-action comedy-drama film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside an opulent 2000s five-star Chinese hotel VIP dining suite bathed in warm golden chandelier light. A stunned late-40s Chinese aunt and her 160cm/80kg chubby acne-faced teenage son freeze mid-bite with wide-open jaws in comedic disbelief, while the slick-haired dad clutches his wristwatch staring across the white tablecloth at an ornate dark-green embossed admission portfolio and check presented by a striking 20yo young woman with sleek straight dark burgundy hair in a deep purple suit and a towering 190cm eccentric European professor with wild graying hair and thick round spectacles, standing beside a bewildered 18yo slender Chinese teen boy (no glasses). Rich warm film tones, natural candid comedic acting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、表情表与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 2000 年代中国经济适用房客厅三口之家实拍群像定妆照
* `images/expression-sheet.png`（`16:9`）— 叔叔、婶婶、堂弟三口六态情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 丽晶酒店九楼 VIP 餐吧奖学金大反转宽银幕分镜
