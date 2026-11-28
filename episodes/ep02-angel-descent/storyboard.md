# EP02 · 天使降临 — 完整分镜与生图提示词表

> 由 [pipelines/build_shot_prompts.py](../../pipelines/build_shot_prompts.py) 自动编译生成  
> **总镜数**：`40` ｜ **I2V 高光镜**：`8`（`20.0%`）｜ **总时长**：`368 秒`

## 一、I2V 高光图生视频镜次清单

| 镜号 | 场次 | 时间 | 时长 | 画幅 | 景别/运镜 | 核心动态动作 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `S11` | 第二场：最蔫巴的小写“i” | 01:24 | 6s | `16:9` | 特写仰拍 / 光束冲击震颤 | Sudden harsh projector beam flare erupting across screen, intense dust turbulence and blinking reaction of the boy raising his arm |
| `S14` | 第二场：最蔫巴的小写“i” | 01:51 | 10s | `16:9` | 中景动态 / 焦外穿梭 | Su Xiaoqiang sobbing and running swiftly past static frozen Lu Mingfei in slow-motion contrast |
| `S18` | 第三场：天使之门洞开 | 02:28 | 11s | `21:9` | 大远景低机位仰拍 / 极速推近破门 | Doors burst open dynamically, blinding volumetric light beams flood forward with swirling dust motes, crimson hair swaying in rain wind |
| `S19` | 第三场：天使之门洞开 | 02:39 | 7s | `21:9` | 中近景仰拍 / 逆光缓步推进 | Confident runway-like stride forward, wine-red hair catching golden rim light, sharp penetrating eye focus |
| `S26` | 第三场：天使之门洞开 | 03:38 | 7s | `21:9` | 低角度追拍 / 疾速跟拍甩尾 | Explosive car launch acceleration, spraying rainwater droplets, dynamic motion blur and glowing red taillight trails |
| `S27` | 第三场：天使之门洞开 | 03:45 | 12s | `21:9` | 车内中近景 / 流光环绕推镜 | High-speed neon traffic light trails rushing continuously outside the window, subtle hair movement and hypnotic light reflections across faces |
| `S37` | 第四场：24小时药店与隐藏选项 | 05:31 | 11s | `21:9` | 超现实特效远景 / 穿梭数据洪流 | Camera flies rapidly through glowing cyan holographic data streams, pulsing world map nodes and cascading encrypted records |
| `S39` | 尾声与下集钩子 | 05:49 | 12s | `21:9` | 大远景仰拍 / 巨鸟压境横掠 | Black helicopter swooping smoothly across dark night sky with spinning rotor blur and sweeping volumetric searchlight beam |

## 二、逐镜明细与完整生图 Prompt（S01–S40）

### 第一场：洗手间排练与“停机”幻想

#### S01（00:00 · 10s · `16:9` · **2.5D**）
* **景别与运镜**：近景 / 缓推 ｜ **场景**：`cinema-restroom` ｜ **角色**：`lu-mingfei`
* **画面描述**：路明非戴着深紫色胶框眼镜站在影院洗手间镜前，反复整理衣领并对镜练习表情，神情既紧张又带着几分装腔作势。
* **台词 / 旁白**：路明非（旁白）：生命中最重要的这个傍晚，我在影院洗手间里听见自己的心怦怦乱跳。
* **音效 / 配乐**：老旧日光灯电流微响，急促心跳声 ｜ 轻快略带滑稽感的木吉他前奏
* **动效说明（2.5D）**：`Slow push-in toward mirror reflection, subtle fluorescent flicker and chest breathing motion`

```text
An 18-year-old slender Chinese boy wearing dark purple plastic-rimmed glasses standing in front of a water-spotted mirror, practicing an awkward fierce smirk while straightening his collar, tense yet comical, Setting: inside an old 2000s southern Chinese movie theater restroom, slightly damp teal-grey ceramic tile walls, flickering cool-white overhead fluorescent light, water-spotted mirror above a worn porcelain sink, melancholic Wong Kar-wai tinted urban realism, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S02（00:10 · 9s · `16:9` · **2.5D**）
* **景别与运镜**：特写叠化 / 微俯摇 ｜ **场景**：`cinema-restroom` ｜ **角色**：`lu-mingfei, chen-wenwen`
* **画面描述**：洗手台边放着一只皱巴巴的牛皮纸袋，里面露出一束揉得歪斜的白色蒲公英；画面角落柔焦叠现午后河边白裙陈雯雯满怀蒲公英的记忆片段。
* **台词 / 旁白**：路明非（旁白）：花没问题，下午去河边采的蒲公英，不用那个小巫婆再教我。
* **音效 / 配乐**：牛皮纸袋揉搓沙沙声 ｜ 轻柔怀旧单音点缀
* **动效说明（2.5D）**：`Gentle parallax pan across dandelions with fading warm sunlit memory overlay`

```text
Close-up of a crumpled brown kraft paper bag resting on a wet porcelain sink holding crushed wild white dandelions, with a soft dreamy translucent memory overlay of a pure-white-dressed Chinese girl smiling by a sunlit river holding dandelions, Setting: inside an old 2000s southern Chinese movie theater restroom, slightly damp teal-grey ceramic tile walls, flickering cool-white overhead fluorescent light, water-spotted mirror above a worn porcelain sink, melancholic Wong Kar-wai tinted urban realism, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Chen Wenwen (real-life 18yo 165cm delicate pale Chinese actress, silky fine straight jet-black long hair with small cute pink-white hairpin, no baseball cap, gentle clear dark eyes, pure white cotton dress and lace ankle socks), Props: crumpled brown kraft paper bag holding a messy crushed bouquet of wild white puffball dandelions with bent green stems, pathetic yet tender homemade gift, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S03（00:19 · 8s · `16:9` · **2.5D**）
* **景别与运镜**：中近景闪回 / 快切横摇 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei`
* **画面描述**：快速闪回：路明非贼笑着把一包红色软包中华香烟塞给戴棒球帽的粗犷放映员大叔，大叔一脸江湖豪气地打了个响指。
* **台词 / 旁白**：放映员大叔：放心！放映厅就是咱的地儿，片头给你切进去！
* **音效 / 配乐**：清脆打响指声 ｜ 俏皮市井喜剧节奏
* **动效说明（2.5D）**：`Snappy comic cut zoom-in on the cigarette pack and finger snap`

```text
Flashback live-action film still of a cheeky Chinese teenage boy secretly slipping a red soft pack of Chinese cigarettes to a rugged middle-aged projectionist wearing a baseball cap in a dim projector booth, the projectionist snapping his fingers boastfully, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), Props: classic red-and-gold soft pack Chinese cigarette box slightly crushed in hand, subtle cheap street-stall counterfeit print sheen, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S04（00:27 · 9s · `16:9` · **2.5D**）
* **景别与运镜**：特写 / 急推 ｜ **场景**：`cinema-restroom` ｜ **角色**：`lu-mingfei`
* **画面描述**：路明非对着洗手间镜子故意挤出《无间道》硬汉般的狰狞表情，眼神却透着掩饰不住的傻气与中二。
* **台词 / 旁白**：路明非：闭嘴！我喜欢陈雯雯三年了！别是三年又三年，我可不想当一辈子好人！
* **音效 / 配乐**：水龙头滴水回声 ｜ 搞笑热血鼓点戛然而止
* **动效说明（2.5D）**：`Quick comedic push-in on mirror reflection, slight lip-sync mouth motion`

