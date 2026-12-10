"""Studio library: original cut-paper SVG helpers and scene assembly for the Napoleon film.
Everything is deterministic (seeded PRNG). All coordinates are in a 1920x1080 frame."""
import json, math, random, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAPS = json.loads((ROOT / "napoleon/lib/maps.json").read_text())

INK, PLUM, EMBER, GOLD, PARCH, SLATE = "#140d0a", "#3a1d2a", "#d9743a", "#d9a441", "#f3e6c8", "#5b6b7a"
BLUE, WHITE, RED = "#2f4f9e", "#e8e0d0", "#b8312f"


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ---------- backdrops ----------
def grad(id_, stops, vertical=True):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    d = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<linearGradient id="{id_}" {d}>{s}</linearGradient>'


def sky(id_, stops, y0=0, y1=1080, x=-300, w=2520):
    return f'<defs>{grad(id_, stops)}</defs><rect x="{x}" y="{y0}" width="{w}" height="{y1 - y0}" fill="url(#{id_})"/>'


def glow(cx, cy, r, col, core=None, op=1.0):
    gid = f"g{abs(hash((cx, cy, r, col))) % 99999}"
    s = (f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
         f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})"/>')
    if core:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r * 0.16:.0f}" fill="{core}"/>'
    return s


def stars(seed, n, y1=520, col=PARCH, x0=-200, x1=2120):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(0, y1):.0f}" r="{r.choice([1, 1.4, 1.8, 2.4]):.1f}" fill="{col}" opacity="{r.uniform(.35, .95):.2f}"/>' for _ in range(n))


def ridge(y, amp, col, seed, x0=-300, x1=2220, step=90, rough=1.0, bottom=1200):
    r = random.Random(seed)
    pts, x, yy = [], x0, y
    while x <= x1:
        yy = y + math.sin(x / 260 + seed) * amp * .6 + r.uniform(-amp, amp) * .4 * rough
        pts.append((x, yy))
        x += step
    d = f"M{x0},{bottom} L" + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f" L{x1},{bottom}Z"
    return f'<path d="{d}" fill="{col}"/>'


def ground(y, col, x0=-300, x1=2220, bottom=1200):
    return f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{bottom - y}" fill="{col}"/>'


def clouds(seed, n, y0, y1, col, op=.5, x0=-200, x1=2100):
    r = random.Random(seed)
    return "".join(f'<ellipse cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" rx="{r.uniform(160, 420):.0f}" ry="{r.uniform(14, 36):.0f}" fill="{col}" opacity="{op}"/>' for _ in range(n))


def sea(y, c1, c2, seed=3, bottom=1200, x0=-300, x1=2220):
    r = random.Random(seed)
    s = f'<defs>{grad("sea%d" % seed, [(0, c1), (1, c2)])}</defs><rect x="{x0}" y="{y}" width="{x1 - x0}" height="{bottom - y}" fill="url(#sea{seed})"/>'
    for i in range(26):
        yy = y + 12 + i * (bottom - y) / 26 * 1.0
        x = r.uniform(x0, x1)
        w = 60 + i * 9
        s += f'<path class="wv" d="M{x:.0f},{yy:.0f} q{w / 4:.0f},-{4 + i * .4:.1f} {w / 2:.0f},0 t{w / 2:.0f},0" fill="none" stroke="{PARCH}" stroke-opacity=".16" stroke-width="2"/>'
    return s


