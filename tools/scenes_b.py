"""Scenes 6-10."""
from studio import *


def scene6(d):
    M = lambda n: pt("med", n)
    mp = parchment("p6") + map_layer("med", sea_col="#cdb98a")
    a_, b_ = M("Toulon"), M("Alexandria")
    mp += curve(a_, b_, "rt6", 120, GOLD, 8) + curve(a_, b_, "rt6b", 120, EMBER, 3, "2 14")
    mp += marker(a_[0], a_[1], "Toulon", INK, EMBER, 32, -24, -16, "mkA", "end") + marker(b_[0], b_[1], "Alexandria", INK, EMBER, 32, -26, 40, "mkB", "end")
    mp += text(960, 110, "THE EGYPTIAN EXPEDITION", 38, "#8a6a3a", "middle", True, 12)
    mp += f'<g id="fl6">{use("ship", a_[0], a_[1], .22, "#2a1a14")}{use("ship", a_[0] + 30, a_[1] + 14, .18, "#2a1a14")}{use("ship", a_[0] + 14, a_[1] - 16, .18, "#2a1a14")}</g>'
    mp += text(1100, 300, "about 40,000 men", 44, "#5a3a2a", "middle", True, 2, cls="men6")
    a = ('draw("#rt6",0.6,3.4);show("#rt6b",.6,.4);show(".mkA",.2,.6);show(".mkB",3.8,.6);show(".men6",1.2,.8);'
         '(function(){var P=Q("#rt6"),L=P.getTotalLength(),o={p:0},g=Q("#fl6");tl.to(o,{p:1,duration:3.4,ease:"none",onUpdate:function(){var q=P.getPointAtLength(o.p*L);g.setAttribute("transform","translate("+(q.x-' + str(a_[0]) + ')+","+(q.y-' + str(a_[1]) + ')+")");}},0.6);})();')
    s1 = Shot(0, mp, cam=(1.0, 1.5, 0, 0, 0, 0, 1300, 700), anim=a, fade_in=.01)
    # pyramids
    p = sky("py", [(0, "#c9a066"), (.5, "#f0c878"), (1, "#f6dc9a")]) + glow(560, 340, 480, "#fff0c0", "#fff6d8", .9)
    p += f'<path d="M1100,700 L1400,330 L1700,700Z" fill="#c08a4a"/><path d="M1400,330 L1700,700 L1500,700Z" fill="#8a5a38"/><path d="M1500,700 L1720,450 L1920,700Z" fill="#b87a42"/><path d="M1720,450 L1920,700 L1800,700Z" fill="#7a4a30"/>'
    p += ridge(700, 18, "#d8a860", 8, rough=.5) + ground(720, "#e0b46a")
    p += f'<path d="M-300,820 Q500,780 1200,830 T2300,820 V1300 H-300Z" fill="#c8944a"/>'
    # squares: hollow rectangles
    sq = ""
    for ci, (cx, cy) in enumerate([(540, 800), (1000, 860), (1420, 800)]):
        s = .85 if ci != 1 else 1.1
        for i in range(8):
            for j in range(6):
                if 0 < i < 7 and 0 < j < 5: continue
                sq += use("sol", cx + i * 26 * s - 100, cy + j * 22 * s, s * .8, "#27406f")
    p += f'<g id="sq6">{sq}</g>'
    cav = ""
    r = random.Random(61)
    for i in range(46):
        cav += f'<g class="cv">{use("horse", -200 - r.uniform(0, 700) + (i % 6) * 40, 740 + r.uniform(0, 260), r.uniform(.45, .7), "#6a3a1a")}</g>'
    p += f'<g id="cav6">{cav}</g><g id="dust6">{smoke(62, 960, 860, 16, "#e8c890", 70, 80, 900)}</g>'
    p += napoleon(300, 700, 1.1, "officer")
    a = ('mv("#cav6",0.3,4.2,{x:1300},"power1.in");sway("#sq6",4.3,3,3,6);mv("#dust6",0.5,6,{x:80,opacity:.4});')
    s2 = Shot(4.2, p, cam=(1.0, 1.1, 0, -20, 0, 0, 960, 700), lt=("Battle of the Pyramids", "21 July 1798", 1.6, 3.4), anim=a, fade_in=.8)
    # Nile night
    n = sky("n6", [(0, "#080a1c"), (.6, "#14183a"), (1, "#2a2a50")]) + stars(66, 90, 480) + glow(1500, 200, 300, "#c8d8ff", None, .3)
    n += sea(660, "#1a2248", "#080a18", 9) + ridge(640, 30, "#0b0912", 31, rough=.4, bottom=700)
    for i, (x, y, s) in enumerate([(300, 760, .8), (700, 790, .7), (1100, 770, .85), (1500, 800, .65), (1800, 760, .75)]):
        n += use("ship", x, y, s, "#050408")
    n += f'<g id="fire6">{use("ship", 960, 810, 1.1, "#1a0a0a")}{glow(960, 690, 360, EMBER, "#ffd27a", 1)}</g>'
    n += "".join(f'<g id="cf{i}">{glow(240 + i * 330, 700 - (i % 2) * 20, 110, EMBER, "#fff0c0", 1)}</g>' for i in range(5))
    n += f'<g id="sm6">{smoke(70, 960, 600, 12, "#241830", 70, 250, 300)}</g>'
    a = "".join(f'flash("#cf{i}",{.8 + i * 1.0},.45);' for i in range(5)) + 'tl.to("#fire6",{opacity:.75,duration:.7,yoyo:true,repeat:7,ease:"sine.inOut"},0.4);drift("#sm6",0,5.8,{y:-60,x:40});'
    s3 = Shot(8.9, n, cam=(1.0, 1.0, -60, 60, 0, 0), lt=("Battle of the Nile", "1 to 3 August 1798", 1.6, 3.4), anim=a, fade_in=.9)
    # frigate slipping away
    f_ = sky("f6", [(0, "#060818"), (.7, "#18204a"), (1, "#2a3a60")]) + stars(67, 100, 420) + glow(1400, 260, 420, "#dfe8ff", "#f3f6ff", .55)
    f_ += sea(600, "#1c2a58", "#0a0e22", 10)
    f_ += "".join(use("ship", x, 690, .6, "#06060c") for x in (180, 520, 1560))
    f_ += f'<path d="M1100,600 L1700,600" stroke="#dfe8ff" stroke-width="3" opacity=".25"/>'
    f_ += f'<g id="frig">{use("ship", 800, 720, .8, "#0b0a12")}{napoleon(720, 700, .38, "grey")}</g>'
    a = 'mv("#frig",0,7,{x:700});'
    s4 = Shot(14.7, f_, cam=(1.9, 1.0, 0, 0, 0, 0, 900, 700), lt=("Back to France", "1799", 2.0, 3.6), anim=a, fade_in=1.0)
    return dict(shots=[s1, s2, s3, s4], ticker=(1798, 1799), fade_in=.6, fade_out=.8)


