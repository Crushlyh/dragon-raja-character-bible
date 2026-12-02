# 酒德麻衣 — 图片形象资产目录

本目录用于存放 **酒德麻衣** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 超模巴掌小 V 脸 + 高定黑皮质拼接战术战衣与修长美腿实拍定妆剧照 | 待生成 |
| `turnaround.png` | `16:9` | 真人演员三视图与四态核心微表情连戏参考表 | 待生成 |
| `expression-sheet.png` | `16:9` | 核心微表情高清特写对照参考表 | 待生成 |
| `storyboard-01.png` | `21:9` | 漆黑奥丁厅刀光迸火枪抵额心宽银幕分镜 | 待生成 |
| `storyboard-02.png` | `21:9` | 湮没之井黄金瞳双灵剑轰碎死神巨镰宽银幕分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**高马尾 + 两尺长黑鬓银蝶发箍 + 血色绯红眼影 + 黑色紧身战术服 + 格洛克双枪**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