# ---------- props / symbols ----------
SYMBOLS = """
<symbol id="sol" overflow="visible"><path d="M-6,0V-26H0V0ZM1,0V-26H7V0Z" fill="#e4dccb"/><path d="M-7,0V-7H0V0ZM1,0V-7H8V0Z" fill="#17110e"/><path d="M-9.5,-26L-10.5,-52Q0,-58 10.5,-52L9.5,-26Z" fill="currentColor"/><path d="M0,-52Q10,-52 10.5,-52L9.5,-26H0Z" fill="#000" opacity=".2"/><path d="M-9,-50L9,-30M9,-50L-9,-30" stroke="#e8e0d0" stroke-width="2.6"/><path d="M-10,-49L-14,-34M10,-49L13,-40" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/><circle cx="0" cy="-60" r="5.6" fill="#cf9f78"/><path d="M-6.5,-62h13v-13h-13Z" fill="#17110e"/><path d="M-6.5,-63h13v2h-13Z" fill="#d9a441"/><circle cx="0" cy="-77" r="2.6" fill="#b8312f"/><path d="M12,-6V-70" stroke="#4a3322" stroke-width="2.4"/><path d="M12,-70l-1.2,-9M12,-70l1.2,-9" stroke="#c8ccd0" stroke-width="1.6"/></symbol>
<symbol id="sol_d" overflow="visible"><path d="M-6,0V-26H7V0Z M-9.5,-26L-10.5,-52Q0,-58 10.5,-52L9.5,-26Z" fill="currentColor"/><circle cx="0" cy="-60" r="5.6" fill="currentColor"/><path d="M-6.5,-62h13v-13h-13Z" fill="currentColor"/><path d="M12,-6V-78" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="gren" overflow="visible"><path d="M-6,0V-26H0V0ZM1,0V-26H7V0Z" fill="#e4dccb"/><path d="M-7,0V-7H0V0ZM1,0V-7H8V0Z" fill="#17110e"/><path d="M-9.5,-26L-10.5,-52Q0,-58 10.5,-52L9.5,-26Z" fill="currentColor"/><path d="M0,-52Q10,-52 10.5,-52L9.5,-26H0Z" fill="#000" opacity=".2"/><path d="M-9,-50L9,-30M9,-50L-9,-30" stroke="#e8e0d0" stroke-width="2.6"/><path d="M-10,-49L-14,-34M10,-49L13,-40" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/><circle cx="0" cy="-60" r="5.6" fill="#cf9f78"/><path d="M-7.5,-63Q-9,-84 0,-88Q9,-84 7.5,-63Z" fill="#17110e"/><path d="M0,-88l3,-5" stroke="#b8312f" stroke-width="3"/><path d="M12,-6V-70" stroke="#4a3322" stroke-width="2.4"/><path d="M12,-70l-1.2,-9M12,-70l1.2,-9" stroke="#c8ccd0" stroke-width="1.6"/></symbol>
<symbol id="gren_d" overflow="visible"><path d="M-6,0V-26H7V0Z M-9.5,-26L-10.5,-52Q0,-58 10.5,-52L9.5,-26Z" fill="currentColor"/><circle cx="0" cy="-60" r="5.6" fill="currentColor"/><path d="M-7.5,-63Q-9,-84 0,-88Q9,-84 7.5,-63Z" fill="currentColor"/><path d="M12,-6V-78" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="person" overflow="visible"><path d="M-6,0V-24H0V0ZM1,0V-24H7V0Z" fill="#2a2024"/><path d="M-10,-24L-11,-50Q0,-57 11,-50L10,-24Z" fill="currentColor"/><path d="M0,-52Q10,-52 11,-50L10,-24H0Z" fill="#000" opacity=".2"/><circle cx="0" cy="-59" r="5.8" fill="#cf9f78"/><path d="M-6,-62Q0,-70 6,-62Z" fill="#2a1a14"/></symbol>
<symbol id="person_d" overflow="visible"><path d="M-6,0V-24H7V0Z M-10,-24L-11,-50Q0,-57 11,-50L10,-24Z" fill="currentColor"/><circle cx="0" cy="-59" r="5.8" fill="currentColor"/></symbol>
<symbol id="hat" overflow="visible"><path d="M-6,0V-24H0V0ZM1,0V-24H7V0Z" fill="#2a2024"/><path d="M-10,-24L-11,-50Q0,-57 11,-50L10,-24Z" fill="currentColor"/><path d="M0,-52Q10,-52 11,-50L10,-24H0Z" fill="#000" opacity=".2"/><circle cx="0" cy="-59" r="5.8" fill="#cf9f78"/><path d="M-10,-63h20v-3h-20ZM-6.5,-66h13v-11h-13Z" fill="#17110e"/></symbol>
<symbol id="hat_d" overflow="visible"><path d="M-6,0V-24H7V0Z M-10,-24L-11,-50Q0,-57 11,-50L10,-24Z" fill="currentColor"/><circle cx="0" cy="-59" r="5.8" fill="currentColor"/><path d="M-10,-63h20v-3h-20ZM-6.5,-66h13v-11h-13Z" fill="currentColor"/></symbol>
<symbol id="horse" overflow="visible"><ellipse cx="-2" cy="-64" rx="46" ry="22" fill="currentColor"/><path d="M28,-72Q44,-102 56,-116L74,-108Q66,-98 62,-86Q54,-72 46,-58Z" fill="currentColor"/><path d="M58,-116L88,-98L83,-89L62,-99Z" fill="currentColor"/><path d="M-30,-50L-35,0M-17,-47L-19,0M22,-47L26,0M36,-52L46,-5" stroke="currentColor" stroke-width="7.5" stroke-linecap="round"/><path d="M-44,-72Q-70,-62 -64,-22" stroke="currentColor" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M46,-104Q36,-88 33,-72" stroke="#140d0a" stroke-width="6" fill="none" opacity=".7"/><ellipse cx="-2" cy="-50" rx="42" ry="9" fill="#000" opacity=".16"/></symbol>
<symbol id="cav" overflow="visible"><use href="#horse" color="#4a2e1e"/><path d="M-6,-72L-8,-100Q2,-106 12,-100L10,-72Z" fill="currentColor"/><path d="M-8,-98L-12,-82M10,-98L22,-86" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/><circle cx="2" cy="-109" r="5.4" fill="#cf9f78"/><path d="M-4,-111h12v-10h-12Z" fill="#17110e"/><path d="M22,-86L40,-120" stroke="#c8ccd0" stroke-width="2.4"/></symbol>
<symbol id="cav_d" overflow="visible"><use href="#horse"/><path d="M-6,-72L-8,-100Q2,-106 12,-100L10,-72Z" fill="currentColor"/><circle cx="2" cy="-109" r="5.4" fill="currentColor"/><path d="M-4,-111h12v-10h-12Z" fill="currentColor"/><path d="M22,-86L40,-120" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="cannon" overflow="visible"><path d="M-48,-30L48,-44L52,-34L-44,-18Z" fill="currentColor"/><circle cx="-18" cy="-12" r="18" fill="none" stroke="currentColor" stroke-width="6"/><path d="M-60,-8L-30,-14L-30,-4L-60,0Z" fill="currentColor"/></symbol>
<symbol id="ship" overflow="visible"><path d="M-110,0Q-90,36 -40,40L80,40Q120,34 140,-10Z" fill="currentColor"/><path d="M-20,0V-190M40,0V-170M-80,0V-120" stroke="currentColor" stroke-width="4"/><path d="M-60,-170Q-20,-150 20,-170V-70Q-20,-52 -60,-70ZM0,-150Q40,-134 80,-150V-60Q40,-44 0,-60ZM-110,-110Q-80,-96 -50,-110V-50Q-80,-38 -110,-50Z" fill="currentColor" opacity=".92"/></symbol>
<symbol id="pole" overflow="visible"><path d="M0,0V-120" stroke="currentColor" stroke-width="3"/></symbol>
<symbol id="paper" overflow="visible"><path d="M-14,-18h28v36h-28Z" fill="currentColor"/></symbol>
"""


