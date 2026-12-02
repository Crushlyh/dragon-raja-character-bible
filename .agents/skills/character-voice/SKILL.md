---
name: character-voice
description: 设计、生成、校准或验收“人物专属配音与声线资产”时使用（声线定妆母版 voice-master.wav、喜怒哀乐惊惧决情绪拆解、说话习惯与气口控制、MiniMax-H3 FL2VA 配音提示词编译及量化/实听质检）。从人物档案出发先定专属中性音色母版，再按角色拆解情绪切换与呼吸气口，确保同一角色跨镜头、跨情绪声线不漂移、无机器腔、无杂音泄漏。
---

# 人物专属配音：音色母版、情绪气口与工程质检

> 这个 skill 解决三个核心问题：**声线像机器读稿、同一个人每句声音在漂移、情绪只会拉快/拉高而没有呼吸气口和角色味**。
> 做法和 [character-portrait](../character-portrait/SKILL.md) 完全同构：**先定「声线母版」，再写具体「气口与情绪动作」，最后用脚本卡死结构与响度。**

---

## 0. 先归类：配音到底烂在哪

| 症状 | 真正的原因 | 去读 |
| :--- | :--- | :--- |
| 声音平板僵硬、像新闻播音或机器朗读 | 用了无情感控制引擎（如 `edge-tts`），或提示词只有抽象形容词没有气口/呼吸与节奏动作 | §2 / [emotion-prosody-matrix.md](references/emotion-prosody-matrix.md) |
| 同一个角色上一句少年音、下一句突然变大叔/变声 | 没用 `<Audio 1>` 锁定中性声线母版，或者拿“怒吼/耳语”极端句当了参考锚点 | §1 / §3 |
| 模型把演技备注当台词放声念了出来（如 EP02 `L018` 教训） | `<d>...</d>` 标签外夹带了中文演技说明或中文标点注释 | §1 铁律 2 |
| 干声里混入背景音乐、大厅回声或杂人起哄 | 漏写了 `overall_soundscape` 或 `non_diegetic_music` 的静音封锁段 | §1 铁律 3 |
| 尾字被切掉、或者最后多出几秒幻觉乱码/喘息 | 帧长（`17k+5`）估算太紧，或未做 RMS 帧级 VAD 边界裁切与淡入淡出 | §6 / [qc-rubric.md](references/qc-rubric.md) |
| 耳语和怒吼一样吵、OS 与实景对白分不开 | 对所有音频做了统一峰值归一化，且没区分贴耳 EQ / 空间混响 | §6 |
| 拟声词/哭声/笑声硬念汉字出戏（如直接念“哇——！”） | 把情绪动作当书面文字写进 `<d>`，而非用副语言演播提示 + 真实呼吸短词 | [emotion-prosody-matrix.md](references/emotion-prosody-matrix.md) |

---

## 1. 六条硬规则（违反任意一条，声音必崩）

1. **从人物档案出发，先定「声线母版」再录台词**：每个核心角色的第一份音频资产永远是 `characters/<slug>/voice/voice-master.wav`（5–8 秒中性常态基准干声）。母版没实听定稿前，不要批量出分集台词；**严禁拿极度压抑、哭泣或呐喊句充当跨集 `<Audio 1>` 参考母版**。
2. **`<d>...</d>` 隔离铁律**：在 MiniMax-H3 提示词中，`<d>` 与 `</d>` 之间放**唯一需要念出的中文台词**；`<d>` 标签外**必须 100% 使用英文**，严禁出现任何中文演技备注、中文场景名或括号舞台指示，否则模型极易把中文说明念出声。
3. **三段防幻觉骨架**：每条提示词必须完整包含 `integrated_multimodal_description:`、`overall_soundscape:` 与 `non_diegetic_music:` 三段。漏掉后两段或留空，音视频联合模型会自动脑补环境底噪或配乐。
4. **跨句音色锁定（`<Audio 1>`）**：生成同一角色的喜怒哀乐差分包及所有分集台词时，一律挂载已定稿的 `voice-master.wav` 作为 `MiniMaxH3ReferenceToVideo` 的 `<Audio 1>`，并在提示词中锁定 `matching the exact vocal timbre, tone, pitch, and speaker identity of <Audio 1>`；只替换情绪与气口段，**基础声学骨相描述一字不动**。
5. **按人物拆解喜怒哀乐，拒绝通用情绪词**：同样是“愤怒”或“哭”，路明非的哑火嘴硬、诺诺的冷笑压迫、苏晓樯的炸毛破防、楚子航的零分贝压低，发声方式完全不同。必须先拆出角色的**说话习惯 + 气口指纹**，再映射 7 大基础情绪（常/喜/怒/哀/惧/惊/决）与角色专属 `emotion_modes`。
6. **帧长预算 + 后期分层 + 双重验收**：按真人中文演播 `2.8–3.8 字/秒` 估算并向上对齐 MiniMax-H3 的 `17k+5`（24fps，最少 `73` 帧 ≈ `3.04s`）网格；输出走 Stage D 动态响度分层与 EQ/FX；交付前跑 `dr_voice.py qc` 并实听抽检。

