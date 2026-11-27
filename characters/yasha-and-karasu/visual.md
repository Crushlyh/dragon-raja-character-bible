# 夜叉 & 乌鸦 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`浮世绘黑` / `鳄鱼皮棕` / `火药灰`
* **核心意象符号**：45码鳄鱼皮鞋与双管猎枪（夜叉）、细框眼镜与绑胶带双弹匣冲锋枪（乌鸦）、防晒油笑话
* **角色一致性锚点**：一壮一瘦黑西装浮世绘内衬搭档 + 双管猎枪与加长弹匣冲锋枪

## 二、AI 绘图提示词

### A. 双人对照立绘卡（建议比例 `--ar 16:9`）

* **画面锚点**：新宿暴雨街头闪烁的霓虹下，魁梧狂放、扛双管猎枪的夜叉与瘦削苍白、戴细框眼镜提着双胶带捆绑冲锋枪的乌鸦并肩靠在黑车旁，西装内衬微露绚丽浮世绘。

```text
Dual character concept art on a rain-slicked Shinjuku alley at night: left, a massive rugged Yakuza enforcer (Yasha) in black suit with alligator loafers and a double-barreled shotgun grinning wildly; right, a pale lean sharp-eyed tactician (Karasu) in thin glasses holding a dual-taped submachine gun and katana cleaning kit, both wearing coats lined with subtle Ukiyo-e silk, darkly comedic Yakuza thriller painting style, 8k --ar 16:9 --v 6.1
```

### B. 高光电影分镜：夜叉爆破辉夜姬机房 / 乌鸦转交双刀（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：源氏重工深处被水泥封死入口的幽蓝主机房内，夜叉点燃雪茄大笑引爆整面服务器机柜与扑来的死侍群同归于尽。

```text
Heroic explosive wide shot inside the glowing blue Kaguyahime server vault buried under Genji Heavy Industries: bruised and laughing defiantly with a cigar between his teeth, giant Yasha detonates C4 charges across towering server racks to engulf swarming monsters in blinding orange-blue fire, sacrificing himself to protect the family secrets, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 新宿街头执行局双雄并肩定妆照
* `images/storyboard-01.png`（`21:9`）— 夜叉死守辉夜姬机房自爆分镜