def _lum(c):
    try:
        c = c.lstrip("#"); r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
        return (.299 * r + .587 * g + .114 * b) / 255
    except Exception:
        return 1


def use(sym, x, y, s=1.0, col=INK, flip=False, extra=""):
    if sym in ("sol", "gren", "person", "hat", "cav") and _lum(col) < .2:
        sym += "_d"
    sx = -s if flip else s
    return f'<use href="#{sym}" transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})" color="{col}" {extra}/>'


def row(sym, x, y, n, dx, s=1.0, col=INK, jitter=0, seed=1, dy=0, cls=""):
    r = random.Random(seed)
    out = []
    for i in range(n):
        out.append(use(sym, x + i * dx + r.uniform(-jitter, jitter), y + (i % 2) * dy + r.uniform(-jitter / 3, jitter / 3), s, col))
    return f'<g class="{cls}">' + "".join(out) + "</g>"


def block(sym, x, y, cols, rows, dx, dy, s=1.0, col=INK, seed=2, cls=""):
    out = []
    for j in range(rows):
        for i in range(cols):
            out.append(use(sym, x + i * dx + (j % 2) * dx / 2, y + j * dy, s * (1 - j * .02), col))
    return f'<g class="{cls}">' + "".join(out) + "</g>"


def flag(x, y, s=1.0, wave=0):
    return (f'<g transform="translate({f(x)},{f(y)}) scale({f(s)})"><path d="M0,0 V-200" stroke="#2a1a14" stroke-width="5"/>'
            f'<g class="flagcloth"><rect x="2" y="-196" width="30" height="62" fill="{BLUE}"/><rect x="32" y="-196" width="30" height="62" fill="{WHITE}"/><rect x="62" y="-196" width="30" height="62" fill="{RED}"/></g></g>')


