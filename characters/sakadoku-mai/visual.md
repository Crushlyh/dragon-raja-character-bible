# 酒德麻衣 — 视觉形象与 AI 分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：哥特暗黑奇幻 × 电影写实厚涂（适配 Midjourney v6 / Flux / 即梦）

## 一、视觉色板与锚点

* **视觉主色调**：`漆黑` / `绯红` / `银灰`
* **核心意象符号**：高马尾与两尺长鬓、雕花银蝶发箍、绯红眼影、格洛克双枪、白玫瑰
* **角色一致性锚点**：高马尾 + 两尺长黑鬓银蝶发箍 + 血色绯红眼影 + 黑色紧身战术服 + 格洛克双枪

## 二、AI 绘图提示词

### A. 角色立绘人设卡（建议比例 `--ar 2:3`）

* **画面锚点**：身高超1.75m的绝美艳丽日本女性，极致火辣曲线；乌黑长发扎高马尾，两侧刻意蓄养的两尺长漆黑发鬓垂落胸前，鬓梢各扣一枚雕花银色蝴蝶发箍；眼角抹浓艳如血的绯色眼影；身穿紧身黑色忍者战术服，大腿捆绑加长管格洛克手枪，手持两柄冷冽无声的直刃长刀。

```text
Full-body character design of a breathtakingly alluring, tall Japanese femme fatale assassin (175cm+) with an hourglass supermodel physique. Jet-black hair tied in a high ponytail with two striking two-foot-long side locks framing her sharp face, each tipped with an ornate silver butterfly hair clasp. Vivid crimson-red eyeshadow accenting her sharp mocking eyes. Wearing a sleek skin-tight matte black tactical ninja bodysuit, tactical thigh holsters with extended-barrel Glock pistols, holding dual sleek matte-black straight blades. Dark gothic hall shadows, high-fashion cyberpunk-fantasy painterly style --ar 2:3 --v 6.1
```

### B. 高光电影分镜：黑暗奥丁厅·刃旋岚与冰冷枪口（建议比例 `--ar 21:9`）

* **镜头设计**：极暗高反差慢动作定格。漆黑奥丁厅中央，银色蝴蝶发箍悬于无形蛛丝之上；刀刃相交迸射火星照亮她尖俏冷艳的脸与血色眼影，另一只手已将格洛克手枪冰冷抵在恺撒额心。

```text
Dramatic ultra-dark cinematic freeze-frame in a pitch-black gothic cathedral hall. A shower of bright orange sparks erupts from the clash of a black hunting knife and a Japanese tactical straight blade, momentarily illuminating the sharp smirking face and crimson eye makeup of a dark-haired female assassin leaning inches away from a blonde aristocratic young man. While her right hand locks his blade, her left hand presses the cold muzzle of a Glock pistol flush against his forehead. Faint silver butterfly hairpins glinting in the surrounding darkness on invisible threads. Intense neo-noir martial arts thriller style --ar 21:9 --v 6.1
```

### C. 跨卷高光分镜：湮没之井·黄金瞳双剑战龙王（龙族Ⅱ）（跨卷高光补充 · `--ar 21:9`）

```text
Cinematic wide action shot inside a flooded 1200-ton mercury alchemy chamber: a tall alluring Japanese female ninja in black tactical bodysuit with flying long side-locks and blazing golden dragon eyes leaps across shimmering liquid silver, dual-wielding two glowing ancient Japanese spirit blades (Ame-no-Habakiri and Futsunomitama) that unleash intersecting violet lightning domains against a massive crimson bone scythe, ultra-detailed dark fantasy cinema, 8k --ar 21:9 --v 6.1
```

## 三、图片形象存放清单

生成定妆立绘、三视图与电影分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 黑色忍者战术服+银蝶长鬓双刀定妆立绘
* `images/storyboard-01.png`（`21:9`）— 漆黑奥丁厅刀光迸火枪抵额心分镜
