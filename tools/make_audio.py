#!/usr/bin/env python3
"""Synthesize ambience, SFX and a temporary orchestral-style pad bed, then mix with narration.
usage: make_audio.py <narration_dir> <out.wav>
Deterministic (seeded). Voice ducks the music; final loudness is normalised afterwards with ffmpeg."""
import json, sys, pathlib, subprocess
import numpy as np
import soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
SR = 44100
rng = np.random.default_rng(2024)
plan = json.loads((ROOT / "napoleon/plan.json").read_text())
timings = json.loads((ROOT / "napoleon/script/timings.json").read_text())
FPS = plan["fps"]
total_s = plan["total_frames"] / FPS
N = int(total_s * SR) + SR
L = np.zeros(N); R = np.zeros(N)
SC = {s["id"]: s for s in plan["scenes"]}


_dt = json.loads((ROOT / "napoleon/script/design_timings.json").read_text())
_ds = [round(x["start"] * FPS) for x in _dt["scenes"]]
_dd = [(b - a) / FPS for a, b in zip(_ds, _ds[1:] + [round(_dt["total_seconds"] * FPS)])]
KS = {s["id"]: _dd[s["id"] - 1] / s["duration"] for s in plan["scenes"]}


def t0(scene, t):
    """Design-time offset (scene was authored longer) -> real film time."""
    return SC[scene]["start"] + t / KS[scene]


def put(buf, x, at, gain=1.0):
    i = int(at * SR)
    if i < 0:
        x = x[-i:]; i = 0
    if i >= len(buf) or len(x) == 0: return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i] * gain


def stereo(x, at, gain=1.0, pan=0.0):
    put(L, x, at, gain * (1 - max(0, pan))); put(R, x, at, gain * (1 + min(0, pan)))


def fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo: m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi: m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))


def noise(dur, lo=None, hi=None):
    n = int(dur * SR)
    return fft_filter(rng.standard_normal(n), lo, hi)


def env(n, a=.01, r=.2, curve=2.0):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na) ** 1
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** curve
    return e


def lfo(n, rate, depth, phase=0):
    return 1 - depth + depth * 0.5 * (1 + np.sin(2 * np.pi * rate * np.arange(n) / SR + phase))


# ---------- ambience ----------
def wind(a, b, g=.12):
    d = b - a; x = noise(d, 80, 700) * lfo(int(d * SR), .12, .6); x /= np.abs(x).max() + 1e-9
    x *= np.minimum(1, np.minimum(np.arange(len(x)) / (SR * 1.5), (len(x) - np.arange(len(x))) / (SR * 1.5)))
    stereo(x, a, g, .2); put(R, noise(d, 80, 700) * 0, a, 0)


def sea(a, b, g=.14):
    d = b - a; n = int(d * SR)
    for ch, ph in ((L, 0), (R, 1.7)):
        x = noise(d, 60, 900) * lfo(n, .09, .75, ph); x /= np.abs(x).max() + 1e-9
        x *= np.minimum(1, np.minimum(np.arange(n) / (SR * 1.5), (n - np.arange(n)) / (SR * 1.5)))
        put(ch, x, a, g)


def murmur(a, b, g=.1):
    d = b - a; n = int(d * SR)
    for ch in (L, R):
        x = noise(d, 180, 1400) * lfo(n, .3, .4, rng.uniform(0, 6)); x /= np.abs(x).max() + 1e-9
        x *= np.minimum(1, np.minimum(np.arange(n) / (SR * 1), (n - np.arange(n)) / (SR * 1)))
        put(ch, x, a, g)


def rain(a, b, g=.1):
    d = b - a; n = int(d * SR)
    for ch in (L, R):
        x = noise(d, 2500, 9000); x /= np.abs(x).max() + 1e-9
        x *= np.minimum(1, np.minimum(np.arange(n) / (SR * 1), (n - np.arange(n)) / (SR * 1)))
        put(ch, x, a, g)


