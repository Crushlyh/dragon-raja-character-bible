# 苏晓樯（小天女） — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`玫红` / `香槟金` / `午夜蓝`
* **核心意象符号**：名牌服饰、宝马奔驰座驾、必胜客啤酒杯
* **角色一致性锚点**：明艳骄傲高中千金 + 精致名牌穿搭 + 必胜客高举啤酒杯微醺双颊

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：明艳张扬的中国高中豪门千金，精致微卷黑发、时尚名牌服饰，眼角眉梢写满骄傲，在暖黄灯光餐厅中豪爽举起啤酒杯、脸颊微红。

```text
Character portrait of a glamorous, proud Chinese high school heiress (Su Xiaoqiang), chic designer fashion outfit, bright expressive eyes full of fierce pride and subtle vulnerability, boldly raising a chilled beer glass in a warm bustling pizza restaurant with slightly flushed cheeks. Rich urban night bokeh through rain-flecked window, semi-realistic cinematic anime painting --ar 2:3 --v 6.1
```

### B. 日常对照分镜：必胜客干杯立威（建议比例 `--ar 16:9`）

* **镜头设计**：温暖喧闹的餐厅卡座，小天女仰头豪爽干掉啤酒杯震住全场，眼神倔强而闪亮；一旁的路明非目瞪口呆。

```text
Cinematic medium shot inside a warmly lit Chinese Pizza Hut restaurant at night. A dazzling, proud Chinese high school girl in chic designer clothes stands up boldly raising a glass of beer with flushed cheeks and defiant sparkling eyes, stunning her classmates around the booth. Nostalgic youthful urban cinema lighting --ar 16:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 明艳千金名牌穿搭定妆立绘
* `images/storyboard-01.png`（`16:9`）— 必胜客豪爽干杯立威名场面分镜
