# 叶胜 — 图片形象资产目录

本目录用于存放 **叶胜** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 三峡气密舱战术潜水服真人定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 演员多角度定妆与背负氧气瓶三视图 | 待生成 |
| `expression-sheet.png` | `16:9` | 核心情绪表情表与言灵失温状态参考 | 待生成 |
| `storyboard-01.png` | `21:9` | 青铜地宫坍塌前最后的无声唇语告别宽银幕剧照 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**英挺中国青年 + 高科技深色战术潜水服 + 淡金瞳 + 幽蓝生物电流蛇影**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
