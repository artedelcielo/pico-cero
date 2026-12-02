"""Optional free batch TTS generator (edge-tts) when Voicebox audio is not yet dropped into audio_input/."""

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

import edge_tts

FACTORY_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = FACTORY_DIR / "output_scripts"
AUDIO_DIR = FACTORY_DIR / "audio_input"


async def synthesize_file(txt_path: Path, out_mp3: Path, voice: str) -> None:
    text = txt_path.read_text(encoding="utf-8").strip()
    if not text:
        return
    communicate = edge_tts.Communicate(text, voice, rate="+6%")
    await communicate.save(str(out_mp3))


async def run_batch(limit: int, voice: str, overwrite: bool) -> None:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    scripts = sorted(SCRIPTS_DIR.glob("*.txt"))[:limit]
    if not scripts:
        print("No hay guiones en output_scripts/. Ejecuta primero generate_scripts.py.")
        return

    for txt in scripts:
        stem = txt.stem
        existing_wav = AUDIO_DIR / f"{stem}.wav"
        existing_mp3 = AUDIO_DIR / f"{stem}.mp3"
        if not overwrite and (existing_wav.exists() or existing_mp3.exists()):
            print(f"[SKIP] Ya existe audio para {stem} (respetando Voicebox/audio previo)")
            continue
        await synthesize_file(txt, existing_mp3, voice)
        print(f"[OK] Audio generado: {existing_mp3.name}")


def main():
    parser = argparse.ArgumentParser(description="Generate free Mexican Spanish voiceovers.")
    parser.add_argument("--limit", type=int, default=5, help="Max number of scripts to synthesize")
    parser.add_argument(
        "--voice",
        type=str,
        default="es-MX-DaliaNeural",
        help="edge-tts voice (e.g. es-MX-DaliaNeural or es-MX-JorgeNeural)",
    )
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing mp3 files")
    args = parser.parse_args()
    asyncio.run(run_batch(args.limit, args.voice, args.overwrite))


if __name__ == "__main__":
    main()
