# 全局视觉资产库（World Assets）

本目录沉淀《龙族Ⅰ》漫剧跨集复用的**场景卡（Locations）**、**道具卡（Props）**与**言灵特效规范（VFX）**，确保不同集数、不同镜次之间的环境色调、建筑结构与标志性道具高度一致。

## 目录结构

```text
world/
├── README.md                              # 全局资产规范说明
├── locations/
│   ├── README.md                          # 场景卡说明与命名规范
│   ├── pilot-ep02-locations.json          # EP02 核心场景结构化锚点
│   ├── book1-locations.json               # 《龙族Ⅰ》全系核心 15 场景结构化锚点
│   ├── blueprints/                        # 建筑平剖面蓝图文档、CAD 提示词与设计图（11 文档 + 12 图）
│   ├── blender/                           # Blender 一体化建筑白模脚本（4 份）
│   └── images/.gitkeep                    # 场景参考空镜存放目录
├── props/
│   ├── README.md                          # 道具卡说明与命名规范
│   ├── pilot-ep02-props.json              # EP02 核心道具结构化锚点
│   └── images/.gitkeep                    # 道具参考图存放目录
└── vfx/
    └── ep02-vfx-guide.md                  # EP02 光影特效与转场视觉规范
```

## 命名规范

* 所有场景与道具 `id` 一律采用 **小写 `kebab-case`**（如 `cinema-hall`、`ferrari-599-gtb`），与 `episodes/*/storyboard.json` 中的 `location_id` 和 `prop_ids` 严格对应，供 `pipelines/build_shot_prompts.py` 自动读取并拼装英文 Prompt。
