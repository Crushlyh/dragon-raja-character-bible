# 贝奥武夫（嗜龙血者） — 图片形象资产目录

本目录用于存放 **贝奥武夫（嗜龙血者）** 的 35mm 真人电影实拍定妆剧照、服装三视图、情绪表情对照表及高光宽银幕电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 英灵殿阴影深色礼服与手背白鳞定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 演员全身三视图与白鳞手背材质参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四联核心情绪表情对照表 | 待生成 |
| `storyboard-01.png` | `21:9` | 《龙族Ⅳ》英灵殿全息揭露尼伯龙根计划逼宫分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 后续生成 `turnaround.png`、`expression-sheet.png` 与 `storyboard-01.png` 时，统一将 `portrait-main.png` 传入作为角色锚点参考图，锁定：**苍白石灰岩般消瘦面庞 + 银白后梳短发 + 深黑羊毛元老礼服 + 苍老手背细密白色鳞片 + 血色黄金瞳**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
