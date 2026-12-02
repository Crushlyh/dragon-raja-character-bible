# 参孙 — 视觉形象与实拍电影生物特效分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：好莱坞顶级真人实拍怪兽灾难大片 VFX 质感（ARRI Alexa 65 + 真实摄影机水花、暴雨光学反射与写实爬行类鳞甲纹理，严禁动漫/手绘/塑料网游 CG 感）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`玄铁黑鳞 (#181B1F)` / `浑浊江青 (#2B3E3F)` / `幽暗锈铜 (#6B4E35)`
* **核心意象符号**：15 米流线型玄铁黑鳞巨龙、暗礁状锯齿背脊、铁面具般森严骨甲龙首与一米弧形泛黄毒牙、两千吨三峡人字船闸、诺顿掌下的低垂铁首
* **尺度与生物解剖锚点**：全长 `15 米`（50 英尺），极具水生捕食者效率的流线型修长蛇颈龙/巨鳄混合体态，全身覆盖沉重反光的玄铁黑龙鳞与多年潜江附着的泥苔痕迹
* **英文短视觉锁（Short Anchor）**：`Samson (photorealistic 15-meter streamlined amphibious black dragon retainer, wet obsidian iron-like crocodilian scales, jagged reef-like dorsal spine ridges, iron-mask armored dragon skull with meter-long curved yellowed venomous fangs, cold amber-gold dragon pupils)`
* **视觉红线（DON'T）**：严禁二次元、Q 版卡通龙、欧美高饱和胖肚子奇幻龙或廉价手游 3D 渲染；参孙不会说人类语言，也不穿人类衣物，是一头冰冷潮湿、充满真实物理重量的两千年水底护墓古兽。

## 二、AI 实拍电影 VFX 绘图提示词

### A. 龙侍生物定妆概念照（建议比例 `--ar 2:3`）

* **画面锚点**：ARRI Alexa 65 写实生物摄影棚级水下破浪特写，展示参孙 15 米流线型黑鳞头颈部从浑浊暴雨江水暗流中缓缓浮现——铁面般森严的骨甲头颅、弧形泛黄一米毒牙与雨夜冷光下湿润反光的黑鳞细节。

```text
Photorealistic Hollywood dark-fantasy blockbuster VFX creature still, vertical close-up study shot on ARRI Alexa 65 with 50mm Panavision lens, a colossal 15-meter ancient amphibious black dragon emerging half-submerged from dark churning Yangtze river rapids during a torrential rainstorm, iron-mask-like armored obsidian skull, jagged reef-like dorsal spine plates glistening wet, meter-long curved yellowed venomous fangs protruding beneath flared nostrils, cold piercing amber-gold reptilian pupils reflecting harsh ship tungsten floodlights, thick mist and heavy rain droplets clinging to scarred metallic-black scales with subtle silt traces, practical wet physics and atmospheric depth, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not cartoon dragon, not plastic toy render, no text, no watermark
```

### B. 生物细节三视图与神态演化参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款铁面黑鳞龙首解剖结构与玄铁鳞片质感，横向排布 4 格关键生物状态与正/侧/俯身躯比例图（江面暗礁潜伏背脊、暴起张口毒牙特写、两千吨钢闸截伤残躯、在君主手掌前垂首顺服的悲鸣低嘶）。

```text
Photorealistic Hollywood VFX creature turnaround and 2x2 behavioral study sheet of the exact same 15-meter amphibious black dragon from <Picture 1>, rendered under overcast studio reference lighting and wet rain atmosphere, showing full streamlined 15-meter serpentine-crocodilian side profile, dorsal reef-ridge top view, and four close-up behavioral plates: submerged lurking spine, roaring meter-long yellow fangs bared, steel-gate maimed battle scars, and submissive lowered iron skull beneath a master's hand, physically accurate wet obsidian scales, subtle 35mm film grain, not anime, not illustration, not cartoon, not plastic CGI, no text, no watermark
```

### C. 高光电影宽银幕分镜（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》第五幕暴雨狂澜名场面宽银幕定格——夜色三峡江心炸起二十米高浊浪水墙，全长 15 米的玄铁黑鳞巨龙参孙违背重力跃出水面，修长如钢鞭般的巨尾在闪电与船灯逆光中狠狠拍碎一架重型双旋翼救援直升机机身，火花四溅混入漫天暴雨。

```text
Photorealistic Hollywood monster-disaster blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens, catastrophic stormy night inside the steep misty cliffs of the Yangtze Three Gorges; erupting from a 20-meter wall of churned muddy river spray, the colossal 15-meter streamlined obsidian-black dragon launches bodily through torrential rain and whips its massive jagged-spine tail straight into a heavy twin-rotor maritime search-and-rescue helicopter in mid-air (no markings), shattering metal hull panels with realistic sparks and wind-torn rotor spray while tungsten searchlights from the pitching ship below cut violently across wet black dragon scales, breathtaking practical scale and water physics, subtle organic 35mm film grain, not anime, not illustration, not digital painting, no text, no watermark
```

## 三、图片形象存放清单

生成龙侍概念剧照与宽银幕分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 龙侍实拍级 VFX 主定妆图（2:3）
* `images/turnaround.png` — 15 米龙躯比例与神态三视图参考（16:9）
* `images/expression-sheet.png` — 生物状态/战损神态对照表（16:9）
* `images/storyboard-01.png` — 跃江二十米击落直升机宽银幕分镜（21:9）