def scene7(d):
    # council hall
    h = sky("h7", [(0, "#1a0f0c"), (1, "#4a2a2a")]) + glow(960, 400, 700, GOLD, None, .35)
    h += arches(150, 700, 8, 190, 520, "#2a1610", "#e8b868", 40)
    h += f'<rect x="-300" y="700" width="2520" height="500" fill="#2a1a14"/>'
    for i in range(4):
        h += f'<path d="M{100 - i * 20},{780 + i * 70} L{1820 + i * 20},{780 + i * 70} L{1820 + i * 20},{810 + i * 70} L{100 - i * 20},{810 + i * 70}Z" fill="#3a2418" opacity=".9"/>'
        h += row("person", 160 + (i % 2) * 40, 780 + i * 70, 16, 108, 1.0 + i * .22, "#0d0709", 10, 70 + i)
    h += f'<rect x="780" y="620" width="360" height="190" fill="#4a2a20"/><rect x="760" y="610" width="400" height="24" fill="#5a3426"/>'
    h += napoleon(960, 620, 1.5, "officer", glow_col=GOLD)
    a = 'sway(".nap",1,6,2,6);'
    s1 = Shot(0, h, cam=(1.0, 1.2, 0, 0, 0, 0, 960, 700), lt=("Saint-Cloud", "9 to 10 November 1799", 2.4, 3.8), anim=a, fade_in=.01)
    # shouting: fists
    c = sky("c7", [(0, "#1a0f0c"), (1, "#5a2a2a")]) + glow(960, 400, 700, EMBER, None, .35)
    c += arches(150, 700, 8, 190, 520, "#2a1610", "#e8b868", 40) + f'<rect x="-300" y="700" width="2520" height="500" fill="#2a1a14"/>'
    for i in range(4):
        c += f'<g class="fist{i}">{row("person", 160 + (i % 2) * 40, 780 + i * 70, 16, 108, 1.0 + i * .22, "#0d0709", 10, 90 + i)}</g>'
        c += "".join(f'<path class="fs" d="M{175 + (i % 2) * 40 + k * 108},{760 + i * 70 - 62 * (1 + i * .22)} v-30" stroke="#0d0709" stroke-width="5"/>' for k in range(16))
    c += f'<rect x="780" y="620" width="360" height="190" fill="#4a2a20"/>' + napoleon(960, 620, 1.5, "officer", glow_col=GOLD)
    a = 'sway(".fs",0.3,3,6,10);shake("#shk1",0.8,5,10);mv(".nap",1.8,1.2,{x:50},"power1.inOut");'
    s2 = Shot(7.9, c, cam=(1.12, 1.18, 0, 0, 0, 0, 960, 700), anim=a, fade_in=.7)
    # grenadiers advance
    g = sky("g7", [(0, "#1a0f0c"), (1, "#4a2a2a")]) + glow(960, 380, 800, GOLD, None, .3)
    g += arches(150, 700, 8, 190, 520, "#2a1610", "#e8b868", 40) + f'<rect x="-300" y="700" width="2520" height="500" fill="#2a1a14"/>'
    g += f'<rect x="780" y="620" width="360" height="190" fill="#4a2a20"/>' + use("person", 960, 620, 1.6, "#0d0709")
    g += f'<path d="M980,540 L1100,470" stroke="#0d0709" stroke-width="12" stroke-linecap="round"/>'
    g += f'<g id="gr7">{block("gren", 300, 900, 12, 3, 120, 56, 1.6, "#1a2a52")}</g>'
    g += f'<g id="gr7b">{block("gren", 240, 760, 14, 2, 120, 50, 1.2, "#27406f")}</g>'
    a = 'mv("#gr7",0,5.5,{y:-110,scale:.92,transformOrigin:"50% 50%"});mv("#gr7b",0,5.5,{y:-50});'
    s3 = Shot(9.3, g, cam=(1.0, 1.2, 0, 0, 0, 0, 960, 600), anim=a, fade_in=.8)
    # lit window
    w = sky("w7", [(0, "#0a0a1c"), (1, "#2a1a30")]) + stars(75, 90, 520)
    w += f'<path d="M300,1100 V300 H1620 V1100Z" fill="#150f1c"/>' + "".join(f'<rect x="{360 + i * 190}" y="{360 + j * 200}" width="90" height="130" fill="#0a0812"/>' for i in range(7) for j in range(3))
    w += window_lit(930, 560, 110, 150) + glow(985, 635, 240, GOLD, None, .6)
    w += f'<g><path d="M960,690 q10,-40 25,0z" fill="#050308"/></g>'
    w += f'<path d="M300,300 L960,170 L1620,300Z" fill="#0f0a16"/>'
    w += f'<rect x="-300" y="1000" width="2520" height="200" fill="#0b0812"/>'
    s4 = Shot(13.4, w, cam=(1.0, 1.28, 0, 0, 160, 0, 985, 635), lt=("Luxembourg Palace", "First Consul", 3.0, 3.4), anim='tl.to("#shk3",{opacity:.92,duration:.5,yoyo:true,repeat:5},1);', fade_in=.9)
    return dict(shots=[s1, s2, s3, s4], ticker=(1799, 1799), fade_in=.6, fade_out=.8)


