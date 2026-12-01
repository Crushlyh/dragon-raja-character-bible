# 宫本志雄 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm f/1.4 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`实验服白` / `玳瑁褐` / `红井赤水橙`
* **核心意象符号**：洁白长款实验服与古板玳瑁框眼镜、地下 12 米防洪“铁穹神殿”、名刀“菊一文字则宗”、四人高锥形金刚石超级掘进机、五千吨水银与沸腾红水
* **身高比例与演员选角锚点**：实拍选角约 **175 cm**（穿皮鞋/作业靴约 **177 cm**），不到 30 岁、相貌清秀端正的清瘦日本青年男演员；黑发梳理得整整齐齐，佩戴古板玳瑁框眼镜，全身散发出大学年轻学者与顶尖炼金工程师般的儒雅斯文气息，毫无黑帮凶悍感。
* **英文短视觉锁（`short_anchor_en`）**：`Refined late-20s Japanese scholar-engineer Miyamoto Shio (175cm slender intellectual build, neat combed black hair, handsome gentle features, old-fashioned tortoiseshell-framed glasses), wearing a crisp white laboratory coat over a tidy dress shirt and tie, carrying an ancestral sheathed katana Kikuichimonji at his waist inside monumental industrial underground facilities.`
* **视觉红线**：严禁画成肌肉黑道武士、阴沉反派或白发老学者；必须严格保留“不到30岁清秀端正青年 + 古板玳瑁框眼镜 + 整洁黑发 + 白色实验服”四重原著锚点；全篇保持 35mm 真人电影实拍美学，严禁任何非写实动画、手绘插画或 3D CG 质感。

## 二、AI 实拍电影绘图提示词

### A. 角色定妆剧照（建议比例 `--ar 2:3`）

* **画面锚点**：`ARRI Alexa Mini LF + 85mm f/1.4 Cooke` 实拍源氏重工地底 12 米直径钢铁防洪隧道“铁穹神殿”半身至七分身剧照。背景是泛着冷峻蓝色弧光的巨型耐腐蚀钢壁通道、水流潮汐与吊索焊接的远程深潜器微弱火花；前景不到 30 岁、斯文清秀的宫本志雄身穿笔挺洁白实验服、戴古板玳瑁框眼镜，神情冷静从容，手握工程检测数据板。

```text
Prestige Japanese live-action sci-fi crime drama still, cinematic medium portrait from thighs up, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens inside a colossal 12-meter-diameter steel underground flood-control tunnel beneath Tokyo. A handsome, refined late-20s Japanese actor (Miyamoto Shio, 175cm slender scholar build) with neatly combed black hair and old-fashioned tortoiseshell-framed glasses, wearing an immaculate white laboratory coat over a crisp dress shirt and dark tie, holding a sleek technical tablet with calm professorial poise. Behind him, dark rushing tunnel water, cool xenon ceiling lights, and distant high-altitude welding sparks around a suspended deep-sea bathyscaphe hull cast crisp industrial blue-and-amber reflections, authentic cotton lab-coat fabric and brushed steel texture, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 2:3
```

### B. 核心情绪表情表与三视图参考（建议比例 `--ar 16:9`）

* **镜头设计**：摄影棚中性深灰幕布实拍三视图（正面/侧面/背面展示白色实验服日常装束及红井隧道抗噪耳机、泥水浸染工程服配“菊一文字则宗”作业装束）与四组情绪特写（铁穹神殿儒雅微笑讲解、醒神寺考场式凝神推演、斧刃逃生后顿悟王将死穴的癫狂大笑、临终抛刀致意的坦荡深鞠躬）。

```text
Live-action film costume turnaround and expression contact sheet of the exact same handsome late-20s Japanese actor from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a neutral dark slate studio backdrop. Left half displays full-body front, side profile, and back turnaround views in the crisp white laboratory coat with tortoiseshell glasses, alongside his Red Well tunnel gear featuring knee-high red-water stains, heavy industrial ear-protection headset around neck, and Kikuichimonji katana at waist; right half displays four close-up headshots: gentle courteous scholar greeting, hyper-focused quiet analytical calculation, sudden unhinged triumphant laughter upon cracking an enemy scheme, and solemn dignified final salute. Clean cinema studio lighting, authentic skin texture and cotton twill folds, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：超级掘进机前的狂笑智将（龙族Ⅲ下）（建议比例 `--ar 21:9`）

* **镜头设计**：暗无天日的地底红井六米直径岩石隧道尽头，赤红滚烫的地下水没过膝盖。浑身溅满水渍血污的宫本志雄摘下“菊一文字则宗”准备掷给远处暗影中的瘦小少女背影，自己爬上四人高的巨型锥形金刚石合金超级掘进机控制台，在 170 分贝狂暴震颤与炽烈橙红钠灯逆光中迎着崩塌岩层仰天狂笑。

```text
Live-action dark-fantasy blockbuster film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens deep inside a subterranean 6-meter bored rock tunnel flooded knee-deep with steaming crimson-tinted Red Well water. Wearing a drenched, mud-stained white lab coat with industrial ear-protection around his neck and tortoiseshell glasses gleaming wildly, Miyamoto Shio leans from the control deck of a towering four-story conical diamond-studded tunnel boring machine, throwing his ancestral katana forward into the dark mist toward a distant petite girl silhouette while laughing with triumphant maniacal defiance as the massive rotating drill head shatters the final rock wall into blinding red water spray and silver mercury vapor. Dramatic practical amber sodium tunnel lamps clashing with violent red torrent mist, zero magic glow, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照、三视图、表情表与宽银幕分镜后，请归档至本目录的 [images/](images/) 文件夹：

* `images/portrait-main.png`（`2:3`）— 铁穹神殿白实验服玳瑁眼镜定妆剧照
* `images/turnaround.png`（`16:9`）— 白色实验服与红井工程配刀装束三视图参考
* `images/expression-sheet.png`（`16:9`）— 四态核心情绪表情表实拍参考
* `images/storyboard-01.png`（`21:9`）— 红井隧道超级掘进机狂笑破壁殉职宽银幕分镜
