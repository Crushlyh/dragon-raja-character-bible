# 路明非 — 图片形象资产目录

本目录用于存放 **路明非** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 卡塞尔墨绿校服定妆立绘（手持炼金短刀“贪婪”） | 已生成 |
| `portrait-casual.png` | `2:3` | 日常高中生/戴深紫胶框眼镜形态立绘（可选） | 待生成 |
| `storyboard-01.png` | `21:9` | 三峡水底孤身弑龙电影宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**深绿校服 + 玫瑰红领巾 + 银色世界树校徽 / 暗金炼金短刀（贪婪）**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