---

## 2. 从人物档案推导专属音色（四层拆解法）

动手写第一条试音词前，必须先从人物档案（如 `bio.md` 第四、五、八、九章与 `prompts.json`）里把声音拆成四层结构，而不是写“handsome boy voice / sweet girl voice”这类平均音色词：

```text
① 声学骨相（Vocal Anatomy） -> ② 说话习惯（Speech Habits） -> ③ 气口呼吸指纹（Breath & Phrasing） -> ④ 声线红线（Negative Anchors）
```

| 层级 | 从档案提炼什么 | 怎么写进提示词 / 导演表 |
| :--- | :--- | :--- |
| **① 声学骨相** | 生理年龄、身高体型对应的胸腔共鸣、声带厚薄/沙哑度、音区（男中/偏高少年音、女低/少女音）、地域口音与英文夹杂口音 | 写成具体物理特征：`18yo slender Chinese male, slightly raspy light-tenor vocal cords, relaxed lazy chest resonance, natural Beijing-meets-southern Mandarin` |
| **② 说话习惯** | 常见句长（短截还是碎长句）、口癖与语气助词（“喂/诶/衰仔/哦”）、习惯性吐槽/命令/礼貌套话、受压时的退缩或反击语言模式 | 控制标点与台词写实度：多用逗号/破折号制造口语转折，拒绝书面排比；在演播指导中注明 `snappy conversational timing` 或 `clipped aristocratic diction` |
| **③ 气口与呼吸指纹** | 开口前是否先叹气/吸气、句中哪两个字之间必须停半拍、尾音是向上挑（戏谑/质问）还是向下坠（疲惫/冷寂）、咬字松还是紧 | 明确给出物理呼吸动作：`starts with a quiet deflated exhale, pauses briefly before the punchline, trailing off breathily on the final syllable` |
| **④ 声线红线** | 绝对不能像什么（如路明非不能成“播音腔/大叔低音炮”、诺诺不能成“甜腻夹子音”、诺玛不能“情绪波动过火”） | 写入 `negative_voice_anchors` 与提示词约束，并在首版试听时重点排查 |

### 提示词固定骨架（纯音频工作棚模式）

```text
integrated_multimodal_description:
[Shot 1] Static close-up inside a dark, completely silent soundproof studio voice-acting booth. {vocal_anatomy_en}{ref_audio_clause} speaks directly into a condenser studio microphone with pop filter, delivering one Mandarin Chinese line with natural, expressive film voice acting ({emotion_acting_en}; {breath_and_phrasing_en}): <d>{spoken_text_zh}</d> Speak only the words inside the dialogue tags and nothing else. After finishing this exact line, the speaker closes their mouth and remains completely silent for the rest of the clip.

overall_soundscape:
Ultra-clean, completely dry soundproof studio vocal recording. Crystal-clear close-mic human speech only, preserving natural breath, emotional inflection, and vocal micro-dynamics, with zero room echo, zero footsteps, zero crowd noise, and zero background ambient noise.

non_diegetic_music:
Strictly silent. No background music, no score, no musical instruments, and no sound effects of any kind. Isolated dry vocal performance only.
```

> **为什么有效**：`condenser studio microphone with pop filter` 能诱导联合音视频模型把音频纹理锚定到近讲大振膜话筒，保留真实齿音、鼻腔共鸣与句间换气；`After finishing this exact line, the speaker closes their mouth...` 则大幅降低末尾出现多余喃喃自语的概率。

---

## 3. 声线母版（`voice-master.wav`）制作与定稿标准

> 参考图有“先定胸像母版再换装”，配音同样必须**先定中性声线母版，再跑情绪与分集**。

