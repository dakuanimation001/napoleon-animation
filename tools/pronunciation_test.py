#!/usr/bin/env python3
"""Say every tricky name from the script with the chosen voice, one per line, with gaps,
so pronunciation can be judged by ear. Usage: tools/pronunciation_test.py <out.wav> [voice]"""
import sys, pathlib
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
root = pathlib.Path(__file__).resolve().parent.parent
voice = sys.argv[2] if len(sys.argv) > 2 else "bm_george"
NAMES = ["Ajaccio", "Joséphine", "Marengo", "Austerlitz", "Les Invalides", "Pratzen Heights",
         "Saint-Domingue", "Lodi", "Arcole", "Rivoli", "Brumaire", "Mamluk", "Campo Formio",
         "Notre-Dame", "Toulon", "Concordat", "Cossack", "Murat", "Barras", "Saint Helena"]
k = Kokoro(str(root / "models/kokoro-v1.0.onnx"), str(root / "models/voices-v1.0.bin"))
out, sr = [], 24000
for n in NAMES:
    s, sr = k.create(n + ".", voice=voice, speed=0.95, lang="en-gb")
    out += [s, np.zeros(int(sr * 0.9), dtype=np.float32)]
sf.write(sys.argv[1], np.concatenate(out), sr)
print(f"{len(NAMES)} names -> {sys.argv[1]}")
