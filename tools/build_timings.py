#!/usr/bin/env python3
"""Build napoleon/script/timings.json and regenerate napoleon/script/script.md
from narration.json plus the per-scene narration timings written by narrate.py.

Usage: tools/build_timings.py <narration_dir>   (the dir holding timings.json)
"""
import sys, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
nar = json.loads((root / "napoleon/script/narration.json").read_text())
src = json.loads((pathlib.Path(sys.argv[1]) / "timings.json").read_text())

PAD, LEAD, TAIL = 1.0, 1.5, 2.6   # pause after each scene, opening silence, end card
cur, rows = 0.0, []
n = len(src["scenes"])
for i, s in enumerate(src["scenes"]):
    lead = LEAD if i == 0 else 0.0
    tail = TAIL if i == n - 1 else 0.0
    dur = round(lead + s["speech_seconds"] + PAD + tail, 1)
    rows.append({**s, "start": round(cur, 1), "duration": dur,
                 "narration_start": round(cur + lead, 2), "end": round(cur + dur, 1)})
    cur += dur
out = {"voice": src["voice"], "speed": src["speed"], "pad_between_scenes": PAD,
       "lead_in": LEAD, "end_card": TAIL, "total_seconds": round(cur, 1), "scenes": rows}
(root / "napoleon/script/timings.json").write_text(json.dumps(out, indent=1))

def mmss(x): return f"{int(x // 60)}:{x % 60:04.1f}"
tm = {r["id"]: r for r in rows}
acts = {"Hook": "HOOK", "I": "ACT I: THE RISE", "II": "ACT II: THE POWER",
        "III": "ACT III: THE FALL", "Conclusion": "CONCLUSION"}
words = sum(s["words"] for s in nar["scenes"])
speech = sum(r["speech_seconds"] for r in rows)
L = ["# Napoleon Bonaparte: The Rise of an Emperor", "### Script v2 (DRAFT, awaiting approval)\n",
     f"- **Runtime:** {mmss(out['total_seconds'])} ({out['total_seconds']:.0f} s). Measured, not estimated: Kokoro narrated all {len(rows)} scenes ({words} words, {speech:.0f} s of speech), plus {PAD} s after each scene, a {LEAD:.0f} s lead-in and a {TAIL:.0f} s end card.",
     f"- **Voice:** `{nar['voice']}` at speed {nar['speed']}. Chosen by you after comparing `bm_lewis` and `am_michael`.",
     "- **Single source of truth:** the narration lives in `narration.json`. This file is generated from it and `timings.json` by `tools/build_timings.py`. Edit the JSON, not this file.",
     "- **Facts:** every claim is listed in `../sources/fact-check.md` with a status and a source.\n",
     "| # | Scene | Act | Start | Dur | Words |", "|---|---|---|---|---|---|"]
for s in nar["scenes"]:
    r = tm[s["id"]]
    L.append(f"| {s['id']} | {s['title']} | {s['act']} | {mmss(r['start'])} | {r['duration']:.0f} s | {s['words']} |")
L.append("\nTurning points: Toulon (1793), Brumaire (1799), Austerlitz (1805, the peak), Russia (1812, the break), Waterloo (1815, the end). Scene 9 is the balancing section on slavery, press control and political opposition.\n\n---\n")
last = None
for s in nar["scenes"]:
    if s["act"] != last:
        L.append(f"## {acts[s['act']]}\n"); last = s["act"]
    r = tm[s["id"]]
    L.append(f"### Scene {s['id']}: {s['title']} ({mmss(r['start'])} - {mmss(r['end'])})")
    L.append(s["text"] + "\n")
notes = (root / "napoleon/script/editorial-notes.md")
L.append("---\n")
L.append(notes.read_text().rstrip() + "\n")
(root / "napoleon/script/script.md").write_text("\n".join(L))
print(f"timings.json and script.md written: total {mmss(out['total_seconds'])}")
