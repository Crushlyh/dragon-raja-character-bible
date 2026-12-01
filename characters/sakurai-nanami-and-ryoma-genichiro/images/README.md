# 樱井七海 & 龙马弦一郎 — 图片形象资产目录

本目录用于存放 **樱井七海 & 龙马弦一郎** 的真人定妆剧照、三视图、表情对照表及电影宽银幕高光分镜成图，统一遵循 **35mm 真人电影实拍美学**。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `16:9` | 醒神寺露台樱井七海与龙马弦一郎双人定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 职场套装/黑留袖和服与西装/航空自卫队军装三视图参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 五态核心情绪表情表实拍参考 | 待生成 |
| `storyboard-01.png` | `21:9` | 红井公路血夜龙马弦一郎死握对讲机敲石发讯宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主定妆 Prompt 生成 `portrait-main.png`。
2. 生成 `turnaround.png`、`expression-sheet.png` 与 `storyboard-01.png` 时，将 `portrait-main.png` 作为双人演员与服化道锁定参考（`<Picture 1>`），锁定：**樱井七海深红粗框眼镜/端庄白套装与黑留袖和服 + 龙马弦一郎一丝不苟发型/倦容西装与航空自卫队一等空佐军装**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
