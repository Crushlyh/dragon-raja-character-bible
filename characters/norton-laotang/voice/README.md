# 罗纳德·唐（老唐 / 龙王诺顿）（`norton-laotang`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：20余岁美籍华裔青年男声，爽朗阳光带美式腔调的跑调中文；觉醒后骤降为青铜钟鸣般低频震颤、满含悲怆怒火的太古君王男中低音
- **声学骨相**：人类态24岁美籍华裔青年 / 觉醒为两千年青铜与火之王 ｜ 人类态爽朗阳光美式青年男声，觉醒后沉降为青铜钟鸣般厚重低频男中低音 ｜ 人类态温暖市井、大笑爽朗；龙王态胸腔金属泛音震颤、含撕裂悲痛感
- **语种与口音**：人类态带自然纽约华裔美式调调的幽默中文；龙王态变为古奥凝重纯正语音
- **说话习惯与防 OOC 红线**：人类态满口“兄弟”“哥们够义气”“我当大哥”，爱吹牛又讲义气；绝境时用跑调顺口溜壮胆；龙王记忆苏醒后只剩对弟弟与参孙两千年的孤独悲恸。
- **气口与呼吸指纹**：老唐态说话气口敞亮随性、常带“哈哈”尾音；诺顿态则每个短句前先有沉重龙息回响，痛苦愤怒里夹着压不住的哽咽嘶哑。

## 二、中性声线母版（`voice-master.wav`）

- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — `5.99s` (24kHz mono 16-bit PCM)
- **中文中性试音文本**：`嘿兄弟，今天天气不错，忙完这单咱们找个地方喝两杯。`
- **本土母语母版（美式英语）**：[`voice-master-en-us.wav`](voice-master-en-us.wav) — `7.22s` (24kHz mono 16-bit PCM)
- **本土母语试音文本**：`Hey man, weather's pretty nice today. Once we wrap this job up, let's grab a couple of drinks.`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `brooklyn_buddy` | `joy` | 喜/常 · 纽约网友老唐讲义气 | `0.82` | 作为频道里星际第一名，对第二名不够意思，不是显得大哥白当了么！ | [`brooklyn_buddy.wav`](samples/brooklyn_buddy.wav) (`8.44s`) |
| `nervous_bluff` | `fear_surprise` | 惧/惊 · 吓破胆强装镇定嘴硬 | `0.84` | 临兵斗者皆阵列在前！不……不要找我，我不认识你！ | [`nervous_bluff.wav`](samples/nervous_bluff.wav) (`6.36s`) |
| `ancient_resonance` | `resolve` | 决 · 诺顿苏醒回白帝城 | `0.82` | 参孙，经过了两千年，终于又见面了……现在我们，回家吧。 | [`ancient_resonance.wav`](samples/ancient_resonance.wav) (`8.01s`) |
| `dragon_wrath_grief` | `anger` | 怒/哀 · 丧弟狂怒到松手释怀 | `0.88` | 你是很好的食物，可那样就太孤单了……只有你和我在一起。 | [`dragon_wrath_grief.wav`](samples/dragon_wrath_grief.wav) (`8.94s`) |
