# 梅涅克·卡塞尔 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`暗金` / `铁青` / `炭黑`
* **核心意象符号**：茶色眼镜与金色眼瞳、冷缎花纹钢亚特坎长刀、古银狮心会戒指、长风衣与焦土庄园
* **角色一致性锚点**：茶色眼镜金色眼瞳 + 1900年黑皮手套长风衣 + 亚特坎长刀与铁青龙翼

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：1900 年细雨中的汉堡庄园石阶前，消瘦笔挺的年轻德国贵族身披深色长风衣、戴黑皮手套与茶色眼镜（镜片后透出淡淡金瞳），一手轻按冷缎花纹钢铸造的弧形“亚特坎”长刀，嘴角噙着理想主义者的自信微笑。

```text
Character concept portrait of a slender, dashing 1900s German aristocratic youth (Menelik Cassell) standing on rain-slicked stone steps of a gothic Hamburg manor, wearing a vintage long dark trench coat, black leather gloves with an antique silver ring, and amber-tinted spectacles partially hiding glowing golden eyes, resting one hand on an Ottoman Yatagan sword forged of Damascus steel, heroic melancholic dark fantasy painting, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：1900 年燃烧庄园·爆血决战李雾月（哀悼之翼）（建议比例 `--ar 21:9`）

* **镜头设计**：火光冲天的卡塞尔庄园废墟夜空，失去右臂的梅涅克背后撕裂长出铁青色膜翼，左手反握亚特坎长刀迎着古龙李雾月冲上天穹，耀眼炽白冲击波如高爆核焰般即将吞没整座庄园。

```text
Apocalyptic tragic wide shot at the burning ruins of Cassell Manor in 1900: one-armed Menelik Cassell, dark iron-blue draconic wings tearing from his back under Blood Burst, charges midair gripping his Yatagan blade in his left hand against the winged ancient Tangut dragon Li Wuyue as a blinding miniature-sun explosion (Rhine / Zhulong) begins erupting across the manor grounds, IMAX historical dark fantasy, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 1900年茶色眼镜亚特坎长刀初代领袖立绘
* `images/storyboard-01.png`（`21:9`）— 断臂爆血决战李雾月庄园焦土分镜
