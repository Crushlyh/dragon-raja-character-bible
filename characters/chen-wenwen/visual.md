# 陈雯雯 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍质感 × 怀旧青春电影胶片（35mm Kodak Portra 实拍风格）

## 一、视觉色板与锚点

* **视觉主色调**：`纯白` / `淡青` / `暖阳米`
* **核心意象符号**：纯白棉布裙、HelloKitty 发卡、蕾丝白短袜、风铃草、杜拉斯《情人》
* **角色一致性锚点**：165cm 纤弱素白少女 + 细软黑长直发 + 粉白发卡 + 纯白棉布裙与蕾丝白短袜 + 杜拉斯《情人》+ 午后走廊白窗帘柔光

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：午后阳光洒落的 2000 年代南方中学走廊木长椅上，165cm 清瘦素白的黑长直中国女高中生实拍人像，穿着阳光下微微透光的纯白棉布连衣裙、蕾丝边白短袜与平底黑皮鞋，发间别着小巧粉白发卡，低头静读翻旧的杜拉斯《情人》，长椅旁放着一束淡蓝紫风铃草，白棉窗帘在午后微风中轻拂。

```text
Live-action movie production still, three-quarter to full-body photograph shot on 35mm Kodak Portra film with a 50mm prime lens, Wong Kar-wai nostalgic warm-cyan cinematography. A real-life 18-year-old delicate Chinese actress (165cm, slender fragile frame) portraying Chen Wenwen, seated quietly on a worn wooden bench in a sunlit early-2000s southern Chinese high school concrete corridor. Pale fair natural skin with soft realistic texture, minimal bare-faced beauty, gentle clear dark eyes reflecting soft afternoon light, quiet wistful literary expression, silky fine straight long jet-black hair parted naturally and pinned on one side with a tiny cute white-and-pink hairpin. Wearing a pure white lightweight cotton knee-length dress glowing softly in backlit sunlight, delicate white lace-trimmed ankle socks, and plain flat black leather Mary Jane shoes. Holding an open worn vintage paperback novel gently in her hands, with a small tied bunch of pale blue bellflowers resting on the wooden bench beside her. Billowing translucent white cotton curtains fluttering in the warm afternoon breeze along the corridor windows, dappled golden-cyan sunlight and floating natural dust in the air, authentic live-action Chinese youth film photography, natural cotton creases, subtle 35mm film grain, shallow depth of field, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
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
