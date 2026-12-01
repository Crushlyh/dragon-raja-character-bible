# 伊莎贝拉 & 巴布鲁 — 视觉形象与实拍电影分镜提示词

> 全局统一画风规范请参阅：[prompts/style-guide.md](../../prompts/style-guide.md)  
> **统一基调**：真人影视级电影实拍美学（ARRI Alexa Mini LF + Cooke 85mm / 50mm 电影人像 / Anamorphic 2.39:1 宽银幕电影剧照）

## 一、视觉色板与实拍锚点

* **视觉主色调**：`象牙蕾丝白` / `威尼斯落日金棕` / `狮心猩红` / `炭黑西装`
* **核心意象符号**：威尼斯落日般的手冲咖啡、白蕾丝裙摆与3英寸罗马鞋、红枫会议厅与武器公文箱、狮心会猩红交接合影
* **身高比例与选角锚点**：
  * **伊莎贝拉（`isabella-and-babulu:isabella`）**：实拍选角约 **168cm**（着3英寸罗马高跟鞋约 **175cm**），明媚纤腰长腿的20岁西班牙裔美少女演员，黑亮长发末端带细碎小卷，风衣下隐露白蕾丝裙摆；
  * **巴布鲁（`isabella-and-babulu:babulu`）**：实拍选角约 **183cm** 优雅干练的20岁非洲裔精英男演员，笔挺炭黑西装佩戴猩红狮纹徽章。
* **英文短视觉锁（Short Anchor）**：`Cassell sophomore officer duo: graceful 20yo Spanish-descent 168cm Isabella with glossy long hair curled at tips, tailored trench coat over white lace dress and 3-inch Roman sandals holding coffee; beside dignified 183cm African-heritage Lionheart President Babulu in a sharp charcoal suit with crimson lion crest.`
* **视觉红线（DON'T）**：**严格区分学生会秘书伊莎贝拉与校董女爵伊丽莎白·洛朗**（绝不出现黑蕾丝哀悼面纱或银质洛朗胸针）；保留西班牙裔明媚面容与罗马鞋白蕾丝特征，巴布鲁保持斯文干练青年领袖气场；全套严格锁定 35mm 真人实拍电影质感，绝无二次元动漫、插画、厚涂或 3D CG 笔触。

## 二、AI 实拍电影绘图提示词

### A. 双人定妆剧照（建议比例 `--ar 16:9`）

* **画面锚点**：`ARRI Alexa Mini LF + 50mm Cooke` 卡塞尔学院安珀馆红枫大门前实拍双人七分身剧照。暖金色古典吊灯与红木嵌板映衬下，左侧 168cm 西班牙裔秘书伊莎贝拉微敞浅驼风衣露出白色蕾丝连衣裙，黑亮长发末梢打着细碎小卷，手端一只仿佛映着威尼斯落日的精致瓷杯咖啡；右侧 183cm 优雅非洲裔狮心会长巴布鲁身着笔挺深炭灰西服、领口别猩红狮纹徽章，手持狮心会官方卷宗沉稳而立。

```text
Prestige international youth-fantasy live-action drama still, cinematic dual portrait from knees up, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens inside the warm mahogany-paneled foyer of Cassell College's Amber Hall beneath tall arched leaded windows. Left: Isabella (20yo 168cm graceful Spanish-descent sophomore actress with warm radiant features and glossy dark hair curled softly at the tips), wearing a tailored light-camel trench coat parted over a white lace dress and 3-inch Roman heeled sandals, holding a delicate porcelain coffee cup radiating warm amber steam. Right: Babulu (20yo 183cm dignified, well-tailored African-heritage sophomore actor with poised aristocratic carriage), wearing a crisp dark charcoal Lionheart suit pinned with a subtle crimson lion-crest badge and holding a formal society folder. Warm golden afternoon window light, authentic wool and lace textures, creamy shallow depth of field, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### B. 核心情绪表情表与双人三视图参考（建议比例 `--ar 16:9`）

* **参考设计**：`portrait-main.png` 锁定同款西班牙裔女演员与非洲裔男演员面部特征，在干净中性暖灰摄影棚展示正面/侧面/背面服化道三视图（风衣、白蕾丝裙、3英寸罗马鞋与炭黑狮心会西装）及四联情绪特写（微笑敬奉咖啡、轻抚额头温柔劝体检、礼貌外交微笑、跪定波斯地毯呼吸平静）。

```text
Live-action film costume turnaround and expression contact sheet of the exact same two sophomore actors from <Picture 1>, shot on ARRI Alexa Mini LF with 50mm Cooke cinema prime lens against a clean neutral slate-gray studio backdrop. Left half shows full front, side profile, and back tailoring turnaround of 168cm Spanish-descent Isabella in camel trench coat, white lace skirt, and 3-inch Roman sandals beside 183cm African-heritage Babulu in sharp dark Lionheart suit with crimson lion badge; right half shows four emotional close-ups: poised secretarial smile serving espresso, gentle worried frown checking a feverish forehead, courteous diplomatic Lionheart greeting, and Babulu's fervent relieved exhale after kneeling on a Persian carpet. Authentic textile and skin pore detail, subtle 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 16:9
```

### C. 高光电影宽银幕分镜：安珀馆会议厅的记忆错位与咖啡余温（建议比例 `--ar 21:9`）

* **镜头设计**：《龙族Ⅳ》安珀馆记忆危机实拍宽银幕分镜。红枫木长桌旁暖黄壁灯摇曳，伊莎贝拉俯身关切地看着神色惊惶的后退主席、轻声劝他检查脑震荡，一旁巴布鲁神情既委屈又严肃地举起亮着冷白光的手机屏幕，上面显示着他与阿拉伯前会长交接猩红狮纹王旗的铁证合影，冷暖光影在长桌两侧激烈对撞。

```text
Live-action dark-fantasy psychological thriller film still, shot on ARRI Alexa 65 with anamorphic 2.39:1 cinema lens inside the grand wood-paneled Amber Hall conference room at dusk. Beside the long polished mahogany table, a poised 20yo Spanish-descent secretary Isabella in her camel trench and white lace dress leans forward with genuine gentle concern reaching toward an unseen off-camera chairman's forehead, a warm cup of sunset-amber coffee cooling beside an open brushed-aluminum briefcase holding twin silver pistols. Opposite her, dignified African-heritage Lionheart President Babulu in a dark tailored suit stands earnestly holding out a glowing smartphone screen displaying a formal handover photo beneath a crimson lion banner, his expression caught between wounded pride and genuine worry. Rich mahogany shadows colliding with cold smartphone screen glow, authentic fabric and glass reflections, subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render, no text, no watermark --ar 21:9
```

## 三、图片形象存放清单

生成定妆剧照与电影分镜后，请存放至本目录的 [images/](images/) 文件夹并按命名规范归档：

* `images/portrait-main.png` — 安珀馆伊莎贝拉与巴布鲁双人定妆剧照（16:9）
* `images/turnaround.png` — 双人身高比例与服化道三视图参考（16:9）
* `images/expression-sheet.png` — 四态核心情绪表情对照表（16:9）
* `images/storyboard-01.png` — 安珀馆记忆错位对峙宽银幕分镜（21:9）
