# 罗纳德·唐（老唐 / 龙王诺顿） — 图片形象资产目录

本目录用于存放 **罗纳德·唐（老唐 / 龙王诺顿）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 布鲁克林皮夹克华裔青年老唐现代定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 现代赏金猎人人类态全身三视图参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四态核心情绪表情表实拍参考 | 待生成 |
| `storyboard-01.png` | `21:9` | 三峡江底青铜熔岩巨龙诺顿觉醒宽银幕分镜 | 待生成 |
| `storyboard-02.png` | `21:9` | 东汉白帝城亭台茶会与城破火海记忆对照分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**人类态布鲁克林华裔青年皮夹克 / 龙王态青铜古甲与熔岩黄金瞳 / 白帝城白衣记忆**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
