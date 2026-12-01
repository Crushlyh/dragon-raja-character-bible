# 奥丁（Odin） — 图片形象资产目录

本目录用于存放 **奥丁（Odin）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 白银面具熔岩瞳深蓝风氅与八足天马执昆古尼尔定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 战甲三视图与武器定妆参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 面具光焰四态特写参考表 | 待生成 |
| `storyboard-01.png` | `21:9` | 圣心仁爱医院花坛黑枯与昆古尼尔贯胸对撞宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图时，将 `portrait-main.png` 作为角色参考图，锁定：**白银面具喷熔岩金光 + 血符白裹尸布与深蓝风氅 + 八足金鳞天马 + 枯枝神枪昆古尼尔**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
