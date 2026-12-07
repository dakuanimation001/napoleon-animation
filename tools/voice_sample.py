#!/usr/bin/env python3
"""Render the same comparison paragraph with several Kokoro voices.
Usage: tools/voice_sample.py <out_dir> <voice> [<voice> ...]"""
import sys, json, pathlib
import soundfile as sf
from kokoro_onnx import Kokoro

root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "napoleon/script/narration.json").read_text())
hook = data["scenes"][0]["text"]
names = "Then, the names: Ajaccio. Joséphine. Marengo. Austerlitz. Les Invalides."
text = hook + " " + names
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
k = Kokoro(str(root / "models/kokoro-v1.0.onnx"), str(root / "models/voices-v1.0.bin"))
for v in sys.argv[2:]:
    lang = "en-gb" if v.startswith(("b",)) else "en-us"
    samples, sr = k.create(text, voice=v, speed=0.95, lang=lang)
    sf.write(out / f"voice-{v}.wav", samples, sr)
    print(f"{v}: {len(samples)/sr:.1f}s ({lang})", flush=True)
