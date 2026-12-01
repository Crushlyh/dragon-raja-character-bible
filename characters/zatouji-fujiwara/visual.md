# 座头鲸 & 藤原勘助 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 50mm / 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`海蓝` / `缎面金` / `黑樱红`
* **核心意象符号**：光头蓝鲸纹身与海蓝缎面西装、巨大墨镜与丘吉尔雪茄（座头鲸）；近两米120公斤相扑体格、“风林火山”条纹和服与47码高跟鞋舞台反差（藤原勘助）；环绕虎鲨的“大海”水族馆、巴洛克金线海蓝沙发
* **身高比例与演员选角锚点**：
  * **座头鲸（`zatouji-fujiwara:zatouji`）**：实拍选角约 **186 cm**（穿海蓝皮鞋约 **188 cm**），40 余岁魁梧如巨熊的硬朗日本男演员，光头且头顶文有醒目蓝色鲸鱼图案，钢刷般粗硬短胡须，佩戴遮住半张脸的巨大深色墨镜（摘镜为海军上尉般英挺面孔）。
  * **藤原勘助（`zatouji-fujiwara:fujiwara-kansuke`）**：实拍选角约 **196 cm**、体重 **120 kg**（穿 47 码特制高跟鞋达 **203 cm**，着和服木屐约 **199 cm**），相扑大关级健硕体格，面部轮廓宽阔刚毅如东密金刚明王，着和服时露出如小牛腿般粗壮的结实小臂。
* **英文短视觉锁（`short_anchor_en`）**：`Takamagahara host-club duo: Zatouji, a 186cm bear-built 40s Japanese ex-naval manager with a glossy shaved bald head tattooed with a blue whale, steel-brush stubble, huge dark sunglasses, ocean-blue satin suit, aquamarine ring, red coral brooch, and thick cigar; beside Fujiwara Kansuke, a 196cm 120kg former Ozeki sumo giant with a samurai topknot, solemn diamond-king face, and muscular forearms in a striped kimono inscribed with Wind Forest Fire Mountain.`
* **视觉红线**：严禁将二人合并为单人或画成普通瘦削牛郎；座头鲸必须体现光头蓝鲸纹身、钢刷胡须、全套海蓝缎面西装与墨镜；藤原勘助必须维持近两米 120 公斤压迫感体格与庄严刚毅面容；全员无黄金瞳无言灵光效；全篇保持 35mm 真人电影实拍美学，严禁任何非写实动画、手绘插画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 双人主定妆剧照（建议比例 `--ar 16:9`）

* **画面锚点**：`ARRI Alexa Mini LF + 50mm Cooke` 实拍高天原四楼“大海”圆形水族馆大厅双人半身至膝上同框剧照。背景是泛着深海幽蓝光的环形透明巨型鱼缸，隐约可见游弋的虎鲨与珊瑚；前景左侧座头鲸穿全套海蓝缎面西装、戴红珊瑚胸针与海蓝宝石戒、光头闪亮印蓝鲸纹身、戴大墨镜叼雪茄怀抱喜马拉雅长毛猫，右侧 196 cm 藤原勘助梳武士头着“风林火山”条纹和服如铁塔般肃立护持。

```text
Prestige Japanese live-action yakuza drama still, cinematic dual portrait from knees up, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens inside a lavish ocean-blue circular club lounge lined with a massive glowing floor-to-ceiling aquarium wall showing silhouettes of coral and a prowling tiger shark. Left: Zatouji, a 186cm bear-built 40s Japanese actor with a shaved bald head tattooed with a sleek blue whale, steel-brush stubble, oversized dark sunglasses, wearing an immaculate ocean-blue satin suit, large aquamarine ring, and red coral lapel brooch while holding a thick unbranded cigar and cradling a fluffy Himalayan cat. Right: Fujiwara Kansuke, a towering 196cm 120kg former Ozeki sumo giant with a samurai topknot, solemn stone-faced diamond-king expression, and thick muscular forearms resting folded inside a crisp striped traditional kimono inked with bold calligraphy. Rich underwater caustic blue reflections against warm tungsten crystal light, authentic silk satin and woven cotton texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### B. 核心情绪表情表与双人三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚中性深灰幕布实拍双人身高体型三视图（正面/侧面/背面展示座头鲸海蓝西装/断臂后单袖造型与藤原勘助“风林火山”和服及舞台女装高跟鞋反差体格）及四组情绪特写（高天原舞台狂热咏叹、水族馆叼雪茄冷眼审视、海啸酒窖强装镇定调酒、墨镜滑落露海军上尉俊脸之临终告白）。

```text
Live-action film costume turnaround and expression reference sheet for Takamagahara duo Zatouji (186cm bear-built bald manager with blue whale head tattoo and steel-brush stubble) and Fujiwara Kansuke (196cm 120kg ex-sumo giant), shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half displays full-body front, side profile, and back turnaround views contrasting Zatouji's ocean-blue satin suit (and post-injury pinned left sleeve) with Fujiwara's Wind Forest Fire Mountain striped kimono and his bizarre stage-act tight miniskirt with oversized heels; right half displays four close-up headshots: flamboyant stage MC hype, calm cigar-smoking appraisal behind dark sunglasses, tense cellar bluffing smile, and Zatouji's unmasked dying confession revealing a handsome naval-officer face alongside Fujiwara's unblinking stern sumo glare. Clean directional studio lighting, real skin pores and fabric grain, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：锁死酒窖迎战死侍的凡人脊梁（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：被东京湾海啸淹至半腰的黑暗高天原酒窖门外走廊。座头鲸反手锁死背后铁门，外披半湿透明防水连帽雨衣遮住海蓝西装，嘴角淌血仍戴着反光的巨大墨镜，在应急灯幽红与水面幽蓝交织的逆光下紧握一根铁钢管，面对水中腾起的狰狞爬行类死侍黑影毫不退缩地蛮横踏前一步。

```text
Live-action dark-fantasy thriller film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens in a waist-deep flooded luxury club corridor outside a locked heavy wine-cellar door during a catastrophic night tsunami. Soaked and bleeding beneath a hooded rain poncho worn over his tailored ocean-blue suit, bear-built bald Zatouji stands his ground with dark sunglasses reflecting flickering crimson emergency lights, gripping a bent steel pipe tightly in both hands as he steps defiantly forward toward a horrific reptilian Dead Servitor serpent-monster lunging from churning dark water. Broken floating wooden sake boxes and shimmering water spray, visceral practical lighting clashing deep flooded teal against urgent emergency red, zero supernatural magic glow, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 高天原水族馆大厅座头鲸与藤原勘助双人定妆剧照
* `images/turnaround.png`（`16:9`）— 双人身高体型、海蓝缎面西装与“风林火山”和服/舞台造型三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 锁死酒窖门迎战死侍宽银幕实拍分镜
