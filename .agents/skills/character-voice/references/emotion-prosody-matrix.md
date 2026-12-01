# 情绪、说话习惯与气口拆解矩阵（Emotion, Idiolect & Breath Matrix）

> 不要给模型喂干瘪的情绪标签（`sad`、`angry`），要把每种情绪翻译成**声带状态 + 呼吸气口 + 节奏走势 + 后期响度**四个可执行动作。

---

## 一、七大基础情绪 × 6 维导演参数总表

### 1. 常态面具（Neutral / Everyday Persona）
- **日常叙事 / 自嘲吐槽（`self_deprecating_comic`、`boastful_casual`）**
  - **语速**：`3.3–4.2 字/秒`，前松后快，带口语缩连；
  - **音高重音**：中音区灵活跳动，关键槽点微微上挑或突然压平制造反差幽默；
  - **气口停顿**：句前可带轻叹或轻呼气（`light sigh / casual breath`），逗号处仅换 `0.15s` 短气不断节奏；
  - **质感**：松弛、微带喉音或鼻音烟火气，**严禁朗诵腔**；
  - **英文提示词短语**：`fast, relaxed, conversational everyday delivery with lively micro-pauses, wry sighing inflection, and unforced natural timing`
  - **Stage D**：OS/VO 峰值 `0.68`（+180Hz 贴耳感），对白 `0.80`。

- **礼宾外交 / 假面克制（`cool_butler_polite`、`smug_casual`、`calm_concierge_ai`）**
  - **语速**：`3.0–3.6 字/秒`，均匀从容，不被别人打乱呼吸；
  - **音高重音**：尾音不轻浮上扬，收得干脆利落，礼貌词背后毫无情绪起伏；
  - **气口停顿**：咬字间隙干净，几乎听不到喘息慌乱；
  - **英文提示词短语**：`impeccably poised, smooth measured articulation, effortless polite detachment hiding quiet superiority`
  - **Stage D**：AI `0.72`（加微弱电子混响），角色 `0.80`。

---

### 2. 喜（Joy · 甜笑 / 肆意 / 喜极失控）
| 子态 `emotion_mode` | 适用人物原型 | 语速 & 音高 | 气口与副语言动作 | 英文演播短语（可直接拼入提示词） | Stage D 峰值 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `playful_teasing`（狡黠戏谑笑） | 诺诺、芬格尔 | `3.3–4.0 cps`，句尾狡黠上扬 | 开口前含一点鼻腔轻笑，贴耳快吐字后突然拉慢逗人 | `mischievous, teasing, smiling voice with brisk playful cadence, sly half-chuckle and upward inflection` | `0.80` |
| `brash_mocking`（傲娇炸毛大笑） | 苏晓樯、恺撒（轻蔑笑） | `3.6–4.5 cps`，高亮清脆上冲 | 先一声亮笑再连珠炮吐槽，气口足、不遮掩 | `loud, sharp, bright teasing laughter and spirited spoiled-heiress mockery, crisp energetic projection` | `0.88` |
| `overjoyed_urgent`（喜出望外急切） | 古德里安、兴奋同伴 | `3.8–4.8 cps`，前半拍猛冲 | 吸一大口气一口气吐完，话赶话生怕别人挂断 | `breathless, urgent, overjoyed excitement spilling out rapidly with nervous relief and trembling delight` | `0.80` |

---

### 3. 怒（Anger · 冷压 / 爆发 / 暴躁反击）
> 核心区别：**真强者怒时往往压低音量、放慢语速；弱者/少年破防怒时则气急微破音。**

