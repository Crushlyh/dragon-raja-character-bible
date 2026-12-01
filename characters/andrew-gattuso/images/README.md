# 安德鲁·加图索 — 图片形象资产目录

本目录用于存放 **安德鲁·加图索** 的 35mm 真人电影实拍定妆剧照、服装三视图、情绪表情对照表及高光宽银幕电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 英灵殿炭灰三件套钦差正装定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 微胖体型与法务正装全身三视图 | 待生成 |
| `expression-sheet.png` | `16:9` | 四联自负、宿醉、暴怒与社死表情表 | 待生成 |
| `storyboard-01.png` | `21:9` | 《龙族Ⅱ》英灵殿听证会遭全场嘲笑社死宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 后续生成 `turnaround.png`、`expression-sheet.png` 与 `storyboard-01.png` 时，统一将 `portrait-main.png` 传入作为角色锚点参考图，锁定：**微胖白皙中年欧洲脸庞 + 梳理严整的棕灰背头 + 炭灰三件套贵族西装 + 《亚伯拉罕血统契》法典**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