def crackle(a, b, g=.12, density=40):
    d = b - a
    for _ in range(int(d * density)):
        at = a + rng.uniform(0, d); ln = int(rng.uniform(.002, .02) * SR)
        x = rng.standard_normal(ln) * np.linspace(1, 0, ln) ** 2
        stereo(fft_filter(x, 1500, 8000), at, g * rng.uniform(.2, 1), rng.uniform(-.6, .6))
    stereo(noise(d, 300, 1500) * .05 * np.minimum(1, np.arange(int(d * SR)) / SR), a, g * .5)


# ---------- sfx ----------
def cannon(at, g=.7, pan=0):
    n = int(1.8 * SR); tt = np.arange(n) / SR
    body = np.sin(2 * np.pi * (70 * np.exp(-tt * 3) + 28) * tt) * np.exp(-tt * 3.2)
    blast = fft_filter(rng.standard_normal(n), None, 1800) * np.exp(-tt * 6)
    x = body * .9 + blast * .8
    stereo(x / np.abs(x).max(), at, g, pan)
    stereo(fft_filter(rng.standard_normal(n), 100, 600) * np.exp(-tt * 1.6) * .15, at + .15, g, pan)


def thump(at, g=.6, f=55, dur=.5):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * (f * 1.8 * np.exp(-tt * 14) + f) * tt) * np.exp(-tt * 9)
    stereo(x, at, g)


def timp(at, g=.6, f=70):
    n = int(1.6 * SR); tt = np.arange(n) / SR
    x = (np.sin(2 * np.pi * (f * 1.5 * np.exp(-tt * 10) + f) * tt) + .3 * np.sin(2 * np.pi * f * 2.01 * tt)) * np.exp(-tt * 3.2)
    x += fft_filter(rng.standard_normal(n), 200, 2000) * np.exp(-tt * 60) * .3
    stereo(x, at, g)


def snare(at, g=.3):
    n = int(.22 * SR); tt = np.arange(n) / SR
    stereo(fft_filter(rng.standard_normal(n), 1200, 7000) * np.exp(-tt * 22), at, g)


def roll(a, b, g=.25, step=.06):
    t = a; k = 0
    while t < b:
        snare(t, g * (0.3 + 0.7 * (t - a) / (b - a))); t += step * (1 - .4 * (t - a) / (b - a)); k += 1


def bell(at, f=440, g=.3, dur=5.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * d) for r, a, d in ((.5, .5, .6), (1, 1, .8), (1.19, .5, 1.1), (1.56, .4, 1.5), (2.0, .5, 1.6), (2.51, .25, 2.4), (3.3, .2, 3)))
    stereo(x / np.abs(x).max(), at, g, .1)


def quill(at, dur=1.2, g=.12):
    t = at
    while t < at + dur:
        ln = int(rng.uniform(.05, .13) * SR)
        x = fft_filter(rng.standard_normal(ln), 2500, 9000) * np.hanning(ln)
        stereo(x, t, g, -.2); t += rng.uniform(.12, .3)


def tick(a, b, step=1.0, g=.12, f=1800):
    t = a
    while t < b:
        n = int(.03 * SR); tt = np.arange(n) / SR
        stereo(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 180) + fft_filter(rng.standard_normal(n), 2000, 6000) * np.exp(-tt * 200) * .5, t, g)
        t += step


def swish(at, dur=.7, g=.15):
    n = int(dur * SR); x = noise(dur, 1000, 6000) * np.hanning(n); stereo(x / np.abs(x).max(), at, g)


def clink(at, g=.15):
    n = int(.5 * SR); tt = np.arange(n) / SR; f = rng.choice([2400, 3100, 3700, 4300])
    stereo((np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 1.5 * tt)) * np.exp(-tt * 14), at, g, rng.uniform(-.5, .5))


