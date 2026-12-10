"""Scenes 1-5."""
from studio import *


def title_card(k):
    html = ('<div class="big" id="ttl" style="left:0;width:1920px;top:250px;text-align:center">'
            '<div style="font-size:32px;letter-spacing:.5em;color:#d9a441">A DOCUMENTARY</div>'
            '<div style="font-size:112px;letter-spacing:.06em;margin-top:22px;white-space:nowrap">NAPOLEON BONAPARTE</div>'
            '<div style="width:560px;height:3px;margin:26px auto 0;background:linear-gradient(90deg,transparent,#d9a441,transparent)"></div>'
            '<div style="font-size:50px;font-style:italic;margin-top:24px">The Rise of an Emperor</div></div>')
    js = 'tl.fromTo("#ttl",{opacity:0,y:20},{opacity:1,y:0,duration:1.4,ease:"power2.out"},{S}+3.0);'
    return (html, js)


def scene1(d):
    # --- nave
    nave = sky("n1", [(0, "#140d0a"), (.5, "#2a1620"), (1, "#5a2a28")])
    nave += glow(960, 380, 700, EMBER, op=.35)
    for i, x in enumerate((700, 960, 1220)):
        nave += f'<polygon points="{x - 40},-100 {x + 40},-100 {x + 330 - i * 330},1000 {x - 330 - i * 330 + 660},1000" fill="{GOLD}" opacity=".07"/>'
    nave += arches(190, 800, 9, 170, 700, "#1d1016", GOLD, 28)
    for x in range(100, 1900, 198):
        nave += f'<rect x="{x}" y="60" width="22" height="760" fill="#120a0e"/>'
    nave += f'<rect x="-300" y="790" width="2520" height="400" fill="#1a0d12"/>'
    # altar steps
    nave += f'<path d="M620,860 L1300,860 L1380,940 L540,940Z" fill="#3a1d2a"/><path d="M700,800 L1220,800 L1300,860 L620,860Z" fill="#5a2a30"/><path d="M780,760 L1140,760 L1220,800 L700,800Z" fill="#7a3b34"/>'
    nave += f'<rect x="920" y="748" width="80" height="14" rx="6" fill="#8b2a3c"/>'
    # crowd
    nave += f'<g id="crwdL" color="#0d0709">{row("person", 90, 1010, 8, 90, 1.7, "#0d0709", 14, 3, 12)}{row("person", 140, 960, 7, 90, 1.4, "#150b0e", 12, 4, 10)}</g>'
    nave += f'<g id="crwdR" color="#0d0709">{row("person", 1240, 1010, 8, 90, 1.7, "#0d0709", 14, 5, 12)}{row("person", 1290, 960, 6, 90, 1.4, "#150b0e", 12, 6, 10)}</g>'
    # pope + attendants
    nave += f'<g><path d="M1170,800 l0,-90 q20,-24 40,0 l0,90z" fill="#e8e0d0" opacity=".85"/><path d="M1180,700 l20,-48 l20,48z" fill="{GOLD}"/><circle cx="1200" cy="690" r="13" fill="#2b1a17"/><rect x="1150" y="796" width="100" height="14" fill="#2a1a14"/></g>'
    nave += napoleon(960, 770, 1.5, "emperor", glow_col=GOLD)
    nave += f'<g id="crown1"><g transform="translate(960,0) scale(.5) translate(-960,0)"><path d="M918,10 L918,-16 L934,-2 L946,-26 L960,-4 L974,-26 L986,-2 L1002,-16 L1002,10Z" fill="{GOLD}" stroke="#b8862a" stroke-width="3"/><rect x="916" y="6" width="88" height="14" rx="4" fill="#e8b848"/><circle cx="960" cy="-30" r="6" fill="#fff0c0"/><circle cx="946" cy="13" r="3.5" fill="#b8312f"/><circle cx="974" cy="13" r="3.5" fill="#2f4f9e"/></g></g>'
    nave += f'<g id="glint1" opacity="0">{glow(960, 520, 160, "#fff0c0", op=.9)}</g>'
    a1 = ('gsap.set("#crown1",{x:0,y:700});'
          'mv("#crown1",5.2,1.4,{y:300},"power2.inOut");mv("#crown1",6.6,.6,{y:0+250},"power1.in");'
          'mv("#crown1",8.0,1.4,{y:-30-30+310-310+330-30},"power2.out");'
          'flash("#glint1",8.4,1.2);sway("#crwdL",3,10,3,5);sway("#crwdR",3,10,-3,5);')
    # fix crown path: raise from altar (y~700) to above the head, then lower onto head (~ y 555)
    a1 = ("gsap.set('#crown1',{x:0,y:690});"
          "mv('#crown1',5.4,1.6,{y:350},'power2.inOut');mv('#crown1',7.0,1.6,{y:508},'power2.inOut');"
          "flash('#glint1',8.7,1.4);sway('#crwdL',3,10,3,5);sway('#crwdR',3,10,-3,5);"
          "tl.fromTo('#cam0',{scale:1,x:0,y:0,svgOrigin:'960 540'},{scale:1.12,duration:4.8,ease:'none',svgOrigin:'960 540'},0);"
          "tl.to('#cam0',{scale:2.5,x:0,y:88,svgOrigin:'960 540',duration:2.4,ease:'power2.inOut'},4.8);"
          "tl.to('#cam0',{scale:2.5,x:0,y:88,svgOrigin:'960 540',duration:2.2,ease:'none'},7.2);"
          "tl.to('#cam0',{scale:1.25,x:0,y:0,svgOrigin:'960 540',duration:2.2,ease:'power2.inOut'},9.4);")
    s1 = Shot(0, nave, cam=None, lt=("Notre-Dame, Paris", "2 December 1804", 2.2, 4.8), anim=a1, fade_in=0.01)
    # --- island coast with cadet + title
    c = sky("c1", [(0, "#1b1a33"), (.4, "#6a3b4e"), (.7, "#d9743a"), (1, "#f2b05a")])
    c += stars(4, 60, 420) + glow(1330, 700, 420, "#ffd27a", "#ffe9a8", .9)
    c += clouds(5, 5, 160, 330, "#2a1d2b", .5)
    c += ridge(700, 50, "#3a1d2a", 11) + sea(730, "#7a3b4e", "#2a1830", 6)
    c += f'<path d="M-300,1100 L-300,860 Q300,780 900,840 Q1300,880 1500,1100Z" fill="#1d1016"/><path d="M-300,1100 L-300,930 Q200,880 700,930 L900,1100Z" fill="#120a0e"/>'
    c += use("person", 520, 876, 1.1, "#0b0608") + f'<g class="cc"><path d="M514,820 q6,-8 12,0" stroke="{WHITE}" stroke-width="3" fill="none"/></g>'
    c += f'<g id="boat">{use("ship", 1180, 735, .3, "#120a0e")}</g>'
    a2 = 'mv("#boat",0,10,{x:-60});'
    s2 = Shot(11.2, c, cam=(1.35, 1.0, 120, 0, -40, 0, 700, 800), anim=a2, big=title_card(1), fade_in=1.2)
    return dict(shots=[s1, s2], ticker=(1804, 1804), fade_in=.6, fade_out=.7)


