# 《龙族Ⅰ》AI 漫剧工业化制作总规划（Master Plan）

> **定位**：16:9 电影感中视频 AI 漫剧（3–5 分钟/集），依托本仓库全 **61 个角色目录**（统一 35mm 真人电影实拍美学 + 全员制片导演执行卡 + 全员 `voice-casting.json` 配音基准），实现“稳角色脸、控生成成本、保情绪反转”的工业化剧集生产。

---

## 一、已确认产品规格与技术路线

| 维度 | 确定标准 | 执行细节 |
| :--- | :--- | :--- |
| **目标画幅** | **16:9 横屏电影感中视频** | 常规镜头 `16:9`；高燃或情感爆发镜头叠加 `21:9` 宽银幕电影遮幅 |
| **单集时长与密度** | **3–5 分钟 / 集（35–55 镜）** | 节奏兼顾路明非的日常吐槽幽默与瞬间转入冷寂悲剧的反差痛感 |
| **先导试播集（Pilot）** | **EP02《天使降临》** | 取材原文第二幕 `1.表白` + `2.天使降临`（`40` 镜，约 `4 分 22 秒`） |
| **动态化比例** | **80% 2.5D 动态漫 + 20% 高光 I2V** | 每集严格控制在 **7–9 镜 I2V 图生视频**，集中用于破门、飙车、言灵与终战爆发 |
| **统一视觉风格** | **真人影视级电影实拍质感 × 暗黑都市奇幻** | 严格遵循 [prompts/style-guide.md](../prompts/style-guide.md) 的 35mm 真人电影摄影规范与三段式场景色板 |
| **原文策略** | **全本七册官方归档 + 分幕底本** | `source/books/` 已补齐《龙族Ⅰ–Ⅳ + 前传》全本（包括此前缺失的《龙族Ⅰ》自由一日与第七幕《弟弟》）；`source/dragon-raja-original.txt` 与 `source/chapters/` 继续只读保留以稳定支撑 EP02 |

---

## 二、第一季分集总纲（18 集 / 4 单元）

