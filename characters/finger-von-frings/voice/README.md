# 芬格尔·冯·弗林斯（`finger-von-frings`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：26岁略带烟酒沙哑质感、厚实却又天生带笑意与懒散腔调的青年男中低音；日常油滑夸张搞笑，危机黑客或暴雨拔刀时油滑清零、沉稳极具压迫感
- **声学骨相**：26岁留级八年的高大德国青年（192cm） ｜ 略带烟酒沙哑质感的厚实青年男中低音（raspy warm baritone） ｜ 日常满是嬉皮笑脸和油滑腔调，一旦认真则如重型军用无线电般浑厚稳重
- **语种与口音**：无外籍口音、极富喜剧表现力的纯正市井活宝普通话，嘴贫带贱笑；本土语素材为地道德语
- **说话习惯与防 OOC 红线**：满嘴“废柴师弟”“负三米底线”“妹子”“暝杀炎魔刀”等混账网文油嘴；极擅长装穷蹭饭、讨价还价；但真正出事一秒清零搞笑滤镜，吐字精确如特种兵。
- **气口与呼吸指纹**：日常插科打诨语速快、常带夸张叹气和贱笑；黑客接管或拔刀战斗时呼吸稳如磐石，句间无多余油腔滑调。

## 二、中性声线母版（`voice-master.wav`）

- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — `9.49s` (24kHz mono 16-bit PCM)
- **中文中性试音文本**：`嘿，师弟，别苦着一张脸了嘛，先请师兄吃顿好的，天塌下来不还有我顶着么！`
- **本土母语母版（德语）**：[`voice-master-de.wav`](voice-master-de.wav) — `6.98s` (24kHz mono 16-bit PCM)
- **本土母语试音文本**：`Hey Kleiner, mach doch nicht so ein langes Gesicht. Erstmal was Gutes essen, der Rest regelt sich schon.`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `shameless_comic_slacker` | `joy` | 喜/常 · 油滑废柴师兄嘴炮 | `0.80` | 在这个疯子多如牛毛的地方，底线要有，但不能高于负三米，不然一定完蛋！ | [`shameless_comic_slacker.wav`](samples/shameless_comic_slacker.wav) (`8.81s`) |
| `tactical_hacker_authority` | `resolve` | 惊/决 · 深夜救命王牌指令 | `0.84` | 收到！听着，废柴！你现在所在的位置是直径两米的圆形通道，别回头！ | [`tactical_hacker_authority.wav`](samples/tactical_hacker_authority.wav) (`8.41s`) |
| `weary_flame_swagger` | `anger` | 怒/傲 · 暴雨黑炎断桥挑衅 | `0.88` | 老子当年也是从 A 级降下来的好么！暝杀炎魔刀没听说过呀，妹子！ | [`weary_flame_swagger.wav`](samples/weary_flame_swagger.wav) (`8.96s`) |
| `quiet_confession` | `sadness` | 哀 · 留级生深夜孤独坦白 | `0.64` | 留级八年了，也不出宿舍，我总得找个人说说话吧，就当仗义援手了。 | [`quiet_confession.wav`](samples/quiet_confession.wav) (`10.81s`) |
