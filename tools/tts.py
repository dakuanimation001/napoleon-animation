#!/usr/bin/env python3
"""Kokoro (ONNX) text-to-speech.
Usage: tools/tts.py <text-file> <out.wav> [voice] [speed]
Models are expected in ./models (not committed to git)."""
import sys, pathlib
import soundfile as sf
from kokoro_onnx import Kokoro

root = pathlib.Path(__file__).resolve().parent.parent
text = pathlib.Path(sys.argv[1]).read_text().strip()
out = sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "bm_george"
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 0.95

k = Kokoro(str(root / "models/kokoro-v1.0.onnx"), str(root / "models/voices-v1.0.bin"))
samples, sr = k.create(text, voice=voice, speed=speed, lang="en-gb")
sf.write(out, samples, sr)
print(f"wrote {out}: {len(samples)/sr:.2f}s @ {sr} Hz, voice={voice}")