def scene8(d):
    W = 1920
    P = []
    # panel 1 Marengo propaganda poster
    p = sky("pm", [(0, "#f3d89a"), (1, "#e8b868")]) + glow(960, 420, 600, "#fff0c0", None, .6)
    p += ridge(560, 110, "#8a6a4a", 3, 0, 2100) + ridge(660, 70, "#5a3a30", 4, 0, 2100)
    p += f'<g>{block("sol", 520, 900, 16, 4, 52, 44, 1.5, "#27406f")}</g>' + flag(900, 700, 1.7)
    p += text(960, 240, "MARENGO", 120, "#3a1d2a", "middle", False, 20) + text(960, 320, "14 June 1800", 46, "#8a3a2a", "middle", True, 8)
    P.append(p)
    # panel 2 bank vault
    q = f'<rect x="0" y="0" width="1920" height="1080" fill="#2a1a14"/>' + glow(960, 540, 700, GOLD, None, .25)
    q += f'<circle cx="960" cy="470" r="300" fill="#6a5a4a" stroke="#3a2a20" stroke-width="22"/><circle cx="960" cy="470" r="220" fill="#8a7a62"/><circle cx="960" cy="470" r="60" fill="#d9a441"/>'
    q += "".join(f'<path d="M960,470 L{960 + 220 * math.cos(a * math.pi / 3):.0f},{470 + 220 * math.sin(a * math.pi / 3):.0f}" stroke="#d9a441" stroke-width="14"/>' for a in range(6))
    q += "".join(f'<g class="coin"><ellipse cx="{1320 + (i % 3) * 120}" cy="{930 - (i // 3) * 22}" rx="50" ry="14" fill="{GOLD}" stroke="#8a6a20" stroke-width="3"/></g>' for i in range(12))
    q += "".join(f'<g class="coin"><ellipse cx="{300 + (i % 3) * 120}" cy="{930 - (i // 3) * 22}" rx="50" ry="14" fill="{GOLD}" stroke="#8a6a20" stroke-width="3"/></g>' for i in range(9))
    q += text(960, 130, "BANK OF FRANCE", 84, GOLD, "middle", False, 14) + text(960, 200, "18 January 1800", 44, PARCH, "middle", True, 8)
    P.append(q)
    # panel 3 church doors + pope
    c = f'<rect width="1920" height="1080" fill="#2a1a30"/>' + glow(960, 500, 800, "#e8b868", None, .5)
    c += f'<path d="M560,1000 V360 A400,400 0 0 1 1360,360 V1000Z" fill="#4a3040"/>'
    c += f'<g id="dL"><path d="M600,1000 V380 A360,360 0 0 1 960,300 V1000Z" fill="#3a2430" stroke="#d9a441" stroke-width="6"/></g><g id="dR"><path d="M1320,1000 V380 A360,360 0 0 0 960,300 V1000Z" fill="#3a2430" stroke="#d9a441" stroke-width="6"/></g>'
    c += f'<g id="pope">{glow(960, 700, 260, "#fff0c0", None, .8)}<path d="M920,1000 l0,-200 q40,-50 80,0 l0,200z" fill="#e8e0d0"/><circle cx="960" cy="760" r="24" fill="#2b1a17"/><path d="M930,740 l30,-90 l30,90z" fill="{GOLD}"/></g>'
    c += text(960, 130, "THE CONCORDAT", 84, GOLD, "middle", False, 14) + text(960, 200, "1801", 44, PARCH, "middle", True, 8)
    P.append(c)
    # panel 4 ballots
    b = f'<rect width="1920" height="1080" fill="#e8d6ac"/>' + glow(960, 500, 800, "#fff0c0", None, .5)
    b += f'<rect x="680" y="620" width="560" height="360" fill="#6a3a24" stroke="#3a1d14" stroke-width="8"/><rect x="860" y="600" width="200" height="22" fill="#140d0a"/>'
    b += "".join(f'<g class="bal"><rect x="{880 + (i % 3) * 40}" y="{350}" width="60" height="80" fill="#f8f0d8" stroke="#8a6a3a" stroke-width="3"/></g>' for i in range(6))
    b += f'<g id="scr"><rect x="1300" y="280" width="420" height="300" rx="10" fill="#f8f0d8" stroke="#8a6a3a" stroke-width="5"/>{text(1510, 400, "CONSUL", 60, "#8a2a2a", "middle", False, 6)}{text(1510, 470, "FOR LIFE", 60, "#8a2a2a", "middle", False, 6)}{text(1510, 540, "1802", 48, "#5a3a2a", "middle", True, 6)}</g>'
    b += text(960, 130, "THE PLEBISCITE", 84, "#3a1d2a", "middle", False, 14) + text(960, 200, "Consul for life, 1802", 44, "#8a3a2a", "middle", True, 8)
    P.append(b)
    pan = "".join(f'<g transform="translate({i * W},0)">{p}</g>' for i, p in enumerate(P))
    fixed = f'<g id="fixd"><rect x="860" y="900" width="200" height="40" fill="#1a0f0c" opacity=".9"/><rect x="840" y="936" width="240" height="30" fill="#140d0a"/>{napoleon(960, 905, 1.35, "consul", glow_col=GOLD)}</g>'
    scene = f'<g id="pan">{pan}</g>{fixed}'
    a = ('gsap.set("#pan",{x:0});mv("#pan",5.4,.9,{x:-1920},"power2.inOut");mv("#pan",8.2,.9,{x:-3840},"power2.inOut");mv("#pan",12.0,.9,{x:-5760},"power2.inOut");'
         'from(".coin",6.5,1.8,{y:-260,opacity:0},"bounce.out");from("#dL",9.3,1.4,{scaleX:.05,transformOrigin:"600px 600px"});from("#dR",9.3,1.4,{scaleX:.05,transformOrigin:"1320px 600px"});'
         'from(".bal",12.9,1.4,{y:-200,opacity:0},"power1.in");from("#scr",14.4,.8,{scale:.2,opacity:0,transformOrigin:"1510px 430px"});')
    # patch coin stagger via individual tweens
    a += 'document.querySelectorAll(".coin").forEach(function(e,i){});'
    s1 = Shot(0, scene, anim=a, lt=("Marengo, 14 June 1800", "Bank of France, 18 January 1800", 3.0, 0.01), fade_in=.01)
    s1.lt = None
    html_extra = ""
    # labels at the bottom via second timeline helper
    lt = [lt_html(0, "Marengo", "14 June 1800")]
    return dict(shots=[s1], ticker=(1800, 1802), fade_in=.6, fade_out=1.0)


