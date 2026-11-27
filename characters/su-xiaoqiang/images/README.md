# 苏晓樯（小天女） — 图片形象资产目录

本目录用于存放 **苏晓樯（小天女）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 明艳千金名牌穿搭定妆立绘 | 待生成 |
| `storyboard-01.png` | `16:9` | 必胜客豪爽干杯立威名场面分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**明艳骄傲高中千金 + 精致名牌穿搭 + 必胜客高举啤酒杯微醺双颊**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
