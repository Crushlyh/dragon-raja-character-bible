#!/usr/bin/env python3
"""dr_card.py - 龙族角色库(dragonRaja)适配层

这个仓库的角色卡已经自带投产级提示词（portrait_prompt / storyboard_prompt /
outfit_states[].prompt_snippet_en / negative_anchors）。所以本脚本**不重新编提示词**，
只做三件仓库里缺的事：

  1. 把提示词配上"目标尺寸 + 脸部像素预算"，出图前就知道脸会不会糊；
  2. 全库体检：字段完整性、提示词缺失、计划资产 vs 实际文件、已出图的脸部预算；
  3. 批量导出提示词表，喂给批处理/流水线。

子命令:
  prompt  --slug X [--kind portrait|storyboard|outfit] [--outfit N] [--width W] [--height H] [--framing F]
  audit   [--strict] [--all-images] [--json]
  sheet   [--kind portrait|storyboard] [--out FILE]

示例:
  python dr_card.py audit  --root D:/AGY_Projcet/dragonRaja
  python dr_card.py prompt --root D:/AGY_Projcet/dragonRaja --slug lu-mingfei
  python dr_card.py prompt --root D:/AGY_Projcet/dragonRaja --slug lu-mingfei --kind storyboard --width 3840
  python dr_card.py prompt --root D:/AGY_Projcet/dragonRaja --slug lu-mingfei --kind outfit --outfit 2
  python dr_card.py sheet  --root D:/AGY_Projcet/dragonRaja --kind portrait --out portraits.json
"""
import argparse
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    import portrait  # 同目录的脸部度量脚本
except Exception:
    portrait = None

ASPECTS = {"1:1": (1, 1), "3:4": (3, 4), "2:3": (2, 3), "4:3": (4, 3),
           "16:9": (16, 9), "21:9": (21, 9), "9:16": (9, 16)}
DEFAULT_WIDTH = {"1:1": 1024, "3:4": 1024, "2:3": 1024, "4:3": 1366,
                 "16:9": 2560, "21:9": 2560, "9:16": 1024}

# 景别 -> 脸高占画面高的比例（经验值，配合 0.8 系数换算脸部短边）
FRAMINGS = {"close": 0.55, "medium_close": 0.34, "medium": 0.26,
            "cowboy": 0.17, "wide": 0.09}

# 从提示词正文里猜构图，避免重复声明
FRAMING_HINTS = [
    (r"extreme close[- ]?up|face close-up", "close"),
    (r"close[- ]?up", "close"),
    (r"waist[- ]up|chest[- ]up|bust", "medium_close"),
    (r"mid[- ]thigh", "cowboy"),
    (r"full[- ]body|head to toe", "wide"),
]

FACE_TAIL = ("render at {w}x{h}, the face occupies at least {px}px of the frame height, "
             "tack-sharp focus on the near eye, visible iris texture and individual eyelashes, "
             "skin pores and fine vellus hair retained at 100% zoom")

GENERIC_NEG = ("blurry face, smeared facial features, waxy plastic skin, deformed eyes, "
               "mismatched pupils, fused teeth, extra fingers, text, watermark, logo, lowres")


def verdict(px):
    if px >= 512:
        return "print"
    if px >= 384:
        return "ok"
    if px >= 256:
        return "marginal"
    return "fail"


