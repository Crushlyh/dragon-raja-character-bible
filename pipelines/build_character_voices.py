# -*- coding: utf-8 -*-
"""Build character neutral voice masters (voice-master.wav) and emotion sample packs via MiniMax-H3 FL2VA."""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import subprocess
import sys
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
SAMPLE_RATE = 24000
PUNCT_RE = re.compile(r"[\s，。？！、：；“”‘’（）《》…—\-\.,!?\"'\n]")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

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


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def resolve_comfy_url(cli_url: str | None, url_file: str | None) -> str:
    url = cli_url or os.environ.get("COMFYUI_URL")
    if not url and url_file:
        uf = Path(url_file)
        if uf.is_file():
            url = uf.read_text(encoding="utf-8").strip()
    if not url:
        raise SystemExit("未配置 ComfyUI 地址。请传入 --comfy-url、--url-file 或设置环境变量 COMFYUI_URL。")
    return url.rstrip("/")


def http_json(url: str, data: dict[str, Any] | None = None, timeout: int = 60) -> Any:
    headers = {"User-Agent": "dragonraja-character-voice/1.0"}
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
    req = urllib.request.Request(url, headers={"User-Agent": "dragonraja-character-voice/1.0"})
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
    if not audio_path.is_file():
        raise FileNotFoundError(f"找不到音频文件: {audio_path}")
    boundary = f"----AntigravityCharVoiceBoundary{uuid.uuid4().hex}"
    mime = mimetypes.guess_type(audio_path.name)[0] or "audio/wav"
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
            "User-Agent": "dragonraja-character-voice/1.0",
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
            raise RuntimeError(f"HTTP {e.code} 上传音频失败: {detail[:800]}") from e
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
    }


def estimate_h3_frames(text: str, slow: bool = False) -> tuple[int, float]:
    is_latin = not bool(CJK_RE.search(text))
    if is_latin:
        words = len(re.findall(r"[A-Za-zÀ-ÿ0-9']+", text))
        if words <= 3:
            est_sec = 3.2
        elif slow:
            est_sec = max(3.5, words / 2.0 + 1.6)
        else:
            est_sec = max(3.5, words / 2.3 + 1.5)
    else:
        clean_chars = len(PUNCT_RE.sub("", text))
        if clean_chars <= 4:
            est_sec = 3.0
        elif slow:
            est_sec = max(3.4, clean_chars / 2.8 + 1.3)
        else:
            est_sec = max(3.2, clean_chars / 3.3 + 1.2)
    est_sec = min(12.5, max(3.0, est_sec))
    raw = max(73, round(est_sec * 24))
    rem = (5 - (raw % 17)) % 17
    frames = raw + rem
    return frames, frames / 24.0


