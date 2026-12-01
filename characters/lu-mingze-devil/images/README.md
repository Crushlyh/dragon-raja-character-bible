# 路鸣泽（小魔鬼） — 图片形象资产目录

本目录用于存放 **路鸣泽（小魔鬼）** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 纯黑小礼服+白丝绸领巾+白方口皮鞋哥特石台定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 角色全身三视图定妆参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四态核心情绪表情表实拍参考 | 待生成 |
| `storyboard-01.png` | `21:9` | 血色残阳与尖塔含泪挥别梦境宽银幕分镜 | 待生成 |
| `storyboard-02.png` | `21:9` | 三万米平流层骨白与黑翼融合斩白王跨卷分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**黑小西装 + 白丝绸领巾 + 白方口皮鞋 + 瓷白皮肤 + 熔金火焰瞳**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
