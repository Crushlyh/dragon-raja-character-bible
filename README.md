# 《龙族》角色设定集与视觉分镜资产库（Dragon Raja Character Bible）

> 基于《龙族Ⅰ·火之晨曦》核心篇章及附带番外构建的**按角色模块化拆分**的内容创作资产库，收录**小说原文归档**、**全员总纲**、**26 个独立角色目录（档案小传 / 视觉分镜提示词 / 结构化 JSON / 图片形象目录）**以及**统一画风规范与扩展模板**。

## 项目目录框架

```text
dragon-raja-character-bible/
├── README.md                              # 项目总览、架构说明与角色导航
├── .gitignore                             # Git 忽略规则（支持追踪角色与剧集资产）
├── source/                                # 原文归档与清洗分幕底本
│   ├── README.md                          # 原文版本、章节与编码说明
│   ├── dragon-raja-original.txt           # 《龙族》小说原文（只读归档）
│   └── chapters/                          # 清洗水印并按幕切分后的纯净底本（含缺幕占位）
├── docs/                                  # 全局世界观、总纲与漫剧制作规划
│   ├── 01-character-bible-overview.md     # 全书底层母题与全员总设定集（链接至各角色目录）
│   └── 02-motion-comic-master-plan.md     # 16:9 电影感漫剧工业化制作总规划（4 单元 18 集）
├── prompts/                               # 全局画风与汇总提示词库
│   ├── style-guide.md                     # 全局统一画风与色彩锚点规范
│   └── characters-prompts.json            # 全 26 个角色结构化提示词总表（适配 MJ / Flux / SD）
├── world/                                 # 跨集复用的场景卡、道具卡与 VFX 特效规范
│   ├── locations/                         # 复用场景锚点与参考图目录
│   ├── props/                             # 关键道具锚点与参考图目录
│   └── vfx/                               # 特效与转场视觉规范
├── episodes/                              # 按集拆分的漫剧制片工作区
│   ├── README.md                          # 第一季 18 集分集状态总控表
│   ├── voice-casting.json                 # 角色配音音色与情感锚点基准表
│   └── ep02-angel-descent/                # 先导试播集 Pilot：EP02《天使降临》（40镜 / 263s）
├── pipelines/                             # 自动化清洗、分镜编排与校验脚本
│   ├── clean_source.py                    # 原文清洗与按幕切分
│   ├── build_shot_prompts.py              # 自动拼装单集分镜 Prompt 与审阅表
│   └── validate_episode.py                # 单集结构、引用、I2V 占比与就绪率校验
├── templates/                             # 新增角色标准模板
│   └── character-template/                # 可直接复制扩展新角色的脚手架
└── characters/                            # 按角色拆分的独立资产目录（共 26 个）
    ├── README.md                          # 全角色目录总索引表
    └── <character-slug>/                  # 单个角色目录结构
        ├── README.md                      # 角色概览卡片（阵营 / 色板 / 意象 / 快捷导航）
        ├── bio.md                         # 基础档案、能力装备、性格对照剧本小传与配音锚点
        ├── visual.md                      # 视觉锚点、AI 立绘人设卡与高光电影分镜提示词
        ├── prompts.json                   # 单角色结构化 AI 绘图提示词
        └── images/                        # 角色图片形象资产目录（定妆立绘 / 三视图 / 分镜）
            ├── .gitkeep
            └── README.md                  # 该角色图片资产规划清单与命名规范
```

## 漫剧制作进度（16:9 电影感中视频）

