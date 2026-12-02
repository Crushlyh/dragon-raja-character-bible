# 《龙族》全系角色设定集与漫剧资产库（Dragon Raja Character Bible）

> 基于江南《龙族Ⅰ–Ⅳ + 前传》原著考据构建的**按角色模块化设定集 + 16:9 电影感漫剧生产管线**，公开仓库收录 **67 个独立角色目录**、**全系世界观与言灵大典**、**Pilot EP02 完整制片包**及 **Python 自动化管线脚本**（`source/` 原著文本仅本地只读留存并已通过 `.gitignore` 排除出 Git；音频与 `.blend` 由 Git LFS 托管；H3/Veo 视频成片与中间抽卡素材归档至本地 Obsidian 知识库）。

## 项目目录框架

```text
dragon-raja-character-bible/
├── README.md                              # 项目总览、架构说明与导航
├── .gitignore                             # Git 忽略规则（排除 source/、视频成片与抽卡素材）
├── .gitattributes                         # Git LFS 追踪规则（.blend 与音频资产）
├── source/                                # [仅本地 / 不入 Git] 原文归档与全本按部拆分目录
│   ├── README.md                          # 原文版本与编码说明
│   ├── dragon-raja-original.txt           # 早期《龙族Ⅰ》底本归档（只读）
│   ├── chapters/                          # 早期《龙族Ⅰ》清洗底本（支撑 EP02）
│   └── books/                             # [全本7册] 龙族Ⅰ-Ⅳ + 前传按部拆分（含龙一全12幕）
├── docs/                                  # 全局总纲、世界观大典与漫剧规划
│   ├── 01-character-bible-overview.md     # 全系人物总设定集与关系图谱（龙族Ⅰ–Ⅳ + 前传）
│   ├── 02-motion-comic-master-plan.md     # 16:9 电影感漫剧工业化制作总规划（4 单元 18 集）
│   ├── 03-worldbuilding-and-lore-bible.md # 《龙族》全系世界观、言灵表、爆血、神器与编年史大典
│   └── 04-book1-character-biographies.md  # 《龙族Ⅰ·火之晨曦》全人物小传总集（34 组，含全系埋线）
├── prompts/                               # 全局画风与汇总提示词库
│   ├── style-guide.md                     # 全局统一画风与色彩锚点规范
│   └── characters-prompts.json            # 全 67 个角色结构化提示词总表（适配 MJ / Flux / SD）
├── world/                                 # 跨集复用的场景卡、道具卡与 VFX 特效规范
│   ├── locations/                         # 复用场景锚点、建筑蓝图、Blender 白模与参考图目录
│   ├── props/                             # 关键道具锚点与参考图目录
│   └── vfx/                               # 特效与转场视觉规范
├── episodes/                              # 按集拆分的漫剧制片工作区
│   ├── README.md                          # 第一季 18 集分集状态总控表 & S2-S4 展望
│   ├── voice-casting.json                 # 角色配音音色与情感锚点基准表
│   └── ep02-angel-descent/                # 先导试播集 Pilot：EP02《天使降临》（40镜 / 294s / 53条配音）
├── pipelines/                             # 自动化清洗、拆书、分镜、配音与校验脚本
│   ├── clean_source.py                    # 早期《龙族Ⅰ》清洗切分
│   ├── split_omnibus.py                   # 《龙族Ⅰ–Ⅳ + 前传》全本7册无损拆分脚本
│   ├── build_shot_prompts.py              # 自动拼装单集分镜 Prompt 与审阅表
│   ├── build_audio_assets.py              # 校验对白并导出 timeline.srt / 配音台本 / TTS 清单
│   ├── generate_tts.py                    # 批量合成角色干声 WAV、后期滤波与真实时长校准
│   └── validate_episode.py                # 单集结构、引用、I2V 占比与就绪率校验
├── templates/                             # 新增角色标准模板
│   └── character-template/                # 可直接复制扩展新角色的脚手架
└── characters/                            # 按角色拆分的独立资产目录（共 67 个）
    ├── README.md                          # 全角色目录总索引表
    └── <character-slug>/                  # 单个角色目录结构
        ├── README.md                      # 角色概览卡片（阵营 / 色板 / 意象 / 快捷导航）
        ├── bio.md                         # 全维度人物档案与漫剧制片导演执行卡（9大模块）
        ├── visual.md                      # 视觉锚点、色板规范与全员统一 35mm 真人实拍提示词
        ├── prompts.json                   # 单角色实拍绘图、状态锁、SFX、版权脱敏与配音元数据 JSON
        └── images/                        # 角色图片形象资产目录（定妆立绘 / 三视图 / 分镜）
```

## 全本拆分与设定大典速览

* **全本分部原文（7 册）**：[source/books/README.md](source/books/README.md) — 覆盖《龙族Ⅰ·火之晨曦》至《龙族Ⅳ·奥丁之渊》及《前传·哀悼之翼》（已补齐此前缺失的《自由一日》与《第七幕·弟弟》）。
* **全系世界观设定大典**：[docs/03-worldbuilding-and-lore-bible.md](docs/03-worldbuilding-and-lore-bible.md) — 详考黑王/白王与圣骸、四大君主双生子、爆血三阶、言灵周期表、七宗罪/昆古尼尔等神器及 1900–2012 编年史。
* **全员设定总纲与关系图**：[docs/01-character-bible-overview.md](docs/01-character-bible-overview.md) ｜ **第一部全人物小传总集**：[docs/04-book1-character-biographies.md](docs/04-book1-character-biographies.md) ｜ **67 个角色目录总索引**：[characters/README.md](characters/README.md)

## 漫剧制作进度（16:9 电影感中视频）

