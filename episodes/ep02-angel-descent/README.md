# EP02《天使降临》制片单（Pilot MVP）

> **对应原文**：[02-act02-mystic-academy.txt](../../source/chapters/02-act02-mystic-academy.txt)（`1.表白` + `2.天使降临`，原底本 `L868–L1235`）  
> **目标规格**：`16:9` 电影感中视频（高光镜头叠加 `21:9` 宽银幕遮幅）｜ **校准总时长**：`294 秒`（`4 分 54 秒`）｜ **总镜数**：`40 镜`（`32 镜 2.5D` + `8 镜 I2V`，I2V 占比 `20%`）

## 目录结构

```text
ep02-angel-descent/
├── README.md                 # 本制片单与生产检查表
├── script.md                 # 电影感漫剧改编台本（对白 / 旁白 / SFX / BGM）
├── storyboard.json           # 结构化 40 镜分镜总表（机器可读）
├── storyboard.md             # 自动编译的可视化分镜审阅表（由 build_shot_prompts.py 生成）
├── compiled-prompts.json     # 自动拼装的完整生图提示词清单（由 build_shot_prompts.py 生成）
├── frames/                   # 关键帧静图目录（S01.png ~ S40.png）
├── clips/                    # 动态化视频片段目录（S01.mp4 ~ S40.mp4）
├── audio/                    # 配音干声、BGM、SFX 与字幕资产
│   ├── dialogue-lines.json   # 结构化配音台词时间轴（53 条对白/OS/旁白 + 片尾字卡）
│   ├── voice-script.md       # 配音导演与 CV/TTS 专用录制台本
│   ├── tts-batch-manifest.json # 批量 TTS 队列清单
│   ├── sound-design-sheet.md # BGM 7 段切点与全片 SFX 混音工程表
│   ├── timeline.srt          # 标准剪辑中文字幕（可直接导入剪映 / PR / DaVinci）
│   ├── ep02-voice-master.mp3 # 整集 294 秒人声预览主轨（128kbps MP3，供剪辑试听对齐）
│   └── lines/                # 已生成 53 条 24kHz 角色干声 .wav（含电话/AI/空间滤波）
└── final/                    # 成片导出与剪辑工程说明
```

## 8 个高光 I2V 镜次分配（20%）

| 镜号 | 场次 | 时长 | 画幅 | 高光动作内容 |
| :--- | :--- | :--- | :--- | :--- |
| `S11` | 第二场 | 6s | 16:9 | 黑暗中放映机冷光骤然打花路明非的脸 |
| `S14` | 第二场 | 7s | 16:9 | 苏晓樯捂脸痛哭冲出放映厅，众人围拢主角 |
| `S18` | 第三场 | 7s | 21:9 | **影院双开门洞开，天使之门金色体积光倾泻而入** |
| `S19` | 第三场 | 7s | 21:9 | **诺诺红发紫裙逆光踏入，刀锋般扫视全场喊出“李嘉图”** |
| `S26` | 第三场 | 7s | 21:9 | **火焰红法拉利 599 GTB 轰鸣溅水冲出雨夜影院** |
| `S27` | 第三场 | 8s | 21:9 | **高架桥霓虹车灯光流飞驰，窗玻璃映出路明非做梦般的侧脸** |
| `S37` | 第四场 | 8s | 21:9 | **诺玛声纹验证触发全球蓝色数据洪流无声重构身份** |
| `S39` | 尾声 | 7s | 21:9 | **黑色直升机如巨鸟低空掠过南方小城夜空** |

## 参考资产清单

* **角色（7 名核心人物）**：[路明非](../../characters/lu-mingfei/README.md)、[陈墨瞳（诺诺）](../../characters/chen-motong-nono/README.md)、[陈雯雯](../../characters/chen-wenwen/README.md)、[赵孟华](../../characters/zhao-menghua/README.md)、[苏晓樯](../../characters/su-xiaoqiang/README.md)、[古德里安教授](../../characters/guderian/README.md)、[诺玛（EVA）](../../characters/eva-norma/README.md)
* **场景（4 个）**：[world/locations/pilot-ep02-locations.json](../../world/locations/pilot-ep02-locations.json)
* **道具（5 件）**：[world/props/pilot-ep02-props.json](../../world/props/pilot-ep02-props.json)
* **特效与声音工程**：[ep02-vfx-guide.md](../../world/vfx/ep02-vfx-guide.md) ｜ [voice-casting.json](../voice-casting.json) ｜ [配音台本](audio/voice-script.md) ｜ [音轨工程表](audio/sound-design-sheet.md) ｜ [初始字幕](audio/timeline.srt)

## 制片检查表（Production Checklist）

- [x] 原文第二幕清洗切分完成（`source/chapters/02-act02-mystic-academy.txt`）
- [x] EP02 电影感漫剧台本定稿（`script.md`）
- [x] 40 镜结构化分镜表与英文提示词编排校验通过
- [x] EP02 配音台词表、BGM/SFX 音轨表与初始字幕 `timeline.srt` 已就绪（53 条对白 / 54 条字幕）
- [x] EP02 53 条角色配音干声、后期滤波、整集试听轨（`ep02-voice-master.mp3`）及真实时长校准完成（`294s`）
- [ ] Phase 2：补齐 7 名角色 `portrait-main.png` 与 4 场景 5 道具参考底图
- [ ] Phase 3：生成 `frames/S01.png`–`S40.png` 与 `clips/S01.mp4`–`S40.mp4`
- [ ] Phase 3：合成配音主轨、三段式 BGM、SFX 与中文字幕并导出 `final/`
