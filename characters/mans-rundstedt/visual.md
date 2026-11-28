# 曼斯·龙德施泰特 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`深海蓝` / `烟褐` / `炽橙`
* **核心意象符号**：不灭的雪茄火头、L115A3 重型狙击步枪、红漆灰锡瓶、摩尼亚赫号绿色声呐屏、无尘之地空气波纹盾
* **身高比例与演员选角锚点**：**45–50 岁德国硬汉男演员**（身高约 **182 cm**、体格宽厚精悍），留精悍修剪短胡须、一对**剃刀般锋利的细眉**、经风霜雕刻的冷硬下颌线；身着风化深海蓝船长大衣内搭湿水战术装备，嘴角咬着燃着的雪茄，立于暴雨肆虐的摩尼亚赫号甲板或驾驶室中。
* **英文短视觉锁（`short_anchor_en`）**：`Rugged 45-to-50-year-old bearded German sea-captain professor actor (182cm broad-shouldered veteran build, razor-thin sharp eyebrows, weathered jawline with close-cropped salt-and-pepper beard), wearing a rain-lashed dark navy captain's greatcoat over tactical gear on the Moeniauk deck, clenching a lit cigar, slinging an L115A3 sniper rifle.`
* **视觉红线**：严禁变成臃肿滑稽喜剧肥佬或奶油书生；释放“无尘之地”时须以透明空气激波光学折射表现，绝不出现网游蓝光能量罩或非实拍手绘线条。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`85mm f/1.4` 暴雨轮渡驾驶室实拍影视剧照。45–50 岁留精悍短胡须的德国船长兼教授立于绿光闪烁的声呐仪与雨打舷窗前，剃刀般锋利的细眉微蹙，嘴角叼着点燃的古巴雪茄，身着被水汽打湿的深蓝旧船长大衣，肩扛橄榄绿 L115A3 重型狙击步枪，另一手提着斑驳红漆灰锡炼金瓶。

```text
Prestige international action-thriller live-action drama still, cinematic medium portrait from mid-thigh up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens. A rugged, commanding 45-to-50-year-old German sea-captain professor actor (182cm broad veteran build) with razor-thin sharp eyebrows, weathered resolute jawline, and close-cropped salt-and-pepper beard, clenching a lit cigar between his teeth as thin smoke curls upward. Wearing a dark navy weathered captain's wool greatcoat over wet-weather tactical harness and a brushed-steel mechanical dive watch, resting an olive-drab L115A3 heavy sniper rifle over his shoulder and holding an antique red-lacquered grey-tin alchemical bottle in his gloved hand. Standing on the rain-lashed Moeniauk wheelhouse deck with glowing green sonar instruments behind rain-streaked glass, moody tungsten-and-emerald storm lighting, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：真人影视定妆棚中性深灰幕布实拍参考图。左侧展示深蓝船长大衣+战术背带+L115A3 步枪全身正/侧/背三视图，右侧四格特写记录叼雪茄温和逗娃笑、听闻好消息狂喜、暴雨甲板怒吼撑开“无尘之地”杀意与腰部重伤仍微笑托孤的英雄诀别。

```text
Live-action film costume and expression reference sheet for the same rugged 45-to-50-year-old bearded German sea-captain professor actor in a dark navy captain's greatcoat over tactical gear with L115A3 rifle, shot on ARRI Alexa Mini LF with 50mm Cooke cinema lens against a neutral dark slate studio backdrop. Left half shows full-body front, side profile, and back turnaround views showing the weathered coat drape and gear rig; right half shows four close-up headshots: warm cigar-clenching paternal grin, uninhibited joyous laughter in the cabin, furious bloodshot storm-deck battle roar, and peaceful exhausted dying smile cradling a damp cigar. Authentic weathered skin pores, damp wool texture and beard stubble, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：三峡船闸·言灵无尘之地（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅰ》三峡大坝暴雨狂雷夜实拍好莱坞级灾难视效分镜。摩尼亚赫号全速冲过二十米轰鸣瀑布腾空跃起，后方两千吨巨型钢制人字船闸在电光火石间轰然合拢；船尾甲板上，曼斯船长紧捆铜罐怒吼龙文释放透明空气激波斥力场（言灵·无尘之地），硬生生将十五米黑鳞龙侍参孙喷射的炽橙爆燃火柱偏转炸散。

```text
Live-action dark-fantasy disaster blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens in a torrential lightning thunderstorm at the Three Gorges Dam. The heavily armed steel tugboat Moeniauk launches airborne over a churning twenty-meter roaring waterfall as colossal 2,000-ton rusted steel lock gates slam shut with showering sparks behind it. Standing fearlessly on the drenched stern deck lashed by heavy rope to a bronze urn, the bearded German captain in his navy greatcoat roars an ancient incantation, projecting a Dustless Field kinetic air-pressure barrier—rendered as an invisible spherical shockwave of shimmering optical air-refraction distortion—that deflects a blinding practical blowtorch jet of orange explosion fire erupting from the jaws of a 15-meter black-scaled serpentine dragon lunging out of the foaming rapids. Forked lightning across pitch-black storm clouds, torrential practical water spray and anamorphic flare, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 摩尼亚赫号驾驶室叼雪茄扛 L115A3 狙击枪定妆剧照
* `images/turnaround.png`（`16:9`）— 角色全身三视图定妆参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 三峡暴雨船闸释放言灵·无尘之地硬撼龙侍宽银幕分镜
