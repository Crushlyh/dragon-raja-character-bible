# 卡塞尔学院 Blender 一体化建筑白模脚本库

> 来源归档：整理自《卡塞尔学院场景描述与图纸》（[https://share.gemini.google/l8Fp2EqYJpzw](https://share.gemini.google/l8Fp2EqYJpzw)），严格对应 [blueprints/](../blueprints/README.md) 中的建筑平剖面蓝图，按 **1 单位 = 1 米**真实建筑尺度编写。

## 运行环境与通用规范

* **兼容版本**：Blender `3.6` / `4.x` / `5.0+`
* **构建方式**：全程采用底层 `bmesh` 与数据块 API 构建，避免 `bpy.ops` 上下文报错与渲染器名称差异。
* **使用步骤**：
  1. 在 Blender 顶部切换至 **脚本（Scripting）** 工作区。
  2. 打开对应 `.py` 文件（或点击 **新建（New）** 并粘贴源码）。
  3. 点击 **运行脚本（Run Script）**，脚本将自动生成对应建筑集合、基础材质、照明与多组预设机位。
  4. 在右上角 **大纲视图（Outliner）** 中点击顶盖/岩层剖切集合的“眼睛 + 相机”图标，即可一键切换 3D 剖面俯瞰或不同叙事模式；在机位集合点击相机图标激活后按 `F12` 即可渲染白模底图。

## 脚本清单与预设机位总览

| 脚本文件 | 对应建筑与蓝图文档 | 核心建模范围 | 剖切 / 模式控制集合 | 预设电影机位 |
| :--- | :--- | :--- | :--- | :--- |
| [cassell-valhalla.py](cassell-valhalla.py) | **英灵殿（Valhalla）与奥丁广场**<br>[cassell-valhalla.md](../blueprints/cassell-valhalla.md) | 奠基之井、奥丁广场、拜占庭主圣堂（8 扇拼花窗 + 二层环廊 + 奥丁八足战马巨像）、双跑楼梯间与外墙消防梯、地下冰窖垂井、深处秘党会议厅、波斯风内室 | `02_Roofs_and_Dome_Toggle`（屋顶穹顶剖切）<br>`01_Exterior_Site_Plaza`（隐藏可查地下双重竖井） | `CAM_01_Exterior_Plaza`<br>`CAM_02_Sanctuary_Hall`<br>`CAM_03_Council_Chamber`<br>`CAM_04_Persian_Chamber`<br>`CAM_05_Cutaway_Overview`（默认） |
| [cassell-headmaster-office.py](cassell-headmaster-office.py) | **校长办公室**<br>[cassell-headmaster-office.md](../blueprints/cassell-headmaster-office.md) | 外围树丛与“车库式”平庸外观、四壁 8.5m 通高书架与油画展壁、东南茶水与机密档案室、“鸟笼式”曲折木楼梯与高低错层平台、威尼斯古董办公桌、可切换教授全体会议长桌与半空全息屏、落叶磨砂玻璃天窗 | `02_Roof_Skylight_Leaves_Toggle`（屋顶天窗剖切）<br>`06_Plenary_Conference_Toggle`（隐藏=日常下午茶模式 / 开启=全体教授会议模式） | `CAM_01_Exterior_Garage`<br>`CAM_02_Entry_Reveal`<br>`CAM_03_Tea_Time_Desk`<br>`CAM_04_Birdcage_Upper`<br>`CAM_05_Cutaway_Overview`（默认） |
| [cassell-library-norma.py](cassell-library-norma.py) | **图书馆与诺玛九道门主机层**<br>[cassell-library-norma.md](../blueprints/cassell-library-norma.md) | 南向柱廊、10m 挑高西斯廷式大堂（大理石列柱、星空拼花玻璃顶、壁炉烟道、樱桃木书架与绿罩台灯）、北端雕花樱桃木门与地图/电梯厅、二层古籍区（《冰海残卷》）与控制室、东翼巴洛克走廊与冰窖深井、地下生物识别入口、九道 20cm 金属防护门红外高压甬道、八边形诺玛主服务器塔 | `01_Site_Ground_Toggle`<br>`02_Roofs_Skylight_Toggle`<br>`07A_Underground_Ceiling_Toggle` | `CAM_01_Main_Hall_Nave`<br>`CAM_02_Baroque_Corridor`<br>`CAM_03_Norma_NineDoors`<br>`CAM_04_Norma_Mainframe`<br>`CAM_05_Upper_AncientTexts`<br>`CAM_06_Full_Section_3DView`（默认） |
| [cassell-three-norns-ice-cellar.py](cassell-three-norns-ice-cellar.py) | **“三女神”地下通道网与“冰窖”**<br>[cassell-three-norns-ice-cellar.md](../blueprints/cassell-three-norns-ice-cellar.md) | U1 兀尔德区（瓦特阿尔海姆与九层装甲）、U2 贝露丹迪区（海洋动物基因库 + 横向玻璃电梯、末日方舟储备库、出山地下铁路、2m 循环水管）、U5 13 号单向通道、U6 诗蔻迪区（无菌更衣区、纯玻璃无金属诺顿低温舱与 12 道密封阀石英玻璃腔）、U7 深层微型核反应堆、U8 最底层“湮没之井”青铜藤树溶洞 | `01_Bedrock_Ceiling_Toggle`（岩层顶板一键剖切） | `CAM_01_GeneBank_GlassEl`<br>`CAM_02_Tunnel13_OneWay`<br>`CAM_03_Norton_CryoChamber`<br>`CAM_04_Subway_OutTunnel`<br>`CAM_05_Oblivion_Well_Cavern`<br>`CAM_06_Full_Subterranean_3D`（默认） |

> 备注：`cassell-three-norns-ice-cellar.py` 第 240 行已修正原分享页生成代码中 `Matrix.Diagonal((p1 - p0).length, ...)` 缺少外层元组括号的语法笔误，四个脚本均已通过 Python `ast.parse` 校验。
