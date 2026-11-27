# 奥丁（Odin） — 图片形象资产目录

本目录用于存放 **奥丁（Odin）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 白银面具深蓝风氅八足天马执昆古尼尔立绘 | 待生成 |
| `storyboard-01.png` | `21:9` | 奥丁投出昆古尼尔与路明非硬接对撞分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图时，将 `portrait-main.png` 作为角色参考图，锁定：**白银面具喷熔岩金光 + 血符白裹尸布与深蓝风氅 + 八足金鳞天马 + 枯枝神枪昆古尼尔**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
