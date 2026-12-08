#!/usr/bin/env python3
"""Narrate every scene in napoleon/script/narration.json with Kokoro.
Writes one WAV per scene to the output dir and a timings JSON beside the script.
Usage: tools/narrate.py <out_dir> [voice] [speed]
Audio is never committed to git; timings.json (small) can be."""
import sys, json, pathlib
import soundfile as sf
from kokoro_onnx import Kokoro

root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "napoleon/script/narration.json").read_text())
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
voice = sys.argv[2] if len(sys.argv) > 2 else data["voice"]
speed = float(sys.argv[3]) if len(sys.argv) > 3 else data["speed"]
k = Kokoro(str(root / "models/kokoro-v1.0.onnx"), str(root / "models/voices-v1.0.bin"))
respell = data.get("respell", {})
def spoken(txt):
    for a, b in respell.items(): txt = txt.replace(a, b)
    return txt
timings, total = [], 0.0
for s in data["scenes"]:
    samples, sr = k.create(spoken(s["text"]), voice=voice, speed=speed, lang="en-gb")
    dur = len(samples) / sr
    sf.write(out / f"scene-{s['id']:02d}.wav", samples, sr)
    timings.append({"id": s["id"], "title": s["title"], "words": s["words"], "speech_seconds": round(dur, 2)})
    total += dur
    print(f"scene {s['id']:2d} {s['title']:20s} {s['words']:3d} words  {dur:5.1f}s", flush=True)
print(f"speech total {total:.1f}s  ({int(total//60)}:{total%60:04.1f})")
(out / "timings.json").write_text(json.dumps({"voice": voice, "speed": speed, "scenes": timings, "speech_total": round(total, 2)}, indent=1))