def scene9(d):
    PA, IN, GR, EM = "#e8dcc0", "#1a1410", "#8a8070", EMBER
    # 1 ledger on desk
    l = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#1a1410"/>' + glow(960, 520, 900, "#c8a468", None, .35)
    l += f'<path d="M280,230 L960,270 L960,900 L280,860Z" fill="{PA}"/><path d="M1640,230 L960,270 L960,900 L1640,860Z" fill="#d8ccb0"/><path d="M960,270 V900" stroke="#6a604a" stroke-width="5"/>'
    for i in range(9):
        l += f'<path d="M340,{330 + i * 62} L910,{346 + i * 62} M1010,{346 + i * 62} L1580,{330 + i * 62}" stroke="#9a8e72" stroke-width="2" opacity=".7"/>'
    l += text(1290, 520, "1802", 150, IN, "middle", False, 10, cls="yr9") + f'<rect id="cov9" x="1000" y="400" width="560" height="200" fill="#d8ccb0"/>'
    l += f'<path id="qu" d="M1640,160 L1420,470 l10,6 L1660,168Z" fill="#3a3028"/>'
    a = 'mv("#cov9",1.0,1.4,{x:560});mv("#qu",1.0,1.4,{x:-440,y:70},"sine.inOut");hide("#qu",2.5,.4);'
    s1 = Shot(0, l, cam=(1.0, 1.1, 0, 0, 0, 0, 1000, 500), anim=a, fade_in=.01)
    # 2 law + seal
    w = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#1a1410"/>' + glow(960, 540, 900, "#c8a468", None, .3)
    w += f'<rect x="480" y="100" width="960" height="900" fill="{PA}" stroke="#6a604a" stroke-width="4"/>' + text(960, 220, "LOI DU 30 FLORÉAL AN X", 52, IN, "middle", False, 4) + text(960, 280, "Law of 20 May 1802", 42, "#5a5040", "middle", True, 3)
    for i in range(10):
        w += f'<path d="M580,{340 + i * 52} H{1340 - (i % 3) * 60}" stroke="#7a705a" stroke-width="3" opacity=".7"/>'
    w += f'<g id="seal"><circle cx="1180" cy="860" r="68" fill="{EM}"/><circle cx="1180" cy="860" r="46" fill="none" stroke="#8a3a1a" stroke-width="5"/><path d="M1160,860 l14,14 l26,-34" stroke="#8a3a1a" stroke-width="6" fill="none"/></g>'
    w += f'<g id="hand"><path d="M1500,60 L1250,380" stroke="#3a3028" stroke-width="10"/><path d="M1250,380 q-50,40 -100,30 q-30,60 20,70 q80,10 130,-70z" fill="#2a2018"/></g>'
    w += f'<ellipse cx="1000" cy="990" rx="520" ry="30" fill="#000" opacity=".25"/>'
    a = 'mv("#hand",0.4,1.6,{x:-80,y:90},"sine.inOut");from("#seal",3.0,.3,{scale:2.4,opacity:0,transformOrigin:"1180px 860px"},"power3.in");shake("#shk1",3.3,4,4);'
    s2 = Shot(1.6, w, cam=(1.0, 1.12, 0, 0, 0, 0, 960, 500), lt=("Law of 20 May 1802", "Restoring slavery in the colonies", .6, 3.2), anim=a, fade_in=.8)
    # 3 Caribbean map
    C = lambda n: pt("carib", n)
    sd = C("SaintDomingue")
    m = parchment("p9", c1="#e8dcc0", c2="#cfc4a6") + map_layer("carib", land="#d4c8a8", sea_col="#c4bca0", stroke="#6a604a", border="#8a8070")
    m += f'<circle id="ring9" cx="{sd[0]}" cy="{sd[1]}" r="60" fill="none" stroke="{GR}" stroke-width="5"/>'
    m += "".join(f'<g class="sh9">{use("ship", 1750 - i * 40, 330 + i * 56, .24, "#3a3028")}</g>' for i in range(5))
    m += f'<circle id="gold9" cx="{sd[0]}" cy="{sd[1]}" r="90" fill="{GOLD}" opacity="0"/>'
    m += text(sd[0], sd[1] - 110, "Saint-Domingue", 46, IN, "middle", True, 2, cls="lab9a") + text(sd[0], sd[1] - 110, "Haiti, independent", 52, "#8a6a10", "middle", False, 2, cls="lab9b")
    m += text(960, 100, "1802 to 1803", 46, "#5a5040", "middle", True, 14)
    a = ('from(".sh9",0.1,3.0,{x:520,y:-100,opacity:0});mv(".sh9",3.2,3,{x:520,y:-100,opacity:0});show("#ring9",.2,.6);show(".lab9a",.3,.6);hide(".lab9a",6.0,.4);'
         'show(".lab9b",6.2,.8);mv("#gold9",6.0,1.2,{opacity:.55});')
    s3 = Shot(8.9, m, cam=(1.3, 1.0, 0, 0, 0, 0, sd[0] + 300, sd[1] - 100), lt=("Saint-Domingue, 1802 to 1803", "Haiti independent, 1 January 1804", 1.0, 4.0), anim=a, fade_in=.8)
    # 4 timeline
    t = f'<rect x="-300" y="-300" width="2520" height="1700" fill="{PA}"/>' + f'<path id="tl9" d="M200,560 H1720" stroke="{GOLD}" stroke-width="12" stroke-linecap="round" fill="none"/>'
    t += text(200, 480, "1802", 70, IN, "middle") + text(1720, 480, "1848", 70, IN, "middle", cls="e48")
    t += f'<g class="e48"><circle cx="1720" cy="560" r="20" fill="{EM}"/></g>' + text(1720, 660, "Slavery ends in the remaining French colonies", 36, "#5a5040", "end", True, 0, cls="e48")
    t += f'<circle cx="200" cy="560" r="20" fill="{IN}"/>' + text(960, 330, "1802", 190, "#3a3028", "middle", False, 6, cls="ctr")
    a = ('draw("#tl9",0.4,3.2);show(".e48",3.4,.6);(function(){var o={y:1802},e=Q(".ctr");tl.to(o,{y:1848,duration:3.2,ease:"none",onUpdate:function(){e.textContent=Math.round(o.y);}},0.4);})();')
    s4 = Shot(13.4, t, cam=(1.0, 1.0, 0, 0, 0, 0), lt=("46 years", "1802 to 1848", .8, 3.0), anim=a, fade_in=.8)
    s4.lt = None
    # 5 padlock + ministry
    k = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#1a1410"/>' + glow(960, 540, 900, "#a08868", None, .3)
    k += f'<rect x="300" y="200" width="520" height="760" fill="#4a3c30" stroke="#2a2018" stroke-width="10"/><rect x="340" y="240" width="440" height="680" fill="#3a2e24"/>' + f'<rect x="500" y="540" width="120" height="100" rx="10" fill="{GR}"/><path d="M520,540 v-40 a40,40 0 0 1 80,0 v40" fill="none" stroke="{GR}" stroke-width="14"/>'
    k += text(560, 170, "Political clubs banned", 46, PA, "middle", True) + text(1250, 170, "Critics watched", 46, PA, "middle", True)
    k += f'<rect x="980" y="200" width="560" height="500" fill="#3a2e24"/>' + window_lit(1180, 300, 160, 220, "#c8a468") + f'<path d="M1240,520 q8,-70 40,0z" fill="#0a0806"/>'
    k += f'<rect x="900" y="700" width="760" height="260" fill="#2a2018"/>' + row("person", 960, 940, 14, 52, 1.0, "#0a0806", 4, 9)
    a = 'show(".nothing",0,.1);from("#shk4",0,.6,{opacity:0});'
    s5 = Shot(17.1, k, cam=(1.0, 1.1, 0, 0, 0, 0, 960, 540), anim='', fade_in=.8)
    # 6 newspaper wall
    nw = f'<rect x="-300" y="-300" width="2520" height="1700" fill="{PA}"/>'
    grid = ""
    cnt = 0
    for j in range(7):
        for i in range(10):
            cnt += 1
            keep = cnt in (13, 28, 44, 59)
            x, y = 230 + i * 160, 150 + j * 120
            grid += f'<g class="np {"keep" if keep else "gone"}"><rect x="{x}" y="{y}" width="110" height="90" fill="#fffaf0" stroke="#6a604a" stroke-width="2"/>' + "".join(f'<path d="M{x + 12},{y + 20 + q * 16} h86" stroke="#8a8070" stroke-width="3"/>' for q in range(4)) + f'<rect x="{x + 12}" y="{y + 10}" width="50" height="8" fill="#3a3028"/></g>'
    nw += grid
    nw += "".join(f'<g class="stm"><rect x="{230 + i * 0}" y="0" width="0" height="0"/></g>' for i in range(0))
    nw += text(960, 1010, "Paris newspapers: more than 70 (1799), 4 (1811), all government controlled", 40, "#3a3028", "middle", True, 0)
    # stamps appear in batches: gone papers get a red cross then fade
    a = ('(function(){var g=document.querySelectorAll(".np.gone");for(var i=0;i<g.length;i++){var at=0.8+Math.floor(i/17)*1.3+((i%17)*0.04);tl.to(g[i],{opacity:.0,y:20,duration:.35,ease:"power2.in"},at+.15);'
         'tl.to(g[i].querySelector("rect"),{fill:"#d9743a",duration:.12},at);}})();'
         'tl.to(".np.keep rect:first-child",{stroke:"#d9743a",strokeWidth:6,duration:.5},4.4);')
    s6 = Shot(20.7, nw, cam=(1.0, 1.0, 0, 0, 0, 0), anim=a, lt=("Press control", "70 to 4 titles, 1799 to 1811", .6, 3.0), fade_in=.8)
    s6.lt = None
    return dict(shots=[s1, s2, s3, s4, s5, s6], ticker=(1802, 1811, 1769, 1802, 1811), fade_in=.6, fade_out=1.4)