```text
Dramatic close-up of the teenage boy grimacing fiercely into the restroom mirror trying to act like a tough Hong Kong movie gangster, yet looking hilariously awkward and naive under flickering fluorescent light, Setting: inside an old 2000s southern Chinese movie theater restroom, slightly damp teal-grey ceramic tile walls, flickering cool-white overhead fluorescent light, water-spotted mirror above a worn porcelain sink, melancholic Wong Kar-wai tinted urban realism, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S05（00:36 · 6s · `16:9` · **2.5D**）
* **景别与运镜**：中景 / 左摇 ｜ **场景**：`cinema-restroom` ｜ **角色**：`lu-mingfei, zhao-menghua`
* **画面描述**：阳光挺拔的赵孟华推门走入洗手间，眼神礼貌中带一丝玩味，将一只黑色西装提袋递给扭头装滑稽的路明非。
* **台词 / 旁白**：赵孟华：路明非你在干什么？给你衣服，陈雯雯说致辞的时候正式一点。
* **音效 / 配乐**：木门推开吱呀声，提袋塑料摩擦声 ｜ 轻缓试探弦乐
* **动效说明（2.5D）**：`Gentle camera pan from doorway to garment bag exchange`

```text
Medium shot inside the restroom as a handsome polished Chinese top student walks through the doorway smiling politely with subtle amusement, handing a black garment bag to the startled boy by the sink, Setting: inside an old 2000s southern Chinese movie theater restroom, slightly damp teal-grey ceramic tile walls, flickering cool-white overhead fluorescent light, water-spotted mirror above a worn porcelain sink, melancholic Wong Kar-wai tinted urban realism, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short black hair, polished charismatic smile with subtle private smugness, tailored dark navy-black slim suit and fresh white dress shirt), Props: either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S06（00:42 · 8s · `16:9` · **2.5D**）
* **景别与运镜**：中近景 / 缓升 ｜ **场景**：`cinema-restroom` ｜ **角色**：`lu-mingfei`
* **画面描述**：路明非捧出合身的韩版两粒扣黑西装、白衬衫和窄领带，眼睛瞬间亮起，整个人仿佛被巨大幸福砸晕。
* **台词 / 旁白**：路明非（OS）：两粒扣黑西装……正好合身？难道陈雯雯知道我想要这一套？
* **音效 / 配乐**：衣物抖开声，轻快铃音 ｜ 梦幻暖调弦乐
* **动效说明（2.5D）**：`Slow upward camera drift with soft warm bloom glow around the suit`

```text
Medium close-up of the teenage boy holding up a slim two-button Korean-style black suit jacket and crisp white shirt in awe, eyes sparkling with overwhelming naive happiness and disbelief, Setting: inside an old 2000s southern Chinese movie theater restroom, slightly damp teal-grey ceramic tile walls, flickering cool-white overhead fluorescent light, water-spotted mirror above a worn porcelain sink, melancholic Wong Kar-wai tinted urban realism, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), Props: either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S07（00:50 · 11s · `16:9` · **2.5D**）
* **景别与运镜**：近景 / 微推 ｜ **场景**：`cinema-restroom` ｜ **角色**：`lu-mingfei`
* **画面描述**：路明非独自站在隔间暗角将手机贴在耳边，听着电话里传来的冰冷停机提示，脸上的喜悦一寸寸冷却、慢慢合上手机。
* **台词 / 旁白**：运营商语音：对不起，您呼叫的用户已停机。｜路明非（OS）：我的另一个选择，真的消失了。
* **音效 / 配乐**：按键嘟嘟声，冷冰冰停机提示音 ｜ 音乐短暂抽空，只余水滴与微凉钢琴
* **动效说明（2.5D）**：`Slow push-in as his hand slowly lowers and closes the phone`

```text
Close shot of the boy standing in a dimly lit corner holding a dark phone to his ear, his excited smile fading into quiet emptiness as the harsh automated message plays, cold teal fluorescent shadows across his face, Setting: inside an old 2000s southern Chinese movie theater restroom, slightly damp teal-grey ceramic tile walls, flickering cool-white overhead fluorescent light, water-spotted mirror above a worn porcelain sink, melancholic Wong Kar-wai tinted urban realism, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), Props: sleek dark metallic smartphone screen glowing with futuristic cyan-blue voiceprint waveform graphics and subtle silver World Tree emblem watermark, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S08（01:01 · 7s · `16:9` · **2.5D**）
* **景别与运镜**：背影中景 / 跟拍向前 ｜ **场景**：`cinema-restroom` ｜ **角色**：`lu-mingfei`
* **画面描述**：换上黑西装的路明非重新扬起笑脸，怀揣牛皮纸袋，从洗手间背影昂然走向前方亮着微光的放映厅门。
* **台词 / 旁白**：路明非（OS）：没关系，今天过后，就是我和陈雯雯的幸福生活了。
* **音效 / 配乐**：皮鞋踏在走廊地板声 ｜ 重新响起略显单薄的鼓舞轻音乐
* **动效说明（2.5D）**：`Forward tracking motion following his back toward the doorway`

