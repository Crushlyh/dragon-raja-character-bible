# 路鸣泽（小魔鬼） — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`漆黑` / `鎏金` / `夕阳血红`
* **核心意象符号**：纯黑小西装、白丝绸领巾、白方口皮鞋、黑海白帆、血色残阳
* **角色一致性锚点**：黑小西装 + 白丝绸领巾 + 白方口皮鞋 + 瓷白皮肤 + 熔金火焰瞳

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：十岁左右极其精致漂亮的东亚少年，面庞圆润、皮肤白皙如瓷，却透着跨越千年的优雅与哀愁；身着剪裁考究的纯黑小夜礼服西装、白色真丝领巾、雪白袜子与白色方口小皮鞋，双瞳如两池流淌的熔融黄金。

```text
Character design of an ethereal, breathtakingly handsome 10-year-old East Asian boy with porcelain skin and an ancient sorrowful yet mischievous smile. Wearing an aristocratic tailored jet-black miniature evening suit, white silk cravat, pristine white socks and vintage white square-toe leather shoes. Eyes glowing like pools of liquid molten gold. Sitting gracefully on an ivy-covered gothic stone ledge, golden sunset light casting a long shadow, eerie surreal dark fairy-tale aesthetic, ultra-detailed painting --ar 2:3 --v 6.1
```

### B. 高光电影分镜：血色夕阳与尖塔告别（建议比例 `--ar 21:9`）

* **镜头设计**：俯仰交错的梦境构图。矛枪般刺向天空的哥特高塔顶端，背后是一轮大得不可思议的血红残阳；小魔鬼背光而立，优雅而漠然地缓缓挥手，眼角隐约滑落两行冰冷泪痕。

```text
Surreal cinematic wide shot at the summit of a needle-like gothic clocktower against an impossibly colossal blood-red setting sun. A small aristocratic boy in a black suit and white silk cravat stands on the edge, backlit by blazing crimson light, gently waving goodbye with an expressionless beautiful face while two faint tears trace his cheeks. Below him is an endless abyss of jagged dark spires and swirling clouds. Dreamlike scale, haunting beauty, Guillermo del Toro meets Makoto Shinkai dark fantasy cinematography --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：三万米高空·熔翼斩白王（龙族Ⅲ下）（跨卷高光补充 · `--ar 21:9`）

```text
Apocalyptic cinematic wide shot in the near-space black stratosphere 30,000 meters above glowing night Tokyo and the sea. A regal boy covered in radiant bronze-and-gold dragon scales with tattered glowing wings locks in midair combat against a monstrous pale-gold winged White King dragon, while six blinding orbital kinetic tungsten rods (Sky Punishment) streak downward from space like judgment spears, epic tragic sci-fi fantasy, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 纯黑礼服+白方口皮鞋哥特石台立绘
* `images/storyboard-01.png`（`21:9`）— 血色残阳与尖塔含泪挥别梦境分镜
