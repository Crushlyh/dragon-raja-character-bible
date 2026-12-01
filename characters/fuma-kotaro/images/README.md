# 风魔小太郎 — 图片形象资产目录

本目录用于存放 **风魔小太郎** 的真人定妆剧照、三视图、表情对照表及电影宽银幕高光分镜成图，统一遵循 **35mm 真人电影实拍美学**。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 黑和服呢子披肩握怀剑雨夜定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 黑色和服、呢子披肩与战损态三视图参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四态核心情绪表情表实拍参考 | 待生成 |
| `storyboard-01.png` | `21:9` | 高天原天台举汽油桶冲向风间琉璃火柱殉道宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主定妆 Prompt 生成 `portrait-main.png`。
2. 生成 `turnaround.png`、`expression-sheet.png` 与 `storyboard-01.png` 时，将 `portrait-main.png` 作为演员与服化道锁定参考（`<Picture 1>`），锁定：**70余岁精铁般冷峻的白发老人 + 黑色传统和服与炭黑呢子披肩 + 烟斗与怀剑**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
