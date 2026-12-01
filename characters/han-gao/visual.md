# 汉高（北美十三家族领袖） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）  
> **人物考据锚点**：矮小、干瘦、佝偻着背的 130 岁北美老牛仔领袖；圆框眼镜、佩磨损警徽的牛皮卷檐帽、老木拐杖、金色炼金双左轮“德州拂晓”与 0.5 英寸刻纹子弹。

## 一、视觉色板与实拍锚点

* **视觉主色调**：`古旧马鞍棕` / `沧桑尘灰` / `炼金哑金`
* **核心意象符号**：佩磨损旧警徽的牛皮卷檐牛仔帽、圆形金属细框眼镜、老木拐杖、金色老式炼金双转轮“德州拂晓”、0.5 英寸马格努姆刻纹弹头、泡蝴蝶幼虫的蓝龙舌兰酒杯与银质盐柠檬碟
* **身高比例与选角锚点**：原著明确描写其“矮小”“干瘦”“佝偻着背”，选角采用身高约 158–163 cm 的干瘦苍老欧美老戏骨男演员，戴礼帽拄拐杖呈现出“退休德州骑警”的反差威仪，与高大绅士昂热或厚重高背牛皮椅形成鲜明体量反差。
* **英文短视觉锁（Short Anchor）**：`Han Gao (real-life frail, diminutive, hunched elderly North American actor in his 70s-80s appearance, thin weathered face with round wire-rimmed glasses, wearing a battered rolled-brim brown leather cowboy hat pinned with a tarnished sheriff badge, vintage earth-brown three-piece wool suit, leaning on a wooden cane beside two ornate matte-gold vintage alchemy revolvers)`
* **视觉红线（DON'T）**：严禁画成高大魁梧的壮汉牛仔或夸张奇幻魔法师；所有同框快餐纸袋/炸鸡桶、奢华西装、私人飞机均严格去商业 Logo；全程锁定 35mm 真人电影黑帮/西部片实拍质感，绝不偏向非写实手绘或游戏 CG 渲染。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：歌剧院绯红暗门内的秘密议事厅，矮小干瘦、微微佝偻着背的北美十三家族领袖汉高坐在高背深棕牛皮椅边。他戴着圆框眼镜与佩有磨损金属警徽的旧牛皮卷檐帽，活脱脱一位退休德州老骑警；身着做工考究却略宽的棕褐复古羊毛三件套，干枯双手一面扶着木拐杖、一面轻按在桌面两柄金色老式炼金转轮手枪与一枚刻着炼金花纹的 0.5 英寸巨型马格努姆子弹旁。

```text
Prestige dark-fantasy neo-western live-action drama still, cinematic medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A diminutive, frail, slightly hunched elderly American actor portraying 130-year-old North American patriarch Han Gao (weathered 80s appearance), looking like a retired Texas Ranger with round wire-rimmed spectacles, deep crow's-feet wrinkles, and a worn rolled-brim brown leather cowboy hat bearing a tarnished metal sheriff star badge. Dressed in a vintage earth-brown tweed three-piece suit with a subtle pocket watch chain, one gnarled hand resting on a polished walnut cane while the other rests near two heavy ornate matte-gold vintage single-action revolvers and an oversized engraved 0.50-caliber brass cartridge on a dark mahogany table beside a silver-rimmed ice bucket and champagne flute. Moody crimson opera-vault wall shadows lit by warm amber table lamp, authentic leather and wool textures, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款矮小瘦削老牛仔演员的面容皱纹、圆框眼镜、卷檐帽旧警徽与复古棕褐西装三件套/拐杖细节，左半幅展示正面、侧面（凸显佝偻背影与矮小体格）与背面三视图，右半幅排布四联核心情绪特写。

```text
Live-action film costume turnaround and 2x2 expression contact sheet of the exact same diminutive, frail elderly American actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral warm taupe studio backdrop. Left half shows full-body front, hunched side profile, and back tailoring of his earth-brown vintage three-piece wool suit, rolled-brim leather cowboy hat with tarnished sheriff badge, wooden cane, and worn leather boots; right half shows a 2x2 emotional close-up grid: 1) kindly shrewd grandfatherly smile over round spectacles, 2) weary exasperated palm-to-forehead groan, 3) razor-cold cowboy warning glare beside golden revolvers, 4) wistful nostalgic chuckle lifting a beer mug. Natural aged skin texture, authentic weathered leather grain, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影宽银幕分镜：绯红密室与蓝龙舌兰复盘“神之手”（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅱ》市政歌剧院绯红墙壁密室。昂热离去后，身材瘦小的汉高坐在宽大牛皮主位里，面对桌对面穿着无标精致银灰西装、头却套着一只剪出眼嘴孔洞的红白条纹无标炸鸡外卖纸袋的“肯德基先生”。红木桌面中央放着两柄暗金“德州拂晓”左轮、银碟细盐柠檬片与一杯泡着蜷缩蝴蝶幼虫的琥珀色龙舌兰酒，暗红色天鹅绒壁光映出老枭雄谈及“神之手”时深邃幽暗的眼神。

```text
Live-action dark-fantasy espionage film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a hidden crimson-velvet-walled private salon behind an opera house at night. Seated small in a towering tufted brown leather armchair at the left, frail elderly patriarch Han Gao in his battered cowboy hat and round glasses pours amber blue-agave tequila containing a curled larva into a crystal glass beside a silver dish of sea salt and lime wedges, two matte-gold vintage revolvers gleaming softly beside his wooden cane. Across the dark mahogany table sits an athletic mysterious man in an unbranded tailored silver-grey luxury suit wearing an absurd unbranded red-and-white striped paper takeout bag with two rough eye holes and a mouth hole cut out over his head, holding a crispy french fry. Rich crimson and warm tungsten lighting, authentic leather, glass, and paper textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照、三视图与电影宽银幕分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 歌剧院密室退休德州骑警与双金枪定妆剧照（2:3）
* `images/turnaround.png` — 矮小佝偻体态与牛仔帽西装拐杖三视图（16:9）
* `images/expression-sheet.png` — 四联核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 《龙族Ⅱ》绯红密室蓝龙舌兰会晤“肯德基先生”宽银幕分镜（21:9）
