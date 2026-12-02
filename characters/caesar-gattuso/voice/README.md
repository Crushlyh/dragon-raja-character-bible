# 恺撒·加图索（`caesar-gattuso`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：20岁磁性亮泽的华丽男中音（带轻微欧式咏叹调般的松弛与自信质感），日常坦荡敞亮，战时冷冽极具胸腔爆发力，忆及亡母与和服时收轻低哑
- **声学骨相**：20岁意大利豪门少主（186cm） ｜ 磁性亮泽华丽男中音（resonant bright European baritone） ｜ 胸腔共鸣饱满敞亮，带轻微古典咏叹调般的松弛与贵族骄傲质感
- **语种与口音**：字正腔圆、不带外籍口音的标准普通话，语调昂扬果断、自带豪门骄傲与掌控感
- **说话习惯与防 OOC 红线**：话风坦荡直球、充满古典荣耀感（“我是正义的朋友”“我的骄傲”）；绝不阴沉算计或小家子气；面对家族长辈时哪怕愤怒也依然保有骑士脊梁与洁癖。
- **气口与呼吸指纹**：日常与战前说话气息极其充沛敞亮、带一丝阳光笑意；战地指挥短促咬死如金属撞击；忆及亡母古尔薇格时音量突轻、气息略发哑。

## 二、中性声线母版（`voice-master.wav`）

- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — `7.63s` (24kHz mono 16-bit PCM)
- **中文中性试音文本**：`我从不向任何人低头。既然决定了，就昂首大步走进去，没人能挡我的路。`
- **本土母语母版（意大利语）**：[`voice-master-it.wav`](voice-master-it.wav) — `8.27s` (24kHz mono 16-bit PCM)
- **本土母语试音文本**：`Ascoltami bene. Non ho bisogno del permesso di nessuno, e non ho mai abbassato la testa in vita mia.`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `aristocratic_swagger` | `joy` | 喜/常 · 豪门骄傲与阳光坦荡 | `0.82` | 在球场上的人绝不闪避，闪避的人，就已经输了。 | [`aristocratic_swagger.wav`](samples/aristocratic_swagger.wav) (`5.86s`) |
| `battlefield_command_steel` | `resolve` | 决/怒 · 骑士战场号令 | `0.88` | 我不是组长，我是正义的朋友！从不丢下朋友就是我的正义！ | [`battlefield_command_steel.wav`](samples/battlefield_command_steel.wav) (`7.07s`) |
| `anger_defiance` | `anger` | 怒 · 决裂家族冷喝 | `0.88` | 我的婚约和家族无关，现在带着你的慷慨，滚！ | [`anger_defiance.wav`](samples/anger_defiance.wav) (`4.83s`) |
| `restrained_solitude` | `sadness` | 哀 · 忆及亡母与失落记忆 | `0.60` | 她看不见也听不见，没人握着她的手，她会觉得世上没人要她了。 | [`restrained_solitude.wav`](samples/restrained_solitude.wav) (`8.76s`) |
