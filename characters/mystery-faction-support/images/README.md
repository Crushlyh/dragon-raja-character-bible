# 神秘阵营成员（三无少女 & 薯片女） — 图片形象资产目录

本目录用于存放 **神秘阵营成员（三无少女 & 薯片女）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `16:9` | 泡泡浴薯片女 × 蒙面三无少女双人反差概念卡 | 待生成 |
| `storyboard-01.png` | `21:9` | 哥特教堂双君焰正面碰撞宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**蒙面黑衣三无少女+炽白君焰 / 奢华泡泡浴缸+薯片袋+战术耳机**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
