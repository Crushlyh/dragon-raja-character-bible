# 奥丁（Odin） — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`白银` / `深宝蓝` / `熔岩橙` / `裹尸布白`
* **核心意象符号**：白银面具熔岩瞳、深蓝风氅与红符白裹尸布、八足金鳞天马斯莱普尼尔、神枪昆古尼尔
* **角色一致性锚点**：白银面具喷熔岩金光 + 血符白裹尸布与深蓝风氅 + 八足金鳞天马 + 枯枝神枪昆古尼尔

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：暴雨蒸腾成浓白雾气的深夜高架路中央，威严神明骑在鼻孔喷吐蓝电的八足金鳞天马斯莱普尼尔背上，暗金甲胄外披深蓝风氅、内缠写满血红符文的紧身白衣，白银面具孔洞内喷薄赤金熔岩光芒，手中斜指一截枯枝般却流转死气金芒的神枪昆古尼尔。

```text
Character concept portrait of the terrifying Dragon Lord Odin astride his eight-legged golden-scaled stallion Sleipnir with lightning sparking from its nostrils on a boiling mist-shrouded highway storm: draped in a deep royal blue cloak over dark-gold armor and blood-runed white mummy wrappings, wearing a smooth silver mask whose eye and mouth slits blaze with molten lava light, holding the jagged glowing twig-like spear Gungnir, surrounding storm rain instantly vaporizing into white steam, dark mythic fantasy art, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：镜面降临与八足天马折戟（龙族Ⅳ）（建议比例 `--ar 21:9`）

* **镜头设计**：圣心仁爱医院花园郁金香瞬间变黑枯萎，奥丁从雨夜中压境逼近，手中昆古尼尔牵引出不可斩断的致命命运红金丝线，直指挡在诺诺身前张开双臂的黑翼少年。

```text
Epic apocalyptic cinematic wide shot in a rain-drenched hospital garden where flowers blacken and wither instantaneously: Odin astride eight-legged lightning horse Sleipnir hurls the radiant cursed spear Gungnir tethered by an unbreakable fate thread toward a red-haired woman, as a lone dragon-winged boy leaps into its path taking the divine strike head-on, blinding crimson-gold impact, IMAX mythic dark fantasy, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 白银面具深蓝风氅八足天马执昆古尼尔立绘
* `images/storyboard-01.png`（`21:9`）— 奥丁投出昆古尼尔与路明非硬接对撞分镜
