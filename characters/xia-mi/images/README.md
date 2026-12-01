# 夏弥 — 图片形象资产目录

本目录用于存放 **夏弥** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 夕阳天台清风傲娇少女+隐现黄金瞳真人定妆剧照 | 已生成 |
| `turnaround.png` | `16:9` | 演员多角度校园伪装定妆三视图 | 待生成 |
| `expression-sheet.png` | `16:9` | 软妹伪装与龙王撕裂双面情绪表情表 | 待生成 |
| `storyboard-01.png` | `16:9` | 风起之时言灵伏笔实拍剧照 | 待生成 |
| `storyboard-02.png` | `21:9` | 《龙族Ⅱ》000号尼伯龙根白裙赤足死神巨镰终战宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**清丽灵动黑发少女 + 狡黠傲娇微笑 + 微风青碧气流 + 隐现淡金瞳光**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
