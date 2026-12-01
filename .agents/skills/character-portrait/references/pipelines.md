# 三条"裁脸重绘"后端的具体参数

共同流程都是：`portrait.py crop` 出脸图 → 后端重绘 → `portrait.py composite` 贴回。区别只在"重绘"这一步谁来干。

---

## A. ComfyUI + FaceDetailer（效果最好，需本地部署）

一次装好，长期最省事；对"同一角色批量出图"是唯一能稳定复现的路线。

**核心节点链**

```
Load Checkpoint → (CLIP Text Encode ×2: 正面/负面)
   → FaceDetailer (Impact Pack)
   → Ultimate SD Upscale
   → Save Image (PNG)
```

**FaceDetailer 参数（SDXL 写实模型）**

| 参数 | 值 | 说明 |
|---|---|---|
| bbox_detector | `bbox/face_yolov8m.pt` | 侧脸多时换 `face_yolov8s.pt` |
| sam_model | `sam_vit_b` | 没有 SAM 就关掉，用 bbox 直接裁 |
| guide_size | 1024 | 脸区重绘的目标尺寸，这是细节的来源 |
| guide_size_for | bbox | |
| max_size | 1280 | 防止大脸爆炸显存 |
| steps | 25–30 | |
| cfg | 5–7（Flux 用 3.5–4.5） | |
| sampler / scheduler | dpmpp_2m / karras | |
| denoise | **0.40**（0.35 太保守，0.55 开始变脸） | 最关键参数 |
| feather | 12–20 | 羽化，防拼接边 |
| noise_mask | on | |
| seed | 固定 | 保证可复现 |

**别忘了**：FaceDetailer 的正面提示词要单独写一段「局部细节词」——
```
detailed facial features, visible skin pores, individual eyelashes, crisp iris detail,
natural skin texture, subtle subsurface scattering
```
负面词沿用主提示词的通用负面段；不要在这里写"全身/服装"，会把脸画歪。

**批量**：ComfyUI 有 API 模式（`POST /prompt`），把上面的 workflow 存成 API JSON 后用 `portrait.py` 的 crop 结果喂进去，就能脚本化。本机目前**没有** ComfyUI（8188 端口无响应），所以这条路要先装。

---

## B. Gemini 图像模型（gemini-4-neon，本机已配置，零部署）

本机 `C:\Users\Administrator\.dsh\agy-link\runtime-overrides.json` 里已配：

```json
{ "autoTranslate": false, "imageModel": "gemini-4-neon" }
```

即 Antigravity 侧的图像模型就是它。它没有显式的 denoise/局部重绘参数，靠**指令 + 裁切图**实现等效操作。

**流程**

1. `portrait.py crop out.png --out face.png --pad 0.25 --target 1024`
2. 把 `face.png` 作为参考图，配合下面这段指令：

```
Refine this cropped face image ONLY.
Keep the same person, same identity, same pose, same expression, same crop and framing.
Increase facial detail: sharper eyelashes and iris texture, visible skin pores,
subtle subsurface scattering, natural skin texture, crisp eye catchlights.
Do not change the hairstyle, clothing, background or head angle.
Output the same aspect ratio as the input.
```

3. `portrait.py composite out.png face_refined.png --out final.png`
4. `portrait.py qc final.png`

**注意**
- 一次只让它做一件事（只修脸）。指令里混进"顺便换个背景"就会变脸。
- 如果它不接受参考图、只能文生图：用 `references/face-anatomy.md` 的「细节段」重新生成一张脸特写，但这样 identity 会漂移，必须回来过 §6 一致性检查。
- 它的输出常被压到 1024，所以 `--target 1024` 起步，别贪 2048。

---

## C. 即梦 / 其他 SaaS（中文最顺）

- 用「图生图 → 局部重绘」，涂抹范围只选脸（含下巴与耳侧），**别选到头发边缘**。
- 重绘幅度（相似度）：**0.35–0.5**。低于 0.3 没变化，高于 0.6 变人。
- 之后开「超清/高清修复」，倍率 2×，模式选"细节优先"而不是"平滑优先"。
- 提示词用中文写五官，例如：
  ```
  保持人物身份与姿态不变，只增强面部细节：睫毛根根分明，虹膜纹理清晰，皮肤可见毛孔与绒毛，
  鼻梁与颧骨有自然高光，眼神光落在虹膜左上，不要改变发型和服装
  ```

---

## 选择建议

| 你的情况 | 选 |
|---|---|
| 只是偶尔出几张图 | B（Gemini，零部署） |
| 要同一角色批量几十张、要求稳定 | A（ComfyUI + FaceDetailer + LoRA） |
| 不想折腾、提示词写中文 | C（即梦） |
| 已有一张糊图想救 | 三条都可以，先跑 `portrait.py metrics` 看脸像素够不够 |
