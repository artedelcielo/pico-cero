#!/usr/bin/env python3
"""
PicoCero 2.0 — Generador Reutilizable de Shorts con Chef Mateo (Costo $0).

Lee cualquier platillo de `src/data/kit_v2_recipes.json`, redacta un guion de
alta retención (Hook -> Contraste -> Preparación -> Resultado -> CTA), locuta en
local vía Voicebox (127.0.0.1:17493) o edge-tts gratuito, extrae timestamps por
palabra con faster-whisper en tu RTX 4060, recorta silencios > 0.18 s y masteriza
a -14 LUFS con compand + limitador (adaptado de fabrica-shorts), y genera un
proyecto HyperFrames 1080x1920 listo con el rig soldado oficial de Chef Mateo.

Uso:
    python crear_short_mateo.py --num 1
    python crear_short_mateo.py --num 1 --render
    python crear_short_mateo.py --id pan-ajo-mozzarella-sarten --tts edge
    python crear_short_mateo.py --list
"""
from __future__ import annotations

import argparse
import asyncio
import html
import json
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

STUDIO_DIR = Path(__file__).resolve().parent
REPO_ROOT = STUDIO_DIR.parent
DATA_JSON = REPO_ROOT / "src" / "data" / "kit_v2_recipes.json"
REF_PROJECT = STUDIO_DIR / "agua-jamaica"
OUT_VIDEO_DIR = REPO_ROOT / "video-factory" / "output_videos"

VOICEBOX_URL = "http://127.0.0.1:17493"
# Voicebox profile preference: Nico Voz Latina -> Jose -> cualquiera disponible
PREFERRED_PROFILE_HINTS = ("nico", "latina", "pico", "curioso", "jose")

# Master audio constants adapted from fabrica-shorts/herramientas/mezcla.py
VOZ_LUFS = -16.0
FINAL_LUFS = -14.0
NIVELA_LUFS = -26.0
NIVELA_SUBE = 0.9
NIVELA_COMPAND = (
    "compand=attacks=0.003:decays=0.06:"
    "points=-90/-90|-60/-60|-46/-32|-34/-25|-22/-20|0/-6:soft-knee=4:gain=0"
)


