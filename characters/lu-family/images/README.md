# 路明非亲属组（叔叔、婶婶 & 堂弟路鸣泽） — 图片形象资产目录

本目录用于存放 **路明非亲属组（叔叔、婶婶 & 堂弟路鸣泽）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `16:9` | 中国家庭客厅群像概念卡 | 待生成 |
| `storyboard-01.png` | `16:9` | 酒店面试反转喜剧分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**典型中国中产家庭客厅 + 精明婶婶 + 摩挲诺基亚的叔叔 + 胖墩痤疮堂弟**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