def scene2(d):
    # map of Mediterranean
    ax, ay = pt("med", "Ajaccio")
    m = parchment("p2") + map_layer("med", sea_col="#cdb98a")
    m += marker(ax, ay, "Ajaccio", INK, EMBER, 34, 24, -18)
    m += route([pt("med", "Toulon"), (ax - 50, ay - 30)], "rt2", GOLD, 5, "8 10")
    m += text(520, 160, "MEDITERRANEAN", 34, "#8a6a3a", "middle", True, 14, op=.8)
    a = ('draw("#rt2",1.5,2.5);from(".mk .ring",0.3,1.2,{scale:3,opacity:0,transformOrigin:"center"});'
         'tl.to(".mk .ring",{scale:1.5,opacity:.3,duration:1.4,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"center"},1.6);')
    s1 = Shot(0, m, cam=(1.0, 2.6, 0, 0, 0, 0, ax, ay), lt=("Ajaccio, Corsica", "15 August 1769", .8, 4.4), anim=a, fade_in=.01)
    # dawn harbour
    h = sky("h2", [(0, "#4a3a66"), (.45, "#b98aa0"), (.75, "#f3b06a"), (1, "#f8d79a")])
    h += glow(1000, 640, 380, "#fff0c0", "#fff6d8", .9) + clouds(9, 4, 150, 300, "#d9a4b0", .5)
    h += ridge(600, 70, "#7a5a78", 21) + sea(660, "#c88a8a", "#4a3a60", 7)
    pastel = ["#e8b8a0", "#e8d0a0", "#b8c8d0", "#d8a8a8", "#c8d0a8"]
    r = random.Random(12)
    x = -100
    while x < 2000:
        w, hh = r.uniform(90, 150), r.uniform(100, 190)
        h += f'<rect x="{x:.0f}" y="{820 - hh:.0f}" width="{w:.0f}" height="{hh:.0f}" fill="{r.choice(pastel)}"/><path d="M{x:.0f},{820 - hh:.0f} l{w / 2:.0f},-40 l{w / 2:.0f},40z" fill="#a85a4a"/>'
        for q in range(2):
            h += f'<rect x="{x + 18 + q * (w / 2 - 6):.0f}" y="{820 - hh + 30:.0f}" width="16" height="26" fill="#5a3a50"/>'
        x += w + 6
    h += f'<rect x="-300" y="820" width="2520" height="400" fill="#3a2a40"/><rect x="-300" y="820" width="2520" height="22" fill="#6a4a58"/>'
    h += f'<g id="bt2">{use("ship", 400, 790, .35, "#2a1830")}{use("ship", 1500, 780, .28, "#2a1830")}</g>'
    h += "".join(f'<path d="M{200 + i * 330},{300 - (i % 2) * 40} q18,-14 34,0 q18,-14 34,0" stroke="#4a3050" stroke-width="3" fill="none" class="gull"/>' for i in range(5))
    a = 'mv("#bt2",0,3.2,{x:40});drift(".gull",0,3.2,{x:60,y:-10});'
    s2 = Shot(5.7, h, cam=(1.0, 1.12, 0, -30, 0, 0, 960, 600), anim=a)
    # school facade
    sc = sky("s2", [(0, "#6a5a8a"), (1, "#e8c890")])
    sc += glow(300, 200, 420, "#fff0c0", None, .6)
    sc += f'<rect x="260" y="250" width="1400" height="700" fill="#b8a888"/><rect x="260" y="250" width="1400" height="34" fill="#8a7a5a"/><path d="M200,250 L960,110 L1720,250Z" fill="#8a6a5a"/>'
    sc += arches(320, 700, 8, 120, 220, "#3a2a34", "#e8c890", 40) + arches(320, 430, 8, 120, 160, "#3a2a34", "#e8c890", 40)
    sc += f'<rect x="780" y="720" width="360" height="260" rx="0" fill="#2a1a22"/><path d="M780,780 A180,180 0 0 1 1140,780V980H780Z" fill="#1c1018"/>'
    sc += f'<rect x="-300" y="940" width="2520" height="300" fill="#6a5a50"/>'
    sc += f'<g id="boy">{use("person", 560, 1000, 1.8, "#27406f")}</g>'
    a = 'mv("#boy",0.4,3.6,{x:430});'
    s3 = Shot(8.9, sc, cam=(1.25, 1.0, 0, 0, 220, 0, 960, 300), lt=("Military schools, France", "1779 to 1785", 1.4, 3.2), anim=a, fade_in=.9)
    # ledger
    lg = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#1c1210"/>' + glow(960, 540, 900, EMBER, None, .35)
    lg += f'<g><path d="M300,200 L960,240 L960,900 L300,860Z" fill="#e8d6a8"/><path d="M1620,200 L960,240 L960,900 L1620,860Z" fill="#dcc794"/><path d="M960,240 V900" stroke="#8a6a3a" stroke-width="5"/>'
    for i in range(8):
        lg += f'<path d="M360,{300 + i * 66} L900,{318 + i * 66} M1020,{318 + i * 66} L1560,{300 + i * 66}" stroke="#a88a58" stroke-width="2" opacity=".6"/>'
    lg += f'</g>'
    lg += '<defs><clipPath id="cpk"><rect id="cpr" x="1000" y="420" width="0" height="220"/></clipPath></defs><g clip-path="url(#cpk)">' + text(1290, 580, "42 / 58", 190, "#3a1d2a", "middle", False, 6, cls="rk") + '</g>' 
    lg += text(630, 440, "Class of 1785", 56, "#5a3a2a", "middle", True, 0, cls="rk2")
    a = 'mv("#cpr",1.6,2.2,{attr:{width:560}},"none");show(".rk2",.4,.8);'
    s4 = Shot(13.8, lg, cam=(1.0, 1.12, 0, 0, 0, 0, 1200, 560), lt=("Paris, 1785", "Ranked 42nd of 58", .4, 3.0), anim=a, fade_in=.8)
    # young officer and cannon
    o = sky("o2", [(0, "#3a2a50"), (.6, "#d9743a"), (1, "#f2b05a")]) + glow(1300, 640, 420, "#ffd27a", None, .8)
    o += ridge(760, 40, "#3a1d2a", 5) + ground(860, "#2a1620")
    o += use("cannon", 1280, 900, 2.2, "#120a0e") + napoleon(900, 930, 1.7, "cadet", glow_col=EMBER)
    s5 = Shot(17.3, o, cam=(1.0, 1.2, 0, 0, 0, 0, 1000, 700), anim='from(".nap",0.2,1.2,{x:-80,opacity:0});', fade_in=.9)
    return dict(shots=[s1, s2, s3, s4, s5], ticker=(1769, 1785), fade_in=.6, fade_out=.7)


