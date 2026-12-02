# 楚子航 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`墨黑` / `熔金` / `炽白`
* **核心意象符号**：永不熄灭的黄金瞳、日本玉钢名刀“村雨”、电焊弧光般的“君焰”火风暴、黑伞雨夜
* **身高比例与演员选角锚点**：真实 **183cm**（鞋高约 186cm）的 20 岁顶级东亚清贵电影男主选角，肩背如剑鞘般笔直凝练，肤色冷白无瑕、五官如古雕刻般对称清冷（刀削清晰下颌线与高挺直鼻）；发型改为**轻盈微层次乌黑短碎发（微垂额角太阳穴却清晰露出剑眉与眉骨，告别阴郁厚刘海盖脸）**；瞳色采用**克制暗金微光**（深邃黑瞳仅在受光虹膜边缘流转一圈锐利熔融暗金微光，既忠于永燃黄金瞳又彻底杜绝廉价美瞳感）。
* **英文短视觉锁（`short_anchor_en`）**：`Chu Zihang (real-life 20yo 183cm top-tier Chinese cinema lead male actor, chiseled sharp jawline, cold pale porcelain skin, light layered jet-black hair revealing sharp eyebrows with wispy strands brushing temples, deep obsidian eyes with a subtle razor-thin molten dark-gold iris rim glow, tailored dark emerald-green Cassell academy suit)`
* **视觉红线**：严禁画成苦情阴郁呆板脸、厚刘海盖眼或夸张全黄美瞳发光眼罩；主定妆采用 3/4 侧颜强明暗雨夜伦勃朗布光并**暂不拿武器横挡身前**，100% 聚焦顶级高岭之花骨相与宿命氛围；黑发与面部比例严格锁定 20 岁顶级真人院线男主骨相。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：20 岁顶级中国电影男主腰上 3/4 侧颜中近景实拍。冷白清透肤质、刀削般立体清晰下颌线、剑眉微压，轻盈黑碎发微拂额角却完整露出锐利眉骨，深邃冷冽漆黑双眸仅在受光虹膜边泛起一圈克制而锋利的暗金微光；身着剪裁如刀锋贴合的卡塞尔学院深墨绿色高定羊毛西装校服配挺括白衬衫与深色窄领带，**无任何多余道具武器遮挡**，置身微雨暮色欧式哥特石柱回廊中，强明暗伦勃朗侧逆光勾勒肩颈线条与雨夜宿命感。

```text
Prestige Chinese dark-fantasy cinema film still, dramatic three-quarter angle waist-up close-medium portrait, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A strikingly handsome, top-tier 20-year-old 183cm Chinese leading film actor portraying Chu Zihang with aristocratic aloof cold-prince beauty: razor-clean chiseled jawline, sculpted straight nose bridge, smooth luminous pale porcelain skin, natural airy layered jet-black hair clearly revealing sharp straight eyebrows while a few light rain-kissed wisps brush his temples. Deep, hauntingly aloof obsidian-black phoenix eyes featuring only a subtle, razor-sharp ring of molten dark-gold luminescence catching the light along the outer iris rim (no glowing yellow eye lenses). Dressed in an immaculate slim-tailored dark emerald-green Cassell academy wool suit blazer, crisp white shirt, and dark silk necktie with clean uninterrupted posture and no weapons held in frame. Standing beside rain-misted European gothic stone colonnade pillars at dusk, sculptural high-contrast Rembrandt side-rim lighting with tiny glistening raindrops on his dark wool shoulders, cold slate-blue shadow atmosphere, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **画面锚点**：同一位 20 岁冷峻东亚男演员的三视图与四联情绪特写，锁定墨绿校服、碎黑额发、村雨长刀与黄金瞳/淡栗色眼眸变化。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 85mm Cooke cinema prime lens against a neutral cool-grey studio backdrop. Same lean 20-year-old 183cm Chinese male actor with slightly long messy black hair shading his sharp cold features and glowing molten-gold pupils in a crisp dark emerald-green Cassell academy blazer holding katana Murasame. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) stoic emotionless poker face with lowered eyes, 2) subtle gentle restrained softness when speaking to family, 3) fierce blazing molten-gold bloodline ignition gaze amidst rising embers, 4) silent heartbroken mourning with exhausted fading light-chestnut eyes. Natural skin pores, tailored wool fabric texture, clean directional cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：教堂废墟·言灵君焰（建议比例 `--ar 21:9`）

* **镜头设计**：对称式广角中景。卡塞尔学院古老的哥特小教堂内部，楚子航独身立于过道中央，黑发被狂暴气流吹起，黄金瞳如熔炉燃烧；电焊弧光般刺目炽白的烈焰冲击波（言灵·君焰）骤然炸裂，轰碎两侧彩绘玻璃，尘埃、灰烬与火花向四周疯狂扩散。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside a historic European stone gothic chapel at night. A solitary lean 20-year-old Chinese actor portraying Chu Zihang stands calmly in the center aisle wearing a dark green academy uniform and gripping katana Murasame, wet black hair whipping upward, blazing molten-gold dragon pupils piercing the gloom. Suddenly an apocalyptic, blinding welding-arc white-gold flame shockwave (Word Spirit Junyan) erupts radially around him, shattering towering stained-glass windows into flying crystal shards and charring oak pews into swirling ash. Extreme dynamic contrast between blinding white-orange core firelight and deep charcoal shadows, slow-motion practical pyrotechnic debris and flying embers, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

### D. 跨卷高光电影宽银幕分镜：格陵兰阿瓦隆·双刀迎战死神（龙族Ⅳ楔子）（建议比例 `--ar 21:9`）

* **镜头设计**：北冰洋格陵兰海的镜像“死亡之岛”阿瓦隆，极光照亮琉璃般平坦的冰海与黑礁；身穿极地作战服的楚子航亲手摘下黑色隐形眼镜抛入海水，露出赤金色黄金瞳，双持“蜘蛛切”与“童子切”迎向乘着孤灯小船飘然而至的白袍独目死神（奥丁）。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens under shimmering emerald-green northern aurora lights on a surreal mirror-flat frozen island coast in the Greenland Sea (Avalon). A solitary stoic 20-year-old Chinese actor in a dark polar tactical combat suit, long black hair whipped by freezing wind, tears off his dark contact lenses to reveal blazing eternal crimson-gold eyes, dual-wielding two forged Japanese katanas (Onikiri and Doujikiri) as he leaps across the shallow dark mirror water toward an approaching wooden boat lit by an eerie lantern carrying a towering white-shrouded one-eyed Death figure on an eight-legged shadow steed. Freezing mist, flying water droplets, and faint glowing embers swirling in the aurora reflections, Hollywood practical optical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 卡塞尔高定墨绿校服 3/4 侧颜 + 克制暗金微光眼眸定妆剧照
* `images/turnaround.png`（`16:9`）— 演员三视图与剑客体态定妆参考
* `images/expression-sheet.png`（`16:9`）— 四联核心情绪与瞳色变化表情表
* `images/storyboard-01.png`（`21:9`）— 哥特小教堂释放言灵·君焰电影宽银幕分镜
* `images/storyboard-02.png`（`21:9`）— 《龙族Ⅳ》北冰洋阿瓦隆摘美瞳双刀迎战奥丁分镜