def gavel(at, g=.4):
    n = int(.25 * SR); tt = np.arange(n) / SR
    stereo(np.sin(2 * np.pi * 260 * tt) * np.exp(-tt * 40) + fft_filter(rng.standard_normal(n), 800, 5000) * np.exp(-tt * 60) * .7, at, g)


def creak(at, dur=1.2, g=.06):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * (180 + 40 * np.sin(tt * 5)) * tt) * np.sin(np.pi * tt / dur) ** 2 * (0.5 + .5 * rng.standard_normal(n) * .2)
    stereo(fft_filter(x, 120, 900), at, g)


def gull(at, g=.05):
    n = int(.7 * SR); tt = np.arange(n) / SR
    f = 1500 + 700 * np.sin(np.pi * tt / .7)
    stereo(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / .7) ** 2, at, g, rng.uniform(-.7, .7))


# Clean mix: no ambience or repeated rhythm effects. Only a few one-shot accents remain (cannon, bell, gavel).
CLEAN = True
if CLEAN:
    def _noop(*a, **k): return None
    wind = sea = murmur = rain = crackle = tick = creak = gull = quill = swish = clink = roll = snare = timp = thump = _noop

# ---------- music bed ----------
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)


def pad(notes, a, b, g, bright=1800, trem=.0, fade=2.0):
    d = b - a + 2 * fade; n = int(d * SR); tt = np.arange(n) / SR
    out_l = np.zeros(n); out_r = np.zeros(n)
    for k, m in enumerate(notes):
        f = hz(m)
        for det, ch in ((-.004, out_l), (.0, out_l), (.004, out_r), (.0, out_r)):
            fr = f * (1 + det)
            ph = rng.uniform(0, 6.28)
            w = sum(np.sin(2 * np.pi * fr * h * tt + ph * h) / h ** 1.15 for h in range(1, 7))
            ch += w * (1 + .15 * np.sin(2 * np.pi * (.17 + k * .03) * tt + ph))
    amp = np.minimum(1, np.minimum(tt / fade, (d - tt) / fade)) ** 1.5
    if trem: amp = amp * lfo(n, 5.2, trem)
    for ch, buf in ((out_l, L), (out_r, R)):
        y = fft_filter(ch, 40, bright); y = y / (np.abs(y).max() + 1e-9)
        put(buf, y * amp, a - fade, g)


def pluck(a, notes, g=.15, step=.5, n_rep=8):
    for i in range(n_rep):
        m = notes[i % len(notes)]; n = int(1.4 * SR); tt = np.arange(n) / SR
        f = hz(m); x = (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * 2 * f * tt) + .15 * np.sin(2 * np.pi * 3 * f * tt)) * np.exp(-tt * 3.5)
        stereo(x, a + i * step, g, rng.uniform(-.4, .4))


def brass(a, b, notes, g=.3):
    pad(notes, a, b, g, bright=2600, fade=1.2)


# scene moods: (chord midi list, music gain, bright)
MOOD = {
    1: ([38, 45, 50, 53, 57], .5, 1400), 2: ([43, 50, 55, 59, 62], .42, 1500), 3: ([38, 45, 50, 53], .5, 1300), 4: ([36, 43, 48, 51], .42, 1200),
    5: ([41, 48, 53, 57, 60], .5, 1800), 6: ([38, 45, 50, 53], .42, 1500), 7: ([36, 43, 48, 51], .45, 1200), 8: ([43, 50, 55, 59], .4, 1800),
    9: ([33, 40], .22, 700), 10: ([38, 45, 50, 54, 57], .55, 2200), 11: ([33, 40, 45, 48], .5, 1100), 12: ([31, 38, 43, 46], .45, 1100),
    13: ([33, 40, 45, 48], .5, 1200), 14: ([31, 38, 43], .32, 900), 15: ([43, 50, 55, 59, 62], .55, 2000),
}
for s in range(1, 16):
    ch, g, br = MOOD[s]
    a, b = SC[s]["start"], SC[s]["start"] + SC[s]["duration"]
    pad(ch, a, b, g * .5, br)
