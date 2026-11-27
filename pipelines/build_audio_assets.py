# -*- coding: utf-8 -*-
"""Compile timeline.srt, voice-script.md, and tts-batch-manifest.json from dialogue-lines.json."""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASTING_PATH = ROOT / "episodes" / "voice-casting.json"

PUNCT_RE = re.compile(r"[\s，。？！、：；“”‘’（）《》…—\-\.,!?\"'\n]")


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def fmt_srt_time(seconds: float) -> str:
    ms_total = round(seconds * 1000)
    hours, rem = divmod(ms_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Build audio assets and timeline.srt for an episode.")
    parser.add_argument("--episode", required=True, help="Episode directory name, e.g. ep02-angel-descent")
    args = parser.parse_args()

    ep_dir = ROOT / "episodes" / args.episode
    sb_path = ep_dir / "storyboard.json"
    lines_path = ep_dir / "audio" / "dialogue-lines.json"

    if not sb_path.exists():
        raise FileNotFoundError(f"Missing storyboard.json: {sb_path}")
    if not lines_path.exists():
        raise FileNotFoundError(f"Missing dialogue-lines.json: {lines_path}")
    if not CASTING_PATH.exists():
        raise FileNotFoundError(f"Missing voice-casting.json: {CASTING_PATH}")

    storyboard = load_json(sb_path)
    dialogue_data = load_json(lines_path)
    casting_data = load_json(CASTING_PATH)

    # 1. Compute exact shot timing windows from storyboard.json
    shot_windows: dict[str, tuple[float, float]] = {}
    shot_scenes: dict[str, str] = {}
    cursor = 0.0
    for shot in storyboard.get("shots", []):
        sid = shot["shot_id"]
        dur = float(shot["duration_sec"])
        shot_windows[sid] = (round(cursor, 3), round(cursor + dur, 3))
        shot_scenes[sid] = shot["scene"]
        cursor += dur
    total_duration = round(cursor, 3)

    # 2. Load valid speakers and emotion modes
    cast_by_slug = {c["character_slug"]: c for c in casting_data.get("characters", [])}

    errors: list[str] = []
    warnings: list[str] = []
    lines = dialogue_data.get("lines", [])
    closing_cards = dialogue_data.get("closing_cards", [])

    if not lines:
        errors.append("dialogue-lines.json has no lines.")

    prev_end = 0.0
    seen_line_ids: set[str] = set()
    tts_entries: list[dict] = []
    speaker_stats: dict[str, dict] = defaultdict(lambda: {"count": 0, "chars": 0, "emotions": set()})

    for item in lines:
        lid = item["line_id"]
        sid = item["shot_id"]
        slug = item["speaker_slug"]
        emo = item["emotion_mode"]
        start = float(item["start_sec"])
        end = float(item["end_sec"])

        if lid in seen_line_ids:
            errors.append(f"Duplicate line_id: {lid}")
        seen_line_ids.add(lid)

        if sid not in shot_windows:
            errors.append(f"{lid}: unknown shot_id '{sid}'")
        else:
            w_start, w_end = shot_windows[sid]
            if not (w_start - 1e-6 <= start < end <= w_end + 1e-6):
                errors.append(
                    f"{lid} ({sid}): timing [{start}, {end}] outside shot window [{w_start}, {w_end}]"
                )

        if start < prev_end - 1e-6:
            errors.append(f"{lid}: start_sec {start} overlaps previous line end_sec {prev_end}")
        prev_end = end

        if slug not in cast_by_slug:
            errors.append(f"{lid}: speaker_slug '{slug}' not found in voice-casting.json")
        else:
            valid_emos = cast_by_slug[slug].get("emotion_modes", [])
            if emo not in valid_emos:
                errors.append(f"{lid}: emotion_mode '{emo}' invalid for '{slug}' (valid: {valid_emos})")

        clean_chars = len(PUNCT_RE.sub("", item["text_zh"]))
        dur = end - start
        cps = clean_chars / dur if dur > 0 else 999.0
        if cps > 9.0:
            warnings.append(f"{lid} ({sid}, {slug}): high speech rate {cps:.1f} chars/s ({clean_chars} chars in {dur:.1f}s)")

        speaker_stats[slug]["count"] += 1
        speaker_stats[slug]["chars"] += clean_chars
        speaker_stats[slug]["emotions"].add(emo)

        cast_info = cast_by_slug.get(slug, {})
        tts_entries.append({
            "line_id": lid,
            "shot_id": sid,
            "scene": shot_scenes.get(sid, ""),
            "speaker_slug": slug,
            "speaker_name": item["speaker_name"],
            "delivery_type": item["delivery_type"],
            "emotion_mode": emo,
            "tts_guidance_en": cast_info.get("tts_guidance_en", ""),
            "acting_direction_zh": item["acting_direction_zh"],
            "text_zh": item["text_zh"],
            "start_sec": start,
            "end_sec": end,
            "target_duration_sec": round(dur, 2),
            "output_path": item["audio_file"],
        })

    # Validate closing cards
    for idx, card in enumerate(closing_cards, 1):
        c_start = float(card["start_sec"])
        c_end = float(card["end_sec"])
        sid = card["shot_id"]
        if sid not in shot_windows:
            errors.append(f"closing_card #{idx}: unknown shot_id '{sid}'")
        if c_start < prev_end - 1e-6:
            errors.append(f"closing_card #{idx}: start_sec {c_start} overlaps previous end_sec {prev_end}")
        if c_end > total_duration + 1e-6:
            errors.append(f"closing_card #{idx}: end_sec {c_end} exceeds total duration {total_duration}")
        if c_start >= c_end:
            errors.append(f"closing_card #{idx}: start_sec >= end_sec")
        prev_end = c_end

    if errors:
        print("AUDIO BUILD FAILED:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)

    for w in warnings:
        print("WARNING:", w)

    audio_dir = ep_dir / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)

    # 3. Write timeline.srt
    srt_items = [
        {"start_sec": float(x["start_sec"]), "end_sec": float(x["end_sec"]), "subtitle": x["subtitle_zh"]}
        for x in lines
    ] + [
        {"start_sec": float(c["start_sec"]), "end_sec": float(c["end_sec"]), "subtitle": c["subtitle_zh"]}
        for c in closing_cards
    ]
    srt_items.sort(key=lambda x: x["start_sec"])

    srt_blocks = []
    for idx, sub in enumerate(srt_items, 1):
        srt_blocks.append(
            f"{idx}\n{fmt_srt_time(sub['start_sec'])} --> {fmt_srt_time(sub['end_sec'])}\n{sub['subtitle'].strip()}\n"
        )
    (audio_dir / "timeline.srt").write_text("\n".join(srt_blocks), encoding="utf-8")

    # 4. Write tts-batch-manifest.json
    manifest_payload = {
        "episode_id": dialogue_data["episode_id"],
        "title": dialogue_data["title"],
        "total_lines": len(tts_entries),
        "total_duration_sec": total_duration,
        "lines": tts_entries,
    }
    (audio_dir / "tts-batch-manifest.json").write_text(
        json.dumps(manifest_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    # 5. Write voice-script.md
    md_lines = [
        f"# {dialogue_data['title']} — 配音导演台本（Voice Script）",
        "",
        f"> 由 [pipelines/build_audio_assets.py](../../../pipelines/build_audio_assets.py) 自动编译生成  ",
        f"> **对白与旁白总条数**：`{len(tts_entries)}` 条 ｜ **片尾字幕卡**：`{len(closing_cards)}` 条 ｜ **总时长**：`{int(total_duration)} 秒`  ",
        f"> **对应音轨规范**：[sound-design-sheet.md](sound-design-sheet.md) ｜ **剪辑字幕**：[timeline.srt](timeline.srt) ｜ **TTS 清单**：[tts-batch-manifest.json](tts-batch-manifest.json)",
        "",
        "## 一、角色配音工作量统计",
        "",
        "| 角色 | Slug | 句数 | 净字数 | 情绪模式 | 声线锚点摘要 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for slug, st in sorted(speaker_stats.items(), key=lambda kv: -kv[1]["count"]):
        c = cast_by_slug[slug]
        emos = ", ".join(sorted(st["emotions"]))
        md_lines.append(
            f"| **{c['name']}** | `{slug}` | {st['count']} | {st['chars']} | `{emos}` | {c['voice_profile_zh']} |"
        )

    md_lines.extend(["", "## 二、逐条配音台词表（按场次与时间码顺序）", ""])
    current_scene = None
    for entry in tts_entries:
        if entry["scene"] != current_scene:
            current_scene = entry["scene"]
            md_lines.append(f"### {current_scene}")
            md_lines.append("")
            md_lines.append("| 编号 | 镜号 | 时间区间 | 角色 | 类型 / 情绪 | 台词文本 | 表演与后期提示 | 目标干声文件 |")
            md_lines.append("| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
        t_range = f"`{entry['start_sec']:.1f}s–{entry['end_sec']:.1f}s`"
        type_emo = f"`{entry['delivery_type']}` / `{entry['emotion_mode']}`"
        fname = Path(entry["output_path"]).name
        md_lines.append(
            f"| `{entry['line_id']}` | `{entry['shot_id']}` | {t_range} | **{entry['speaker_name']}** | {type_emo} | {entry['text_zh']} | {entry['acting_direction_zh']} | `{fname}` |"
        )

    (audio_dir / "voice-script.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(
        f"Built audio assets for {args.episode}: {len(tts_entries)} lines, "
        f"{len(srt_items)} SRT subtitles, warnings={len(warnings)}"
    )


if __name__ == "__main__":
    main()
