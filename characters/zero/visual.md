# 零 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`霜白` / `冰青` / `血红`
* **核心意象符号**：淡白金发髻、儿童尺码墨绿校服、Vertu 手机、流血的手语
* **角色一致性锚点**：近白淡金发髻 + 霜白肤色 + 儿童号墨绿校服 + Vertu 手机

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：18岁却身形娇小如14岁的俄罗斯少女，淡得近乎纯白的金发编成细辫盘成优雅发髻，露出修长纤细的脖颈；肌肤白皙透明如寒冰雕像，瞳孔清冷毫无波澜；身着特制儿童尺码的卡塞尔墨绿校服，手中淡然握着昂贵的 Vertu 手机。

```text
Character concept art of a petite, ethereal 18-year-old Russian girl looking like a porcelain Tsarina princess. Almost pure white-blonde hair braided and pinned into a neat bun, exposing a slender pale neck, translucent frost-white skin, completely emotionless icy pale eyes. Wearing a bespoke miniature-sized dark emerald green gothic academy uniform blazer and skirt. Holding a sleek luxury Vertu phone effortlessly. Standing completely still against a softly blurred gothic classroom background, cold silver-blue ambient lighting, semi-realistic anime cinematic painting style, crisp delicate textures --ar 2:3 --v 6.1
```

### B. 高光电影分镜：燃烧甲板·流血的手语（建议比例 `--ar 21:9`）

* **镜头设计**：双人静谧特写。熊熊燃烧的摩尼亚赫号倾侧船舷边，零小腹被碎玻璃刺穿渗血，面无表情地一手死攥潜水钟黑索，另一只沾血的手对着耳膜流血的恺撒平静地比出手语。

```text
Cinematic wide movie still on the tilting, fire-lit deck of a sinking ship at night. A tiny pale white-blonde girl in a torn black tactical diving suit sits against a scorched metal bulkhead, dark blood staining her abdomen from a glass shard wound, yet her face remains freezing calm. One hand grips a taut black rescue cable with desperate stubbornness, while her other hand gracefully forms sign language toward a wounded blonde young man sitting beside her. Sparks, orange flames, and cold rain swirling around them, quiet heartbreaking beauty, IMAX dark fantasy film --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：一万五千米云海·“心神”战机坠落拥抱（龙族Ⅲ下）（跨卷高光补充 · `--ar 21:9`）

```text
Breathtaking tragic-poetic wide shot 15,000 meters high above burning twilight clouds: inside the shattered cockpit of an experimental stealth fighter jet spinning out of control, a petite pale Russian girl with waist-length white-blonde hair and glowing golden-red Mirror Pupils clutches a worn cloth teddy bear, as an aristocratic young boy with glowing dragon wings crashes through the canopy to wrap her fiercely in his arms before deploying her parachute, Makoto Shinkai meets dark fantasy cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 儿童号卡塞尔墨绿校服冰山定妆立绘
* `images/storyboard-01.png`（`21:9`）— 燃烧甲板死攥缆绳流血比手语分镜
