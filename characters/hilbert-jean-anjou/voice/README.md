# 希尔伯特·让·昂热（`hilbert-jean-anjou`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：兼具百岁沧桑底蕴与猎豹般强韧气息的英伦贵族男中低音；日常如午后红茶沙龙般从容戏谑，威慑时冷若刀锋划冰，绝境爆血时迸发古兽低吼般的悲壮共鸣
- **声学骨相**：外观约65岁精悍英伦绅士（实龄约130岁猎豹老兵） ｜ 丝绒般醇厚稳健的英伦贵族男中低音（distinguished aristocratic baritone-bass） ｜ 如陈年威士忌配黑巧克力，气息极长极稳，微笑说话时仍暗藏随时暴起的张力
- **语种与口音**：字正腔圆、无外籍口音的纯正标准普通话，吐字从容贵气、自带百年沙龙底蕴
- **说话习惯与防 OOC 红线**：举重若轻、常用绅士反讽与优雅比喻；越是要屠龙或杀人，语气越像在午后花园品茶；只有追忆 1900 年亡友或绝境迎战时才吐露滚烫执念。
- **气口与呼吸指纹**：开口前呼吸悠长沉稳；威慑敌人时声音反而放轻放慢；海萤岛爆血怒吼则释放出百岁雄狮般胸腹悲鸣。

## 二、中性声线母版（`voice-master.wav`）

- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — `7.18s` (24kHz mono 16-bit PCM)
- **中文中性试音文本**：`不必拘束，年轻人，红茶还温着，我们可以慢慢谈谈你的未来。`
- **本土母语母版（英式英语）**：[`voice-master-en-gb.wav`](voice-master-en-gb.wav) — `9.66s` (24kHz mono 16-bit PCM)
- **本土母语试音文本**：`Take a seat, young man. After a hundred years of war, I still prefer my tea warm and my blade sharp.`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `salon_gentleman` | `joy` | 常/喜 · 沙龙绅士鼓励点拨 | `0.80` | 你是我选择的人，你所到之处，必将光辉四射。 | [`salon_gentleman.wav`](samples/salon_gentleman.wav) (`6.71s`) |
| `icy_intimidation` | `anger` | 怒 · 冰锋轻声威慑 | `0.78` | 就让老师成为你人生里最大的恶吧，你会把命豁出去的。 | [`icy_intimidation.wav`](samples/icy_intimidation.wav) (`8.46s`) |
| `blood_rage_roar` | `resolve` | 怒/决 · 海萤岛三度爆血孤勇 | `0.88` | 老朋友都死了！如果我也死了没人记得他们，所以我还不想死！ | [`blood_rage_roar.wav`](samples/blood_rage_roar.wav) (`8.49s`) |
| `quiet_mourner` | `sadness` | 哀 · 百年送葬人低叹 | `0.60` | 对家族尽忠，对老师守义……真是愚蠢啊。 | [`quiet_mourner.wav`](samples/quiet_mourner.wav) (`6.69s`) |
