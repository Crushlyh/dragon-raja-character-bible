#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dr_voice.py - 龙族角色库专属音色、情绪拆解提示词与配音质检工具

不直接修改原著或自动覆盖角色资产；提供四项核心能力：
  audit         体检全库 49 张角色卡的声线字段、母版与情绪拆解就绪度
  master-prompt 为指定角色编译“中性声线母版 (voice-master.wav)”提示词与帧长预算
  line-prompt   按角色 + 情绪 + 气口编译 MiniMax-H3 FL2VA 单句对白提示词（强校验 <d> 外零中文）
  qc            对单个 WAV 或整集 lines/ 目录做采样/削波/字速/峰值分层量化质检
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import wave
from pathlib import Path
from typing import Any

import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

DEFAULT_ROOT = Path(__file__).resolve().parents[4]
PUNCT_RE = re.compile(r"[\s，。？！、：；“”‘’（）《》…—\-\.,!?\"'\n]")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

EMOTION_ACTING_PRESETS: dict[str, dict[str, Any]] = {
    "neutral_mask": {
        "acting_en": "relaxed, natural neutral everyday conversation with unforced timing and gentle comma pauses",
        "breath_en": "light casual breath before speaking, calm unhurried pacing",
        "slow": False,
        "target_peak": 0.78,
    },
    "self_deprecating_comic": {
        "acting_en": "fast, relaxed, self-deprecating comic inner banter with lively micro-pauses and wry sighing inflection",
        "breath_en": "brief wry exhale at phrase start, snappy rhythm dropping lightly on the punchline",
        "slow": False,
        "target_peak": 0.68,
    },
    "humiliated_numb": {
        "acting_en": "hollow, numb, cold, restrained voice drained of energy, slow dry articulation with quiet bitterness",
        "breath_en": "hollow drained exhale before speaking, minimal pitch rise, energy fading flat at sentence end",
        "slow": True,
        "target_peak": 0.58,
    },
    "quiet_vulnerable": {
        "acting_en": "hushed, tender, quietly aching breathy voice dropping softly at the end of phrases",
        "breath_en": "tight held breath before delicate confession, soft breathy trailing ending",
        "slow": True,
        "target_peak": 0.58,
    },
    "resolving_calm": {
        "acting_en": "steady, deeply sincere, quiet resolve with a faint vulnerable tremor beneath calm composure",
        "breath_en": "deliberate 0.4s quiet pause before the decisive promise, steady controlled exhale",
        "slow": True,
        "target_peak": 0.80,
    },
    "icy_commanding": {
        "acting_en": "icy, crystal-clear, commanding authority projecting effortlessly across a hall with sharp poised pauses",
        "breath_en": "full calm breath, crisp resonant projection, 0.4s commanding pause after a name",
        "slow": False,
        "target_peak": 0.88,
    },
    "playful_teasing": {
        "acting_en": "mischievous, teasing, smiling voice with brisk playful cadence and sly upward inflection",
        "breath_en": "subtle nasal half-chuckle before speaking, brisk teasing pace",
        "slow": False,
        "target_peak": 0.80,
    },
    "cool_butler_polite": {
        "acting_en": "impeccably polite, aristocratic, detached courtesy hiding icy aloofness",
        "breath_en": "even unruffled breathing, clean crisp syllable boundaries",
        "slow": False,
        "target_peak": 0.80,
    },
    "soft_lonely": {
        "acting_en": "unexpectedly gentle, understated, faintly wistful tone dropping quiet and solitary",
        "breath_en": "light pace initially, suddenly slowing and softening breath on the final clause",
        "slow": True,
        "target_peak": 0.60,
    },
    "gentle_literary": {
        "acting_en": "soft, gentle, poetic maiden cadence with polite emotional distance",
        "breath_en": "delicate breathy onset, smooth gentle phrasing",
        "slow": True,
        "target_peak": 0.76,
    },
    "shy_whisper": {
        "acting_en": "tiny, shy, breathless girlish whisper barely above a murmur, tender and hesitant",
        "breath_en": "faint hesitant inhale, whisper-soft exhalation close to the microphone",
        "slow": True,
        "target_peak": 0.40,
    },
    "stage_charismatic": {
        "acting_en": "confident, charismatic, full-voiced stage projection brimming with romantic assurance",
        "breath_en": "deep resonant speaker breath, theatrical deliberate phrasing",
        "slow": False,
        "target_peak": 0.82,
    },
    "smug_casual": {
        "acting_en": "relaxed polite conversational tone carrying subtle self-satisfied superiority",
        "breath_en": "easy unhurried breathing with a faint amused nasal edge",
        "slow": False,
        "target_peak": 0.80,
    },
    "brash_mocking": {
        "acting_en": "loud, sharp, teasing laughter and cocky spoiled-heiress mockery",
        "breath_en": "open energetic chest laugh leading immediately into crisp rapid teasing",
        "slow": False,
        "target_peak": 0.88,
    },
    "heartbroken_sobbing": {
        "acting_en": "sudden raw heartbroken feminine emotional breakdown, choking tears, sniffles and sobbing breaths",
        "breath_en": "involuntary gasping sobs and trembling breathy exhales",
        "slow": False,
        "target_peak": 0.86,
    },
    "overjoyed_urgent": {
        "acting_en": "breathless, urgent, overjoyed excitement spilling out rapidly in relief",
        "breath_en": "quick deep inhale rushing straight into animated fast-paced joy",
        "slow": False,
        "target_peak": 0.80,
    },
    "eager_eccentric": {
        "acting_en": "animated, enthusiastic, slightly eccentric professorial energy",
        "breath_en": "bouncy upbeat phrasing with excited emphasis",
        "slow": False,
        "target_peak": 0.80,
    },
    "calm_concierge_ai": {
        "acting_en": "smooth, precise, ultra-calm high-tech female concierge AI announcement",
        "breath_en": "zero human hesitation, clean 0.2s pause before identification codes",
        "slow": False,
        "target_peak": 0.72,
    },
    "boastful_casual": {
        "acting_en": "hearty, confident, chest-thumping streetwise assurance",
        "breath_en": "relaxed deep earthy chuckling breath",
        "slow": False,
        "target_peak": 0.80,
    },
    "innocent_matter_of_fact": {
        "acting_en": "earnest, straightforward, naive matter-of-fact teenage delivery",
        "breath_en": "steady simple conversational rhythm",
        "slow": False,
        "target_peak": 0.80,
    },
    "panicked_whisper": {
        "acting_en": "urgent, hushed, anxious stage whisper nudging someone quickly",
        "breath_en": "short sharp intake followed by tense rapid under-breath delivery",
        "slow": False,
        "target_peak": 0.44,
    },
    "cheering_crowd": {
        "acting_en": "rowdy, playful teenage classmates shouting and heckling cheerfully",
        "breath_en": "energetic overlapping youthful shouts",
        "slow": False,
        "target_peak": 0.86,
    },
    "telecom_automated": {
        "acting_en": "clean, neutral, standardized female automated telecom service announcement",
        "breath_en": "even automated cadence with zero emotional inflection",
        "slow": False,
        "target_peak": 0.62,
    },
    "epic_ominous": {
        "acting_en": "solemn, fate-laden cinematic trailer narration with deliberate measured pauses and gravitas",
        "breath_en": "deep resonant chest breath, 0.35s cinematic pauses between dates and key images",
        "slow": True,
        "target_peak": 0.86,
    },
    "anger_cold": {
        "acting_en": "ice-cold, low-register lethal restraint, razor-sharp clipped consonants without shouting",
        "breath_en": "barely audible shallow breath, tight chilling stillness",
        "slow": True,
        "target_peak": 0.84,
    },
    "anger_roar": {
        "acting_en": "raw, hoarse, desperate protective roar pushed from the chest with fierce defiance",
        "breath_en": "sharp desperate inhale driving strained high-intensity vocal cords",
        "slow": False,
        "target_peak": 0.88,
    },
}

