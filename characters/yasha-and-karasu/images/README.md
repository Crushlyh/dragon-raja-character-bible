# 夜叉 & 乌鸦 — 图片形象资产目录

本目录用于存放 **夜叉 & 乌鸦** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `16:9` | 新宿街头执行局双雄并肩定妆照 | 待生成 |
| `storyboard-01.png` | `21:9` | 夜叉死守辉夜姬机房自爆分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图时，将 `portrait-main.png` 作为角色参考图，锁定：**一壮一瘦黑西装浮世绘内衬搭档 + 双管猎枪与加长弹匣冲锋枪**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
