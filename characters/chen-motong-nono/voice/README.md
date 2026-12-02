# 陈墨瞳（诺诺）（`chen-motong-nono`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：20岁清亮御姐声线带锋利戏谑感；推门喊“李嘉图”冰冽清晰，路边跳格子时陡然柔和孤单
- **声学骨相**：20岁大学生（早熟御姐气质） ｜ 清亮锋利的女高偏中音（crisp bright alto-soprano） ｜ 中高频通透有穿透力、吐字干脆利落像擦亮的刀片，绝不发闷或发甜
- **语种与口音**：标准都市普通话带高傲轻快的尾音挑起，英文外号（Ricardo / Nono）发音流畅自然
- **说话习惯与防 OOC 红线**：嘴硬毒舌、气场先声夺人，习惯称路明非“李嘉图 / 小白兔 / 小弟”；外人面前切换无懈可击的豪门礼貌假面；从不卖惨哭诉，哪怕决定牺牲也用玩笑掩饰。严禁演成软糯甜妹或苦情圣母。
- **气口与呼吸指纹**：破局出场吸气饱满、人名后必留 0.3–0.4s 压迫空白；贴耳逗弄时先含一点鼻腔坏笑、语速猛然加快；唯独吐露孤单真心时后半句突然变轻慢。

## 二、中性声线母版（`voice-master.wav`）

- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — `4.76s` (24kHz mono 16-bit PCM)
- **中文中性试音文本**：`别发呆了，把外套披上吧，外面起风了，走，带你出去逛逛。`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `playful_teasing` | `joy` | 喜/乐 · 小巫婆狡黠戏谑 | `0.80` | 你以为我对谁都像对你这么够兄弟？来，叫姐姐！ | [`playful_teasing.wav`](samples/playful_teasing.wav) (`4.72s`) |
| `icy_commanding` | `anger` | 怒/决 · 破门女王压迫 | `0.88` | 李嘉图，我们的时间不够了，还要继续参加活动吗？ | [`icy_commanding.wav`](samples/icy_commanding.wav) (`4.54s`) |
| `cool_butler_polite` | `neutral` | 常 · 豪门疏离礼宾假面 | `0.80` | 各位同学好，李嘉图晚上还有活动，我们就先走了，大家慢慢玩。 | [`cool_butler_polite.wav`](samples/cool_butler_polite.wav) (`5.67s`) |
| `soft_lonely` | `sadness` | 哀 · 独处微弱孤单与终悟 | `0.60` | 我以前老是自己玩跳格子，没人陪我玩，规则都不熟悉。 | [`soft_lonely.wav`](samples/soft_lonely.wav) (`5.62s`) |
