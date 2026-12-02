# 场景资产设计蓝图与描述库（Blueprints）

> 来源归档：整理自共享设定文档《卡塞尔学院场景描述与图纸》（[https://share.gemini.google/l8Fp2EqYJpzw](https://share.gemini.google/l8Fp2EqYJpzw)），结合原著《龙族Ⅰ–Ⅳ + 前传》空间考据构建，涵盖卡塞尔学院地上/地下核心建筑、三峡水库与青铜城、仕兰中学及周边街区、系统与论坛界面设计。

## 一、资产索引总表

| 资产文档 | 覆盖范围与核心内容 | 蓝图 / 界面图像 | Blender 白模脚本 | 关联 `location_id` |
| :--- | :--- | :--- | :--- | :--- |
| [cassell-campus-overview.md](cassell-campus-overview.md) | 校园地理区位、维达树海、妖精海与长桥、CC1000 次特别快车及进山路线、校园总平面与地下剖面、未单出细图场馆盘点 | [cassell-campus-master-plan.png](images/cassell-campus-master-plan.png) | — | `cassell-campus-overview`<br>`cc1000-express-cabin` |
| [cassell-valhalla.md](cassell-valhalla.md) | 英灵殿（Valhalla）与奥丁广场：一层平面（A1–A8）、二层环廊、南北纵剖面、B 组 46 人布防反推与潜行轨迹 | [cassell-valhalla-blueprint.png](images/cassell-valhalla-blueprint.png) | [cassell-valhalla.py](../blender/cassell-valhalla.py) | `cassell-valhalla` |
| [cassell-headmaster-office.md](cassell-headmaster-office.md) | 校长办公室：一层平面（P1–P6）、二层“鸟笼”错层与落叶磨砂天窗、日常下午茶 / 全体教授会议双模式动线 | [cassell-headmaster-office-blueprint.png](images/cassell-headmaster-office-blueprint.png) | [cassell-headmaster-office.py](../blender/cassell-headmaster-office.py) | `cassell-headmaster-office` |
| [cassell-library-norma.md](cassell-library-norma.md) | 图书馆与诺玛安防中枢：西斯廷式大堂（L1–L6）、顶楼古籍区、巴洛克走廊、地下九道金属门与八边形主机室 | [cassell-library-norma-blueprint.png](images/cassell-library-norma-blueprint.png) | [cassell-library-norma.py](../blender/cassell-library-norma.py) | `cassell-library-hall`<br>`cassell-norma-mainframe` |
| [cassell-three-norns-ice-cellar.md](cassell-three-norns-ice-cellar.md) | “三女神”地下通道网与“冰窖”：U1–U8（兀尔德 / 贝露丹迪 / 海洋基因库 / 末日方舟与地铁 / 13 号通道 / 诗蔻迪与诺顿低温舱 / 核反应堆 / 湮没之井） | [cassell-three-norns-ice-cellar-blueprint.png](images/cassell-three-norns-ice-cellar-blueprint.png) | [cassell-three-norns-ice-cellar.py](../blender/cassell-three-norns-ice-cellar.py) | `cassell-three-norns-ice-cellar` |
| [cassell-amber-norton-dorms.md](cassell-amber-norton-dorms.md) | 安珀馆与诺顿馆、安珀馆一层舞会内部布局、学生宿舍区（1 区 / 3 号宿舍区）与路明非 / 芬格尔 1 区 303 双人宿舍详图 | [cassell-amber-norton-dorm-blueprint.png](images/cassell-amber-norton-dorm-blueprint.png)<br>[cassell-dormitory-room303-blueprint.png](images/cassell-dormitory-room303-blueprint.png) | — | `cassell-amber-hall`<br>`cassell-norton-hall`<br>`cassell-dorm-room-303` |
| [cassell-church-bell-tower.md](cassell-church-bell-tower.md) | 中世纪教堂主厅、雕花屏风忏悔室、高耸钟楼、鸽群与副校长驻留空间 | [cassell-church-bell-tower-blueprint.png](images/cassell-church-bell-tower-blueprint.png) | — | `cassell-church-bell-tower` |
| [three-gorges-baidi-bronze-city.md](three-gorges-baidi-bronze-city.md) | 三峡水库与白帝城水下遗迹：白帝山与赤甲山地形、水下裂缝、青铜城（圣堂之路 / 88 蛇脸人 / 白骨堆 / 青铜水车 / 齿轮崩塌）、摩尼亚赫号纵剖面 | [three-gorges-baidi-bronze-city-blueprint.png](images/three-gorges-baidi-bronze-city-blueprint.png) | — | `three-gorges-bronze-city` |
| [shilan-high-school-streetscape.md](shilan-high-school-streetscape.md) | 仕兰中学（黑铁门 / 红砖墙 / 梧桐大道 / 400 米操场 / 教学楼屋檐长廊 / 大红榜）与周边街景（叔叔家老小区 / 街角网吧 / 披萨店 / 丽晶酒店） | [shilan-high-school-streetscape-blueprint.png](images/shilan-high-school-streetscape-blueprint.png) | — | `shilan-high-school`<br>`shilan-uncle-apartment`<br>`shilan-regent-hotel` |
| [book1-scene-index.md](book1-scene-index.md) | 《龙族Ⅰ·火之晨曦》全卷主要场景梳理、关键剧情节点场景表与高频出场场景 | — | — | 跨场景索引 |
| [cassell-ui-systems.md](cassell-ui-systems.md) | 诺玛中央智能系统桌面控制台、内部守夜人论坛（守夜人讨论区）与诺玛 iOS 终端界面规范 | [norma-system-ui-design.png](images/norma-system-ui-design.png)<br>[watchman-forum-ui-design.png](images/watchman-forum-ui-design.png) | — | 道具 / UI 视觉参考 |

## 二、同步归档范围说明

1. **已完整入库**：
   * 全部 **11 份**建筑、路线与界面设计规格文档（含表格、尺度参数、原著动线核验与 9 份完整英文 CAD 蓝图生图提示词）。
   * 全部 **12 张**可见蓝图与 UI 设计图（[images/](images/)）。
   * 全部 **4 份** Blender 一体化建筑白模脚本（[../blender/](../blender/README.md)）。
   * 对应的 **15 个**实拍生图场景锚点（[../book1-locations.json](../book1-locations.json)）。
2. **未登录分享页中未开放下载的内容（已保留完整文字规格）**：
   * 共享链接未登录预览页中有 3 个小节仅渲染文字规格而未附带可见图片（`安珀馆内部设计图`、`CC1000次快车车厢平面与进山路线图`、`诺玛 iOS 系统界面设计图`），其完整文字描述与表格已分别并入 [cassell-amber-norton-dorms.md](cassell-amber-norton-dorms.md)、[cassell-campus-overview.md](cassell-campus-overview.md) 与 [cassell-ui-systems.md](cassell-ui-systems.md)。
   * 共享链接底部的 2 个 Canvas HTML 交互原型卡片（`night_watch_forum.html` 与 `norma_ios.html`）在未登录分享态 DOM 中不含源码，其完整功能规格说明已记录在 [cassell-ui-systems.md](cassell-ui-systems.md) 中。
