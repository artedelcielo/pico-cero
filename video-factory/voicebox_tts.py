"""Generate local Spanish narration via Voicebox (http://127.0.0.1:17493) + word timestamps via faster-whisper."""

from __future__ import annotations

import argparse
import json
import time
import urllib.request
from pathlib import Path
from typing import Dict, List

VOICEBOX_URL = "http://127.0.0.1:17493"

VOICE_PRESETS: Dict[str, str] = {
    "cerebrito": "bd2b70cf-984f-4ad4-9bfe-b05417c3c940",   # Cerebrito Voz Latina
    "curioso": "76242f78-02b9-443d-bd8d-7ae6832185c4",     # El Curioso Espacial
    "jose": "5d94728d-719f-40b1-ac4c-e4e746bece4a",        # Jose Valdivia
    "nico": "bbbffbe1-6df2-4bd9-8748-4c9739235e51",        # Nico Voz Latina
}


def generate_voicebox_audio(text: str, profile_id: str, out_wav: Path, language: str = "es") -> float:
    payload = json.dumps(
        {
            "profile_id": profile_id,
            "text": text,
            "language": language,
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
    # Poll status cleanly (Voicebox /history returns structured JSON; /status may stream SSE)
    status = data.get("status", "pending")
    duration = float(data.get("duration") or 0.0)
    deadline = time.time() + 180
    while status not in {"completed", "failed", "cancelled"} and time.time() < deadline:
        time.sleep(1.5)
        try:
            with urllib.request.urlopen(f"{VOICEBOX_URL}/history", timeout=30) as hresp:
                hdata = json.loads(hresp.read().decode("utf-8"))
                items = hdata if isinstance(hdata, list) else hdata.get("items", hdata.get("history", []))
                match = next((x for x in items if x.get("id") == gen_id), None)
                if match:
                    status = match.get("status", status)
                    duration = float(match.get("duration") or duration)
                    if status in {"failed", "cancelled"}:
                        raise RuntimeError(f"Voicebox generation failed: {match.get('error')}")
        except urllib.error.URLError:
            pass

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(f"{VOICEBOX_URL}/audio/{gen_id}", timeout=60) as aresp:
        out_wav.write_bytes(aresp.read())

    return duration


def transcribe_words(wav_path: Path, out_json: Path) -> List[Dict]:
    import torch
    from faster_whisper import WhisperModel

    device = "cuda" if torch.cuda.is_available() else "cpu"
    compute_type = "float16" if device == "cuda" else "int8"
    model = WhisperModel("small", device=device, compute_type=compute_type)
    segments, _ = model.transcribe(str(wav_path), language="es", word_timestamps=True)

    words: List[Dict] = []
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

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(words, indent=2, ensure_ascii=False), encoding="utf-8")
    return words


def main():
    parser = argparse.ArgumentParser(description="Generate Voicebox speech + word transcript.")
    parser.add_argument("--voice", default="cerebrito", choices=list(VOICE_PRESETS.keys()))
    parser.add_argument("--text", required=True)
    parser.add_argument("--out-wav", required=True)
    parser.add_argument("--out-json", required=True)
    args = parser.parse_args()

    out_wav = Path(args.out_wav)
    out_json = Path(args.out_json)
    dur = generate_voicebox_audio(args.text, VOICE_PRESETS[args.voice], out_wav)
    words = transcribe_words(out_wav, out_json)
    print(f"Voicebox audio: {out_wav} ({dur:.2f}s), {len(words)} palabras transcritas -> {out_json}")


if __name__ == "__main__":
    main()
