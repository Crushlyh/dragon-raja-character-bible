# -*- coding: utf-8 -*-
"""Compile ready-to-generate image prompts and human-readable storyboard.md for an episode."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MASTER_CHARS_PATH = ROOT / "prompts" / "characters-prompts.json"
STYLE_PRESET = (
    "prestige Chinese youth-fantasy live-action drama still, shot on ARRI Alexa Mini LF with 85mm f/1.4 Cooke cinema prime lens, "
    "photogenic youthful lead actors with natural harmonious human facial proportions and relaxed candid expressions, "
    "flattering soft directional cinema lighting, luminous natural skin, authentic tailored fabrics, creamy shallow depth of field, "
    "subtle organic 35mm film grain, not anime, not illustration, not digital painting, not 3D CGI render"
)

# Concise live-action visual identity anchors per character slug for multi-character scene consistency
SHORT_CHARACTER_ANCHORS = {
    "lu-mingfei": "Lu Mingfei (real-life genuinely 18yo 173cm very slender Chinese high-school senior male lead actor with unretouched raw 35mm film skin texture and pores, lean slim jawline, slightly slouched narrow shoulders, unkempt half-long messy black hair, heavy-lidded subtly downturned dark eyes with faint late-night teenage shadows and deadpan slacker aura, zero beauty filter, strictly no glasses, wearing either a humble oversized white T-shirt/simple black suit or tailored dark emerald Cassell blazer with rose-red cravat)",
    "chen-motong-nono": "Nono / Chen Motong (real-life breathtaking 19-to-20yo 170cm 49kg slender Chinese sophomore college lead actress photographed on unretouched 35mm cinema film, narrow three-dimensional Greek-sculpture oval-V face with razor-slim tapered jawline and high straight nose bridge, natural ivory-warm skin with visible fine pores and zero beauty filter, glossy pin-straight deep burgundy wine-red long hair, crisp slightly boyish eyebrows, striking fox-like upturned dark wine-red tinted eyes and cool teasing little-witch smirk, slim narrow-shouldered tailored dark purple wool skirt suit, moon-white silk blouse, gold-and-amethyst custom jewelry, silver clover earrings and 10cm purple-gold Mary Jane heels)",
    "chen-wenwen": "Chen Wenwen (real-life 18yo 165cm delicate pale Chinese actress, silky fine straight jet-black long hair with small cute hairpin, gentle clear dark eyes, pure white cotton dress and lace ankle socks)",
    "zhao-menghua": "Zhao Menghua (real-life 18yo handsome athletic 180cm Chinese teenage actor, neat short dark hair, polished charismatic smile, tailored dark navy-black slim suit)",
    "su-xiaoqiang": "Su Xiaoqiang (real-life 18yo stunning Chinese-Portuguese Eurasian actress blending European facial contours and East Asian delicacy, glossy jet-black long hair, expressive hazel-brown eyes with long lashes, chic designer outfit)",
    "guderian": "Professor Guderian (real-life late-50s burly 190cm German actor, wild uncombed salt-and-pepper white-grey hair and short greying beard, thick-lens round metal-framed spectacles, rumpled brown herringbone tweed suit)",
    "eva-norma": "Norma / EVA (translucent live-action 3D holographic 18yo delicate girl with ankle-length floating black hair and sheer white silk nightgown in a pale-blue beam, or luminescent cyan holographic interface)",
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_world_maps() -> tuple[dict[str, dict], dict[str, dict]]:
    locations: dict[str, dict] = {}
    for lp in sorted((ROOT / "world" / "locations").glob("*.json")):
        data = load_json(lp)
        for item in data.get("locations", []):
            locations[item["id"]] = item

    props: dict[str, dict] = {}
    for pp in sorted((ROOT / "world" / "props").glob("*.json")):
        data = load_json(pp)
        for item in data.get("props", []):
            props[item["id"]] = item

    return locations, props


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile episode storyboard prompts.")
    parser.add_argument("--episode", required=True, help="Episode directory name, e.g. ep02-angel-descent")
    args = parser.parse_args()

    ep_dir = ROOT / "episodes" / args.episode
    sb_path = ep_dir / "storyboard.json"
    if not sb_path.exists():
        raise FileNotFoundError(f"Storyboard not found: {sb_path}")

    storyboard = load_json(sb_path)
    master_chars = load_json(MASTER_CHARS_PATH)
    style_preset = master_chars.get("style_preset", STYLE_PRESET)
    char_by_slug = {c["slug"]: c for c in master_chars.get("characters", [])}
    locations, props = load_world_maps()

    compiled_shots = []
    i2v_shots = []

    for shot in storyboard["shots"]:
        loc_id = shot.get("location_id")
        loc_anchor = locations[loc_id]["prompt_anchor_en"] if loc_id and loc_id in locations else ""

        prop_anchors = [
            props[pid]["prompt_anchor_en"]
            for pid in shot.get("prop_ids", [])
            if pid in props
        ]

        char_anchors = []
        missing_refs = []
        for slug in shot.get("character_ids", []):
            if slug in char_by_slug and char_by_slug[slug].get("short_anchor_en"):
                char_anchors.append(char_by_slug[slug]["short_anchor_en"])
            elif slug in SHORT_CHARACTER_ANCHORS:
                char_anchors.append(SHORT_CHARACTER_ANCHORS[slug])
            elif slug in char_by_slug:
                char_anchors.append(char_by_slug[slug]["name"])
            ref_img = ROOT / "characters" / slug / "images" / "portrait-main.png"
            if not ref_img.exists():
                missing_refs.append(str(ref_img.relative_to(ROOT)).replace("\\", "/"))

        parts = [shot["image_prompt_en"].strip()]
        if loc_anchor:
            parts.append(f"Setting: {loc_anchor}")
        if char_anchors:
            parts.append("Characters: " + "; ".join(char_anchors))
        if prop_anchors:
            parts.append("Props: " + "; ".join(prop_anchors))
        parts.append(style_preset)

        ar = shot.get("aspect_ratio", storyboard.get("target_aspect_ratio", "16:9"))
        final_prompt = ", ".join(parts) + f" --ar {ar} --v 6.1"

        entry = {
            **shot,
            "final_image_prompt": final_prompt,
            "missing_character_refs": missing_refs,
        }
        compiled_shots.append(entry)
        if shot["motion_mode"] == "I2V":
            i2v_shots.append(entry)

    compiled_payload = {
        "episode_id": storyboard["episode_id"],
        "title": storyboard["title"],
        "target_aspect_ratio": storyboard["target_aspect_ratio"],
        "total_shots": len(compiled_shots),
        "i2v_count": len(i2v_shots),
        "estimated_duration_sec": storyboard["estimated_duration_sec"],
        "shots": compiled_shots,
    }
    (ep_dir / "compiled-prompts.json").write_text(
        json.dumps(compiled_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    # Render human-readable storyboard.md
    total_sec = sum(s["duration_sec"] for s in compiled_shots)
    i2v_pct = round(len(i2v_shots) * 100 / len(compiled_shots), 1)
    lines = [
        f"# {storyboard['title']} — 完整分镜与生图提示词表",
        "",
        f"> 由 [pipelines/build_shot_prompts.py](../../pipelines/build_shot_prompts.py) 自动编译生成  ",
        f"> **总镜数**：`{len(compiled_shots)}` ｜ **I2V 高光镜**：`{len(i2v_shots)}`（`{i2v_pct}%`）｜ **总时长**：`{total_sec} 秒`",
        "",
        "## 一、I2V 高光图生视频镜次清单",
        "",
        "| 镜号 | 场次 | 时间 | 时长 | 画幅 | 景别/运镜 | 核心动态动作 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for s in i2v_shots:
        lines.append(
            f"| `{s['shot_id']}` | {s['scene']} | {s['time_start']} | {s['duration_sec']}s | `{s['aspect_ratio']}` | {s['camera_shot']} / {s['camera_move']} | {s['motion_prompt_en']} |"
        )

    lines.extend(["", "## 二、逐镜明细与完整生图 Prompt（S01–S40）", ""])
    current_scene = None
    for s in compiled_shots:
        if s["scene"] != current_scene:
            current_scene = s["scene"]
            lines.append(f"### {current_scene}")
            lines.append("")

        chars_str = ", ".join(s["character_ids"]) if s["character_ids"] else "无特定主角"
        loc_str = s["location_id"] or "特效/黑屏"
        lines.extend([
            f"#### {s['shot_id']}（{s['time_start']} · {s['duration_sec']}s · `{s['aspect_ratio']}` · **{s['motion_mode']}**）",
            f"* **景别与运镜**：{s['camera_shot']} / {s['camera_move']} ｜ **场景**：`{loc_str}` ｜ **角色**：`{chars_str}`",
            f"* **画面描述**：{s['visual_description_zh']}",
            f"* **台词 / 旁白**：{s['dialogue_or_vo'] or '（无台词）'}",
            f"* **音效 / 配乐**：{s['sfx']} ｜ {s['bgm_mood']}",
            f"* **动效说明（{s['motion_mode']}）**：`{s['motion_prompt_en']}`",
            "",
            "```text",
            s["final_image_prompt"],
            "```",
            "",
        ])

    (ep_dir / "storyboard.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Compiled {len(compiled_shots)} shots ({len(i2v_shots)} I2V, {total_sec}s) for {args.episode}")


if __name__ == "__main__":
    main()
