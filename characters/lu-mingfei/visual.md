# 路明非 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`灰蓝` / `墨绿` / `暗金`
* **核心意象符号**：小红点笔记本、枯萎蒲公英、炼金短刀“贪婪”、生命刻度轮盘 iPhone
* **角色一致性锚点**：深绿校服 + 玫瑰红领巾 + 银色世界树校徽 / 暗金炼金短刀（贪婪）

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：18岁消瘦中国少年，微乱黑发，微垂的倦怠眼神却暗藏锐意；身着剪裁合体的卡塞尔学院墨绿色修身西装校服、白衬衫、深玫瑰红领巾，左胸绣银色世界树校徽；单手插兜，另一手垂握一柄泛着暗金微光的一尺长曲刃炼金短刀（贪婪）。

```text
Character concept sheet of an 18-year-old slender Chinese boy, slightly messy black hair, tired yet secretly sharp dark eyes, subtle self-deprecating smirk. Wearing a tailored dark emerald green gothic academy blazer, crisp white shirt, deep rose-red cravat, silver World Tree crest embroidered on chest. Holding a one-foot slightly curved dark-gold alchemical dagger glowing faintly with runes. Moody rim lighting, gothic library background out of focus, semi-realistic anime cinematic painting style, intricate fabric texture, melancholic atmosphere, 8k --ar 2:3 --v 6.1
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
