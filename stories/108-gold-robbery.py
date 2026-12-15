"""Scenes for 108-gold-robbery (the Great Gold Robbery, London to Folkestone boat train, May 1855).
Animated: the thieves (walk, press wax, swap gold for lead), French officials, the detective and the woman."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
CHIEF = dict(coat="#2a2c38", pants="#1c1c24", hair="#3a2a1e", hat=True, shirt="#f4f4f6", mustache="#3a2a1e")
THIEF = dict(coat="#6a4a30", pants="#2a2a34", hair="#17181d", hat=True, beard="#2a1c14")
CLERK = dict(coat="#2f4a5a", pants="#22252d", hair="#a86a2e", shirt="#f4f4f6")
FRENCH = dict(coat="#2c4a8a", pants="#8a2f2f", hair="#17181d", hat=True, mustache="#17181d")
DET = dict(coat="#8a7a58", pants="#2a2a34", hair="#3a2a1e", hat=True, shirt="#f4f4f6")
WOMAN = dict(coat="#7a2a4a", pants="#7a2a4a", hair="#8a3f22", longhair=True, skirt="#7a2a4a")


def lampost(x, y):
    return (f'<g {OUT}><rect x="{x - 10}" y="{y - 700}" width="20" height="700" fill="#1c1c26"/><path d="M{x - 45},{y - 790} h90 l-20,90 h-50Z" fill="#ffe9a0"/></g>'
            + glow(x, y - 750, 340, "#ffe9a0", .5))


def goldbar(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-60,0 L-42,-42 H42 L60,0Z" fill="#e8b830"/>'
            '<path d="M-30,-30 H30" stroke="#fff0a8" stroke-width="7" fill="none"/></g>')


def shot(x, y, n=60, seed=4, w=220, h=60):
    r = random.Random(seed)
    return "".join(f'<circle cx="{x + r.uniform(-w / 2, w / 2):.0f}" cy="{y - r.uniform(0, h) * (1 - abs(r.uniform(-.5, .5))):.0f}" r="13" fill="#7a808e" stroke="#0d0f15" stroke-width="3"/>' for _ in range(n))


def chest(x, y, s=1.0, body="#4a4e5a"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-150" y="-130" width="300" height="130" fill="{body}"/>'
            '<path d="M-150,-70 H150 M-70,-130 V0 M70,-130 V0" stroke-width="5" fill="none"/>'
            '<circle cx="-40" cy="-92" r="16" fill="#c9a24a"/><circle cx="40" cy="-92" r="16" fill="#c9a24a"/></g>')


def _station(ts, t):
    o = steam_engine(420 + ts * 60, 1800, 1.35, t, speed=min(1.0, ts / 2), flag=False)
    o += human(1080 - 80 * min(ts, 5), 2230, 1.6, t, "walk" if ts < 5 else "stand", flip=True, look=(1, 0), **THIEF)
    o += human(1320 - 80 * min(ts, 5), 2260, 1.55, t + 1.3, "walk" if ts < 5 else "stand", flip=True, look=(-1, 0), **CHIEF)
    return o


SCENES["station"] = dict(bg=sky("#101630", "#6a5a70") + moon(1100, 340, 70) + clouds(8, "#181830", 6, 600, .8)
                            + f'<g {OUT}><path d="M-20,780 Q675,520 1370,780 V860 Q675,600 -20,860Z" fill="#3a3038"/></g>'
                            + "".join(f'<rect x="{x}" y="800" width="30" height="1000" fill="#2a2430" {OUT}/>' for x in (60, 660, 1260))
                            + ground(1800, "#4a443c") + '<path d="M-20,1815 H1370" stroke="#8a8f9a" stroke-width="16"/>',
                         mid='<rect x="-20" y="1960" width="1390" height="460" fill="#6a5a50" stroke="#0d0f15" stroke-width="6"/>',
                         glow="", fg=lampost(150, 2350), actor=dict(box=(0, 800, 1350, 2300), fn=_station), focus=[.5, .62])


def van_wall(seed=3, night=True):
    o = '<rect width="1350" height="2400" fill="#3a2a22"/>'
    o += "".join(f'<path d="M{x},0 V1900" stroke="#241a14" stroke-width="14" fill="none"/>' for x in range(0, 1400, 150))
    o += f'<g {OUT}><rect x="470" y="430" width="410" height="330" rx="30" fill="#141c34"/></g>' + moon(780, 520, 40)
    o += f'<g {OUT}><rect x="-10" y="1900" width="1370" height="520" fill="#5a4430"/></g>'
    return o + "".join(f'<path d="M-10,{y} H1360" stroke="#3a2a1c" stroke-width="10" fill="none"/>' for y in range(2000, 2400, 120))


def _window_blur(t):
    o = ""
    for i in range(6):
        u = (t * 1.4 + i / 6) % 1.0
        o += f'<path d="M{820 - u * 300:.0f},{470 + i * 46} h50" stroke="#d8e4f0" stroke-width="8" fill="none" opacity=".7"/>'
    return o


def _safes(ts, t):
    jog = sn(t * 12) * 4
    o = _window_blur(t)
    o += chest(400, 2030 + jog, 1.6) + chest(950, 2030 - jog, 1.6)
    u = ease(ts / 1.5)
    o += "".join(goldbar(330 + i * 140 + (i % 2) * 20, 1822 + jog, 1.1) for i in range(2) if u > .5)
    o += "".join(goldbar(880 + i * 140, 1822 - jog, 1.1) for i in range(2) if u > .7)
    sw = sn(t * 3) * 14
    o += (f'<g transform="rotate({sw:.1f},675,200)" {OUT}><path d="M675,200 V880" stroke-width="10"/><rect x="630" y="880" width="90" height="130" rx="14" fill="#f3c555"/></g>')
    o += glow(675 - sw * 8, 940, 500, "#ffd27a", .4)
    if (t % 1.4) < .7:
        o += '<g fill="#fff6c0"><path d="M330,1700 l10,34 34,10 -34,10 -10,34 -10,-34 -34,-10 34,-10Z"/></g>'
    return o


SCENES["safes"] = dict(bg=van_wall(), mid="", glow="", fg="", actor=dict(box=(0, 150, 1350, 2150), fn=_safes), focus=[.5, .66], fog=False)


def _bigkey(x, y, s, rot=0.0, col="#c9a24a"):
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s})" {OUT}><circle cx="-150" cy="0" r="80" fill="{col}"/><circle cx="-150" cy="0" r="34" fill="#2a1c14"/>'
            f'<path d="M-76,-24 H170 V24 H140 V80 H100 V44 H80 V100 H36 V24 H-76Z" fill="{col}"/></g>')


def _wax(ts, t):
    press = ease((ts - .5) / .9)
    lift = ease((ts - 2.3) / .9)
    dy = 110 * press - 130 * lift
    kx, ky = 870, 1660 + dy
    o = f'<g {OUT}><rect x="560" y="1790" width="620" height="120" rx="30" fill="#3a2a1e"/><rect x="600" y="1775" width="540" height="70" rx="20" fill="#5a8a5a"/></g>'
    if lift > .1:
        o += '<g transform="translate(880,1810) scale(.8,.3)" fill="#2c4a30"><circle cx="-150" r="80"/><path d="M-76,-24 H170 V24 H140 V80 H100 V44 H80 V100 H36 V24 H-76Z"/></g>'
    o += human(270, 2400 + dy, 2.4, t, "reach", look=(1, .7), expr="grin", **CLERK)
    o += _bigkey(kx + 30, ky + 10, .95, sn(t * 3) * 2)
    o += f'<circle cx="{kx - 140}" cy="{ky:.0f}" r="42" fill="#e2c29a" {OUT}/>'
    o += f'<g {OUT}><rect x="-10" y="1900" width="1370" height="510" fill="#6a4a30"/><path d="M-10,2060 H1360 M-10,2230 H1360" stroke="#3a2a1c" stroke-width="10" fill="none"/></g>'
    fl = sn(t * 11) * 8
    o += (f'<g {OUT}><rect x="1190" y="1620" width="70" height="280" fill="#e8e0c8"/><path d="M1225,1620 q-40,-60 {fl:.0f},-120 q40,60 {-fl:.0f},120Z" fill="#f3a53a"/></g>')
    return o + glow(1225, 1550, 460, "#ffc86a", .4)


SCENES["wax"] = dict(bg='<rect width="1350" height="2400" fill="#2a1c22"/>' + glow(1100, 1200, 900, "#a86a2a", .35), mid="", glow="", fg="",
                     actor=dict(box=(0, 900, 1350, 2400), fn=_wax), focus=[.55, .7], fog=False)


def _swap(ts, t):
    jog = sn(t * 12) * 3
    phase = "gold" if ts < 3.0 else "lead"
    o = _window_blur(t)
    o += f'<g transform="translate(0,{jog:.1f})" {OUT}><path d="M545,1940 L1055,1940 L1030,1780 L570,1780Z" fill="#5a5e6c"/></g>'
    o += chest(800, 2160 + jog, 1.7)
    o += human(330, 2260, 2.0, t, "reach" if (t % 1.6) < .9 else "wash", look=(1, .6), expr="grin", **THIEF)
    if phase == "gold":
        u = ease((t % 1.6) / 1.2)
        o += goldbar(800 - 330 * u, 1900 - sn(u * math.pi) * 240, 1.1)
        o += "".join(goldbar(740 + i * 120, 1935 + jog, .95) for i in range(2))
    else:
        v = ease((ts - 3.0) / 1.5)
        for i in range(14):
            u = (t * 1.6 + i / 14) % 1.0
            o += f'<circle cx="{780 + sn(i * 2.1) * 80 * u:.0f}" cy="{1620 + 300 * u:.0f}" r="14" fill="#8a90a0" stroke="#0d0f15" stroke-width="3"/>'
        o += shot(800, 1945 + jog, int(20 + 90 * v), 8, 380, 40 + 60 * v)
        o += f'<g {OUT}><path d="M760,1580 l-90,-160 180,-40 40,170Z" fill="#8a7a58"/></g>'
    o += "".join(goldbar(x, y, 1.0) for x, y in ((150, 2300), (250, 2330), (205, 2262)))
    o += human(1180, 2230, 1.55, t + .7, "stand", flip=True, look=(-sn(t * 1.5), 0), **CHIEF)
    return o


SCENES["swap"] = dict(bg=van_wall(), mid="", glow=glow(675, 1700, 700, "#ffc86a", .2), fg="",
                      actor=dict(box=(0, 400, 1350, 2400), fn=_swap), focus=[.45, .68], fog=False)


def _paris_bg():
    o = sky("#8ab0d0", "#f0d8b0") + glow(250, 560, 600, "#fff0b0", .7)
    for x, h in ((-30, 700), (230, 560), (940, 640), (1180, 760)):
        o += f'<g {OUT}><rect x="{x}" y="{1700 - h}" width="230" height="{h}" fill="#d8c8a8"/><path d="M{x},{1700 - h} l30,-90 h170 l30,90Z" fill="#5a6a7a"/></g>'
        o += "".join(f'<rect x="{x + 40 + i * 100}" y="{1700 - h + 60 + j * 130}" width="50" height="80" fill="#6a7a8a" {OUT}/>' for i in range(2) for j in range(3))
    o += f'<g stroke="#4a4a56" stroke-width="14" fill="none"><path d="M560,1700 Q660,1350 675,850 Q690,1350 790,1700 M600,1500 H750 M635,1250 H715"/></g>'
    return o + ground(1700, "#9a8a78")


def _paris(ts, t):
    opened = ease((ts - .5) / .8)
    o = human(280, 2150, 1.75, t, "scared" if ts > 1.6 else "stand", look=(1, .6), expr="shocked" if ts > 1.4 else "calm", **FRENCH)
    o += human(1090, 2150, 1.7, t + 1, "point" if ts > 1.8 else "stand", flip=True, look=(1, .6), expr="shocked" if ts > 1.6 else "calm",
               coat="#4a4a5a", pants="#2a2a34", hair="#8a8a90", shirt="#f4f4f6", beard="#a8a8b0")
    o += chest(690, 2120, 1.7, "#7a5a3a")
    o += f'<g {OUT}><path d="M435,1900 L945,1900 L920,{1900 - 170 * opened:.0f} L460,{1900 - 170 * opened:.0f}Z" fill="#8a6a46"/></g>'
    if opened > .6:
        o += shot(690, 1910, 110, 9, 430, 90)
        for i in range(8):
            u = (t * .9 + i / 8) % 1.0
            sx = 690 + (-1) ** i * (250 + 90 * u)
            o += f'<circle cx="{sx:.0f}" cy="{1920 + 360 * u * u:.0f}" r="15" fill="#7a808e" {OUT}/>'
    if ts > 1.6:
        o += f'<text x="690" y="{760 + sn(t * 4) * 12:.0f}" font-size="280" font-weight="bold" fill="#8a1c1c" stroke="#0d0f15" stroke-width="8" text-anchor="middle" font-family="DejaVu Sans">?!</text>'
    return o


SCENES["paris"] = dict(bg=_paris_bg(), mid="", glow="", fg="", actor=dict(box=(0, 500, 1350, 2400), fn=_paris), focus=[.5, .68], fog=False)


def _police(ts, t):
    walkin = ts > 3.2
    o = human(400, 2180, 1.9, t, "stand", look=(sn(t * 1.3) if not walkin else 1, .2), expr="calm" if not walkin else "shocked", hold="lantern", **DET)
    if not walkin:
        for i in range(3):
            o += f'<text x="{300 + i * 130}" y="{1150 - (i % 2) * 90 + sn(t * 3 + i) * 16:.0f}" font-size="150" font-weight="bold" fill="#e8ecf8" stroke="#0d0f15" stroke-width="6" font-family="DejaVu Sans">?</text>'
    else:
        u = ease((ts - 3.2) / 2.0)
        x = 1500 - 560 * u
        o += human(x, 2200, 1.8, t, "walk" if u < 1 else "point", flip=True, look=(1, 0), expr="calm", **WOMAN)
    return o


def _london():
    o = sky("#0c1224", "#4a5266") + moon(1060, 340, 60)
    r = random.Random(12); x = -40
    while x < 1350:
        w, h = r.randint(170, 260), r.randint(400, 800)
        o += f'<g {OUT}><rect x="{x}" y="{1750 - h}" width="{w}" height="{h}" fill="#2a2a3a"/><rect x="{x + 30}" y="{1750 - h - 80}" width="44" height="80" fill="#2a2a3a"/></g>'
        o += "".join(f'<rect x="{wx}" y="{wy}" width="40" height="60" fill="#f3c555" opacity=".7"/>' for wx in range(x + 40, x + w - 50, 90) for wy in range(1750 - h + 60, 1650, 140) if r.random() < .25)
        x += w
    return o + ground(1750, "#3a3a46")


SCENES["police"] = dict(bg=_london(), mid=fog(1400, 600, op=.5), glow="", fg=lampost(1260, 2380),
                        actor=dict(box=(0, 900, 1350, 2350), fn=_police), focus=[.45, .66])


def _cell(ts, t):
    o = human(430, 2150, 1.9, t, "stand", look=(1, .5), expr="sad", coat="#6a4a30", pants="#2a2a34", hair="#17181d", beard="#2a1c14")
    o += human(900, 2150, 1.85, t + 1.1, "stand", flip=True, look=(1 if ts > 1.5 else -1, .2), expr="scared" if ts > 1.5 else "calm", coat="#4a4a5a", pants="#2a2a34", hair="#8a3f22", mustache="#8a3f22")
    return o


SCENES["cell"] = dict(bg='<rect width="1350" height="2400" fill="#3a3a48"/>' + "".join(f'<rect x="{(j % 2) * 110 + i * 220 - 110}" y="{300 + j * 110}" width="214" height="104" fill="none" stroke="#22222e" stroke-width="8"/>' for i in range(8) for j in range(16))
                          + f'<g {OUT}><rect x="550" y="520" width="260" height="220" fill="#1a2448"/></g>' + moon(720, 600, 40) + '<path d="M615,520 V740 M680,520 V740 M745,520 V740" stroke="#0d0f15" stroke-width="16"/>'
                          + f'<g {OUT}><rect x="-10" y="2100" width="1370" height="320" fill="#4a4038"/></g>',
                      mid="", glow=glow(675, 1500, 700, "#ffd27a", .2),
                      fg="".join(f'<rect x="{x}" y="0" width="34" height="2400" fill="#17181f" {OUT}/>' for x in (60, 250, 650, 1080, 1260)) + '<rect x="-10" y="760" width="1370" height="36" fill="#17181f"/>',
                      actor=dict(box=(0, 1000, 1350, 2250), fn=_cell), focus=[.5, .62], fog=False)
