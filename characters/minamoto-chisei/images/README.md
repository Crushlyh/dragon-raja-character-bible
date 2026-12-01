# 源稚生 — 图片形象资产目录

本目录用于存放 **源稚生** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 浮世绘内衬黑风衣双刀大家长天台雨夜定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 黑风衣双刀演员全身三视图定妆参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四联情绪与王权/血泪特写表情表 | 待生成 |
| `storyboard-01.png` | `21:9` | 壁画厅言灵·王权重力碎地压制宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图时，将 `portrait-main.png` 作为角色参考图，锁定：**苍白俊美冷脸 + 浮世绘内衬黑风衣 + 蜘蛛切与童子切双刀**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
