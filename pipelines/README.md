# 漫剧自动化管线脚本说明（Pipelines）

本目录提供原文预处理、分镜提示词编排与单集制片包校验工具。所有脚本统一使用 `UTF-8` 编码读写。

## 脚本清单

| 脚本 | 用途 | 典型命令 |
| :--- | :--- | :--- |
| [clean_source.py](clean_source.py) | 只读清洗 [source/dragon-raja-original.txt](../source/dragon-raja-original.txt)，剔除广告水印并按幕切分至 `source/chapters/` | `python pipelines/clean_source.py` |
| [split_omnibus.py](split_omnibus.py) | 将《龙族Ⅰ–Ⅳ + 前传》全本无损切分为 `source/books/` 下 7 册及《龙族Ⅰ》12 幕 | `python pipelines/split_omnibus.py` |
| [build_shot_prompts.py](build_shot_prompts.py) | 合并画风规范、角色锚点、场景/道具锚点与分镜英文描述，输出 `compiled-prompts.json` 与 `storyboard.md` | `python pipelines/build_shot_prompts.py --episode ep02-angel-descent` |
| [build_audio_assets.py](build_audio_assets.py) | 校验对白时间码零重叠并输出 `timeline.srt`、配音台本 `voice-script.md` 与 `tts-batch-manifest.json` | `python pipelines/build_audio_assets.py --episode ep02-angel-descent` |
| [generate_tts.py](generate_tts.py) | 基于 `edge-tts` + `ffmpeg` 合成全角色干声 WAV、施加电话/AI/空间滤波、校准分镜真实时长并拼合试听主轨 MP3 | `python pipelines/generate_tts.py --episode ep02-angel-descent --calibrate` |
| [validate_episode.py](validate_episode.py) | 校验单集制片包文件完整度、角色/场景/道具 ID 有效性、I2V 占比（15%–25%）、时长范围及媒体就绪率 | `python pipelines/validate_episode.py --episode ep02-angel-descent` |

## 标准单集工作流

1. **编写剧本与分镜**：在 `episodes/<ep>/script.md` 与 `episodes/<ep>/storyboard.json` 中完成单集改编。
2. **编译提示词**：运行 `python pipelines/build_shot_prompts.py --episode <ep>` 生成可直接出图的提示词表与审阅表。
3. **编译与合成配音**：在 `episodes/<ep>/audio/dialogue-lines.json` 填写对白后，运行 `python pipelines/generate_tts.py --episode <ep> --calibrate` 生成全部角色 WAV 干声与试听主轨并按真实语音时长校准时间轴，随后再运行 `python pipelines/build_audio_assets.py --episode <ep>` 更新 `timeline.srt` 与 `voice-script.md`。
4. **运行结构校验**：运行 `python pipelines/validate_episode.py --episode <ep>` 确认 `EPISODE VALIDATION PASSED`。
5. **出图与制作**：补齐缺失的角色/场景参考底图后，生成 `frames/`、`clips/` 与 `audio/` 并合成最终成片至 `final/`。