| 单元（Arc） | 集数 | 对应分幕底本 | 核心剧情与高光情绪钩子 | 状态 / 依赖 |
| :--- | :--- | :--- | :--- | :--- |
| **Arc 1：破界篇** | **EP01** | [00 序章](../source/chapters/00-prologue-baidi-city.txt) + [01 第一幕](../source/chapters/01-act01-cassell-gate.txt) | 白帝城孤童楔子 + 路明非衰仔日常、丽晶面试与卡塞尔来信 | 底本就绪 |
| **Arc 1：破界篇** | **EP02（Pilot）** | [02 第二幕（1–2节）](../source/chapters/02-act02-mystic-academy.txt) | 电影院表白羞辱（小写 `i`）→ **诺诺红发紫裙法拉利“天使降临”** → 诺玛声纹接入 | **脚本、分镜、配音表与 SRT 已就绪**（[查看制片包](../episodes/ep02-angel-descent/README.md)） |
| **Arc 1：破界篇** | **EP03** | [02 第二幕（3节）](../source/chapters/02-act02-mystic-academy.txt) | 芝加哥 CC1000 次列车启程，楚子航初登场与学院神秘氛围 | 底本就绪 |
| **Arc 1：破界篇** | **EP04** | [02 第二幕（4节）](../source/chapters/02-act02-mystic-academy.txt) | 列车黑夜对话，“屠龙”二字响起，黑暗中末世黄金瞳缓缓张开 | 底本就绪 |
| **Arc 2：学院与夜袭篇** | **EP05** | [正版第二幕](../source/books/01-dragon-raja-1/chapters/02-act02-golden-eyes.txt) + [第三幕](../source/books/01-dragon-raja-1/chapters/03-act03-the-dictator.txt) | **自由一日**混战（诺诺暗箭/苏茜狙击/路明非两枪终结恺撒与楚子航）与诺顿馆之夜 | **正版原文已补齐（底本就绪）** |
| **Arc 2：学院与夜袭篇** | **EP06** | [04 第四幕](../source/chapters/04-act04-3e-and-intruders.txt) | 3E 考试危机，**小魔鬼路鸣泽首次现身签约**（四次愿望 / 75% 生命） | 底本就绪 |
| **Arc 2：学院与夜袭篇** | **EP07** | [04 第四幕](../source/chapters/04-act04-3e-and-intruders.txt) | 神秘三人组夜袭卡塞尔，小教堂**楚子航 vs 三无少女双君焰对轰** | 底本就绪 |
| **Arc 2：学院与夜袭篇** | **EP08** | [04 第四幕](../source/chapters/04-act04-3e-and-intruders.txt) | 漆黑奥丁厅**酒德麻衣刃旋岚枪抵恺撒额心**，白玫瑰暗线埋下 | 底本就绪 |
| **Arc 3：夔门悲歌篇** | **EP09** | [05 第五幕](../source/chapters/05-act05-three-gorges-bronze-city.txt) | 摩尼亚赫号启航三峡，叶胜 & 亚纪深潜触发青铜城“言灵·蛇” | 底本就绪 |
| **Arc 3：夔门悲歌篇** | **EP10** | [05 第五幕](../source/chapters/05-act05-three-gorges-bronze-city.txt) | 青铜地宫坍塌，**叶胜 & 酒德亚纪“最后的唇语”告白与牺牲** | 底本就绪 |
| **Arc 3：夔门悲歌篇** | **EP11** | [06 第六幕](../source/chapters/06-act06-reversal-and-banquet.txt) | **曼斯船长言灵·无尘之地硬撼龙侍**，直撞三峡船闸殉道，昂热撑伞抱婴 | 底本就绪 |
| **Arc 3：夔门悲歌篇** | **EP12** | [06 第六幕](../source/chapters/06-act06-reversal-and-banquet.txt) | 暴风雨后的社交晚宴与地下四十米 **EVA 莹蓝之泪** | 底本就绪 |
| **Arc 4：兄弟与弑龙篇** | **EP13** | [正版第七幕](../source/books/01-dragon-raja-1/chapters/07-act07-little-brother.txt) + [第八幕](../source/books/01-dragon-raja-1/chapters/08-act08-big-brother.txt) | 13 号老唐潜入三女神地下迷宫，触动 1912 铜门与七号水生态池、“哥哥”呼唤 | **正版原文已补齐（底本就绪）** |
| **Arc 4：兄弟与弑龙篇** | **EP14** | [08 第八幕](../source/chapters/08-act08-brothers-constantine.txt) | 康斯坦丁孵化攻陷学院，**残破双翼替哥哥挡下漫天弹雨** | 底本就绪 |
| **Arc 4：兄弟与弑龙篇** | **EP15** | [09 第九幕](../source/chapters/09-act09-three-gorges-final-battle.txt) | 诺顿彻底觉醒融合参孙，卡塞尔重返三峡，路明非与诺诺共潜青铜城 | 底本就绪 |
| **Arc 4：兄弟与弑龙篇** | **EP16** | [09 第九幕](../source/chapters/09-act09-three-gorges-final-battle.txt) | **芬格尔午夜黑客救场** + **恺撒蒙眼盲射** + **零重伤流血比手语** | 底本就绪 |
| **Arc 4：兄弟与弑龙篇** | **EP17** | [09 第九幕](../source/chapters/09-act09-three-gorges-final-battle.txt) | 诺诺濒死让出潜水服 → 路明非水底二次签约，**拔出“贪婪”孤身弑友** | 底本就绪 |
| **Arc 4：兄弟与弑龙篇** | **EP18** | [10 第十幕](../source/chapters/10-act10-aftermath.txt) + [11 尾声](../source/chapters/11-epilogue-and-diary.txt) + [12 番外](../source/chapters/12-extra-matchmaking.txt) | 尾声真相（乔薇尼家书、路鸣泽信件）+ **彩蛋番外：夏弥登场伏笔** | 底本就绪 |