DEFAULT_MASTER_AUDITION = "其实吧，这件事也没你想的那么复杂，先坐下来慢慢聊，总归能理清楚的。"


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def estimate_frames(text_zh: str, slow: bool = False) -> tuple[int, float]:
    clean_chars = len(PUNCT_RE.sub("", text_zh))
    if clean_chars <= 4:
        est_sec = 3.0
    elif slow:
        est_sec = max(3.2, clean_chars / 2.9 + 1.2)
    else:
        est_sec = max(3.0, clean_chars / 3.4 + 1.1)
    est_sec = min(12.5, max(3.0, est_sec))
    raw = max(73, round(est_sec * 24))
    rem = (5 - (raw % 17)) % 17
    frames = raw + rem
    return frames, round(frames / 24.0, 2)


def assert_no_cjk_outside_d(prompt: str) -> None:
    stripped = re.sub(r"<d>.*?</d>", "", prompt, flags=re.DOTALL)
    leaks = CJK_RE.findall(stripped)
    if leaks:
        sample = "".join(leaks[:16])
        raise ValueError(
            f"检测到 <d> 标签外存在中文字符（模型可能放声朗读注释）: '{sample}'。请改为纯英文表演描述。"
        )


def load_character_voice(root: Path, slug: str) -> tuple[dict[str, Any], dict[str, Any]]:
    card_path = root / "characters" / slug / "prompts.json"
    if not card_path.exists():
        raise SystemExit(f"找不到角色卡: {card_path}")
    card = load_json(card_path)
    vc = card.get("voice_casting")
    if not isinstance(vc, dict):
        raise SystemExit(f"角色卡 {slug} 缺少 voice_casting 字段")
    return card, vc


