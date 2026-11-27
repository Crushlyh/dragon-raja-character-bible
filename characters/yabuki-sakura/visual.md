# 矢吹樱 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`玄黑` / `樱粉` / `冷银`
* **核心意象符号**：高马尾黑西装平光镜、金属丝连身忍者内甲、30克涂毒银蝶飞刃、东京塔250米避雷针
* **角色一致性锚点**：高挑黑西装马尾冷艳秘书 + 平光眼镜 + 环绕周身盘旋的银蝶飞刃

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：身姿高挑纤瘦的日本冷艳女忍者助理身穿修身黑西装与暗藏紧身金属内甲，黑发高马尾与细框眼镜透着清寒梅香气质，数十枚薄如蝉翼的银色飞刃正借微风在她指尖环绕悬浮。

```text
Character concept portrait of a tall, slender, pale Japanese female ninja assistant (Yabuki Sakura) wearing a sharp tailored black pantsuit over a sleek metallic-weave stealth undersuit, high black ponytail, thin-rimmed glasses, dozens of razor-sharp tiny silver throwing blades hovering magically in gentle wind currents around her fingertips, cold plum-blossom moonlight atmosphere, semi-realistic anime cinematic painting, 8k --ar 2:3 --v 6.1
```

### B. 高光电影分镜：东京塔 250 米·最后的鞠躬（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：暴雨夜高耸入云的东京塔塔尖避雷针旁，满身血痕的矢吹樱对着远处大厦深深鞠躬道别，脚下黑色风衣猎猎飞扬，与扑上来的死侍群共同坠向万丈灯火。

```text
Heartbreaking cinematic wide shot at the stormy 250-meter spire of Tokyo Tower at night: a wounded black-suited Japanese female assassin bleeding from her sleeve stands on the narrow steel antenna beam surrounded by leaping monsters, bowing gracefully with a serene farewell smile before falling backward into glowing neon Tokyo clouds below, IMAX tragic action cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 高马尾黑西装操控银刃悬浮立绘
* `images/storyboard-01.png`（`21:9`）— 东京塔 250 米塔尖含笑鞠躬坠落分镜
