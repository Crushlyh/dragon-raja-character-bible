# 犬山贺 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`素白` / `暗金` / `靛青`
* **核心意象符号**：白发剑道服、名刀“鬼丸国纲”、玉藻前俱乐部、九阶极速残影
* **角色一致性锚点**：花白头发和蔼笑脸剑圣 + 复古和服剑道装 + 名刀“鬼丸国纲”

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：东京豪华剑道馆木廊前，花白头发笑容爽朗却气质如出鞘名刃般的老人身着深靛青剑道服与白色羽织，双手按着传世太刀“鬼丸国纲”，周身空气因极速残影微微扭曲。

```text
Character concept portrait of a venerable silver-haired Japanese swordmaster (Inuyama Ga) wearing traditional dark indigo Hakama and white Haori inside an ornate wooden dojo, warm rugged laugh contrasting with razor-sharp kendo master aura, gripping the legendary katana Onimaru Kunitsuna with faint supersonic air distortion trails around his silhouette, semi-realistic anime cinematic painting, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：玉藻前之夜·鬼丸护友（龙族Ⅲ中）（建议比例 `--ar 21:9`）

* **镜头设计**：玻璃穹顶轰然碎裂，高射机枪火舌倾泻而下，犬山贺飞身将黑西装昂热死死护在身下，鬼丸国纲在暴雨弹幕中迸出漫天火星。

```text
Heartbreaking action wide shot inside a shattered glass-roofed Japanese club hall: heavy machine gun tracer fire rains down from above as silver-haired Inuyama Ga leaps midair holding Onimaru Kunitsuna to shield silver-haired Principal Anjou beneath him, bright orange sparks exploding across the katana blade in torrential rain, IMAX dark fantasy action, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 靛青剑道服按刀鬼丸国纲定妆立绘
* `images/storyboard-01.png`（`21:9`）— 以鬼丸国纲护心替昂热挡尽机枪弹雨分镜