def napoleon(x, y, s=1.0, costume="officer", flip=False, cls="nap", glow_col=None):
    """Faceless silhouette, hand-in-waistcoat pose. Origin at feet."""
    sx = -s if flip else s
    coat = {"emperor": "#5a1c2a", "cadet": "#27406f", "officer": "#27406f", "consul": "#8b2a2c", "grey": "#6b6a68", "plain": "#2c2a30"}[costume]
    g = [f'<g class="{cls}" transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})">']
    if glow_col:
        g.append(f'<ellipse cx="0" cy="-90" rx="90" ry="140" fill="{glow_col}" opacity=".16"/>')
    if costume == "emperor":
        g.append(f'<path d="M-52,0 L-40,-120 Q-30,-150 0,-152 Q30,-150 40,-120 L52,0Z" fill="{coat}"/><path d="M-52,0 L-40,-120 M52,0 L40,-120" stroke="{WHITE}" stroke-width="10"/><path d="M-30,-146 Q0,-132 30,-146 L26,-128 Q0,-114 -26,-128Z" fill="{WHITE}"/>')
        g.append(f'<g fill="none" stroke="{GOLD}" stroke-width="3" opacity=".9"><path d="M-30,-40 L-26,-100 M30,-40 L26,-100 M0,-30 V-104"/></g>')
    elif costume == "grey":
        g.append(f'<path d="M-30,0 L-34,-96 Q-30,-136 -16,-144 L16,-144 Q30,-136 34,-96 L30,0Z" fill="{coat}"/><path d="M-34,-70 L-60,0 M34,-70 L60,0" stroke="{coat}" stroke-width="2" opacity="0"/>')
    else:
        g.append(f'<path d="M-24,0 L-26,-70 L-30,-100 Q-28,-134 -16,-144 L16,-144 Q28,-134 30,-100 L26,-70 L24,0Z" fill="{coat}"/>')
        g.append(f'<path d="M-24,-60 h48 v10 h-48z" fill="#1a1010" opacity=".5"/>')
    if costume in ("officer", "consul", "cadet"):
        g.append(f'<path d="M-24,-118 L24,-84" stroke="{WHITE}" stroke-width="7"/>' if costume != "consul" else f'<path d="M-26,-140 L-26,-60 M26,-140 L26,-60" stroke="{GOLD}" stroke-width="4"/>')
        if costume == "officer":
            g.append(f'<path d="M-24,-76 L24,-76" stroke="{RED}" stroke-width="6"/>')
    g.append(f'<path d="M-16,-124 Q2,-100 16,-120" fill="none" stroke="#120a0a" stroke-width="5" opacity=".7"/>')
    if costume not in ("emperor", "grey"):
        g.append('<path d="M-16,-4L-16,-62L-2,-62L-2,-4ZM2,-4L2,-62L16,-62L16,-4Z" fill="#e4dccb"/><path d="M-17,-28h15v28h-15ZM2,-28h15v28h-15Z" fill="#17110e"/><path d="M-24,-60h48v8h-48Z" fill="#27406f" opacity="0"/>')
    g.append('<ellipse cx="0" cy="-161" rx="12.5" ry="15" fill="#cf9f78"/><path d="M2,-176Q14,-166 11,-150Q8,-168 2,-176Z" fill="#000" opacity=".16"/><path d="M-13,-166Q-12,-178 0,-177Q12,-178 13,-166Q8,-172 0,-171Q-8,-172 -13,-166Z" fill="#2a1a14"/>')
    if costume in ("officer", "grey", "cadet"):
        g.append('<path d="M-38,-168 Q0,-204 38,-168 L26,-160 Q0,-178 -26,-160Z" fill="#120a0a"/>')
    if costume == "emperor":
        g.append(f'<path d="M-15,-170 Q0,-182 15,-170" fill="none" stroke="{GOLD}" stroke-width="4"/>')
    g.append("</g>")
    return "".join(g)


def silhouette(x, y, s=1.0, col="#1a0f10", kind="person", flip=False, cls=""):
    return use(kind, x, y, s, col, flip, f'class="{cls}"' if cls else "")


# ---------- buildings ----------
def arches(x, y, n, w, h, col, light=None, gap=0):
    out = []
    for i in range(n):
        cx = x + i * (w + gap)
        out.append(f'<path d="M{cx},{y} V{y - h + w / 2} A{w / 2},{w / 2} 0 0 1 {cx + w},{y - h + w / 2} V{y}Z" fill="{col}"/>')
        if light:
            out.append(f'<path d="M{cx + w * .18},{y} V{y - h * .75 + w / 2} A{w * .32},{w * .32} 0 0 1 {cx + w * .82},{y - h * .75 + w / 2} V{y}Z" fill="{light}" opacity=".55"/>')
    return "".join(out)


