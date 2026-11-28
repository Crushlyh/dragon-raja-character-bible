# 上杉越 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / ARRI Alexa 65 Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`炽金` / `煤黑` / `琥珀棕`
* **核心意象符号**：花白分头围裙拉面摊大叔、黑夜长风衣与背负一整帆布袋传世日本名刀、赤膊古铜色巨龙日出纹身、日全食黑炎“言灵·黑日”与古铜枯骨站化
* **身高比例与演员选角锚点**：真实约 `176cm` 的年近九十岁中日法混血老牌实力派男演员；花白头发梳成整整齐齐的分头，平素略显佝偻懒散如市井拉面老头，一旦皇血沸腾直起腰背拔刀迎战，则肌肉充盈赤红宛如山岳般巍然帝王（裸露古铜色脊背刺有**巨龙与日出纹身**）；领口贴身藏着一枚银十字架。
* **英文短视觉锁（`short_anchor_en`）**：`Uesugi Etsu (real-life weathered charismatic 85-90yo Sino-Japanese-French elderly male actor, neatly parted graying-white hair, shifting from flour-dusted ramen stall apron with black head-towel into towering black-trench-coat Shadow Emperor carrying a bulging canvas bundle of antique Japanese katana hilts, molten-gold royal eyes, giant dragon-and-sunrise back tattoo, and black-flame solar eclipse Black Sun)`
* **视觉红线**：严禁一开始演成高冷仙风道骨老帅哥——拉面摊状态必须有真实的烟火潦草感与围裙面粉质感；黑日特效必须呈现日全食黑洞吸积风暴与刺目日冕环，绝不画成廉价火焰特效；严禁非真人风格化线条、手绘涂抹或 3D CGI 渲染塑料感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照：卸围裙背刀·黑日影皇觉醒态（建议比例 `--ar 2:3`）

* **画面锚点**：深夜东京街角冒着热气的实景拉面摊与雨夜阴影交界处，花白整齐分头、额系黑色毛巾的老大叔解下沾着面粉的白围裙，换上黑夜般的长风衣，肩上斜挎着鼓胀的帆布袋——袋口露出十余柄古朴传世日本名刀（三日月宗近、和泉守兼定等）的刀柄，双眸如远山之巅燃起熔金皇血光芒，身后雨雾中隐现一轮吞噬周围光线的日全食“黑日”冕环。

```text
Prestige Japanese urban-fantasy live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens at the rain-slicked border between a warm steaming late-night Tokyo ramen stall and dark midnight shadows. A weathered, charismatic elderly Sino-Japanese-French lead actor (looking nearly 90 yet surging with sudden youthful vigor) portraying Uesugi Etsu: neatly parted graying-white hair, black sweat-towel tied around his brow, untying a flour-dusted white cotton apron over a dark long trench coat, shouldering a heavy bulging canvas duffle bag bristling with the ornate hilts of a dozen antique Japanese katanas. His molten-gold royal eyes burn with towering sovereign resolve as a terrifying pitch-black solar eclipse ring with an incandescent crimson-gold corona (Word Spirit Black Sun) begins distorting the rain steam behind him. Warm tungsten stall bulb contrasting against cold rain and eclipse shadow, authentic weathered skin and worn fabric textures, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3 --v 6.1
```

### B. 造型三视图与四联核心情绪表情参考表（建议比例 `--ar 16:9`）

* **画面锚点**：同一位中日法混血老牌男演员的拉面大叔/黑风衣影皇双态参考三视图，与四联核心情绪特写：1）东大后街拉面摊抠门混不吝拌嘴笑态、2）机场电话得知“双胞胎儿子”消息瞬间颤抖哽咽的迟来父爱态、3）海萤岛燃起黄金瞳俯瞰龙蝰银河的影皇威严态、4）死战临终清朗大笑吟诵圣经与和歌的洒脱殉道态。

```text
Live-action film wardrobe and casting reference sheet shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral warm-charcoal studio backdrop. Same weathered charismatic elderly Sino-Japanese-French male actor with neatly parted graying-white hair, wearing a dark long trench coat over a flour-dusted ramen shirt with a silver cross tucked at his collar and carrying a canvas bundle of antique katanas. Left half shows full-body front, side profile, and back turnaround; right half shows a 2x2 close-up expression grid: 1) gruff witty ramen-stall uncle squinting in cheerful banter, 2) trembling tearful paternal awe upon learning he has twin sons, 3) majestic molten-gold royal eyes of the Shadow Emperor in battle, 4) serene defiant smile reciting final verses amid rising embers. Deep character wrinkles, natural hair strands, clean studio lighting, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9 --v 6.1
```

### C. 高光电影宽银幕分镜：海萤人工岛·黑日坍缩与古铜枯骨（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅲ下》海萤人工岛海啸末日实景。惊涛拍岸的跨海公路上，一轮庞大遮天的漆黑日全食“黑日”正疯狂逆旋并爆发出剧烈向心引力风暴，将涌来的如银蓝银河般的巨型海蛇尸守（鬼齿龙蝰）与百吨海水倒卷扯入黑炎灰烬；在刺目赤金日冕与漆黑火焰核心处，血肉燃尽化作一具**古铜色骷髅**的上杉越依然双手扶着插进公路的传世双柄唐样大刀巍然挺立。

```text
Live-action apocalyptic dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens on the wave-battered Umihotaru artificial island highway in Tokyo Bay during a nocturnal tsunami storm. A colossal, terrifying pitch-black solar eclipse sphere ringed by a blinding crimson-gold fiery corona (Word Spirit Black Sun) unleashes an immense centripetal gravity storm, violently sucking surging tsunamis of black seawater and swarms of silver-blue monstrous sea-dragons upward into white ash. Standing upright at the blinding molten core in waist-deep churning water, Uesugi Etsu—reduced to a proud gleaming bronze-colored human skeleton beneath tattered black coat shreds—grips the hilts of twin legendary antique Japanese katanas driven deep into the cracked asphalt. Monumental catastrophic scale, practical ocean spray and swirling ember ash, Hollywood practical VFX, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成实拍定妆剧照、三视图与电影宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 拉面围裙卸衣背负整袋传世名刀与黑日初现定妆剧照
* `images/turnaround.png`（`16:9`）— 演员全身三视图与名刀袋定妆参考
* `images/expression-sheet.png`（`16:9`）— 市井老顽童到黑日影皇四联情绪表情表
* `images/storyboard-01.png`（`21:9`）— 海萤岛黑日焚尽龙蝰银河与古铜枯骨站化宽银幕分镜
