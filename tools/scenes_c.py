"""Scenes 11-15."""
from studio import *

SL = "#5b6b7a"


def snow(seed, n, cls="snw"):
    r = random.Random(seed)
    return f'<g class="{cls}">' + "".join(f'<circle cx="{r.uniform(-100, 2020):.0f}" cy="{r.uniform(-200, 1100):.0f}" r="{r.choice([2, 2.6, 3.2, 4]):.1f}" fill="#f0f4f8" opacity="{r.uniform(.4, .9):.2f}"/>' for _ in range(n)) + "</g>"


def scene11(d):
    # Niemen pontoon bridge
    s = sky("s11", [(0, "#2a3442"), (.6, "#6a7a8a"), (1, "#a8b4bc")]) + clouds(111, 6, 100, 360, "#3a4452", .45)
    s += glow(1500, 300, 400, "#dfe8ee", None, .5) + ridge(600, 60, "#4a5664", 3, rough=.5)
    s += f'<rect x="-300" y="700" width="2520" height="520" fill="#33404e"/>' + sea(700, "#4a5a6a", "#2a3644", 11)
    s += f'<g id="br11"><rect x="-300" y="770" width="2520" height="26" fill="#1a1612"/>' + "".join(f'<rect x="{x}" y="796" width="60" height="20" fill="#1a1612"/>' for x in range(-300, 2200, 100)) + '</g>'
    s += f'<g id="col11">{row("sol", -300, 770, 60, 56, 1.0, "#10141a", 2, 3)}{row("sol", -330, 770, 60, 56, 1.15, "#161c24", 2, 4)}</g>'
    s += f'<g id="cn11">{row("horse", -200, 770, 8, 280, .55, "#10141a")}</g>'
    s += text(960, 170, "about 500,000 men", 70, "#e8eef2", "middle", True, 4, cls="n500")
    s += napoleon(1500, 700, .8, "grey")
    a = 'mv("#col11",0,8.4,{x:1500});mv("#cn11",0,8.4,{x:1200});hide(".n500",6.6,1.0);show(".n500",0.5,1.0);'
    s1 = Shot(0, s, cam=(1.0, 1.12, 0, 0, 0, 0, 960, 700), lt=("Niemen River", "24 June 1812", 1.4, 4.6), anim=a, fade_in=.01)
    # Moscow burning
    m = sky("m11", [(0, "#1a2230"), (.55, "#5a3a3a"), (.85, "#d9743a"), (1, "#f2b05a")]) + glow(960, 700, 800, EMBER, None, .8)
    m += ridge(700, 30, "#2a2230", 5, rough=.3)
    m += "".join(onion_dome(150 + i * 230, 840 + (i % 3) * 10, 34 + (i * 7) % 20, "#140e14", EMBER if i % 2 else GOLD) for i in range(9))
    m += f'<rect x="-300" y="840" width="2520" height="400" fill="#120c12"/>' + town(112, -100, 2000, 860, "#0e0a10", EMBER, 30, 120)
    m += f'<g id="sm11">{smoke(113, 960, 700, 22, "#241a22", 110, 460, 800)}</g>' + "".join(f'<g class="ff">{glow(200 + i * 260, 760 - (i % 3) * 30, 130, EMBER, "#ffd27a", 1)}</g>' for i in range(7))
    m += napoleon(1500, 1010, 1.3, "grey")
    a = 'drift("#sm11",0,5.2,{y:-80,x:40});tl.to(".ff",{opacity:.5,duration:.35,yoyo:true,repeat:14,ease:"sine.inOut"},0);'
    s2 = Shot(8.3, m, cam=(1.0, 1.25, 0, 0, 0, 0, 960, 760), lt=("Moscow", "14 September 1812", 1.0, 3.6), anim=a, fade_in=.9)
    # retreat across snow
    r = sky("r11", [(0, "#4a5664"), (.5, "#8a9aa8"), (1, "#c8d4dc")]) + clouds(114, 5, 120, 340, "#5a6674", .5)
    r += ridge(620, 40, "#aab6c0", 6, rough=.3) + ground(700, "#dfe8ee") + ridge(700, 26, "#c8d4dc", 7, rough=.3)
    r += f'<g id="rt11">{row("person", 1820, 880, 20, -82, .9, "#1a2028", 6, 8, 18)}{row("person", 1780, 960, 14, -108, 1.15, "#10141a", 8, 9, 14)}</g>'
    r += "".join(f'<ellipse cx="{300 + i * 220}" cy="{930 + (i % 3) * 20}" rx="60" ry="20" fill="#3a3a44"/>' for i in range(5))
    r += "".join(f'<path d="M{x},{y} q12,-14 26,0 q12,-14 26,0" fill="none" stroke="#0a0a0e" stroke-width="4" class="rv"/>' for x, y in ((400, 300), (620, 380), (900, 260), (1300, 340)))
    r += f'<g>{use("horse", 1500, 680, .45, "#1a1218")}{use("horse", 1580, 690, .4, "#1a1218")}{use("horse", 1660, 676, .42, "#1a1218")}</g>'
    r += napoleon(1000, 960, 1.1, "grey") + snow(115, 150)
    a = 'mv("#rt11",0,7,{x:-480});drift(".snw",0,9,{y:300,x:-180});drift(".rv",0,6,{x:150,y:-20});'
    s3 = Shot(13.4, r, cam=(1.0, 1.05, 0, -60, 0, 0, 960, 700), lt=("The retreat begins", "19 October 1812", .8, 3.8), anim=a, fade_in=.9)
    # map: shrinking army
    R = lambda n: pt("russia", n)
    mp = parchment("p11", c1="#dfe6ea", c2="#b8c4cc") + map_layer("russia", land="#e6ecee", sea_col="#a8b8c4", stroke="#5a6674", border="#7a8894")
    pts = [R("Niemen"), R("Vilna"), R("Smolensk"), R("Borodino"), R("Moscow")]
    mp += route(pts, "go11", GOLD, 9) + route(pts[::-1], "bk11", "#4a6a9a", 7, "14 10")
    for n, l in (("Niemen", "Niemen"), ("Smolensk", "Smolensk"), ("Moscow", "Moscow")):
        x, y = R(n)
        mp += marker(x, y, l, "#1a2028", EMBER, 30, 22, -16, "mk11")
    mp += text(1300, 760, "500,000", 80, "#3a4452", "middle", True, 2, cls="army500") + text(1300, 760, "a fraction", 70, "#8a2a2a", "middle", True, 2, cls="armyfr")
    a = 'draw("#go11",0.2,1.8);draw("#bk11",1.8,1.4);show(".armyfr",2.4,.6);hide(".army500",2.4,.6);'
    s4 = Shot(18.6, mp, cam=(1.2, 1.0, 0, 0, 0, 0, 1100, 500), anim=a, fade_in=.9)
    return dict(shots=[s1, s2, s3, s4], ticker=(1812, 1812), fade_in=.6, fade_out=.8)


