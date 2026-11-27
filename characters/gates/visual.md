# Gates（“钥匙”） — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`奶白` / `淡金` / `幽蓝`
* **核心意象符号**：奶牛连身婴儿服、奶嘴、淡金黄金瞳、青铜城门扉
* **角色一致性锚点**：奶牛连身婴儿服 + 奶嘴 + 淡金黄金瞳 + 潜水钟/船舱

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：身着黑白奶牛连身婴儿服、口衔奶嘴的幼小婴儿，稀松柔软胎毛，却在幽暗潜水舱灯光中睁开一双庄严肃穆如神父般的淡金色黄金瞳。

```text
Surreal cinematic character concept of a tiny baby boy (Gates) with wispy baby hair wearing a cute black-and-white cow-print onesie and holding a pacifier, sitting inside a dimly lit metallic tactical diving pod. His eyes glow with ancient pale-gold dragon pupils, wearing an impossibly solemn priest-like gaze as faint golden alchemical runes shimmer in the air around a locked bronze hatch. Moody dark sci-fi fantasy painting --ar 2:3 --v 6.1
```

### B. 高光电影分镜：摩尼亚赫号·钥匙启门（建议比例 `--ar 16:9`）

* **镜头设计**：暴风雨船舱与水下声呐屏之间，奶牛服婴儿淡金瞳孔映出青铜城全息迷宫路径，令周围全副武装的执行部专员屏息凝神。

```text
Cinematic wide shot inside the dimly lit green-glowing sonar cabin of a stormy research vessel. A tiny infant in a cow-print onesie sits calmly on a steel chart table, pale-gold dragon eyes reflecting complex glowing ancient bronze labyrinth pathways while amazed tactical agents watch in hushed awe. Rain pounding portholes, dramatic sci-fi fantasy thriller lighting --ar 16:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 奶牛婴儿服+神父般淡金黄金瞳概念立绘
* `images/storyboard-01.png`（`16:9`）— 船舱声呐屏前启门洞悉青铜城路径分镜
