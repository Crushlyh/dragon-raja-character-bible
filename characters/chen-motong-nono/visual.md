# 陈墨瞳（诺诺） — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`葡萄酒红` / `深紫` / `银白`
* **核心意象符号**：10cm 玛丽珍高跟鞋、法拉利 599 GTB、银色嵌钻四叶草耳坠
* **角色一致性锚点**：葡萄酒暗红微卷长发 + 深紫职业套裙 + 10cm 紫金玛丽珍高跟鞋 + 银色四叶草耳坠

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：20岁高挑华裔少女，微卷的深葡萄酒红色长发，锋利而略带妩媚的眼眸；身着修身深紫色职业套裙、月白色真丝衬衣、10厘米紫金色玛丽珍高跟鞋，耳垂佩戴闪耀碎钻的纯银四叶草坠子，手腕戴银色嵌钻欧米茄表，嘴角噙着一抹骄傲狡黠的笑。

```text
Full-body character design of a tall, striking 20-year-old Chinese-American young woman, wavy deep burgundy wine-red long hair, sharp alluring eyes with an arrogant playful smirk. Wearing a tailored dark purple skirt suit, moon-white silk blouse, sheer purple stockings, 10cm purple-gold Mary Jane high heels, sterling silver four-leaf clover diamond earrings, luxury silver watch. Standing confidently with one hand on hip, warm sunset rim light catching red hair highlights, sleek urban gothic fantasy art style, sharp painterly brushstrokes, high fashion detail --ar 2:3 --v 6.1
```

### B. 高光电影分镜：放映厅·天使之门洞开（建议比例 `--ar 21:9`）

* **镜头设计**：低机位逆光推镜头。昏暗老旧的电影院放映厅大门被推开，刺眼白光如天使之门倾泻而入；诺诺红发飞扬、气场凌厉地大步走入，身后门外隐约停着一辆火焰般耀眼的红色法拉利 599 GTB，全场喧闹的同学在暗影中集体失声惊愕。

```text
Cinematic movie still, dramatic backlit entrance shot inside a dim movie theater. Double doors swing wide open, blinding golden-white light flooding the dark aisle. A stunning tall woman with dark crimson wavy hair in a sharp dark purple suit and high heels strides in like a descending avenging angel, fierce knife-like gaze. Outside the glass doors in the rain-slicked night, the glowing silhouette of a flame-red Ferrari 599 GTB supercar. Shocked high school students frozen in shadow in the foreground. Volumetric light rays, floating dust motes, Wong Kar-wai meets modern fantasy cinema --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：昆明湖订婚 / 婚庆大厦双管拒镰鼬（龙族Ⅱ）（跨卷高光补充 · `--ar 21:9`）

```text
Cinematic wide action still inside a dim marble building corridor under swarming pale winged monsters (Kamaitachi). A striking burgundy-haired young woman in a crimson Lionheart dress stands back-to-back in defiance, dual-wielding two broken steel pipes like dual katanas with fierce arrogant eyes, sparks and feathers flying in moody volumetric light, semi-realistic anime cinematic painting style, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 深紫套裙正式定妆立绘
* `images/portrait-casual.png`（`2:3`）— 棒球帽+牛仔裤+紫色慢跑鞋日常装（可选）
* `images/storyboard-01.png`（`21:9`）— 放映厅逆光推门“天使之门”名场面分镜