def parse_aspect(s):
    s = (s or "2:3").strip()
    if s in ASPECTS:
        return ASPECTS[s], s
    m = re.match(r"(\d+)\s*[:/x]\s*(\d+)", s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return (a, b), "%d:%d" % (a, b)
    return ASPECTS["2:3"], "2:3"


def guess_framing(text, default="medium"):
    low = (text or "").lower()
    for pat, fr in FRAMING_HINTS:
        if re.search(pat, low):
            return fr
    return default


def roster(root):
    data = json.loads((Path(root) / "prompts" / "characters-prompts.json").read_text(encoding="utf-8"))
    return data.get("characters", []), data.get("style_preset", "")


def card(root, slug):
    p = Path(root) / "characters" / slug / "prompts.json"
    if not p.exists():
        raise SystemExit("找不到角色卡: %s" % p)
    return json.loads(p.read_text(encoding="utf-8"))


def outfit_snippet(c, idx):
    states = c.get("outfit_states") or []
    if not states:
        return ""
    if not (0 < idx <= len(states)):
        idx = 1
    st = states[idx - 1]
    return st.get("prompt_snippet_en") or st.get("label_zh") or ""


def build(root, slug, kind="portrait", outfit=None, width=None, height=None,
          framing=None, preset=None):
    c = card(root, slug)
    if preset is None:
        _, preset = roster(str(root))

    if kind == "portrait":
        base = c.get("portrait_prompt") or ""
        ar, ar_label = parse_aspect(c.get("portrait_aspect_ratio"))
        default_fr = guess_framing(base, "medium_close")
    elif kind == "storyboard":
        base = c.get("storyboard_prompt") or ""
        ar, ar_label = parse_aspect(c.get("storyboard_aspect_ratio") or "21:9")
        default_fr = guess_framing(base, "medium")
    elif kind == "outfit":
        snip = outfit_snippet(c, int(outfit or 1))
        anchor = c.get("short_anchor_en") or ""
        head = (preset.strip().rstrip(".") + ". ") if preset else ""
        base = head + anchor.strip()
        if snip:
            base += " Wardrobe override (ignore any other garment mentioned above): " + snip
        ar, ar_label = parse_aspect(c.get("portrait_aspect_ratio"))
        default_fr = "medium_close"
    else:
        raise SystemExit("未知 kind: %s" % kind)

    if not base and kind != "outfit":
        raise SystemExit("角色卡缺少 %s_prompt，先补卡再出图" % kind)

    a, b = ar
    w = int(width) if width else DEFAULT_WIDTH.get(ar_label, 1024)
    h = int(height) if height else int(round(w * b / a))
    if width and height:
        w, h = int(width), int(height)
    elif height:
        h = int(height)
        w = int(round(h * a / b))

    fr = framing or default_fr
    if fr not in FRAMINGS:
        raise SystemExit("未知景别 %s，可选: %s" % (fr, ", ".join(sorted(FRAMINGS))))
    face_px = int(round(h * FRAMINGS[fr] * 0.8))
    v = verdict(face_px)

    tail = FACE_TAIL.format(w=w, h=h, px=face_px)
    positive = base.strip().rstrip(".") + ". " + tail
    negs = list(c.get("negative_anchors") or [])
    negs.append(GENERIC_NEG)
    negative = " | ".join(negs)

    warn = []
    if v in ("fail", "marginal"):
        warn.append("脸部预算 %d px（%s）：这张图的脸会糊。要么加大尺寸，"
                    "要么按 SKILL.md §5 裁脸重绘。" % (face_px, v))
    if kind == "storyboard" and ar_label == "21:9":
        warn.append("21:9 画面高度只有宽度的 43%，同样景别比 16:9 更吃亏；"
                    "中景以下建议出 3840 宽再逐帧修脸。")

    return {
        "slug": slug, "name": c.get("name"), "kind": kind,
        "aspect": ar_label, "size": "%dx%d" % (w, h), "framing": fr,
        "estimated_face_px": face_px, "verdict": v,
        "positive": positive, "negative": negative,
        "warnings": warn,
        "planned_assets": (c.get("images") or {}).get("planned_assets") or [],
    }


def list_assets(root, slug):
    d = Path(root) / "characters" / slug / "images"
    if not d.exists():
        return []
    return sorted(f.name for f in d.iterdir()
                  if f.is_file() and f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"))


def image_metrics(root, slug, names):
    rows = []
    for n in names:
        p = Path(root) / "characters" / slug / "images" / n
        if portrait is None:
            rows.append({"file": n, "error": "portrait.py 未加载"})
            continue
        try:
            m = portrait.metrics_data(str(p))
            rows.append({"file": n, "size": "%dx%d" % (m["width"], m["height"]),
                         "face_px": m["face_short_px"], "ratio": round(m["sharpness_ratio"], 2),
                         "verdict": m["verdict"]})
        except Exception as e:
            rows.append({"file": n, "error": str(e)[:60]})
    return rows


def check(root, slug, entry):
    errs, warns = [], []
    d = Path(root) / "characters" / slug
    p = d / "prompts.json"
    if not p.exists():
        return ["E:prompts.json 缺失"], []
    c = json.loads(p.read_text(encoding="utf-8"))
    if entry and c.get("style_mode") != "live_action_35mm_cinema":
        errs.append("E:style_mode=%s" % c.get("style_mode"))
    if not (c.get("outfit_states") or []):
        errs.append("E:outfit_states 空")
    if not (c.get("negative_anchors") or []):
        warns.append("W:negative_anchors 空")
    if len(c.get("short_anchor_en") or "") < 40:
        errs.append("E:short_anchor_en 太短")
    if len(c.get("portrait_prompt") or "") < 200:
        errs.append("E:portrait_prompt 缺失或过短")
    if not c.get("storyboard_prompt"):
        warns.append("W:storyboard_prompt 缺失")
    pp = c.get("physical_profile") or {}
    if not pp.get("height_cm") and not pp.get("scale_note"):
        errs.append("E:height_cm 与 scale_note 都空")
    for key in ("age", "build", "hair", "eyes", "distinctive_marks"):
        if not pp.get(key):
            warns.append("W:physical_profile.%s 空" % key)
    for doc, need in (("bio.md", 800), ("visual.md", 300)):
        f = d / doc
        if not f.exists():
            errs.append("E:%s 缺失" % doc)
        elif f.stat().st_size < need:
            warns.append("W:%s 过短(%dB)" % (doc, f.stat().st_size))
    planned = [a.get("filename") for a in ((c.get("images") or {}).get("planned_assets") or [])]
    have = list_assets(str(root), slug)
    missing = [n for n in planned if n not in have]
    return errs, warns, planned, have, missing, c


def cmd_prompt(a):
    out = build(a.root, a.slug, a.kind, a.outfit, a.width, a.height, a.framing)
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0
    print("[%s] %s  kind=%s  %s (%s)  景别=%s  脸~%dpx -> %s"
          % (out["slug"], out["name"], out["kind"], out["size"], out["aspect"],
             out["framing"], out["estimated_face_px"], out["verdict"]))
    for w in out["warnings"]:
        print("!! " + w)
    print("\n--- POSITIVE ---\n" + out["positive"])
    print("\n--- NEGATIVE ---\n" + out["negative"])
    return 0


def cmd_audit(a):
    chars, preset = roster(a.root)
    rows, stat = [], {"chars": 0, "err": 0, "warn": 0, "no_portrait": 0,
                      "fail": 0, "marginal": 0, "ok": 0, "print": 0}
    for entry in chars:
        slug = entry.get("slug")
        stat["chars"] += 1
        r = check(a.root, slug, entry)
        if r[0] and r[0][0] == "E:prompts.json 缺失":
            rows.append({"slug": slug, "errs": r[0], "warns": [], "missing": [], "images": []})
            stat["err"] += 1
            continue
        errs, warns, planned, have, missing, c = r
        names = have if a.all_images else ([n for n in have if "portrait" in n][:1] or have[:1])
        imgs = image_metrics(a.root, slug, names) if names else []
        worst = None
        for im in imgs:
            if "face_px" in im and (worst is None or im["face_px"] < worst["face_px"]):
                worst = im
        if not have:
            stat["no_portrait"] += 1
        if worst:
            stat[worst["verdict"]] = stat.get(worst["verdict"], 0) + 1
        if errs:
            stat["err"] += 1
        if warns:
            stat["warn"] += 1
        rows.append({"slug": slug, "name": c.get("name"), "errs": errs, "warns": warns,
                     "missing": missing, "images": imgs, "worst": worst,
                     "planned": len(planned), "have": len(have)})
    if a.json:
        print(json.dumps({"summary": stat, "characters": rows}, ensure_ascii=False, indent=2))
        return 0 if (not a.strict or stat["err"] == 0) else 1

    print("角色 %d 个 | 硬问题 %d 个角色 | 警告 %d | 尚未出图 %d"
          % (stat["chars"], stat["err"], stat["warn"], stat["no_portrait"]))
    print("已出图脸部分级: print %d / ok %d / marginal %d / fail %d"
          % (stat["print"], stat["ok"], stat["marginal"], stat["fail"]))
    print("")
    print("%-28s %-6s %-8s %s" % ("slug", "face", "verdict", "问题 / 缺图"))
    for r in rows:
        face = r["worst"]["face_px"] if r.get("worst") else "-"
        v = r["worst"]["verdict"] if r.get("worst") else "-"
        notes = "; ".join(r["errs"] + r["warns"])
        if r["missing"]:
            notes = (notes + "; " if notes else "") + "缺图: " + ",".join(r["missing"][:3]) + \
                    (" 等%d张" % len(r["missing"]) if len(r["missing"]) > 3 else "")
        print("%-28s %-6s %-8s %s" % (r["slug"], face, v, notes or "-"))
    bad = [r for r in rows if r["errs"] or r["missing"] or
           (r.get("worst") and r["worst"]["verdict"] in ("fail", "marginal"))]
    print("\n待办角色: %d" % len(bad))
    return 0 if (not a.strict or not any(r["errs"] for r in rows)) else 1


def cmd_sheet(a):
    chars, preset = roster(a.root)
    items = []
    for entry in chars:
        slug = entry.get("slug")
        try:
            out = build(a.root, slug, a.kind, a.outfit, a.width, a.height, a.framing, preset=preset)
        except Exception as e:
            items.append({"slug": slug, "error": str(e)[:80]})
            continue
        out.pop("planned_assets", None)
        items.append(out)
    payload = {"kind": a.kind, "style_preset": preset, "items": items}
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
        print("写入 %s（%d 条）" % (a.out, len(items)))
    else:
        print(text)
    return 0


def main():
    ap = argparse.ArgumentParser(description="龙族角色库适配层（不写 characters/ 与 prompts/）")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("prompt")
    p1.add_argument("--root", required=True)
    p1.add_argument("--slug", required=True)
    p1.add_argument("--kind", default="portrait", choices=["portrait", "storyboard", "outfit"])
    p1.add_argument("--outfit", default=None, help="outfit_states 序号，1 起")
    p1.add_argument("--width", type=int, default=None)
    p1.add_argument("--height", type=int, default=None)
    p1.add_argument("--framing", default=None, choices=sorted(FRAMINGS))
    p1.add_argument("--json", action="store_true")
    p1.set_defaults(func=cmd_prompt)

    p2 = sub.add_parser("audit")
    p2.add_argument("--root", required=True)
    p2.add_argument("--json", action="store_true")
    p2.add_argument("--strict", action="store_true")
    p2.add_argument("--all-images", action="store_true")
    p2.set_defaults(func=cmd_audit)

    p3 = sub.add_parser("sheet")
    p3.add_argument("--root", required=True)
    p3.add_argument("--kind", default="portrait", choices=["portrait", "storyboard", "outfit"])
    p3.add_argument("--outfit", default=None)
    p3.add_argument("--width", type=int, default=None)
    p3.add_argument("--height", type=int, default=None)
    p3.add_argument("--framing", default=None, choices=sorted(FRAMINGS))
    p3.add_argument("--out", default=None)
    p3.set_defaults(func=cmd_sheet)

    a = ap.parse_args()
    if getattr(a, "outfit", None) and str(a.outfit).isdigit():
        a.outfit = int(a.outfit)
    sys.exit(a.func(a))


if __name__ == "__main__":
    main()
