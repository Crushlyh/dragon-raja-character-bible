# 赵孟华 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`深蓝` / `酒红` / `聚光白`
* **核心意象符号**：剪裁西装、巨大深红玫瑰花束、电影院聚光灯
* **角色一致性锚点**：阳光挺拔高中尖子生 + 西装手捧巨束深红玫瑰 + 电影院刺眼聚光灯

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：自信俊朗的中国高中优等生，身穿笔挺深色西装、手捧一大束深红玫瑰站在电影院舞台聚光灯下，笑容阳光而暗藏居高临下的优越感。

```text
Character portrait of a confident, handsome Chinese high school top student (Zhao Menghua) in a sharp dark tailored suit holding a giant bouquet of deep red roses on a dim movie theater stage, bathed in blinding white spotlight glare, polished charismatic smile hiding subtle arrogance. Dramatic urban cinema lighting, semi-realistic anime painting --ar 2:3 --v 6.1
```

### B. 日常对照分镜：放映厅表白局定格（建议比例 `--ar 16:9`）

* **镜头设计**：电影院舞台聚光灯打在手捧红玫瑰的赵孟华身上，台下众人起哄欢呼；暗影角落里被安排举着字母牌的路明非显得渺小滑稽——下一秒，大门洞开、天光倾泻。

```text
Cinematic wide shot inside a crowded dimly lit Chinese movie theater during a high school graduation party. Under a bright stage spotlight, a handsome boy in a suit kneels holding a huge red rose bouquet toward a girl in white, while students cheer around them and a lonely boy holding a letter sign stands awkwardly in dark shadow at the edge. High contrast youthful drama --ar 16:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 聚光灯下手捧深红玫瑰定妆立绘
* `images/storyboard-01.png`（`16:9`）— 电影院高调表白局对照分镜