def build_studio_prompt(
    *,
    anchor_en: str,
    acting_en: str,
    breath_en: str,
    spoken_text: str,
    use_ref: bool,
    language_name_en: str = "Mandarin Chinese",
) -> str:
    ref_clause = (
        " matching the exact vocal timbre, pitch register, resonance, and speaker identity of <Audio 1>"
        if use_ref
        else ""
    )
    cue_part = f"{acting_en}; {breath_en}" if breath_en else acting_en
    prompt = (
        "integrated_multimodal_description:\n"
        f"[Shot 1] Static close-up inside a plain, brightly lit, completely silent acoustic voice-recording booth (raw dry studio vocal mic check, unaccompanied voice only). "
        f"{anchor_en.rstrip('.')}{ref_clause} speaks directly into a condenser studio microphone with pop filter, "
        f"delivering one {language_name_en} line with candid, natural, real-human unaccompanied studio voiceover acting ({cue_part}): "
        f"<d>{spoken_text.strip()}</d> Speak strictly in {language_name_en} and speak only the words inside the dialogue tags and nothing else. "
        "After finishing this exact line, the speaker closes their mouth and remains completely silent for the rest of the clip.\n\n"
        "overall_soundscape:\n"
        "Ultra-clean, completely dry soundproof studio vocal recording. Crystal-clear close-mic real human speech only, "
        "preserving organic breathiness, subtle natural cadence imperfections, emotional inflection, and vocal micro-dynamics, "
        "with zero room echo, zero footsteps, zero crowd noise, and zero background ambient noise.\n\n"
        "non_diegetic_music:\n"
        "None. Completely silent room, unaccompanied dry human speech only."
    )
    stripped = re.sub(r"<d>.*?</d>", "", prompt, flags=re.DOTALL)
    leaks = CJK_RE.findall(stripped)
    if leaks:
        raise ValueError(f"CJK leaked outside <d>: {''.join(leaks[:16])}")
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
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": models["unet"], "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": models["clip"], "type": "minimax", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": models["video_vae"]}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": models["audio_vae"]}},
    }
    if use_turbo and models.get("turbo_lora"):
        wf["5"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": ["1", 0], "lora_name": models["turbo_lora"], "strength_model": 1.0},
        }
        model_ref = ["5", 0]

    if ref_audio_name:
        wf["22"] = {"class_type": "LoadAudio", "inputs": {"audio": ref_audio_name}}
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

    wf["7"] = {"class_type": "BasicGuider", "inputs": {"model": model_ref, "conditioning": ["6", 0]}}
    wf["8"] = {"class_type": "BasicScheduler", "inputs": {"model": model_ref, "scheduler": "simple", "steps": steps, "denoise": 1.0}}
    wf["9"] = {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}}
    wf["10"] = {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}}
    wf["11"] = {
        "class_type": "SamplerCustomAdvanced",
        "inputs": {"noise": ["10", 0], "guider": ["7", 0], "sampler": ["9", 0], "sigmas": ["8", 0], "latent_image": ["6", 1]},
    }
    wf["13"] = {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["11", 0], "vae": ["4", 0]}}
    wf["14"] = {"class_type": "SaveAudioMP3", "inputs": {"audio": ["13", 0], "filename_prefix": filename_prefix, "quality": "320k"}}
    return wf


def submit_and_download(base_url: str, workflow: dict[str, Any], dest_mp3: Path, timeout_sec: int) -> Path:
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
    for node_out in record.get("outputs", {}).values():
        if not isinstance(node_out, dict):
            continue
        for items in node_out.values():
            if not isinstance(items, list):
                continue
            for item in items:
                if isinstance(item, dict) and "filename" in item:
                    qs = urllib.parse.urlencode(
                        {"filename": item["filename"], "subfolder": item.get("subfolder", ""), "type": item.get("type", "output")}
                    )
                    dest_mp3.parent.mkdir(parents=True, exist_ok=True)
                    dest_mp3.write_bytes(download_bytes(f"{base_url}/view?{qs}", timeout=180))
                    return dest_mp3
    raise RuntimeError(f"任务 {prompt_id} 未返回音频文件")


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


