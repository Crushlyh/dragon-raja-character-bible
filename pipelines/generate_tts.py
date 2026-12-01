# -*- coding: utf-8 -*-
"""Synthesize episode character voice lines with MiniMax-H3 (Colab ComfyUI) or edge-tts + ffmpeg FX,
calibrate timing, and mix the voice master track.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import mimetypes
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import wave
from pathlib import Path
from typing import Any

import imageio_ffmpeg
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RAW_DIR = ROOT / "output" / "tts_raw"

PUNCT_RE = re.compile(r"[\s，。？！、：；“”‘’（）《》…—\-\.,!?\"'\n]")
SAMPLE_RATE = 24000

PREFERRED_CLIP = [
    "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",
    "qwen3vl_32b_minimax_h3_int8_convrot.safetensors",
    "qwen3vl_32b_minimax_h3_bf16.safetensors",
]
PREFERRED_VIDEO_UNET = [
    "minimax_h3_fl2va_pruned_int8_convrot.safetensors",
    "minimax_h3_fl2va_pruned_fp8_scaled.safetensors",
    "minimax_h3_fl2va_pruned_w6a8.safetensors",
    "minimax_h3_fl2va_int8_convrot.safetensors",
    "minimax_h3_fl2va_pruned_bf16.safetensors",
    "minimax_h3_fl2va_bf16.safetensors",
]
PREFERRED_VIDEO_VAE = [
    "minimax_h3_video_vae_int8_convrot.safetensors",
    "minimax_h3_video_vae_fp16.safetensors",
]
PREFERRED_AUDIO_VAE = [
    "minimax_h3_audio_vae_fp32.safetensors",
]
PREFERRED_TURBO_LORA = [
    "minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors",
    "minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors",
]

# Legacy edge-tts voice map
VOICE_MAP: dict[str, tuple[str, dict[str, tuple[str, str]]]] = {
    "lu-mingfei": (
        "zh-CN-YunxiNeural",
        {
            "self_deprecating_comic": ("+8%", "+0Hz"),
            "humiliated_numb": ("-4%", "-4Hz"),
            "quiet_vulnerable": ("-6%", "-3Hz"),
            "resolving_calm": ("-2%", "-2Hz"),
        },
    ),
    "chen-motong-nono": (
        "zh-CN-XiaoyiNeural",
        {
            "icy_commanding": ("+0%", "-2Hz"),
            "playful_teasing": ("+8%", "+2Hz"),
            "cool_butler_polite": ("-2%", "-3Hz"),
            "soft_lonely": ("-6%", "-1Hz"),
        },
    ),
    "chen-wenwen": (
        "zh-CN-XiaoxiaoNeural",
        {
            "gentle_literary": ("-4%", "+1Hz"),
            "shy_whisper": ("-8%", "+2Hz"),
        },
    ),
    "zhao-menghua": (
        "zh-CN-YunyangNeural",
        {
            "stage_charismatic": ("+2%", "+0Hz"),
            "smug_casual": ("+4%", "-1Hz"),
        },
    ),
    "su-xiaoqiang": (
        "zh-CN-XiaoxiaoNeural",
        {
            "brash_mocking": ("+10%", "+5Hz"),
            "heartbroken_sobbing": ("+0%", "+6Hz"),
        },
    ),
    "guderian": (
        "zh-CN-YunjianNeural",
        {
            "overjoyed_urgent": ("+10%", "-6Hz"),
            "eager_eccentric": ("+6%", "-5Hz"),
        },
    ),
    "eva-norma": (
        "zh-CN-XiaoxiaoNeural",
        {
            "calm_concierge_ai": ("+0%", "-4Hz"),
        },
    ),
    "projectionist-uncle": (
        "zh-CN-YunjianNeural",
        {
            "boastful_casual": ("+6%", "-2Hz"),
        },
    ),
    "xu-yanyan": (
        "zh-CN-YunxiaNeural",
        {
            "innocent_matter_of_fact": ("+4%", "-2Hz"),
            "panicked_whisper": ("+10%", "+0Hz"),
        },
    ),
    "classmate-boys": (
        "zh-CN-YunxiaNeural",
        {
            "cheering_crowd": ("+10%", "+2Hz"),
            "mocking_laughter": ("+8%", "+2Hz"),
        },
    ),
    "carrier-voice": (
        "zh-CN-XiaoxiaoNeural",
        {
            "telecom_automated": ("+2%", "+0Hz"),
        },
    ),
    "narrator": (
        "zh-CN-YunjianNeural",
        {
            "epic_ominous": ("-6%", "-8Hz"),
            "calm_reflective": ("-4%", "-6Hz"),
        },
    ),
}

# MiniMax-H3 consistent voice anchors & deterministic speaker base seeds
CHARACTER_VOICE_ANCHORS: dict[str, tuple[str, int]] = {
    "lu-mingfei": (
        "An 18-year-old slender Chinese teenage boy with a youthful, slightly raspy, lazy everyday Mandarin male voice in a mid-tenor register",
        102400,
    ),
    "chen-motong-nono": (
        "A 20-year-old Chinese young woman with a bright, crisp, sharp, charismatic Mandarin alto-soprano voice full of playful edge and confidence",
        204800,
    ),
    "chen-wenwen": (
        "An 18-year-old Chinese high school girl with a very soft, delicate, breathy, gentle Mandarin soprano voice",
        307200,
    ),
    "zhao-menghua": (
        "An 18-year-old polished, athletic Chinese high school boy with a resonant, confident, bright baritone-tenor Mandarin voice",
        409600,
    ),
    "su-xiaoqiang": (
        "An 18-year-old spirited Chinese high school girl with a sharp, crisp, expressive Mandarin soprano voice",
        512000,
    ),
    "guderian": (
        "A warm, eccentric, resonant 55-year-old male professor speaking fluent Mandarin with a dramatic, animated theatrical cadence",
        614400,
    ),
    "eva-norma": (
        "A poised, crystal-clear, ultra-calm young woman concierge AI with immaculate standard Mandarin diction and poised neutral warmth",
        716800,
    ),
    "projectionist-uncle": (
        "A rugged, hearty 48-year-old Chinese middle-aged man with a gruff, casual, boastful earthy Mandarin baritone voice",
        819200,
    ),
    "xu-yanyan": (
        "An 18-year-old chubby Chinese teenage boy with a rounded, earnest, slightly breathless Mandarin young male voice",
        921600,
    ),
    "classmate-boys": (
        "A group of lively 18-year-old Chinese high school boys speaking and shouting teasingly in energetic overlapping youthful Mandarin voices",
        1024000,
    ),
    "carrier-voice": (
        "A standard automated female Chinese telecom prompt voice with crisp, polite, completely even neutral Mandarin cadence",
        1126400,
    ),
    "narrator": (
        "A 35-year-old Chinese male cinematic trailer narrator with a deep, warm, resonant baritone Mandarin voice and measured dramatic pacing",
        1228800,
    ),
}

EMOTION_ACTING_EN: dict[str, str] = {
    "self_deprecating_comic": "fast, relaxed, self-deprecating comic inner banter with lively micro-pauses, wry sighing inflection, and expressive youthful timing",
    "humiliated_numb": "hollow, numb, cold, restrained voice drained of energy, slow dry articulation with quiet bitterness",
    "quiet_vulnerable": "hushed, tender, quietly aching breathy voice dropping softly at the end of phrases",
    "resolving_calm": "steady, deeply sincere, quiet resolve with a faint vulnerable tremor beneath calm composure",
    "icy_commanding": "icy, crystal-clear, commanding authority projecting effortlessly across a hall with sharp poised pauses",
    "playful_teasing": "mischievous, teasing, smiling voice with brisk playful cadence and sly inflection",
    "cool_butler_polite": "impeccably polite, aristocratic, detached courtesy hiding icy aloofness",
    "soft_lonely": "unexpectedly gentle, understated, faintly wistful tone dropping quiet and solitary",
    "gentle_literary": "soft, gentle, poetic maiden cadence with polite emotional distance",
    "shy_whisper": "tiny, shy, breathless girlish whisper barely above a murmur, tender and hesitant",
    "stage_charismatic": "confident, charismatic, full-voiced stage projection brimming with romantic assurance",
    "smug_casual": "relaxed polite conversational tone carrying subtle self-satisfied superiority",
    "brash_mocking": "loud, sharp, teasing laughter and cocky spoiled-heiress mockery",
    "heartbroken_sobbing": "sudden raw heartbroken feminine burst into genuine choking tears and sobbing",
    "overjoyed_urgent": "breathless, urgent, overjoyed excitement spilling out rapidly in relief",
    "eager_eccentric": "animated, enthusiastic, slightly eccentric professorial energy",
    "calm_concierge_ai": "smooth, precise, ultra-calm high-tech female concierge AI announcement",
    "boastful_casual": "hearty, confident, chest-thumping streetwise assurance",
    "innocent_matter_of_fact": "earnest, straightforward, naive matter-of-fact teenage delivery",
    "panicked_whisper": "urgent, hushed, anxious stage whisper nudging someone quickly",
    "cheering_crowd": "rowdy, playful teenage classmates shouting and heckling cheerfully",
    "mocking_laughter": "teasing youthful mockery and chuckles",
    "telecom_automated": "clean, neutral, standardized female automated telecom service announcement",
    "epic_ominous": "solemn, fate-laden cinematic trailer narration with deliberate measured pauses and gravitas",
    "calm_reflective": "quiet, reflective storytelling tone with warm restraint",
}

SLOW_EMOTIONS = {
    "quiet_vulnerable",
    "humiliated_numb",
    "soft_lonely",
    "shy_whisper",
    "epic_ominous",
    "resolving_calm",
}

TARGET_PEAK_BY_EMOTION: dict[str, float] = {
    "shy_whisper": 0.40,
    "panicked_whisper": 0.44,
    "humiliated_numb": 0.58,
    "quiet_vulnerable": 0.58,
    "soft_lonely": 0.60,
    "icy_commanding": 0.88,
    "brash_mocking": 0.88,
    "heartbroken_sobbing": 0.86,
    "cheering_crowd": 0.86,
    "epic_ominous": 0.86,
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_wav_info(wav_path: Path) -> tuple[np.ndarray, float]:
    with wave.open(str(wav_path), "rb") as wf:
        n_frames = wf.getnframes()
        sr = wf.getframerate()
        raw = wf.readframes(n_frames)
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    return samples, n_frames / float(sr)


def write_wav_pcm16(wav_path: Path, samples: np.ndarray, sr: int = SAMPLE_RATE) -> None:
    clipped = np.clip(samples, -0.99, 0.99)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def build_filter_chain(line: dict) -> str:
    filters: list[str] = []
    dtype = line.get("delivery_type", "")
    lid = line.get("line_id", "")
    if dtype == "phone_fx":
        filters.append("highpass=f=300,lowpass=f=3000,acompressor=threshold=-18dB:ratio=4")
    elif dtype == "ai_system":
        filters.append("highpass=f=120,aecho=0.8:0.88:28|55:0.16|0.10")
    else:
        filters.append("highpass=f=65")
        if dtype in ("os", "vo"):
            filters.append("equalizer=f=180:t=q:w=1.2:g=2.0")
        if lid == "L004":
            filters.append("aecho=0.8:0.85:22:0.14")
    return ",".join(filters) if filters else "anull"


def load_character_voice_casting(slug: str) -> dict[str, Any]:
    card_path = ROOT / "characters" / slug / "prompts.json"
    if not card_path.is_file():
        return {}
    try:
        data = load_json(card_path)
        vc = data.get("voice_casting")
        return vc if isinstance(vc, dict) else {}
    except Exception:
        return {}


def target_peak_for_line(line: dict) -> float:
    dtype = line.get("delivery_type", "")
    emo = line.get("emotion_mode", "")
    slug = line.get("speaker_slug", "")
    if dtype == "phone_fx":
        return 0.62
    if dtype == "ai_system":
        return 0.72
    if emo in TARGET_PEAK_BY_EMOTION:
        return TARGET_PEAK_BY_EMOTION[emo]
    vc = load_character_voice_casting(slug)
    ep = (vc.get("emotion_profiles") or {}).get(emo)
    if isinstance(ep, dict) and ep.get("target_peak") is not None:
        return float(ep["target_peak"])
    if dtype in ("os", "vo"):
        return 0.68
    return 0.80


def trim_edges_numpy(samples: np.ndarray, sr: int = SAMPLE_RATE, vad_mode: bool = True) -> np.ndarray:
    """Trim leading and trailing silence/floor noise while preserving all internal pauses."""
    if len(samples) == 0:
        return samples
    if not vad_mode or len(samples) < int(0.06 * sr):
        thresh = 0.005
        active = np.where(np.abs(samples) > thresh)[0]
        if len(active) == 0:
            return samples
        start = max(0, int(active[0]) - int(0.03 * sr))
        end = min(len(samples), int(active[-1]) + int(0.08 * sr))
        return samples[start:end]

    win = max(1, int(0.02 * sr))
    hop = max(1, int(0.01 * sr))
    rms_vals: list[float] = []
    starts: list[int] = []
    for idx in range(0, len(samples) - win + 1, hop):
        seg = samples[idx : idx + win]
        rms_vals.append(float(np.sqrt(np.mean(seg * seg))))
        starts.append(idx)
    if not rms_vals:
        return samples

    rms_arr = np.array(rms_vals, dtype=np.float32)
    rms_95 = float(np.percentile(rms_arr, 95))
    thresh = max(0.008, 0.06 * rms_95)
    active_frames = np.where(rms_arr > thresh)[0]
    if len(active_frames) == 0:
        active = np.where(np.abs(samples) > 0.005)[0]
        if len(active) == 0:
            return samples
        start = max(0, int(active[0]) - int(0.03 * sr))
        end = min(len(samples), int(active[-1]) + int(0.08 * sr))
        return samples[start:end]

    start = max(0, starts[int(active_frames[0])] - int(0.04 * sr))
    end = min(len(samples), starts[int(active_frames[-1])] + win + int(0.10 * sr))
    trimmed = samples[start:end].copy()

    fade_in = min(int(0.025 * sr), len(trimmed) // 4)
    fade_out = min(int(0.060 * sr), len(trimmed) // 4)
    if fade_in > 1:
        trimmed[:fade_in] *= np.linspace(0.0, 1.0, fade_in, dtype=np.float32)
    if fade_out > 1:
        trimmed[-fade_out:] *= np.linspace(1.0, 0.0, fade_out, dtype=np.float32)
    return trimmed


def transcode_to_wav(
    ffmpeg_exe: str,
    src_audio_path: Path,
    wav_path: Path,
    line: dict,
    vad_trim: bool = True,
) -> float:
    fchain = build_filter_chain(line)
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg_exe,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(src_audio_path),
        "-af",
        fchain,
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        "1",
        "-c:a",
        "pcm_s16le",
        str(wav_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg failed for {line['line_id']}: {res.stderr}")
    if wav_path.exists() and wav_path.stat().st_size > 2000:
        samples, _ = read_wav_info(wav_path)
        samples = trim_edges_numpy(samples, SAMPLE_RATE, vad_mode=vad_trim)
        dur = len(samples) / float(SAMPLE_RATE)
        if dur >= 0.2:
            peak = float(np.max(np.abs(samples))) if len(samples) else 0.0
            if peak > 1e-4:
                target_peak = target_peak_for_line(line)
                gain = min(target_peak / peak, 10.0)
                samples = samples * gain
            write_wav_pcm16(wav_path, samples, SAMPLE_RATE)
            return dur
    raise RuntimeError(f"Generated WAV too short or empty for {line['line_id']}")


# ---------------------------------------------------------------------------
# MiniMax-H3 (Colab ComfyUI FL2VA Audio-Only Synthesis)
# ---------------------------------------------------------------------------

def resolve_comfy_url(cli_url: str | None, url_file: str | None = None) -> str:
    url = cli_url or os.environ.get("COMFYUI_URL")
    if not url and url_file:
        uf = Path(url_file)
        if uf.is_file():
            url = uf.read_text(encoding="utf-8").strip()
    if not url:
        raise SystemExit(
            "未配置 Colab ComfyUI 地址。请设置 --comfy-url、--url-file 或环境变量 COMFYUI_URL。"
        )
    return url.rstrip("/")


def http_json(url: str, data: dict | None = None, timeout: int = 60) -> Any:
    headers = {"User-Agent": "dragonraja-minimax-h3-tts/1.0"}
    body = None
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers)
    last_err: Exception | None = None
    for attempt in range(1, 5):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", errors="replace")
            if e.code in (502, 503, 504) and attempt < 4:
                time.sleep(1.5 * attempt)
                continue
            raise RuntimeError(f"HTTP {e.code} 请求失败 ({url}): {detail[:800]}") from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            last_err = e
            if attempt < 4:
                time.sleep(1.5 * attempt)
                continue
            raise RuntimeError(f"无法连接到 {url}: {e}") from e
    raise RuntimeError(f"无法连接到 {url}: {last_err}")


def download_bytes(url: str, timeout: int = 180) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "dragonraja-minimax-h3-tts/1.0"})
    for attempt in range(1, 5):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if attempt < 4:
                time.sleep(1.5 * attempt)
                continue
            raise
    raise RuntimeError(f"Download failed: {url}")


def upload_audio_to_comfy(base_url: str, audio_path: Path) -> str:
    """Upload audio clip to ComfyUI input folder so LoadAudio can reference it."""
    if not audio_path.is_file():
        raise FileNotFoundError(f"找不到音频文件: {audio_path}")
    boundary = f"----AntigravityAudioBoundary{uuid.uuid4().hex}"
    mime = mimetypes.guess_type(audio_path.name)[0] or "audio/mpeg"
    file_bytes = audio_path.read_bytes()
    parts = [
        (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="image"; filename="{audio_path.name}"\r\n'
            f"Content-Type: {mime}\r\n\r\n"
        ).encode("utf-8"),
        file_bytes,
        (
            f"\r\n--{boundary}\r\n"
            f'Content-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'
            f"--{boundary}--\r\n"
        ).encode("utf-8"),
    ]
    payload = b"".join(parts)
    req = urllib.request.Request(
        f"{base_url}/upload/image",
        data=payload,
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "User-Agent": "dragonraja-minimax-h3-tts/1.0",
        },
    )
    last_err: Exception | None = None
    for attempt in range(1, 5):
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                res = json.loads(resp.read().decode("utf-8"))
            name = res.get("name")
            subfolder = res.get("subfolder")
            return f"{subfolder}/{name}" if subfolder else name
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", errors="replace")
            if e.code in (502, 503, 504) and attempt < 4:
                time.sleep(1.5 * attempt)
                continue
            raise RuntimeError(f"HTTP {e.code} 上传音频失败 ({base_url}/upload/image): {detail[:800]}") from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            last_err = e
            if attempt < 4:
                time.sleep(1.5 * attempt)
                continue
            raise RuntimeError(f"上传音频到 {base_url} 失败: {e}") from e
    raise RuntimeError(f"上传音频到 {base_url} 失败: {last_err}")


def get_combo_options(base_url: str, node_type: str, input_name: str) -> list[str]:
    info = http_json(f"{base_url}/object_info/{urllib.parse.quote(node_type)}", timeout=30)
    node = info.get(node_type, {})
    req_inputs = node.get("input", {}).get("required", {})
    spec = req_inputs.get(input_name)
    if isinstance(spec, list) and spec:
        first = spec[0]
        if isinstance(first, list):
            return [str(x) for x in first]
        if isinstance(first, str) and first == "COMBO" and len(spec) > 1 and isinstance(spec[1], dict):
            return [str(x) for x in spec[1].get("options", [])]
    return []


def pick_model(available: list[str], preferred: list[str], fallback_substr: str) -> str:
    for p in preferred:
        if p in available:
            return p
    for item in available:
        if fallback_substr.lower() in item.lower():
            return item
    return preferred[0]


def discover_h3_models(base_url: str) -> dict[str, str]:
    unets = get_combo_options(base_url, "UNETLoader", "unet_name")
    clips = get_combo_options(base_url, "CLIPLoader", "clip_name")
    vaes = get_combo_options(base_url, "VAELoader", "vae_name")
    loras = get_combo_options(base_url, "LoraLoaderModelOnly", "lora_name")
    return {
        "unet": pick_model(unets, PREFERRED_VIDEO_UNET, "minimax_h3_fl2va"),
        "clip": pick_model(clips, PREFERRED_CLIP, "minimax_h3"),
        "video_vae": pick_model(vaes, PREFERRED_VIDEO_VAE, "minimax_h3_video_vae"),
        "audio_vae": pick_model(vaes, PREFERRED_AUDIO_VAE, "minimax_h3_audio_vae"),
        "turbo_lora": pick_model(loras, PREFERRED_TURBO_LORA, "minimax_h3_fl2v_turbo"),
        "lora_available": ",".join(loras),
    }


def estimate_h3_frames(line: dict) -> tuple[int, float]:
    clean_chars = len(PUNCT_RE.sub("", line["text_zh"]))
    emo = line.get("emotion_mode", "")
    if line.get("line_id") == "L018":
        est_sec = 3.0
    elif clean_chars <= 4:
        est_sec = 3.0
    elif emo in SLOW_EMOTIONS:
        est_sec = max(3.2, clean_chars / 2.9 + 1.2)
    else:
        est_sec = max(3.0, clean_chars / 3.4 + 1.1)
    est_sec = min(11.5, max(3.0, est_sec))
    raw = max(73, round(est_sec * 24))
    rem = (5 - (raw % 17)) % 17
    frames = raw + rem
    return frames, frames / 24.0


def build_minimax_h3_prompt(line: dict, use_ref_audio: bool = False) -> str:
    lid = line["line_id"]
    slug = line["speaker_slug"]
    emo = line["emotion_mode"]
    vc = load_character_voice_casting(slug)
    fallback_anchor, _ = CHARACTER_VOICE_ANCHORS.get(slug, ("", 100000))
    voice_anchor = str(vc.get("minimax_voice_anchor_en") or fallback_anchor).rstrip(".")
    ep = (vc.get("emotion_profiles") or {}).get(emo)
    if isinstance(ep, dict) and ep.get("acting_en"):
        acting_en = str(ep["acting_en"])
        breath_en = str(ep.get("breath_cue_en") or "").strip()
        if breath_en:
            acting_en = f"{acting_en}; {breath_en}"
    else:
        acting_en = EMOTION_ACTING_EN.get(emo, "natural expressive film voice acting")
    spoken_text = line["text_zh"].strip()

    ref_clause = (
        " matching the exact vocal timbre, tone, pitch, and speaker identity of <Audio 1>"
        if use_ref_audio
        else ""
    )

    if lid == "L018":
        spoken_text = "呜……呜呜……"
        acting_en = (
            "sudden raw heartbroken teenage girl bursting straight into choked crying and soft genuine tears, "
            "sniffles and involuntary sobbing breaths while covering her face"
        )
    elif lid == "L022":
        acting_en = (
            "two or three Chinese teenage boys shouting together enthusiastically across an auditorium, playful teasing commotion"
        )

    prompt = (
        "integrated_multimodal_description:\n"
        f"[Shot 1] Static close-up inside a dark, completely silent soundproof studio voice-acting booth. "
        f"{voice_anchor}{ref_clause} speaks directly into a condenser studio microphone with pop filter, "
        f"delivering one Mandarin Chinese line with natural, expressive film voice acting ({acting_en}): "
        f"<d>{spoken_text}</d> Speak only the words inside the dialogue tags and nothing else. "
        "After finishing this exact line, the speaker closes their mouth and remains completely silent for the rest of the clip.\n\n"
        "overall_soundscape:\n"
        "Ultra-clean, completely dry soundproof studio vocal recording. Crystal-clear close-mic human speech only, "
        "preserving natural breath, emotional inflection, and vocal micro-dynamics, with zero room echo, zero footsteps, "
        "zero crowd noise, and zero background ambient noise.\n\n"
        "non_diegetic_music:\n"
        "Strictly silent. No background music, no score, no musical instruments, and no sound effects of any kind. "
        "Isolated dry vocal performance only."
    )
    stripped = re.sub(r"<d>.*?</d>", "", prompt, flags=re.DOTALL)
    leaks = re.findall(r"[\u4e00-\u9fff]", stripped)
    if leaks:
        raise ValueError(f"CJK leaked outside <d> in {lid}: {''.join(leaks[:16])}")
    return prompt


def build_h3_audio_workflow(
    *,
    prompt: str,
    width: int,
    height: int,
    frames: int,
    steps: int,
    seed: int,
    models: dict[str, str],
    use_turbo: bool,
    filename_prefix: str,
    ref_audio_name: str | None = None,
) -> dict[str, Any]:
    model_ref: list[Any] = ["1", 0]
    wf: dict[str, Any] = {
        "1": {
            "class_type": "UNETLoader",
            "inputs": {"unet_name": models["unet"], "weight_dtype": "default"},
        },
        "2": {
            "class_type": "CLIPLoader",
            "inputs": {"clip_name": models["clip"], "type": "minimax", "device": "default"},
        },
        "3": {
            "class_type": "VAELoader",
            "inputs": {"vae_name": models["video_vae"]},
        },
        "4": {
            "class_type": "VAELoader",
            "inputs": {"vae_name": models["audio_vae"]},
        },
    }

    if use_turbo and models.get("turbo_lora"):
        wf["5"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {
                "model": ["1", 0],
                "lora_name": models["turbo_lora"],
                "strength_model": 1.0,
            },
        }
        model_ref = ["5", 0]

    if ref_audio_name:
        wf["22"] = {
            "class_type": "LoadAudio",
            "inputs": {"audio": ref_audio_name},
        }
        wf["6"] = {
            "class_type": "MiniMaxH3ReferenceToVideo",
            "inputs": {
                "clip": ["2", 0],
                "vae": ["3", 0],
                "audio_vae": ["4", 0],
                "prompt": prompt,
                "width": width,
                "height": height,
                "length": frames,
                "ref_image_size": "match",
                "ref_audios.ref_audio_1": ["22", 0],
            },
        }
    else:
        wf["6"] = {
            "class_type": "MiniMaxH3ImageToVideo",
            "inputs": {
                "clip": ["2", 0],
                "vae": ["3", 0],
                "prompt": prompt,
                "width": width,
                "height": height,
                "length": frames,
            },
        }

    wf["7"] = {
        "class_type": "BasicGuider",
        "inputs": {"model": model_ref, "conditioning": ["6", 0]},
    }
    wf["8"] = {
        "class_type": "BasicScheduler",
        "inputs": {"model": model_ref, "scheduler": "simple", "steps": steps, "denoise": 1.0},
    }
    wf["9"] = {
        "class_type": "KSamplerSelect",
        "inputs": {"sampler_name": "res_multistep"},
    }
    wf["10"] = {
        "class_type": "RandomNoise",
        "inputs": {"noise_seed": seed},
    }
    wf["11"] = {
        "class_type": "SamplerCustomAdvanced",
        "inputs": {
            "noise": ["10", 0],
            "guider": ["7", 0],
            "sampler": ["9", 0],
            "sigmas": ["8", 0],
            "latent_image": ["6", 1],
        },
    }
    wf["13"] = {
        "class_type": "VAEDecodeAudio",
        "inputs": {"samples": ["11", 0], "vae": ["4", 0]},
    }
    wf["14"] = {
        "class_type": "SaveAudioMP3",
        "inputs": {
            "audio": ["13", 0],
            "filename_prefix": filename_prefix,
            "quality": "320k",
        },
    }
    return wf


def submit_comfy_audio_and_download(
    base_url: str,
    workflow: dict[str, Any],
    dest_mp3: Path,
    timeout_sec: int,
) -> Path:
    client_id = uuid.uuid4().hex
    resp = http_json(f"{base_url}/prompt", {"prompt": workflow, "client_id": client_id}, timeout=60)
    if "error" in resp:
        raise RuntimeError(f"ComfyUI 拒绝了工作流: {json.dumps(resp, ensure_ascii=False)}")
    prompt_id = resp["prompt_id"]

    deadline = time.time() + timeout_sec
    record = None
    while time.time() < deadline:
        hist = http_json(f"{base_url}/history/{prompt_id}", timeout=30)
        if prompt_id in hist:
            record = hist[prompt_id]
            break
        time.sleep(2.0)

    if record is None:
        raise TimeoutError(f"任务 {prompt_id} 超过 {timeout_sec}s 未完成。")

    status = record.get("status", {})
    if status.get("status_str") == "error":
        raise RuntimeError(f"ComfyUI 执行出错: {json.dumps(status, ensure_ascii=False)}")

    outputs = record.get("outputs", {})
    for node_out in outputs.values():
        if not isinstance(node_out, dict):
            continue
        for items in node_out.values():
            if not isinstance(items, list):
                continue
            for item in items:
                if not isinstance(item, dict) or "filename" not in item:
                    continue
                qs = urllib.parse.urlencode(
                    {
                        "filename": item["filename"],
                        "subfolder": item.get("subfolder", ""),
                        "type": item.get("type", "output"),
                    }
                )
                dl_url = f"{base_url}/view?{qs}"
                dest_mp3.parent.mkdir(parents=True, exist_ok=True)
                dest_mp3.write_bytes(download_bytes(dl_url, timeout=180))
                return dest_mp3

    raise RuntimeError(f"ComfyUI 任务完成但未返回音频文件: {json.dumps(outputs, ensure_ascii=False)}")


def is_duration_anomalous(line: dict, dur: float) -> tuple[bool, str]:
    clean_chars = len(PUNCT_RE.sub("", line["text_zh"]))
    if dur < 0.35:
        return True, f"too short ({dur:.2f}s)"
    cps = clean_chars / dur if dur > 0 else 999.0
    if clean_chars >= 6 and cps > 9.0:
        return True, f"likely truncated ({clean_chars} chars in {dur:.2f}s, {cps:.1f} cps)"
    if clean_chars >= 4 and cps < 1.1:
        return True, f"likely hallucinated silence/extra speech ({clean_chars} chars in {dur:.2f}s, {cps:.1f} cps)"
    return False, ""


def synthesize_minimax_h3_all(
    lines: list[dict],
    ffmpeg_exe: str,
    args: argparse.Namespace,
) -> dict[str, float]:
    base_url = resolve_comfy_url(args.comfy_url, args.url_file)
    raw_dir = Path(args.raw_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)

    models: dict[str, str] | None = None
    uploaded_ref_by_speaker: dict[str, str] = {}
    durations: dict[str, float] = {}

    if args.ref_audio_mode == "auto":
        needed_slugs = {l["speaker_slug"] for l in lines}
        with tempfile.TemporaryDirectory() as ref_tmp:
            for sp_slug in sorted(needed_slugs):
                master_wav = ROOT / "characters" / sp_slug / "voice" / "voice-master.wav"
                if master_wav.is_file() and master_wav.stat().st_size > 4096:
                    if models is None:
                        models = discover_h3_models(base_url)
                    ref_mp3 = Path(ref_tmp) / f"{sp_slug}_master.mp3"
                    subprocess.run(
                        [ffmpeg_exe, "-y", "-hide_banner", "-loglevel", "error", "-i", str(master_wav), "-c:a", "libmp3lame", "-b:a", "320k", str(ref_mp3)],
                        check=True,
                    )
                    uploaded_ref_by_speaker[sp_slug] = upload_audio_to_comfy(base_url, ref_mp3)

    total = len(lines)
    steps = args.steps if args.steps is not None else (8 if args.turbo else 20)

    for idx, line in enumerate(lines, 1):
        lid = line["line_id"]
        sid = line["shot_id"]
        slug = line["speaker_slug"]
        out_wav = ROOT / line["audio_file"]
        raw_mp3 = raw_dir / f"{lid}_{sid}_{slug}.mp3"

        if args.resume and raw_mp3.exists() and raw_mp3.stat().st_size > 4096:
            dur = transcode_to_wav(ffmpeg_exe, raw_mp3, out_wav, line, vad_trim=True)
            durations[lid] = dur
            if args.ref_audio_mode == "auto" and slug not in uploaded_ref_by_speaker:
                if models is None:
                    models = discover_h3_models(base_url)
                uploaded_ref_by_speaker[slug] = upload_audio_to_comfy(base_url, raw_mp3)
            clean_chars = len(PUNCT_RE.sub("", line["text_zh"]))
            cps = clean_chars / dur if dur > 0 else 0.0
            print(
                f"[{idx}/{total}] {lid} ({slug}) | CACHED -> wav_dur={dur:.2f}s | cps={cps:.1f}",
                flush=True,
            )
            continue

        if models is None:
            models = discover_h3_models(base_url)
            print(
                f"Colab MiniMax-H3 connected: {base_url} | unet={models['unet']} | turbo={args.turbo} ({steps} steps)",
                flush=True,
            )

        ref_name = uploaded_ref_by_speaker.get(slug) if args.ref_audio_mode == "auto" else None
        frames, clip_sec = estimate_h3_frames(line)
        _, base_seed = CHARACTER_VOICE_ANCHORS[slug]
        line_num = int(re.sub(r"\D", "", lid) or "0")
        base_line_seed = base_seed + line_num * 37 + args.seed_offset

        dur = 0.0
        for attempt in range(2):
            seed = base_line_seed if attempt == 0 else base_line_seed + 1009
            prompt = build_minimax_h3_prompt(line, use_ref_audio=bool(ref_name))
            wf = build_h3_audio_workflow(
                prompt=prompt,
                width=args.width,
                height=args.height,
                frames=frames,
                steps=steps,
                seed=seed,
                models=models,
                use_turbo=args.turbo,
                filename_prefix=f"audio/{lid}_{slug}",
                ref_audio_name=ref_name,
            )
            t0 = time.time()
            submit_comfy_audio_and_download(base_url, wf, raw_mp3, args.timeout)
            elapsed = time.time() - t0
            dur = transcode_to_wav(ffmpeg_exe, raw_mp3, out_wav, line, vad_trim=True)
            anomalous, reason = is_duration_anomalous(line, dur)
            clean_chars = len(PUNCT_RE.sub("", line["text_zh"]))
            cps = clean_chars / dur if dur > 0 else 0.0
            ref_tag = " [ref:<Audio 1>]" if ref_name else ""
            retry_tag = f" [retry:{reason}]" if attempt == 1 else ""
            print(
                f"[{idx}/{total}] {lid} ({slug}){ref_tag}{retry_tag} | frames={frames} (~{clip_sec:.1f}s) | "
                f"elapsed={elapsed:.1f}s | wav_dur={dur:.2f}s | cps={cps:.1f}",
                flush=True,
            )
            if not anomalous:
                break
            if attempt == 0:
                print(f"  ! Duration anomaly on {lid}: {reason}; retrying once with alternate seed...", flush=True)

        durations[lid] = dur
        if args.ref_audio_mode == "auto" and slug not in uploaded_ref_by_speaker and raw_mp3.exists():
            uploaded_ref_by_speaker[slug] = upload_audio_to_comfy(base_url, raw_mp3)

    return durations


# ---------------------------------------------------------------------------
# Legacy edge-tts Synthesis
# ---------------------------------------------------------------------------

async def synthesize_edge_one(
    sem: asyncio.Semaphore,
    ffmpeg_exe: str,
    tmp_dir: Path,
    line: dict,
) -> tuple[str, float]:
    import edge_tts

    lid = line["line_id"]
    slug = line["speaker_slug"]
    emo = line["emotion_mode"]
    voice, emo_table = VOICE_MAP[slug]
    rate, pitch = emo_table.get(emo, ("+0%", "+0Hz"))
    text = line["text_zh"].strip()
    out_wav = ROOT / line["audio_file"]
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    tmp_mp3 = tmp_dir / f"{lid}.mp3"

    async with sem:
        last_err: Exception | None = None
        for attempt in range(1, 4):
            try:
                comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
                await comm.save(str(tmp_mp3))
                if not tmp_mp3.exists() or tmp_mp3.stat().st_size < 500:
                    raise RuntimeError(f"Empty mp3 for {lid}")
                dur = transcode_to_wav(ffmpeg_exe, tmp_mp3, out_wav, line, vad_trim=False)
                return lid, dur
            except Exception as exc:
                last_err = exc
                await asyncio.sleep(1.2 * (2 ** (attempt - 1)))
        raise RuntimeError(f"edge-tts failed after 3 attempts for {lid}: {last_err}")


async def synthesize_edge_all(lines: list[dict], ffmpeg_exe: str) -> dict[str, float]:
    sem = asyncio.Semaphore(4)
    durations: dict[str, float] = {}
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        tasks = [synthesize_edge_one(sem, ffmpeg_exe, tmp_dir, line) for line in lines]
        for coro in asyncio.as_completed(tasks):
            lid, dur = await coro
            durations[lid] = dur
    return durations


# ---------------------------------------------------------------------------
# Timing Calibration & Master Mix
# ---------------------------------------------------------------------------

def fmt_mmss(sec: float) -> str:
    total = int(round(sec))
    m, s = divmod(total, 60)
    return f"{m:02d}:{s:02d}"


def calibrate_timings(
    storyboard: dict,
    dialogue_data: dict,
    actual_durs: dict[str, float],
) -> tuple[dict, dict]:
    lines_by_shot: dict[str, list[dict]] = {}
    for line in dialogue_data["lines"]:
        lines_by_shot.setdefault(line["shot_id"], []).append(line)

    lead_pad = 0.25
    gap_pad = 0.30
    tail_pad = 0.30

    shot_new_durs: dict[str, int] = {}
    shot_needed: dict[str, float] = {}
    for shot in storyboard["shots"]:
        sid = shot["shot_id"]
        orig_dur = int(shot["duration_sec"])
        s_lines = lines_by_shot.get(sid, [])
        if not s_lines:
            shot_needed[sid] = float(orig_dur)
            shot_new_durs[sid] = orig_dur
            continue
        speech_sum = sum(actual_durs[l["line_id"]] for l in s_lines)
        needed = lead_pad + speech_sum + gap_pad * (len(s_lines) - 1) + tail_pad
        if sid == "S40":
            needed += 2.0
        shot_needed[sid] = needed
        shot_new_durs[sid] = max(4, math.ceil(needed))

    total_sec = sum(shot_new_durs.values())
    if total_sec > 410:
        excess = total_sec - 410
        for shot in storyboard["shots"]:
            if excess <= 0:
                break
            sid = shot["shot_id"]
            if not lines_by_shot.get(sid):
                min_allowed = 3
            else:
                min_allowed = max(4, math.ceil(shot_needed[sid]))
            if shot_new_durs[sid] > min_allowed:
                cut = min(shot_new_durs[sid] - min_allowed, excess)
                shot_new_durs[sid] -= cut
                excess -= cut

    cursor = 0.0
    for shot in storyboard["shots"]:
        sid = shot["shot_id"]
        dur = shot_new_durs[sid]
        shot["time_start"] = fmt_mmss(cursor)
        shot["duration_sec"] = dur

        s_lines = lines_by_shot.get(sid, [])
        if s_lines:
            speech_sum = sum(actual_durs[l["line_id"]] for l in s_lines)
            available_margin = dur - speech_sum
            if sid == "S40":
                available_margin -= 2.0
            scale_gap = 1.0
            min_margin_needed = lead_pad + gap_pad * (len(s_lines) - 1) + tail_pad
            if available_margin < min_margin_needed and min_margin_needed > 0:
                scale_gap = max(0.05, available_margin / min_margin_needed)
            t = cursor + lead_pad * scale_gap
            for idx, line in enumerate(s_lines):
                ad = actual_durs[line["line_id"]]
                line["start_sec"] = round(t, 2)
                line["end_sec"] = round(t + ad, 2)
                t = line["end_sec"] + (gap_pad * scale_gap if idx < len(s_lines) - 1 else 0.0)

        cursor += dur

    total_int = int(round(cursor))
    storyboard["estimated_duration_sec"] = total_int
    dialogue_data["total_duration_sec"] = total_int

    s40_last_end = dialogue_data["lines"][-1]["end_sec"]
    for card in dialogue_data.get("closing_cards", []):
        c_start = round(s40_last_end + 0.25, 2)
        c_end = round(min(total_int - 0.10, c_start + 2.0), 2)
        if c_end <= c_start:
            c_start = round(max(s40_last_end + 0.05, total_int - 1.5), 2)
            c_end = round(total_int - 0.05, 2)
        card["start_sec"] = c_start
        card["end_sec"] = c_end

    return storyboard, dialogue_data


def mix_voice_master(
    dialogue_data: dict,
    ffmpeg_exe: str,
    out_mp3: Path,
) -> None:
    total_sec = float(dialogue_data["total_duration_sec"])
    master = np.zeros(int(round(total_sec * SAMPLE_RATE)), dtype=np.float32)

    for line in dialogue_data["lines"]:
        wav_path = ROOT / line["audio_file"]
        if not wav_path.exists():
            continue
        samples, _ = read_wav_info(wav_path)
        start_idx = int(round(float(line["start_sec"]) * SAMPLE_RATE))
        end_idx = min(start_idx + len(samples), len(master))
        if end_idx > start_idx:
            master[start_idx:end_idx] += samples[: end_idx - start_idx]

    with tempfile.TemporaryDirectory() as tmp:
        tmp_wav = Path(tmp) / "master.wav"
        write_wav_pcm16(tmp_wav, master, SAMPLE_RATE)
        cmd = [
            ffmpeg_exe,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(tmp_wav),
            "-c:a",
            "libmp3lame",
            "-b:a",
            "160k",
            str(out_mp3),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode != 0:
            raise RuntimeError(f"ffmpeg master mix failed: {res.stderr}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthesize episode voice lines and calibrate timings.")
    parser.add_argument("--episode", required=True, help="Episode directory name, e.g. ep02-angel-descent")
    parser.add_argument(
        "--engine",
        choices=["minimax-h3", "edge"],
        default="minimax-h3",
        help="TTS engine (default: minimax-h3 via Colab ComfyUI)",
    )
    parser.add_argument("--comfy-url", default=None, help="Override Colab ComfyUI URL")
    parser.add_argument("--url-file", default=None, help="Optional file containing ComfyUI URL")
    parser.add_argument("--raw-dir", default=str(DEFAULT_RAW_DIR), help="Cache directory for raw MP3s (gitignored)")
    parser.add_argument("--width", type=int, default=608, help="MiniMax-H3 latent width (32 multiple)")
    parser.add_argument("--height", type=int, default=352, help="MiniMax-H3 latent height (32 multiple)")
    parser.add_argument(
        "--turbo",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Use 8-step Turbo LoRA (default: True)",
    )
    parser.add_argument("--steps", type=int, default=None, help="Sampling steps override")
    parser.add_argument("--lines", default=None, help="Comma-separated line_ids for targeted run, e.g. L001,L017")
    parser.add_argument("--resume", action="store_true", help="Reuse cached raw MP3s in --raw-dir when present")
    parser.add_argument(
        "--ref-audio-mode",
        choices=["off", "auto"],
        default="off",
        help="Lock speaker timbre across lines using first synthesized line as <Audio 1>",
    )
    parser.add_argument("--seed-offset", type=int, default=0, help="Seed offset for re-takes")
    parser.add_argument("--mix-only", action="store_true", help="Skip synthesis and re-mix/calibrate from existing WAVs")
    parser.add_argument("--timeout", type=int, default=600, help="Per-line ComfyUI timeout in seconds")
    parser.add_argument(
        "--calibrate",
        action="store_true",
        help="Calibrate storyboard.json and dialogue-lines.json timings from real WAV durations",
    )
    args = parser.parse_args()

    ep_dir = ROOT / "episodes" / args.episode
    sb_path = ep_dir / "storyboard.json"
    dl_path = ep_dir / "audio" / "dialogue-lines.json"

    storyboard = load_json(sb_path)
    dialogue_data = load_json(dl_path)
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()

    all_lines = dialogue_data["lines"]
    if args.lines:
        wanted = {x.strip() for x in args.lines.split(",") if x.strip()}
        target_lines = [l for l in all_lines if l["line_id"] in wanted]
        missing = wanted - {l["line_id"] for l in target_lines}
        if missing:
            raise SystemExit(f"Unknown line_ids: {sorted(missing)}")
    else:
        target_lines = all_lines

    if args.mix_only:
        actual_durs: dict[str, float] = {}
    elif args.engine == "minimax-h3":
        actual_durs = synthesize_minimax_h3_all(target_lines, ffmpeg_exe, args)
    else:
        actual_durs = asyncio.run(synthesize_edge_all(target_lines, ffmpeg_exe))

    # Populate full duration map for any lines not re-synthesized in this pass
    for l in all_lines:
        lid = l["line_id"]
        if lid not in actual_durs:
            wav_p = ROOT / l["audio_file"]
            if wav_p.exists():
                _, actual_durs[lid] = read_wav_info(wav_p)
            else:
                actual_durs[lid] = float(l["end_sec"]) - float(l["start_sec"])

    if args.calibrate:
        storyboard, dialogue_data = calibrate_timings(storyboard, dialogue_data, actual_durs)
        save_json(sb_path, storyboard)
        save_json(dl_path, dialogue_data)

    master_mp3 = ep_dir / "audio" / f"{args.episode.split('-')[0]}-voice-master.mp3"
    mix_voice_master(dialogue_data, ffmpeg_exe, master_mp3)

    wav_sizes = [
        (ROOT / line["audio_file"]).stat().st_size
        for line in all_lines
        if (ROOT / line["audio_file"]).exists()
    ]
    used_durs = [actual_durs[l["line_id"]] for l in target_lines]
    min_d = min(used_durs) if used_durs else 0.0
    max_d = max(used_durs) if used_durs else 0.0
    total_wav_mb = sum(wav_sizes) / (1024 * 1024)
    master_mb = master_mp3.stat().st_size / (1024 * 1024)
    print(
        f"Processed {len(target_lines)} lines ({args.engine}) | "
        f"Line dur range: {min_d:.2f}s - {max_d:.2f}s | "
        f"Total episode duration: {storyboard['estimated_duration_sec']}s | "
        f"WAV total: {total_wav_mb:.2f} MB | Master MP3: {master_mp3.name} ({master_mb:.2f} MB)"
    )


if __name__ == "__main__":
    main()