def dome(cx, y, r, col, gold=GOLD):
    return (f'<g><rect x="{cx - r * 1.25}" y="{y - r * .5}" width="{r * 2.5}" height="{r * .5}" fill="{col}"/>'
            f'<path d="M{cx - r},{y - r * .5} A{r},{r * 1.1} 0 0 1 {cx + r},{y - r * .5}Z" fill="{gold}"/>'
            f'<rect x="{cx - r * .12}" y="{y - r * 1.9}" width="{r * .24}" height="{r * .5}" fill="{gold}"/><path d="M{cx},{y - r * 2.2} v{r * .35}" stroke="{gold}" stroke-width="5"/>'
            f'<g stroke="{col}" stroke-width="3" opacity=".5">' + "".join(f'<path d="M{cx + k * r * .3},{y - r * .5} Q{cx + k * r * .3},{y - r * 1.0} {cx + k * r * .06},{y - r * 1.05}"/>' for k in (-3, -2, -1, 0, 1, 2, 3)) + "</g>"
            f'<g fill="{col}">' + "".join(f'<rect x="{cx - r * 1.2 + i * r * .5}" y="{y - r * .5}" width="{r * .14}" height="{r * .5}" opacity=".6"/>' for i in range(6)) + "</g></g>")


def onion_dome(cx, y, r, col, accent=GOLD):
    return (f'<g><rect x="{cx - r * .55}" y="{y - r * 1.2}" width="{r * 1.1}" height="{r * 1.2}" fill="{col}"/>'
            f'<path d="M{cx - r * .75},{y - r * 1.2} Q{cx - r * .8},{y - r * 2.1} {cx},{y - r * 2.6} Q{cx + r * .8},{y - r * 2.1} {cx + r * .75},{y - r * 1.2}Z" fill="{accent}"/>'
            f'<path d="M{cx},{y - r * 2.6} v-{r * .4}" stroke="{accent}" stroke-width="4"/></g>')


def window_lit(x, y, w, h, col=GOLD):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/><path d="M{x + w / 2},{y} V{y + h} M{x},{y + h / 2} H{x + w}" stroke="#140d0a" stroke-width="3"/>'


