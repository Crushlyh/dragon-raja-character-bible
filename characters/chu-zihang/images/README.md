# 楚子航 — 图片形象资产目录

本目录用于存放 **楚子航** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 卡塞尔高定墨绿校服 3/4 侧颜 + 克制暗金微光眼眸定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 演员三视图与剑客体态定妆参考 | 待生成 |
| `expression-sheet.png` | `16:9` | 四联核心情绪与瞳色变化表情表 | 待生成 |
| `storyboard-01.png` | `21:9` | 哥特小教堂释放言灵·君焰电影宽银幕分镜 | 待生成 |
| `storyboard-02.png` | `21:9` | 《龙族Ⅳ》北冰洋阿瓦隆摘美瞳双刀迎战奥丁分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**黑发低眉 + 永不熄灭的熔金黄金瞳 + 墨绿校服 + 名刀“村雨”**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