| 子态 | 语速 & 音高 | 气口与声带质感 | 英文演播短语 | Stage D 峰值 |
| :--- | :--- | :--- | :--- | :--- |
| `cold_lethal_rage`（零分贝死神压迫） | `2.4–3.0 cps`，音区下沉且极其平稳 | 呼吸极浅几乎听不见换气，字字咬死冷铁质感 | `ice-cold, low-register lethal restraint, razor-sharp clipped consonants, quiet chilling menace without shouting` | `0.84` |
| `icy_commanding`（居高临下破局冷喝） | `2.8–3.4 cps`，清亮穿透空间 | 先稳吸半口气，呼出清晰穿透力，人名后留 0.4s 压迫空白 | `icy, crystal-clear commanding authority projecting across a hall with sharp poised pauses and unflinching confidence` | `0.88` |
| `desperate_roar`（护短癫狂反扑） | `3.2–4.2 cps`，破音边缘胸腹发力 | 狠吸急喘，喉头紧绷带粗粝嘶哑感，不求咬字圆润 | `raw, hoarse, desperate protective roar pushed from the chest, strained breathing and fierce defiance` | `0.88` |

---

### 4. 哀（Sadness · 麻木抽空 / 脆弱微颤 / 决堤痛哭）
| 子态 `emotion_mode` | 语速 & 音高 | 气口与呼吸指纹 | 英文演播短语 | Stage D 峰值 |
| :--- | :--- | :--- | :--- | :--- |
| `humiliated_numb`（羞辱后断电麻木） | `2.5–3.1 cps`，音高打平、能量抽空 | **先沉沉漏一口气再开口**，句子中段几乎没有重音，尾字沉落 | `hollow, numb, drained voice stripped of energy, slow dry monotone with subtle quiet bitterness and flat trailing cadence` | `0.58` |
| `quiet_vulnerable`（深夜脆弱心酸） | `2.4–3.0 cps`，声带轻贴微颤 | 句中在自我揭伤处停顿 `0.3–0.5s`，换气带轻微鼻音酸涩感 | `hushed, tender, quietly aching breathy voice dropping softly at phrase endings with faint emotional vulnerability` | `0.58` |
| `soft_lonely`（嘴硬后的意外孤单） | `2.6–3.2 cps`，前半轻快后半陡降 | 前半句仍带顽皮气口，说到孤单处呼吸突然放慢变轻 | `unexpectedly gentle, understated, faintly wistful tone dropping quiet and solitary on the second half` | `0.60` |
| `heartbroken_sobbing`（破防奔逃痛哭） | 不可按常规字速计 | 不念书面文字，靠真实抽噎气口、吸鼻子、断续哭音支撑 | `sudden raw heartbroken breakdown bursting straight into genuine choking tears, sniffles and involuntary sobbing breaths` | `0.86` |

---

### 5. 惧 / 惊（Fear & Surprise · 僵住、低声耳语、错愕）
| 子态 `emotion_mode` | 语速 & 音高 | 气口与呼吸 | 英文演播短语 | Stage D 峰值 |
| :--- | :--- | :--- | :--- | :--- |
| `shy_whisper`（羞怯蚊鸣低语） | `2.2–2.9 cps`，纯气声为主 | 气比声大，几乎贴着麦克风轻吐，句前有微弱犹豫吸气 | `tiny, shy, breathless girlish whisper barely above a murmur, delicate hesitation and soft exhalation` | `0.40` |
| `panicked_whisper`（舞台急促催促耳语） | `3.6–4.6 cps`，压扁声带急吐 | 短促抽气后紧贴着耳边急切压低声催促 | `urgent, hushed, anxious stage whisper nudging quickly under the breath with tense hurried articulation` | `0.44` |
| `stunned_stammer`（大脑宕机结巴反应） | 断续停顿，第一音虚发 | 猛地一滞倒吸凉气，后续几个字轻得像脱力没接上 | `caught-off-guard stammering reaction, frozen intake of breath, trailing helplessly mid-phrase` | `0.68` |

---