```text
Rear medium tracking shot of the slim boy now wearing the black Korean suit and narrow tie, carrying the crumpled brown paper bag, walking purposefully out of the restroom corridor toward the dim double doors of the auditorium, Setting: inside an old 2000s southern Chinese movie theater restroom, slightly damp teal-grey ceramic tile walls, flickering cool-white overhead fluorescent light, water-spotted mirror above a worn porcelain sink, melancholic Wong Kar-wai tinted urban realism, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), Props: either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square; crumpled brown kraft paper bag holding a messy crushed bouquet of wild white puffball dandelions with bent green stems, pathetic yet tender homemade gift, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

### 第二场：最蔫巴的小写“i”

#### S09（01:08 · 11s · `16:9` · **2.5D**）
* **景别与运镜**：全景 / 横摇 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, su-xiaoqiang`
* **画面描述**：昏暗放映厅内，捧着可乐的苏晓樯笑得前仰后合，周围同学哄笑；不远处两名同样穿黑西装的圆胖孪生兄弟像两颗篮球般呆立着，路明非脸涨得通红。
* **台词 / 旁白**：苏晓樯：哈哈哈哈！你们看猴子穿西装！｜徐岩岩：我们不致辞，我们当群众演员有工资拿！
* **音效 / 配乐**：爆米花嚼声与一阵哄堂嘲笑 ｜ 闹哄哄的青春校园喧哗声
* **动效说明（2.5D）**：`Horizontal pan from laughing classmates across the twin boys to embarrassed Lu Mingfei`

```text
Wide shot inside the dim red-seated movie auditorium where a proud glamorous Chinese girl laughs mockingly pointing at Lu Mingfei, surrounded by laughing classmates holding popcorn, while two identical chubby twin boys stand nearby in the exact same black suits, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Su Xiaoqiang (real-life 18yo stunning Chinese-Portuguese Eurasian actress blending European facial contours and East Asian delicacy, glossy jet-black long hair, expressive hazel-brown eyes with long lashes, chic unbranded luxury designer outfit), Props: either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S10（01:19 · 5s · `16:9` · **2.5D**）
* **景别与运镜**：中景 / 俯摇对焦 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, zhao-menghua, chen-wenwen`
* **画面描述**：赵孟华手指着巨大银幕正前方的白复印纸，台下陈雯雯似乎惊讶地抬头望了一眼穿西装的路明非；路明非深呼吸跳上舞台踩上白纸。
* **台词 / 旁白**：赵孟华：一会儿就踩这张白纸上致辞，别挡着屏幕中央啊。
* **音效 / 配乐**：脚步踩上木台吱嘎声 ｜ 紧张心跳低频渐强
* **动效说明（2.5D）**：`Subtle tilt-down onto the white paper marker on the dark stage floor`

```text
Medium shot on the theater stage as Zhao Menghua points to a single white A4 sheet taped to the wooden floor in front of the projection screen; in the dim seats, Chen Wenwen glances up in mild surprise as Lu Mingfei steps nervously onto the paper marker, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short black hair, polished charismatic smile with subtle private smugness, tailored dark navy-black slim suit and fresh white dress shirt); Chen Wenwen (real-life 18yo 165cm delicate pale Chinese actress, silky fine straight jet-black long hair with small cute pink-white hairpin, no baseball cap, gentle clear dark eyes, pure white cotton dress and lace ankle socks), Props: either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S11（01:24 · 6s · `16:9` · **I2V**）
* **景别与运镜**：特写仰拍 / 光束冲击震颤 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei`
* **画面描述**：厅内所有顶灯骤熄，正面放映机陡然射出一束刺目冷白光柱迎面轰在路明非脸上，他本能抬起手臂遮挡强光，灰尘在光线里狂乱飞舞。
* **台词 / 旁白**：路明非（OS）：该死！怎么不是顶上聚光灯，也没有音乐？！
* **音效 / 配乐**：啪嗒熄灯巨响，放映机轰鸣声，台下起哄嘘声 ｜ 音乐骤然断电切断
* **动效说明（I2V）**：`Sudden harsh projector beam flare erupting across screen, intense dust turbulence and blinking reaction of the boy raising his arm`

```text
Dramatic close-up inside pitch-black theater as a blinding cold white projector beam blasts directly into Lu Mingfei's face from the front, forcing him to raise his arm to shield his eyes amidst swirling illuminated dust motes, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S12（01:30 · 12s · `16:9` · **2.5D**）
* **景别与运镜**：大远景拉远 / 急速拉远 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei`
* **画面描述**：镜头从银幕急退揭示全景：巨大银幕投影着“陈雯雯，lve，yu！”，徐氏双胞胎胖子木然充当两个“o”，而黑西装的路明非站在白纸上刚好补齐“i love you”中最卑微的小写“i”。
* **台词 / 旁白**：徐岩岩：站回来！缺你一字母不成句！｜路明非（OS）：两个胖子是 o，我是那个小写的 i……最风骚的小写 i。
* **音效 / 配乐**：台下哄笑与呼喊声 ｜ 冰冷空洞的低频耳鸣与单音钢琴
* **动效说明（2.5D）**：`Rapid dolly-out revealing the cruel human-letter prank across the entire glowing screen`

```text
Wide revealing shot from the back of the auditorium showing the giant projection screen reading 陈雯雯，lve，yu! while two chubby black-suited twins act as human letter o's and lonely slim Lu Mingfei stands on the white floor spot completing the lowercase letter i in i love you, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S13（01:42 · 9s · `16:9` · **2.5D**）
* **景别与运镜**：中景双人 / 聚焦切换 ｜ **场景**：`cinema-hall` ｜ **角色**：`zhao-menghua, chen-wenwen`
* **画面描述**：一束炽热追光打在舞台中央：赵孟华手捧巨束深红玫瑰自信单膝表白，纯白连衣裙的陈雯雯双颊绯红、眼里闪着露水般欢喜轻声答应，周围兄弟拍掌叫好。
* **台词 / 旁白**：赵孟华：我喜欢一个人三年，总要赌一把！｜陈雯雯（蚊鸣般）：……我也喜欢赵孟华的。
* **音效 / 配乐**：聚光灯开启啪声，男生起哄欢呼 ｜ 刺耳的青春热血讽刺弦乐
* **动效说明（2.5D）**：`Soft golden spotlight bloom expanding around Zhao Menghua and Chen Wenwen while background fades`

```text
Medium spotlight shot on stage center: handsome Zhao Menghua in a sharp suit holds a giant bouquet of deep red roses proposing boldly as delicate white-dressed Chen Wenwen blushes sweetly with shining joyful eyes amidst cheering classmates, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short black hair, polished charismatic smile with subtle private smugness, tailored dark navy-black slim suit and fresh white dress shirt); Chen Wenwen (real-life 18yo 165cm delicate pale Chinese actress, silky fine straight jet-black long hair with small cute pink-white hairpin, no baseball cap, gentle clear dark eyes, pure white cotton dress and lace ankle socks), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S14（01:51 · 10s · `16:9` · **I2V**）
* **景别与运镜**：中景动态 / 焦外穿梭 ｜ **场景**：`cinema-hall` ｜ **角色**：`su-xiaoqiang, lu-mingfei`
* **画面描述**：人群狂欢的边缘，骄傲的小天女苏晓樯“哇”地崩溃捂脸哭着冲出过道；另一侧站在白纸上的路明非纹丝不动，死死低着头，整个人彻底石化。
* **台词 / 旁白**：苏晓樯（痛哭）：哇……！｜路明非（OS）：只有我和苏晓樯，被蒙在鼓里。
* **音效 / 配乐**：女生掩面痛哭冲出木门撞击声，众人欢呼 ｜ 冰冷空寂大提琴长音覆盖喧嚣
* **动效说明（I2V）**：`Su Xiaoqiang sobbing and running swiftly past static frozen Lu Mingfei in slow-motion contrast`

