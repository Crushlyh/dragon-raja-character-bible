# 陈雯雯 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`纯白` / `淡青` / `暖阳米`
* **核心意象符号**：纯白棉布裙、HelloKitty 发卡、蕾丝白短袜、风铃草、杜拉斯《情人》
* **角色一致性锚点**：黑长直发 + HelloKitty 发卡 + 纯白棉布裙 + 杜拉斯《情人》+ 午后走廊柔光

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：午后阳光洒落的中学走廊长椅上，清瘦苍白的黑长直中国高中女生穿着纯白棉布连衣裙、蕾丝白短袜，发间别着 HelloKitty 发卡，低头静读杜拉斯《情人》，怀边放着一束淡紫风铃草，画面笼罩在怀旧柔焦光晕里。

```text
Character portrait of a delicate pale Chinese high school girl (Chen Wenwen) in a pure white cotton dress and white lace ankle socks, silky straight long black hair with a small cute hairpin, reading Marguerite Duras's The Lover on a sunlit old school corridor bench beside a bouquet of bellflowers. Drifting white curtains in warm afternoon breeze, nostalgic Wong Kar-wai warm-cyan sunlit soft focus, semi-realistic anime painting --ar 2:3 --v 6.1
```

### B. 日常对照分镜：午后白床单与走廊长椅（建议比例 `--ar 16:9`）

* **镜头设计**：怀旧青春片构图：风吹起走廊晾晒的纯白床单，阳光穿透布面洒在低头看书的陈雯雯身上，远景角落里站着不敢靠近、只能默默张望的路明非。

```text
Nostalgic cinematic wide shot of a southern Chinese high school corridor in late afternoon sunlight. Billowing white cotton sheets drying in the breeze frame a delicate black-haired girl in a white dress reading quietly on a wooden bench, while in the shadowed foreground far away, an awkward shy teenage boy watches her silently. Golden dust motes, bittersweet coming-of-age cinema aesthetic --ar 16:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 纯白棉布裙午后走廊怀旧定妆立绘
* `images/storyboard-01.png`（`16:9`）— 白床单午后走廊远远凝望对照分镜
