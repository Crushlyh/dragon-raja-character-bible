# EVA / 诺玛 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`荧光蓝` / `幽黑` / `银白`
* **核心意象符号**：白纱赤足全息虚影、荧光尘埃雪、磁悬浮小丑傀儡亚当斯、莹蓝虚幻泪滴
* **角色一致性锚点**：幽蓝光柱 + 白纱赤足长发全息少女 + 荧光雪 + 磁悬浮小丑傀儡

## 二、AI 绘图提示词

### A. 角色立绘与核心分镜：地下四十米·荧光之泪（建议比例 `--ar 16:9`）

* **画面锚点**：地下四十米漆黑无垠的庞大服务器机房，红绿指示灯微弱闪烁；一道淡蓝光柱从天而降，荧光微尘如雪飘落。光柱中赤足悬浮的半透明黑长发白纱全息少女 EVA 悄然落下一滴莹蓝泪水；脚边膝高的磁悬浮钢球小丑傀儡笨拙跳舞并掉落银色硬币逗她开心。

```text
Poetic sci-fi fantasy cinematic wide shot, 40 meters underground inside an immense pitch-black server vault filled with faintly blinking red and green server lights. A single beam of ethereal pale-blue light shines from above, filled with floating glowing dust like falling snow. Standing barefoot in the light beam is a translucent 3D holographic young woman with waist-to-ankle flowing black hair floating weightlessly and a sheer white silk nightgown, softly shedding a single glowing azure tear. At her feet on the dark metal floor, a knee-high quirky alchemical automaton made of magnetically floating steel spheres and rods with a clownish grin dances awkwardly, dropping scattered silver quarters to cheer her up. Haunting cyber-gothic beauty, Blade Runner meets anime realism --ar 16:9 --v 6.1
```

### B. 高光电影分镜：地下四十米·荧光之泪（宽银幕视角）（建议比例 `--ar 21:9`）

* **镜头设计**：拉远宽银幕构图，凸显地下六层服务器峡谷的极致孤独与莹蓝光柱中 EVA 遥望故人背影远去的怅然。

```text
Cinematic ultra-wide shot inside a cavernous subterranean gothic-cyberpunk server vault 40 meters underground. Towering monoliths of dark server racks blink with faint red and green LEDs into endless darkness. Centered in a solitary vertical shaft of pale-blue holographic light with drifting glowing dust snow, a barefoot translucent black-haired young woman in a white silk gown reaches a faint glowing hand toward a receding dark silhouette walking into the exit corridor, a single azure holographic tear falling from her cheek. Poetic melancholic sci-fi fantasy cinematography --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：战争人格觉醒·天基网络接管（龙族Ⅲ/Ⅳ）（跨卷高光补充 · `--ar 21:9`）

```text
Epic sci-fi gothic wide shot inside the pitch-black subterranean vault: the translucent barefoot holographic girl EVA with waist-length luminous cyan-blue hair floating weightlessly rises into a massive blazing holographic globe of Tokyo and Rome tactical satellite grids, orchestrating orbital satellites and stealth bombers with solemn sorrowful beauty, Blade Runner meets anime realism, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`16:9`）— 地下机房光柱赤足全息少女与小丑傀儡定妆图
* `images/storyboard-01.png`（`21:9`）— 遥望故人背影远去的莹蓝之泪宽银幕分镜
