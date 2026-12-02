# 康斯坦丁（`constantine`）专属声线资产库

> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。

## 一、声线档案与说话指纹

- **基础声线定位**：16岁清澈脆弱、带轻微气声与空灵孤独感的少年音；绝无攻击性，呼救时沙哑哀切，临终只余温柔极轻的气声告别
- **声学骨相**：外观约16岁瘦削脆弱少年（回忆期呈更小幼弟软音） ｜ 清澈纤细、带轻度气声与雾气空灵感的少年男高音（delicate frail boy tenor） ｜ 缺乏一切攻击性与锋芒，像站在雾里的迷路孩子，轻飘却无比真挚催泪
- **语种与口音**：轻缓纯粹的标准普通话，极有礼貌
- **说话习惯与防 OOC 红线**：语速偏慢、音量轻飘且对路人都格外礼貌（“那我去找他了，再见”）；绝不说任何霸气或威胁的话，全部执念只围绕“哥哥”“黑盒子”“太黑太孤单”“不害怕”。
- **气口与呼吸指纹**：气感比重实声多，句与句之间像迷茫孩子呼吸偏浅；恐惧时声音微微发抖；临终挡枪告别必须洗掉所有痛哼，仅余一口温柔安定的轻气声。

## 二、中性声线母版（`voice-master.wav`）

- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — `5.99s` (24kHz mono 16-bit PCM)
- **中文中性试音文本**：`外面的天快黑了，我们早点回去吧，这里一个人待着有点冷。`

## 三、情绪与气口试音矩阵（`samples/`）

| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `baidi_dependent_child` | `fear_surprise` | 惧 · 白帝城黑盒子依恋 | `0.62` | 可是死真的让人很难过，像是被封在一个黑盒子里，永远漆黑漆黑。 | [`baidi_dependent_child.wav`](samples/baidi_dependent_child.wav) (`9.44s`) |
| `hollow_pool_search` | `neutral` | 常/惊 · 泳池迷路寻兄空灵态 | `0.66` | 我不是来找你的，我来找我哥哥，你看见他了么？那再见。 | [`hollow_pool_search.wav`](samples/hollow_pool_search.wav) (`7.83s`) |
| `rooftop_desperate_cry` | `sadness` | 哀/怒 · 血雾屋顶嘶哑呼救 | `0.84` | 哥哥！为什么不吃掉我呢？吃掉我，什么样的牢笼哥哥都能冲破！ | [`rooftop_desperate_cry.wav`](samples/rooftop_desperate_cry.wav) (`7.54s`) |
| `martyr_tender_whisper` | `resolve` | 决/哀 · 残翼挡枪临终轻唤 | `0.46` | 不害怕……和哥哥在一起，不害怕……哥哥，再见。 | [`martyr_tender_whisper.wav`](samples/martyr_tender_whisper.wav) (`6.05s`) |