def cmd_audit(args: argparse.Namespace) -> None:
    root = Path(args.root)
    chars_dir = root / "characters"
    rows: list[dict[str, Any]] = []
    required = ["character_slug", "name", "voice_profile_zh", "emotion_modes", "minimax_voice_anchor_en", "tts_guidance_en"]

    for p in sorted(chars_dir.glob("*/prompts.json")):
        slug = p.parent.name
        d = load_json(p)
        vc = d.get("voice_casting") or {}
        missing = [k for k in required if not vc.get(k)]
        # Also verify minimax_voice_anchor_en does not accidentally contain CJK characters
        cjk_anchor = bool(CJK_RE.search(str(vc.get("minimax_voice_anchor_en", ""))))
        master_wav = p.parent / "voice" / "voice-master.wav"
        native_cfg = vc.get("voice_master_native") if isinstance(vc.get("voice_master_native"), dict) else {}
        native_wav = (root / native_cfg["master_file"]) if native_cfg.get("master_file") else None
        has_deep = all(bool(vc.get(k)) for k in ("speech_habits_zh", "breath_and_phrasing_zh", "emotion_profiles"))
        rows.append(
            {
                "slug": slug,
                "name": d.get("name", slug),
                "missing": missing,
                "cjk_anchor": cjk_anchor,
                "emotion_count": len(vc.get("emotion_modes", [])),
                "has_deep_profile": has_deep,
                "has_master_wav": master_wav.exists(),
                "has_native_master_wav": bool(native_wav and native_wav.exists()),
            }
        )

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return

    bad = [r for r in rows if r["missing"] or r["cjk_anchor"]]
    deep_ready = sum(1 for r in rows if r["has_deep_profile"])
    master_ready = sum(1 for r in rows if r["has_master_wav"])
    native_ready = sum(1 for r in rows if r["has_native_master_wav"])
    print(
        f"声线资产全库体检 ({len(rows)} 角色) | 基准字段完整: {len(rows) - len(bad)}/{len(rows)} | "
        f"深度习惯/气口拆解: {deep_ready}/{len(rows)} | 中性中文母版: {master_ready}/{len(rows)} | 本土语母版: {native_ready}/{len(rows)}"
    )
    if bad:
        print("\n需修复基础字段或英文锚点污染的角色:")
        for r in bad:
            print(f"  - {r['slug']} ({r['name']}): missing={r['missing']}, cjk_in_anchor={r['cjk_anchor']}")
    else:
        print("基础 10 项 voice_casting 字段与纯英文锚点检查全部通过。")


