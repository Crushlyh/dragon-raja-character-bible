# 本机运行手册（Windows / DSH 环境）

## 目录位置

- 规范安装位置（DSH 与 AGENTS 约定共用，已注册可用）：
  `C:\Users\Administrator\.agents\skills\character-portrait`
- DSH 也会读 `C:\Users\Administrator\.dsh\skills\`（user-dsh）与项目根下 `.dsh/skills`、`.agents/skills`（project 级，优先级高于 user 级）。
- 换项目/换机器：整个目录拷过去即可，脚本无第三方依赖（只要 Pillow + numpy）。

## Python

```
python  -> 3.11.9（系统），已装 numpy、Pillow
```

没有 cv2、scipy、torch。所以 `portrait.py` 只用 Pillow + numpy 实现，脸部定位用启发式框（`--box` 可手写）。

## 可用命令

```bash
cd "C:/Users/Administrator/.agents/skills/character-portrait"
python scripts/portrait.py metrics 图.png                 # 脸部像素 + 锐度比
python scripts/portrait.py crop    图.png --out face.png  # 裁脸 + 放大到 1024
python scripts/portrait.py composite 图.png face_修完.png --out final.png
python scripts/portrait.py qc      图.png                 # 交付验收，不达标 exit 1
python scripts/portrait.py upscale 图.png --out big.png   # 无重绘能力时的兜底
python scripts/build_prompt.py assets/character.example.json --role master
```

实测输出示例（一张 915×515 的界面截图，启发式框）：
```
脸部短边: 175 px   占画面高: 46.0%
锐度: face=1674.59  global=700.52  ratio=2.391
判定: fail -> 脸部像素不足，必须改构图或走二次修脸
```

## 本机图像生成能力现状

| 通道 | 状态 |
|---|---|
| Antigravity 桌面端（已登录） | 可用，但**没有暴露给 DSH 的调用接口** |
| `agy` CLI（C:\Users\Administrator\AppData\Local\agy\bin\agy.exe） | **需单独 OAuth 登录**；桌面端登录态不共享。实测直接跑会停在 `Authentication required` 并 60 秒超时 |
| agy-link 配置里的 `imageModel: gemini-4-neon` | 已配置（`~/.dsh/agy-link/runtime-overrides.json`），走 Antigravity 侧 |
| ComfyUI | **未安装**（127.0.0.1:8188 无响应） |
| ImageMagick / ffmpeg / realesrgan | 都没有（注意 `convert.exe` 是 Windows 磁盘转换工具，不是 ImageMagick） |

结论：本机目前能**画图**的只有 Antigravity 界面里那条路。所以当前最省事的工作流是：

1. 在 Antigravity 里按 `references/face-anatomy.md` 的提示词出图
2. 用 `portrait.py metrics` 量一下脸有多少像素
3. 不够就 `crop` 出脸图，回到 Antigravity 用 §B 的"只修脸"指令重绘
4. `composite` 贴回，`qc` 验收

想彻底自动化（脚本直接出图），两条路：
- 登录 `agy` CLI 一次（`agy` 直接跑，会打印授权 URL），之后就能用 `--print` 驱动它出图；
- 或装 ComfyUI，走 FaceDetailer（见 `pipelines.md` 的 A 方案，效果最好）。

## 常见坑

- `portrait.py metrics` 的启发式框只适用于**胸像/半身**构图；全身图请写 `--box x,y,w,h`。
- 裁脸后送重绘，**必须**保持输入输出比例一致，否则 `composite` 会拉伸。
- 修脸 denoise 超过 0.55 会变成另一个人；低于 0.35 等于没修。
- 输出别用 JPEG 质量 80，细节会在压缩里死掉。