def run_cmd(cmd: list[str], cwd: Path | None = None, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(
        [str(c) for c in cmd],
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=check,
    )


def ffprobe_duration(path: Path) -> float:
    r = run_cmd(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(r.stdout.strip() or 0.0)


def measure_lufs(path: Path) -> float:
    r = run_cmd(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
        check=False,
    )
    matches = re.findall(r"I:\s+(-?\d+(?:\.\d+)?)\s+LUFS", r.stderr)
    return float(matches[-1]) if matches else -20.0


def load_recipes() -> dict:
    return json.loads(DATA_JSON.read_text(encoding="utf-8"))


def short_title(title: str, max_len: int = 20) -> str:
    clean = re.sub(r"\s*\([^)]*\)", "", title).strip()
    if len(clean) <= max_len:
        return clean
    words = clean.split()
    out = []
    for w in words:
        if sum(len(x) + 1 for x in out) + len(w) <= max_len:
            out.append(w)
        else:
            break
    while out and out[-1].lower() in {"y", "de", "con", "al", "en", "sin", "para", "la", "el"}:
        out.pop()
    return " ".join(out) or clean[:max_len]


def clean_chip(text: str, max_len: int = 24) -> str:
    s = re.sub(r"\s*\([^)]*\)", "", text).strip()
    s = s.split(",")[0].strip()
    if len(s) <= max_len:
        return s
    words = s.split()
    out = []
    for w in words:
        if sum(len(x) + 1 for x in out) + len(w) <= max_len:
            out.append(w)
        else:
            break
    return " ".join(out) if out else s[:max_len].rstrip()


def trim_sentence(text: str, max_words: int = 13) -> str:
    words = text.strip().split()
    if len(words) <= max_words:
        return text.strip().rstrip(".")
    return " ".join(words[:max_words]).rstrip(",.")


def build_beats(recipe: dict) -> list[dict]:
    """Genera 5 bloques narrativos calibrados para retención (~28-33 s)."""
    title = recipe["title"]
    prep_min = recipe["prepTime"].replace("min", "minutos").strip()
    ing1 = clean_chip(recipe["ingredients"][0], 34)
    ing2 = clean_chip(recipe["ingredients"][1] if len(recipe["ingredients"]) > 1 else recipe["ingredients"][0], 34)
    step1 = trim_sentence(recipe["steps"][0], 14)
    step2 = trim_sentence(recipe["steps"][1] if len(recipe["steps"]) > 1 else recipe["steps"][0], 13)

    hook_txt = f"¿Antojo de {title.lower()}, pero le temes al pico de glucosa?"
    contrast_txt = (
        f"La versión tradicional es pura harina y azúcar escondida. "
        f"En su lugar usamos {ing1.lower()} y {ing2.lower()}."
    )
    prep_txt = f"En solo {prep_min}: {step1}. Luego, {step2}."
    payoff_txt = (
        f"Te queda brutal de sabor, te quita la ansiedad "
        f"y mantiene tu curva de glucosa tranquila."
    )
    cta_txt = "Descarga gratis la guía de 5 antojos en picocero punto lat."

    return [
        {"id": "hook", "text": hook_txt},
        {"id": "contrast", "text": contrast_txt},
        {"id": "prep", "text": prep_txt},
        {"id": "payoff", "text": payoff_txt},
        {"id": "cta", "text": cta_txt},
    ]


def check_voicebox() -> str | None:
    try:
        with urllib.request.urlopen(f"{VOICEBOX_URL}/profiles", timeout=2.5) as resp:
            profiles = json.loads(resp.read().decode("utf-8"))
        if not profiles:
            return None
        for hint in PREFERRED_PROFILE_HINTS:
            for p in profiles:
                if hint in (p.get("name") or "").lower():
                    return p["id"]
        return profiles[0]["id"]
    except Exception:
        return None


def synth_voicebox(text: str, profile_id: str, out_wav: Path) -> None:
    payload = json.dumps(
        {
            "profile_id": profile_id,
            "text": text,
            "language": "es",
            "model_size": "1.7B",
            "normalize": True,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{VOICEBOX_URL}/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    gen_id = data["id"]
    deadline = time.time() + 180
    status = data.get("status", "pending")
    while status not in {"completed", "failed", "cancelled"} and time.time() < deadline:
        time.sleep(1.5)
        with urllib.request.urlopen(f"{VOICEBOX_URL}/history", timeout=30) as hr:
            hdata = json.loads(hr.read().decode("utf-8"))
            items = hdata if isinstance(hdata, list) else hdata.get("items", hdata.get("history", []))
            match = next((x for x in items if x.get("id") == gen_id), None)
            if match:
                status = match.get("status", status)
                if status in {"failed", "cancelled"}:
                    raise RuntimeError(f"Voicebox error: {match}")
    if status != "completed":
        raise TimeoutError("Voicebox timeout esperando audio")
    with urllib.request.urlopen(f"{VOICEBOX_URL}/audio/{gen_id}", timeout=60) as ar:
        out_wav.write_bytes(ar.read())


async def synth_edge(text: str, out_mp3: Path, voice: str = "es-MX-JorgeNeural") -> None:
    import edge_tts

    comm = edge_tts.Communicate(text, voice, rate="+6%")
    await comm.save(str(out_mp3))


def master_narration(raw_audio: Path, out_wav: Path) -> dict:
    """Recorta silencios largos (>0.18s) y masteriza voz con compand + -14 LUFS."""
    lufs_in = measure_lufs(raw_audio)
    gain_to_niv = NIVELA_LUFS - lufs_in
    gain_after = FINAL_LUFS - NIVELA_LUFS - NIVELA_SUBE

    # Strip dead pauses > 0.18s down to natural breath + compand + -14 LUFS true-peak safe limiter
    af = (
        f"aresample=48000,"
        f"silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB:"
        f"stop_periods=-1:stop_duration=0.22:stop_threshold=-38dB,"
        f"volume={gain_to_niv:.2f}dB,{NIVELA_COMPAND},"
        f"volume={gain_after:.2f}dB,"
        f"acompressor=threshold=-18dB:ratio=2.8:attack=5:release=80:makeup=1.5dB,"
        f"loudnorm=I=-14:TP=-1.5:LRA=7"
    )
    run_cmd(
        ["ffmpeg", "-y", "-i", str(raw_audio), "-ac", "1", "-ar", "48000", "-af", af, str(out_wav)]
    )
    lufs_out = measure_lufs(out_wav)
    dur = ffprobe_duration(out_wav)
    return {"duration": round(dur, 3), "lufs_in": round(lufs_in, 2), "lufs_out": round(lufs_out, 2)}


def transcribe_words(wav_path: Path) -> list[dict]:
    import torch
    from faster_whisper import WhisperModel

    device = "cuda" if torch.cuda.is_available() else "cpu"
    compute = "float16" if device == "cuda" else "int8"
    model = WhisperModel("small", device=device, compute_type=compute)
    segments, _ = model.transcribe(str(wav_path), language="es", word_timestamps=True)
    words: list[dict] = []
    idx = 0
    for seg in segments:
        if not seg.words:
            continue
        for w in seg.words:
            txt = w.word.strip()
            if not txt:
                continue
            words.append(
                {
                    "id": f"w{idx}",
                    "text": txt,
                    "start": round(float(w.start), 3),
                    "end": round(float(w.end), 3),
                }
            )
            idx += 1
    return words


def compute_beat_cuts(beats: list[dict], words: list[dict], wav_dur: float) -> dict:
    """Mapea los 5 bloques del guion a tiempos de corte exactos sobre las palabras reales."""
    counts = [len(re.findall(r"\S+", b["text"])) for b in beats]
    total_script_words = max(sum(counts), 1)
    n_trans = len(words)

    cuts = [0.0]
    acc = 0
    for c in counts[:-1]:
        acc += c
        ratio = acc / total_script_words
        if n_trans >= 8:
            w_idx = min(max(int(round(ratio * n_trans)) - 1, 0), n_trans - 1)
            # Snap between sentences naturally
            next_start = words[w_idx + 1]["start"] if w_idx + 1 < n_trans else words[w_idx]["end"] + 0.15
            t = (words[w_idx]["end"] + next_start) / 2.0
        else:
            t = ratio * wav_dur
        cuts.append(round(max(t, cuts[-1] + 1.8), 2))

    # Leave generous visual landing hold at CTA
    tail_end = round(max(wav_dur + 1.4, cuts[-1] + 3.2), 2)
    cuts.append(tail_end)

    return {
        "hook": (cuts[0], round(cuts[1] - cuts[0], 2)),
        "contrast": (cuts[1], round(cuts[2] - cuts[1], 2)),
        "prep": (cuts[2], round(cuts[3] - cuts[2], 2)),
        "payoff": (cuts[3], round(cuts[4] - cuts[3], 2)),
        "cta": (cuts[4], round(cuts[5] - cuts[4], 2)),
        "total_duration": cuts[5],
        "voice_duration": round(wav_dur, 2),
    }


def render_scene_hook(recipe: dict, dur: float) -> str:
    tag = html.escape(short_title(recipe["title"], 16).upper())
    t_exit = round(max(dur - 0.25, 1.5), 2)
    t_react = round(min(dur * 0.58, max(dur - 0.9, 1.2)), 2)
    return f"""<!doctype html>
<html lang="es" data-composition-id="scene-hook" data-composition-duration="{dur}">
  <head>
    <meta charset="UTF-8" />
    <title>Escena 1 — El Antojo y el Pico</title>
  </head>
  <body>
    <template>
      <div class="hf-scene-root" data-scene="hook" data-composition-id="scene-hook" data-duration="{dur}" data-fps="30">
        <style>
          *, *::before, *::after {{ box-sizing: border-box; }}
          [data-scene="hook"] {{
            position: absolute; inset: 0; overflow: hidden; background: #f5ebd9;
            font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
          }}
          .hk-cam {{ position: absolute; inset: 0; transform-origin: 50% 48%; }}
          .hk-wall {{
            position: absolute; inset: 0;
            background: radial-gradient(circle at 18% 18%, rgba(254, 240, 199, 0.95) 0%, rgba(254, 240, 199, 0) 52%),
                        linear-gradient(180deg, #fbf3e4 0%, #edd9be 56%, #dcc2a3 100%);
          }}
          .hk-tiles {{
            position: absolute; left: 0; right: 0; top: 690px; height: 290px; background-color: #f4efe6;
            background-image: linear-gradient(rgba(166,144,120,0.22) 2px, transparent 2px),
                              linear-gradient(90deg, rgba(166,144,120,0.22) 2px, transparent 2px);
            background-size: 90px 56px; border-top: 6px solid #c9b296;
          }}
          .hk-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
          .hk-banner {{
            position: absolute; top: 325px; left: 50%; transform: translateX(-50%);
            display: inline-flex; align-items: center; padding: 14px 32px; border-radius: 999px;
            background: #231915; border: 3px solid #f59e0b; box-shadow: 0 14px 30px rgba(28,18,12,0.22);
          }}
          .hk-banner-txt {{ color: #fffaf0; font-size: 38px; font-weight: 900; letter-spacing: -0.02em; white-space: nowrap; }}
          .hk-accent {{ color: #fde047; }}
          .hk-dish-preview {{
            position: absolute; top: 685px; right: 170px; width: 245px; height: 245px;
            border-radius: 28px; overflow: hidden; border: 5px solid #fffdf9;
            box-shadow: 0 18px 40px rgba(28, 18, 12, 0.28);
          }}
          .hk-dish-preview img {{ width: 100%; height: 100%; object-fit: cover; }}
          .hk-dish-warn {{
            position: absolute; top: 12px; left: 12px; padding: 6px 12px; border-radius: 999px;
            background: #dc2626; color: #fff; font-size: 20px; font-weight: 900;
          }}
        </style>
        <div id="clip-hook" class="clip" data-start="0" data-duration="{dur}" data-track-index="0">
          <div class="hk-cam">
            <div class="hk-wall"></div>
            <div class="hk-tiles"></div>
            <svg class="hk-svg" viewBox="0 0 1080 1920" aria-hidden="true">
              <defs>
                <clipPath id="hk-eye-l"><ellipse cx="-36" cy="-90" rx="22" ry="18" /></clipPath>
                <clipPath id="hk-eye-r"><ellipse cx="36" cy="-90" rx="22" ry="18" /></clipPath>
                <linearGradient id="hk-apron-grad" x1="0" y1="0" x2="1" y2="0">
                  <stop offset="0%" stop-color="#f7efe2" />
                  <stop offset="62%" stop-color="#efe3cf" />
                  <stop offset="100%" stop-color="#dccbb2" />
                </linearGradient>
              </defs>
              <!-- Medidor Glucosa Izquierda dentro de Safe Zone -->
              <g transform="translate(248, 616)">
                <g class="hk-meter">
                  <circle cx="0" cy="0" r="145" fill="transparent" />
                  <rect x="-118" y="-82" width="236" height="164" rx="26" fill="#181210" stroke="#f59e0b" stroke-width="4" />
                  <path d="M-80 18 A80 80 0 0 1 80 18" fill="none" stroke="#374151" stroke-width="18" stroke-linecap="round" />
                  <path d="M22 -54 A80 80 0 0 1 80 18" fill="none" stroke="#ef4444" stroke-width="18" stroke-linecap="round" />
                  <path d="M-80 18 A80 80 0 0 1 -22 -54" fill="none" stroke="#10b981" stroke-width="18" stroke-linecap="round" />
                  <g transform="translate(0, 18)">
                    <g class="hk-needle">
                      <circle cx="0" cy="0" r="70" fill="transparent" />
                      <line x1="0" y1="0" x2="0" y2="-62" stroke="#fde047" stroke-width="9" stroke-linecap="round" />
                      <circle cx="0" cy="0" r="14" fill="#ffffff" />
                    </g>
                  </g>
                  <text x="0" y="62" text-anchor="middle" fill="#fca5a5" font-size="24" font-weight="900">PICO GLUCOSA</text>
                </g>
              </g>
              <!-- CHEF MATEO RIG SOLDADO -->
              <g class="hk-mateo-body">
                <g transform="translate(342, 748)">
                  <g class="hk-arm-l">
                    <circle cx="0" cy="0" r="240" fill="transparent" />
                    <path d="M0 0 C-56 54 -66 156 -18 214" stroke="#264e3a" stroke-width="56" stroke-linecap="round" fill="none" />
                    <path d="M-18 214 L52 214" stroke="#d8976c" stroke-width="40" stroke-linecap="round" fill="none" />
                    <ellipse cx="62" cy="214" rx="26" ry="18" fill="#d8976c" />
                  </g>
                </g>
                <g transform="translate(576, 748)">
                  <g class="hk-arm-r">
                    <circle cx="0" cy="0" r="240" fill="transparent" />
                    <path d="M0 0 C54 44 92 104 114 134" stroke="#1e402f" stroke-width="54" stroke-linecap="round" fill="none" />
                    <path d="M114 134 L148 118" stroke="#c8865c" stroke-width="38" stroke-linecap="round" fill="none" />
                    <circle cx="154" cy="116" r="22" fill="#c8865c" />
                  </g>
                </g>
                <g class="hk-torso">
                  <path d="M316 1005 C316 765 358 695 464 695 C570 695 612 765 612 1005 Z" fill="#2d5a43" />
                  <path d="M472 695 C570 695 612 765 612 1005 L496 1005 C496 845 490 735 472 695 Z" fill="#1e402f" />
                  <rect x="428" y="612" width="72" height="124" rx="24" fill="#c9855b" />
                  <path d="M394 708 L382 1005 L552 1005 L538 708" fill="url(#hk-apron-grad)" />
                </g>
                <g transform="translate(464, 650)">
                  <g class="hk-head">
                    <circle cx="0" cy="0" r="260" fill="transparent" />
                    <ellipse cx="-96" cy="-78" rx="18" ry="28" fill="#cf8d62" />
                    <ellipse cx="94" cy="-78" rx="18" ry="28" fill="#ae6e47" />
                    <rect x="-90" y="-208" width="178" height="218" rx="76" fill="#de9e74" />
                    <path d="M10 -208 C64 -208 88 -168 88 -115 L88 -72 C88 -20 50 10 0 10 C30 -18 38 -62 34 -120 C30 -165 24 -194 10 -208 Z" fill="#be7c53" />
                    <path d="M0 -102 L12 -68 L-6 -62" stroke="#a6643e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none" />
                    <path d="M-96 -128 C-104 -206 -64 -252 2 -252 C70 -252 104 -206 92 -126 C80 -162 64 -178 32 -184 C-4 -190 -34 -178 -66 -168 C-84 -162 -90 -144 -96 -128 Z" fill="#1e242f" />
                    <ellipse cx="-36" cy="-90" rx="22" ry="18" fill="#ffffff" />
                    <ellipse cx="36" cy="-90" rx="22" ry="18" fill="#ffffff" />
                    <g clip-path="url(#hk-eye-l)"><circle class="hk-pupil-l" cx="-34" cy="-89" r="9.5" fill="#2b1b12" /></g>
                    <g clip-path="url(#hk-eye-r)"><circle class="hk-pupil-r" cx="38" cy="-89" r="9.5" fill="#2b1b12" /></g>
                    <rect class="hk-lid-l" x="-60" y="-110" width="48" height="40" fill="#de9e74" opacity="0" />
                    <rect class="hk-lid-r" x="12" y="-110" width="48" height="40" fill="#de9e74" opacity="0" />
                    <path class="hk-brow-l" d="M-58 -124 Q-36 -136 -14 -122" stroke="#1e242f" stroke-width="8" stroke-linecap="round" fill="none" />
                    <path class="hk-brow-r" d="M14 -122 Q36 -136 58 -124" stroke="#1e242f" stroke-width="8" stroke-linecap="round" fill="none" />
                    <path class="hk-mouth-normal" d="M-24 -36 Q2 -20 26 -38" stroke="#6f3622" stroke-width="6.5" stroke-linecap="round" fill="none" />
                    <ellipse class="hk-mouth-shock" cx="2" cy="-34" rx="18" ry="22" fill="#4e1d16" opacity="0" />
                  </g>
                </g>
              </g>
              <!-- Barra dibujada ENCIMA de Mateo -->
              <rect x="0" y="968" width="1080" height="110" fill="#a86d3e" />
              <rect x="0" y="968" width="1080" height="10" fill="#d39a67" />
              <rect x="0" y="1078" width="1080" height="842" fill="#1e3529" />
            </svg>
            <div class="hk-dish-preview">
              <img src="assets/dish.jpg" alt="{tag}" />
              <div class="hk-dish-warn">¡SIN PICO!</div>
            </div>
            <div class="hk-banner">
              <span class="hk-banner-txt">{tag} <span class="hk-accent">· SIN PICOS</span></span>
            </div>
          </div>
        </div>
        <script>
          (function () {{
            "use strict";
            var scriptEl = document.currentScript;
            var root = (scriptEl && scriptEl.closest && scriptEl.closest('[data-scene="hook"]')) || document.querySelector('[data-scene="hook"]');
            var cam = root.querySelector(".hk-cam");
            var banner = root.querySelector(".hk-banner");
            var mateoBody = root.querySelector(".hk-mateo-body");
            var head = root.querySelector(".hk-head");
            var armR = root.querySelector(".hk-arm-r");
            var needle = root.querySelector(".hk-needle");
            var meter = root.querySelector(".hk-meter");
            var dish = root.querySelector(".hk-dish-preview");
            var mouthNormal = root.querySelector(".hk-mouth-normal");
            var mouthShock = root.querySelector(".hk-mouth-shock");
            var tl = gsap.timeline({{ paused: true }});
            tl.fromTo(cam, {{ scale: 1, x: 0 }}, {{ scale: 1.045, x: -10, duration: {t_exit}, ease: "power2.inOut" }}, 0);
            tl.fromTo(banner, {{ scale: 0.94 }}, {{ scale: 1, duration: 0.38, ease: "back.out(1.6)" }}, 0);
            tl.fromTo(mateoBody, {{ y: 0 }}, {{ y: -6, duration: 1.1, repeat: 2, yoyo: true, ease: "sine.inOut" }}, 0);
            tl.fromTo(head, {{ rotation: 0, transformOrigin: "50% 50%" }}, {{ rotation: 3.5, duration: 0.75, ease: "power2.out" }}, 0.1);
            tl.fromTo(needle, {{ rotation: -54, transformOrigin: "50% 50%" }}, {{ rotation: 62, duration: {round(t_react * 0.85, 2)}, ease: "power3.in" }}, 0.35);
            tl.fromTo(meter, {{ scale: 1, transformOrigin: "50% 50%" }}, {{ scale: 1.08, duration: 0.2, yoyo: true, repeat: 1 }}, {t_react});
            tl.fromTo(dish, {{ opacity: 0, y: 24, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.5)" }}, 0.25);
            tl.to(head, {{ rotation: -5.5, duration: 0.26, ease: "back.out(1.8)" }}, {t_react});
            tl.fromTo(armR, {{ rotation: 0, transformOrigin: "50% 50%" }}, {{ rotation: -12, duration: 0.3 }}, {t_react});
            tl.set(mouthNormal, {{ opacity: 0 }}, {t_react});
            tl.set(mouthShock, {{ opacity: 1 }}, {t_react});
            tl.to(cam, {{ x: -200, duration: 0.25, ease: "power3.in" }}, {t_exit});
            tl.seek(0);
            window.__timelines = window.__timelines || {{}};
            window.__timelines["scene-hook"] = tl;
          }})();
        </script>
      </div>
    </template>
  </body>
</html>
"""


def render_scene_contrast(recipe: dict, dur: float) -> str:
    chip1 = html.escape(clean_chip(recipe["ingredients"][0], 22))
    chip2 = html.escape(clean_chip(recipe["ingredients"][1] if len(recipe["ingredients"]) > 1 else recipe["ingredients"][0], 22))
    title_badge = html.escape(short_title(recipe["title"], 18).upper())
    t_push = round(min(dur * 0.28, 1.4), 2)
    t_card = round(min(dur * 0.42, 2.0), 2)
    t_chips = round(min(dur * 0.56, 2.6), 2)
    return f"""<!doctype html>
<html lang="es" data-composition-id="scene-contrast" data-composition-duration="{dur}">
  <head>
    <meta charset="UTF-8" />
    <title>Escena 2 — El Cambio Inteligente</title>
  </head>
  <body>
    <template>
      <div class="hf-scene-root" data-scene="contrast" data-composition-id="scene-contrast" data-duration="{dur}" data-fps="30">
        <style>
          *, *::before, *::after {{ box-sizing: border-box; }}
          [data-scene="contrast"] {{
            position: absolute; inset: 0; overflow: hidden; background: #f5ebd9;
            font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
          }}
          .ct-cam {{ position: absolute; inset: 0; transform-origin: 50% 50%; }}
          .ct-wall {{
            position: absolute; inset: 0;
            background: radial-gradient(circle at 75% 22%, rgba(254, 243, 199, 0.9) 0%, rgba(254, 243, 199, 0) 55%),
                        linear-gradient(180deg, #fcf4e6 0%, #eed9be 58%, #dec4a4 100%);
          }}
          .ct-tiles {{
            position: absolute; left: 0; right: 0; top: 690px; height: 290px; background-color: #f4efe6;
            background-image: linear-gradient(rgba(166,144,120,0.22) 2px, transparent 2px),
                              linear-gradient(90deg, rgba(166,144,120,0.22) 2px, transparent 2px);
            background-size: 90px 56px; border-top: 6px solid #c9b296;
          }}
          .ct-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
          .ct-title {{
            position: absolute; top: 325px; left: 50%; transform: translateX(-50%);
            padding: 14px 32px; border-radius: 999px; background: #2b181c; border: 3px solid #10b981;
            box-shadow: 0 14px 32px rgba(45, 16, 24, 0.24); opacity: 0;
          }}
          .ct-title-txt {{ color: #fff7ed; font-size: 36px; font-weight: 900; white-space: nowrap; }}
          .ct-title-txt span {{ color: #4ade80; }}
          .ct-swap-card {{
            position: absolute; top: 530px; right: 175px; width: 380px; padding: 16px; border-radius: 28px;
            background: #172720; border: 3px solid #4ade80; box-shadow: 0 22px 44px rgba(0,0,0,0.3); opacity: 0;
          }}
          .ct-swap-photo {{ width: 100%; height: 225px; border-radius: 18px; overflow: hidden; margin-bottom: 12px; }}
          .ct-swap-photo img {{ width: 100%; height: 100%; object-fit: cover; }}
          .ct-swap-chips {{ display: flex; flex-direction: column; gap: 10px; }}
          .ct-chip {{
            padding: 9px 14px; border-radius: 14px; background: #0f1b16; border: 2px solid #fde047;
            color: #fff; font-size: 24px; font-weight: 800; opacity: 0;
          }}
        </style>
        <div id="clip-contrast" class="clip" data-start="0" data-duration="{dur}" data-track-index="0">
          <div class="ct-cam">
            <div class="ct-wall"></div>
            <div class="ct-tiles"></div>
            <svg class="ct-svg" viewBox="0 0 1080 1920" aria-hidden="true">
              <defs>
                <clipPath id="ct-eye-l"><ellipse cx="-35" cy="-96" rx="21" ry="18" /></clipPath>
                <clipPath id="ct-eye-r"><ellipse cx="35" cy="-96" rx="21" ry="18" /></clipPath>
                <linearGradient id="ct-apron" x1="0" y1="0" x2="1" y2="0">
                  <stop offset="0%" stop-color="#f7efe2" />
                  <stop offset="62%" stop-color="#efe3cf" />
                  <stop offset="100%" stop-color="#dccbb2" />
                </linearGradient>
              </defs>
              <g class="ct-mateo-body">
                <g transform="translate(468, 742)">
                  <g class="ct-push-arm">
                    <circle cx="0" cy="0" r="240" fill="transparent" />
                    <path d="M0 0 C68 46 112 114 156 146" stroke="#1e402f" stroke-width="54" stroke-linecap="round" fill="none" />
                    <path d="M156 146 L204 144" stroke="#c8865c" stroke-width="38" stroke-linecap="round" fill="none" />
                    <circle cx="212" cy="144" r="22" fill="#c8865c" />
                  </g>
                </g>
                <g class="ct-torso">
                  <path d="M215 1005 C215 765 255 680 360 680 C465 680 510 765 510 1005 Z" fill="#2d5a43" />
                  <path d="M368 680 C465 680 510 765 510 1005 L392 1005 C392 840 388 725 368 680 Z" fill="#1e402f" />
                  <rect x="326" y="600" width="70" height="122" rx="22" fill="#c9855b" />
                  <path d="M292 695 L280 1005 L450 1005 L436 695" fill="url(#ct-apron)" />
                </g>
                <g transform="translate(361, 636)">
                  <g class="ct-head">
                    <circle cx="0" cy="0" r="250" fill="transparent" />
                    <ellipse cx="-93" cy="-84" rx="17" ry="27" fill="#cf8d62" />
                    <ellipse cx="93" cy="-84" rx="17" ry="27" fill="#ae6e47" />
                    <rect x="-87" y="-214" width="174" height="218" rx="74" fill="#de9e74" />
                    <path d="M11 -214 C63 -214 87 -174 87 -121 L87 -78 C87 -26 49 4 -1 4 C29 -24 37 -68 33 -126 C29 -171 23 -200 11 -214 Z" fill="#be7c53" />
                    <path d="M1 -108 L13 -74 L-5 -68" stroke="#a6643e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none" />
                    <path d="M-93 -134 C-101 -212 -61 -258 3 -258 C69 -258 103 -212 91 -132 C79 -168 63 -184 31 -190 C-5 -196 -35 -184 -65 -174 C-83 -168 -89 -150 -93 -134 Z" fill="#1e242f" />
                    <ellipse cx="-35" cy="-96" rx="21" ry="18" fill="#ffffff" />
                    <ellipse cx="35" cy="-96" rx="21" ry="18" fill="#ffffff" />
                    <g clip-path="url(#ct-eye-l)"><circle cx="-27" cy="-94" r="9.5" fill="#2b1b12" /></g>
                    <g clip-path="url(#ct-eye-r)"><circle cx="43" cy="-94" r="9.5" fill="#2b1b12" /></g>
                    <path d="M-57 -128 Q-35 -140 -15 -128" stroke="#1e242f" stroke-width="8" stroke-linecap="round" fill="none" />
                    <path d="M15 -128 Q35 -140 57 -128" stroke="#1e242f" stroke-width="8" stroke-linecap="round" fill="none" />
                    <path d="M-29 -46 Q1 -24 31 -48" stroke="#6f3622" stroke-width="6.5" stroke-linecap="round" fill="none" />
                  </g>
                </g>
              </g>
              <rect x="0" y="968" width="1080" height="110" fill="#a86d3e" />
              <rect x="0" y="968" width="1080" height="10" fill="#d39a67" />
              <rect x="0" y="1078" width="1080" height="842" fill="#1e3529" />
              <!-- Refined sugar/flour enemy pushed away -->
              <g class="ct-enemy-exit">
                <rect x="655" y="765" width="175" height="205" rx="18" fill="#b91c1c" stroke="#7f1d1d" stroke-width="5" />
                <text data-layout-ignore x="742" y="852" text-anchor="middle" fill="#fde047" font-size="24" font-weight="900">HARINA /</text>
                <text data-layout-ignore x="742" y="885" text-anchor="middle" fill="#ffffff" font-size="24" font-weight="900">AZÚCAR</text>
                <path d="M675 785 L810 950 M810 785 L675 950" stroke="#ef4444" stroke-width="18" stroke-linecap="round" />
              </g>
            </svg>
            <div class="ct-title"><div class="ct-title-txt">{title_badge} <span>PICOCERO</span></div></div>
            <div class="ct-swap-card">
              <div class="ct-swap-photo"><img src="assets/dish.jpg" alt="{title_badge}" /></div>
              <div class="ct-swap-chips">
                <div class="ct-chip ct-c1">✓ {chip1}</div>
                <div class="ct-chip ct-c2">✓ {chip2}</div>
              </div>
            </div>
          </div>
        </div>
        <script>
          (function () {{
            "use strict";
            var scriptEl = document.currentScript;
            var root = (scriptEl && scriptEl.closest && scriptEl.closest('[data-scene="contrast"]')) || document.querySelector('[data-scene="contrast"]');
            var cam = root.querySelector(".ct-cam");
            var mateoBody = root.querySelector(".ct-mateo-body");
            var arm = root.querySelector(".ct-push-arm");
            var enemyExit = root.querySelector(".ct-enemy-exit");
            var title = root.querySelector(".ct-title");
            var card = root.querySelector(".ct-swap-card");
            var c1 = root.querySelector(".ct-c1");
            var c2 = root.querySelector(".ct-c2");
            var tl = gsap.timeline({{ paused: true }});
            tl.fromTo(cam, {{ x: 240, scale: 1.03 }}, {{ x: 0, scale: 1, duration: 0.36, ease: "power3.out" }}, 0);
            tl.fromTo(mateoBody, {{ y: 0 }}, {{ y: -5, duration: 1.3, repeat: 3, yoyo: true, ease: "sine.inOut" }}, 0);
            tl.fromTo(title, {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.38, ease: "back.out(1.6)" }}, 0.15);
            tl.fromTo(arm, {{ rotation: 8, transformOrigin: "50% 50%" }}, {{ rotation: -14, duration: 0.45 }}, 0.35);
            tl.fromTo(enemyExit, {{ x: 0, opacity: 1 }}, {{ x: 380, rotation: 16, opacity: 0, duration: 0.55, ease: "power3.in" }}, {t_push});
            tl.fromTo(card, {{ opacity: 0, scale: 0.9, y: 26 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.48, ease: "back.out(1.5)" }}, {t_card});
            tl.fromTo(c1, {{ opacity: 0, x: -16 }}, {{ opacity: 1, x: 0, duration: 0.35 }}, {t_chips});
            tl.fromTo(c2, {{ opacity: 0, x: -16 }}, {{ opacity: 1, x: 0, duration: 0.35 }}, {round(t_chips + 0.55, 2)});
            tl.seek(0);
            window.__timelines = window.__timelines || {{}};
            window.__timelines["scene-contrast"] = tl;
          }})();
        </script>
      </div>
    </template>
  </body>
</html>
"""


def render_scene_prep(recipe: dict, dur: float) -> str:
    ings = [html.escape(clean_chip(x, 20)) for x in recipe["ingredients"][:4]]
    steps = [html.escape(trim_sentence(x, 12)) for x in recipe["steps"][:2]]
    prep = html.escape(recipe["prepTime"].upper())
    t_step2 = round(min(dur * 0.52, max(dur - 2.2, 2.5)), 2)
    return f"""<!doctype html>
<html lang="es" data-composition-id="scene-prep" data-composition-duration="{dur}">
  <head>
    <meta charset="UTF-8" />
    <title>Escena 3 — Preparación Express</title>
  </head>
  <body>
    <template>
      <div class="hf-scene-root" data-scene="prep" data-composition-id="scene-prep" data-duration="{dur}" data-fps="30">
        <style>
          *, *::before, *::after {{ box-sizing: border-box; }}
          [data-scene="prep"] {{
            position: absolute; inset: 0; overflow: hidden;
            background: radial-gradient(circle at 50% 25%, #3a2b22 0%, #1c1410 75%);
            font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
          }}
          .pr-timer {{
            position: absolute; top: 325px; left: 50%; transform: translateX(-50%);
            padding: 12px 30px; border-radius: 999px; background: #9f1239; border: 3px solid #fde047;
            color: #fff; font-size: 36px; font-weight: 900; white-space: nowrap;
            box-shadow: 0 14px 32px rgba(0,0,0,0.4); opacity: 0;
          }}
          .pr-ings {{
            position: absolute; top: 418px; left: 130px; width: 730px;
            display: grid; grid-template-columns: 1fr 1fr; gap: 10px;
          }}
          .pr-chip {{
            padding: 10px 14px; border-radius: 16px; background: rgba(18,14,12,0.92);
            border: 2px solid #4ade80; color: #fffbeb; font-size: 24px; font-weight: 800; text-align: center; opacity: 0;
          }}
          .pr-step-box {{
            position: absolute; top: 605px; left: 130px; width: 730px;
            display: flex; flex-direction: column; gap: 18px;
          }}
          .pr-step {{
            display: flex; align-items: center; gap: 18px; padding: 18px 22px;
            border-radius: 26px; background: rgba(255,250,240,0.96); border: 4px solid #d4af37;
            box-shadow: 0 18px 36px rgba(0,0,0,0.36); opacity: 0;
          }}
          .pr-num {{
            width: 54px; height: 54px; flex-shrink: 0; border-radius: 16px; background: #143123;
            color: #fde047; font-size: 30px; font-weight: 900; display: flex; align-items: center; justify-content: center;
          }}
          .pr-txt {{ color: #1c1917; font-size: 27px; font-weight: 800; line-height: 1.25; }}
        </style>
        <div id="clip-prep" class="clip" data-start="0" data-duration="{dur}" data-track-index="0">
          <div class="pr-timer">⏱ LISTO EN {prep}</div>
          <div class="pr-ings">
            {"".join(f'<div class="pr-chip">{x}</div>' for x in ings)}
          </div>
          <div class="pr-step-box">
            <div class="pr-step pr-s1"><div class="pr-num">1</div><div class="pr-txt">{steps[0]}</div></div>
            <div class="pr-step pr-s2"><div class="pr-num">2</div><div class="pr-txt">{steps[1] if len(steps) > 1 else steps[0]}</div></div>
          </div>
        </div>
        <script>
          (function () {{
            "use strict";
            var scriptEl = document.currentScript;
            var root = (scriptEl && scriptEl.closest && scriptEl.closest('[data-scene="prep"]')) || document.querySelector('[data-scene="prep"]');
            var timer = root.querySelector(".pr-timer");
            var chips = root.querySelectorAll(".pr-chip");
            var s1 = root.querySelector(".pr-s1");
            var s2 = root.querySelector(".pr-s2");
            var tl = gsap.timeline({{ paused: true }});
            tl.fromTo(timer, {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.6)" }}, 0.1);
            chips.forEach(function (c, i) {{
              tl.fromTo(c, {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(1.5)" }}, 0.28 + i * 0.22);
            }});
            tl.fromTo(s1, {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, 1.15);
            tl.fromTo(s2, {{ opacity: 0, x: 30 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, {t_step2});
            tl.seek(0);
            window.__timelines = window.__timelines || {{}};
            window.__timelines["scene-prep"] = tl;
          }})();
        </script>
      </div>
    </template>
  </body>
</html>
"""


def render_scene_payoff(recipe: dict, dur: float) -> str:
    tag = html.escape(short_title(recipe["title"], 24))
    t_curve = round(min(dur * 0.45, 2.0), 2)
    return f"""<!doctype html>
<html lang="es" data-composition-id="scene-payoff" data-composition-duration="{dur}">
  <head>
    <meta charset="UTF-8" />
    <title>Escena 4 — Glucosa Estable</title>
  </head>
  <body>
    <template>
      <div class="hf-scene-root" data-scene="payoff" data-composition-id="scene-payoff" data-duration="{dur}" data-fps="30">
        <style>
          *, *::before, *::after {{ box-sizing: border-box; }}
          [data-scene="payoff"] {{
            position: absolute; inset: 0; overflow: hidden; background: #f5ebd9;
            font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
          }}
          .pp-wall {{
            position: absolute; inset: 0;
            background: radial-gradient(circle at 22% 20%, rgba(254, 243, 199, 0.92) 0%, rgba(254, 243, 199, 0) 55%),
                        linear-gradient(180deg, #fcf4e6 0%, #eed9be 58%, #dec4a4 100%);
          }}
          .pp-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
          .pp-banner {{
            position: absolute; top: 325px; left: 50%; transform: translateX(-50%);
            padding: 13px 32px; border-radius: 999px; background: #143123; border: 3px solid #4ade80;
            color: #fff; font-size: 36px; font-weight: 900; white-space: nowrap; opacity: 0;
          }}
          .pp-banner span {{ color: #fde047; }}
          .pp-photo-card {{
            position: absolute; top: 410px; right: 175px; width: 386px; height: 300px;
            border-radius: 28px; overflow: hidden; border: 5px solid #fffdf9;
            box-shadow: 0 24px 48px rgba(32,18,10,0.34); opacity: 0;
          }}
          .pp-photo-card img {{ width: 100%; height: 100%; object-fit: cover; }}
          .pp-photo-tag {{
            position: absolute; left: 14px; bottom: 14px; padding: 8px 18px; border-radius: 999px;
            background: rgba(18,14,12,0.88); border: 2px solid #4ade80; color: #fff; font-size: 25px; font-weight: 800;
          }}
          .pp-curve-card {{
            position: absolute; top: 735px; right: 175px; width: 386px; padding: 16px 18px 14px;
            border-radius: 24px; background: #112119; border: 3px solid #10b981;
            box-shadow: 0 20px 42px rgba(10,28,19,0.36); opacity: 0;
          }}
          .pp-curve-label {{ color: #4ade80; font-size: 24px; font-weight: 900; margin-bottom: 8px; }}
        </style>
        <div id="clip-payoff" class="clip" data-start="0" data-duration="{dur}" data-track-index="0">
          <div class="pp-wall"></div>
          <svg class="pp-svg" viewBox="0 0 1080 1920" aria-hidden="true">
            <defs>
              <linearGradient id="pp-apron" x1="0" y1="0" x2="1" y2="0">
                <stop offset="0%" stop-color="#f7efe2" />
                <stop offset="65%" stop-color="#efe3cf" />
                <stop offset="100%" stop-color="#dccbb2" />
              </linearGradient>
            </defs>
            <g class="pp-mateo-body">
              <g class="pp-torso">
                <path d="M165 1005 C165 765 205 680 308 680 C412 680 456 765 456 1005 Z" fill="#2d5a43" />
                <path d="M316 680 C412 680 456 765 456 1005 L342 1005 C342 840 338 725 316 680 Z" fill="#1e402f" />
                <rect x="276" y="600" width="68" height="122" rx="22" fill="#c9855b" />
                <path d="M242 695 L230 1005 L396 1005 L382 695" fill="url(#pp-apron)" />
              </g>
              <g transform="translate(310, 636)">
                <g class="pp-head">
                  <circle cx="0" cy="0" r="240" fill="transparent" />
                  <ellipse cx="-90" cy="-84" rx="17" ry="27" fill="#cf8d62" />
                  <ellipse cx="92" cy="-84" rx="17" ry="27" fill="#ae6e47" />
                  <rect x="-84" y="-214" width="170" height="218" rx="74" fill="#de9e74" />
                  <path d="M12 -214 C62 -214 86 -174 86 -121 L86 -78 C86 -26 48 4 -2 4 C28 -24 36 -68 32 -126 C28 -171 22 -200 12 -214 Z" fill="#be7c53" />
                  <path d="M2 -108 L14 -74 L-4 -68" stroke="#a6643e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none" />
                  <path d="M-90 -134 C-98 -212 -58 -258 4 -258 C68 -258 102 -212 90 -132 C78 -168 62 -184 32 -190 C-4 -196 -32 -184 -62 -174 C-80 -168 -86 -150 -90 -134 Z" fill="#1e242f" />
                  <path d="M-56 -92 Q-34 -110 -12 -92" stroke="#1e242f" stroke-width="7.5" stroke-linecap="round" fill="none" />
                  <path d="M16 -92 Q38 -110 60 -92" stroke="#1e242f" stroke-width="7.5" stroke-linecap="round" fill="none" />
                  <path d="M-28 -48 Q2 -18 32 -50" stroke="#6f3622" stroke-width="7" stroke-linecap="round" fill="none" />
                </g>
              </g>
              <g transform="translate(414, 748)">
                <g class="pp-sip-arm">
                  <circle cx="0" cy="0" r="240" fill="transparent" />
                  <path d="M0 0 C38 46 56 84 42 72" stroke="#1e402f" stroke-width="52" stroke-linecap="round" fill="none" />
                  <path d="M42 72 L34 -2" stroke="#c8865c" stroke-width="34" stroke-linecap="round" fill="none" />
                  <ellipse cx="42" cy="-16" rx="22" ry="18" fill="#c8865c" />
                </g>
              </g>
            </g>
            <rect x="0" y="968" width="1080" height="110" fill="#a86d3e" />
            <rect x="0" y="968" width="1080" height="10" fill="#d39a67" />
            <rect x="0" y="1078" width="1080" height="842" fill="#1e3529" />
          </svg>
          <div class="pp-banner">SABOR REAL · <span>GLUCOSA TRANQUILA</span></div>
          <div class="pp-photo-card">
            <img src="assets/dish.jpg" alt="{tag}" />
            <div class="pp-photo-tag">{tag}</div>
          </div>
          <div class="pp-curve-card">
            <div class="pp-curve-label">CURVA DE GLUCOSA TRANQUILA</div>
            <svg width="376" height="118" viewBox="0 0 392 118" aria-hidden="true">
              <line x1="12" y1="78" x2="380" y2="78" stroke="#334155" stroke-width="2" stroke-dasharray="6 6" />
              <path d="M12 78 Q88 76 130 14 Q175 -6 218 68 Q265 98 380 80" fill="none" stroke="rgba(239, 68, 68, 0.38)" stroke-width="4" stroke-dasharray="7 6" />
              <path class="pp-green-curve" d="M12 76 Q105 62 195 72 T380 68" fill="none" stroke="#4ade80" stroke-width="8" stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420" />
            </svg>
          </div>
        </div>
        <script>
          (function () {{
            "use strict";
            var scriptEl = document.currentScript;
            var root = (scriptEl && scriptEl.closest && scriptEl.closest('[data-scene="payoff"]')) || document.querySelector('[data-scene="payoff"]');
            var banner = root.querySelector(".pp-banner");
            var mateoBody = root.querySelector(".pp-mateo-body");
            var head = root.querySelector(".pp-head");
            var sipArm = root.querySelector(".pp-sip-arm");
            var photoCard = root.querySelector(".pp-photo-card");
            var curveCard = root.querySelector(".pp-curve-card");
            var greenCurve = root.querySelector(".pp-green-curve");
            var tl = gsap.timeline({{ paused: true }});
            tl.fromTo(banner, {{ opacity: 0, y: -18 }}, {{ opacity: 1, y: 0, duration: 0.36, ease: "back.out(1.6)" }}, 0.05);
            tl.fromTo(mateoBody, {{ y: 0 }}, {{ y: -5, duration: 1.4, repeat: 2, yoyo: true, ease: "sine.inOut" }}, 0);
            tl.fromTo(sipArm, {{ rotation: 16, transformOrigin: "50% 50%" }}, {{ rotation: -4, duration: 0.65, ease: "power3.out" }}, 0.1);
            tl.fromTo(head, {{ rotation: 0, transformOrigin: "50% 50%" }}, {{ rotation: -5, duration: 0.55, ease: "power2.out" }}, 0.2);
            tl.fromTo(photoCard, {{ opacity: 0, scale: 0.9, y: 20 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.35);
            tl.fromTo(curveCard, {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.42, ease: "power3.out" }}, {t_curve});
            tl.fromTo(greenCurve, {{ strokeDashoffset: 420 }}, {{ strokeDashoffset: 0, duration: 1.15, ease: "power2.out" }}, {round(t_curve + 0.15, 2)});
            tl.seek(0);
            window.__timelines = window.__timelines || {{}};
            window.__timelines["scene-payoff"] = tl;
          }})();
        </script>
      </div>
    </template>
  </body>
</html>
"""


def render_scene_cta(recipe: dict, dur: float) -> str:
    tag = html.escape(short_title(recipe["title"], 26))
    t_pill = round(min(dur * 0.45, 2.2), 2)
    return f"""<!doctype html>
<html lang="es" data-composition-id="scene-cta" data-composition-duration="{dur}">
  <head>
    <meta charset="UTF-8" />
    <title>Escena 5 — Guía Gratis en picocero.lat</title>
  </head>
  <body>
    <template>
      <div class="hf-scene-root" data-scene="cta" data-composition-id="scene-cta" data-duration="{dur}" data-fps="30">
        <style>
          *, *::before, *::after {{ box-sizing: border-box; }}
          [data-scene="cta"] {{
            position: absolute; inset: 0; overflow: hidden; background: #10241b;
            font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
          }}
          .cta-bg {{
            position: absolute; inset: 0;
            background: radial-gradient(circle at 25% 22%, rgba(251,113,133,0.22) 0%, rgba(251,113,133,0) 48%),
                        radial-gradient(circle at 80% 72%, rgba(16,185,129,0.24) 0%, rgba(16,185,129,0) 54%),
                        linear-gradient(170deg, #12291f 0%, #0c1d15 64%, #07120d 100%);
          }}
          .cta-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
          .cta-brand {{ position: absolute; top: 325px; left: 50%; transform: translateX(-50%); display: inline-flex; align-items: center; gap: 14px; }}
          .cta-dot {{ width: 24px; height: 24px; border-radius: 50%; background: #10b981; box-shadow: 0 0 0 8px rgba(16,185,129,0.2); }}
          .cta-brand-name {{ color: #fff; font-size: 48px; font-weight: 900; letter-spacing: -0.03em; }}
          .cta-brand-name span {{ color: #4ade80; }}
          .cta-card {{
            position: absolute; top: 410px; right: 175px; width: 396px; padding: 18px; border-radius: 28px;
            background: #fffaf0; border: 4px solid #fde047; box-shadow: 0 28px 56px rgba(0,0,0,0.48); opacity: 0;
          }}
          .cta-badge {{
            display: inline-block; padding: 6px 16px; border-radius: 999px; background: #9f1239; color: #fff;
            font-size: 23px; font-weight: 900; margin-bottom: 10px;
          }}
          .cta-title {{ color: #1c1917; font-size: 30px; font-weight: 900; line-height: 1.12; margin-bottom: 12px; }}
          .cta-thumb {{ width: 100%; height: 195px; border-radius: 16px; overflow: hidden; margin-bottom: 12px; }}
          .cta-thumb img {{ width: 100%; height: 100%; object-fit: cover; }}
          .cta-sub {{ color: #143123; font-size: 22px; font-weight: 800; }}
          .cta-url-pill {{
            position: absolute; top: 965px; left: 50%; transform: translateX(-50%);
            padding: 14px 44px; border-radius: 999px; background: #fde047; border: 4px solid #fff;
            color: #1c1917; font-size: 42px; font-weight: 900; box-shadow: 0 18px 36px rgba(0,0,0,0.45); opacity: 0;
          }}
          .cta-note {{
            position: absolute; top: 1068px; left: 50%; transform: translateX(-50%);
            color: #d1fae5; font-size: 26px; font-weight: 800; white-space: nowrap; opacity: 0;
          }}
        </style>
        <div id="clip-cta" class="clip" data-start="0" data-duration="{dur}" data-track-index="0">
          <div class="cta-bg"></div>
          <svg class="cta-svg" viewBox="0 0 1080 1920" aria-hidden="true">
            <defs>
              <linearGradient id="cta-apron" x1="0" y1="0" x2="1" y2="0">
                <stop offset="0%" stop-color="#f7efe2" />
                <stop offset="65%" stop-color="#efe3cf" />
                <stop offset="100%" stop-color="#dccbb2" />
              </linearGradient>
            </defs>
            <g class="cta-mateo">
              <g transform="translate(368, 750)">
                <g class="cta-arm">
                  <circle cx="0" cy="0" r="240" fill="transparent" />
                  <path d="M0 0 C54 44 96 106 130 132" stroke="#1e402f" stroke-width="54" stroke-linecap="round" fill="none" />
                  <path d="M130 132 L176 116" stroke="#c8865c" stroke-width="38" stroke-linecap="round" fill="none" />
                  <circle cx="184" cy="114" r="22" fill="#c8865c" />
                </g>
              </g>
              <g class="cta-torso">
                <path d="M130 980 C130 760 168 680 268 680 C368 680 412 760 412 980 Z" fill="#2d5a43" />
                <path d="M276 680 C368 680 412 760 412 980 L300 980 C300 835 296 725 276 680 Z" fill="#1e402f" />
                <rect x="236" y="604" width="66" height="118" rx="22" fill="#c9855b" />
                <path d="M204 695 L194 980 L354 980 L342 695" fill="url(#cta-apron)" />
              </g>
              <g transform="translate(270, 636)">
                <g class="cta-head">
                  <circle cx="0" cy="0" r="240" fill="transparent" />
                  <ellipse cx="-86" cy="-82" rx="16" ry="26" fill="#cf8d62" />
                  <ellipse cx="88" cy="-82" rx="16" ry="26" fill="#ae6e47" />
                  <rect x="-80" y="-208" width="164" height="212" rx="72" fill="#de9e74" />
                  <path d="M12 -208 C62 -208 84 -170 84 -120 L84 -78 C84 -28 48 4 0 4 C28 -24 36 -68 32 -124 C28 -168 22 -196 12 -208 Z" fill="#be7c53" />
                  <path d="M2 -104 L14 -72 L-4 -66" stroke="#a6643e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none" />
                  <path d="M-86 -132 C-92 -208 -56 -252 4 -252 C66 -252 98 -208 88 -130 C76 -164 60 -180 32 -186 C-2 -192 -30 -180 -58 -170 C-76 -164 -82 -146 -86 -132 Z" fill="#1e242f" />
                  <circle cx="-28" cy="-94" r="10" fill="#1e242f" />
                  <circle cx="-25" cy="-98" r="3.5" fill="#fff" />
                  <circle cx="40" cy="-94" r="10" fill="#1e242f" />
                  <circle cx="43" cy="-98" r="3.5" fill="#fff" />
                  <path d="M-50 -124 Q-28 -136 -8 -124" stroke="#1e242f" stroke-width="7.5" stroke-linecap="round" fill="none" />
                  <path d="M20 -124 Q40 -136 60 -124" stroke="#1e242f" stroke-width="7.5" stroke-linecap="round" fill="none" />
                  <path d="M-26 -46 Q4 -16 34 -48" stroke="#6f3622" stroke-width="7" stroke-linecap="round" fill="none" />
                </g>
              </g>
            </g>
            <rect x="0" y="960" width="1080" height="960" fill="#09150f" />
          </svg>
          <div class="cta-brand"><div class="cta-dot"></div><div class="cta-brand-name">Pico<span>Cero</span>™</div></div>
          <div class="cta-card">
            <div class="cta-badge">DESCARGA GRATIS · PDF</div>
            <div class="cta-title">Guía 5 Antojos Reales Sin Picos</div>
            <div class="cta-thumb"><img src="assets/dish.jpg" alt="{tag}" /></div>
            <div class="cta-sub">Sistema completo 50 recetas en el enlace</div>
          </div>
          <div class="cta-url-pill">picocero.lat</div>
          <div class="cta-note">Descarga la guía gratis hoy en el enlace</div>
        </div>
        <script>
          (function () {{
            "use strict";
            var scriptEl = document.currentScript;
            var root = (scriptEl && scriptEl.closest && scriptEl.closest('[data-scene="cta"]')) || document.querySelector('[data-scene="cta"]');
            var mateo = root.querySelector(".cta-mateo");
            var ctaArm = root.querySelector(".cta-arm");
            var ctaHead = root.querySelector(".cta-head");
            var brand = root.querySelector(".cta-brand");
            var card = root.querySelector(".cta-card");
            var urlPill = root.querySelector(".cta-url-pill");
            var ctaNote = root.querySelector(".cta-note");
            var tl = gsap.timeline({{ paused: true }});
            tl.fromTo(brand, {{ y: -14, scale: 0.94 }}, {{ y: 0, scale: 1, duration: 0.4, ease: "power3.out" }}, 0);
            tl.fromTo(mateo, {{ x: -45 }}, {{ x: 0, duration: 0.45, ease: "power3.out" }}, 0);
            tl.fromTo(ctaHead, {{ rotation: -4, transformOrigin: "50% 50%" }}, {{ rotation: 0, duration: 0.5 }}, 0.1);
            tl.fromTo(ctaArm, {{ rotation: 14, transformOrigin: "50% 50%" }}, {{ rotation: 0, duration: 0.45, ease: "back.out(1.6)" }}, 0.15);
            tl.fromTo(card, {{ opacity: 0, x: 55, rotation: 2.5, scale: 0.94 }}, {{ opacity: 1, x: 0, rotation: 0, scale: 1, duration: 0.5, ease: "power3.out" }}, 0.25);
            tl.fromTo(urlPill, {{ opacity: 0, scale: 0.86, y: 20 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.6)" }}, {t_pill});
            tl.fromTo(ctaNote, {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.35 }}, {round(t_pill + 0.35, 2)});
            tl.seek(0);
            window.__timelines = window.__timelines || {{}};
            window.__timelines["scene-cta"] = tl;
          }})();
        </script>
      </div>
    </template>
  </body>
</html>
"""


def render_captions(title: str, dur: float, words: list[dict]) -> str:
    transcript_js = json.dumps(
        [{"text": w["text"], "start": w["start"], "end": w["end"]} for w in words],
        ensure_ascii=False,
    )
    safe_title = html.escape(title)
    return f"""<!doctype html>
<html lang="es" data-composition-id="captions" data-composition-duration="{dur}">
  <head>
    <meta charset="UTF-8" />
    <title>Subtítulos — {safe_title}</title>
  </head>
  <body>
    <template>
      <div class="hf-scene-root" data-scene="captions" data-composition-id="captions" data-duration="{dur}" data-fps="30">
        <style>
          *, *::before, *::after {{ box-sizing: border-box; }}
          [data-scene="captions"] {{
            position: absolute; inset: 0; pointer-events: none; overflow: hidden; background: transparent;
            font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
          }}
          .cap-safe-zone {{
            position: absolute; left: 50%; bottom: 655px; transform: translateX(-50%);
            width: 820px; height: 150px; display: flex; align-items: center; justify-content: center;
          }}
          .cap-group {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; opacity: 0; }}
          .cap-pill {{
            display: inline-flex; padding: 15px 34px 17px; border-radius: 22px;
            background: rgba(20,15,14,0.92); border: 2px solid rgba(253,224,71,0.38);
            box-shadow: 0 14px 36px rgba(0,0,0,0.42); max-width: 820px;
          }}
          .cap-line {{ display: flex; flex-wrap: nowrap; justify-content: center; gap: 22px; line-height: 1.18; white-space: nowrap; }}
          .cap-word {{ display: inline-block; font-size: 38px; font-weight: 800; color: #cfc6bd; text-shadow: 0 2px 6px rgba(0,0,0,0.65); }}
        </style>
        <div id="cap-clip" class="clip" data-start="0" data-duration="{dur}" data-track-index="2">
          <div class="cap-safe-zone" aria-hidden="true"></div>
        </div>
        <script>
          (function () {{
            "use strict";
            var MAX_WORDS = 3;
            var PAUSE_THRESHOLD = 0.14;
            var ACCENTS = /pico|glucosa|harina|azúcar|gratis|picocero|brutal|ansiedad|antojo/i;
            var scriptEl = document.currentScript;
            var root = (scriptEl && scriptEl.closest && scriptEl.closest('[data-scene="captions"]')) || document.querySelector('[data-scene="captions"]');
            var stage = root.querySelector(".cap-safe-zone");
            var TRANSCRIPT = {transcript_js};

            var groups = [];
            var current = [];
            for (var i = 0; i < TRANSCRIPT.length; i++) {{
              var w = TRANSCRIPT[i], next = TRANSCRIPT[i + 1];
              current.push(w);
              var charLen = current.reduce(function (a, item) {{ return a + item.text.length + 1; }}, 0);
              var gap = next ? next.start - w.end : 1.0;
              if (current.length >= MAX_WORDS || charLen >= 20 || /[,.:!?]$/.test(w.text) || gap >= PAUSE_THRESHOLD || !next) {{
                groups.push({{ words: current.slice(), start: current[0].start, end: current[current.length - 1].end }});
                current = [];
              }}
            }}

            var tl = gsap.timeline({{ paused: true }});
            groups.forEach(function (g, gi) {{
              var grpEl = document.createElement("div");
              grpEl.className = "cap-group";
              var pill = document.createElement("div");
              pill.className = "cap-pill";
              var line = document.createElement("div");
              line.className = "cap-line";
              var wordEls = g.words.map(function (wd) {{
                var span = document.createElement("span");
                span.className = "cap-word";
                span.textContent = wd.text;
                line.appendChild(span);
                return {{ el: span, data: wd }};
              }});
              pill.appendChild(line);
              grpEl.appendChild(pill);
              stage.appendChild(grpEl);

              var nextGrp = groups[gi + 1];
              var hideAt = nextGrp ? Math.min(nextGrp.start - 0.01, g.end + 0.35) : g.end + 0.55;
              tl.fromTo(grpEl, {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.12 }}, g.start);
              wordEls.forEach(function (item) {{
                var color = ACCENTS.test(item.data.text) ? "#4ADE80" : "#FDE047";
                tl.to(item.el, {{ color: color, scale: 1.07, duration: 0.08 }}, item.data.start);
              }});
              tl.to(grpEl, {{ opacity: 0, duration: 0.1 }}, hideAt);
            }});
            tl.seek(0);
            window.__timelines = window.__timelines || {{}};
            window.__timelines["captions"] = tl;
          }})();
        </script>
      </div>
    </template>
  </body>
</html>
"""


def render_index_html(recipe: dict, cuts: dict) -> str:
    title = html.escape(recipe["title"])
    total = cuts["total_duration"]
    v_dur = cuts["voice_duration"]
    s1_s, s1_d = cuts["hook"]
    s2_s, s2_d = cuts["contrast"]
    s3_s, s3_d = cuts["prep"]
    s4_s, s4_d = cuts["payoff"]
    s5_s, s5_d = cuts["cta"]

    return f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{title} — PicoCero Chef Mateo</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800;900&display=swap" rel="stylesheet" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #f5ebd9; font-family: "Plus Jakarta Sans", "Segoe UI", sans-serif; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      .scene-clip, .captions-clip {{ position: absolute; inset: 0; width: 1080px; height: 1920px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <div id="scene-hook" class="clip scene-clip" data-composition-src="compositions/scene-hook.html" data-composition-id="scene-hook" data-start="{s1_s}" data-duration="{s1_d}" data-track-index="0"></div>
      <div id="scene-contrast" class="clip scene-clip" data-composition-src="compositions/scene-contrast.html" data-composition-id="scene-contrast" data-start="{s2_s}" data-duration="{s2_d}" data-track-index="0"></div>
      <div id="scene-prep" class="clip scene-clip" data-composition-src="compositions/scene-prep.html" data-composition-id="scene-prep" data-start="{s3_s}" data-duration="{s3_d}" data-track-index="0"></div>
      <div id="scene-payoff" class="clip scene-clip" data-composition-src="compositions/scene-payoff.html" data-composition-id="scene-payoff" data-start="{s4_s}" data-duration="{s4_d}" data-track-index="0"></div>
      <div id="scene-cta" class="clip scene-clip" data-composition-src="compositions/scene-cta.html" data-composition-id="scene-cta" data-start="{s5_s}" data-duration="{s5_d}" data-track-index="0" data-hold="true"></div>
      <div id="captions" class="clip captions-clip" data-composition-src="compositions/captions.html" data-composition-id="captions" data-start="0" data-duration="{total}" data-track-index="2" data-track-kind="captions"></div>

      <hf-audio-group id="voice"></hf-audio-group>
      <hf-audio-group id="sfx"></hf-audio-group>
      <audio id="voiceover" src="assets/narration.wav" data-start="0" data-duration="{v_dur}" data-volume="1" data-track-index="1" data-audio-group="voice"></audio>
      <audio id="sfx-whoosh-1" src="assets/sfx/sfx_001.mp3" data-start="{round(max(s2_s - 0.15, 0), 2)}" data-duration="1.6" data-volume="0.28" data-fade-in="0.1" data-fade-out="0.3" data-track-index="3" data-audio-group="sfx"></audio>
      <audio id="sfx-pop-swap" src="assets/sfx/sfx_002.mp3" data-start="{round(s2_s + 0.5, 2)}" data-duration="0.15" data-volume="0.42" data-track-index="4" data-audio-group="sfx"></audio>
      <audio id="sfx-whoosh-2" src="assets/sfx/sfx_001.mp3" data-start="{round(max(s4_s - 0.15, 0), 2)}" data-duration="1.6" data-volume="0.28" data-fade-in="0.1" data-fade-out="0.3" data-track-index="3" data-audio-group="sfx"></audio>
      <audio id="sfx-pop-cta" src="assets/sfx/sfx_002.mp3" data-start="{round(s5_s + 0.25, 2)}" data-duration="0.15" data-volume="0.42" data-track-index="4" data-audio-group="sfx"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      var tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="PicoCero 2.0 Chef Mateo Short Generator ($0 local pipeline)")
    parser.add_argument("--num", type=int, help="Número de receta (1..50)")
    parser.add_argument("--id", type=str, help="Slug id de la receta")
    parser.add_argument("--list", action="store_true", help="Listar las 50 recetas disponibles")
    parser.add_argument("--tts", choices=["auto", "voicebox", "edge"], default="auto", help="Motor TTS local")
    parser.add_argument("--voice", default="es-MX-JorgeNeural", help="Voz edge-tts fallback")
    parser.add_argument("--render", action="store_true", help="Ejecutar hyperframes render --quality delivery")
    args = parser.parse_args()

    data = load_recipes()
    recipes = data["recipes"]

    if args.list:
        for r in recipes:
            print(f"{r['num']:02d} | {r['prepTime']:6s} | {r['id']} -> {r['title']}")
        return

    recipe = None
    if args.num is not None:
        recipe = next((r for r in recipes if r["num"] == args.num), None)
    elif args.id:
        recipe = next((r for r in recipes if r["id"] == args.id), None)
    else:
        recipe = recipes[0]

    if not recipe:
        sys.exit("Receta no encontrada. Usa --list para ver IDs y números.")

    slug = recipe["id"]
    proj_dir = STUDIO_DIR / slug
    comp_dir = proj_dir / "compositions"
    assets_dir = proj_dir / "assets"
    sfx_dir = assets_dir / "sfx"
    comp_dir.mkdir(parents=True, exist_ok=True)
    sfx_dir.mkdir(parents=True, exist_ok=True)

    # Copy shared config & SFX & dish image
    for cfg in ("hyperframes.json", "package.json"):
        src_cfg = REF_PROJECT / cfg
        if src_cfg.is_file():
            shutil.copyfile(src_cfg, proj_dir / cfg)
    shutil.copytree(REF_PROJECT / "assets" / "sfx", sfx_dir, dirs_exist_ok=True)

    img_src = REPO_ROOT / "public" / recipe["image"].lstrip("/")
    if not img_src.is_file():
        sys.exit(f"Falta imagen de platillo: {img_src}")
    run_cmd(["ffmpeg", "-y", "-i", str(img_src), "-q:v", "2", str(assets_dir / "dish.jpg")])

    beats = build_beats(recipe)
    full_script = " ".join(b["text"] for b in beats)
    (assets_dir / "guion.txt").write_text("\n".join(b["text"] for b in beats), encoding="utf-8")

    # Synthesize raw audio
    raw_audio = assets_dir / "narration_raw.wav"
    tts_used = None
    if args.tts in ("auto", "voicebox"):
        prof = check_voicebox()
        if prof:
            print(f"[TTS] Generando con Voicebox local (perfil {prof})...")
            synth_voicebox(full_script, prof, raw_audio)
            tts_used = f"voicebox:{prof}"
        elif args.tts == "voicebox":
            sys.exit("Voicebox no está respondiendo en http://127.0.0.1:17493")

    if tts_used is None:
        print(f"[TTS] Voicebox offline; usando edge-tts gratuito ({args.voice})...")
        raw_mp3 = assets_dir / "narration_raw.mp3"
        asyncio.run(synth_edge(full_script, raw_mp3, args.voice))
        raw_audio = raw_mp3
        tts_used = f"edge-tts:{args.voice}"

    # Master audio -> -14 LUFS + trimmed pauses
    final_wav = assets_dir / "narration.wav"
    audio_stats = master_narration(raw_audio, final_wav)
    print(f"[AUDIO] {final_wav.name}: {audio_stats['duration']}s | {audio_stats['lufs_in']} -> {audio_stats['lufs_out']} LUFS")

    # Word timestamps via faster-whisper
    print("[WHISPER] Extrayendo palabras con faster-whisper...")
    words = transcribe_words(final_wav)
    (assets_dir / "transcript.json").write_text(json.dumps(words, indent=2, ensure_ascii=False), encoding="utf-8")

    cuts = compute_beat_cuts(beats, words, audio_stats["duration"])
    print(f"[TIMELINE] Total {cuts['total_duration']}s | Escenas: {cuts}")

    # Render HTML scenes + index
    (comp_dir / "scene-hook.html").write_text(render_scene_hook(recipe, cuts["hook"][1]), encoding="utf-8")
    (comp_dir / "scene-contrast.html").write_text(render_scene_contrast(recipe, cuts["contrast"][1]), encoding="utf-8")
    (comp_dir / "scene-prep.html").write_text(render_scene_prep(recipe, cuts["prep"][1]), encoding="utf-8")
    (comp_dir / "scene-payoff.html").write_text(render_scene_payoff(recipe, cuts["payoff"][1]), encoding="utf-8")
    (comp_dir / "scene-cta.html").write_text(render_scene_cta(recipe, cuts["cta"][1]), encoding="utf-8")
    (comp_dir / "captions.html").write_text(render_captions(recipe["title"], cuts["total_duration"], words), encoding="utf-8")
    (proj_dir / "index.html").write_text(render_index_html(recipe, cuts), encoding="utf-8")

    print(f"[OK] Proyecto generado en: {proj_dir}")

    # Validate with HyperFrames CLI
    npx = shutil.which("npx.cmd") or shutil.which("npx") or "npx.cmd"
    chk = run_cmd([npx, "--no-install", "hyperframes", "check", "--json"], cwd=proj_dir, check=False)
    print(f"[CHECK] exit={chk.returncode}\n{chk.stdout[-700:]}")

    if args.render:
        OUT_VIDEO_DIR.mkdir(parents=True, exist_ok=True)
        out_mp4 = OUT_VIDEO_DIR / f"{recipe['num']:02d}_{slug.replace('-', '_')}.mp4"
        print(f"[RENDER] Renderizando en RTX 4060 -> {out_mp4} ...")
        r_cmd = [
            npx, "--no-install", "hyperframes", "render",
            "--quality", "delivery", "--output", str(out_mp4),
        ]
        rr = run_cmd(r_cmd, cwd=proj_dir, check=False)
        print(f"[RENDER] exit={rr.returncode}\n{rr.stdout[-600:]}\n{rr.stderr[-400:]}")


if __name__ == "__main__":
    main()