def build_h3_studio_prompt(
    *,
    anchor_en: str,
    acting_en: str,
    breath_en: str,
    spoken_text: str,
    use_ref: bool,
) -> str:
    ref_clause = (
        " matching the exact vocal timbre, tone, pitch, and speaker identity of <Audio 1>"
        if use_ref
        else ""
    )
    cue_part = f"{acting_en}; {breath_en}" if breath_en else acting_en
    prompt = (
        "integrated_multimodal_description:\n"
        f"[Shot 1] Static close-up inside a dark, completely silent soundproof studio voice-acting booth. "
        f"{anchor_en.rstrip('.')}{ref_clause} speaks directly into a condenser studio microphone with pop filter, "
        f"delivering one Mandarin Chinese line with natural, expressive film voice acting ({cue_part}): "
        f"<d>{spoken_text.strip()}</d> Speak only the words inside the dialogue tags and nothing else. "
        "After finishing this exact line, the speaker closes their mouth and remains completely silent for the rest of the clip.\n\n"
        "overall_soundscape:\n"
        "Ultra-clean, completely dry soundproof studio vocal recording. Crystal-clear close-mic human speech only, "
        "preserving natural breath, emotional inflection, and vocal micro-dynamics, with zero room echo, zero footsteps, "
        "zero crowd noise, and zero background ambient noise.\n\n"
        "non_diegetic_music:\n"
        "Strictly silent. No background music, no score, no musical instruments, and no sound effects of any kind. "
        "Isolated dry vocal performance only."
    )
    assert_no_cjk_outside_d(prompt)
    return prompt


def cmd_master_prompt(args: argparse.Namespace) -> None:
    root = Path(args.root)
    card, vc = load_character_voice(root, args.slug)
    anchor_en = vc.get("minimax_voice_anchor_en") or vc.get("tts_guidance_en") or ""
    if not anchor_en:
        raise SystemExit(f"角色 {args.slug} 缺少英文声学锚点 minimax_voice_anchor_en")

    audition = (args.audition_text or vc.get("voice_master_audition_zh") or DEFAULT_MASTER_AUDITION).strip()
    master_info = vc.get("voice_master") if isinstance(vc.get("voice_master"), dict) else {}
    acting_en = (
        master_info.get("master_acting_en")
        or EMOTION_ACTING_PRESETS["neutral_mask"]["acting_en"]
    )
    breath_en = EMOTION_ACTING_PRESETS["neutral_mask"]["breath_en"]

    prompt = build_h3_studio_prompt(
        anchor_en=anchor_en,
        acting_en=acting_en,
        breath_en=breath_en,
        spoken_text=audition,
        use_ref=False,
    )
    frames, sec = estimate_frames(audition, slow=False)
    out_obj = {
        "slug": args.slug,
        "name": card.get("name", args.slug),
        "target_master_path": f"characters/{args.slug}/voice/voice-master.wav",
        "audition_text_zh": audition,
        "frames_24fps": frames,
        "approx_clip_sec": sec,
        "workflow_node": "MiniMaxH3ImageToVideo (no <Audio 1> for initial master)",
        "prompt": prompt,
    }
    if args.json:
        print(json.dumps(out_obj, ensure_ascii=False, indent=2))
    else:
        print(f"=== {out_obj['slug']} ({out_obj['name']}) 中性声线母版配方 ===")
        print(f"目标输出: {out_obj['target_master_path']} | 建议帧数: {frames} (~{sec:.2f}s @ 24fps)")
        print(f"角色声线简述: {vc.get('voice_profile_zh', '')}")
        print("\n" + prompt)


