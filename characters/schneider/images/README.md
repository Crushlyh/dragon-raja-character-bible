# 冯·施耐德教授 — 图片形象资产目录

本目录用于存放 **冯·施耐德教授** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 黑面罩+氧气小车冷血执行部长定妆立绘 | 待生成 |
| `storyboard-01.png` | `21:9` | 图书馆深夜教授铁三角对峙群像分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**黑色呼吸面罩 + 暗色旧伤疤痕 + 输氧钢瓶小车 + 钢灰冷瞳 + 漆黑西装**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
