# 苏晓樯（小天女） — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 宽银幕都市青春剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`玫红` / `香槟金` / `午夜蓝` / `纯黑素白`
* **核心意象符号**：去标轻奢高定穿搭、无标豪华轿车与敞篷跑车、餐厅冰啤酒杯、黑面红底细高跟鞋
* **身高比例与演员选角锚点**：**18 岁（《龙族Ⅳ》22 岁）｜ 原著未记精确裸高（影视选角参照约 168cm，踩高跟鞋 176–178cm）**；**中葡混血（母亲葡萄牙人）**，兼具欧洲立体深邃轮廓与东方娇媚温润，**漆黑亮泽长发**、鸟翼般浓密长睫毛与浅褐明眸、脸蛋与小腿肌肤极尽素白。
* **角色一致性锚点**：18 岁明艳校花级中葡混血美女 + 漆黑亮泽长发 + 如鸟翼般浓密睫毛 + 轻奢高定穿搭 + 餐厅暖光举杯
* **英文短视觉锁（`short_anchor_en`）**：`Su Xiaoqiang (real-life 18yo stunning Chinese-Portuguese Eurasian actress blending European facial contours and East Asian delicacy, glossy jet-black long hair, expressive hazel-brown eyes with long lashes, chic unbranded luxury designer outfit)`
* **视觉红线（DON'T）**：必须严守“中葡混血立体五官 + 漆黑亮泽长发”，严禁染成金色长发或纯欧美金发女郎面孔；严禁廉价俗气浓妆；严禁任何非真人影视实拍的平涂绘画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：明艳动人的 18 岁中葡混血青春片女主演中景抓拍，五官比例和谐惊艳、兼顾欧系深邃与东方少女娇俏，白皙肌肤透着微醺红晕，漆黑丝滑长发披肩，浓密睫毛下浅褐明眸灵动狡黠、笑意骄傲鲜活，披着外搭名牌大衣在暖黄都市餐厅窗边举起冰啤酒杯。

```text
Prestige Chinese youth drama film still, candid medium portrait from waist up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke prime lens. A stunning, vivacious 18-year-old Chinese-Portuguese Eurasian lead actress portraying Su Xiaoqiang, breathtaking harmonious mixed Eurasian-Chinese beauty blending refined European facial contours with soft East Asian youthfulness, luminous clear fair skin with soft natural rosy blush on her cheeks, sparkling expressive hazel-brown eyes with long sweeping natural eyelashes, playful proud spirited smile with her head tilted naturally, and glossy jet-black long silky hair cascading naturally over her shoulders. Wearing chic youthful luxury boutique fashion (stylish fitted wine-magenta and cream silk designer top with a dark jacket draped effortlessly over one shoulder, delicate gold drop earrings and fine pendant necklace), leaning slightly forward in a warm glowing urban restaurant booth at night while raising a condensation-beaded glass of cold golden beer with carefree confidence. Flattering soft warm cinema key light illuminating her face (no harsh flash), dreamy rain-streaked glass window behind her glowing with soft midnight-blue and amber city neon bokeh, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人青春电影定妆与连戏参考板（左半部为轻奢酒红/玫红设计感连衣裙 + 短大衣 + 细高跟鞋三视图站姿，突出中葡混血明艳比例与漆黑亮泽长发；右半部四格特写呈现 `proud_toast_spirited` 举杯立威、`teasing_fox_grin` 狡黠小狐狸笑、`raw_heartbreak_sobbing` 破防真性情痛哭、`exhausted_barefoot_candid` 卸下高定盔甲微醺真挚）。

```text
Live-action film costume fitting and continuity reference sheet on a neutral warm-grey studio backdrop, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens. Featuring the exact same stunning 18-year-old Chinese-Portuguese Eurasian lead actress portraying Su Xiaoqiang (blending refined European facial contours with East Asian delicacy, luminous fair skin, glossy jet-black long silky hair, expressive hazel-brown eyes with long bird-wing eyelashes). Left side shows full-body front, side profile, and back turnaround views in chic unbranded wine-magenta and cream designer dress attire, dark tailored coat draped over shoulders, and sleek high heels. Right side shows a 2x2 grid of close-up cinematic headshots capturing four key expressions: spirited proud toast with flushed cheeks, sly playful fox-like grin, raw unguarded tear-streaked sobbing, and candid tired sincerity under soft twilight rain glow. Flattering soft cinema lighting, authentic silk and wool textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影剧照分镜：西式餐厅干杯立威（建议比例 `--ar 16:9`）

* **镜头设计**：温暖喧闹的都市比萨餐厅卡座，小天女站起身仰头豪爽干掉整杯冰啤酒震住全场，双颊微醺涨红、浅褐明眸倔强而闪亮；桌旁同学们在暖黄灯影中目瞪口呆。

```text
Live-action Chinese youth drama film still, shot on ARRI Alexa 65 with anamorphic cinema prime lens, cinematic medium-wide shot inside a warmly lit early-2000s Chinese urban casual-dining pizza bistro at night. A dazzling, proud 18-year-old Chinese-Portuguese Eurasian girl with glossy jet-black long hair and chic unbranded designer boutique fashion stands up boldly at the booth raising a tall condensation-beaded glass of cold beer with rosy flushed cheeks and defiant sparkling hazel eyes, stunning her wide-eyed classmates around the table. Warm amber tungsten booth lamps contrasting with soft midnight-blue rain outside the glass window, nostalgic urban youth-cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 明艳千金轻奢穿搭定妆剧照
* `images/turnaround.png`（`16:9`）— 轻奢连衣裙与细高跟三视图全身参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪特写表情表
* `images/storyboard-01.png`（`16:9`）— 西式餐厅豪爽干杯立威名场面电影分镜
