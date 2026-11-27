# 酒德亚纪 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`幽蓝` / `青铜绿` / `暖金`
* **核心意象符号**：纳米潜水服、水下锚定钢爪、黄铜罐、遗像前的白玫瑰
* **角色一致性锚点**：温婉坚毅日本女专员 + 纳米潜水服 + 锚定钢爪 + 潜水灯暖光

## 二、AI 绘图提示词

### A. 角色立绘人设卡（水下守护形态）（建议比例 `--ar 2:3`）

* **画面锚点**：温婉却眼神极其坚毅的日本女性执行部专员，身着深色高科技纳米战术潜水服，头盔灯光洒落在清秀沉静的面庞上，脚踏金属锚定钢爪，怀抱沉重斑驳的古代青铜黄铜罐浮沉于幽蓝深水之中。

```text
Character concept portrait of a gentle yet fiercely determined Japanese female tactical diver (Sakadoku Aki), 50 meters underwater in deep eerie teal Yangtze River currents. Wearing a sleek dark high-tech nano diving suit with helmet visor glowing softly over her tear-bright resolute eyes, metallic anchor claws on her dive fins, clutching an ancient corroded bronze urn tightly to her chest. Beams of xenon dive light piercing swirling silt and rising silver bubbles, poignant tragic sci-fi fantasy painting --ar 2:3 --v 6.1
```

### B. 高光电影分镜：青铜地宫·最后的唇语（与叶胜共镜）（建议比例 `--ar 21:9`）

* **镜头设计**：坍塌的古老青铜水下地宫特写。亚纪举起潜水手电照亮头盔面罩内满是泪痕的脸，无声说出压抑五年的告白，与叶胜隔着冰冷江水相拥道别。

```text
Heart-wrenching cinematic close-up underwater inside a collapsing ancient bronze city. Towering corroded bronze walls and serpent-headed statues topple in turbulent dark water behind them. A Japanese female diver holds her dive flashlight up to illuminate her own tear-streaked face inside her helmet glass, silently mouthing a final confession. Facing her, her Chinese partner tilts his mouth into a familiar roguish, reassuring smile, silently mouthing I love you too before pulling her into a fierce embrace. Floating bronze dust, fractured shafts of cold light, tragic romantic masterpiece --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 水下怀抱黄铜罐坚毅定妆立绘
* `images/storyboard-01.png`（`21:9`）— 青铜地宫最后的无声唇语告别分镜（与叶胜共享）
