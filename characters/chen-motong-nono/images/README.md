# 陈墨瞳（诺诺） — 图片形象资产目录

本目录用于存放 **陈墨瞳（诺诺）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 深紫套裙正式定妆立绘 | 已生成 |
| `portrait-casual.png` | `2:3` | 棒球帽+牛仔裤+紫色慢跑鞋日常装（可选） | 已生成 |
| `storyboard-01.png` | `21:9` | 放映厅逆光推门“天使之门”名场面分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**170cm/49kg 纤瘦少女 + 顺直葡萄酒暗红长发（非大波浪）+ 略带男孩气修眉 + 罕见偏暗红锐利瞳孔 + 深紫职业套裙 + 10cm 紫金玛丽珍高跟鞋 + 黄金嵌紫晶首饰 + 银色四叶草耳坠**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
