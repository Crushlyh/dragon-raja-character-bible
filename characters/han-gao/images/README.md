# 汉高（北美十三家族领袖） — 图片形象资产目录

本目录用于存放 **汉高（北美十三家族领袖）** 的 35mm 真人电影实拍定妆剧照、服装三视图、情绪表情对照表及高光宽银幕电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 歌剧院密室退休德州骑警与双金枪定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 矮小佝偻体态与牛仔帽西装拐杖三视图 | 待生成 |
| `expression-sheet.png` | `16:9` | 四联核心情绪表情对照表 | 待生成 |
| `storyboard-01.png` | `21:9` | 《龙族Ⅱ》绯红密室蓝龙舌兰会晤“肯德基先生”宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 后续生成 `turnaround.png`、`expression-sheet.png` 与 `storyboard-01.png` 时，统一将 `portrait-main.png` 传入作为角色锚点参考图，锁定：**矮小干瘦佝偻老者体格 + 圆框眼镜 + 佩磨损警徽的棕色牛皮卷檐牛仔帽 + 木拐杖 + 金色炼金双转轮“德州拂晓”**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
