# 座头鲸 & 藤原勘助 — 图片形象资产目录

本目录用于存放 **座头鲸 & 藤原勘助** 的真人定妆剧照、三视图、表情对照表及电影宽银幕高光分镜成图，全员统一遵循 **35mm 真人电影实拍美学**。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `16:9` | 高天原水族馆大厅座头鲸与藤原勘助双人定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 双人身高体型、海蓝缎面西装与风林火山和服及舞台造型三视图参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 五态核心情绪表情表实拍参考 | 待生成 |
| `storyboard-01.png` | `21:9` | 海啸酒窖锁门握钢管迎战死侍宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主定妆 Prompt 生成 `portrait-main.png`。
2. 生成 `turnaround.png`、`expression-sheet.png` 与 `storyboard-01.png` 时，将 `portrait-main.png` 作为演员与服化道锁定参考（`<Picture 1>`），锁定：**座头鲸光头蓝鲸刺青/钢刷胡须/大墨镜/海蓝缎面西装 + 藤原勘助近两米120公斤相扑体格/武士头/风林火山和服**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