```text
Dynamic emotional medium shot in the shadowy aisle: proud heiress Su Xiaoqiang bursts into tears covering her face and runs rapidly toward the exit, while in the background corner Lu Mingfei remains frozen like stone with head bowed as the lowercase letter i, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Su Xiaoqiang (real-life 18yo stunning Chinese-Portuguese Eurasian actress blending European facial contours and East Asian delicacy, glossy jet-black long hair, expressive hazel-brown eyes with long lashes, chic unbranded luxury designer outfit); Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S15（02:01 · 9s · `16:9` · **2.5D**）
* **景别与运镜**：特写切中景 / 荒诞切镜 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei`
* **画面描述**：大银幕忽然放出原创致敬小动画（两只风格化小机器人携星光冲破云层）；侧门探出叼着假中华的放映员大叔，仰头四十五度得意竖起大拇指邀功。
* **台词 / 旁白**：路明非（OS）：连揪住他衣领的力气都没有了……
* **音效 / 配乐**：甜美复古爱情电影音乐轰然大作，打火机咔哒声 ｜ 极具讽刺反差的甜美复古浪漫管弦乐
* **动效说明（2.5D）**：`Gentle animated shimmer on background screen and comic zoom onto the proud projectionist`

```text
Darkly comedic shot: the theater screen behind projects a glowing stylized original tribute animation of two cute tiny robots soaring hand-in-hand through starry clouds, while at the side door the middle-aged projectionist clenches a fake Chunghwa cigarette and gives a proud 45-degree-chin-up thumbs up, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), Props: classic red-and-gold soft pack Chinese cigarette box slightly crushed in hand, subtle cheap street-stall counterfeit print sheen, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S16（02:10 · 10s · `16:9` · **2.5D**）
* **景别与运镜**：中近景 / 缓慢下移 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei`
* **画面描述**：在台上相拥的赵陈与浪漫小机器人映照下，路明非贴着发亮的白银幕无力滑坐蹲下，蜷缩成卑微的小写“e”，随即悄悄起身走向出口。
* **台词 / 旁白**：路明非（OS）：反正没人看那句话了，我缩成个小写 e 也没关系吧……
* **音效 / 配乐**：甜美配乐渐渐失真拉远 ｜ 甜美配乐与失落低频混响交织
* **动效说明（2.5D）**：`Slow vertical camera drop following him crouching down in deep blue shadow`

```text
Poignant medium shot as Lu Mingfei slides down slowly against the glowing screen edge, crouching hunched like a tiny lowercase letter e beneath the romantic starry screen glow while everyone crowds around the stage couple, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S17（02:20 · 8s · `16:9` · **2.5D**）
* **景别与运镜**：中景过肩 / 微推 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, zhao-menghua`
* **画面描述**：走到过道边的路明非被喊住回头，台上赵孟华眯着眼对他比了个得意的鬼脸；路明非习惯性地耷拉肩膀“哦”了一声，认命转身往回走。
* **台词 / 旁白**：赵孟华兄弟：字母别跑，群众演员都有红包！｜路明非：哦……
* **音效 / 配乐**：哄笑喊声 ｜ 万籁俱寂前的低沉预兆
* **动效说明（2.5D）**：`Slow tense push-in as Lu Mingfei turns his head back toward the dark rear doors`

```text
Over-the-shoulder shot from behind Lu Mingfei near the rear aisle looking back at stage: Zhao Menghua squints and pulls a smug mocking face at him; defeated, Lu Mingfei slumps his shoulders and turns back obediently, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short black hair, polished charismatic smile with subtle private smugness, tailored dark navy-black slim suit and fresh white dress shirt), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

### 第三场：天使之门洞开

#### S18（02:28 · 11s · `21:9` · **I2V**）
* **景别与运镜**：大远景低机位仰拍 / 极速推近破门 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：21:9 电影遮幅压入！影院双开门从路明非背后轰然推开，刺目暖金白光如圣光倾泻过道，门外雨夜隐现火焰红法拉利轮廓，红发高挑的诺诺剪影逆光现身！
* **台词 / 旁白**：路明非（旁白）：人一生里总有几次看见天使之门洞开……在我最衰的那一刻，门终于开了。
* **音效 / 配乐**：双开门轰然推开巨响，暴雨风声灌入 ｜ 交响电音弦乐骤然爆发震撼全场
* **动效说明（I2V）**：`Doors burst open dynamically, blinding volumetric light beams flood forward with swirling dust motes, crimson hair swaying in rain wind`

```text
Cinematic widescreen backlit entrance inside the dim movie theater: heavy double doors swing wide open behind Lu Mingfei, blinding golden-white volumetric god rays flooding the dark aisle, rain-slicked night outside revealing the glowing silhouette of a flame-red Ferrari 599 GTB and a tall wavy-haired woman stepping into the threshold, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), Props: sleek flame-red Ferrari 599 GTB Fiorano luxury supercar with gleaming wet metallic paint, aggressive headlights cutting through dark night rain, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```

#### S19（02:39 · 7s · `21:9` · **I2V**）
* **景别与运镜**：中近景仰拍 / 逆光缓步推进 ｜ **场景**：`cinema-hall` ｜ **角色**：`chen-motong-nono`
* **画面描述**：诺诺踩着十厘米紫金玛丽珍高跟鞋大步踏入！深紫套裙、月白真丝衬衣、黄金紫晶首饰、暗红卷发齐整如火，锋利如刀的目光扫过全厅。
* **台词 / 旁白**：诺诺：李嘉图，我们的时间不够了，还要继续参加活动吗？
* **音效 / 配乐**：清脆凌厉的十厘米高跟鞋叩击地板声 ｜ 华丽高傲的女王弦乐主旋律
* **动效说明（I2V）**：`Confident runway-like stride forward, wine-red hair catching golden rim light, sharp penetrating eye focus`

```text
Dramatic widescreen low-angle shot of Nono striding powerfully down the theater aisle in a sharp tailored dark purple skirt suit, moon-white silk blouse, 10cm purple-gold Mary Jane heels, crystal-gold jewelry and sleek burgundy hair, fierce knife-like gaze silencing the room, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```

#### S20（02:46 · 4s · `21:9` · **2.5D**）
* **景别与运镜**：全景 / 横摇定格 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, chen-motong-nono, zhao-menghua, chen-wenwen`
* **画面描述**：舞台上的赵孟华、陈雯雯与台下全班同学在压迫感下彻底失声僵直；被光芒笼罩的路明非差点腿软，被诺诺单手稳稳托住站定。
* **台词 / 旁白**：路明非：哦，我……
* **音效 / 配乐**：全场骤然死寂，落针可闻 ｜ 高贵悬念弦乐余韵
* **动效说明（2.5D）**：`Slow dramatic pan across stunned faces settling on Nono supporting Lu Mingfei`