1. **如何写一条高质量的「母版试音句」（`voice_master_audition_zh`）**：
   - 长度 **20–32 个汉字**（成片约 `5.5–8.0 秒`，信息量足以供模型提取稳定声纹）；
   - 包含 **1–2 处自然逗号换气**、**平调叙述 + 轻微情绪转折**，能听出角色最日常的说话习惯与口吻；
   - **禁止极端情绪**：不要选痛哭、歇斯底里咆哮、超轻耳语或特殊电话滤镜的句子当母版；
   - **避免生僻英文或专有名词连读**（如大串外文人名），保证音色提取干净。
2. **生成与定稿流程**：
   - 使用 `dr_voice.py master-prompt --slug <slug>` 生成母版提示词；
   - 提交 MiniMax-H3 FL2VA（**不挂 `<Audio 1>`**，固定角色专属基础 `seed`）；
   - 经 `65 Hz` 高通 + RMS 边缘裁切生成 `characters/<slug>/voice/voice-master.wav`；
   - **必须人工或模型实听确认**：音龄感、性别质感、咬字清晰度、口音与零底噪均贴合人物档案，再定稿；不贴合则调 `vocal_anatomy_en` 或换种子重抽，**不要硬着头皮拿歪掉的母版跑全集**。
   - **去人机味防坑（真人口语锚点）**：编写日常角色中性母版时，**严禁使用 `crisp`、`poised aristocratic articulation`、`broadcast polish` 等播音/无瑕咬字词汇**（AI 会把这类词理解为新闻播报员或高冷客服，产生浓重“人机味”）。日常角色应改用 `candid, unpolished colloquial rhythm, natural human imperfections, soft breathiness` 并搭配带口语叹词（如 `喂/啦/外头`）的生活化试音句。
   - **外籍角色双语分轨与无口音中文规范**：对拥有明确外籍设定的角色（如意大利、英国、德国、美籍华裔等），依然需要生成独立的本土母语中性母版 `voice-master-<lang>.wav`（如 `voice-master-it.wav` / `voice-master-en-gb.wav` / `voice-master-de.wav` / `voice-master-en-us.wav`）；**但中文主母版 `voice-master.wav` 默认生成纯粹标准、流畅且无外籍口音的普通话（`use_native_ref_for_zh_master: false`），直接从声学骨相与性格出发贴合演员声线**，避免跨语种 `<Audio 1>` 把欧洲腔生硬扭曲到汉语四声上（仅美籍华裔等确有口音需求的角色可酌情开启）。
   - **防钢琴/配乐渗漏警告**：提示词中禁用 `dark` 影棚镜头（改用 `plain, brightly lit acoustic voice-recording booth`），`<Audio 1>` 情绪试音统一采用短小精炼的纯声学锚点 `sample_anchor_en`（去掉长篇跨语种/电影感人设），并把 `tragic`、`heroic`、`mourning`、`bronze-bell`、`swagger` 等易诱发原声配乐的戏剧词汇替换为纯物理声带与呼吸动作描述，`non_diegetic_music` 直接写 `None. Completely silent room, unaccompanied dry human speech only.`。
3. **从母版展开到「人物情绪试音表」**：
   - 带着 `voice-master.wav` 挂载 `<Audio 1>`，按角色各自的核心情绪矩阵依次试跑 1 条短句（存入 `characters/<slug>/voice/samples/<emotion_mode>.wav`），验证喜/怒/哀/决切换时声带仍是“同一个人”。

---

## 4. 喜怒哀乐与角色专属情绪拆解

情绪不是一个词（`sad` / `happy`），而是一组**物理发声参数**。每次为角色拆分情绪或写单句演技时，必须同时定清 **6 个维度**（完整矩阵、参数表与同情绪多角色对照见 [references/emotion-prosody-matrix.md](references/emotion-prosody-matrix.md)）：

1. **语速与节奏（Pace & Cadence）**：每秒字数目标（如 `2.5` 慢沉 vs `4.5` 急促）、前快后慢还是前拖后收；
2. **音高与重音（Pitch & Stress）**：高音区挑衅、中低音区平直抽空、还是落尾压沉；
3. **气口与停顿（Breath & Pauses）**：句前深吸气 / 漏气叹息、关键字前 0.3s 断气停顿、气声占比；
4. **声带质感（Vocal Texture）**：挤喉憋屈、气息托底饱满胸声、轻气声耳语、或者略带颤抖破音；
5. **副语言微动作（Paralinguistics）**：轻笑（`soft wry chuckle`）、鼻腔哼笑、哽咽抽泣、憋气咽口水；
6. **后期响度与空间（Stage D Mix & FX）**：峰值层级（`0.40–0.88`）与空间处理（贴耳 EQ / 电话窄带 / 厅堂自然回响 / 电子滤波）。