---

## 三、端到端制作管线与控制规范

```mermaid
flowchart LR
    A["1. 底本清洗与按幕切分<br/>pipelines/clean_source.py"] --> B["2. 视觉圣经锁定<br/>characters/*/images + world/"]
    B --> C["3. 单集改编台本与分镜<br/>script.md + storyboard.json"]
    C --> D["4. 分镜 Prompt 自动编排<br/>pipelines/build_shot_prompts.py"]
    D --> E["5. 关键帧出图 + 80/20 动态化<br/>frames/ → clips/"]
    C --> F["6. 声线锁定配音与配乐<br/>voice-casting.json → audio/"]
    E --> G["7. 剪辑合成与成片校验<br/>validate_episode.py → final/"]
    F --> G
```

### 三大质量铁律
1. **先锁参考图，再批产分镜**：每个出场角色必须先完成 `characters/<slug>/images/portrait-main.png`（2:3 定妆立绘）、`turnaround.png`（16:9 三视图）与核心情绪表情表；`world/locations/images/` 与 `world/props/images/` 锁定高频场景道具底图。
2. **情绪反转优先于特效堆砌**：《龙族》的核心张力是“市井自嘲吐槽”瞬间落入“冰冷孤独或惊艳救赎”。改编台本时保留路明非内心独白节奏，高光动作/环境震撼则集中在每集 20% 的 `I2V` 镜次中爆发。
3. **版权合规改造原则**：对于原作中提及的知名影视片段（如 EP02 影院放映的《WALL-E》突破音障片段），画面制作采用**原创风格化致敬动画**（两只小机器人携星光冲破云层），配乐采用近似情绪的原创氛围弦乐，规避第三方版权素材风险。

---

## 四、声音设计与角色基准规范

* **主配音表**：详见 [episodes/voice-casting.json](../episodes/voice-casting.json) 与各角色 `characters/<slug>/bio.md` 第五节。
* **三大配乐母题（建议每集固定沿用）**：
  1. **日常丧气谐趣组**：轻快慵懒木吉他 + 偶尔断音滑稽弦乐（用于路明非自嘲、亲戚/教室场景）。
  2. **孤独与心碎组**：极简独奏钢琴 + 低频大提琴长音留白（用于小写 `i`、马路牙子夜谈、跳格子孤单背影）。
  3. **龙族史诗宿命组**：宏大交响弦乐 + 铜管低鸣 + 电子脉冲（用于天使之门破光、法拉利冲出高架、诺玛全球数据接管、尾声黄金瞳）。

---

## 五、五阶段实施里程碑

| 阶段 | 核心目标 | 关键验收标准 |
| :--- | :--- | :--- |
| **Phase 1：工程底座与 Pilot 设计** | 完成底本清洗、世界资产卡、管线脚本与 **EP02 完整制片包** | `clean_source.py`、`build_shot_prompts.py`、`validate_episode.py` 全部跑通 |
| **Phase 2：Pilot 角色与场景定妆** | 生成 EP02 核心 7 角色定妆图 + 4 场景 + 5 道具参考底图 | `validate_episode.py` 显示 EP02 角色参考图 100% 就绪 |
| **Phase 3：EP02 出图出片（MVP）** | 生成 `S01–S40` 静图、32 镜 2.5D + 8 镜 I2V、配音剪辑成片 | `episodes/ep02-angel-descent/final/` 产出 16:9 试播集成品 |
| **Phase 4：Pilot 复盘与 SOP 固化** | 校准节奏、声画同步与提示词稳定度 | 固化复用参数至 [style-guide.md](../prompts/style-guide.md) |
| **Phase 5：Arc 1–4 滚动量产** | 补齐第三/七幕原文后按单元推进 EP01、EP03–EP18 | 完成第一季全 18 集制作 |
