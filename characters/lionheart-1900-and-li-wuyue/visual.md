# 1900 初代狮心会群像 & 古龙李雾月 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`银灰` / `朱砂红` / `铁青` / `白衣金锦`
* **核心意象符号**：复古玳瑁钢笔与铜片档案、燧发枪纯银弹与红色晶石“贤者之石”步枪、西夏开旗咒银牌与莲花黑棺、1900 年慕尼黑大学校门合照
* **身高比例与演员选角锚点**：
  * **李雾月**（`li-wuyue`）：约 **170 cm**，十六七岁皮肤苍白如玉的党项少年，剃秃头顶周围留发、白丝儒袍外罩织金锦窄袖袄，苏醒后生出铁青骨翼与金色汽灯双瞳；
  * **甘贝特侯爵**（`gambett`）：约 **176 cm**，谢顶儒雅、叼玳瑁烟斗的欧洲老银行家贵族；
  * **夏洛子爵**（`charlotte`）：约 **186 cm**，瘦高银发乱舞、绿瞳如狮的老派英国贵族，穿人字呢大衣持燧发枪与六管左轮；
  * **“鬼”**（`gui`）：约 **165 cm**，21 岁小麦色皮肤、双黑长辫、金色眼瞳的印第安女狙击手，持千码步枪装填红晶石子弹。
* **英文短视觉锁（`short_anchor_en`）**：`1900 First Lionheart Society & Ancient Dragon Li Wuyue ensemble: jade-pale Tangut youth Li Wuyue in gold-brocade narrow-sleeved tunic with iron-blue bone wings; balding German nobleman Marquis Gambett with tortoiseshell pipe; tall silver-haired green-eyed Viscount Charlotte in soaked herringbone coat with flintlock and silver bullets; and 21yo golden-eyed Native American sniper Gui in twin braids gripping a thousand-yard rifle loaded with a red Philosopher's-Stone crystal bullet.`
* **视觉红线**：严禁将李雾月画成西方牛角恶魔或壮汉，必须保持古风清俊白玉少年与党项髡发特征；夏洛不可使用现代自动手枪；全篇保持 35mm 真人电影实拍质感，绝不出现动漫或手绘笔触。

## 二、AI 实拍电影绘图提示词

### A. 群像对照定妆剧照：慕尼黑夏日合影 & 统万城古棺苏醒（建议比例 `--ar 16:9`）

* **画面锚点**：`50mm Cooke` 实拍电影质感双联对照：左侧是 1900 年盛夏慕尼黑大学藤蔓校门前鲜活大笑的狮心会青年实拍胶片合影（白遮阳帽印第安少女“鬼”、叼雪茄“烟灰”、梅涅克揪路山彦长辫、非洲酋长与印度老虎、年轻昂热与白衣猎装青年弗里德里希）；右侧则是阴暗湿冷的庄园地窖内，白衣金锦、皮肤苍白如玉的党项少年李雾月破开嵌银漆黑莲花古棺、展开巨大铁青骨翼的震撼剧照。

```text
Prestige international period dark-fantasy live-action drama still, split-atmosphere cinematic diptych shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens. Left frame: warm sun-dappled 1900 summer film photograph outside ivy-draped stone gates of Munich University featuring a diverse joyful cast of real young mixed-blood actors laughing arm-in-arm—a 21-year-old golden-eyed Native American woman in a white sunhat and twin braids, a cigar-smoking older gunner, Menelik playfully tugging Lu Shanyan's long braid, tall African and Indian young warriors, young cold-eyed Anjou, and handsome Friedrich in white safari attire. Right frame: cold candlelit subterranean wine cellar where a jade-pale Tangut teenage actor (Li Wuyue) in gold-brocade narrow-sleeved robe over white silk Confucian attire and iron wrist shackles bursts from a silver-inlaid black lotus coffin, unfolding massive ribbed iron-blue leathery bone wings with blazing golden pupils. Authentic 1900s fabrics, realistic skin textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### B. 核心子体定妆与四态情绪表情参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视定妆摄影棚中性深灰幕布实拍四人组定妆对照（李雾月、甘贝特侯爵、夏洛子爵、“鬼”）及各自核心情绪特写。

```text
Live-action film ensemble costume and expression reference sheet for four key 1900 characters, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral dark slate studio backdrop: (1) jade-pale Tangut youth Li Wuyue in gold-brocade tunic with shaved crown hair ring and eerie lonely golden stare; (2) balding elder German Marquis Gambett in dark Victorian suit holding an unbranded tortoiseshell fountain pen and gold pocket watch with quiet resolve; (3) tall silver-haired green-eyed Viscount Charlotte in herringbone overcoat holding a flintlock and biting a silver bullet; (4) 21-year-old golden-eyed Native American warrior Gui in twin braids gripping a wooden-stocked 1900 German sniper rifle with cold sniper focus shifting to silent tearful heartbreak. Realistic human skin pores and period textile weave, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：甘贝特马车撞风眼 & “鬼”的最后一秒（建议比例 `--ar 21:9`）

* **镜头设计**：1900 年暴雨如注的汉堡荒野，谢顶老绅士甘贝特口咬断笔封好 S 级铜片档案后，纵驾四匹黑马的黑色马车义无反顾撞向撕裂泥土与岩石的“无尘之地”狂暴气旋；远方两百码外的泥泞荒草中，浑身冰冷湿透的“鬼”透过狙击镜望见浴血抱翼的恩师，泪水无声滑落泥泞，扳机手指在决定命运的一秒停住。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, heartbreaking wide shot across torrential 1900 European rain-lashed plains. An elderly balding German nobleman in soaked Victorian attire drives a four-horse black carriage straight into a towering roaring dust-free air-vortex tornado tearing up mud and stone around a shadowy assassin leader, while far across the dark muddy field a 21-year-old Native American female sniper with soaked twin braids lies motionless in mud under Yanling Winter, silently weeping behind the brass scope of her 1900 rifle loaded with a glowing red Philosopher's-Stone crystal cartridge, her trembling trigger finger unable to fire. Dramatic storm lightning, practical flying mud, wind-whipped rain sheets, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 1900 慕尼黑大学初代狮心会合照与统万城古棺李雾月对照实拍剧照
* `images/expression-sheet.png`（`16:9`）— 李雾月、甘贝特、夏洛与“鬼”四核心子体定妆与情绪表情表
* `images/storyboard-01.png`（`21:9`）— 荒野甘贝特驾马车撞风眼与“鬼”停指殉情宽银幕分镜
