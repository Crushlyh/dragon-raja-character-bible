# AGENTS.md — 《龙族》角色设定集与漫剧资产库

本文件给在本仓库工作的 AI 编程 Agent（Antigravity、Claude Code、Codex 等）看。项目总览见 [README.md](README.md)，本文只写**做事规则**。

## 项目是什么

基于江南《龙族Ⅰ–Ⅳ + 前传》原著的**角色设定集 + 16:9 电影感漫剧生产管线**：

- `source/`：本地原著原文（仅本地考据使用，已通过 `.gitignore` 移出 Git 历史且不上传 GitHub）
- `characters/`：67 个角色目录（档案、视觉、提示词、定妆图、声线母版）
- `docs/`：人物总纲、漫剧总规划、世界观与言灵大典
- `world/`：跨集复用的场景、道具、VFX 规范
- `episodes/`：分集制片包（当前只有 Pilot `ep02-angel-descent`）
- `pipelines/`：Python 自动化脚本
- `prompts/`：全局画风规范与角色提示词总表
- `templates/character-template/`：新增角色模板

主要语言为**简体中文**；英文只用于 AI 绘图/视频提示词与代码。

## 硬规则

1. **考据优先，原著为准**。改动任何角色的外貌、服饰、能力、台词之前，先在 `source/books/` 中检索原文，再改 `bio.md`、`visual.md`、`prompts.json`。引用原文时注明出处（如“《龙族Ⅳ》L2029”）。不要凭印象或同人设定补写。
2. **已知的常见错误，必须避开**：路明非**不戴眼镜**；苏晓樯为**中葡混血、黑发**；诺诺是**顺直葡萄酒暗红长发**（不是大波浪），瞳色偏暗红；古德里安**须发花白、戴深度圆框眼镜**。完整锚点见 [prompts/style-guide.md](prompts/style-guide.md)。
3. **统一画风为真人电影实拍**（35mm / ARRI Alexa / 85mm 人像），**不得**改回二次元、插画、厚涂或 3D CGI。言灵、巨龙等超自然效果要写成真实的光学与物理现象，不写动漫光柱或魔法阵。
4. **原文仅本地只读且严禁入库**：`source/` 已移出 Git 历史并写入 `.gitignore`，**不得**重新提交到公开仓库；`source/dragon-raja-original.txt` 是只读归档，不得修改；`source/chapters/` 有 EP02 在引用，不要重切或改名。跨卷考据以本地 `source/books/` 为准。
5. **ID 一律用小写 kebab-case**（如 `lu-mingfei`、`cinema-hall`、`ferrari-599-gtb`）。角色目录名 = `prompts.json` 的 `slug` = 分镜里的 `character_ids`；场景、道具 ID 同 `world/` 与 `storyboard.json` 的 `location_id` / `prop_ids` 一一对应。
6. **版权脱敏**：真实汽车品牌、奢侈品、数码产品，以及第三方 IP（法拉利、Dior、ThinkPad、Hello Kitty 等）在提示词里统一改成去 Logo 的替代描述，并记录到 `prompts.json` 的 `copyright_substitutions` 与 `bio.md` 第九章。
7. **所有文本文件用 UTF-8 编码**（不带 BOM）。Python 读写文件时必须显式写 `encoding="utf-8"`。

## 角色目录约定

每个 `characters/<slug>/` 包含以下文件：

| 文件 | 内容 |
| :--- | :--- |
| `README.md` | 概览卡片（阵营、色板、意象、快捷导航） |
| `bio.md` | 9 大模块档案：基础轨迹、形象造型、能力装备、行为心理实证、性格、精神内核、关系、台词与声线、漫剧制片与导演执行卡 |
| `visual.md` | 色板、实拍锚点、定妆（2:3）、表情/三视图（16:9）、宽银幕分镜（21:9）提示词 |
| `prompts.json` | 机读元数据：`short_anchor_en`、`physical_profile`、`negative_anchors`、`outfit_states`、`expression_sheet`、`signature_sfx`、`copyright_substitutions`、`voice_casting`、`images` 等 |
| `images/` | 定妆立绘、差分图、分镜图（如 `portrait-main.png`） |
| `voice/` | 声线资产（按需补齐）：中性定妆音色母版 `voice-master.wav` 与喜怒哀乐情绪试音样音 `samples/` |

**新增角色时**：

1. 复制 `templates/character-template/` 到 `characters/<slug>/`，按模板标题逐节填写。
2. 把条目同步加入 [characters/README.md](characters/README.md) 与 [prompts/characters-prompts.json](prompts/characters-prompts.json)，并更新 `total_characters`。
3. 有配音需求时，同步加入 [episodes/voice-casting.json](episodes/voice-casting.json)。
4. 更新 [README.md](README.md) 与 `docs/` 中出现的角色总数（当前为 67）。

`build_shot_prompts.py` 会优先读取 `prompts.json` 中的 `short_anchor_en` 做多人同框的一致性锚点。改角色外貌时，记得同步改这个字段。

## 分集制片工作流

单集目录为 `episodes/<ep>/`，必需文件：`README.md`、`script.md`、`storyboard.json`、`storyboard.md`、`compiled-prompts.json`；配音放在 `audio/`。

