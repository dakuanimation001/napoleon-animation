#!/usr/bin/env python3
"""Build English subtitles synchronized with the narration.

How the timing is found (no per-word timestamps are available from the
Whisper ONNX model, so this uses the audio itself):
  1. Split each scene's narration into phrases at , . ; : (the pauses Kokoro makes).
  2. Detect the real pauses in the scene's WAV with ffmpeg silencedetect and snap
     each phrase boundary to the nearest detected pause.
  3. Spread the words inside a phrase by character weight.
  4. Check every phrase with Whisper (base.en): the audio slice for each phrase
     must transcribe to roughly the phrase's own words.
Spoken numbers are shown as numerals in the subtitle text.

Usage: tools/subtitles.py <narration_dir> [--no-whisper]
Writes napoleon/script/subtitles.{srt,vtt,json}
"""
import sys, re, json, pathlib, subprocess, difflib
import numpy as np
import soundfile as sf

root = pathlib.Path(__file__).resolve().parent.parent
narr_dir = pathlib.Path(sys.argv[1])
use_whisper = "--no-whisper" not in sys.argv
nar = json.loads((root / "napoleon/script/narration.json").read_text())
tim = {r["id"]: r for r in json.loads((root / "napoleon/script/timings.json").read_text())["scenes"]}

MAX_LINE, MAX_CHARS, MAX_CUE_S, MIN_CUE_S = 42, 74, 6.0, 1.2

# ---- spoken form -> subtitle form -------------------------------------------------
DISPLAY = {
    "December second": "December 2",
    "the fifteenth of August": "15 August", "the sixteenth of December": "16 December",
    "the ninth of November": "9 November", "the eighteenth of June": "18 June", "the fifth of May": "5 May",
    "forty-second of fifty-eight": "42nd of 58",
    "sixteen-year-old": "16-year-old", "Nearly twenty years": "Nearly 20 years",
    "twenty-four": "24", "twenty-six": "26", "fifty-one": "51",
    "forty thousand": "40,000", "seventy thousand": "70,000", "ninety thousand": "90,000",
    "eleven days": "11 days", "more than seventy": "more than 70",
    "seventeen sixty-nine": "1769", "seventeen eighty-five": "1785", "seventeen ninety-three": "1793",
    "seventeen ninety-four": "1794", "seventeen ninety-five": "1795", "seventeen ninety-six": "1796",
    "seventeen ninety-eight": "1798", "seventeen ninety-nine": "1799",
    "eighteen oh-two": "1802", "eighteen oh-four": "1804", "eighteen twelve": "1812",
    "eighteen thirteen": "1813", "eighteen fourteen": "1814", "eighteen fifteen": "1815",
    "eighteen twenty-one": "1821", "eighteen forty-eight": "1848",
}
_pat = re.compile("|".join(r"\b" + re.escape(k) + r"\b" for k in sorted(DISPLAY, key=len, reverse=True)))
def show(text): return _pat.sub(lambda m: DISPLAY[m.group(0)], text)

# ---- helpers ----------------------------------------------------------------------
def phrases_of(text):
    return [p.strip() for p in re.findall(r"[^,.;:]+[,.;:]?", text) if p.strip()]

def silences(wav, dur):
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", str(wav), "-af", "silencedetect=noise=-38dB:d=0.08",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    res = []
    for i, s in enumerate(st):
        e = en[i] if i < len(en) else dur
        res.append((s, e))
    return res

def align(phrases, wav):
    a, sr = sf.read(str(wav), dtype="float32"); dur = len(a) / sr
    sil = silences(wav, dur)
    lead = sil[0][1] if sil and sil[0][0] < 0.02 else 0.0           # leading silence
    trail = sil[-1][0] if sil and sil[-1][1] >= dur - 0.03 else dur  # trailing silence
    inner = [s for s in sil if s[0] > lead + 0.02 and s[1] < trail - 0.02 + 0.03 and not (s[1] >= dur - 0.03)]
    speech = trail - lead
    chars = [len(re.sub(r"\s", "", p)) for p in phrases]
    pause = [(7 if p.endswith(".") else 4) for p in phrases]
    total = sum(chars) + sum(pause[:-1])
    cum, exp = 0.0, []
    for k in range(len(phrases) - 1):          # expected midpoint of the pause after phrase k
        cum += chars[k]
        exp.append(lead + speech * (cum + pause[k] / 2) / total)
        cum += pause[k]
    chosen, used_prev, flags = [], lead, []
    for k, e in enumerate(exp):
        best, best_sc = None, 9e9
        for (s, en) in inner:
            mid = (s + en) / 2
            if mid <= used_prev + 0.05: continue
            sc = abs(mid - e) - 0.6 * (en - s)
            if abs(mid - e) <= 0.9 and sc < best_sc: best, best_sc = (s, en), sc
        if best is None:
            half = 0.1
            best = (e - half, e + half); flags.append(k)
        chosen.append(best); used_prev = (best[0] + best[1]) / 2
    starts = [lead] + [c[1] for c in chosen]
    ends = [c[0] for c in chosen] + [trail]
    return [(s, e) for s, e in zip(starts, ends)], flags, sr, a

