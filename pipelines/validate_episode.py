# -*- coding: utf-8 -*-
"""Validate episode production package integrity, references, pacing, and asset readiness."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_EPISODE_FILES = [
    "README.md",
    "script.md",
    "storyboard.json",
    "storyboard.md",
    "compiled-prompts.json",
]

REQUIRED_SHOT_FIELDS = [
    "shot_id",
    "scene",
    "time_start",
    "duration_sec",
    "aspect_ratio",
    "motion_mode",
    "camera_shot",
    "camera_move",
    "location_id",
    "character_ids",
    "prop_ids",
    "dialogue_or_vo",
    "sfx",
    "bgm_mood",
    "visual_description_zh",
    "image_prompt_en",
    "motion_prompt_en",
]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate an episode directory.")
    parser.add_argument("--episode", required=True, help="Episode directory name, e.g. ep02-angel-descent")
    args = parser.parse_args()

    ep_dir = ROOT / "episodes" / args.episode
    errors: list[str] = []

    if not ep_dir.exists():
        raise SystemExit(f"Episode directory not found: {ep_dir}")

    # 1. Required files check
    for fname in REQUIRED_EPISODE_FILES:
        if not (ep_dir / fname).exists():
            errors.append(f"Missing required file: {fname}")

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)

    sb = load_json(ep_dir / "storyboard.json")
    compiled = load_json(ep_dir / "compiled-prompts.json")

    valid_chars = {p.name for p in (ROOT / "characters").iterdir() if p.is_dir()}
    valid_locs = set()
    for lp in (ROOT / "world" / "locations").glob("*.json"):
        for item in load_json(lp).get("locations", []):
            valid_locs.add(item["id"])
    valid_props = set()
    for pp in (ROOT / "world" / "props").glob("*.json"):
        for item in load_json(pp).get("props", []):
            valid_props.add(item["id"])

    shots = sb.get("shots", [])
    if not shots:
        errors.append("storyboard.json contains no shots")

    total_sec = 0
    i2v_count = 0
    used_chars: set[str] = set()
    used_locs: set[str] = set()
    used_props: set[str] = set()
    seen_ids: set[str] = set()

    for idx, shot in enumerate(shots, 1):
        sid = shot.get("shot_id", f"index-{idx}")
        if sid in seen_ids:
            errors.append(f"Duplicate shot_id: {sid}")
        seen_ids.add(sid)

        for field in REQUIRED_SHOT_FIELDS:
            if field not in shot:
                errors.append(f"{sid}: missing field '{field}'")

        dur = shot.get("duration_sec", 0)
        if not isinstance(dur, (int, float)) or not (2 <= dur <= 15):
            errors.append(f"{sid}: duration_sec out of range ({dur})")
        total_sec += dur

        mm = shot.get("motion_mode")
        if mm not in ("2.5D", "I2V"):
            errors.append(f"{sid}: invalid motion_mode '{mm}'")
        if mm == "I2V":
            i2v_count += 1

        loc_id = shot.get("location_id")
        if loc_id is not None:
            if loc_id not in valid_locs:
                errors.append(f"{sid}: unknown location_id '{loc_id}'")
            else:
                used_locs.add(loc_id)

        for cid in shot.get("character_ids", []):
            if cid not in valid_chars:
                errors.append(f"{sid}: unknown character_id '{cid}'")
            else:
                used_chars.add(cid)

        for pid in shot.get("prop_ids", []):
            if pid not in valid_props:
                errors.append(f"{sid}: unknown prop_id '{pid}'")
            else:
                used_props.add(pid)

    if sb.get("estimated_duration_sec") != total_sec:
        errors.append(
            f"estimated_duration_sec ({sb.get('estimated_duration_sec')}) != sum(duration_sec) ({total_sec})"
        )
    if not (180 <= total_sec <= 300):
        errors.append(f"Total duration {total_sec}s outside target 180-300s window")

    i2v_ratio = i2v_count / len(shots) if shots else 0
    if not (0.15 <= i2v_ratio <= 0.25):
        errors.append(f"I2V ratio {i2v_ratio:.1%} outside target 15%-25% window")

    if len(compiled.get("shots", [])) != len(shots):
        errors.append("compiled-prompts.json shot count mismatch with storyboard.json")

    # Asset readiness telemetry (informational, not failing Phase 1)
    char_refs_ready = sum(
        1 for c in used_chars if (ROOT / "characters" / c / "images" / "portrait-main.png").exists()
    )
    frames_ready = len([p for p in (ep_dir / "frames").glob("S*.png")])
    clips_ready = len([p for p in (ep_dir / "clips").glob("S*.mp4")])
    audio_dir = ep_dir / "audio"
    audio_ready = len([p for p in audio_dir.iterdir() if p.is_file() and p.name != ".gitkeep"])

    # Optional audio script & SRT consistency checks if dialogue-lines.json exists
    voice_status = "not defined"
    dialogue_path = audio_dir / "dialogue-lines.json"
    if dialogue_path.exists():
        for req_audio in ("timeline.srt", "voice-script.md", "tts-batch-manifest.json"):
            if not (audio_dir / req_audio).exists():
                errors.append(f"Missing compiled audio asset: audio/{req_audio}")
        srt_path = audio_dir / "timeline.srt"
        manifest_path = audio_dir / "tts-batch-manifest.json"
        if srt_path.exists() and not srt_path.read_text(encoding="utf-8").strip():
            errors.append("audio/timeline.srt is empty")
        if manifest_path.exists():
            manifest = load_json(manifest_path)
            total_lines = len(manifest.get("lines", []))
            lines_dir = audio_dir / "lines"
            wavs_ready = len(list(lines_dir.glob("*.wav"))) if lines_dir.exists() else 0
            voice_status = f"{total_lines} lines ({wavs_ready}/{total_lines} wav recorded) | SRT: ready"

    if errors:
        print("EPISODE VALIDATION FAILED:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)

    print(f"EPISODE VALIDATION PASSED: {args.episode}")
    print(f"  Shots: {len(shots)} | I2V: {i2v_count} ({i2v_ratio:.1%}) | Duration: {total_sec}s")
    print(f"  Referenced Characters ({len(used_chars)}): {sorted(used_chars)}")
    print(f"  Referenced Locations ({len(used_locs)}): {sorted(used_locs)}")
    print(f"  Referenced Props ({len(used_props)}): {sorted(used_props)}")
    print(
        f"  Media Readiness -> Char Portraits: {char_refs_ready}/{len(used_chars)} | "
        f"Frames: {frames_ready}/{len(shots)} | Clips: {clips_ready}/{len(shots)} | "
        f"Audio files: {audio_ready} | Voice Script: {voice_status}"
    )


if __name__ == "__main__":
    main()
