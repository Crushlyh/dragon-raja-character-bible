---
name: character-portrait
description: 生成、修复或评估"人物形象"图像时使用（角色设定图、头像、立绘、表情包、三视图、换装、数字人）。针对"脸部细节不到位、脸糊、塑料感、每张脸不一样"给出可执行的构图与像素预算规则、二次修脸流程、量化验收标准，并附带可直接运行的脚本（脸部锐度量化、脸部裁切放大、羽化合成、提示词编译）。
---

# 人物形象生成：脸部细节专项

> 这个 skill 解决一个具体问题：**人物图的五官糊、磨皮、蜡像感、每张脸都不一样**。
> 它不靠"再加几个 quality 词"，而是靠三件事：给脸足够的像素、把脸写具体、把脸单独重画一遍。

## 0. 先归类：你的图到底烂在哪

| 症状 | 真正的原因 | 去读 |
|---|---|---|
| 五官糊成一团、眼睛没结构 | 脸在画面里太小，像素预算不足 | §2 |
| 皮肤像塑料/蜡像/磨皮过度 | 缺皮肤质感词 + 缺负面词 | §3 |
| 每张脸都不同、认不出是同一个角色 | 没有角色卡与参考图锚定 | §4 |
| 眼睛无神、瞳孔歪、眼神发散 | 没写光线与眼神光 | §3 |
| 手/耳朵崩 | 不在本 skill 范围：构图避开，或后期裁掉 | §7 |

## 1. 硬规则（违反任意一条，细节必崩）

1. **先定脸，再出图**：一个角色的第一张永远是胸像特写，这张叫「母版」。母版没定稿，不要出全身图。
2. **脸部像素预算**：脸框短边 ≥ 384 px 才算"看得清"，≥ 512 px 才算"印刷级"。低于 256 px 的图不要当最终稿。
3. **分辨率**：长边 ≥ 1536 px；交付用 PNG，或质量 ≥ 95 的 JPEG。别用截图、别二次压缩。
4. **一张角色卡**：同一角色的所有图共用同一段骨相/五官描述，只改服装、表情、场景。见 `assets/character.example.json`。
5. **交付前必须量化验收**：跑 `portrait.py qc`，不达标回到 §5 修脸。

## 2. 像素预算：让脸占够像素

细节不是"画出来的"，是"分配出来的"。一张 1024×1536 的图里，脸能拿到多少像素完全由构图决定：

```
face_px ≈ 输出高度 × (脸高 / 画面高) × 质量折损(约 0.8)
```

| 构图 | 脸高占比 | 1024 宽输出时脸约 | 结论 |
|---|---|---|---|
| 全身 | ~1/10 | 100–150 px | 必然糊，只能当远景 |
| 七分身 | ~1/6 | 170 px | 糊 |
| 半身（腰以上） | ~1/4 | 250 px | 勉强，需修脸 |
| 胸像（头+肩） | ~1/3 | 340 px | 可用，仍建议修脸 |
| 特写（头部） | ~1/2 | 500 px | 直接可用 |

**所以**：要"看得清五官"，从胸像起步；要全身构图又要有清楚的脸，**必须**走 §5 的裁脸重绘。别指望用提示词让模型在 100 px 里画出睫毛。

## 3. 提示词：从"漂亮女孩"到"可辨认的一张脸"

模型对"beautiful girl, masterpiece, best quality, 8k"这类词的响应，是**回到训练集的平均脸**——平均脸就是没有细节的脸。细节来自具体的结构与形态。

固定骨架（顺序不要乱）：

```
主体与构图 → 骨相 → 五官 → 皮肤与质感 → 发型 → 服装 → 光线 → 镜头 → 画质
```

反例：

```
beautiful girl, masterpiece, best quality, 8k, ultra detailed, highly detailed face
```

正例（结构相同，词可换）：

```
bust portrait of a 24-year-old East Asian woman, head and shoulders filling 70% of frame,
oval face with a defined but not sharp jawline, softly rounded cheekbones,
straight nose with a slight bridge, short philtrum, cupid's bow clearly visible,
narrow double eyelids, visible aegyo-sal, dark brown irises with a crisp catchlight in the upper-left,
individual eyelashes, matte skin with visible pores and fine vellus hair on the cheek,
single softbox key light 45° camera-left, 1:3 ratio, subtle rim light,
85mm lens, f/2.0, focus on the eyes, shallow depth of field,
film grain, subsurface scattering, RAW photo
```