def scene3(d):
    # night harbour
    n = sky("n3", [(0, "#0c0a1c"), (.6, "#1b1a33"), (1, "#3a2a50")]) + stars(31, 120, 560)
    n += f'<circle cx="1500" cy="170" r="60" fill="#f3e6c8" opacity=".9"/>' + glow(1500, 170, 260, "#c8d8ff", None, .35)
    n += ridge(640, 60, "#1a1228", 7) + sea(700, "#1d2244", "#0b0b1c", 4)
    for i, (x, y, s) in enumerate([(380, 740, .55), (800, 770, .7), (1280, 750, .6), (1650, 790, .8)]):
        n += use("ship", x, y, s, "#0a0810") + f'<circle class="lan" cx="{x - 10 * s}" cy="{y - 70 * s}" r="{5 + 3 * s}" fill="{GOLD}"/>' + glow(x - 10 * s, y - 70 * s, 40, GOLD, None, .6)
    n += f'<path d="M1480,640 L1480,480 L1600,440 L1600,640Z" fill="#0f0b1a"/>'
    a = 'tl.to(".lan",{opacity:.4,duration:.8,yoyo:true,repeat:6,ease:"sine.inOut"},0);'
    s1 = Shot(0, n, cam=(1.0, 1.12, 0, -40, 0, 0), lt=("Toulon, August 1793", "British fleet in the harbour", 2.4, 4.8), anim=a, fade_in=.01)
    # batteries
    b = sky("b3", [(0, "#0c0a1c"), (1, "#2a1a38")]) + stars(32, 80, 400) + glow(1600, 200, 260, "#c8d8ff", None, .3)
    b += ridge(520, 80, "#150f24", 14) + f'<path d="M1100,640 L1100,420 L1480,380 L1840,420 L1840,640Z" fill="#0e0a1a"/>' + tower(1160, 420, 70, 110, "#0e0a1a") + tower(1700, 420, 70, 110, "#0e0a1a")
    b += ground(700, "#120c1e") + ridge(740, 30, "#0b0814", 3)
    b += "".join(use("cannon", 220 + i * 340, 860, 1.5, "#050308") for i in range(4))
    b += "".join(use("sol", 150 + i * 120 + (i % 2) * 20, 880, 1.1, "#050308") for i in range(12))
    b += napoleon(1010, 900, 1.5, "officer", glow_col=EMBER)
    b += f'<path d="M1040,780 L1130,730" stroke="#27406f" stroke-width="10" stroke-linecap="round" class="pt3"/>'
    a = 'from(".pt3",1.0,.8,{opacity:0});' + "".join(f'flash("#mf{i}",{2.4 + i * .9},.4);' for i in range(3))
    b += "".join(f'<g id="mf{i}">{glow(300 + i * 340 + 130, 800, 120, EMBER, "#fff0c0", 1)}</g>' for i in range(3))
    s2 = Shot(8.0, b, cam=(1.1, 1.1, -60, -300, 0, 0, 960, 560), anim=a)
    # midnight assault
    s = sky("a3", [(0, "#0c0a1c"), (.7, "#2a1a38"), (1, "#5a2a30")]) + stars(33, 70, 300)
    s += ridge(480, 70, "#150f24", 17) + f'<path d="M0,1100 L1920,520 L1920,1100Z" fill="#1d1226"/>' + f'<path d="M1100,640 L1100,380 L1920,340 L1920,640Z" fill="#0e0a1a"/>'
    for i in range(7):
        s += f'<g class="col3">{row("sol", 140 + i * 40, 980 - i * 62, 8, 62, 1.15 - i * .06, "#050308", 6, i + 3)}</g>'
    s += "".join(f'<g id="g3{i}">{glow(1250 + i * 170, 470 - (i % 2) * 20, 110, EMBER, "#fff0c0", 1)}</g>' for i in range(5))
    s += f'<g id="sm3">{smoke(5, 1400, 520, 14, "#2a2230", 50, 160, 380)}</g>'
    a = "".join(f'flash("#g3{i}",{1.0 + i * 1.1},.4);' for i in range(5)) + 'mv(".col3",0,5.4,{x:260,y:-120});shake("#shk2",1.0,6,6);shake("#shk2",3.2,6,6);drift("#sm3",0,5.6,{x:-60,y:-30});'
    s3 = Shot(13.4, s, cam=(1.0, 1.18, 0, -80, 0, -20, 1300, 500), lt=("Toulon, 16 December 1793", "The assault begins at midnight", 1.2, 3.6), anim=a, fade_in=.8)
    # dawn
    dw = sky("d3", [(0, "#3a3a66"), (.4, "#b98aa0"), (.7, "#f3b06a"), (1, "#f8d79a")]) + glow(960, 700, 520, "#fff0c0", "#fff6d8", .9)
    dw += ridge(620, 60, "#7a5a78", 18) + sea(700, "#c88a8a", "#4a3a60", 8)
    dw += f'<path d="M1200,700 L1200,440 L1600,410 L1900,450 L1900,700Z" fill="#3a2a40"/>' + tower(1240, 440, 64, 100, "#3a2a40")
    dw += f'<g id="fl3"><path d="M1740,300 V440" stroke="#2a1a24" stroke-width="5"/>{flag(1740, 440, 1.0)}</g>'
    dw += f'<g id="shs">{use("ship", 380, 760, .6, "#2a1830")}{use("ship", 760, 780, .7, "#2a1830")}</g>'
    dw += f'<g><path d="M820,980 l30,-120 h120 l30,120z" fill="#27406f" opacity="0"/></g>'
    a = 'from("#fl3",0.4,2.8,{y:140},"power2.out");mv("#shs",0.5,5,{x:-420});'
    sash = (f'<g id="gen" transform="translate(960,560)"><path d="M-140,-30 L140,40" stroke="{WHITE}" stroke-width="22"/><path d="M-140,-10 L140,60" stroke="{RED}" stroke-width="8"/>'
            f'<rect x="-190" y="-80" width="70" height="26" fill="{GOLD}"/><g stroke="{GOLD}" stroke-width="3"><path d="M-190,-54 v40 M-170,-54 v46 M-150,-54 v40 M-130,-54 v44"/></g></g>')
    s4 = Shot(17.0, dw, cam=(1.12, 1.0, 0, 0, -60, 40, 960, 600), lt=("Toulon, December 1793", "Brigadier General, aged 24", 2.8, 3.4), anim=a, fade_in=1.0)
    return dict(shots=[s1, s2, s3, s4], ticker=(1793, 1793), fade_in=.6, fade_out=.7)


