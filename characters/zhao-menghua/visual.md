# 赵孟华 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 宽银幕青春剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`深蓝` / `酒红` / `聚光白`
* **核心意象符号**：修身剪裁西装、巨大深红玫瑰花束、影院舞台白光聚光灯、无标金蓝表盘腕表、淡知更鸟蛋蓝首饰盒
* **身高比例与演员选角锚点**：**18 岁（《龙族Ⅳ》22 岁）｜ 赤足 180cm / 着皮鞋 183cm**；高大挺拔健壮，按阳光端正的校草级青春片男主选角（绝非猥琐反派相），表面从容满分、私下眼底暗藏居高临下的得意。
* **角色一致性锚点**：180cm 阳光挺拔高中男神 + 利落短黑发 + 修身深蓝黑西装 + 巨束深红玫瑰 + 影院舞台白光聚光灯
* **英文短视觉锁（`short_anchor_en`）**：`Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short black hair, polished charismatic smile with subtle private smugness, tailored dark navy-black slim suit and fresh white dress shirt)`
* **视觉红线（DON'T）**：切忌画成尖嘴猴腮或阴险油腻反派相；切忌肥大老气西装；严禁任何非真人影视实拍的平涂绘画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：真正 18 岁高颜值校草级中国男演员七分身剧照，五官端正协调、皮肤干净富有少年感，利落时尚短黑发，微侧身站立，怀抱一大束深红鲜玫瑰，在影院舞台柔美金白光影与奶油浅景深中露出自信从容、略带一丝少年矜傲的笑容。

```text
Prestige Chinese youth drama film still, cinematic medium three-quarter portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke prime lens. A dazzling, genuinely 18-year-old handsome Chinese high-school heartthrob lead actor portraying Zhao Menghua, fresh youthful teenage skin, natural harmonious symmetrical East Asian features, clean-cut stylish short black hair, tall athletic shoulders turned naturally at a slight three-quarter angle, bright confident eyes and a relaxed, charismatic natural smile with just a subtle hint of youthful pride. Wearing a crisp slim-tailored dark navy suit, fresh white dress shirt, and dark silk tie, naturally cradling a lush bouquet of fresh deep crimson red roses in his arms. Standing on the stage of a nostalgic cinema hall bathed in flattering soft golden-white cinema stage light and gentle rim illumination with floating dust motes and warm out-of-focus dark red velvet theater seats receding into creamy bokeh behind him, flattering youth-drama cinema lighting with zero harsh facial shadows, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人青春电影定妆与连戏参考板（左半部为深蓝修身西装 + 白衬衫 + 丝质领带 + 黑皮鞋三视图站姿，体现 180cm 挺拔体格；右半部四格特写呈现 `charismatic_stage_smile` 舞台阳光致辞、`wink_mocking_smirk` 暗处挤眼轻蔑、`vein_popping_rage` 被顶撞青筋微怒、`subway_breakdown_sobbing` 隧道惊恐冷汗）。

```text
Live-action film costume fitting and continuity reference sheet on a neutral slate-grey studio backdrop, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens. Featuring the exact same handsome athletic 18-year-old Chinese teenage actor portraying Zhao Menghua (180cm, tall upright athletic build, clean-cut neat short black hair, symmetrical charismatic features). Left side shows full-body front, side profile, and back turnaround views in a slim-tailored dark navy suit, crisp white dress shirt, dark silk tie, and polished black leather dress shoes. Right side shows a 2x2 grid of close-up cinematic headshots capturing four key expressions: polished charismatic stage smile, sly winking private smirk, tight-jawed suppressed rage, and pale sweat-drenched panic in dim cold light. Even soft cinema lighting, authentic wool suiting texture, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影剧照分镜：放映厅表白局定格（建议比例 `--ar 16:9`）

* **镜头设计**：老式电影院舞台聚光灯垂直打在单膝/挺立手捧巨束深红玫瑰的赵孟华身上，台下高中生起哄欢呼；银幕边缘冷暗阴影里站着低头缩肩举着字母牌的路明非，下一秒大门即将洞开。

```text
Live-action Chinese youth drama film still, shot on ARRI Alexa 65 with anamorphic cinema prime lens, cinematic wide shot inside a crowded dimly lit early-2000s Chinese movie theater during a high school graduation party. Under a bright vertical theater spotlight cutting through floating dust, a tall handsome 18-year-old boy in a slim dark navy suit holds a huge deep crimson rose bouquet toward a girl in a pure white dress while teenage classmates cheer in the velvet rows, and a lonely slender boy holding a printed letter sheet stands awkwardly slouched in deep cold shadow near the screen edge. High-contrast nostalgic cinema lighting, practical spotlight flare, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 聚光灯下手捧深红玫瑰定妆剧照
* `images/turnaround.png`（`16:9`）— 修身深蓝西装三视图全身参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪特写表情表
* `images/storyboard-01.png`（`16:9`）— 电影院高调表白局对照电影分镜
