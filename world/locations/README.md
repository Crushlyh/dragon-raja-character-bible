# 场景卡资产目录（Locations）

本目录管理跨集复用的关键场景视觉锚点、建筑平剖面设计蓝图、Blender 白模脚本与空镜参考图。生成分镜关键帧前，建议先基于各 JSON 文件中的 `prompt_anchor_en` 生成对应的 `reference_image` 放入 `images/` 目录以锁定构图与色调；需要精确空间调度或 3D 机位参考时，可查阅 `blueprints/` 文档并运行 `blender/` 白模脚本。

## 已收录场景集（结构化实拍锚点 JSON）

* [pilot-ep02-locations.json](pilot-ep02-locations.json) — **EP02《天使降临》核心 4 场景**：
  1. `cinema-restroom` — 老旧南方影院洗手间
  2. `cinema-hall` — 老旧影院小放映厅（天使之门舞台）
  3. `elevated-highway-night` — 南方小城夜色高架路
  4. `pharmacy-street-night` — 24 小时药店孤灯空街
* [book1-locations.json](book1-locations.json) — **《龙族Ⅰ·火之晨曦》全系核心 15 场景**（卡塞尔学院 / 三峡青铜城 / 仕兰中学）：
  1. `cassell-campus-overview` — 卡塞尔学院校园全景（维达红杉林与妖精海长桥）
  2. `cc1000-express-cabin` — CC1000 次特别快车车厢与进山铁路
  3. `cassell-valhalla` — 英灵殿（Valhalla）与奥丁广场
  4. `cassell-headmaster-office` — 校长办公室（书架鸟笼天井与落叶天窗）
  5. `cassell-library-hall` — 卡塞尔图书馆一层大堂与东翼巴洛克走廊
  6. `cassell-norma-mainframe` — 图书馆地下诺玛九道门与中央主机室
  7. `cassell-three-norns-ice-cellar` — “三女神”地下通道网、海洋基因库与“冰窖”诺顿低温舱
  8. `cassell-amber-hall` — 安珀馆（学生会舞会行宫别墅）
  9. `cassell-norton-hall` — 诺顿馆（“自由一日”胜者别墅）
  10. `cassell-dorm-room-303` — 学生宿舍 1 区 303（路明非与芬格尔双人间）
  11. `cassell-church-bell-tower` — 中世纪教堂与钟楼（忏悔室与白鸽群）
  12. `three-gorges-bronze-city` — 三峡水库与白帝城水下青铜城遗迹
  13. `shilan-high-school` — 仕兰中学（红砖教学楼、黑铁门与梧桐大道）
  14. `shilan-uncle-apartment` — 叔叔家老小区三居室与路明非深夜卧室
  15. `shilan-regent-hotel` — 丽晶酒店大堂、行政面试层与总统套房

## 建筑蓝图、场景描述与 Blender 白模资产

* [blueprints/README.md](blueprints/README.md) — **11 份场景设计蓝图与规格文档 + 12 张蓝图/UI 设计图**（含总平面与地下剖面、四大核心建筑平剖面、安珀馆/诺顿馆/1区303宿舍、教堂与钟楼、三峡水库与青铜城、仕兰中学与街景、诺玛系统/守夜人论坛界面及 9 份完整 CAD 生图英文提示词）。
* [blender/README.md](blender/README.md) — **4 份 Blender 3.6 / 4.x / 5.0+ 一体化建筑白模脚本**（`1 单位 = 1 米`，含 `Outliner` 顶盖/岩层一键剖切与预设电影机位）：
  * [cassell-valhalla.py](blender/cassell-valhalla.py)（英灵殿全建筑）
  * [cassell-headmaster-office.py](blender/cassell-headmaster-office.py)（校长办公室双模式白模）
  * [cassell-library-norma.py](blender/cassell-library-norma.py)（图书馆 + 巴洛克走廊 + 诺玛九道门主机层）
  * [cassell-three-norns-ice-cellar.py](blender/cassell-three-norns-ice-cellar.py)（“三女神”地下通道网 + “冰窖” + 湮没之井）