* **总规划方案**：[docs/02-motion-comic-master-plan.md](docs/02-motion-comic-master-plan.md)（`16:9` 主画幅 + 高光 `21:9` 遮幅，`80% 2.5D + 20% I2V`，第一季共 4 单元 18 集）
* **分集总控与配音表**：[episodes/README.md](episodes/README.md) ｜ [episodes/voice-casting.json](episodes/voice-casting.json)
* **先导试播集（Pilot）**：[episodes/ep02-angel-descent/README.md](episodes/ep02-angel-descent/README.md) — **EP02《天使降临》**（40 镜 / 8 镜 I2V / 263 秒完整台本与分镜包已就绪，[查看完整分镜表](episodes/ep02-angel-descent/storyboard.md)）
* **复用场景道具与特效**：[world/README.md](world/README.md) ｜ [pipelines/README.md](pipelines/README.md)

## 核心人物关系图谱

```mermaid
flowchart LR
    LMF["路明非（S级新生）"]
    LMZ["小魔鬼路鸣泽"]
    NN["陈墨瞳 / 诺诺（A级）"]
    KS["恺撒·加图索（学生会主席）"]
    CZH["楚子航（狮心会会长）"]
    FGE["芬格尔（F级废柴师兄）"]
    AR["昂热校长"]
    LT["老唐 / 龙王诺顿"]
    KSD["康斯坦丁"]
    MY["酒德麻衣（神秘阵营）"]
    YJ["叶胜 & 酒德亚纪"]

    LMZ -- "生命契约 / 唤作哥哥" --> LMF
    NN -- "领路人 / 罩着小弟 / 生死相托" --> LMF
    LMF -- "隐秘爱慕 / 拼命守护" --> NN
    KS <-->|"恋人"| NN
    KS <-->|"宿命死敌 / 惺惺相惜"| CZH
    CZH -- "认可的对手 / 邀任下任会长" --> LMF
    FGE <-->|"室友 / 损友 / 远程大脑"| LMF
    AR -- "亲评S级 / 信任与期待" --> LMF
    LT <-->|"跨国网友 / 被迫亲手刃友"| LMF
    LT <-->|"双生子龙王兄弟"| KSD
    MY -- "双胞胎姐姐（外冷内痛）" --> YJ
    MY -- "奉命保护幸存" --> LMF
```

## 角色目录速览

完整 26 个角色目录索引请查阅 [characters/README.md](characters/README.md)。