def scene10(d):
    # civil code book
    b = sky("b10", [(0, "#1a0f0c"), (1, "#3a1d1a")]) + glow(960, 560, 800, EMBER, None, .45)
    b += f'<path d="M260,760 L960,820 L1660,760 L1660,260 L960,320 L260,260Z" fill="#2a1a12"/>'
    b += f'<path d="M300,720 L960,780 V300 L300,250Z" fill="#e8d6a8"/><path d="M1620,720 L960,780 V300 L1620,250Z" fill="#dcc794"/><path d="M960,300 V780" stroke="#8a6a3a" stroke-width="5"/>'
    b += text(630, 440, "CODE", 88, "#3a1d2a", "middle", False, 12) + text(630, 540, "CIVIL", 88, "#3a1d2a", "middle", False, 12)
    b += "".join(f'<path d="M1060,{360 + i * 46} H1560" stroke="#9a7a48" stroke-width="3"/>' for i in range(8))
    b += text(1310, 330, "Liberté · Égalité", 46, GOLD, "middle", True, 3, cls="gl10")
    b += f'<g id="pg10"><path d="M960,300 L1620,250 V720 L960,780Z" fill="#efe0b4" stroke="#a88a58" stroke-width="2"/>' + "".join(f'<path d="M1020,{380 + i * 44} H1560" stroke="#b8985a" stroke-width="3"/>' for i in range(7)) + '</g>'
    b += f'<g><rect x="1740" y="560" width="60" height="260" fill="#e8d6a8"/><path d="M1770,560 q-26,-60 0,-100 q26,40 0,100z" fill="{EMBER}" class="fl10"/>{glow(1770, 500, 200, "#ffd27a", None, .7)}</g>'
    a = 'tl.fromTo("#pg10",{scaleX:1,transformOrigin:"960px 540px"},{scaleX:-1,duration:1.4,ease:"power1.inOut"},2.0);tl.fromTo("#pg10",{scaleX:1,transformOrigin:"960px 540px"},{scaleX:-1,duration:1.4,ease:"power1.inOut"},5.0);tl.to(".fl10",{scaleY:1.2,duration:.4,yoyo:true,repeat:20,transformOrigin:"1770px 560px"},0);'
    s1 = Shot(0, b, cam=(1.0, 1.25, 0, 0, 0, 0, 960, 520), lt=("The Civil Code", "21 March 1804", 1.4, 3.6), anim=a, fade_in=.01)
    # crown glint echo
    g = sky("g10", [(0, "#0a0606"), (1, "#2a1410")]) + glow(960, 520, 700, GOLD, None, .6)
    g += f'<path d="M820,560 q20,-70 40,-10 q20,-70 50,-10 q20,-70 50,-10 q20,-70 50,-10 q20,-70 50,-10 v50 h-240z" fill="{GOLD}"/><ellipse cx="960" cy="588" rx="130" ry="16" fill="#b8862a"/>'
    g += f'<g id="gl10">{glow(960, 520, 300, "#fff0c0", "#fff6d8", 1)}</g>'
    s2 = Shot(9.9, g, cam=(1.0, 1.3, 0, 0, 0, 0, 960, 520), lt=("Coronation", "2 December 1804", 1.0, 2.0), anim='flash("#gl10",0.3,1.4);', fade_in=.7)
    # frosty morning
    f_ = sky("f10", [(0, "#8aa0c0"), (.5, "#c8d4e0"), (.8, "#f0e4d0"), (1, "#f8e8c0")])
    f_ += f'<g id="sun10">{glow(1300, 600, 420, "#fff0c0", "#fff6d8", .95)}</g>'
    f_ += ridge(560, 60, "#9aa6bc", 71, rough=.6) + ridge(660, 90, "#7a88a2", 72, rough=.5) + ground(760, "#566480")
    f_ += f'<path d="M1100,760 Q1300,540 1500,560 Q1700,540 1900,760Z" fill="#6a7896"/>' + text(1500, 520, "Pratzen Heights", 36, "#3a4660", "middle", True, 4, cls="pz")
    f_ += f'<g id="fog">' + "".join(f'<ellipse cx="{200 + i * 260}" cy="{720 + (i % 3) * 40}" rx="360" ry="70" fill="#f0f0f4" opacity=".7"/>' for i in range(9)) + '</g>'
    a = 'mv("#sun10",0,9,{y:-170,x:-120});mv("#fog",0,9,{y:70,x:-140,opacity:.2});'
    s3 = Shot(12.2, f_, cam=(1.0, 1.1, 0, 0, 0, 0, 960, 600), lt=("Austerlitz", "2 December 1805", 1.0, 3.2), anim=a, fade_in=.9)
    # forces graphic + wedge
    w = f'<rect x="-300" y="-300" width="2520" height="1700" fill="#2a3452"/>' + glow(960, 500, 900, "#c8b080", None, .3)
    w += f'<g id="lA">{block("sol", 1000, 560, 14, 3, 60, 70, 1.4, "#d8d0b8")}</g><g id="lB">{block("sol", 120, 560, 14, 3, 60, 70, 1.4, "#c8c0a0")}</g>'
    w += f'<g id="wd">{block("sol", 820, 800, 5, 6, 56, -66, 1.5, BLUE)}</g>'
    w += text(520, 250, "about 90,000", 80, "#d8d0b8", "middle", False, 4, cls="n90") + text(1400, 250, "Russians and Austrians", 40, "#d8d0b8", "middle", True, 0, cls="n90")
    w += text(960, 140, "about 70,000 French  against  about 90,000 Allies", 54, PARCH, "middle", True, 2)
    w += napoleon(300, 980, 1.2, "emperor") + f'<path d="M330,850 l60,-40" stroke="#c8b070" stroke-width="6"/>'
    a = 'mv("#wd",.6,4,{y:-340},"power1.inOut");mv("#lA",3.6,2.6,{x:150},"power1.in");mv("#lB",3.6,2.6,{x:-150},"power1.in");'
    s4 = Shot(15.1, w, cam=(1.0, 1.1, 0, 0, 0, 0, 960, 560), anim=a, fade_in=.9)
    # final sunburst
    sb = sky("sb", [(0, "#f3c890"), (1, "#fff0c0")]) + "".join(f'<path d="M960,540 L{960 + 1800 * math.cos(i * math.pi / 12):.0f},{540 + 1800 * math.sin(i * math.pi / 12):.0f} L{960 + 1800 * math.cos((i + .5) * math.pi / 12):.0f},{540 + 1800 * math.sin((i + .5) * math.pi / 12):.0f}Z" fill="#fff6d8" opacity=".5"/>' for i in range(0, 24, 1))
    sb += glow(960, 540, 600, "#fff", "#fff", 1) + text(960, 950, "His greatest victory", 70, "#8a5a2a", "middle", True, 6)
    s5 = Shot(23.4, sb, cam=(1.0, 1.4, 0, 0, 0, 0, 960, 540), anim='mv("#shk4",0,3.5,{rotation:4,svgOrigin:"960 540"});', fade_in=1.0)
    return dict(shots=[s1, s2, s3, s4, s5], ticker=(1804, 1805), fade_in=.6, fade_out=.9)


SCENES = {6: scene6, 7: scene7, 8: scene8, 9: scene9, 10: scene10}
