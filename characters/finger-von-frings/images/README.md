# 芬格尔·冯·弗林斯 — 图片形象资产目录

本目录用于存放 **芬格尔·冯·弗林斯** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 303宿舍邋遢狗仔师兄定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 演员三视图与服化道定妆参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四联核心情绪与战备反差表情表 | 待生成 |
| `storyboard-01.png` | `21:9` | 午夜新闻室高举青铜城胶片黑客救场分镜 | 待生成 |
| `storyboard-02.png` | `21:9` | 《龙族Ⅳ》暴雨高架路拔刀化“暝杀炎魔刀”断桥分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**蒲公英乱发 + 浓密胡茬 + 银灰精明眼眸 + 皱巴墨绿格子衬衫**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
