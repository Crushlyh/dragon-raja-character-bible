# 龙族角色库（dragonRaja）项目档位

在这个仓库里出角色图，**先读这一页**。它记录的是 49 张角色卡的**真实字段**，不是通用建议。

## 1. 角色卡里已经有什么（别重复造）

`characters/<slug>/prompts.json` 是投产级卡片，关键字段：

| 字段 | 用途 |
|---|---|
| `portrait_prompt` | 2:3 定妆胸像/半身的完整英文提示词（已含 ARRI Alexa Mini LF + 85mm f/1.4 Cooke） |
| `storyboard_prompt` | **21:9** 电影感分镜提示词（ARRI Alexa 65 + anamorphic 2.39:1） |
| `outfit_states[]` | 每套服装一条：`state_id` / `label_zh` / `arc_scope` / `prompt_snippet_en` |
| `negative_anchors[]` | 角色专属负向约束（中英混排，例如"no eyeglasses"、"严禁演成成年男子体格"） |
| `short_anchor_en` | 同一个演员的脸部锚点，**跨图/跨镜头一个字都不能改** |
| `physical_profile` | age / height_cm / build / hair / eyes / distinctive_marks；非人形角色用 `scale_note`（如芬里厄"全长约30–40米"） |
| `images.planned_assets[]` | 计划交付的图：`portrait-main.png`、`turnaround.png`、`expression-sheet.png`、`storyboard-01.png` 等 |
| `portrait_aspect_ratio` / `storyboard_aspect_ratio` | 2:3 / 21:9（**不是 16:9**） |

`canon_outfits` 只在部分旧卡里残留，**新卡一律用 `outfit_states`**；两者都有时以 `outfit_states` 为准。

## 2. 用适配脚本，不要手写提示词

`scripts/dr_card.py` 读角色卡 → 输出"提示词 + 目标尺寸 + 脸部像素预算"：

```bash
# 定妆（2:3，默认 1024x1536）
python scripts/dr_card.py prompt --root D:/AGY_Projcet/dragonRaja --slug lu-mingfei

# 21:9 分镜，按 3840 宽出
python scripts/dr_card.py prompt --root D:/AGY_Projcet/dragonRaja --slug lu-mingfei \
    --kind storyboard --width 3840

# 第 2 套服装（拼 short_anchor_en + outfit_states[1].prompt_snippet_en）
python scripts/dr_card.py prompt --root ... --slug lu-mingfei --kind outfit --outfit 2

# 全库体检（字段 + 缺图 + 已出图脸部预算）
python scripts/dr_card.py audit --root D:/AGY_Projcet/dragonRaja

# 批量导出
python scripts/dr_card.py sheet --root ... --kind portrait --out portraits.json
```

脚本只读项目文件，**从不写 `characters/` 或 `prompts/`**。

## 3. 21:9 的像素账（本项目真正的坑）

分镜是 21:9，画面高度只有宽度的 43%，同样景别比 16:9 再低一档。按 `脸短边 ≈ 画面高 × 景别占比 × 0.8`：

| 景别 | 占比 | 2560 宽 | 3840 宽 | 5120 宽 |
|---|---|---|---|---|
| 特写 close | 0.55 | 483 ✅ | 724 ✅ | 966 ✅ |
| 中近景 medium_close | 0.34 | 298 ⚠️ | 448 ✅ | 597 ✅ |
| 中景 medium | 0.26 | 228 ❌ | 342 ⚠️ | 456 ✅ |
| 七分身 cowboy | 0.17 | 149 ❌ | 224 ❌ | 298 ⚠️ |
| 全景 wide | 0.09 | 79 ❌ | 118 ❌ | 158 ❌ |

结论：**21:9 里只有特写能小尺寸直接交**。中景要 5120 宽才勉强 456px；七分身及更宽，无论多宽都得修脸。

实操选择：
1. 中近景以内 → 出 3840 宽，直接可用；
2. 中景 → 出 3840 宽 + 逐帧 `portrait.py crop` 重绘 → `composite`；
3. 七分身/全景 → 不要指望一次性出对，先出 4K 再修脸，或改成 I2V 前先修脸（视频模型会继续糊）。

## 4. 与流水线的接缝

- `pipelines/build_shot_prompts.py` 生成镜头提示词时必须复用 `short_anchor_en`，否则同一个人会在 40 个镜头里变成 40 张脸。
- 出帧后逐帧跑 `portrait.py metrics`，把 `face_short_px` / `sharpness_ratio` 写回镜表，作为 `validate_episode.py` 的硬校验。
- 宽于中近景的镜头标 `needs_face_pass: true`。

## 5. 验收

通用五项见 `references/qc-rubric.md`，项目额外两条：

- `portrait-main.png` 脸部短边 ≥ 384 px（理想 ≥ 512）；
- 与同角色旧图并排，遮住服装仍认得出是同一人（即 `short_anchor_en` 未被改动）。
