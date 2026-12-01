# 恺撒·加图索 — 图片形象资产目录

本目录用于存放 **恺撒·加图索** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 纯白高定礼服+双沙鹰贵族定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 演员三视图与高定服化道参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四联核心情绪表情参考表 | 待生成 |
| `storyboard-01.png` | `21:9` | 暴风雨摩尼亚赫号甲板蒙眼听风狙击分镜 | 待生成 |
| `storyboard-02.png` | `21:9` | 《龙族Ⅱ》暴血“吸血镰”与双刀紫电领域共鸣分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**璨金长发 + 冰蓝瞳孔 + 纯白高定礼服 / 双持银色沙漠之鹰与黑猎刀**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