def scene4(d):
    st = sky("st4", [(0, "#2a1a38"), (.55, "#7a3b4e"), (.85, "#d9743a"), (1, "#f2b05a")])
    st += glow(960, 560, 600, "#f2b05a", None, .5) + clouds(41, 5, 80, 260, "#3a1d2a", .5)
    # street canyon
    st += f'<path d="M-100,0 L560,0 L760,640 L-100,760Z" fill="#241420"/><path d="M2020,0 L1360,0 L1160,640 L2020,760Z" fill="#241420"/>'
    st += f'<path d="M760,640 L1160,640 L1160,520 L760,520Z" fill="#3a2430"/>' + arches(780, 640, 5, 62, 100, "#1a0e14", GOLD, 10)
    st += "".join(f'<rect x="{150 + i * 90}" y="{200 + i * 40}" width="40" height="70" fill="{GOLD}" opacity=".55"/>' for i in range(4))
    st += "".join(f'<rect x="{1700 - i * 90}" y="{200 + i * 40}" width="40" height="70" fill="{GOLD}" opacity=".55"/>' for i in range(4))
    st += f'<path d="M-100,760 L760,640 L1160,640 L2020,760 L2020,1200 L-100,1200Z" fill="#2a1824"/>'
    for i in range(8):
        st += f'<g class="adv">{row("person", 780 + i * 0, 650 + i * 40 - 20 + 0, 11 - 0, 34 + i * 4, .5 + i * .12, "#0c0608", 8, 50 + i, 0)}</g>'
    a = 'mv(".adv",0.3,4.8,{y:34,scale:1.1,transformOrigin:"50% 50%"});'
    s1 = Shot(0, st, cam=(1.0, 1.15, 0, 0, 0, 0, 960, 640), lt=("Paris, 5 October 1795", "13 Vendémiaire", 1.0, 3.8), anim=a, fade_in=.01)
    # cannons + Napoleon + Barras
    c = sky("c4", [(0, "#2a1a38"), (.6, "#6a2f40"), (1, "#d9743a")]) + glow(1100, 560, 520, "#f2b05a", None, .5)
    c += f'<path d="M-100,0 L500,0 L700,700 L-100,820Z" fill="#241420"/><path d="M2020,0 L1420,0 L1220,700 L2020,820Z" fill="#241420"/>'
    c += f'<g id="bal"><rect x="1440" y="300" width="360" height="26" fill="#1a0e14"/><rect x="1440" y="300" width="10" height="100" fill="#1a0e14"/><rect x="1790" y="300" width="10" height="100" fill="#1a0e14"/>{use("person", 1640, 300, 1.5, "#0c0608")}</g>'
    c += f'<path d="M-100,820 L700,700 L1220,700 L2020,820 L2020,1200 L-100,1200Z" fill="#2a1824"/>'
    c += f'<g id="sm4">{smoke(7, 960, 760, 18, "#bba890", 90, 300, 440)}</g><g id="bl4">{glow(780, 840, 260, EMBER, "#fff0c0", 1)}{glow(1120, 840, 260, EMBER, "#fff0c0", 1)}</g>'
    c += use("cannon", 640, 960, 3.2, "#0a0608") + use("cannon", 1240, 960, 3.2, "#0a0608", True)
    c += use("horse", 960, 900, 2.0, "#120a0e") + napoleon(960, 740, .9, "officer")
    a = 'flash("#bl4",5.2,.7);shake("#shk1",5.2,10,8);from("#sm4",5.3,2.5,{opacity:0});drift("#sm4",5.3,6,{y:-60,x:30});show("#bal",.01,.01);'
    s2 = Shot(5.2, c, cam=(1.08, 1.0, 0, 0, 20, 0, 960, 700), anim=a, fade_in=.7)
    # empty street
    e = sky("e4", [(0, "#4a3a52"), (.6, "#b98a8a"), (1, "#f3c890")]) + glow(960, 600, 520, "#fff0c0", None, .5)
    e += f'<path d="M-100,0 L560,0 L760,640 L-100,760Z" fill="#3a2a38"/><path d="M2020,0 L1360,0 L1160,640 L2020,760Z" fill="#3a2a38"/>'
    e += f'<path d="M-100,760 L760,640 L1160,640 L2020,760 L2020,1200 L-100,1200Z" fill="#5a4048"/>'
    r = random.Random(77)
    e += "".join(f'<ellipse cx="{r.uniform(500, 1400):.0f}" cy="{r.uniform(760, 960):.0f}" rx="{r.uniform(14, 26):.0f}" ry="7" fill="#120a0e"/>' for _ in range(14))
    e += f'<g id="sm4b">{smoke(8, 960, 700, 20, "#d8c8b0", 100, 380, 600)}</g>'
    a = 'mv("#sm4b",0,4,{opacity:0});'
    s3 = Shot(10.0, e, cam=(1.18, 1.0, 0, 0, 0, 0, 960, 640), lt=("Command of the Army of Italy", "Awarded after the day", 1.2, 3.0), anim=a, fade_in=.9)
    return dict(shots=[s1, s2, s3], ticker=(1795, 1796), fade_in=.6, fade_out=.8)


