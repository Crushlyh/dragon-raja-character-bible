# 陈雯雯 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 宽银幕怀旧青春剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`纯白` / `淡青` / `暖阳米`
* **核心意象符号**：纯白棉布裙、粉白简约蝴蝶结发卡、蕾丝白短袜、淡蓝风铃草、泛黄文艺平装小说
* **身高比例与演员选角锚点**：**18 岁（《龙族Ⅳ》22 岁）｜ 赤足 165cm / 着平底鞋 167cm**；纤弱单薄、面色略带大病初愈的素白质感；按清纯灵秀一线青春片女主角选角，**生活里从不戴棒球帽遮掩细软黑长直发**。
* **角色一致性锚点**：165cm 清纯灵秀 18 岁少女 + 细软黑长直发（不戴棒球帽）+ 粉白发卡 + 纯白棉布裙与蕾丝白短袜 + 午后走廊白窗帘柔光
* **英文短视觉锁（`short_anchor_en`）**：`Chen Wenwen (real-life 18yo 165cm delicate pale Chinese actress, silky fine straight jet-black long hair with small cute pink-white hairpin, no baseball cap, gentle clear dark eyes, pure white cotton dress and lace ankle socks)`
* **视觉红线（DON'T）**：实体定妆与所有日常分镜严禁戴棒球帽；严禁烫波浪卷发或妖艳浓妆；严禁任何非真人影视实拍的平涂绘画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：午后阳光洒落的 2000 年代南方中学走廊木长椅上，清纯灵动、面容和谐秀美的 18 岁中国青春片女一号实拍中景人像，细软黑长直发别着小巧粉白蝴蝶结发卡，穿微透光纯白棉布裙、微侧身静读泛黄旧版平装小说，长椅旁放着一束淡蓝风铃草，白棉窗帘在午后微风中轻扬。

```text
Prestige Chinese youth romance film still, cinematic medium three-quarter portrait shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke prime lens, Shunji Iwai and Wong Kar-wai luminous golden-cyan afternoon cinematography. A breathtakingly pure, tender 18-year-old Chinese youth-cinema lead actress portraying Chen Wenwen, natural harmonious delicate East Asian features, luminous fair youthful skin, gentle deer-like clear dark eyes, soft wistful serene expression looking gently three-quarters off-camera with quiet natural grace. Fine silky straight jet-black long hair tucked softly behind one ear with a tiny cute white-and-pink bow hairpin. Seated naturally on a sunlit vintage wooden bench in an early-2000s southern Chinese high school corridor, wearing a breezy pure white lightweight cotton dress softly glowing in afternoon backlight, gently holding an open worn vintage paperback novel in her lap with a small tied bunch of pale blue bellflowers beside her. Sheer white cotton curtains billowing gracefully in the warm afternoon breeze along the corridor windows, dreamy golden-cyan lens bloom and creamy shallow depth of field, flattering soft cinema lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人青春电影定妆与连戏参考板（左半部为纯白轻薄棉布裙 + 蕾丝白短袜 + 平底黑皮鞋三视图站姿，呈现 165cm 纤弱单薄体态与不戴帽的细软黑长直发；右半部四格特写呈现 `quiet_reading_serene` 垂眸静读、`polite_distant_smile` 礼貌分寸微笑、`shy_blush_whisper` 泛红羞怯轻应、`teary_goldfish_plea` 雨夜泪肿惊惶）。

```text
Live-action film costume fitting and continuity reference sheet on a soft neutral cream-grey studio backdrop, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens. Featuring the exact same delicate 18-year-old Chinese actress portraying Chen Wenwen (165cm, slender pale frame, fine silky straight jet-black long hair with a tiny white-and-pink bow hairpin, no baseball cap, gentle clear dark eyes). Left side shows full-body front, side profile, and back turnaround views in a breezy pure white cotton dress, white lace-trimmed ankle socks, and flat black leather shoes while holding a vintage paperback novel. Right side shows a 2x2 grid of close-up cinematic headshots capturing four key expressions: serene quiet reading downward gaze, polite gentle distant smile, shy blushing whisper under warm light, and tear-swollen desperate plea in faint damp rain streaks. Soft flattering youth-cinema studio lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### C. 高光电影剧照分镜：午后白床单与走廊长椅（建议比例 `--ar 16:9`）

* **镜头设计**：怀旧青春电影宽画幅构图：微风吹起走廊晾晒的纯白棉布床单，午后金青斜阳穿透布面洒在低头看书的陈雯雯身上，远景走廊冷暗阴影角落里站着不敢靠近、只能默默张望的路明非。

```text
Live-action Chinese youth romance film still, shot on ARRI Alexa 65 with anamorphic cinema prime lens, nostalgic wide composition along a sunlit early-2000s southern Chinese high school corridor in late afternoon. Sheer billowing white cotton bedsheets drying in the breeze softly veil and frame a delicate 18-year-old Chinese girl with fine straight jet-black hair in a pure white cotton dress reading quietly on a wooden bench, while in the shadowed foreground far down the corridor, a slim shy teenage boy watches her silently from behind a concrete pillar. Floating golden dust motes, luminous golden-cyan natural window bloom, bittersweet coming-of-age cinema cinematography, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

## 三、图片形象存放清单

生成定妆剧照、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 纯白棉布裙午后走廊怀旧定妆剧照
* `images/turnaround.png`（`16:9`）— 纯白棉布裙与蕾丝白短袜三视图全身参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪特写表情表
* `images/storyboard-01.png`（`16:9`）— 白床单午后走廊远远凝望对照电影分镜