def words_timed(disp, s, e):
    ws = disp.split()
    w = [len(x) + 1 for x in ws]; tot = sum(w); t = s; out = []
    for x, wt in zip(ws, w):
        d = (e - s) * wt / tot; out.append((x, t, t + d)); t += d
    return out

DANGLING = {"a","an","the","of","to","in","on","at","his","her","their","and","but","with","from","by","for","as","that","which","than","into","its"}
def wrap(words):
    """Return up to 2 lines each <= MAX_LINE, or None. Prefers breaks after punctuation,
    avoids ending a line on a function word, then balances line length."""
    text = " ".join(words)
    if len(text) <= MAX_LINE: return [text]
    best = None
    for i in range(1, len(words)):
        l1, l2 = " ".join(words[:i]), " ".join(words[i:])
        if len(l1) <= MAX_LINE and len(l2) <= MAX_LINE:
            score = abs(len(l1) - len(l2))
            if re.search(r"[,.;:]$", l1): score -= 15
            if words[i - 1].lower().strip(",.;:") in DANGLING: score += 12
            if re.match(r"\d{4}\b", words[i]): score += 20       # do not split a date from its year
            if words[i][0].isupper() and not re.search(r"[.!?:;,]$", words[i - 1]): score += 18   # keep names together
            if best is None or score < best[0]: best = (score, [l1, l2])
    return best[1] if best else None

def split_group(g):
    """Split a too-long run of timed words into two cues at the most natural break."""
    ws = [w[0] for w in g]; best = None
    for i in range(1, len(g)):
        if wrap(ws[:i]) is None and len(" ".join(ws[:i])) > MAX_CHARS: continue
        score = abs(len(" ".join(ws[:i])) - len(" ".join(ws[i:])))
        if re.search(r"[,.;:]$", ws[i - 1]): score -= 25
        if ws[i - 1].lower().strip(",.;:") in DANGLING: score += 15
        if re.match(r"\d{4}\b", ws[i]): score += 20
        if ws[i][0].isupper() and not re.search(r"[.!?:;,]$", ws[i - 1]): score += 18
        if best is None or score < best[0]: best = (score, i)
    i = best[1] if best else len(g) // 2
    return [g[:i], g[i:]]

# ---- Whisper check ----------------------------------------------------------------
NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million oh first second third fourth fifth sixth seventh eighth ninth tenth sixteenth eighteenth fifteenth".split())
def norm_words(t):
    ws = re.findall(r"[a-zà-ÿ'’-]+", t.lower().replace("-", " ").replace("’", "'"))
    return [w for w in ws if w not in NUMW and not any(c.isdigit() for c in w)]

recog = None
if use_whisper:
    import sherpa_onnx
    d = root / "models/whisper/sherpa-onnx-whisper-base.en/"
    recog = sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=str(d / "base.en-encoder.int8.onnx"), decoder=str(d / "base.en-decoder.int8.onnx"),
        tokens=str(d / "base.en-tokens.txt"), language="en", num_threads=2)

def whisper_text(a, sr, s, e):
    seg = a[max(0, int((s - 0.2) * sr)): int((e + 0.2) * sr)]
    st = recog.create_stream(); st.accept_waveform(sr, seg); recog.decode_stream(st)
    return st.result.text