def cmd_line_prompt(args: argparse.Namespace) -> None:
    root = Path(args.root)
    card, vc = load_character_voice(root, args.slug)
    anchor_en = vc.get("minimax_voice_anchor_en") or vc.get("tts_guidance_en") or ""
    if not anchor_en:
        raise SystemExit(f"角色 {args.slug} 缺少 minimax_voice_anchor_en")

    emo = args.emotion
    emo_profiles = vc.get("emotion_profiles") if isinstance(vc.get("emotion_profiles"), dict) else {}
    custom = emo_profiles.get(emo) if isinstance(emo_profiles.get(emo), dict) else {}
    preset = EMOTION_ACTING_PRESETS.get(emo, EMOTION_ACTING_PRESETS["neutral_mask"])

    acting_en = args.acting_en or custom.get("acting_en") or preset["acting_en"]
    breath_en = args.breath_cue or custom.get("breath_cue_en") or preset["breath_en"]
    slow = bool(preset.get("slow", False))
    target_peak = float(custom.get("target_peak", preset.get("target_peak", 0.80)))

    spoken = args.text.strip()
    if CJK_RE.search(acting_en) or CJK_RE.search(breath_en):
        raise SystemExit("acting_en 与 breath_cue 必须为纯英文，禁止在 <d> 外夹带中文字符。")

    prompt = build_h3_studio_prompt(
        anchor_en=anchor_en,
        acting_en=acting_en,
        breath_en=breath_en,
        spoken_text=spoken,
        use_ref=args.use_ref,
    )
    frames, sec = estimate_frames(spoken, slow=slow)
    master_path = root / "characters" / args.slug / "voice" / "voice-master.wav"
    out_obj = {
        "slug": args.slug,
        "name": card.get("name", args.slug),
        "emotion": emo,
        "use_ref_audio": args.use_ref,
        "master_wav_exists": master_path.exists(),
        "frames_24fps": frames,
        "approx_clip_sec": sec,
        "stage_d_target_peak": target_peak,
        "prompt": prompt,
    }
    if args.json:
        print(json.dumps(out_obj, ensure_ascii=False, indent=2))
    else:
        print(
            f"=== {args.slug} [{emo}] | frames={frames} (~{sec:.2f}s) | "
            f"Stage D peak={target_peak:.2f} | <Audio 1>={'ON' if args.use_ref else 'OFF'} ==="
        )
        print(prompt)


def measure_wav(wav_path: Path, text_zh: str | None = None) -> dict[str, Any]:
    with wave.open(str(wav_path), "rb") as wf:
        ch = wf.getnchannels()
        sw = wf.getsampwidth()
        sr = wf.getframerate()
        n = wf.getnframes()
        raw = wf.readframes(n)

    arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        arr = arr.reshape(-1, ch).mean(axis=1)
    dur = n / float(sr) if sr > 0 else 0.0
    peak = float(np.max(np.abs(arr))) if len(arr) else 0.0
    rms = float(np.sqrt(np.mean(arr * arr))) if len(arr) else 0.0
    peak_db = 20.0 * math.log10(peak + 1e-9)
    rms_db = 20.0 * math.log10(rms + 1e-9)
    clipped = int(np.sum(np.abs(arr) >= 0.999))

    cps: float | None = None
    clean_chars: int | None = None
    if text_zh is not None:
        clean_chars = len(PUNCT_RE.sub("", text_zh))
        cps = round(clean_chars / dur, 2) if dur > 0 else 999.0

    issues: list[str] = []
    status = "PASS"
    if sr != 24000 or ch != 1 or sw != 2:
        issues.append(f"format={sr}Hz/{ch}ch/{sw*8}bit")
        status = "WARN"
    if dur < 0.30 or peak < 0.006:
        issues.append(f"too_short_or_silent(dur={dur:.2f}s,peak={peak_db:.1f}dBFS)")
        status = "FAIL"
    elif clipped > 5:
        issues.append(f"clipping({clipped})")
        status = "FAIL"

    if cps is not None and clean_chars is not None:
        if clean_chars >= 6 and cps > 8.5:
            issues.append(f"truncated_high_cps({cps})")
            status = "FAIL"
        elif clean_chars >= 5 and cps < 1.1:
            issues.append(f"hallucinated_low_cps({cps})")
            status = "FAIL"
        elif clean_chars >= 5 and (cps > 6.2 or cps < 1.8):
            issues.append(f"pace_borderline({cps}cps)")
            if status == "PASS":
                status = "WARN"

    return {
        "file": wav_path.name,
        "status": status,
        "dur_sec": round(dur, 2),
        "peak_dbfs": round(peak_db, 1),
        "rms_dbfs": round(rms_db, 1),
        "clipped": clipped,
        "clean_chars": clean_chars,
        "cps": cps,
        "issues": issues,
    }