| 梯队 | 角色 | 目录入口 | 视觉主色调 | 核心意象符号 |
| :--- | :--- | :--- | :--- | :--- |
| 一梯队 | **路明非** | [characters/lu-mingfei/](characters/lu-mingfei/README.md) | 灰蓝 / 墨绿 / 暗金 | 小红点笔记本、枯萎蒲公英、炼金短刀“贪婪” |
| 一梯队 | **陈墨瞳（诺诺）** | [characters/chen-motong-nono/](characters/chen-motong-nono/README.md) | 葡萄酒红 / 深紫 / 银白 | 10cm 玛丽珍高跟鞋、法拉利、四叶草耳坠 |
| 一梯队 | **恺撒·加图索** | [characters/caesar-gattuso/](characters/caesar-gattuso/README.md) | 璨金 / 纯白 / 冰蓝 | 双银色沙漠之鹰、黑猎刀“狄克推多”、红玫瑰 |
| 一梯队 | **楚子航** | [characters/chu-zihang/](characters/chu-zihang/README.md) | 墨黑 / 熔金 / 炽白 | 永不熄灭的黄金瞳、名刀“村雨” |
| 一梯队 | **小魔鬼路鸣泽** | [characters/lu-mingze-devil/](characters/lu-mingze-devil/README.md) | 漆黑 / 鎏金 / 夕阳血红 | 纯黑小西装、白方口皮鞋、黑海白帆 |
| 一梯队 | **芬格尔** | [characters/finger-von-frings/](characters/finger-von-frings/README.md) | 脏绿 / 灰褐 / 荧光蓝 | 蓬乱胡茬、美钞、发光显示器 |
| 一梯队 | **昂热校长** | [characters/hilbert-jean-anjou/](characters/hilbert-jean-anjou/README.md) | 鸦黑 / 银白 / 猩红 | 胸袋红玫瑰、黑伞、花纹钢折刀 |
| 一梯队 | **老唐 / 龙王诺顿** | [characters/norton-laotang/](characters/norton-laotang/README.md) | 焦黑 / 青铜绿 / 熔岩橙 | 青铜城齿轮、燃烧牌匾、青铜龙躯 |
| 一梯队 | **康斯坦丁** | [characters/constantine/](characters/constantine/README.md) | 炽白 / 灰烬黑 / 熔岩橙 | 白帝城白衣、白茶花、残破龙翼 |
| 二梯队 | **零** | [characters/zero/](characters/zero/README.md) | 霜白 / 冰青 / 血红 | 淡白金发髻、儿童号校服、流血手语 |
| 二梯队 | **酒德麻衣** | [characters/sakadoku-mai/](characters/sakadoku-mai/README.md) | 漆黑 / 绯红 / 银灰 | 两尺长鬓、银蝶发箍、格洛克双枪 |
| 二梯队 | **叶胜** | [characters/ye-sheng/](characters/ye-sheng/README.md) | 幽蓝 / 青铜绿 / 暖金 | 纳米潜水服、言灵·蛇、最后氧气瓶 |
| 二梯队 | **酒德亚纪** | [characters/sakadoku-aki/](characters/sakadoku-aki/README.md) | 幽蓝 / 青铜绿 / 暖金 | 纳米潜水服、锚定钢爪、黄铜罐 |
| 二梯队 | **曼斯教授** | [characters/mans-rundstedt/](characters/mans-rundstedt/README.md) | 深海蓝 / 烟褐 / 炽橙 | 雪茄、L115A3 狙击枪、红漆灰锡瓶 |
| 二梯队 | **古德里安教授** | [characters/guderian/](characters/guderian/README.md) | 铁灰 / 暗金 / 暖褐 | 一米九身形、蓬乱银发、谱系典籍 |
| 二梯队 | **曼施坦因教授** | [characters/manstein/](characters/manstein/README.md) | 铁灰 / 暗金 / 煤黑 | 光头、圆眼镜、烟斗 |
| 二梯队 | **冯·施耐德教授** | [characters/schneider/](characters/schneider/README.md) | 煤黑 / 铁灰 / 冰钢蓝 | 黑色呼吸面罩、输氧钢瓶小车 |
| 二梯队 | **EVA / 诺玛** | [characters/eva-norma/](characters/eva-norma/README.md) | 荧光蓝 / 幽黑 / 银白 | 白纱赤足虚影、荧光雪、小丑傀儡 |
| 三梯队 & 番外 | **苏茜 / Gates / 陈雯雯 / 苏晓樯 / 赵孟华 / 路明非亲属组 / 神秘阵营成员 / 夏弥** | [characters/README.md](characters/README.md) | — | 见全角色目录索引 |

## 使用方式

1. **原文溯源**：在 [source/dragon-raja-original.txt](source/dragon-raja-original.txt) 中查阅或检索原始小说段落（UTF-8 编码）。
2. **剧本与人物开发**：先看 [docs/01-character-bible-overview.md](docs/01-character-bible-overview.md) 把握底层母题，再进入对应 `characters/<slug>/bio.md` 获取完整基础档案、性格反差小传与台词提示。
3. **AI 绘图与图片资产归档**：
   * 先阅读 [prompts/style-guide.md](prompts/style-guide.md) 锁定统一画风；
   * 复制单角色目录中的 `visual.md` / `prompts.json`（或批量读取 [prompts/characters-prompts.json](prompts/characters-prompts.json)）生成立绘与宽银幕分镜；
   * 将生成的定妆照与分镜图按规范放入对应角色的 `characters/<slug>/images/` 目录。
4. **扩展新角色**：复制 [templates/character-template/](templates/character-template/) 至 `characters/<new-slug>/` 并同步登记到 `characters/README.md` 与 `prompts/characters-prompts.json`。