# ---- main -------------------------------------------------------------------------
cues_out, report, flagged_whisper, interpolated = [], [], [], []
all_cues = []
audio = {}
for sc in nar["scenes"]:
    sid = sc["id"]; wav = narr_dir / f"scene-{sid:02d}.wav"
    base = tim[sid]["narration_start"]
    ph = phrases_of(sc["text"])
    spans, flags, sr, a = align(ph, wav)
    for k in flags: interpolated.append((sid, k + 1, ph[k]))
    phr = []
    audio[sid] = (a, sr)
    for p, (s, e) in zip(ph, spans):
        phr.append({"spoken": p, "display": show(p), "start": s, "end": e})
    # group phrases into cues
    cur = []
    def flush():
        global cur
        if not cur: return
        ws = []
        for q in cur: ws += words_timed(q["display"], q["start"], q["end"])
        # split further if it cannot wrap in 2 lines
        groups = [ws]
        while True:
            g = groups[-1]
            if wrap([w[0] for w in g]) is not None: break
            groups[-1:] = split_group(g)
        for g in groups:
            all_cues.append({"scene": sid, "start": base + g[0][1], "end": base + g[-1][2],
                             "ls": g[0][1], "le": g[-1][2], "lines": wrap([w[0] for w in g])})
        cur = []
    for q in phr:
        if cur:
            joined = " ".join(x["display"] for x in cur + [q])
            dur = q["end"] - cur[0]["start"]
            sentence_done = cur[-1]["display"].endswith(".") and len(" ".join(x["display"] for x in cur)) >= 14
            if len(joined) > MAX_CHARS or dur > MAX_CUE_S or sentence_done: flush()
        cur.append(q)
    flush()

# Whisper check on whole cues (2 to 6 s of audio is long enough to transcribe reliably)
if recog:
    for c in all_cues:
        a, sr = audio[c["scene"]]
        hyp = whisper_text(a, sr, c["ls"], c["le"])
        spoken = " ".join(c["lines"])
        ratio = difflib.SequenceMatcher(None, norm_words(spoken), norm_words(hyp)).ratio()
        if ratio < 0.8 and len(norm_words(spoken)) >= 3:
            flagged_whisper.append((c["scene"], spoken, hyp, round(ratio, 2)))
n_checked = len(all_cues)

# timing polish: small lead, hold, minimum duration, no overlap
for i, c in enumerate(all_cues):
    c["start"] = max(0.0, c["start"] - 0.05)
    c["end"] = c["end"] + 0.15
    if c["end"] - c["start"] < MIN_CUE_S: c["end"] = c["start"] + MIN_CUE_S
for i in range(len(all_cues) - 1):
    if all_cues[i]["end"] > all_cues[i + 1]["start"] - 0.02:
        all_cues[i]["end"] = all_cues[i + 1]["start"] - 0.02
for i, c in enumerate(all_cues):                      # slow fast cues down by holding through the following pause
    need = len(" ".join(c["lines"])) / 17.0
    limit = (all_cues[i + 1]["start"] - 0.02) if i + 1 < len(all_cues) else c["end"] + 1.0
    if c["end"] - c["start"] < need: c["end"] = min(limit, c["start"] + need)

def ts(t, comma=True):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}{',' if comma else '.'}{ms:03d}"

srt, vtt = [], ["WEBVTT\n"]
for i, c in enumerate(all_cues, 1):
    body = "\n".join(c["lines"])
    srt.append(f"{i}\n{ts(c['start'])} --> {ts(c['end'])}\n{body}\n")
    vtt.append(f"{ts(c['start'], False)} --> {ts(c['end'], False)}\n{body}\n")
out = root / "napoleon/script"
(out / "subtitles.srt").write_text("\n".join(srt))
(out / "subtitles.vtt").write_text("\n".join(vtt))
(out / "subtitles.json").write_text(json.dumps(
    [{"scene": c["scene"], "start": round(c["start"], 2), "end": round(c["end"], 2), "text": " ".join(c["lines"]), "lines": c["lines"]} for c in all_cues],
    indent=1, ensure_ascii=False))

# ---- report -----------------------------------------------------------------------
cps = [len(" ".join(c["lines"])) / (c["end"] - c["start"]) for c in all_cues]
print(f"{len(all_cues)} cues, last ends {ts(all_cues[-1]['end'])}")
print(f"reading speed: median {np.median(cps):.1f} chars/s, max {max(cps):.1f}")
print(f"cue length: shortest {min(c['end']-c['start'] for c in all_cues):.2f}s, longest {max(c['end']-c['start'] for c in all_cues):.2f}s")
print(f"longest line: {max(len(l) for c in all_cues for l in c['lines'])} chars")
print(f"phrase boundaries with no matching pause (interpolated): {len(interpolated)}")
for x in interpolated: print("   scene %d phrase %d: %s" % x)
if recog:
    print(f"whisper check on {n_checked} cues: {len(flagged_whisper)} below 0.8 similarity")
    for sid, p, hyp, r in flagged_whisper: print(f"   scene {sid} [{r}] script: {p!r}  whisper: {hyp!r}")
