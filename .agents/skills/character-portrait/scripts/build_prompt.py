#!/usr/bin/env python3
"""build_prompt.py - 用角色卡(JSON)编译分镜提示词，并预警脸部像素预算

用法:
  python build_prompt.py assets/character.example.json --role master
  python build_prompt.py card.json --role full --json
  python build_prompt.py card.json --role expression --expression "gentle smile"
"""
import argparse
import json
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROLES = {
    # role: (构图描述, 建议尺寸(w,h), 脸高占比估计)
    "master": ("bust portrait, head and shoulders filling about 70% of the frame", (1024, 1280), 0.55),
    "half": ("half-body portrait, waist-up composition", (1024, 1536), 0.28),
    "full": ("full-body shot, the whole figure in frame, standing", (896, 1344), 0.12),
    "detail": ("extreme close-up of the face, eyes and nose filling the frame", (1024, 1024), 0.90),
    "expression": ("bust portrait, head and shoulders, clear facial expression", (1024, 1280), 0.55),
}

QUALITY = "film grain, subsurface scattering, RAW photo, natural color grading"


def face_phrases(card):
    f = card.get("face", {})
    eyes = f.get("eyes", {})
    parts = []
    for key in ("shape", "jawline", "cheekbones", "forehead", "brow_ridge", "chin"):
        if f.get(key):
            parts.append(str(f[key]))
    for key in ("shape", "inner_corner", "eyelid", "aegyo_sal"):
        if eyes.get(key):
            parts.append(str(eyes[key]))
    if eyes.get("lashes"):
        parts.append(str(eyes["lashes"]))
    if eyes.get("iris"):
        iris = str(eyes["iris"])
        if eyes.get("catchlight"):
            iris += " with " + str(eyes["catchlight"])
        parts.append(iris)
    for key in ("nose", "lips"):
        if f.get(key):
            parts.append(str(f[key]))
    return ", ".join(parts)


def build(card, role, expression=None):
    frame, (w, h), frac = ROLES[role]
    if expression:
        frame += f", expression: {expression}"
    subject = card.get("subject") or ""
    segments = [frame]
    if subject:
        segments.append(subject)
    fp = face_phrases(card)
    if fp:
        segments.append(fp)
    for key in ("skin", "hair", "wardrobe", "light", "camera"):
        if card.get(key):
            segments.append(str(card[key]))
    segments.append(QUALITY)
    positive = ",\n".join(segments)
    face_px = int(round(h * frac * 0.8))
    warn = None
    if face_px < 384:
        warn = (f"预计脸部约 {face_px}px（< 384），这张图的脸不会清楚。"
                f"要么改用胸像构图，要么出图后按 SKILL.md §5 裁脸重绘。")
    return {
        "role": role,
        "size": f"{w}x{h}",
        "positive": positive,
        "negative": card.get("negatives", ""),
        "estimated_face_px": face_px,
        "warning": warn,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("card", help="角色卡 JSON")
    ap.add_argument("--role", default="master", choices=sorted(ROLES))
    ap.add_argument("--expression", default=None)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    with open(args.card, encoding="utf-8") as f:
        card = json.load(f)
    out = build(card, args.role, args.expression)
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    print(f"[role={out['role']}]  建议尺寸 {out['size']}   预计脸部 {out['estimated_face_px']}px")
    if out["warning"]:
        print("⚠️  " + out["warning"])
    print("\n--- POSITIVE ---\n" + out["positive"])
    print("\n--- NEGATIVE ---\n" + out["negative"])


if __name__ == "__main__":
    main()