---

## 5. 项目模式：龙族角色库（dragonRaja）

本仓库 49 个角色目录均已在 `characters/<slug>/prompts.json` 中内置 `voice_casting`（含 10 个核心字段），并与 `episodes/voice-casting.json` 对齐。

- **声线目录约定**（按需补齐）：`characters/<slug>/voice/voice-master.wav` + `samples/<emotion_mode>.wav`；
- **扩展机读卡片**：模板见 [templates/character-template/prompts.json](../../../templates/character-template/prompts.json) 与示例 [assets/voice-card.example.json](assets/voice-card.example.json)；
- **项目经验、EP02 七主角完整声线卡与管线配合**：见 [references/dragon-raja-voice.md](references/dragon-raja-voice.md)。

使用配套脚本 `.agents/skills/character-voice/scripts/dr_voice.py`（只读档案与校验音频，不修改原文）：

```powershell
# 1. 全库 49 角色声线体检（字段完整性 + 母版/扩展字段就绪度）
python .agents/skills/character-voice/scripts/dr_voice.py audit

# 2. 为某角色编译“中性声线母版” MiniMax-H3 提示词（含 <d> 外纯英文强校验）
python .agents/skills/character-voice/scripts/dr_voice.py master-prompt --slug lu-mingfei --audition-text "其实吧，这事儿也没你想的那么复杂，慢慢来，总归有办法的。"

# 3. 按角色 + 情绪编译单句对白提示词（自动计算 17k+5 帧数与 Stage D 目标峰值）
python .agents/skills/character-voice/scripts/dr_voice.py line-prompt --slug lu-mingfei --emotion humiliated_numb --text "原来所有人都知道……只有我和苏晓樯，被蒙在鼓里。" --use-ref

# 4. 对单个 WAV 或整集 lines/ 目录做量化声学质检
python .agents/skills/character-voice/scripts/dr_voice.py qc episodes/ep02-angel-descent/audio/lines --dialogue-json episodes/ep02-angel-descent/audio/dialogue-lines.json
```

---

## 6. 后期动态分层（Stage D）与交付验收

再好的大模型干声，如果全部统一推满到 `-1.5 dBFS`，戏份也会瞬间塌掉。必须按 `delivery_type` 与 `emotion_mode` 分层处理（详见 [references/qc-rubric.md](references/qc-rubric.md)）：

| 戏份层级 | 典型情绪 / 类型 | 目标峰值 | 必加滤波器 / 处理 |
| :--- | :--- | :--- | :--- |
| **极轻耳语** | `shy_whisper`、`panicked_whisper` | `0.40–0.44`（约 `-7.5 dBFS`） | `65 Hz` 高通 + RMS 保留柔和气口 |
| **落寞 / 麻木低语** | `humiliated_numb`、`quiet_vulnerable`、`soft_lonely` | `0.58–0.60`（约 `-4.6 dBFS`） | 内心 OS 叠加 `180 Hz +2 dB` 贴耳近讲暖声 |
| **电话听筒** | `phone_fx` | `0.62` | `highpass=300,lowpass=3000` + 4:1 轻压缩 |
| **常态旁白 / 内心 OS** | `vo`、`os`（常规情绪） | `0.68` | `65 Hz` 高通 + `180 Hz +2 dB` 贴耳近讲感 |
| **AI 系统播报** | `ai_system` | `0.72` | `120 Hz` 高通 + 轻微双重短混响（`28|55ms`） |
| **常态对白** | `dialogue`（常规情绪） | `0.80` | `65 Hz` 高通；特定空间（如洗手间）加短室响 |
| **爆发 / 命令 / 史诗** | `icy_commanding`、`brash_mocking`、`heartbroken_sobbing`、`epic_ominous` | `0.86–0.88`（约 `-1.2 dBFS`） | 保留瞬态冲击，严禁削波（`clip == 0`） |

交付前必须通过两道门：**量化 `qc` 全绿（无削波、格式为 `24kHz 16-bit mono WAV`、字速在正常区间）** + **关键戏眼人工实听（零中文提示词泄漏、零 BGM 抢声、母版音色统一、情绪气口入戏）**。
