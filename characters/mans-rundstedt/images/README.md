# 曼斯·龙德施泰特 — 图片形象资产目录

本目录用于存放 **曼斯·龙德施泰特** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 摩尼亚赫号驾驶室叼雪茄扛 L115A3 狙击枪定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 角色全身三视图定妆参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四态核心情绪表情表实拍参考 | 待生成 |
| `storyboard-01.png` | `21:9` | 三峡暴雨船闸释放言灵·无尘之地硬撼龙侍宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**剃刀般锋利细眉 + 叼雪茄硬汉大叔 + 深蓝旧船长大衣 + L115A3 狙击枪与灰锡瓶**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