pluck(t0(2, 0), [67, 71, 74, 79], .14, .55, 30)
pluck(t0(8, 0), [67, 71, 74, 79, 83], .13, .45, 34)
pluck(t0(5, 0), [65, 69, 72, 77], .12, .5, 38)
brass(t0(5, 17.3), t0(5, 20.8), [53, 60, 65, 69, 72], .22)
brass(t0(10, 23.4), t0(10, 26.9), [50, 57, 62, 66, 69, 74], .32)
brass(t0(15, 3.8), t0(15, 22), [43, 50, 55, 59, 62], .2)
brass(t0(15, 22), t0(15, 26.6), [43, 47, 50, 55], .24)
brass(t0(1, 11.5), t0(1, 17), [50, 57, 62, 65, 69], .16)

# ---------- ambience + sfx per scene ----------
# scene 1
murmur(t0(1, 0), t0(1, 11), .1); sea(t0(1, 11), t0(1, 20.7), .12); bell(t0(1, 8.3), 330, .3)
for i in range(6): timp(t0(1, 16.0 + i * .9), .35 + .02 * i, 62)
# scene 2
sea(t0(2, 5.7), t0(2, 9), .1); [gull(t0(2, 6 + k * .9)) for k in range(3)]; bell(t0(2, 8.9), 520, .14, 2.5); murmur(t0(2, 9), t0(2, 13.8), .05); quill(t0(2, 15.4), 1.8); wind(t0(2, 0), t0(2, 6), .05)
# scene 3
sea(t0(3, 0), t0(3, 13.4), .09); [cannon(t0(3, 8 + 2.4 + i * .9), .45) for i in range(3)]; [timp(t0(3, 13.4 + k * .7), .45, 68) for k in range(8)]
[cannon(t0(3, 13.4 + 1.0 + i * 1.1), .5, rng.uniform(-.5, .5)) for i in range(5)]; crackle(t0(3, 17), t0(3, 23.3), .1); wind(t0(3, 17), t0(3, 23.3), .06)
# scene 4
murmur(t0(4, 0), t0(4, 5.2), .14); roll(t0(4, 3.8), t0(4, 5.2), .3); cannon(t0(4, 5.2), .9); wind(t0(4, 6.5), t0(4, 14.7), .1)
# scene 5
[timp(t0(5, k * 1.0), .22, 78) for k in range(0, 17)]; [snare(t0(5, 1.5 + k * 1.0), .08) for k in range(15)]; [cannon(t0(5, 10.7 + i * 1.2), .22) for i in range(2)]
# scene 6
wind(t0(6, 0), t0(6, 8.9), .1); [thump(t0(6, 4.2 + k * .6), .35, 80) for k in range(8)]; [cannon(t0(6, 8.9 + .8 + i), .4, rng.uniform(-.6, .6)) for i in range(5)]
crackle(t0(6, 9.5), t0(6, 14.7), .1); sea(t0(6, 14.7), t0(6, 21.8), .1); [creak(t0(6, 15 + k * 2.2)) for k in range(3)]
# scene 7
murmur(t0(7, 0), t0(7, 7.9), .12); gavel(t0(7, 1.0)); murmur(t0(7, 7.9), t0(7, 9.5), .3); [thump(t0(7, 9.3 + k * .55), .4, 60) for k in range(8)]; tick(t0(7, 13.4), t0(7, 19.8), 1.0, .1)
# scene 8
[clink(t0(8, 6.5 + k * .18)) for k in range(10)]; bell(t0(8, 9.3), 220, .18, 4); [thump(t0(8, 14.5), .6, 50)]
# scene 9: quiet
tick(t0(9, 0), t0(9, 28), 1.2, .06); quill(t0(9, 1.0), 1.4); thump(t0(9, 4.9), .5, 48); sea(t0(9, 8.9), t0(9, 13.6), .06); [creak(t0(9, 9 + k * 1.8), 1.1, .04) for k in range(2)]
for bt in (0.8, 2.1, 3.4, 4.7):
    for k in range(10): thump(t0(9, 20.7 + bt + k * .035), .12, 50 + k * 2, .25)