```text
Wide dramatic shot showing the entire theater audience, Zhao Menghua and Chen Wenwen frozen in stunned silence under the blinding doorway glow as towering Nono casually steadies bewildered Lu Mingfei by his arm, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels); Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short black hair, polished charismatic smile with subtle private smugness, tailored dark navy-black slim suit and fresh white dress shirt); Chen Wenwen (real-life 18yo 165cm delicate pale Chinese actress, silky fine straight jet-black long hair with small cute pink-white hairpin, no baseball cap, gentle clear dark eyes, pure white cotton dress and lace ankle socks), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```

#### S21（02:50 · 8s · `16:9` · **2.5D**）
* **景别与运镜**：中景 / 环绕微动 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：两名妆容精致的女店员迅速上前替路明非换上剪裁考究的深色高定西装并塞好真丝口袋方巾；诺诺拿着小梳子，神情温柔又得意地亲手为他梳理黑发。
* **台词 / 旁白**：诺诺：表演用的衣服质量太差，换掉。这才是我们的李嘉图·M·路啊。
* **音效 / 配乐**：衣物窸窣更换声，梳子理发轻响 ｜ 优雅俏皮的贵族圆舞曲变奏
* **动效说明（2.5D）**：`Smooth subtle camera drift around Nono combing Lu Mingfei's hair`

```text
Medium shot as two stylish boutique assistants swiftly dress Lu Mingfei in an immaculate luxury tailored black suit with a folded silk pocket square, while Nono stands right before him gently combing his messy hair with a small brush and a proud playful smile, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), Props: either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S22（02:58 · 10s · `16:9` · **2.5D**）
* **景别与运镜**：双人特写 / 轻微手持晃动 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：背对着同学们的角度里，诺诺得意地把路明非沮丧的脸捏成刚挨过揍的大雄，路明非苦着脸却心里发暖。
* **台词 / 旁白**：诺诺：赵孟华存心整你诶，我用点美色就让小胖子全招了。你以为我对谁都像对你这么够兄弟？
* **音效 / 配乐**：捏脸咯吱搞笑音效 ｜ 俏皮灵动弦乐拨奏
* **动效说明（2.5D）**：`Playful micro-zoom and slight expressive bounce on cheek pinch`

```text
Close-up of Nono playfully pinching both cheeks of Lu Mingfei's gloomy face into a comical squished expression while whispering smugly with sparkling eyes, his back turned toward the stunned audience behind, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), Props: either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S23（03:08 · 11s · `16:9` · **2.5D**）
* **景别与运镜**：中景 / 平摇 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, chen-motong-nono, zhao-menghua`
* **画面描述**：诺诺对着台上呆若木鸡的赵孟华等人优雅欠身，露出西方资深管家般无暇又冰冷的笑，随即暗中在路明非腰间狠捅一把催他昂首大步往外走。
* **台词 / 旁白**：诺诺：李嘉图晚上还有活动，大家慢慢玩。｜（低声）：走啦！昂首挺胸！
* **音效 / 配乐**：西式轻礼服摩擦声，干脆高跟鞋转身声 ｜ 高傲推进节奏
* **动效说明（2.5D）**：`Smooth horizontal pan following them walking past the silenced crowd`

```text
Medium shot as Nono offers a coldly immaculate Western butler-style bow toward the dumbfounded stage crowd, then subtly nudges bespoke-suited Lu Mingfei's waist so he marches tall and proud toward the exit, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels); Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short black hair, polished charismatic smile with subtle private smugness, tailored dark navy-black slim suit and fresh white dress shirt), Props: either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S24（03:19 · 9s · `21:9` · **2.5D**）
* **景别与运镜**：全景 / 缓推 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：微雨夜色的影院大门台阶下，一辆湿亮如火焰的红色法拉利 599 GTB 静候灯影中；诺诺优雅替身穿高定西装的路明非拉开车门。
* **台词 / 旁白**：路明非（OS）：火焰般的法拉利 599 GTB……杂志上说要五百万！
* **音效 / 配乐**：雨滴砸在车漆与伞棚声，超跑车门解锁清脆电子音 ｜ 引擎低吼预备，电音节拍爬升
* **动效说明（2.5D）**：`Slow push-in as rain streaks shimmer over the glossy red Ferrari hood`

```text
Cinematic wide shot outside the rain-slicked movie theater entrance at night: a gleaming flame-red Ferrari 599 GTB Fiorano waits under warm porch lamps as Nono opens the passenger door with poised grace for Lu Mingfei in his tailored luxury suit, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), Props: sleek flame-red Ferrari 599 GTB Fiorano luxury supercar with gleaming wet metallic paint, aggressive headlights cutting through dark night rain; either an affordable slim two-button Korean-style black suit with narrow black tie OR an immaculate bespoke Italian tailored charcoal-black luxury suit with folded crisp white silk pocket square, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```

#### S25（03:28 · 10s · `16:9` · **2.5D**）
* **景别与运镜**：中近景 / 过肩切换 ｜ **场景**：`cinema-hall` ｜ **角色**：`lu-mingfei, chen-motong-nono, zhao-menghua, chen-wenwen`
* **画面描述**：玻璃门内追出来的赵孟华、陈雯雯与同学们彻底看傻；车门边诺诺唇瓣翕动悄悄使坏提点，路明非僵硬地努力摆出“豪门少爷”冷漠脸。
* **台词 / 旁白**：诺诺：都看着你呢！摆出“法拉利算什么，我家里除了布加迪就是迈巴赫”的表情！
* **音效 / 配乐**：玻璃门推开杂沓脚步声 ｜ 蓄势鼓点密集加快
* **动效说明（2.5D）**：`Subtle rack focus from shocked background students to Nono's sly smirking lips`

