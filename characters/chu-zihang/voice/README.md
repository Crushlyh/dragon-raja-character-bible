# 楚子航（`chu-zihang`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：20岁清冷低沉、略带金属质感与少年孤寂感的青年中低音；日常极度平稳克制，面对家人师弟微暖沉着，爆血死战时压迫出冷铁碎裂般的沙哑，绝不歇斯底里狂吼
- **声学骨相**：20岁学院三年级（高冷孤狼剑客） ｜ 清冷低沉青年男中低音（cool restrained baritone-tenor） ｜ 质感像冷铁或深井静水，咬字极其精确干净，绝无油腻或夸张颤音
- **语种与口音**：干脆利落的标准普通话，极少使用口语废词或语气助词
- **说话习惯与防 OOC 红线**：台词极简、字字落地、无多余感叹词；常以一本正经的平直语气讲出荒诞冷幽默或交代生活琐事（三元低脂奶配一方糖）；哪怕濒死爆血也绝不情绪失控哭闹。
- **气口与呼吸指纹**：日常对话气息浅而稳，句尾干脆收断不拖尾音；悲痛或压抑时只在停顿多留半拍；爆血决战时喉头压紧挤出沙哑，绝不变成无能狂怒嘶吼。

## 二、中性声线母版（`voice-master.wav`）

- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — `5.24s` (24kHz mono 16-bit PCM)
- **中文中性试音文本**：`雨下大了，先回车里等一会儿，剩下的事我来处理就好。`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `stoic_flat_steel` | `neutral` | 常 · 面瘫冷铁日常/冷幽默 | `0.80` | 没有希望，你什么都做不到。 | [`stoic_flat_steel.wav`](samples/stoic_flat_steel.wav) (`3.61s`) |
| `quiet_family_warmth` | `joy` | 喜/暖 · 对家人师弟的克制温和 | `0.74` | 记得提醒我妈每天喝低脂奶，加一块方糖，低火热五分钟。 | [`quiet_family_warmth.wav`](samples/quiet_family_warmth.wav) (`5.54s`) |
| `sadness_quiet` | `sadness` | 哀 · 雨夜独白与悼亡低问 | `0.62` | 爸爸，又下雨啊……你现在，真的是夏弥么？ | [`sadness_quiet.wav`](samples/sadness_quiet.wav) (`5.81s`) |
| `hoarse_blood_ignition` | `anger` | 怒/决 · 爆血死战沙哑压迫 | `0.86` | 那是我的宿敌，我已经找了他很多年。 | [`hoarse_blood_ignition.wav`](samples/hoarse_blood_ignition.wav) (`4.66s`) |
