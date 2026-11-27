# {{角色中文名}} — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)

## 一、视觉色板与锚点

* **视觉主色调**：`{{色板1}}` / `{{色板2}}` / `{{色板3}}`
* **核心意象符号**：{{核心意象}}
* **外貌与服装锚点**：{{立绘一致性关键特征}}

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：{{画面描述}}

```text
{{English portrait prompt}}
```

### B. 高光电影分镜（建议比例 `--ar 21:9`）

* **镜头设计**：{{镜头与光影设计}}

```text
{{English storyboard prompt}}
```

## 三、图片形象存放清单

生成定妆图与分镜图后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 主立绘 / 定妆照（2:3）
* `images/turnaround.png` — 角色三视图 / 设定表（可选）
* `images/storyboard-01.png` — 核心高光电影分镜（21:9）
