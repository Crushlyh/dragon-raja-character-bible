# 零 — 图片形象资产目录

本目录用于存放 **零** 的定妆立绘、表情/服装差分、角色三视图及高光电影分镜成图。

## 规划资产清单

| 文件名 | 建议比例 | 资产说明 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `portrait-main.png` | `2:3` | 儿童号卡塞尔墨绿校服实拍定妆剧照 | 已生成 |
| `portrait-renata-1991.png` | `2:3` | 1991黑天鹅港“38号雷娜塔”大衣小熊剧照 | 待生成 |
| `turnaround.png` | `16:9` | 真人演员三视图与四态核心微表情连戏参考表 | 待生成 |
| `expression-sheet.png` | `16:9` | 核心微表情高清特写对照参考表 | 待生成 |
| `storyboard-01.png` | `21:9` | 摩尼亚赫号燃烧甲板死攥缆绳流血比手语电影分镜 | 待生成 |
| `storyboard-02.png` | `21:9` | 一万五千米“心神”隐身原型战机碎舱拥抱电影分镜 | 待生成 |

## 一致性生成提示

1. 优先使用上级目录 [visual.md](../visual.md) 或 [prompts.json](../prompts.json) 中的主立绘 Prompt 生成 `portrait-main.png`。
2. 生成分镜图（`storyboard-01.png` 等）时，将 `portrait-main.png` 作为角色参考图（如 Midjourney `--cref <URL> --cw 80` 或 Flux IP-Adapter / PuLID），锁定：**近白淡金发髻 + 霜白肤色 + 儿童号墨绿校服 + Vertu 手机**。
3. 全局画风参数请参阅：[prompts/style-guide.md](../../../prompts/style-guide.md)。
