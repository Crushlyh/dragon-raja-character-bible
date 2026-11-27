# 曼施坦因教授 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`铁灰` / `暗金` / `煤黑`
* **核心意象符号**：锃亮光头、圆框眼镜、烟斗、风纪委员会罚单
* **角色一致性锚点**：光头 + 圆框眼镜 + 烟斗 + 深灰严肃西装扑克脸

## 二、AI 绘图提示词

### A. 角色立绘人设卡（单人立绘）（建议比例 `--ar 2:3`）

* **画面锚点**：五十岁左右光头严肃的德国教授，戴金属圆框眼镜、嘴角抿紧、手持老式木质烟斗，身着笔挺铁灰色三件套西装，眼神看似严厉却藏着一丝老谋深算的纵容。

```text
Character portrait of a stern 50-year-old bald German professor (Professor Manstein) wearing vintage round wire-rimmed glasses, keeping an immaculate poker face while holding a classic wooden smoking pipe. Dressed in a razor-neat charcoal grey three-piece suit inside a grand gothic university office with ledgers and stained glass behind him. Subtle shrewd warmth hidden behind strict eyes, moody chiaroscuro painting style --ar 2:3 --v 6.1
```

### B. 教授铁三角合传分镜：图书馆深夜对峙（共享）（建议比例 `--ar 21:9`）

* **镜头设计**：十米高的哥特图书馆深夜对峙群像。曼施坦因居中抽烟斗强装镇定，左侧是拉氧气车步出暗影的施耐德，右侧是紧张抓发的古德里安。

```text
Cinematic three-character noir still inside a grand ten-meter-tall gothic library hall at midnight, lit by dim warm iron wall sconces and deep blue shadows. On the left, stepping out of shadow, a gaunt menacing 50-year-old German man in a black suit wearing a black breathing mask over dark scarred skin, pulling a small wheeled oxygen tank cart, razor-cold steel-grey eyes (Professor Schneider). Center, a bald stern professor with round glasses smoking a pipe, trying to keep a poker face (Professor Manstein). On the right, a burly 190cm silver-haired eccentric professor scratching his messy hair nervously (Professor Guderian). Hitchcockian suspense atmosphere, rich wood and leather textures --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 光头圆眼镜叼烟斗风纪官定妆立绘
* `images/storyboard-01.png`（`21:9`）— 图书馆深夜教授铁三角对峙群像分镜