```text
Medium over-the-shoulder shot from beside the open Ferrari door: classmates including Zhao Menghua and Chen Wenwen crowd behind the glass entrance staring in utter shock while Nono leans slightly whispering slyly to stiffly composed Lu Mingfei, Setting: inside a dim nostalgic small Chinese movie theater auditorium with worn red velvet seats, a faded projection screen at the front with a single white A4 paper marker on the wooden stage floor, dusty cold projector beam cutting through the dark, heavy double entrance doors at the rear aisle, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels); Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short black hair, polished charismatic smile with subtle private smugness, tailored dark navy-black slim suit and fresh white dress shirt); Chen Wenwen (real-life 18yo 165cm delicate pale Chinese actress, silky fine straight jet-black long hair with small cute pink-white hairpin, no baseball cap, gentle clear dark eyes, pure white cotton dress and lace ankle socks), Props: sleek flame-red Ferrari 599 GTB Fiorano luxury supercar with gleaming wet metallic paint, aggressive headlights cutting through dark night rain, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S26（03:38 · 7s · `21:9` · **I2V**）
* **景别与运镜**：低角度追拍 / 疾速跟拍甩尾 ｜ **场景**：`elevated-highway-night` ｜ **角色**：`chen-motong-nono, lu-mingfei`
* **画面描述**：红色法拉利猛然轰鸣起步，轮胎溅起大片积水，车尾红色尾灯拖出炽烈光痕，把陈旧的影院与过往彻底抛在黑暗身后。
* **台词 / 旁白**：（无台词）
* **音效 / 配乐**：V12 超跑引擎轰鸣炸裂，轮胎碾压积水嘶鸣 ｜ 狂飙电音交响高潮爆发
* **动效说明（I2V）**：`Explosive car launch acceleration, spraying rainwater droplets, dynamic motion blur and glowing red taillight trails`

```text
Low-angle dynamic action shot as the flame-red Ferrari 599 GTB roars away from the rain-wet theater curb, tires spraying water droplets and crimson taillights streaking boldly into the dark night street, Setting: modern elevated urban highway at night in a southern Chinese city, rain-slicked dark asphalt reflecting glowing amber streetlights and neon city skyline bokeh, streaking red and gold traffic light trails, Wong Kar-wai cinematic night speed aesthetic, Characters: Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels); Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), Props: sleek flame-red Ferrari 599 GTB Fiorano luxury supercar with gleaming wet metallic paint, aggressive headlights cutting through dark night rain, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```

#### S27（03:45 · 12s · `21:9` · **I2V**）
* **景别与运镜**：车内中近景 / 流光环绕推镜 ｜ **场景**：`elevated-highway-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：高架桥上车灯霓虹如王家卫电影般疯狂流淌，诺诺眼神炽热专注地疾驰超车；副驾玻璃倒映出路明非茫然梦幻的侧脸。
* **台词 / 旁白**：路明非（旁白）：我变成了光流里的一只小萤火虫……却不知道方向盘还握在谁手里。
* **音效 / 配乐**：高速风声与车流呼啸掠过声 ｜ 迷幻电子弦乐渐入空灵
* **动效说明（I2V）**：`High-speed neon traffic light trails rushing continuously outside the window, subtle hair movement and hypnotic light reflections across faces`

```text
Inside the sleek leather Ferrari cockpit speeding down a neon-lit urban elevated highway at night: Nono grips the steering wheel fiercely with flying crimson hair while streaks of amber and cyan city lights wash across the side window reflecting dreamy dazed Lu Mingfei, Setting: modern elevated urban highway at night in a southern Chinese city, rain-slicked dark asphalt reflecting glowing amber streetlights and neon city skyline bokeh, streaking red and gold traffic light trails, Wong Kar-wai cinematic night speed aesthetic, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), Props: sleek flame-red Ferrari 599 GTB Fiorano luxury supercar with gleaming wet metallic paint, aggressive headlights cutting through dark night rain, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```

#### S28（03:57 · 6s · `16:9` · **2.5D**）
* **景别与运镜**：远景 / 左摇停驻 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：法拉利拐下高架驶入空无一人的寂静小巷，灯火熄灭，最终无声滑停在一家孤零零亮着绿白招牌的 24 小时药店门前。
* **台词 / 旁白**：（无台词）
* **音效 / 配乐**：引擎突突喘息声，啪嗒彻底熄火 ｜ 飙车节奏戛然而止，回归寂静夜色
* **动效说明（2.5D）**：`Gentle horizontal pan settling onto the stalled car under the lonely pharmacy sign`

```text
Wide shot on an empty dark side street late at night as the sleek red Ferrari coasts to a silent stop directly under the lone cool mint-green and white glow of a 24-hour pharmacy storefront, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), Props: sleek flame-red Ferrari 599 GTB Fiorano luxury supercar with gleaming wet metallic paint, aggressive headlights cutting through dark night rain, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

### 第四场：24小时药店与隐藏选项

#### S29（04:03 · 9s · `16:9` · **2.5D**）
* **景别与运镜**：车内双人近景 / 微晃 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：车厢幽暗仪表盘油量指针死死掉到底；诺诺理直气壮一掌拍在方向盘上叹气，身旁的路明非一脸遭雷劈般的茫然吐槽。
* **台词 / 旁白**：诺诺：没油了，我不会加油。｜路明非：你会开五百万的车但不会加油？！
* **音效 / 配乐**：拍打方向盘闷响 ｜ 冷幽默断音大提琴拨弦
* **动效说明（2.5D）**：`Comedic micro-shake on steering wheel slap and slight eye blink`

```text
Interior shot inside the stalled Ferrari lit by the green pharmacy sign: Nono slaps the steering wheel with an unapologetic aristocratic sigh while Lu Mingfei points down at the empty fuel gauge looking utterly bewildered, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), Props: sleek flame-red Ferrari 599 GTB Fiorano luxury supercar with gleaming wet metallic paint, aggressive headlights cutting through dark night rain, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S30（04:12 · 7s · `16:9` · **2.5D**）
* **景别与运镜**：全身中景 / 低角度微仰 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：药店冷绿灯光下，穿着十厘米紫金玛丽珍高跟鞋的诺诺骄傲地贴着路明非站直比身高，路明非无奈翻起白眼。
* **台词 / 旁白**：诺诺：我穿了高跟鞋不想走路！看，这样就和你差不多高。
* **音效 / 配乐**：高跟鞋踏上柏油路面声 ｜ 轻松温和钢琴前奏
* **动效说明（2.5D）**：`Gentle upward pan highlighting the 10cm heels and playful height comparison`

