# 赵孟华 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍质感 × 暗黑都市奇幻（35mm Kodak Vision3 500T 实拍风格）

## 一、视觉色板与锚点

* **视觉主色调**：`深蓝` / `酒红` / `聚光白`
* **核心意象符号**：剪裁西装、巨大深红玫瑰花束、电影院聚光灯
* **角色一致性锚点**：180cm 阳光挺拔高中男神 + 利落短发 + 深蓝黑西装手捧巨束深红玫瑰 + 电影院刺眼舞台聚光灯

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：18 岁俊朗挺拔的中国男高中生实拍剧照，利落短发、五官端正阳光却带一丝矜持傲气，身穿笔挺深蓝黑修身西装、白衬衫领带，怀抱一大束深红鲜玫瑰站在陈旧老式电影院木舞台上，头顶白色舞台聚光灯垂直打下、光束中浮尘微现。

```text
Live-action movie production still, three-quarter to full-body photograph shot on 35mm Kodak Vision3 500T film with a 50mm prime lens. A real-life 18-year-old handsome athletic Chinese teenage actor (about 180cm, broad upright posture) portraying Zhao Menghua, standing on the dim wooden stage of an old early-2000s Chinese movie theater auditorium. Clean-cut neat short dark hair, bright confident features with natural real skin texture, polished charismatic smile hiding subtle pride and smugness. Wearing a well-tailored dark navy-black slim suit, crisp white dress shirt, dark silk tie, and polished black dress shoes, holding a large extravagant fresh bouquet of deep crimson red roses wrapped simply in dark paper. Illuminated from above by a harsh practical white theater spotlight beam cutting through dusty air, rows of worn dark red velvet cinema seats receding into dim shadow behind him. Dramatic realistic high-contrast urban cinema lighting, authentic live-action film photography, natural suit drape and real rose petal textures, subtle 35mm film grain, shallow depth of field, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark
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
