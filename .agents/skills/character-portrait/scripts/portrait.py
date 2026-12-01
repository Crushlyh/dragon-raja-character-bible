#!/usr/bin/env python3
"""portrait.py - 人物图脸部细节工具（只依赖 Pillow + numpy）

子命令:
  metrics    量化脸部像素预算与锐度（判断"脸够不够大、够不够锐"）
  crop       裁出脸部区域并放大到目标尺寸（送去二次修脸）
  composite  把修好的脸羽化贴回原图
  upscale    整体放大 + 锐化（没有重绘能力时的兜底）
  qc         交付前验收（像素 + 锐度，不达标返回码 1）

示例:
  python portrait.py metrics out.png
  python portrait.py crop out.png --out face.png --pad 0.25 --target 1024
  python portrait.py composite out.png face_edited.png --out final.png
  python portrait.py qc final.png --json

脸部框优先用 --box x,y,w,h；不写则用"胸像中上区"启发式估算（仅适用于胸像/半身构图）。
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

DEFAULT_MIN_FACE = 384      # 脸部短边可用门槛(px)
DEFAULT_MIN_RATIO = 1.0     # face_lapvar / global_lapvar


def load(path):
    img = Image.open(path)
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    return img


def gray_arr(img):
    return np.asarray(img.convert("L"), dtype=np.float64)


def lapvar(gray):
    """5 点拉普拉斯响应的方差 = 局部锐度（越高越锐）"""
    if gray.shape[0] < 3 or gray.shape[1] < 3:
        return 0.0
    g = gray
    out = (g[:-2, 1:-1] + g[1:-1, :-2] - 4.0 * g[1:-1, 1:-1] + g[1:-1, 2:] + g[2:, 1:-1])
    return float(out.var())


def clamp_box(box, w, h):
    x, y, bw, bh = [int(round(v)) for v in box]
    x = max(0, min(x, w - 2))
    y = max(0, min(y, h - 2))
    bw = max(2, min(bw, w - x))
    bh = max(2, min(bh, h - y))
    return [x, y, bw, bh]


def heuristic_box(w, h):
    """胸像/半身启发式：短边 0.34 宽、0.46 高的中上区域"""
    s = min(w, h)
    bw = int(round(0.34 * s))
    bh = int(round(0.46 * s))
    x = (w - bw) // 2
    y = int(round(0.05 * h))
    return clamp_box([x, y, bw, bh], w, h)


def parse_box(text, w, h):
    if not text or text.strip().lower() in ("auto", "heuristic"):
        return heuristic_box(w, h), "heuristic"
    parts = [p for p in text.replace(";", ",").split(",") if p.strip() != ""]
    if len(parts) != 4:
        raise SystemExit("--box 需要 4 个整数: x,y,w,h（或 auto）")
    return clamp_box([float(p) for p in parts], w, h), "explicit"


def expand(box, pad, w, h):
    x, y, bw, bh = box
    dx, dy = int(round(bw * pad)), int(round(bh * pad))
    return clamp_box([x - dx, y - dy, bw + 2 * dx, bh + 2 * dy], w, h)


def metrics_data(path, box_text=None):
    img = load(path)
    w, h = img.size
    box, src = parse_box(box_text, w, h)
    face = img.crop((box[0], box[1], box[0] + box[2], box[1] + box[3]))
    g_all = lapvar(gray_arr(img))
    g_face = lapvar(gray_arr(face))
    ratio = (g_face / g_all) if g_all > 1e-9 else 0.0
    short = min(box[2], box[3])
    if short >= 512:
        verdict = "print"
    elif short >= DEFAULT_MIN_FACE:
        verdict = "ok"
    elif short >= 256:
        verdict = "marginal"
    else:
        verdict = "fail"
    advice = {
        "print": "脸部像素充足，直接可用",
        "ok": "可用；若仍嫌不够锐，跑 crop 做一次低强度修脸",
        "marginal": "偏小：改成胸像构图，或对脸部做 2x 裁切重绘",
        "fail": "脸部像素不足，必须改构图或走二次修脸（SKILL.md §5）",
    }[verdict]
    return {
        "path": os.path.abspath(path),
        "width": w,
        "height": h,
        "face_box": box,
        "box_source": src,
        "face_short_px": short,
        "face_height_frac": round(box[3] / h, 3),
        "face_lapvar": round(g_face, 2),
        "global_lapvar": round(g_all, 2),
        "sharpness_ratio": round(ratio, 3),
        "verdict": verdict,
        "advice": advice,
    }


def cmd_metrics(args):
    d = metrics_data(args.image, args.box)
    if args.json:
        print(json.dumps(d, ensure_ascii=False, indent=2))
    else:
        print(f"图: {d['width']}x{d['height']}")
        print(f"脸框: {d['face_box']}  (来源: {d['box_source']})")
        print(f"脸部短边: {d['face_short_px']} px   占画面高: {d['face_height_frac']:.1%}")
        print(f"锐度: face={d['face_lapvar']}  global={d['global_lapvar']}  ratio={d['sharpness_ratio']}")
        print(f"判定: {d['verdict']}  ->  {d['advice']}")
    return 0


def cmd_crop(args):
    img = load(args.image)
    w, h = img.size
    base, src = parse_box(args.box, w, h)
    box = expand(base, args.pad, w, h)
    face = img.crop((box[0], box[1], box[0] + box[2], box[1] + box[3]))
    fw, fh = face.size
    scale = args.target / float(min(fw, fh))
    tw, th = max(1, int(round(fw * scale))), max(1, int(round(fh * scale)))
    out = face.resize((tw, th), Image.LANCZOS)
    if args.sharpen > 0:
        out = out.filter(ImageFilter.UnsharpMask(radius=2, percent=int(args.sharpen), threshold=3))
    out.save(args.out)
    side = {
        "source": os.path.abspath(args.image),
        "image_size": [w, h],
        "face_box_base": base,
        "face_box_padded": box,
        "box_source": src,
        "pad": args.pad,
        "crop_size": [fw, fh],
        "out_size": [tw, th],
        "target_short": args.target,
    }
    with open(os.path.splitext(args.out)[0] + ".box.json", "w", encoding="utf-8") as f:
        json.dump(side, f, ensure_ascii=False, indent=2)
    print(f"裁出 {fw}x{fh} -> 放大 {tw}x{th}  ->  {args.out}")
    print(f"框信息写入 {os.path.splitext(args.out)[0]}.box.json（composite 会自动读取）")
    print("下一步: 把这张图交给图像模型做低强度重绘（denoise 0.35-0.55），见 references/pipelines.md")
    return 0


def cmd_composite(args):
    base = load(args.base)
    edited = load(args.face)
    w, h = base.size
    box = None
    if args.box:
        box, _ = parse_box(args.box, w, h)
    else:
        side_path = os.path.splitext(args.face)[0] + ".box.json"
        if not os.path.exists(side_path):
            raise SystemExit("找不到框信息：请用 --box x,y,w,h，或用 crop 生成配套的 .box.json")
        with open(side_path, encoding="utf-8") as f:
            box = [int(v) for v in json.load(f)["face_box_padded"]]
    x, y, bw, bh = box
    patch = edited.resize((bw, bh), Image.LANCZOS)
    if args.sharpen > 0:
        patch = patch.filter(ImageFilter.UnsharpMask(radius=1.2, percent=int(args.sharpen), threshold=2))
    feather = max(1, int(round(min(bw, bh) * args.feather)))
    feather = min(feather, max(1, min(bw, bh) // 3))
    mask = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(mask).rectangle(
        [feather, feather, bw - feather, bh - feather], fill=255
    )
    mask = mask.filter(ImageFilter.GaussianBlur(feather))
    region = base.crop((x, y, x + bw, y + bh))
    merged = Image.composite(patch, region, mask)
    base.paste(merged, (x, y))
    base.save(args.out)
    print(f"已合成 -> {args.out}  (框 {box}, 羽化 {feather}px)")
    if args.overlay:
        base.paste(patch, (x, y), mask)
        base.save(args.overlay)
        print(f"(另存无底图对照 -> {args.overlay})")
    return 0


def cmd_upscale(args):
    img = load(args.image)
    w, h = img.size
    out = img.resize((int(w * args.factor), int(h * args.factor)), Image.LANCZOS)
    if args.sharpen > 0:
        out = out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=int(args.sharpen), threshold=2))
    out.save(args.out)
    print(f"{w}x{h} -> {out.size[0]}x{out.size[1]}  -> {args.out}")
    if args.factor >= 2:
        print("提示: 纯插值放大不产生新细节；要真细节必须重绘（见 SKILL.md §5）")
    return 0


def cmd_qc(args):
    d = metrics_data(args.image, args.box)
    checks = [
        ("脸部像素", d["face_short_px"] >= args.min_face, f"{d['face_short_px']} px (>= {args.min_face})"),
        ("锐度比", d["sharpness_ratio"] >= args.min_ratio,
         f"{d['sharpness_ratio']} (>= {args.min_ratio})"),
    ]
    ok = all(c[1] for c in checks)
    if args.json:
        print(json.dumps({"checks": [{"name": c[0], "pass": c[1], "detail": c[2]} for c in checks],
                          "pass": ok, "metrics": d}, ensure_ascii=False, indent=2))
    else:
        print(f"验收: {os.path.basename(args.image)}")
        for name, passed, detail in checks:
            print(f"  {'PASS' if passed else 'FAIL'}  {name}: {detail}")
        print(f"  人工项: 五官可辨 / 皮肤质感 / 与母版一致性  (见 references/qc-rubric.md)")
        print("总判定:", "通过" if ok else "不通过 -> 回 SKILL.md §5 修脸")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description="人物图脸部细节工具")
    sub = ap.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("metrics", help="量化脸部像素与锐度")
    m.add_argument("image")
    m.add_argument("--box", default=None, help="x,y,w,h 或 auto")
    m.add_argument("--json", action="store_true")
    m.set_defaults(func=cmd_metrics)

    c = sub.add_parser("crop", help="裁脸并放大")
    c.add_argument("image")
    c.add_argument("--out", required=True)
    c.add_argument("--box", default=None)
    c.add_argument("--pad", type=float, default=0.25, help="外扩比例（默认 0.25）")
    c.add_argument("--target", type=int, default=1024, help="输出短边（默认 1024）")
    c.add_argument("--sharpen", type=float, default=120, help="锐化强度，0 关闭")
    c.set_defaults(func=cmd_crop)

    p = sub.add_parser("composite", help="羽化贴回")
    p.add_argument("base")
    p.add_argument("face")
    p.add_argument("--out", required=True)
    p.add_argument("--box", default=None)
    p.add_argument("--feather", type=float, default=0.06, help="羽化宽度（相对脸框短边）")
    p.add_argument("--sharpen", type=float, default=80)
    p.add_argument("--overlay", default=None, help="额外保存一张无底图的对照图")
    p.set_defaults(func=cmd_composite)

    u = sub.add_parser("upscale", help="整体放大")
    u.add_argument("image")
    u.add_argument("--out", required=True)
    u.add_argument("--factor", type=float, default=2.0)
    u.add_argument("--sharpen", type=float, default=120)
    u.set_defaults(func=cmd_upscale)

    q = sub.add_parser("qc", help="交付验收")
    q.add_argument("image")
    q.add_argument("--box", default=None)
    q.add_argument("--min-face", type=int, default=DEFAULT_MIN_FACE)
    q.add_argument("--min-ratio", type=float, default=DEFAULT_MIN_RATIO)
    q.add_argument("--json", action="store_true")
    q.set_defaults(func=cmd_qc)

    args = ap.parse_args()
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
