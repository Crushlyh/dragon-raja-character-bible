# 路明非（`lu-mingfei`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：18岁略带沙哑的懒散少年吐槽音；日常碎快自嘲，心碎与接电话瞬间转为极低克制气声
- **声学骨相**：18岁高中生（《龙族Ⅳ》沉稳微沙约20岁） ｜ 偏轻瘦弱男中高音（light slightly raspy tenor），切忌厚重播音低音炮 ｜ 略带慵懒鼻音与少年变声尾期的轻微沙哑，平常发声懒散省力
- **语种与口音**：自然大众普通话偏南方生活腔，夹杂港片台词腔调与轻度校园俚语尾音
- **说话习惯与防 OOC 红线**：日常喜欢用碎快短句自嘲吐槽（“衰仔”“秀逗”“其实吧”），受欺负习惯先打哈哈退半步；一旦触发护短底线或心碎破防，瞬间切断一切调侃助词，转为极简短句。严禁写成播音腔或喊麦口号。
- **气口与呼吸指纹**：日常内心吐槽常在开口前漏一声懒散轻叹；受羞辱麻木时先沉沉吐空一口气再平声开口；关键守约或保护别人时，在重字前稳顿 0.35–0.4s 留足心理蓄力。

## 二、中性声线母版（`voice-master.wav`）

- **母版文件**：[`voice-master.wav`](voice-master.wav) — `7.63s` (24kHz mono 16-bit PCM)
- **中性试音文本**：`其实吧，这事儿也没你想的那么复杂，慢慢来，总归有办法的。`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `self_deprecating_comic` | `joy` | 喜/乐 · 日常自嘲吐槽 | `0.78` | 闭嘴！我喜欢陈雯雯三年了！别是三年又三年，我可不想当一辈子好人！ | [`self_deprecating_comic.wav`](samples/self_deprecating_comic.wav) (`9.41s`) |
| `anger_protective` | `anger` | 怒 · 护短发疯玩命 | `0.88` | 谁他妈的删除师兄，我跟他玩命！只要我还活着，谁也别想动我的人！ | [`anger_protective.wav`](samples/anger_protective.wav) (`7.08s`) |
| `humiliated_numb` | `sadness` | 哀 · 羞辱麻木断电 | `0.58` | 原来所有人都知道……只有我和苏晓樯，被蒙在鼓里。 | [`humiliated_numb.wav`](samples/humiliated_numb.wav) (`6.79s`) |
| `quiet_vulnerable` | `sadness` | 哀/惧 · 深夜脆弱微颤 | `0.58` | 不想她死了……就算都是垃圾，你也不想什么都没有，对不对？ | [`quiet_vulnerable.wav`](samples/quiet_vulnerable.wav) (`7.45s`) |
| `resolving_calm` | `resolve` | 决 · 命运签字笃定 | `0.82` | 古德里安教授，我想好了……签字，当然是同意了。 | [`resolving_calm.wav`](samples/resolving_calm.wav) (`6.14s`) |