def tower(x, y, w, h, col, win=None):
    s = f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{col}"/>'
    for i in range(int(w // 24)):
        s += f'<rect x="{x + i * 24 + 4}" y="{y - h - 12}" width="14" height="14" fill="{col}"/>'
    if win:
        s += f'<rect x="{x + w / 2 - 6}" y="{y - h * .6}" width="12" height="26" fill="{win}"/>'
    return s


def town(seed, x0, x1, y, col, win=None, hmin=40, hmax=130, wmin=40, wmax=90):
    r = random.Random(seed)
    x, s = x0, ""
    while x < x1:
        w, h = r.uniform(wmin, wmax), r.uniform(hmin, hmax)
        s += f'<rect x="{x:.0f}" y="{y - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{col}"/>'
        if r.random() < .5:
            s += f'<path d="M{x:.0f},{y - h:.0f} l{w / 2:.0f},-{w * .35:.0f} l{w / 2:.0f},{w * .35:.0f}z" fill="{col}"/>'
        if win and r.random() < .55:
            s += f'<rect x="{x + w * .3:.0f}" y="{y - h * .6:.0f}" width="9" height="13" fill="{win}" opacity=".9"/>'
        x += w + r.uniform(0, 8)
    return s


def smoke(seed, x, y, n, col, r0=40, rise=240, spread=160):
    r = random.Random(seed)
    return "".join(f'<circle class="puff" cx="{x + r.uniform(-spread, spread):.0f}" cy="{y - r.uniform(0, rise):.0f}" r="{r0 * r.uniform(.6, 1.8):.0f}" fill="{col}" opacity="{r.uniform(.1, .26):.2f}"/>' for _ in range(n))


def parchment(id_="par", w=1920, h=1080, c1="#f3e6c8", c2="#dcc79a"):
    return (f'<defs><radialGradient id="{id_}" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient></defs>'
            f'<rect x="-300" y="-300" width="{w + 600}" height="{h + 600}" fill="url(#{id_})"/>')


def map_layer(region, land="#e8d6ac", sea_col=None, stroke="#8a6a3a", border="#a88a58"):
    m = MAPS[region]
    s = ""
    if sea_col:
        s += f'<rect x="-300" y="-300" width="2520" height="1680" fill="{sea_col}"/>'
    s += f'<path d="{m["land"]}" fill="{land}" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>'
    s += f'<path d="{m["borders"]}" fill="none" stroke="{border}" stroke-width="1.2" stroke-dasharray="6 5" opacity=".7"/>'
    return s


def pt(region, name):
    return MAPS[region]["pts"][name]


def marker(x, y, label, col=INK, ring=GOLD, size=26, dx=18, dy=-14, cls="mk", anchor="start"):
    return (f'<g class="{cls}"><circle cx="{x}" cy="{y}" r="9" fill="{col}"/><circle class="ring" cx="{x}" cy="{y}" r="16" fill="none" stroke="{ring}" stroke-width="4"/>'
            f'<text x="{x + dx}" y="{y + dy}" font-family="Cardo, Georgia, serif" font-size="{size}" fill="{col}" text-anchor="{anchor}">{label}</text></g>')


def route(points, id_, col=GOLD, width=7, dash=None):
    d = "M" + " L".join(f"{p[0]},{p[1]}" for p in points)
    da = f'stroke-dasharray="{dash}"' if dash else ""
    return f'<path id="{id_}" d="{d}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {da}/>'


def curve(a, b, id_, bend=-120, col=GOLD, width=7, dash=None):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + bend
    da = f'stroke-dasharray="{dash}"' if dash else ""
    return f'<path id="{id_}" d="M{a[0]},{a[1]} Q{mx:.0f},{my:.0f} {b[0]},{b[1]}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" {da}/>'


def text(x, y, s, size=40, col=PARCH, anchor="middle", italic=False, spacing=0, weight=400, cls="", op=1):
    st = "italic" if italic else "normal"
    return (f'<text class="{cls}" x="{x}" y="{y}" font-family="Cardo, Georgia, serif" font-size="{size}" fill="{col}" text-anchor="{anchor}" '
            f'font-style="{st}" letter-spacing="{spacing}" opacity="{op}">{s}</text>')


# ---------- scene assembly ----------
CSS = """
@font-face{font-family:"Cardo";font-style:normal;font-weight:400;src:url("vendor/fonts/Cardo-Regular.ttf") format("truetype");}
@font-face{font-family:"Cardo";font-style:italic;font-weight:400;src:url("vendor/fonts/Cardo-Italic.ttf") format("truetype");}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#140d0a}
#root{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:"Cardo",Georgia,serif;background:#140d0a}
.shot{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:hidden}
.shot svg{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible}
.shot svg *{shape-rendering:auto}
#grain{position:absolute;inset:0;background:url(lib/grain.png);background-size:512px 512px;opacity:.16;mix-blend-mode:overlay;pointer-events:none}
#vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 52%,rgba(20,13,10,0) 40%,rgba(20,13,10,.72) 100%),linear-gradient(180deg,rgba(20,13,10,.4) 0%,rgba(20,13,10,0) 22%,rgba(20,13,10,0) 76%,rgba(20,13,10,.55) 100%)}
#tint{position:absolute;inset:0;pointer-events:none}
#fade{position:absolute;inset:0;background:#140d0a;opacity:0;pointer-events:none}
.lt{position:absolute;left:100px;bottom:236px;padding:26px 120px 22px 40px;color:#f3e6c8;opacity:0;background:linear-gradient(90deg,rgba(20,13,10,.62),rgba(20,13,10,0))}
.lt .rule{width:90px;height:4px;background:#d9a441;margin-bottom:18px;transform-origin:left center}
.lt .place{font-size:58px;letter-spacing:.03em;text-shadow:0 4px 24px rgba(0,0,0,.85)}
.lt .when{font-size:32px;letter-spacing:.28em;color:#d9a441;margin-top:8px;text-transform:uppercase;text-shadow:0 3px 16px rgba(0,0,0,.8)}
#tk{position:absolute;left:140px;right:140px;bottom:26px;height:34px;pointer-events:none}
#tk .line{position:absolute;left:0;right:0;top:16px;height:2px;background:rgba(217,164,65,.45)}
#tk .fill{position:absolute;left:0;top:15px;height:4px;background:#d9a441;width:0}
#tk .dot{position:absolute;top:8px;width:18px;height:18px;margin-left:-9px;border-radius:50%;background:#d9a441;box-shadow:0 0 14px #d9a441}
#tk .yr{position:absolute;top:-30px;font-size:26px;color:#d9a441;letter-spacing:.2em;transform:translateX(-50%)}
#tk .e0,#tk .e1{position:absolute;top:-30px;font-size:20px;color:rgba(243,230,200,.55);letter-spacing:.15em}
#tk .e0{left:0}#tk .e1{right:0}
.big{position:absolute;color:#f3e6c8;opacity:0;text-shadow:0 4px 30px rgba(0,0,0,.8)}
"""


def lt_html(i, place, when):
    return f'<div class="lt" id="lt{i}"><div class="rule"></div><div class="place">{place}</div><div class="when">{when}</div></div>'


class Shot:
    def __init__(self, at, svg, cam=None, lt=None, anim="", big=None, tint=None, fade_in=0.7, fade_out=0.0, name=None):
        """at: seconds from scene start (float). cam: (s0,s1,x0,x1,y0,y1,ox,oy). lt: (place, when, delay).
        anim: JS using tl, S (shot start), D (duration), sel('..') helper."""
        self.at, self.svg, self.cam, self.lt = at, svg, cam, lt
        self.anim, self.big, self.tint = anim, big, tint
        self.fade_in, self.fade_out = fade_in, fade_out


def build_scene(idx, duration, shots, k_speed=1.0, ticker=None, ends=None, fade_in=0.0, fade_out=0.0, desat=0.0, tint=None, extra_html="", extra_js=""):
    """Return full HTML for a scene composition. duration in seconds (multiple of 1/30)."""
    n = len(shots)
    html, js = [], []
    for k, sh in enumerate(shots):
        end = shots[k + 1].at + shots[k + 1].fade_in if k + 1 < n else duration
        end = min(end, duration)
        sh.end = end
        sh.dur = end - sh.at
        cid = f"s{k}"
        svg = sh.svg
        extra = ""
        if sh.lt:
            extra += lt_html(k, sh.lt[0], sh.lt[1])
        if sh.big:
            extra += sh.big[0]
        html.append(f'<div class="shot" id="{cid}" style="visibility:hidden"><svg viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><defs><symbol id="x{k}"/></defs><g id="cam{k}"><g id="shk{k}">{svg}</g></g></svg>{extra}</div>')
        S, D = f(sh.at), f(sh.dur)
        js.append(f'(function(){{var S={S},D={D},k={k};')
        first = (k == 0 and fade_in == 0)
        if first:
            js.append(f'tl.set("#s{k}",{{visibility:"visible",opacity:1}},0);')
        else:
            js.append(f'tl.set("#s{k}",{{visibility:"visible",opacity:0}},S);tl.to("#s{k}",{{opacity:1,duration:{f(sh.fade_in)},ease:"none"}},S);')
        if k + 1 < n:
            nx = shots[k + 1]
            js.append(f'tl.set("#s{k}",{{visibility:"hidden"}},{f(nx.at + nx.fade_in)});')
        if sh.cam:
            s0, s1, x0, x1, y0, y1 = sh.cam[:6]
            ox, oy = (sh.cam[6], sh.cam[7]) if len(sh.cam) > 7 else (960, 540)
            js.append(f'tl.fromTo("#cam{k}",{{scale:{s0},x:{x0},y:{y0},svgOrigin:"{ox} {oy}"}},{{scale:{s1},x:{x1},y:{y1},svgOrigin:"{ox} {oy}",duration:D,ease:"none"}},S);')
        if sh.lt:
            d0 = sh.lt[2] if len(sh.lt) > 2 else 0.6
            js.append(f'tl.fromTo("#lt{k} .rule",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power2.out"}},S+{d0});tl.fromTo("#lt{k}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.8,ease:"power2.out"}},S+{d0});'
                      f'tl.to("#lt{k}",{{opacity:0,duration:.6}},S+{d0}+{(sh.lt[3] if len(sh.lt) > 3 else 3.6) * min(1.7, k_speed):.2f});')
        if sh.big:
            js.append(sh.big[1].replace("{S}", S))
        if sh.anim:
            js.append(sh.anim.replace("{S}", S).replace("{D}", D))
        js.append("})();")
    tk_html, tk_js = "", ""
    if ticker:
        y0, y1 = ticker[0], ticker[1]
        tk_html = f'<div id="tk"><div class="line"></div><div class="fill" id="tkfill"></div><div class="dot" id="tkdot"></div><div class="yr" id="tkyr">{y0}</div><div class="e0">{ticker[2] if len(ticker) > 2 else 1769}</div><div class="e1">1821</div></div>'
        a0 = ticker[3] if len(ticker) > 3 else y0
        a1 = ticker[4] if len(ticker) > 4 else y1
        # position fraction on the 1769..1821 line
        p0, p1 = (a0 - 1769) / 52.0, (a1 - 1769) / 52.0
        tk_js = (f'var tkW=1640,tk={{p:{p0:.4f},y:{y0}}};'
                 f'function tkset(){{var x=tk.p*tkW;document.getElementById("tkdot").style.left=x+"px";document.getElementById("tkfill").style.width=x+"px";'
                 f'var e=document.getElementById("tkyr");e.style.left=x+"px";e.textContent=Math.round(tk.y);}}tkset();'
                 f'tl.to(tk,{{p:{p1:.4f},y:{y1},duration:{f(duration)},ease:"none",onUpdate:tkset}},0);')
    # cleanup the ticker "e0" label: always start of timeline
    if ticker:
        tk_html = tk_html.replace(f'<div class="e0">{ticker[2] if len(ticker) > 2 else 1769}</div>', '<div class="e0">1769</div>')
    fade = ""
    if fade_in:
        fade += f'tl.fromTo("#fade",{{opacity:1}},{{opacity:0,duration:{f(fade_in)},ease:"none"}},0);'
    else:
        fade += 'tl.set("#fade",{opacity:0},0);'
    if fade_out:
        fade += f'tl.to("#fade",{{opacity:1,duration:{f(fade_out)},ease:"none"}},{f(duration - fade_out)});'
    tint_html = f'<div id="tint" style="background:{tint}"></div>' if tint else ""
    root_filter = f' style="filter:saturate({1 - desat})"' if desat else ""
    return f"""<!doctype html><html lang="en" data-resolution="landscape"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1920, height=1080"/>
<script src="vendor/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{f(duration / k_speed)}" data-width="1920" data-height="1080">
<div id="stage" class="clip" data-start="0" data-duration="{f(duration / k_speed)}" data-track-index="0" style="position:absolute;inset:0"{root_filter}>
{SVG_SYMBOL_DEFS}
{''.join(html)}
</div>
{tint_html}<div id="grain"></div><div id="vig"></div>{extra_html}{tk_html}<div id="fade"></div>
</div>
<script>
window.__timelines=window.__timelines||{{}};
var tl=gsap.timeline();
{tk_js}
var Q=function(s){{return document.querySelector(s)}};
function show(sel,at,d){{tl.set(sel,{{opacity:0}},0);tl.to(sel,{{opacity:1,duration:d||.6,ease:"none"}},at);}}
function hide(sel,at,d){{tl.to(sel,{{opacity:0,duration:d||.5,ease:"none"}},at);}}
function draw(sel,at,d){{var L=Q(sel).getTotalLength();tl.set(sel,{{strokeDasharray:L,strokeDashoffset:L}},0);tl.to(sel,{{strokeDashoffset:0,duration:d,ease:"none"}},at);}}
function mv(sel,at,d,v,ease){{v.duration=d;v.ease=ease||"none";tl.to(sel,v,at);}}
function from(sel,at,d,v,ease){{v.duration=d;v.ease=ease||"power2.out";tl.from(sel,v,at);}}
function shake(sel,at,amp,n){{for(var i=0;i<n;i++){{tl.to(sel,{{x:(i%2?amp:-amp)*(1-i/n),y:(i%3?-amp:amp)*.5*(1-i/n),duration:.04,ease:"none"}},at+i*.04);}}tl.to(sel,{{x:0,y:0,duration:.05}},at+n*.04);}}
function flash(sel,at,d){{tl.set(sel,{{opacity:0}},0);tl.to(sel,{{opacity:1,duration:.05}},at);tl.to(sel,{{opacity:0,duration:d||.35}},at+.05);}}
function sway(sel,at,d,amp,n){{for(var i=0;i<n;i++)tl.to(sel,{{y:(i%2?amp:-amp),duration:d/n,ease:"sine.inOut"}},at+i*d/n);}}
function drift(sel,at,d,v){{v.duration=d;v.ease="none";tl.to(sel,v,at);}}
{''.join(js)}
{fade}
{extra_js}
tl.set({{}},{{}},{f(duration)});
var master=gsap.timeline({{paused:true}});master.add(tl,0);tl.timeScale({k_speed:.5f});window.__timelines["main"]=master;
</script></body></html>"""


SVG_SYMBOL_DEFS = f'<svg width="0" height="0" style="position:absolute"><defs>{SYMBOLS}</defs></svg>'