```text
Full-body shot on the empty night sidewalk outside the glowing pharmacy: Nono in her dark purple suit and 10cm Mary Jane heels proudly stands shoulder-to-shoulder comparing height with eye-rolling Lu Mingfei, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S31（04:19 · 11s · `16:9` · **2.5D**）
* **景别与运镜**：双人中景 / 缓推 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：两人并肩坐在冰凉马路牙子上，路明非抱膝低头，诺诺漫不经心拨弄额前碎发坦白实情；夜风撩起两人的发丝，路明非偷偷憋住微红眼眶。
* **台词 / 旁白**：诺诺：我穿T恤运动鞋出的门，看见你上台被整，临时去买了套衣服跑进去……时间刚好。
* **音效 / 配乐**：晚风吹过树叶沙沙声，远方稀疏虫鸣 ｜ 温柔清澈的独奏钢琴
* **动效说明（2.5D）**：`Soft breeze moving hair strands, slow intimate push-in`

```text
Medium shot of Lu Mingfei and Nono sitting side by side on the concrete street curb under cool pharmacy neon and warm distant streetlamp glow, night breeze gently lifting her burgundy hair and his bangs as Lu Mingfei hides silent emotion, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S32（04:30 · 12s · `16:9` · **2.5D**）
* **景别与运镜**：双人近景 / 正反微晃 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：诺诺侧过明媚脸庞露出一丝小狐狸般狡黠笑意诱哄路明非叫“姐姐”，随后却一摊手大言不惭气得路明非翻白眼。
* **台词 / 旁白**：诺诺：来，叫姐姐！｜路明非：姐姐。｜诺诺：乖——可我也不知道校长为什么非要招你。
* **音效 / 配乐**：轻拍头顶轻响 ｜ 温暖略带俏皮的钢琴和弦
* **动效说明（2.5D）**：`Subtle dialogue acting motion, playful head-pat parallax`

```text
Close two-shot on the curb: Nono leans sideways with a sly foxy smirk asking Lu Mingfei to call her big sister, then mischievously pats his head and shrugs while Lu Mingfei stares speechless, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S33（04:42 · 15s · `16:9` · **2.5D**）
* **景别与运镜**：中近景 / 缓拉微动 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：路明非落寞低头自嘲“男版灰姑娘”；诺诺心里一软一把把他的头发揉成乱草，张开双臂要抱他，路明非却像受惊仓鼠一样护胸缩到一旁。
* **台词 / 旁白**：路明非：午夜十二点一到，是不是一切都会变成泡沫？｜诺诺：来，小白兔拥抱一下！｜路明非：豆腐干也有豆腐干的尊严！
* **音效 / 配乐**：揉头发哗啦声 ｜ 温柔忧伤转入轻快拌嘴
* **动效说明（2.5D）**：`Gentle camera pullback as Lu Mingfei recoils comedically from her open arms`

```text
Medium close-up on the curb: Nono softens seeing Lu Mingfei's sad downcast eyes, playfully ruffles his black hair into a bird's nest and opens her arms for a hug, while flustered Lu Mingfei crosses his arms tightly guarding his chest and recoils, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S34（04:57 · 10s · `16:9` · **2.5D**）
* **景别与运镜**：中远景 / 轻微跟摇 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：诺诺把高跟鞋甩在马路边，只穿着紫色丝袜独自在空旷药店灯光下轻盈地单双脚跳格子；前景马路牙子上的路明非默默看着她莫名孤单的背影。
* **台词 / 旁白**：诺诺（轻声）：我以前……老是自己玩跳格子，没人陪我玩，规则都不熟悉。
* **音效 / 配乐**：轻盈袜底落地微响 ｜ 空灵孤独的极简高音钢琴
* **动效说明（2.5D）**：`Soft drifting pan following Nono's hopping silhouette under the lonely mint-green light`

```text
Poignant medium-wide shot: Nono leaves her purple-gold Mary Jane heels by the curb and hops lightly in stocking feet across imaginary hopscotch squares on the deserted asphalt street, wine-red hair bouncing softly; foreground Lu Mingfei watches her strangely lonely silhouette, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S35（05:07 · 14s · `16:9` · **2.5D**）
* **景别与运镜**：中近景 / 缓推特写 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, guderian, chen-motong-nono`
* **画面描述**：路明非拿出黑色学院专用手机拨通电话，舔了舔嘴唇坚定说出“同意”，背景虚焦中跳格子的诺诺回头冲他比了个鬼脸。
* **台词 / 旁白**：路明非：古德里安教授，我想好了……签字，当然是同意了。｜古德里安（电话）：太好了！我立刻切到诺玛帮你声纹授权！
* **音效 / 配乐**：拨号音，接通轻响，古德里安兴奋电流音 ｜ 低沉弦乐缓缓积蓄力量
* **动效说明（2.5D）**：`Steady push-in onto Lu Mingfei's resolute expression as background softly blurs`

```text
Medium close-up of Lu Mingfei holding the dark Cassell phone to his ear with quiet resolve in his eyes as he speaks his consent, while out of focus in the background Nono turns mid-hop and pulls a playful face at him, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Professor Guderian (real-life late-50s burly 190cm German actor, wild uncombed salt-and-pepper white-grey hair and short greying beard, thick-lens round metal-framed spectacles, rumpled brown herringbone tweed suit); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), Props: sleek dark metallic smartphone screen glowing with futuristic cyan-blue voiceprint waveform graphics and subtle silver World Tree emblem watermark, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S36（05:21 · 10s · `16:9` · **2.5D**）
* **景别与运镜**：大特写 / 垂直推进屏幕 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`eva-norma, lu-mingfei`
* **画面描述**：手机屏幕上骤然跳动荧光蓝正弦声纹波纹，中央浮现银色世界树徽记与 `A.D.0013` 编号，映亮路明非微微屏息的双眼。
* **台词 / 旁白**：诺玛（AI女声）：声纹验证通过，获得本人亲自授权。路明非，编号 A.D.0013，接入卡塞尔学院。
* **音效 / 配乐**：清脆高频声纹解锁电子音 ｜ 冷冽科技电子脉冲接入弦乐
* **动效说明（2.5D）**：`Animated pulsing cyan voiceprint waveform pushing straight into the glowing screen`

```text
Extreme close-up of the Cassell smartphone screen held in Lu Mingfei's hand, glowing brightly with futuristic cyan-blue voiceprint waveforms, silver World Tree crest and code A.D.0013 illuminating his wide attentive eyes in the night dark, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Norma / EVA (translucent live-action 3D holographic 18yo delicate girl with warm serene frost-bright smile, ankle-length backward-floating black hair and sheer pearlescent white silk gown in a luminous sapphire-blue light column, accompanied by knee-high levitating silver-sphere automaton Adams); Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), Props: sleek dark metallic smartphone screen glowing with futuristic cyan-blue voiceprint waveform graphics and subtle silver World Tree emblem watermark, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

