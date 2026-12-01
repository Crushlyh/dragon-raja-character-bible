# 配音工程规格与双层质检标准（Audio QC Rubric）

配音交付必须同时通过 **工程量化门（`dr_voice.py qc`）** 与 **人工实听门**。任何一项 `FAIL` 必须重抽对应单句，禁止“凑合混进总轨”。

---

## 一、工程量化硬指标（`dr_voice.py qc` 自动检查）

| 维度 | 合格标准 (`PASS`) | 警告线 (`WARN`) | 退回重做 (`FAIL`) |
| :--- | :--- | :--- | :--- |
| **采样与封装** | `24000 Hz` / `Mono` / `16-bit PCM WAV` | 其他采样率但可无损重采样 | 损坏文件 / 非单声道 / 无法解析 |
| **有效时长** | `0.35s – 14.0s`（短叹词如“姐姐/哦”允许 `0.45–1.2s`） | 时长显著偏长（疑似末尾带出多余空声） | `< 0.30s`（空白或截断） |
| **实际字速 (`cps`)** | 常规长句 **`2.2 – 5.5 字/秒`** | `1.3–2.2` 或 `5.5–8.0`（需确认是否刻意拖慢/急促） | 长句（≥6 字）`> 8.5 cps`（必然漏字截断）或 `< 1.1 cps`（大段幻觉废音） |
| **削波失真 (`Clipping`)** | `0` 个采样点触顶（绝对值 `< 0.999`） | `1–5` 个瞬态采样点 | `> 5` 个削波点（破音失真） |
| **峰值动态范围** | 贴合 Stage D 分层目标（`-9.0 ~ -1.0 dBFS`）；耳语与爆发之间有明显级差 | 峰值低于 `-18 dBFS`（过轻）或所有台词顶在同一峰值 | 全静音（`peak < -45 dBFS`） |
| **首尾洁净度** | 首部保留 `30–40ms` 自然气息过渡，尾部保留 `80–100ms` 淡出防爆音 | — | 开头或结尾 `click` 咔哒爆响、硬切尾音 |

---

## 二、人工实听五项验收（缺一不可）

使用音视频播放器或工作区媒体读取对关键戏眼抽听，核对以下五条：

1. **忠实口播（Zero Prompt Leak）**：
   - 台词一字不漏、顺序正确，**没有任何**提示词里的中文说明、英文词或括号动作被念出来（重点查情绪爆发句与长句结尾）。
2. **纯干声隔离（Zero BGM / Hallucination Bleed）**：
   - 背景绝对干净，没有模型脑补的吉他、鼓点、电音、风声或陌生人插话；句尾说完后不会突然多出一声莫名笑声或杂音。
3. **跨句音色一致（Identity Match）**：
   - 同一角色把两句不同情绪的台词并排播放（如路明非的自嘲 vs 深夜脆弱签字），能明确听出是**同一个人**在不同心情下说话，没有变性别、变年龄或口音漂移。
4. **气口与情绪贴戏（Breath & Emotion Fit）**：
   - 该叹气时听得出松气，该冷笑时听得出鼻音锋芒，该哽咽/耳语时不响亮也不死板；听感接近电影原声对白而非“有声书播报”。
5. **空间感契合镜头（Mix Compatibility）**：
   - 内心 OS 有贴耳亲密感、电话音有窄带电话感、AI 系统带冷静空间回响、户外/大礼堂破门具备清晰穿透力。

---

## 三、单句返工标准作业程序（Retake Workflow）

发现某一两句不达标（例如某句尾部略有吞字、或者情绪不够狠），**绝对不要全集重跑**，按下面 4 步精准返工：

1. **先用工具诊断原因**：
   - 先运行 `python .agents/skills/character-voice/scripts/dr_voice.py qc <wav>` 看是否时长异常或削波；
   - 若是提示词表达不清或帧数不够，改对应条目 `acting_en` 或把 `frames` 向上跳一档（如 `107 -> 124`）。
2. **删除该句的本地缓存原始 MP3**（仓库外的 `--raw-dir` 目录中对应的 `Lxxx_*.mp3`），以免 `--resume` 直接复用旧底片。
3. **仅重跑受损句号**（保留 `--ref-audio-mode auto --resume` 复用其余 52 句并继续锁住音色）：
   ```powershell
   python pipelines/generate_tts.py --episode ep02-angel-descent --engine minimax-h3 --ref-audio-mode auto --resume --lines L018 --seed-offset 3 --calibrate
   ```
4. **重建字幕并复检**：
   ```powershell
   python pipelines/build_audio_assets.py --episode ep02-angel-descent; if ($LASTEXITCODE -eq 0) { python pipelines/validate_episode.py --episode ep02-angel-descent }; if ($LASTEXITCODE -eq 0) { python .agents/skills/character-voice/scripts/dr_voice.py qc episodes/ep02-angel-descent/audio/lines --dialogue-json episodes/ep02-angel-descent/audio/dialogue-lines.json }
   ```