### 6. 决（Resolve · 命运落子与史诗定调）
| 子态 `emotion_mode` | 语速 & 音高 | 气口与呼吸 | 英文演播短语 | Stage D 峰值 |
| :--- | :--- | :--- | :--- | :--- |
| `resolving_calm`（命运签字 / 死誓） | `2.5–3.1 cps`，音高沉稳笃定 | **关键顿点前置 `0.4s` 静默**，吞吐稳重，诚恳里藏着极克制的微颤 | `steady, deeply sincere quiet resolve, measured calm phrasing with a subtle vulnerable tremor beneath steel composure` | `0.78–0.82` |
| `epic_ominous`（电影史诗全知旁白） | `2.4–3.0 cps`，厚重低沉有宿命感 | 日期、时间、关键意象之间留 `0.35s` 气口留白，尾音不急着收 | `solemn, fate-laden cinematic trailer narration, deep warm resonance, deliberate measured pauses and quiet gravitas` | `0.86` |

---

## 二、同情绪 · 异人物对比示范（为什么必须“一角一谱”）

> **千万不要把同一个“悲伤/愤怒”模板贴给不同角色。** 同样是“被刺痛后强撑”，五个核心角色的发音机关和气口习惯截然不同：

| 角色 | 面对“心碎 / 哀” | 面对“愤怒 / 压迫” | 面对“得意 / 喜” |
| :--- | :--- | :--- | :--- |
| **路明非** | 瞬间闭麦式抽空：`humiliated_numb`，先自嘲敷衍两句再把尾音沉成白开水 | 先装傻退让“哈哈没事”，触及底线时彻底丢掉所有吐槽助词，音区骤冷 | 略带小市民占便宜式的碎快嘴炮，说话带挑眉尾音和轻微鼻腔哼笑 |
| **陈墨瞳（诺诺）** | 从不直说痛，只会在背过身的一瞬间速度放慢半拍（`soft_lonely`） | `icy_commanding`：语速甚至不快，靠清亮穿透力和礼貌措辞制造压迫 | `playful_teasing`：坏笑着贴近耳边加快吐字，“喂/呐”字尾故意上扬 |
| **苏晓樯（小天女）** | 憋到极限一秒崩盘，吸鼻子和哭腔直接冲出来，绝不装体面 | `brash_mocking`：音量先扬起来怼人，大小姐脾气上头带高频尖锐感 | 爽朗大小姐式的清脆大笑，毫不掩饰骄傲 |
| **陈雯雯** | 低头把声音压进棉被里，柔弱细腻带着礼貌的距离感 | 几乎不提高音量，只会更加轻细克制地沉默退后 | 浅浅柔和的气息笑意，极轻极慢 |
| **楚子航** | 声音几近零起伏，唯一暴露的是停顿比平常多半秒 | 音量更低、更平，咬字像冷兵器出鞘一样短促干净 | 极其罕见且克制的微弱松弛，绝不会放声大笑 |

---

## 三、非语言情绪与拟声词专项规范（哭声 / 笑声 / 群杂）

1. **绝不让模型硬念书面拟声字**：
   - ❌ 错误写法：`<d>哇——！</d>`（TTS/多模态模型常会按汉字字音硬生生读出“wa”，瞬间出戏）；
   - ✅ 正确写法：写符合真实人类发声的呼吸拟声词 **`<d>呜……呜呜……</d>`** 或 **`<d>哈哈哈哈，你们快看……</d>`**，并在 `<d>` 外部用纯英文精确描述呼吸、抽噎与吞吐节奏。
2. **绝不在 `<d>` 外写中文动作注解**：
   - ❌ 错误：`(叹气) 真性情爆发地念出: <d>呜哇</d>`（模型极高概率把“叹气/真性情爆发地”直接朗读出来！）；
   - ✅ 正确：`bursting straight into choking sobs and sniffles while covering her face: <d>呜……呜呜……</d>`。
3. **群杂与起哄（如 `classmate-boys`）**：
   - 将人物骨相明确写成 2–3 名青春期男生在同场起哄（`two or three Chinese teenage boys shouting together playfully`），避免单一男声孤零零念热闹台词。