```powershell
# 1. 编写 script.md 与 storyboard.json 后，编译出图提示词
python pipelines/build_shot_prompts.py --episode <ep>

# 2. 在 audio/dialogue-lines.json 写好对白后，合成配音并按真实时长校准
python pipelines/generate_tts.py --episode <ep> --calibrate
python pipelines/build_audio_assets.py --episode <ep>

# 3. 结构校验（必须输出 EPISODE VALIDATION PASSED）
python pipelines/validate_episode.py --episode <ep>
```

规格约束：16:9 主画幅，高光镜头可用 21:9；每集 3–5 分钟；**约 80% 2.5D 动态漫 + 20% I2V**（校验要求 I2V 镜头占比在 15%–25% 之间）。分集状态总表见 [episodes/README.md](episodes/README.md)，总规划见 [docs/02-motion-comic-master-plan.md](docs/02-motion-comic-master-plan.md)。

`storyboard.json`、`dialogue-lines.json` 是源文件；`compiled-prompts.json`、`storyboard.md`、`timeline.srt`、`voice-script.md`、`tts-batch-manifest.json` 是脚本生成的产物，**改源文件后重跑脚本**，不要只手改产物。

## 管线脚本注意事项

- 运行环境：Python 3.9 及以上（本机为 3.11）。`generate_tts.py` 需要 `ffmpeg`，并支持 `edge-tts` 与 MiniMax-H3（经 Colab ComfyUI）两种引擎。
- ComfyUI 地址通过 `--comfy-url` 或环境变量 `COMFYUI_URL` 传入。**不要把 URL、Token、API Key 写进仓库**。
- TTS 原始 MP3 缓存在 `--raw-dir`（仓库外），不要提交到仓库。
- `split_omnibus.py` 硬编码了桌面上的全本 TXT 路径，只在重新拆书时使用，日常不需要运行。
- 脚本一律用 `ROOT = Path(__file__).resolve().parent.parent` 定位仓库根目录，新脚本保持同样写法。

## Git 与提交

- 提交信息用约定式前缀：`feat:`、`docs:`、`refactor:`、`audio:`、`fix:`，正文可以写中文或英文。
- **后台还有生成脚本**（TTS、出图）在写文件时，不要提交或推送，等它们跑完再整体提交。
- **不要 `--amend` 已经推送过的提交**。确实需要覆盖远端时，只能用 `--force-with-lease`，不能用 `--force`。
- 本仓库采用**三层资产存储规范**（详见 `.gitignore` 与 `.gitattributes`）：
  1. **常规 Git**：Python 管线脚本、JSON、Markdown、SRT 字幕、轻量参考图（`characters/*/images/`、`world/*/images/`）。
  2. **Git LFS**：Blender 工程（`*.blend`、`*.blend1`）与音频资产（`*.wav`、`*.mp3`、`*.flac`、`*.ogg`、`*.m4a`、`*.aac`）。新增/克隆环境需确保已安装 Git LFS（`git lfs install`）。
  3. **`.gitignore` + 本地 Obsidian 知识库（`D:\Obsidian_Kng\dragon-raja-vault`）**：`source/` 原著文本、H3/Veo 渲染视频成片（`*.mp4`/`*.mov` 等）、分集 `clips/`/`frames/`/`final/` 成品与中间抽卡/试拍素材均不进入 Git，统一在本地 Obsidian 知识库沉淀管理。
- 临时产物放在 `output/`、`generated_images/`、`renders/`、`dailies/`、`gacha/`、`takes/` 或 `*.tmp`/`*.bak`（均已被 `.gitignore` 忽略）。推送大批媒体时可以加 `-c http.postBuffer=524288000`。
- Windows 下 git 输出 `LF will be replaced by CRLF` 属于正常警告。

## 可用技能

- 仓库内：[.agents/skills/character-portrait](.agents/skills/character-portrait/SKILL.md)，用于生成或修复人物定妆图（解决脸糊、塑料感、多张图脸不一致等问题），附带面部锐度量化与修脸脚本。
- 仓库内：[.agents/skills/character-voice](.agents/skills/character-voice/SKILL.md)，用于按人物档案建立中性声线母版（`voice-master.wav`）、拆解喜怒哀乐与气口呼吸、编译 `<d>` 隔离式 MiniMax-H3 配音提示词及运行音频质检（`dr_voice.py`）。
- 全局 `short-drama*` 技能（drama-skills）可以借用它们的编剧、分镜与提示词方法论。但这些技能的检查脚本要求它们自己的中文五文档目录结构（`剧本.md`、`分镜.md` 等），与本项目的 `episodes/<ep>/` 结构不同。**不要为了适配那些脚本而改动本项目的目录结构。**

## 完成前自检

- 改了角色：`bio.md`、`visual.md`、`prompts.json` 三者描述一致；`prompts.json` 能通过 JSON 解析；总表与索引已同步更新。
- 改了分集：`validate_episode.py` 校验通过。
- 改了管线脚本：至少对 `ep02-angel-descent` 实际跑一遍。
- 没有提交任何密钥、ComfyUI 地址或仓库外的绝对路径（`split_omnibus.py` 原有的那一处除外）。