def scene5(d):
    mp = parchment("p5") + map_layer("italy", sea_col="#cdb98a")
    P = lambda n: pt("italy", n)
    pts = [P("Nice"), P("Montenotte"), P("Lodi"), P("Arcole"), P("Rivoli"), P("Mantua"), P("CampoFormio")]
    mp += route(pts, "rt5", GOLD, 9) + route(pts, "rt5b", EMBER, 3, "2 14")
    labels = [("Nice", "Nice  ·  March 1796", "start"), ("Montenotte", "Montenotte  ·  12 Apr 1796", "start"), ("Lodi", "Lodi  ·  10 May 1796", "end"),
              ("Arcole", "Arcole  ·  15 to 17 Nov 1796", "start"), ("Rivoli", "Rivoli  ·  14 Jan 1797", "end"), ("Mantua", "Mantua", "end"), ("CampoFormio", "Campo Formio  ·  17 Oct 1797", "start")]
    for i, (k, lab, an) in enumerate(labels):
        x, y = P(k)
        mp += marker(x, y, lab, INK, EMBER, 30, 24 if an == "start" else -24, -18 if i % 2 == 0 else 34, f"m5{i}", an)
    # coach and joséphine
    cx, cy = P("Nice")
    mp += f'<g id="coach"><rect x="{cx - 80}" y="{cy - 120}" width="70" height="44" rx="8" fill="#5a2a30"/><circle cx="{cx - 65}" cy="{cy - 72}" r="12" fill="#2a1a14"/><circle cx="{cx - 25}" cy="{cy - 72}" r="12" fill="#2a1a14"/><path d="M{cx - 20},{cy - 100} l30,-6 v10 z" fill="{GOLD}"/></g>'
    mp += f'<g id="army5" color="{BLUE}">{row("sol", cx, cy, 5, 14, .5, BLUE, 2, 5)}</g>'
    mp += text(960, 90, "THE ITALIAN CAMPAIGN", 38, "#8a6a3a", "middle", True, 12)
    xs = [i / 6 for i in range(7)]
    a = ('draw("#rt5",0.8,15.6);show("#rt5b",.8,.6);')
    times = [1.0, 3.0, 10.6, 12.8, 14.0, 15.4, 16.8]
    for i, t in enumerate(times):
        a += f'show(".m5{i}",{t},.6);'
    a += 'from("#coach",5.0,1.4,{x:-60,opacity:0});hide("#coach",8.4,.8);'
    # army icon travels along path
    a += ('(function(){var L=Q("#rt5").getTotalLength();var o={p:0};var g=Q("#army5");tl.to(o,{p:1,duration:15.6,ease:"none",onUpdate:function(){var pt=Q("#rt5").getPointAtLength(o.p*L);g.setAttribute("transform","translate("+(pt.x-'
         + str(cx) + ')+","+(pt.y-' + str(cy) + ')+")");}},0.8);})();')
    s1 = Shot(0, mp, cam=(1.35, 1.0, 100, 0, 0, 0, 760, 700), lt=("Paris, 9 March 1796", "Marriage to Joséphine", 5.0, 3.4), anim=a, fade_in=.01)
    # Lodi insert window + final banner
    v = sky("v5", [(0, "#3a2a50"), (.6, "#d9743a"), (1, "#f2b05a")]) + glow(960, 620, 560, "#ffd27a", "#ffe9a8", .8)
    v += ridge(740, 50, "#3a1d2a", 5) + ground(860, "#2a1620")
    v += "".join(f'<g class="bn">{flag(260 + i * 270, 880, 1.2)}</g>' for i in range(7))
    v += napoleon(960, 960, 2.0, "officer", glow_col=GOLD)
    v += f'<g class="wr" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"><path d="M600,400 Q640,700 960,740"/><path d="M1320,400 Q1280,700 960,740"/></g>'
    v += "".join(f'<ellipse class="wr" cx="{618 + i * 8 - (i % 2) * 22}" cy="{450 + i * 46}" rx="22" ry="9" fill="{GOLD}" transform="rotate({-30 + i * 10} {618 + i * 8} {450 + i * 46})"/>' for i in range(6))
    a = 'from(".bn",0.2,1.8,{y:60,opacity:0},"power2.out");from(".wr",0.5,1.6,{opacity:0});'
    s2 = Shot(17.3, v, cam=(1.0, 1.14, 0, 0, 0, 0, 960, 600), lt=("Treaty of Campo Formio", "17 October 1797", 1.0, 2.2), anim=a, fade_in=.9)
    return dict(shots=[s1, s2], ticker=(1796, 1797), fade_in=.6, fade_out=.7)


SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5}
