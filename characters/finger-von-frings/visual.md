# 芬格尔·冯·弗林斯 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`脏绿` / `灰褐` / `荧光蓝`
* **核心意象符号**：蓬乱蒲公英乱发与胡茬、一叠美钞、发光电脑显示器、透明青铜城地图胶片
* **角色一致性锚点**：蒲公英乱发 + 浓密胡茬 + 银灰精明眼眸 + 皱巴墨绿格子衬衫

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：26岁左右高大瘦削的德国青年，蓬松乱发宛如枯萎蒲公英，浓密打结的络腮胡，但眉骨英挺、银灰色眼睛透着狡黠与精明；身穿皱巴巴的墨绿格子旧衬衫，手里攥着鸡腿或一叠美钞。

```text
Character design of a tall, lanky 26-year-old German young man with wildly messy long hair like a dandelion, thick unkempt beard, sharp handsome features underneath, piercing silver-grey eyes gleaming like candlelight. Wearing a wrinkled dark green plaid shirt and baggy trousers. Leaning lazily against a cluttered desk covered in glowing laptops, coffee cups, and stacks of cash, holding a half-eaten chicken leg with a shameless rogue grin. Warm cluttered dorm lighting, cinematic illustration --ar 2:3 --v 6.1
```

### B. 高光电影分镜：午夜狗仔办公室·黑客救场（建议比例 `--ar 21:9`）

* **镜头设计**：动态环绕中景。堆满老式电脑的昏暗新闻社办公室，幽蓝屏幕光打在芬格尔汗湿紧绷的脸上；他褪去痞气、双目如炬，高举两张叠加的透明青铜城地图胶片对着顶灯狂吼指挥。

```text
Cinematic medium shot inside a dimly lit, chaotic college newsroom packed with glowing computer monitors and tangled cables. A tall, scruffy bearded German man with wild hair leaps onto a desk, holding two overlapping transparent blueprint slides of an ancient bronze labyrinth up against a harsh overhead fluorescent lamp. His usual goofy demeanor is completely gone—his silver-grey eyes are fiercely focused and dripping with sweat as he shouts into a headset. Blue monitor glow, dramatic high-stakes thriller cinematography --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：暴雨高架路·黑炎“暝杀炎魔刀”（龙族Ⅳ尾声）（跨卷高光补充 · `--ar 21:9`）

```text
Cinematic wide shot on a torrential rain-lashed urban highway overpass at night. A tall, scruffy bearded German man with wild windswept hair stands beside a masked female ninja assassin, lighting a cigar while gripping a transformed ancient katana whose elongated twisted pitch-black blade erupts with raging black flames that vaporize falling rain droplets, slicing the concrete highway bridge cleanly in two, neon dark fantasy cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 303宿舍邋遢狗仔师兄定妆立绘
* `images/storyboard-01.png`（`21:9`）— 午夜新闻室高举青铜城胶片黑客救场分镜
