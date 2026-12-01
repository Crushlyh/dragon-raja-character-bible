# 风魔小太郎 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`精铁灰` / `乌鸦黑` / `暮燃橘`
* **核心意象符号**：黑色传统和服与厚呢子披肩、切腹仪轨怀剑、蜘蛛家纹劳斯莱斯、石雕摩托车墓碑、高天原天台炽烈火柱
* **身高比例与演员选角锚点**：实拍选角约 **173 cm**（穿木屐/便履约 **175 cm**），70 余岁精瘦干练如钢丝缠骨的日本老派硬汉演员；梳理严密的雪白长发（战时披散如雄狮长鬃），深邃如刀刻的皱纹与锐利冷冽眼神，站立时宛如一尊精铁锻打而成的战国武士雕像。
* **英文短视觉锁（`short_anchor_en`）**：`70s Japanese grandmaster ninja elder Fuma Kotaro (173cm lean forged-iron build, neatly combed snow-white hair that flies like a lion's mane in combat, deeply etched stern features with razor-sharp knife-like eyes), wearing an austere traditional black kimono and dark haori over a heavy wool shawl, carrying an ancestral sheathed tanto dagger at his sash and a vintage wooden tobacco pipe.`
* **视觉红线**：严禁画成蒙面黑衣卡通忍者或驼背枯瘦怪老人；必须保留“黑色和服+白发老人+精铁如刀气场+怀剑/烟斗”写实极道宗师形象；全篇保持 35mm 真人电影实拍美学，严禁任何非写实动画、手绘插画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`ARRI Alexa Mini LF + 85mm f/1.4 Cooke` 东京夜雨石砌庭院实拍半身/七分身剧照。70 余岁精铁般冷峻的白发老人风魔小太郎身着纯黑传统日式和服与厚实炭黑呢子披肩，立于带有微弱蜘蛛纹金属饰件的黑色加长豪华轿车旁，一手执复古烟斗，另一手稳稳按住腰间切腹怀剑剑柄，雨滴落在肩头丝毫不显狼狈，眼神冷厉宛如刀尖直指镜头。

```text
Prestige Japanese live-action neo-noir yakuza drama still, cinematic medium portrait from thighs up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens on a rain-slicked Tokyo shrine courtyard at night beside an unbranded classic black luxury limousine. A 70s Japanese grandmaster elder actor (Fuma Kotaro, 173cm lean forged-iron physique) with neatly swept snow-white hair, deeply weathered granite features, and piercing knife-sharp eyes, wearing an austere traditional black kimono draped with a heavy dark charcoal wool shawl, holding a vintage tobacco pipe in one weathered hand while the other rests poised on an ancestral tanto dagger tucked at his obi sash. Subtle wet stone reflections, cold slate rain highlights against warm amber porch lantern bokeh, authentic raw silk weave and wool texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚中性深灰幕布实拍三视图（正面/侧面/背面展示纯黑传统和服、炭黑呢子披肩与怀剑形制，及天台决战披发破损和服态）与四组核心情绪特写（宗家会议精铁冷视、暴雨谈判坦白俗念的自嘲浅笑、枪口抵胸纹丝不动的死士威仪、天台门前白发狂舞声嘶力竭唤“爱子”）。

```text
Live-action film costume turnaround and expression contact sheet of the exact same 70s Japanese grandmaster actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral dark slate studio backdrop. Left half displays full-body front, side profile, and back turnaround views wearing the austere black kimono with dark wool shawl, wooden geta, and obi-tucked tanto dagger alongside his battle-torn wet rooftop look; right half displays four close-up headshots: razor-sharp forged-iron elder stare, wry candid half-smirk during rain negotiation, unflinching stoic calm with a gun barrel pressed off-frame, and fierce lion-maned roaring command calling out to Aiko. Crisp cinema studio lighting, authentic wrinkles and woven fabric grain, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：天台铁门前的雄狮怒目与汽油桶火柱（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：暴雨狂风中的高天原顶楼天台边缘。雪白长发散乱披飞如雄狮长鬃、黑色和服湿透染血的风魔小太郎高举一只正在被铁打火机点燃的金属汽油桶，面向从破损铁门后缓缓走出的白发金瞳妖鬼风间琉璃纵身冲刺；下一秒橘红色实拍爆炸烈焰冲天而起，撕裂漫天冷蓝暴雨夜幕。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on the storm-lashed concrete rooftop of Takamagahara night club in Tokyo. Drenched in torrential rain and crimson blood, white-haired elder Fuma Kotaro—his snow-white hair flying wildly like a lion's mane and tattered black kimono soaked—charges forward hoisting a heavy steel gasoline drum ignited by a small flame lighter, hurling himself toward an eerie pale-haired golden-eyed supernatural swordsman silhouetted against a shattered steel doorway. Blinding practical orange-gold gasoline fireballs erupt violently into the pouring cold slate-blue night rain, authentic pyro blast sparks and water spray, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 黑和服呢子披肩握怀剑雨夜定妆剧照
* `images/turnaround.png`（`16:9`）— 黑色和服、呢子披肩与战损态三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 高天原天台举汽油桶冲向风间琉璃火柱殉道宽银幕分镜
