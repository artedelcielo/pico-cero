"""Local GPU-accelerated (RTX 4060 NVENC) 9:16 vertical video factory for PicoCero."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

FACTORY_DIR = Path(__file__).resolve().parent
REPO_ROOT = FACTORY_DIR.parent
AUDIO_DIR = FACTORY_DIR / "audio_input"
CLIPS_DIR = FACTORY_DIR / "clips_input"
MUSIC_DIR = FACTORY_DIR / "music_input"
SCRIPTS_DIR = FACTORY_DIR / "output_scripts"
OUT_DIR = FACTORY_DIR / "output_videos"
MANIFEST_PATH = FACTORY_DIR / "manifest.json"


def probe_duration(media_path: Path) -> float:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(media_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return max(2.0, float(res.stdout.strip()))


def fmt_ass_time(seconds: float) -> str:
    cs = max(0, int(round(seconds * 100)))
    h = cs // 360000
    m = (cs % 360000) // 6000
    s = (cs % 6000) // 100
    rem = cs % 100
    return f"{h}:{m:02d}:{s:02d}.{rem:02d}"


def build_subtitles_segments(
    audio_path: Path, script_text: str, duration: float, use_whisper: bool
) -> List[Tuple[float, float, str]]:
    """Generate phrase-timed subtitle segments via faster_whisper or clean fallback timing."""
    if use_whisper:
        try:
            import torch
            from faster_whisper import WhisperModel

            device = "cuda" if torch.cuda.is_available() else "cpu"
            compute_type = "float16" if device == "cuda" else "int8"
            model = WhisperModel("small", device=device, compute_type=compute_type)
            segments, _ = model.transcribe(str(audio_path), language="es", word_timestamps=True)
            words = []
            for seg in segments:
                if seg.words:
                    for w in seg.words:
                        words.append((w.start, w.end, w.word.strip()))
            if words:
                chunks: List[Tuple[float, float, str]] = []
                buf: List[str] = []
                start_t = words[0][0]
                for idx, (ws, we, wtxt) in enumerate(words):
                    buf.append(wtxt)
                    if len(buf) >= 4 or wtxt.endswith((".", ",", "?", "!")) or idx == len(words) - 1:
                        chunks.append((start_t, max(start_t + 0.35, we), " ".join(buf)))
                        buf = []
                        if idx + 1 < len(words):
                            start_t = words[idx + 1][0]
                return chunks
        except Exception as exc:
            print(f"[WARN] Whisper fallback a sincronización por texto ({exc})")

    # Fallback: evenly distribute 4-word chunks across audio duration
    raw_words = script_text.split()
    if not raw_words:
        return [(0.0, duration, "PicoCero • Recetas Sin Picos")]
    groups = [" ".join(raw_words[i : i + 4]) for i in range(0, len(raw_words), 4)]
    step = duration / len(groups)
    return [(i * step, (i + 1) * step, g) for i, g in enumerate(groups)]


def write_ass_file(
    ass_path: Path,
    title: str,
    cta: str,
    duration: float,
    chunks: List[Tuple[float, float, str]],
) -> None:
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: HookTop,Arial,52,&H00FFFFFF,&H000000FF,&H00000000,&H88000000,-1,0,0,0,100,100,0,0,3,6,0,8,70,70,150,1
Style: Caption,Arial,68,&H0000E5FF,&H00FFFFFF,&H00000000,&HAA000000,-1,0,0,0,100,100,0,0,1,6,3,2,80,80,420,1
Style: CtaBottom,Arial,44,&H0091E510,&H000000FF,&H00000000,&H99000000,-1,0,0,0,100,100,0,0,3,5,0,2,70,70,180,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    end_str = fmt_ass_time(duration)
    events = [
        f"Dialogue: 1,0:00:00.00,{end_str},HookTop,,0,0,0,,{{\\an8}}{title.upper()}",
        f"Dialogue: 1,0:00:00.00,{end_str},CtaBottom,,0,0,0,,{{\\an2}}{cta}",
    ]
    for st, en, txt in chunks:
        safe = txt.replace("{", "(").replace("}", ")").replace("\n", " ")
        events.append(
            f"Dialogue: 2,{fmt_ass_time(st)},{fmt_ass_time(en)},Caption,,0,0,0,,{safe}"
        )
    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")


def find_visual_source(stem: str, entry: Dict[str, str]) -> Tuple[str, Path]:
    # 1. Exact matching video clip in clips_input/
    for ext in (".mp4", ".mov", ".mkv", ".webm"):
        candidate = CLIPS_DIR / f"{stem}{ext}"
        if candidate.exists():
            return "video", candidate
    # 2. Any general B-roll clip in clips_input/
    clips = sorted([p for p in CLIPS_DIR.glob("*") if p.suffix.lower() in {".mp4", ".mov", ".mkv"}])
    if clips:
        idx = sum(ord(c) for c in stem) % len(clips)
        return "video", clips[idx]
    # 3. Dish photo from public/images/
    rel_img = entry.get("image", "").lstrip("/")
    if rel_img:
        img_path = REPO_ROOT / "public" / rel_img
        if img_path.exists():
            return "image", img_path
    fallback_img = REPO_ROOT / "public" / "images" / "recetas" / "chilaquiles_nopal.png"
    return "image", fallback_img


def pick_music() -> Optional[Path]:
    tracks = sorted([p for p in MUSIC_DIR.glob("*") if p.suffix.lower() in {".mp3", ".wav", ".m4a"}])
    return tracks[0] if tracks else None


def render_single(
    audio_path: Path,
    manifest: Dict[str, Dict[str, str]],
    use_whisper: bool,
    prefer_nvenc: bool,
) -> Path:
    stem = audio_path.stem
    entry = manifest.get(stem, {})
    title = entry.get("title", stem.replace("_", " ").title())
    script_file = SCRIPTS_DIR / f"{stem}.txt"
    script_text = (
        script_file.read_text(encoding="utf-8").strip()
        if script_file.exists()
        else entry.get("narration", title)
    )

    duration = probe_duration(audio_path)
    chunks = build_subtitles_segments(audio_path, script_text, duration, use_whisper=use_whisper)
    vis_kind, vis_path = find_visual_source(stem, entry)
    music_path = pick_music()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_mp4 = OUT_DIR / f"{stem}.mp4"

    with tempfile.TemporaryDirectory() as tmpdir:
        ass_path = Path(tmpdir) / "subs.ass"
        write_ass_file(
            ass_path=ass_path,
            title=title,
            cta="Guía 7 días gratis en picocero.lat",
            duration=duration,
            chunks=chunks,
        )
        # Escape path for ffmpeg ass filter on Windows
        ass_escaped = str(ass_path).replace("\\", "/").replace(":", "\\:")

        inputs: List[str] = []
        if vis_kind == "video":
            inputs += ["-stream_loop", "-1", "-i", str(vis_path)]
            video_prep = (
                f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,"
                f"crop=1080:1920,eq=brightness=-0.06:contrast=1.06,"
                f"ass='{ass_escaped}'[vout]"
            )
        else:
            frames = max(60, int(round(duration * 30)))
            inputs += ["-loop", "1", "-framerate", "30", "-i", str(vis_path)]
            video_prep = (
                f"[0:v]scale=1440:2560:force_original_aspect_ratio=increase,"
                f"crop=1440:2560,"
                f"zoompan=z='min(zoom+0.0008,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps=30,"
                f"eq=brightness=-0.07:contrast=1.06,"
                f"ass='{ass_escaped}'[vout]"
            )

        inputs += ["-i", str(audio_path)]

        if music_path:
            inputs += ["-stream_loop", "-1", "-i", str(music_path)]
            filter_complex = (
                f"{video_prep};"
                f"[1:a]volume=1.0[va];"
                f"[2:a]volume=0.10[ma];"
                f"[va][ma]amix=inputs=2:duration=first:dropout_transition=2[aout]"
            )
            audio_map = "[aout]"
        else:
            filter_complex = video_prep
            audio_map = "1:a"

        encoders = ["h264_nvenc", "libx264"] if prefer_nvenc else ["libx264"]
        last_err = None
        for enc in encoders:
            enc_opts = (
                ["-c:v", "h264_nvenc", "-preset", "p4", "-cq", "22"]
                if enc == "h264_nvenc"
                else ["-c:v", "libx264", "-preset", "fast", "-crf", "21"]
            )
            cmd = [
                "ffmpeg",
                "-y",
                *inputs,
                "-filter_complex",
                filter_complex,
                "-map",
                "[vout]",
                "-map",
                audio_map,
                "-t",
                f"{duration:.2f}",
                "-pix_fmt",
                "yuv420p",
                *enc_opts,
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                str(out_mp4),
            ]
            proc = subprocess.run(cmd, capture_output=True, text=True)
            if proc.returncode == 0:
                print(f"[OK] ({enc}) Renderizado: {out_mp4.name} ({duration:.1f}s)")
                return out_mp4
            last_err = proc.stderr[-500:]
            print(f"[WARN] Falló {enc}, probando siguiente codificador...")

        raise RuntimeError(f"Error renderizando {stem}: {last_err}")


def main():
    parser = argparse.ArgumentParser(description="Render 9:16 videos locally with GPU acceleration.")
    parser.add_argument("--limit", type=int, default=5, help="Max videos to render")
    parser.add_argument("--no-whisper", action="store_true", help="Skip Whisper and use fast text-timed captions")
    parser.add_argument("--cpu", action="store_true", help="Force libx264 instead of RTX 4060 NVENC")
    args = parser.parse_args()

    manifest = (
        json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        if MANIFEST_PATH.exists()
        else {}
    )
    audios = sorted(
        [p for p in AUDIO_DIR.glob("*") if p.suffix.lower() in {".wav", ".mp3", ".m4a"}]
    )[: args.limit]

    if not audios:
        print("No hay audios en video-factory/audio_input/. Pega tus audios de Voicebox o corre generate_tts_fallback.py")
        sys.exit(0)

    for audio in audios:
        render_single(
            audio_path=audio,
            manifest=manifest,
            use_whisper=not args.no_whisper,
            prefer_nvenc=not args.cpu,
        )


if __name__ == "__main__":
    main()