* **总规划方案**：[docs/02-motion-comic-master-plan.md](docs/02-motion-comic-master-plan.md)（`16:9` 主画幅 + 高光 `21:9` 遮幅，`80% 2.5D + 20% I2V`，第一季共 4 单元 18 集，全底本已补齐）
* **分集总控与配音表**：[episodes/README.md](episodes/README.md) ｜ [episodes/voice-casting.json](episodes/voice-casting.json)
* **先导试播集（Pilot）**：[episodes/ep02-angel-descent/README.md](episodes/ep02-angel-descent/README.md) — **EP02《天使降临》**（40 镜 / 8 镜 I2V / 294 秒完整台本、分镜表、53 条已合成配音干声、[试听主轨](episodes/ep02-angel-descent/audio/ep02-voice-master.mp3) 与 `timeline.srt` 已就绪）
* **复用场景道具与管线**：[world/README.md](world/README.md) ｜ [pipelines/README.md](pipelines/README.md)

## 核心人物关系图谱（跨卷核心）

```mermaid
flowchart LR
    LMF["路明非（S级 / 主席）"]
    LMZ["路鸣泽（小魔鬼 / 零号）"]
    NN["陈墨瞳 / 诺诺"]
    KS["恺撒·加图索"]
    CZH["楚子航（超A）"]
    FGE["芬格尔（炎之龙斩者）"]
    AR["昂热校长"]
    MNK["梅涅克 & 路山彦"]
    XM["夏弥 / 耶梦加得 & 芬里厄"]
    ER["上杉绘梨衣"]
    YZS["源稚生（天照命）"]
    HSG["赫尔佐格（王将 / 橘政宗）"]
    ZR["零（雷娜塔）"]
    MY["酒德麻衣 & 苏恩曦"]
    OD["奥丁（昆古尼尔）"]

    LMZ -- "四次1/4生命契约" --> LMF
    LMZ -- "1991施洗赐名" --> ZR
    NN -- "领路人 / 生死相托" --> LMF
    KS <-->|"订婚恋人"| NN
    KS <-->|"宿命死敌 / 挚友"| CZH
    FGE <-->|"室友 / 炎之龙斩者"| LMF
    AR -- "1900初代狮心会" --> MNK
    XM <-->|"大地与山之王 / 悲恋"| CZH
    ER -- "只信赖的Sakura" --> LMF
    YZS <-->|"天照与月读双生皇血"| YZN["源稚女 / 风间琉璃"]
    HSG -- "黑天鹅港与二十年阴谋" --> ER
    MY -- "奉老板之命护航" --> LMF
    OD -- "抹除存在 / 硬接昆古尼尔" --> LMF
```

## 一梯队核心角色速览

完整 67 个角色目录索引请查阅 [characters/README.md](characters/README.md)。

| 角色 | 所属卷次 | 目录入口 | 视觉主色调 | 核心意象符号 |
| :--- | :--- | :--- | :--- | :--- |
| **路明非** | Ⅰ–Ⅳ / 前传 | [characters/lu-mingfei/](characters/lu-mingfei/README.md) | 灰蓝 / 墨绿 / 暗金 / 赤金 | 七宗罪、萨维尔街西装、生命刻度轮盘 |
| **陈墨瞳（诺诺）** | Ⅰ–Ⅳ | [characters/chen-motong-nono/](characters/chen-motong-nono/README.md) | 葡萄酒红 / 深紫 / 银白 | 10cm 玛丽珍高跟鞋、法拉利、四叶草耳坠 |
| **恺撒·加图索** | Ⅰ–Ⅳ | [characters/caesar-gattuso/](characters/caesar-gattuso/README.md) | 璨金 / 纯白 / 冰蓝 | 双银色沙漠之鹰、狄克推多、吸血镰 |
| **楚子航** | Ⅰ–Ⅳ | [characters/chu-zihang/](characters/chu-zihang/README.md) | 墨黑 / 熔金 / 炽白 | 永燃黄金瞳、村雨 / 蜘蛛切·童子切 |
| **路鸣泽（小魔鬼）** | Ⅰ–Ⅳ | [characters/lu-mingze-devil/](characters/lu-mingze-devil/README.md) | 漆黑 / 鎏金 / 夕阳血红 | 黑小西装、黑天鹅港零号、天谴空战 |
| **夏弥（耶梦加得）** | Ⅱ / 番外 | [characters/xia-mi/](characters/xia-mi/README.md) | 青碧 / 纯白 / 暗金 / 玄黑 | 31-15-201 空配电房、风王之瞳、死神巨镰 |
| **上杉绘梨衣** | Ⅲ | [characters/uesugi-erii/](characters/uesugi-erii/README.md) | 绯红 / 纯白 / 樱粉 / 暗褐 | 手写小本子、红白巫女服、橡皮小黄鸭、言灵·审判 |
| **源稚生** | Ⅲ | [characters/minamoto-chisei/](characters/minamoto-chisei/README.md) | 墨黑 / 鎏金 / 血红 | 浮世绘黑长风衣、蜘蛛切·童子切、王权 |
| **源稚女（风间琉璃）** | Ⅲ | [characters/minamoto-chime/](characters/minamoto-chime/README.md) | 雪白 / 曼珠沙华绯红 / 幽紫 | 白面花魁妆、彼岸花和服、樱红长刀、梦貘 |
| **诺顿 & 康斯坦丁** | Ⅰ | [norton-laotang](characters/norton-laotang/README.md) · [constantine](characters/constantine/README.md) | 焦黑 / 青铜绿 / 熔岩橙 | 青铜城、白帝城茶会、残破龙翼 |
| **奥丁** | Ⅱ / Ⅳ | [characters/odin/](characters/odin/README.md) | 白银 / 深宝蓝 / 熔岩橙 | 白银面具熔岩瞳、八足天马、神枪昆古尼尔 |