#### S37（05:31 · 11s · `21:9` · **I2V**）
* **景别与运镜**：超现实特效远景 / 穿梭数据洪流 ｜ **场景**：`特效/黑屏` ｜ **角色**：`eva-norma, lu-mingfei`
* **画面描述**：超现实全球网络蒙太奇：漆黑深邃的赛博空间内，荧光蓝数据洪流越过太平洋，重铸路明非的履历与电子护照，数千机密网关围绕世界树同时点亮！
* **台词 / 旁白**：诺玛（AI女声）：我是诺玛，您的机票、护照和签证将在三周内送达，卡塞尔学院欢迎您。
* **音效 / 配乐**：海量数据包高速流动的清越电子轰鸣与世界网络解锁音 ｜ 宏大震撼赛博史诗交响
* **动效说明（I2V）**：`Camera flies rapidly through glowing cyan holographic data streams, pulsing world map nodes and cascading encrypted records`

```text
Epic cyber-gothic data montage inside a vast pitch-black digital world map: glowing cyan-blue holographic data packets surge across oceans, rewriting passport credentials and transcripts around an enormous luminescent World Tree emblem as thousands of secret global gateways ignite simultaneously, Characters: Norma / EVA (translucent live-action 3D holographic 18yo delicate girl with warm serene frost-bright smile, ankle-length backward-floating black hair and sheer pearlescent white silk gown in a luminous sapphire-blue light column, accompanied by knee-high levitating silver-sphere automaton Adams); Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat), Props: sleek dark metallic smartphone screen glowing with futuristic cyan-blue voiceprint waveform graphics and subtle silver World Tree emblem watermark, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```

#### S38（05:42 · 7s · `16:9` · **2.5D**）
* **景别与运镜**：双人中景 / 微微仰摇 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：路明非刚收起手机笑着走向跳格子的诺诺，突然夜空狂风大作，两人发丝衣物被吹得狂舞，惊愕同时抬头望向墨黑天际。
* **台词 / 旁白**：诺诺：一起来玩跳格子吧！｜路明非：好啊……等等，不会吧？！
* **音效 / 配乐**：远方夜空逐渐逼近的低沉旋翼轰鸣，骤起狂风 ｜ 悬念铜管低鸣迅速攀升
* **动效说明（2.5D）**：`Rising wind gust shaking hair and jacket edges, camera tilting up toward dark sky`

```text
Medium shot on the quiet night street: just as Lu Mingfei steps forward smiling to join Nono in hopscotch, sudden strong rotor wind whips their hair and clothes wildly as both look up in astonishment toward the pitch-black sky, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 16:9 --v 6.1
```

### 尾声与下集钩子

#### S39（05:49 · 12s · `21:9` · **I2V**）
* **景别与运镜**：大远景仰拍 / 巨鸟压境横掠 ｜ **场景**：`pharmacy-street-night` ｜ **角色**：`lu-mingfei, chen-motong-nono`
* **画面描述**：21:9 电影遮幅！一架涂装漆黑的重型直升机如巨大夜枭低空压境掠过南方小城楼宇，刺目探照灯扫过街面上并肩仰望的少年与红发少女。
* **台词 / 旁白**：旁白：公元2009年5月15日，星期五。黑色直升机如巨鸟般掠过南方小城的天空……
* **音效 / 配乐**：震耳欲聋的军用重型直升机旋翼破空声 ｜ 史诗宿命交响全奏冲击
* **动效说明（I2V）**：`Black helicopter swooping smoothly across dark night sky with spinning rotor blur and sweeping volumetric searchlight beam`

```text
Epic widescreen low-angle shot above a southern Chinese city street at night: a sleek matte-black heavy helicopter swoops low overhead like a giant dark bird of prey, powerful white searchlight cutting through swirling night mist across tiny Lu Mingfei and Nono looking up from below, Setting: empty deserted narrow asphalt side street late at night in China, only a single 24-hour pharmacy storefront casting cool mint-green and white neon glow onto the concrete curb and sidewalk, faint warm distant streetlamp halo, quiet poignant solitude, Characters: Lu Mingfei (real-life 18yo 173cm very slender Chinese teenage actor, slightly relaxed shoulders, messy medium-short black hair, subtly downturned tired dark eyes, no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat); Nono / Chen Motong (real-life 20yo 170cm 49kg slender Chinese actress, sleek straight deep burgundy wine-red long hair with subtle natural tips, slightly boyish crisp eyebrows, rare deep wine-red tinted sharp eyes, tailored dark purple wool skirt suit, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels), prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```

#### S40（06:01 · 7s · `21:9` · **2.5D**）
* **景别与运镜**：黑屏极端特写 / 极缓微推后全黑 ｜ **场景**：`特效/黑屏` ｜ **角色**：`无特定主角`
* **画面描述**：画面切入绝对黑暗，正中央一双令人心悸的末世熔融黄金瞳骤然睁开微亮 0.6 秒后隐入黑暗，浮现白色电影字幕与下集 EP03 预告。
* **台词 / 旁白**：旁白：隐藏在历史中的那场战争，拉开帷幕。｜字幕：下集预告 · CC1000 次列车
* **音效 / 配乐**：古老钢铁列车轰鸣铁轨声与悠长沉重汽笛，随后彻底静默 ｜ 骤然切断留白，余下一声低沉大提琴拨弦
* **动效说明（2.5D）**：`Golden dragon eyes glowing briefly in darkness then fading to black with clean episode title card reveal`

```text
Pitch-black cinematic screen with a solitary pair of haunting, apocalyptic molten-gold dragon eyes faintly igniting in the center darkness with subtle heat shimmer, dramatic dark fantasy title-card aesthetic, prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render --ar 21:9 --v 6.1
```
