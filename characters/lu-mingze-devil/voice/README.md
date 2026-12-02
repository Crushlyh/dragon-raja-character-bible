# 路鸣泽（小魔鬼）（`lu-mingze-devil`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：10–14岁清亮纯良却隐含千年沧桑的贵族少年音，自带古典舞台剧的华丽咏叹调质感，吐字优雅从容；绝不演成吵闹熊孩子
- **声学骨相**：外观约13–14岁精致少年（实为跨越千年太古君王） ｜ 清亮纯良却暗藏深沉咏叹底色的少年男高/变声前清音（refined boy soprano-tenor） ｜ 吐字考究如古典小提琴般顺滑天鹅绒质感，绝非刺耳吵闹熊孩子音
- **语种与口音**：优雅从容、带淡淡戏剧咏叹顿挫的京味标准普通话，偶吐地道英文契约词
- **说话习惯与防 OOC 红线**：永远叫路明非“哥哥”或戏称“小天使”；喜欢用轻描淡写、哄孩子吃糖般的温柔语调开出残酷生命契约；只有在兄弟绝对死局时才露太古帝王凶戾或卸下伪装告别。
- **气口与呼吸指纹**：常态呼吸轻盈从容、带一点微笑尾音；悲悯独白时放慢成绵长叹息；帝王敕令则声压陡冷，字字如黄金铸铁。

## 二、中性声线母版（`voice-master.wav`）

- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — `5.47s` (24kHz mono 16-bit PCM)
- **中文中性试音文本**：`晚风还不错，哥哥，先坐下来喝杯热茶，我们慢慢聊。`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `playful_seductive` | `joy` | 喜/诡 · 奸商魔鬼优雅诱契 | `0.78` | 这个交易很划算的，哥哥，这一次我只收你四分之一条命哦。 | [`playful_seductive.wav`](samples/playful_seductive.wav) (`6.03s`) |
| `melancholic_ancient` | `sadness` | 哀 · 跨越千年孤独与陪淋雨 | `0.64` | 我会永远跟你在一起，哥哥，你淋雨，我就不会打伞。 | [`melancholic_ancient.wav`](samples/melancholic_ancient.wav) (`6.26s`) |
| `tyrannical_dragon` | `anger` | 怒/决 · 太古暴君融合敕令 | `0.88` | 去吧，路明非！既然哥哥难过，那我们就把他们全都杀光！ | [`tyrannical_dragon.wav`](samples/tyrannical_dragon.wav) (`6.97s`) |
| `soft_vulnerable` | `sadness` | 惧/哀 · 昆古尼尔前褪去神通告别 | `0.50` | 哥哥……这一次，我真的尽力了。 | [`soft_vulnerable.wav`](samples/soft_vulnerable.wav) (`4.89s`) |