def scene12(d):
    # Leipzig
    l = sky("l12", [(0, "#2a3442"), (.5, "#6a7484"), (1, "#a8a8a0")]) + clouds(121, 6, 80, 300, "#3a4452", .5)
    l += ridge(560, 30, "#5a6270", 4, rough=.3) + ground(600, "#7a806a")
    l += f'<g id="fr12">{block("sol", 120, 760, 17, 4, 50, 46, 1.2, BLUE)}</g>'
    cols = ["#b8312f", "#e8e0d0", "#3a7a4a", "#c8a030", "#7a4a8a"]
    r = random.Random(122)
    l += '<g id="al12">' + "".join(use("sol", 1000 + (i % 16) * 52 + (i // 16) % 2 * 26, 640 + (i // 16) * 40, 1.0 - (i // 16) * .02, r.choice(cols)) for i in range(80)) + "</g>"
    l += "".join(flag(260 + i * 260, 700 + (i % 2) * 40, .8) if i < 3 else "" for i in range(3))
    l += f'<g id="sm12">{smoke(123, 960, 600, 18, "#7a7a80", 60, 160, 800)}</g>'
    l += text(960, 150, "The Battle of the Nations", 72, "#e8eef2", "middle", True, 4)
    a = 'mv("#fr12",0.4,6,{x:300});mv("#al12",0.4,6,{x:-260});drift("#sm12",0,7,{x:60,y:-30});'
    s1 = Shot(0, l, cam=(1.0, 1.15, 0, 0, 0, 0, 960, 620), lt=("Leipzig", "16 to 19 October 1813", 1.6, 4.0), anim=a, fade_in=.01)
    # Paris with foreign flags
    p = sky("p12", [(0, "#3a4452"), (.5, "#8a8a96"), (1, "#d8c8b0")]) + clouds(124, 5, 100, 300, "#4a5460", .45)
    p += ridge(640, 30, "#6a7080", 9, rough=.3) + town(125, -100, 2000, 820, "#2a2a36", GOLD, 60, 180) + f'<rect x="-300" y="820" width="2520" height="400" fill="#1e1e28"/>'
    p += f'<path d="M820,820 V500 L960,380 L1100,500 V820Z" fill="#2a2a36"/>' + tower(780, 820, 70, 340, "#2a2a36") + tower(1070, 820, 70, 340, "#2a2a36")
    p += "".join(f'<g class="ff12"><path d="M{x},{y} V{y - 140}" stroke="#1a1a22" stroke-width="5"/><rect x="{x}" y="{y - 140}" width="80" height="50" fill="{c}"/></g>' for x, y, c in ((200, 780, "#b8312f"), (480, 770, "#e8e0d0"), (1400, 780, "#3a7a4a"), (1700, 770, "#c8a030"), (1000, 740, "#b8312f")))
    s2 = Shot(7.8, p, cam=(1.0, 1.15, 0, 0, 0, 0, 960, 600), lt=("Paris", "31 March 1814", 1.0, 2.6), anim='sway(".ff12",0,3,6,6);', fade_in=.9)
    # abdication desk
    dk = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#1a1410"/>' + glow(960, 520, 800, "#e8b868", None, .5)
    dk += f'<rect x="200" y="760" width="1520" height="320" fill="#3a2418"/><rect x="600" y="640" width="720" height="130" fill="#e8dcc0" transform="skewX(-8) translate(60,0)"/>'
    dk += text(960, 710, "Abdication", 56, "#3a3028", "middle", True, 4)
    dk += f'<rect x="1380" y="560" width="46" height="200" fill="#e8d6a8"/><path d="M1403,560 q-22,-60 0,-96 q22,36 0,96z" fill="{EMBER}" class="cd12"/>' + glow(1403, 500, 220, "#ffd27a", None, .7)
    dk += napoleon(960, 640, 2.0, "grey", glow_col=GOLD)
    dk += f'<path id="qp" d="M1140,540 L1020,700" stroke="#3a3028" stroke-width="8"/>'
    a = 'mv("#qp",0.3,1.8,{x:-40,y:30},"sine.inOut");mv(".nap",3.0,1.5,{y:14},"sine.inOut");tl.to(".cd12",{scaleY:1.15,duration:.4,yoyo:true,repeat:14,transformOrigin:"1403px 560px"},0);'
    s3 = Shot(10.6, dk, cam=(1.0, 1.15, 0, 0, 0, 0, 960, 600), lt=("Abdication", "6 April 1814", 1.0, 2.4), anim=a, fade_in=.9)
    # ship to Elba
    e = sky("e12", [(0, "#2a3a52"), (.6, "#8a98aa"), (1, "#d8c8b0")]) + glow(1500, 380, 380, "#fff0c0", None, .5)
    e += sea(660, "#5a7a98", "#1a2a42", 12) + f'<path d="M1400,700 Q1500,520 1700,540 Q1860,520 1920,700Z" fill="#3a4658"/><rect x="1560" y="500" width="150" height="60" fill="#2a3444"/>' + tower(1560, 520, 40, 70, "#2a3444")
    e += f'<g id="sp12">{use("ship", 300, 800, .9, "#1a2230")}</g>' + text(1620, 480, "Elba", 56, "#e8eef2", "middle", True, 4)
    a = 'mv("#sp12",0,3.4,{x:900},"sine.inOut");'
    s4 = Shot(13.6, e, cam=(1.0, 1.0, 0, 0, 0, 0), lt=("The island of Elba", "April 1814", .5, 2.4), anim=a, fade_in=.9)
    return dict(shots=[s1, s2, s3, s4], ticker=(1813, 1814), fade_in=.6, fade_out=.8)


def scene13(d):
    # boats leaving Elba at night
    n = sky("n13", [(0, "#080a1c"), (1, "#1a2244")]) + stars(131, 100, 500) + glow(500, 200, 300, "#c8d8ff", None, .35)
    n += sea(620, "#1a2248", "#080a18", 13) + f'<path d="M-100,640 Q100,520 400,560 Q520,520 600,640Z" fill="#0a0a14"/>'
    n += f'<g id="bo13">' + "".join(use("ship", 520 + i * 160, 720 + (i % 2) * 40, .3 + (i % 3) * .05, "#04040a") for i in range(7)) + '</g>'
    a = 'mv("#bo13",0,7,{x:1000});'
    s1 = Shot(0, n, cam=(1.0, 1.1, 0, 0, 0, 0), lt=("Landing near Cannes", "1 March 1815", 2.5, 3.6), anim=a, fade_in=.01)
    # road: soldiers lower muskets
    r = sky("r13", [(0, "#4a5a7a"), (.6, "#d8a888"), (1, "#f2c88a")]) + glow(960, 640, 520, "#fff0c0", None, .5)
    r += ridge(640, 70, "#6a5a6a", 13, rough=.5) + ground(760, "#4a3a3a") + f'<path d="M900,1100 L1020,760 L1100,760 L1380,1100Z" fill="#6a5a50"/>'
    r += f'<g id="sd13">{block("sol", 180, 900, 18, 2, 90, 70, 1.5, "#1a2a52")}</g>'
    r += f'<g id="mus">' + "".join(f'<path d="M{200 + i * 90},{820} l10,-90" stroke="#0a0a14" stroke-width="5"/>' for i in range(18)) + '</g>'
    r += napoleon(1000, 960, 1.5, "grey", glow_col=GOLD)
    a = 'from(".nap",.2,2.4,{y:-60,opacity:0});mv("#mus",1.6,1.2,{rotation:35,transformOrigin:"50% 100%",y:40});'
    s2 = Shot(6.9, r, cam=(1.0, 1.2, 0, 0, 0, 0, 1000, 760), lt=("Grenoble road", "March 1815", 1.0, 2.6), anim=a, fade_in=.9)
    # Waterloo ridge
    w = sky("w13", [(0, "#3a4250"), (.6, "#6a7684"), (1, "#8a9288")]) + clouds(132, 7, 60, 300, "#2a323e", .5)
    w += ridge(580, 40, "#4a5a48", 14, rough=.3) + ground(640, "#3a4a38")
    w += f'<g id="red13">' + "".join(block("sol", 200 + i * 360, 700 + (i % 2) * 20, 5, 4, 36, 34, 1.0, RED) for i in range(5)) + '</g>'
    w += f'<g id="cv13">' + "".join(use("horse", -200 - i * 130, 860 + (i % 4) * 24, .55, "#1a2a52") for i in range(14)) + '</g>'
    w += f'<g id="pr13">' + "".join(f'<path d="M{1950 + i * 30},{600 + i * 60} L{1650 + i * 30},{600 + i * 60}" stroke="#1a2a52" stroke-width="14" marker-end="none"/><path d="M{1650 + i * 30},{600 + i * 60} l36,-22 v44z" fill="#1a2a52"/>' for i in range(4)) + '</g>'
    w += f'<g id="ig13">{block("gren", 160, 800, 14, 3, 56, 52, 1.2, "#0e1830")}</g>'
    w += f'<g id="sm13">{smoke(133, 960, 700, 18, "#b8b8b0", 80, 260, 900)}</g>' + snow(134, 0) + '<g class="rain">' + "".join(f'<path d="M{(i * 61) % 2000},{(i * 97) % 1100 - 100} l-16,40" stroke="#c8d4e0" stroke-width="2" opacity=".4"/>' for i in range(120)) + "</g>"
    a = ('mv("#cv13",0.2,4.6,{x:1500},"power1.in");mv("#pr13",1.6,4,{x:-300});hide("#cv13",4.8,.6);mv("#ig13",3.2,3.5,{x:340,y:-20});from("#sm13",3.2,3,{opacity:0});'
         'mv("#sm13",3.2,5.5,{x:40,y:-30});drift(".rain",0,8,{y:300,x:-120});mv("#ig13",6.8,.8,{opacity:0});')
    s3 = Shot(10.4, w, cam=(1.0, 1.1, 0, -80, 0, 0, 960, 700), lt=("Waterloo", "18 June 1815", 1.0, 4.2), anim=a, fade_in=.9)
    # alone on ridge
    o = sky("o13", [(0, "#2a323e"), (1, "#7a8288")]) + clouds(135, 6, 100, 360, "#1a222c", .55)
    o += ridge(760, 50, "#2a3a2a", 15, rough=.4) + ground(840, "#1e2a1e") + f'<g id="sm13b">{smoke(136, 960, 800, 14, "#8a8a88", 90, 220, 900)}</g>'
    o += napoleon(960, 880, 1.2, "grey") + f'<path d="M990,770 L1050,740" stroke="#c8b070" stroke-width="6"/><g class="rain">' + "".join(f'<path d="M{(i * 61) % 2000},{(i * 97) % 1100 - 100} l-16,40" stroke="#c8d4e0" stroke-width="2" opacity=".4"/>' for i in range(120)) + "</g>"
    a = 'drift(".rain",0,3,{y:300,x:-120});'
    s4 = Shot(17.0, o, cam=(1.0, 1.5, 0, 0, 0, 0, 960, 760), anim=a, fade_in=1.0)
    return dict(shots=[s1, s2, s3, s4], ticker=(1815, 1815), fade_in=.6, fade_out=.9)


def scene14(d):
    # island, cliff figure, long pull-back
    i = sky("i14", [(0, "#2a3442"), (.55, "#5a6a7a"), (.8, "#a89a90"), (1, "#c8a898")]) + clouds(141, 7, 80, 420, "#2a323e", .5)
    i += glow(1500, 600, 360, "#e8c8a8", None, .5) + sea(640, "#4a5a6a", "#1a222e", 14)
    i += f'<path d="M500,700 Q640,500 840,520 Q1000,420 1160,540 Q1300,520 1420,700Z" fill="#1a1a22"/><path d="M500,700 L1420,700 L1400,740 L520,740Z" fill="#101018"/>'
    i += f'<path d="M1040,500 Q1080,460 1120,480 v20z" fill="#2a2a36"/><rect x="1180" y="560" width="46" height="36" fill="#6a6258"/><path d="M1170,560 h66 l-33,-22z" fill="#3a2a2a"/>'
    i += napoleon(940, 530, .26, "plain")
    i += f'<g id="wv14">' + "".join(f'<path d="M{200 + k * 170},{700 + (k % 4) * 60} q22,-8 44,0 t44,0" stroke="#e8eef2" stroke-opacity=".25" stroke-width="2" fill="none"/>' for k in range(10)) + '</g>'
    a = 'drift("#wv14",0,6,{x:-40});'
    s1 = Shot(0, i, cam=(4.2, 1.0, -300, 0, -220, 0, 960, 520), lt=("Saint Helena", "1815 to 1821", 1.0, 3.4), anim=a, fade_in=.01)
    # candlelit table
    t = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#120c0a"/>' + glow(960, 560, 800, "#e8a050", None, .5) + glow(1100, 520, 260, "#ffd27a", None, .8)
    t += f'<rect x="300" y="780" width="1320" height="320" fill="#3a2418"/><rect x="760" y="640" width="500" height="150" fill="#e8dcc0" transform="skewX(-6) translate(60,0)"/>'
    t += f'<rect x="1090" y="560" width="40" height="190" fill="#e8d6a8" id="cdl"/><path d="M1110,560 q-20,-56 0,-90 q20,34 0,90z" fill="{EMBER}" class="cf14" id="fl14"/>'
    t += use("person", 640, 800, 3.4, "#0b0708") + f'<path d="M700,640 L840,700" stroke="#2a2018" stroke-width="8"/>'
    t += napoleon(1420, 880, 1.7, "plain", glow_col=EMBER)
    a = ('tl.to(".cf14",{scaleY:1.18,duration:.4,yoyo:true,repeat:7,transformOrigin:"1110px 560px",ease:"sine.inOut"},0);'
         'mv(".nap",0.2,3.0,{x:-70},"sine.inOut");mv(".nap",3.2,1.4,{x:0},"sine.inOut");tl.to("#fl14",{opacity:0,duration:.6},6.4);tl.to("#cdl",{scaleY:.85,transformOrigin:"1110px 750px",duration:6},0);')
    s2 = Shot(4.8, t, cam=(1.0, 1.1, 0, 0, 0, 0, 960, 600), lt=("5 May 1821", "Died aged 51", 2.2, 3.4), anim=a, fade_in=.9)
    # stormy sky
    st = sky("st14", [(0, "#12161e"), (.6, "#2a323e"), (1, "#4a5666")]) + clouds(142, 12, 60, 560, "#0e1218", .7)
    st += glow(1500, 260, 400, "#8a9aaa", None, .35) + sea(740, "#2a3442", "#0e1218", 15) + f'<path d="M780,740 Q900,660 1040,680 Q1140,660 1200,740Z" fill="#06070a"/>'
    st += f'<g id="lg14">{glow(600, 300, 400, "#dfe8ff", "#ffffff", .9)}</g>'
    a = 'flash("#lg14",.8,.6);flash("#lg14",2.6,.5);drift("#shk2",0,4,{x:-30});'
    s3 = Shot(11.9, st, cam=(1.0, 1.1, 0, 0, 0, 0), lt=("Cause of death", "Still debated", .8, 2.4), anim=a, fade_in=1.0)
    return dict(shots=[s1, s2, s3], ticker=(1815, 1821), fade_in=.6, fade_out=1.2)


def scene15(d):
    # funeral procession
    p = sky("p15", [(0, "#8a9aaa"), (.55, "#c8d0d4"), (1, "#e8e0d4")]) + clouds(151, 5, 80, 300, "#aab4bc", .6)
    p += f'<path d="M820,200 q140,120 280,0 v560 h-280z" fill="#b8b4b0"/>' + f'<path d="M780,780 L1140,780 V690 Q960,560 780,690Z" fill="#c8c0b8" opacity=".0"/>'
    p += ridge(600, 20, "#a8a8b0", 16, rough=.2) + town(152, -100, 2000, 760, "#9a9aa4", "#e8c890", 100, 230, 80, 140)
    p += "".join(f'<path d="M{x},760 V470" stroke="#6a6a70" stroke-width="12"/><path d="M{x - 50},470 q50,-50 100,0" fill="none" stroke="#5a5a62" stroke-width="10"/>' for x in range(150, 1900, 220))
    p += f'<rect x="-300" y="760" width="2520" height="460" fill="#8a8a90"/>' + f'<path d="M-300,990 H2220" stroke="#cfcfd4" stroke-width="3" opacity=".6"/>'
    p += f'<g id="crd15">{row("person", -100, 900, 28, 76, 1.2, "#2a2a32", 4, 7)}{row("hat", -60, 900, 28, 76, 1.2, "#22222a", 4, 8)}{row("person", -100, 1060, 24, 90, 1.5, "#1a1a22", 4, 9)}</g>'
    p += f'<g id="car15"><rect x="620" y="800" width="520" height="120" rx="10" fill="#10121a"/><rect x="660" y="740" width="440" height="70" fill="#1a1c28"/><rect x="680" y="716" width="400" height="30" rx="6" fill="{GOLD}"/><circle cx="700" cy="930" r="52" fill="#0a0a10" stroke="{GOLD}" stroke-width="6"/><circle cx="1060" cy="930" r="52" fill="#0a0a10" stroke="{GOLD}" stroke-width="6"/>' + "".join(use("horse", 520 - i * 180, 900, 1.3, "#0a0a10") for i in range(2)) + '</g>'
    p += snow(153, 60)
    a = 'mv("#car15",0,3.9,{x:230});mv("#crd15",0,3.9,{x:-120});drift(".snw",0,4,{y:200,x:-60});'
    s1 = Shot(0, p, cam=(1.0, 1.08, 0, 0, 0, 0, 960, 700), lt=("Paris", "15 December 1840", .6, 3.0), anim=a, fade_in=.01)
    # dome at dawn
    dm = sky("dm", [(0, "#8a8ab0"), (.45, "#e0a8a0"), (.75, "#f6c878"), (1, "#fbe3a8")]) + glow(960, 640, 700, "#fff0c0", None, .85)
    dm += ridge(700, 18, "#c88a7a", 17, rough=.3) + town(154, -100, 2000, 820, "#8a6a78", GOLD, 40, 120) + f'<rect x="-300" y="820" width="2520" height="400" fill="#6a4a5a"/>'
    dm += dome(960, 820, 220, "#6a4a5a", "#e8b848") + f'<rect x="600" y="760" width="720" height="60" fill="#7a5a68"/>'
    dm += f'<g id="rays15">' + "".join(f'<path d="M960,450 L{960 + 1500 * math.cos(math.radians(a)):.0f},{450 + 1500 * math.sin(math.radians(a)):.0f} L{960 + 1500 * math.cos(math.radians(a + 4)):.0f},{450 + 1500 * math.sin(math.radians(a + 4)):.0f}Z" fill="#fff0c0" opacity=".12"/>' for a in range(200, 340, 14)) + '</g>'
    a = 'mv("#rays15",0,6,{opacity:.3});'
    s2 = Shot(3.8, dm, cam=(1.35, 1.0, 0, 0, 160, 0, 960, 600), lt=("Les Invalides", "Paris", 1.0, 3.6), anim=a, fade_in=.9)
    # scales
    sc = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#e8dcc0"/>' + glow(960, 500, 900, "#fff6d8", None, .6)
    sc += f'<rect x="930" y="300" width="60" height="660" fill="#3a2418"/><rect x="720" y="960" width="480" height="40" fill="#3a2418"/><circle cx="960" cy="300" r="34" fill="{GOLD}"/>'
    sc += f'<g id="beam"><rect x="360" y="286" width="1200" height="28" rx="12" fill="#6a4a2a"/>'
    sc += f'<g id="pL"><path d="M400,300 L300,640 M400,300 L500,640" stroke="#6a4a2a" stroke-width="5"/><path d="M240,640 H560 Q540,700 400,704 Q260,700 240,640Z" fill="{GOLD}"/>'
    sc += f'<rect x="300" y="540" width="140" height="96" fill="#f8f0d8" stroke="#8a6a3a" stroke-width="4"/>{text(370, 600, "CODE", 30, "#3a1d2a")}<path d="M450,640 q60,-70 90,-10" fill="none" stroke="#3a7a4a" stroke-width="10" stroke-linecap="round"/></g>'
    sc += f'<g id="pR"><path d="M1520,300 L1420,640 M1520,300 L1620,640" stroke="#6a4a2a" stroke-width="5"/><path d="M1360,640 H1680 Q1660,700 1520,704 Q1380,700 1360,640Z" fill="#6a6a70"/>'
    sc += f'<circle cx="1440" cy="600" r="40" fill="#1a1a22"/><rect x="1500" y="540" width="130" height="96" fill="#f8f0d8" stroke="#8a6a3a" stroke-width="4"/><rect x="1500" y="580" width="130" height="22" fill="#140d0a"/></g></g>'
    a = ('tl.set("#beam",{rotation:0,svgOrigin:"960 300"},0);'
         'tl.fromTo("#beam",{rotation:-5,svgOrigin:"960 300"},{rotation:4,svgOrigin:"960 300",duration:2.8,ease:"sine.inOut"},0.2);'
         'tl.to("#beam",{rotation:-2,svgOrigin:"960 300",duration:2.4,ease:"sine.inOut"},3.0);tl.to("#beam",{rotation:0,svgOrigin:"960 300",duration:2.2,ease:"sine.inOut"},5.4);'
         'tl.fromTo("#pL",{rotation:5,svgOrigin:"400 300"},{rotation:-4,svgOrigin:"400 300",duration:2.8,ease:"sine.inOut"},0.2);tl.to("#pL",{rotation:2,svgOrigin:"400 300",duration:2.4,ease:"sine.inOut"},3.0);tl.to("#pL",{rotation:0,svgOrigin:"400 300",duration:2.2,ease:"sine.inOut"},5.4);'
         'tl.fromTo("#pR",{rotation:5,svgOrigin:"1520 300"},{rotation:-4,svgOrigin:"1520 300",duration:2.8,ease:"sine.inOut"},0.2);tl.to("#pR",{rotation:2,svgOrigin:"1520 300",duration:2.4,ease:"sine.inOut"},3.0);tl.to("#pR",{rotation:0,svgOrigin:"1520 300",duration:2.2,ease:"sine.inOut"},5.4);')
    s3 = Shot(11.4, sc, cam=(1.0, 1.1, 0, 0, 0, 0, 960, 600), anim=a, fade_in=1.0)
    # end card
    e = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#140d0a"/>' + glow(960, 540, 900, EMBER, None, .25)
    big = ('<div class="big" id="end" style="left:0;width:1920px;top:330px;text-align:center">'
           '<div style="font-size:104px;letter-spacing:.07em;white-space:nowrap">NAPOLEON BONAPARTE</div>'
           '<div style="width:520px;height:3px;margin:28px auto 0;background:linear-gradient(90deg,transparent,#d9a441,transparent)"></div>'
           '<div style="font-size:56px;letter-spacing:.3em;color:#d9a441;margin-top:30px">1769 - 1821</div>'
           '<div style="font-size:26px;margin-top:120px;opacity:.7;font-style:italic">Original illustrations and synthetic narration. Sources are listed in the project repository.</div></div>')
    s4 = Shot(23.0, e, big=(big, 'tl.fromTo("#end",{opacity:0,y:20},{opacity:1,y:0,duration:1.4,ease:"power2.out"},{S}+.5);'), fade_in=1.0)
    return dict(shots=[s1, s2, s3, s4], ticker=(1840, 1840, 1769, 1769, 1821) if False else (1821, 1821), fade_in=.6, fade_out=.8)


SCENES = {11: scene11, 12: scene12, 13: scene13, 14: scene14, 15: scene15}
