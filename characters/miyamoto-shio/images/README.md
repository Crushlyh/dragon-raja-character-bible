# 宫本志雄 — 图片形象资产目录

本目录用于存放 **宫本志雄** 的真人定妆剧照、三视图、表情对照表及电影宽银幕高光分镜成图，统一遵循 **35mm 真人电影实拍美学**。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 铁穹神殿白实验服玳瑁眼镜定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 白色实验服与红井工程配刀装束三视图参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四态核心情绪表情表实拍参考 | 待生成 |
| `storyboard-01.png` | `21:9` | 红井隧道超级掘进机狂笑破壁殉职宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主定妆 Prompt 生成 `portrait-main.png`。
2. 生成 `turnaround.png`、`expression-sheet.png` 与 `storyboard-01.png` 时，将 `portrait-main.png` 作为演员与服化道锁定参考（`<Picture 1>`），锁定：**不到30岁清秀端正青年学者 + 古板玳瑁框眼镜 + 整洁黑发 + 白色实验服**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