# scene 10
[swish(t0(10, x), .9, .12) for x in (2.0, 5.0)]; bell(t0(10, 9.9), 392, .22, 4); wind(t0(10, 12.2), t0(10, 20), .06)
[timp(t0(10, 15.0 + k * .8 - (k * k) * .01), .3 + .025 * k, 66) for k in range(10)]; [timp(t0(10, 23.4 + k * 1.0), .5, 73) for k in range(3)]
# scene 11
wind(t0(11, 0), t0(11, 22.3), .13); timp(t0(11, 0), .5, 55); timp(t0(11, 8.3), .5, 55); bell(t0(11, 8.6), 260, .14, 5); bell(t0(11, 10.5), 311, .1, 5); crackle(t0(11, 8.3), t0(11, 13.4), .14, 60)
[timp(t0(11, 13.4 + k * 1.5), .3, 52) for k in range(4)]
# scene 12
[cannon(t0(12, k * 1.3), .18) for k in range(5)]; bell(t0(12, 7.9), 247, .25, 5); bell(t0(12, 9.0), 294, .2, 5); quill(t0(12, 10.9), 1.5); sea(t0(12, 13.6), t0(12, 16.9), .11)
# scene 13
sea(t0(13, 0), t0(13, 6.9), .12); [timp(t0(13, 10.4 + k * .5 - k * .015), .25 + .03 * k, 66) for k in range(10)]
[cannon(t0(13, 10.4 + 1.3 + i * 1.4), .4, rng.uniform(-.6, .6)) for i in range(5)]; rain(t0(13, 10.4), t0(13, 19.4), .12); wind(t0(13, 0), t0(13, 19.4), .06)
# scene 14
sea(t0(14, 0), t0(14, 15.8), .14); wind(t0(14, 0), t0(14, 15.8), .1); tick(t0(14, 4.8), t0(14, 12), 1.5, .08, 1500); bell(t0(14, 13.6), 196, .25, 6)
# scene 15
[bell(t0(15, k * 1.4), 233, .18, 5) for k in range(3)]; wind(t0(15, 0), t0(15, 3.9), .06); [bell(t0(15, 23.4), 130, .3, 5)]

# ---------- voice ----------
vL = np.zeros(N); vR = np.zeros(N)
nd = pathlib.Path(sys.argv[1])
for s, row in zip(plan["scenes"], timings["scenes"]):
    x, sr = sf.read(nd / f"scene-{s['id']:02d}.wav")
    if x.ndim > 1: x = x.mean(1)
    n = int(len(x) * SR / sr)
    x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    at = s["start"] + row["narration_start"] - row["start"]
    put(vL, x, at); put(vR, x, at)
vo = (vL + vR) / 2
# duck: envelope of voice
win = int(.25 * SR)
e = np.sqrt(np.convolve(vo ** 2, np.ones(win) / win, mode="same"))
e = np.convolve(e / (e.max() + 1e-9), np.ones(int(.4 * SR)) / int(.4 * SR), mode="same")
duck = 1 - .55 * np.clip(e * 5, 0, 1)
musicL, musicR = L * duck, R * duck
mix = np.stack([vL * 1.0 + musicL * .9, vR * 1.0 + musicR * .9], 1)
mix = mix[: int(total_s * SR)]
fadeout = int(1.5 * SR)
mix[-fadeout:] *= np.linspace(1, 0, fadeout)[:, None]
mix /= max(1.0, np.abs(mix).max() / .95)
sf.write(sys.argv[2], mix.astype(np.float32), SR)
print("wrote", sys.argv[2], round(len(mix) / SR, 2), "s", "peak", round(float(np.abs(mix).max()), 3))
