# 苏小妍（兼述继父鹿天铭） — 图片形象资产目录

本目录用于存放 **苏小妍** 的 35mm 真人电影实拍定妆剧照、服装三视图、情绪表情对照表及高光宽银幕电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 圣心仁爱医院病房真丝睡裙抱枕定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 舞者体型与睡裙/水钻拖鞋全身三视图参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四联核心情绪表情对照表 | 待生成 |
| `storyboard-01.png` | `21:9` | 《龙族Ⅳ》炽热医院走廊尼伯龙根唤出楚子航宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 后续生成 `turnaround.png`、`expression-sheet.png` 与 `storyboard-01.png` 时，统一将 `portrait-main.png` 传入作为角色锚点参考图，锁定：**冻龄古典鹅蛋脸 + 柔顺中长黑发 + 舞者纤美修长体态 + 米白花边真丝睡裙**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
