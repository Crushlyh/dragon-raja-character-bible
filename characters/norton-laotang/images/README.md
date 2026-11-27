# 罗纳德·唐（老唐 / 龙王诺顿） — 图片形象资产目录

本目录用于存放 **罗纳德·唐（老唐 / 龙王诺顿）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `16:9` | 白帝城最后茶会双生对照概念图 | 待生成 |
| `portrait-laotang.png` | `2:3` | 布鲁克林赏金猎人老唐现代人类态立绘（可选） | 待生成 |
| `storyboard-01.png` | `21:9` | 三峡江底龙王诺顿觉醒扑击宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**人类态布鲁克林华裔青年皮夹克 / 龙王态青铜古甲与熔岩黄金瞳 / 白帝城白衣记忆**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