负面词（脸部四大公敌，必须带）：

```
plastic skin, waxy skin, airbrushed, over-smoothed, doll-like face, cgi render,
blurry face, deformed eyes, mismatched pupils, crossed eyes, asymmetric eyes,
extra eyelashes, fused teeth, lowres, jpeg artifacts
```

词库、可直接改用的三套完整提示词见 `references/face-anatomy.md`。

> 注意：堆砌 quality 标签不会产生细节，它只是帮模型筛掉烂图。真正起作用的是**骨相/五官/光线/镜头**这四段。

## 4. 一致性：角色卡 + 参考图

- 角色卡是 JSON，字段见 `assets/character.example.json`，核心是 `face`（骨相、眼、鼻、唇）与 `skin`。
- 出图顺序：**母版胸像（无参考图）→ 定稿 → 其余所有图都带母版当参考图**，并在提示词里写 `same character as reference image, identical facial structure`。
- 换装/换表情时只改 `wardrobe`/`expression`，`face` 段一个字都不要动。

## 4.5 项目模式：龙族角色库（dragonRaja）

仓库里已有 49 个角色卡与统一画风，别手写提示词，直接用适配脚本：

```bash
python scripts/dr_card.py audit  --root D:/AGY_Projcet/dragonRaja
python scripts/dr_card.py prompt --root D:/AGY_Projcet/dragonRaja --slug lu-mingfei --shot master
python scripts/dr_card.py prompt --root ... --slug lu-mingfei --shot frame --framing medium
```

它读 `characters/<slug>/prompts.json` 里现成的 `portrait_prompt` / `storyboard_prompt` / `outfit_states` / `negative_anchors`，**不重写提示词**，只补目标尺寸与脸部像素预算。

**16:9 漫剧帧是最大陷阱**：1080p 画面里只有特写能达标（≈475px），中景掉到 ≈225px、七分身 ≈147px。细则与像素表见 `references/dragon-raja.md`。

## 5. 二次修脸（决定成败的一步）

原理：把脸裁出来、放大到模型能发挥的尺寸、**低强度重绘**、再羽化贴回去。专业人士出的每一张高细节人物图，几乎都过了这一道。

```
裁脸（外扩 25%）→ 放大到短边 1024 → img2img 重绘（denoise 0.35–0.55）→ 羽化合成 → 复检
```

本机脚本（Pillow + numpy，已可运行）：

```bash
python scripts/portrait.py metrics out.png            # 先看脸有多少像素、够不够锐
python scripts/portrait.py crop out.png --out face.png --pad 0.25 --target 1024
# ↑ 把 face.png 交给图像模型，提示词用 §3 的五官段 + "refine facial detail, keep identity, keep pose"
python scripts/portrait.py composite out.png face_edited.png --out final.png
python scripts/portrait.py qc final.png               # 交付前复检
```

三条后端（ComfyUI FaceDetailer / Gemini 图像 img2img / 即梦局部重绘）的具体参数见 `references/pipelines.md`；
本机当前能用的通道、命令与坑见 `references/local-runbook.md`（含 `agy` CLI 需单独登录、无 ComfyUI 等实测结论）。

## 6. 验收

`references/qc-rubric.md` 五项打分。脚本给数值，人给判断：

- 脸框短边 ≥ 384 px
- 脸部锐度比（face_lapvar / global_lapvar）≥ 1.0，理想 ≥ 1.3
- 五官可辨：闭眼能指出眉、眼、鼻、唇的位置与形态
- 皮肤有质感：有毛孔/绒毛/微油光，不是均匀色块
- 一致性：与母版并排看，能认出是同一个人

## 7. 常见错误清单

- ❌ 用全身图当角色定稿 → 脸永远糊
- ❌ 只放大不重绘 → 只是把糊脸放大成更大的糊脸
- ❌ 修脸时 denoise > 0.6 → 变成另一个人
- ❌ 修脸后不做羽化 → 脸和脖子有明显拼接边
- ❌ 每次重新描述角色 → 每张脸都不一样
- ❌ 靠 `masterpiece, best quality` 提细节 → 无效
- ❌ 输出 JPEG 质量 80 → 细节在压缩里死掉

## 附：让别的 agent（含 Antigravity）也遵守

把本文件 §1 硬规则 + §3 骨架 + §5 流程贴进项目的 `AGENTS.md`，任何 agent 都会按同一套标准出图；脚本目录整个拷过去即可用。