def cmd_qc(args: argparse.Namespace) -> None:
    target = Path(args.target)
    if not target.exists():
        raise SystemExit(f"找不到检测目标: {target}")
    wavs = [target] if target.is_file() else sorted(target.glob("*.wav"))
    if not wavs:
        raise SystemExit(f"目录内没有 .wav 文件: {target}")

    text_by_file: dict[str, str] = {}
    if args.dialogue_json:
        d = load_json(Path(args.dialogue_json))
        for item in d.get("lines", []):
            fname = Path(item.get("audio_file", "")).name
            if fname:
                text_by_file[fname] = item.get("text_zh", "")

    results = [measure_wav(w, text_by_file.get(w.name)) for w in wavs]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return

    counts = {"PASS": 0, "WARN": 0, "FAIL": 0}
    for r in results:
        counts[r["status"]] += 1
    print(
        f"音频质检完成: {len(results)} 个文件 | PASS={counts['PASS']} | WARN={counts['WARN']} | FAIL={counts['FAIL']}"
    )
    flagged = [r for r in results if r["status"] != "PASS"]
    if flagged:
        print("\n异常或提醒项:")
        for r in flagged:
            print(
                f"  [{r['status']}] {r['file']} | dur={r['dur_sec']}s | peak={r['peak_dbfs']}dBFS | "
                f"cps={r['cps']} | {','.join(r['issues'])}"
            )
    else:
        peaks = [r["peak_dbfs"] for r in results]
        durs = [r["dur_sec"] for r in results]
        print(
            f"全部通过 | 时长范围: {min(durs):.2f}s - {max(durs):.2f}s | "
            f"动态峰值范围: {min(peaks):.1f} dBFS - {max(peaks):.1f} dBFS"
        )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="龙族角色专属音色与配音质检工具")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_audit = sub.add_parser("audit", help="全库 49 角色声线档案体检")
    p_audit.add_argument("--root", default=str(DEFAULT_ROOT), help="仓库根目录")
    p_audit.add_argument("--json", action="store_true", help="输出 JSON")

    p_master = sub.add_parser("master-prompt", help="编译角色中性声线母版提示词")
    p_master.add_argument("--root", default=str(DEFAULT_ROOT), help="仓库根目录")
    p_master.add_argument("--slug", required=True, help="角色 slug，例如 lu-mingfei")
    p_master.add_argument("--audition-text", default=None, help="自定义中性试音文本（20–32字）")
    p_master.add_argument("--json", action="store_true", help="输出 JSON")

    p_line = sub.add_parser("line-prompt", help="按角色与情绪编译 MiniMax-H3 对白提示词")
    p_line.add_argument("--root", default=str(DEFAULT_ROOT), help="仓库根目录")
    p_line.add_argument("--slug", required=True, help="角色 slug")
    p_line.add_argument("--emotion", required=True, help="情绪模式 key，如 humiliated_numb")
    p_line.add_argument("--text", required=True, help="唯一念出的中文台词")
    p_line.add_argument("--use-ref", action="store_true", help="是否挂载 <Audio 1> 母版音色锁")
    p_line.add_argument("--acting-en", default=None, help="覆盖英文演技指导（仅允许英文）")
    p_line.add_argument("--breath-cue", default=None, help="覆盖英文气口呼吸指导（仅允许英文）")
    p_line.add_argument("--json", action="store_true", help="输出 JSON")

    p_qc = sub.add_parser("qc", help="对单个 WAV 或目录做音频量化质检")
    p_qc.add_argument("target", help="WAV 文件或目录路径")
    p_qc.add_argument("--dialogue-json", default=None, help="关联 dialogue-lines.json 以核验字速")
    p_qc.add_argument("--json", action="store_true", help="输出 JSON")

    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if args.cmd == "audit":
        cmd_audit(args)
    elif args.cmd == "master-prompt":
        cmd_master_prompt(args)
    elif args.cmd == "line-prompt":
        cmd_line_prompt(args)
    elif args.cmd == "qc":
        cmd_qc(args)


if __name__ == "__main__":
    main()