def trim_edges_vad(samples: np.ndarray, sr: int = SAMPLE_RATE) -> np.ndarray:
    if len(samples) < int(0.06 * sr):
        return samples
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
    thresh = max(0.008, 0.06 * float(np.percentile(rms_arr, 95)))
    active = np.where(rms_arr > thresh)[0]
    if len(active) == 0:
        return samples
    start = max(0, starts[int(active[0])] - int(0.04 * sr))
    end = min(len(samples), starts[int(active[-1])] + win + int(0.10 * sr))
    trimmed = samples[start:end].copy()
    fi = min(int(0.025 * sr), len(trimmed) // 4)
    fo = min(int(0.060 * sr), len(trimmed) // 4)
    if fi > 1:
        trimmed[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)
    if fo > 1:
        trimmed[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)
    return trimmed


def transcode_wav(ffmpeg_exe: str, src_mp3: Path, out_wav: Path, target_peak: float) -> float:
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg_exe,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(src_mp3),
        "-af",
        "highpass=f=65",
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        "1",
        "-c:a",
        "pcm_s16le",
        str(out_wav),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg 失败: {res.stderr}")
    samples, _ = read_wav_info(out_wav)
    samples = trim_edges_vad(samples, SAMPLE_RATE)
    dur = len(samples) / float(SAMPLE_RATE)
    peak = float(np.max(np.abs(samples))) if len(samples) else 0.0
    if peak > 1e-4:
        samples = samples * min(target_peak / peak, 10.0)
    write_wav_pcm16(out_wav, samples, SAMPLE_RATE)
    return dur


def speech_rate_metric(text: str, dur: float) -> tuple[float, str]:
    is_latin = not bool(CJK_RE.search(text))
    if is_latin:
        words = len(re.findall(r"[A-Za-zÀ-ÿ0-9']+", text))
        return (words / dur if dur > 0 else 999.0), "wps"
    clean_chars = len(PUNCT_RE.sub("", text))
    return (clean_chars / dur if dur > 0 else 999.0), "cps"


def is_anomalous(text: str, dur: float) -> tuple[bool, str]:
    if dur < 0.35:
        return True, f"too short ({dur:.2f}s)"
    is_latin = not bool(CJK_RE.search(text))
    if is_latin:
        words = len(re.findall(r"[A-Za-zÀ-ÿ0-9']+", text))
        wps = words / dur if dur > 0 else 999.0
        if words >= 5 and wps > 5.8:
            return True, f"truncated ({words} words / {dur:.2f}s = {wps:.1f} wps)"
        if words >= 5 and wps < 0.9:
            return True, f"hallucinated tail ({words} words / {dur:.2f}s = {wps:.1f} wps)"
        return False, ""
    clean_chars = len(PUNCT_RE.sub("", text))
    cps = clean_chars / dur if dur > 0 else 999.0
    if clean_chars >= 6 and cps > 8.5:
        return True, f"truncated ({clean_chars} chars / {dur:.2f}s = {cps:.1f} cps)"
    if clean_chars >= 5 and cps < 1.1:
        return True, f"hallucinated tail ({clean_chars} chars / {dur:.2f}s = {cps:.1f} cps)"
    return False, ""


def ensure_master_upload_mp3(ffmpeg_exe: str, master_wav: Path, raw_master_mp3: Path, temp_dir: Path) -> Path:
    del raw_master_mp3
    temp_dir.mkdir(parents=True, exist_ok=True)
    mp3_path = temp_dir / f"{master_wav.parent.parent.name}_master_ref.mp3"
    if (
        mp3_path.is_file()
        and mp3_path.stat().st_size > 4096
        and mp3_path.stat().st_mtime >= master_wav.stat().st_mtime
    ):
        return mp3_path
    cmd = [
        ffmpeg_exe,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(master_wav),
        "-c:a",
        "libmp3lame",
        "-b:a",
        "320k",
        str(mp3_path),
    ]
    subprocess.run(cmd, check=True)
    return mp3_path


def write_voice_readme(slug: str, card: dict[str, Any], vc: dict[str, Any]) -> None:
    voice_dir = ROOT / "characters" / slug / "voice"
    voice_dir.mkdir(parents=True, exist_ok=True)
    name = card.get("name", slug)
    anatomy = vc.get("vocal_anatomy", {})
    vm = vc.get("voice_master", {})
    master_wav = voice_dir / "voice-master.wav"
    master_dur_str = "待生成"
    if master_wav.exists():
        _, mdur = read_wav_info(master_wav)
        master_dur_str = f"`{mdur:.2f}s` (24kHz mono 16-bit PCM)"

    vm_native = vc.get("voice_master_native")
    native_line = ""
    if isinstance(vm_native, dict) and vm_native.get("master_file"):
        n_path = ROOT / vm_native["master_file"]
        n_name = n_path.name
        n_dur = "待生成"
        if n_path.is_file():
            _, nd = read_wav_info(n_path)
            n_dur = f"`{nd:.2f}s` (24kHz mono 16-bit PCM)"
        native_line = (
            f"- **本土母语母版（{vm_native.get('language_name_zh', vm_native.get('language_code', ''))}）**："
            f"[`{n_name}`]({n_name}) — {n_dur}\n"
            f"- **本土母语试音文本**：`{vm_native.get('audition_text_native', '')}`"
        )

    lines = [
        f"# {name}（`{slug}`）专属声线资产库",
        "",
        f"> 本目录按 [character-voice](../../../.agents/skills/character-voice/SKILL.md) 规范，从人物档案提取专属声学骨相、说话习惯与气口指纹。",
        "",
        "## 一、声线档案与说话指纹",
        "",
        f"- **基础声线定位**：{vc.get('voice_profile_zh', '')}",
        f"- **声学骨相**：{anatomy.get('apparent_age', '')} ｜ {anatomy.get('vocal_register', '')} ｜ {anatomy.get('resonance_and_texture', '')}",
        f"- **语种与口音**：{anatomy.get('accent', vc.get('language_notes', ''))}",
        f"- **说话习惯与防 OOC 红线**：{vc.get('speech_habits_zh', '')}",
        f"- **气口与呼吸指纹**：{vc.get('breath_and_phrasing_zh', '')}",
        "",
        "## 二、中性声线母版（`voice-master.wav`）",
        "",
        f"- **中文母版文件**：[`voice-master.wav`](voice-master.wav) — {master_dur_str}",
        f"- **中文中性试音文本**：`{vm.get('audition_text_zh', vc.get('voice_master_audition_zh', ''))}`",
    ]
    if native_line:
        lines.append(native_line)
    lines.extend([
        "",
        "## 三、情绪与气口试音矩阵（`samples/`）",
        "",
        "| 情绪键 | 戏剧类别 | 中文标签 | Stage D 峰值 | 试音台词 | 音频文件 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    samples_dir = voice_dir / "samples"
    for emo_key, ep in (vc.get("emotion_profiles") or {}).items():
        wav_p = samples_dir / f"{emo_key}.wav"
        if wav_p.exists():
            _, sdur = read_wav_info(wav_p)
            link = f"[`{emo_key}.wav`](samples/{emo_key}.wav) (`{sdur:.2f}s`)"
        else:
            link = "待生成"
        lines.append(
            f"| `{emo_key}` | `{ep.get('emotion_category', '')}` | {ep.get('label_zh', '')} | "
            f"`{ep.get('target_peak', 0.80):.2f}` | {ep.get('sample_text_zh', '')} | {link} |"
        )
    (voice_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate character neutral voice-master.wav and emotion sample packs.")
    parser.add_argument("--slugs", default=None, help="Comma-separated character slugs")
    parser.add_argument("--tier", type=int, default=None, help="Select all characters matching tier (e.g. 1)")
    parser.add_argument("--stage", choices=["native-master", "master", "samples", "all"], default="master", help="Generation stage")
    parser.add_argument("--emotions", default=None, help="Comma-separated emotion keys filter for samples")
    parser.add_argument("--comfy-url", default=None, help="Colab ComfyUI URL override")
    parser.add_argument("--url-file", default=None, help="File containing ComfyUI URL")
    parser.add_argument("--raw-dir", default=str(ROOT / "output" / "voice_raw"), help="Cache dir for raw MP3s")
    parser.add_argument("--width", type=int, default=608, help="MiniMax-H3 latent width")
    parser.add_argument("--height", type=int, default=352, help="MiniMax-H3 latent height")
    parser.add_argument("--turbo", action=argparse.BooleanOptionalAction, default=True, help="Use 8-step Turbo LoRA")
    parser.add_argument("--steps", type=int, default=None, help="Sampling steps override")
    parser.add_argument("--resume", action="store_true", help="Reuse cached raw MP3 if present")
    parser.add_argument("--seed-offset", type=int, default=0, help="Seed offset for re-takes")
    parser.add_argument("--ref-audio-file", default=None, help="Optional explicit reference audio path (<Audio 1>) for --stage master")
    parser.add_argument("--timeout", type=int, default=600, help="Timeout seconds per job")
    args = parser.parse_args()

    slugs: list[str] = []
    if args.slugs:
        slugs = [s.strip() for s in args.slugs.split(",") if s.strip()]
    elif args.tier is not None:
        for p in sorted((ROOT / "characters").glob("*/prompts.json")):
            d = load_json(p)
            if d.get("tier") == args.tier:
                slugs.append(p.parent.name)
    else:
        raise SystemExit("必须提供 --slugs 或 --tier。")

    base_url = resolve_comfy_url(args.comfy_url, args.url_file)
    raw_dir = Path(args.raw_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    steps = args.steps if args.steps is not None else (8 if args.turbo else 20)

    models: dict[str, str] | None = None
    emotion_filter = {e.strip() for e in args.emotions.split(",") if e.strip()} if args.emotions else None

    for s_idx, slug in enumerate(slugs, 1):
        card_path = ROOT / "characters" / slug / "prompts.json"
        if not card_path.exists():
            raise SystemExit(f"找不到角色卡: {card_path}")
        card = load_json(card_path)
        vc = card.get("voice_casting") or {}
        anchor_en = vc.get("minimax_voice_anchor_en") or vc.get("tts_guidance_en")
        if not anchor_en:
            raise SystemExit(f"角色 {slug} 缺少 minimax_voice_anchor_en")

        vm = vc.get("voice_master") or {}
        vm_native = vc.get("voice_master_native") if isinstance(vc.get("voice_master_native"), dict) else None
        base_seed = int(vm.get("base_seed", 100000 + s_idx * 50000)) + args.seed_offset
        master_wav = ROOT / "characters" / slug / "voice" / "voice-master.wav"
        raw_master_mp3 = raw_dir / f"{slug}__master.mp3"

        # Stage 0: Foreign Native-Language Neutral Master (optional)
        if args.stage in ("native-master", "all"):
            if not vm_native or not vm_native.get("master_file"):
                print(f"[NATIVE-MASTER {s_idx}/{len(slugs)}] {slug} | 无外籍本土语母版定义，跳过。", flush=True)
            else:
                lang_code = vm_native["language_code"]
                lang_en = vm_native["language_name_en"]
                audition_native = vm_native["audition_text_native"].strip()
                native_wav = ROOT / vm_native["master_file"]
                raw_native_mp3 = raw_dir / f"{slug}__master_{lang_code}.mp3"
                n_seed_base = int(vm_native.get("base_seed", base_seed + 111)) + args.seed_offset
                n_acting = vm_native.get("master_acting_en", "natural neutral everyday conversation")
                n_breath = vm_native.get("master_breath_en", "relaxed natural breath")
                frames, clip_sec = estimate_h3_frames(audition_native, slow=False)

                if args.resume and raw_native_mp3.is_file() and raw_native_mp3.stat().st_size > 4096:
                    dur = transcode_wav(ffmpeg_exe, raw_native_mp3, native_wav, target_peak=0.78)
                    val, unit = speech_rate_metric(audition_native, dur)
                    print(
                        f"[NATIVE-MASTER {s_idx}/{len(slugs)}] {slug} ({lang_code}) | CACHED -> {dur:.2f}s | {unit}={val:.1f}",
                        flush=True,
                    )
                else:
                    if models is None:
                        models = discover_h3_models(base_url)
                        print(f"Connected Colab MiniMax-H3: {base_url} | unet={models['unet']} | steps={steps}", flush=True)
                    for attempt in range(2):
                        seed = n_seed_base if attempt == 0 else n_seed_base + 1009
                        prompt = build_studio_prompt(
                            anchor_en=anchor_en,
                            acting_en=n_acting,
                            breath_en=n_breath,
                            spoken_text=audition_native,
                            use_ref=False,
                            language_name_en=lang_en,
                        )
                        wf = build_h3_audio_workflow(
                            prompt=prompt,
                            width=args.width,
                            height=args.height,
                            frames=frames,
                            steps=steps,
                            seed=seed,
                            models=models,
                            use_turbo=args.turbo,
                            filename_prefix=f"voice_master_native/{slug}_{lang_code}",
                            ref_audio_name=None,
                        )
                        t0 = time.time()
                        submit_and_download(base_url, wf, raw_native_mp3, args.timeout)
                        elapsed = time.time() - t0
                        dur = transcode_wav(ffmpeg_exe, raw_native_mp3, native_wav, target_peak=0.78)
                        bad, reason = is_anomalous(audition_native, dur)
                        val, unit = speech_rate_metric(audition_native, dur)
                        print(
                            f"[NATIVE-MASTER {s_idx}/{len(slugs)}] {slug} ({lang_code}) | frames={frames} (~{clip_sec:.1f}s) | "
                            f"elapsed={elapsed:.1f}s | dur={dur:.2f}s | {unit}={val:.1f}",
                            flush=True,
                        )
                        if not bad:
                            break
                        if attempt == 0:
                            print(f"  ! Native master anomaly ({reason}), retrying once...", flush=True)

        # Stage 1: Mandarin Neutral Master (chaining native master via <Audio 1> for foreign characters)
        if args.stage in ("master", "all"):
            audition_zh = (vm.get("audition_text_zh") or vc.get("voice_master_audition_zh") or "").strip()
            if not audition_zh:
                raise SystemExit(f"角色 {slug} 缺少 voice_master_audition_zh")
            acting_en = vm.get("master_acting_en", "relaxed, natural neutral everyday conversation")
            breath_en = vm.get("master_breath_en", "light casual breath, relaxed unhurried pacing")
            frames, clip_sec = estimate_h3_frames(audition_zh, slow=False)

            native_ref_name: str | None = None
            ref_tag = ""
            if args.ref_audio_file:
                custom_ref = Path(args.ref_audio_file)
                if not custom_ref.is_absolute():
                    custom_ref = ROOT / custom_ref
                if not custom_ref.is_file():
                    raise SystemExit(f"找不到参考音频: {custom_ref}")
                if models is None:
                    models = discover_h3_models(base_url)
                    print(f"Connected Colab MiniMax-H3: {base_url} | unet={models['unet']} | steps={steps}", flush=True)
                native_ref_name = upload_audio_to_comfy(base_url, custom_ref)
                ref_tag = f" [ref:<Audio 1> custom:{custom_ref.name}]"
            elif vm.get("use_native_ref_for_zh_master") and vm_native and vm_native.get("master_file"):
                native_wav = ROOT / vm_native["master_file"]
                if native_wav.is_file():
                    if models is None:
                        models = discover_h3_models(base_url)
                        print(f"Connected Colab MiniMax-H3: {base_url} | unet={models['unet']} | steps={steps}", flush=True)
                    raw_native_mp3 = raw_dir / f"{slug}__master_{vm_native['language_code']}.mp3"
                    native_ref_mp3 = ensure_master_upload_mp3(ffmpeg_exe, native_wav, raw_native_mp3, raw_dir)
                    native_ref_name = upload_audio_to_comfy(base_url, native_ref_mp3)
                    ref_tag = f" [ref:<Audio 1> native:{vm_native['language_code']}]"

            if args.resume and raw_master_mp3.is_file() and raw_master_mp3.stat().st_size > 4096:
                dur = transcode_wav(ffmpeg_exe, raw_master_mp3, master_wav, target_peak=0.78)
                cps = len(PUNCT_RE.sub("", audition_zh)) / dur if dur > 0 else 0.0
                print(f"[MASTER {s_idx}/{len(slugs)}] {slug} | CACHED -> {dur:.2f}s | cps={cps:.1f}", flush=True)
            else:
                if models is None:
                    models = discover_h3_models(base_url)
                    print(f"Connected Colab MiniMax-H3: {base_url} | unet={models['unet']} | steps={steps}", flush=True)
                for attempt in range(2):
                    seed = base_seed if attempt == 0 else base_seed + 1009
                    prompt = build_studio_prompt(
                        anchor_en=anchor_en,
                        acting_en=acting_en,
                        breath_en=breath_en,
                        spoken_text=audition_zh,
                        use_ref=bool(native_ref_name),
                        language_name_en="Mandarin Chinese",
                    )
                    wf = build_h3_audio_workflow(
                        prompt=prompt,
                        width=args.width,
                        height=args.height,
                        frames=frames,
                        steps=steps,
                        seed=seed,
                        models=models,
                        use_turbo=args.turbo,
                        filename_prefix=f"voice_master/{slug}",
                        ref_audio_name=native_ref_name,
                    )
                    t0 = time.time()
                    submit_and_download(base_url, wf, raw_master_mp3, args.timeout)
                    elapsed = time.time() - t0
                    dur = transcode_wav(ffmpeg_exe, raw_master_mp3, master_wav, target_peak=0.78)
                    bad, reason = is_anomalous(audition_zh, dur)
                    cps = len(PUNCT_RE.sub("", audition_zh)) / dur if dur > 0 else 0.0
                    print(
                        f"[MASTER {s_idx}/{len(slugs)}] {slug}{ref_tag} | frames={frames} (~{clip_sec:.1f}s) | "
                        f"elapsed={elapsed:.1f}s | dur={dur:.2f}s | cps={cps:.1f}",
                        flush=True,
                    )
                    if not bad:
                        break
                    if attempt == 0:
                        print(f"  ! Master anomaly ({reason}), retrying once...", flush=True)

        # Stage 2: Emotion Samples locked to voice-master.wav (<Audio 1>)
        if args.stage in ("samples", "all"):
            if not master_wav.is_file():
                raise SystemExit(f"请先生成并确认 {master_wav}，再运行 --stage samples")
            ep_map = vc.get("emotion_profiles") or {}
            selected = [
                (ek, ev)
                for ek, ev in ep_map.items()
                if emotion_filter is None or ek in emotion_filter
            ]
            if not selected:
                print(f"[SAMPLES] {slug}: 没有匹配的情绪条目，跳过。", flush=True)
                write_voice_readme(slug, card, vc)
                continue

            uploaded_ref_name: str | None = None
            for e_idx, (emo_key, ep) in enumerate(selected, 1):
                sample_zh = ep["sample_text_zh"].strip()
                acting_en = ep["acting_en"]
                breath_en = ep.get("breath_cue_en", "")
                slow = bool(ep.get("slow", False))
                target_peak = float(ep.get("target_peak", 0.80))
                out_sample_wav = ROOT / "characters" / slug / "voice" / "samples" / f"{emo_key}.wav"
                raw_sample_mp3 = raw_dir / f"{slug}__sample_{emo_key}.mp3"
                frames, clip_sec = estimate_h3_frames(sample_zh, slow=slow)

                if args.resume and raw_sample_mp3.is_file() and raw_sample_mp3.stat().st_size > 4096:
                    dur = transcode_wav(ffmpeg_exe, raw_sample_mp3, out_sample_wav, target_peak=target_peak)
                    cps = len(PUNCT_RE.sub("", sample_zh)) / dur if dur > 0 else 0.0
                    print(
                        f"[SAMPLE {slug} {e_idx}/{len(selected)}] {emo_key} | CACHED -> {dur:.2f}s | cps={cps:.1f}",
                        flush=True,
                    )
                    continue

                if models is None:
                    models = discover_h3_models(base_url)
                    print(f"Connected Colab MiniMax-H3: {base_url} | unet={models['unet']} | steps={steps}", flush=True)
                if uploaded_ref_name is None:
                    ref_mp3 = ensure_master_upload_mp3(ffmpeg_exe, master_wav, raw_master_mp3, raw_dir)
                    uploaded_ref_name = upload_audio_to_comfy(base_url, ref_mp3)

                sample_anchor_en = str(vc.get("sample_anchor_en") or anchor_en)
                for attempt in range(2):
                    seed = base_seed + e_idx * 41 + (1009 if attempt == 1 else 0)
                    prompt = build_studio_prompt(
                        anchor_en=sample_anchor_en,
                        acting_en=acting_en,
                        breath_en=breath_en,
                        spoken_text=sample_zh,
                        use_ref=True,
                        language_name_en="Mandarin Chinese",
                    )
                    wf = build_h3_audio_workflow(
                        prompt=prompt,
                        width=args.width,
                        height=args.height,
                        frames=frames,
                        steps=steps,
                        seed=seed,
                        models=models,
                        use_turbo=args.turbo,
                        filename_prefix=f"voice_samples/{slug}_{emo_key}",
                        ref_audio_name=uploaded_ref_name,
                    )
                    t0 = time.time()
                    submit_and_download(base_url, wf, raw_sample_mp3, args.timeout)
                    elapsed = time.time() - t0
                    dur = transcode_wav(ffmpeg_exe, raw_sample_mp3, out_sample_wav, target_peak=target_peak)
                    bad, reason = is_anomalous(sample_zh, dur)
                    cps = len(PUNCT_RE.sub("", sample_zh)) / dur if dur > 0 else 0.0
                    print(
                        f"[SAMPLE {slug} {e_idx}/{len(selected)}] {emo_key} [ref:<Audio 1>] | "
                        f"frames={frames} (~{clip_sec:.1f}s) | elapsed={elapsed:.1f}s | dur={dur:.2f}s | cps={cps:.1f}",
                        flush=True,
                    )
                    if not bad:
                        break
                    if attempt == 0:
                        print(f"  ! Sample anomaly ({reason}), retrying once...", flush=True)

        write_voice_readme(slug, card, vc)
        print(f"Updated index: characters/{slug}/voice/README.md", flush=True)


if __name__ == "__main__":
    main()
