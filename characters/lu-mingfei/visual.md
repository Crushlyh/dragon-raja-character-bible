# 路明非 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍质感 × 暗黑都市奇幻（35mm Kodak Vision3 实拍风格）

## 一、视觉色板与锚点

* **视觉主色调**：`灰蓝` / `墨绿` / `暗金`
* **核心意象符号**：小红点笔记本、枯萎蒲公英、炼金短刀“贪婪”、生命刻度轮盘 iPhone
* **角色一致性锚点**：173cm 极清瘦塌肩少年 + 半长乱黑发 + 眼角微垂（无眼镜）+ 墨绿银边校服 + 玫瑰红领巾 + 暗金炼金短刀（贪婪）

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：18 岁极消瘦中国少年（约 173cm / 腰围二尺一），半长乱糟糟的黑发、眼角微垂带些倦怠自嘲的眼神（原著不戴眼镜）；身着剪裁合体的卡塞尔学院墨绿色修身羊毛西装校服滚银色细边、金色衣扣、白衬衫、深玫瑰红领巾，左胸绣银色世界树校徽；左手插兜，右手垂握一尺长微弯的暗金古铜炼金短刀（贪婪）。

```text
Live-action movie production still, full-body photograph shot on 35mm Kodak Vision3 film with a 50mm prime lens. A real-life 18-year-old very slender Chinese teenage actor (about 173cm, thin lanky build, slightly relaxed shoulders) portraying Lu Mingfei, standing inside a real historic European gothic university library with towering dark oak bookshelves softly out of focus behind him. Unpretentious boy-next-door East Asian face with natural real skin texture, slightly messy medium-short unkempt black hair with loose bangs, subtly downturned tired dark brown eyes carrying quiet melancholy and hidden sharpness, no glasses, and a faint self-deprecating wry half-smile. Wearing an authentic tailored dark emerald-green wool academy blazer with fine silver lapel piping, polished brass-gold buttons, and a small silver-thread World Tree crest embroidered on the left chest pocket, crisp white cotton shirt, deep rose-red silk cravat tie, dark charcoal tailored wool trousers, and black leather derby shoes. Left hand tucked casually in his trouser pocket, right hand loosely holding an authentic weathered one-foot curved dark-bronze-gold antique dagger engraved with fine ancient runes. Natural moody directional window light and warm practical brass library lamp glow, authentic live-action cinema photography, realistic wool and metal textures, subtle 35mm film grain, shallow depth of field, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
```

### B. 高光电影分镜：三峡水底·孤身弑龙（建议比例 `--ar 21:9`）

* **镜头设计**：极宽银幕仰拍视角。深80米幽暗墨绿江水，气泡上升；路明非身穿略显紧身的专业潜水服，眼瞳隐现一丝熔金微光，双手紧握暗金短刀迎向深渊；下方漆黑水体中，一双巨大的黄金龙瞳与炽烈火光正撕裂黑暗扑面而来。

```text
Cinematic wide film still, 80 meters underwater in dark murky emerald river, dramatic low-angle shot. A slender Asian teenage boy in a tight black tactical diving suit, faint golden glow igniting in his dark pupils, gripping a glowing ancient dark-gold short dagger tightly. Above him, a faint rescue line ascends into the light; below him in the pitch-black abyss, a colossal silhouette of a bronze dragon with burning molten-gold eyes and underwater heat distortion lunges upward. Swirling silver air bubbles, intense chiaroscuro lighting, epic tragic sci-fi fantasy cinematography, IMAX, photorealistic textures --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：东京红井与三万米天谴（龙族Ⅲ） / 硬接昆古尼尔（龙族Ⅳ）（跨卷高光补充 · `--ar 21:9`）

```text
Epic cinematic widescreen illustration inside a rain-lashed hospital courtyard at night: a slender 20-year-old Chinese young man in tattered luxury black trench coat spreads both arms wide like a shield in front of a red-haired woman, taking the glowing cursed golden spear Gungnir straight through his torso as dark bronze-gold dragon scales and black wings erupt across his back under 16x fusion power, blinding lightning and crimson sparks tearing the storm apart, semi-realistic anime cinematic painting style, dark urban gothic fantasy, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 卡塞尔墨绿校服定妆立绘（手持炼金短刀“贪婪”）
* `images/portrait-casual.png`（`2:3`）— 日常高中生/戴深紫胶框眼镜形态立绘（可选）
* `images/storyboard-01.png`（`21:9`）— 三峡水底孤身弑龙电影宽银幕分镜
