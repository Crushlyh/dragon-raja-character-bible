# 酒德亚纪 — 图片形象资产目录

本目录用于存放 **酒德亚纪** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 水下怀抱黄铜罐坚毅定妆立绘 | 待生成 |
| `storyboard-01.png` | `21:9` | 青铜地宫最后的无声唇语告别分镜（与叶胜共享） | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**温婉坚毅日本女专员 + 纳米潜水服 + 锚定钢爪 + 潜水灯暖光**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
