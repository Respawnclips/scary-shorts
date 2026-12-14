"""Scenes for 105-judge-crater (the disappearance of Judge Joseph Force Crater, New York, 6 August 1930).
Animated: the judge (walks, sorts files, dines, waves), his clerk and companions, the taxi, the detectives."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
JUDGE = dict(coat="#4a4a5a", pants="#33333f", hair="#3a2a1e", hat=True, shirt="#f4f4f6")
CLERK = dict(coat="#6a5a3a", pants="#2a2a34", hair="#17181d", shirt="#f4f4f6")
SHOWGIRL = dict(coat="#a8304a", pants="#a8304a", hair="#8a3f22", longhair=True, skirt="#a8304a")
LAWYER = dict(coat="#2f4a5a", pants="#22252d", hair="#17181d", shirt="#f4f4f6", mustache="#17181d")
DET = dict(coat="#8a7a58", pants="#2a2a34", hair="#3a2a1e", hat=True)


def skyline(y, seed=5, col="#1a2140", lit="#f3c555"):
    r = random.Random(seed); o = ""; x = -30
    while x < 1350:
        w, h = r.randint(130, 230), r.randint(500, 1150)
        o += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{col}" {OUT}/>'
        for wx in range(x + 24, x + w - 40, 52):
            for wy in range(y - h + 40, y - 60, 80):
                if r.random() < .3:
                    o += f'<rect x="{wx}" y="{wy}" width="24" height="38" fill="{lit}" opacity=".85"/>'
        x += w
    return o


def lamp(x, y):
    return (f'<g {OUT}><rect x="{x - 12}" y="{y - 800}" width="24" height="800" fill="#1c1c26"/><circle cx="{x}" cy="{y - 830}" r="48" fill="#fff1b0"/></g>'
            + glow(x, y - 830, 320, "#ffe9a0", .55))


def street(seed, extra=""):
    return (sky("#101634", "#5a5478") + moon(1080, 330, 60) + skyline(1750, seed) + extra
            + f'<g {OUT}><rect x="-10" y="1750" width="1370" height="330" fill="#6a6a78"/><rect x="-10" y="2080" width="1370" height="330" fill="#2a2c38"/></g>'
            + '<path d="M0,2250 h180 M320,2250 h180 M640,2250 h180 M960,2250 h180" stroke="#d8d8c0" stroke-width="16"/>')


def _city(ts, t):
    o = human(150 + 115 * ts, 2060, 1.7, t, "walk", look=(1, 0), **JUDGE)
    o += human(1150 - 40 * ts, 1960, .9, t + 2, "walk", flip=True, coat="#2a2a36", pants="#1c1c26", hat=True)
    return o


SCENES["city"] = dict(bg=street(105) + lamp(1180, 2050) + lamp(120, 2050), mid="", fg="", glow="",
                      actor=dict(box=(0, 1100, 1350, 2400), fn=_city), focus=[.45, .72])


def _portrait(ts, t):
    o = human(675, 2830 + sn(t) * 4, 3.3, t, "stand", look=(sn(t * .7), 0), **JUDGE)
    return o


SCENES["portrait"] = dict(bg=sky("#1a1c30", "#4a3a44") + f'<g {OUT}><rect x="220" y="420" width="910" height="1700" fill="#5a3a2c"/><rect x="290" y="500" width="770" height="1540" fill="#3a2a34"/></g>'
                          + glow(675, 1500, 700, "#ffcf7a", .35), mid="", fg="", glow="",
                          actor=dict(box=(150, 1200, 1200, 2400), fn=_portrait), focus=[.5, .7], fog=False)


def _desk(x, y, w):
    return f'<g {OUT}><rect x="{x}" y="{y}" width="{w}" height="70" fill="#8a5a36"/><rect x="{x + 40}" y="{y + 70}" width="{w - 80}" height="420" fill="#5a3a22"/></g>'


def _paper(x, y, rot):
    return f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f})" {OUT}><rect x="-55" y="-72" width="110" height="144" fill="#ece4cc"/><path d="M-34,-40 h68 M-34,-14 h68 M-34,12 h50 M-34,38 h68" stroke-width="6" fill="none" stroke="#6a6458"/></g>'


def _office(ts, t):
    o = human(420, 2190, 2.0, t, "wash", look=(1, .8), coat="#4a4a5a", pants="#33333f", hair="#3a2a1e", shirt="#f4f4f6")
    o += human(1110, 2290, 1.6, t, "carry" if ts > 2.2 else "stand", flip=True, hold="case" if ts > 2.2 else None, look=(1, .3), **CLERK)
    o += _desk(120, 1960, 760)
    for i in range(5):
        u = (t * .55 + i * .2) % 1.0
        o += _paper(460 + u * 340 * (1 if i % 2 else -.6), 1920 - sn(u * math.pi) * 260 + u * 420 * (u > .7), sn(t * 3 + i) * 30 + u * 140)
    o += f'<g {OUT}><rect x="160" y="1890" width="170" height="70" fill="#d8ccaa"/><rect x="170" y="1840" width="150" height="50" fill="#ece4cc"/>'
    o += '<rect x="640" y="1820" width="190" height="140" rx="12" fill="#3a2a1e"/><path d="M700,1820 v-30 h70 v30" fill="none"/></g>'
    return o


SCENES["office"] = dict(bg=(f'<rect width="1350" height="2400" fill="#3a3448"/><g {OUT}><rect x="120" y="360" width="460" height="640" fill="#e8a868"/><path d="M350,360 v640 M120,680 h460" fill="none" stroke-width="14"/>'
                            f'<rect x="780" y="420" width="450" height="900" fill="#5a3a22"/></g>'
                            + ''.join(f'<rect x="{800 + i * 46}" y="{440 + j * 220}" width="36" height="190" fill="{("#7c2f2b", "#2f5a4a", "#8a6a2e", "#34406a")[(i + j) % 4]}" {OUT}/>' for i in range(9) for j in range(4))
                            + f'<rect x="0" y="2150" width="1350" height="260" fill="#4a3428" {OUT}/>'),
                        mid="", fg="", glow="", actor=dict(box=(0, 900, 1350, 2400), fn=_office), focus=[.45, .72], fog=False)


def _dinner(ts, t):
    o = human(260, 2180, 1.9, t, "stand", look=(1, 0), expr="grin", **SHOWGIRL)
    o += human(1090, 2180, 1.9, t + 1, "stand", flip=True, look=(1, 0), expr="calm", **LAWYER)
    o += human(670, 2060, 1.85, t + 2, "wave" if 1.2 < ts % 4 < 2.6 else "stand", look=(sn(t * .8), 0), expr="grin", **{**JUDGE, "hat": False})
    o += f'<g {OUT}><path d="M150,1880 H1200 L1260,1960 H90Z" fill="#f4f1e6"/><path d="M90,1960 H1260 V2420 H90Z" fill="#e0dccc"/>'
    for x in (330, 675, 1010):
        o += f'<ellipse cx="{x}" cy="1912" rx="100" ry="26" fill="#d8dce4"/><ellipse cx="{x}" cy="1904" rx="50" ry="16" fill="#9a4a2a"/><path d="M{x + 140},1910 v-60 M{x + 112},1850 q28,50 56,0Z" fill="#c8e0f0"/>'
    fl = sn(t * 12) * 7
    o += f'<rect x="494" y="1770" width="28" height="130" fill="#e8dcc0"/><path d="M508,1766 Q486,{1736 + fl * .4:.0f} 508,{1696 - fl:.0f} Q530,{1736 + fl * .4:.0f} 508,1766Z" fill="#f6b33a"/></g>'
    return f'<g transform="translate(0,150)">{o}</g>'


SCENES["dinner"] = dict(bg=(f'<rect width="1350" height="2400" fill="#5a2a30"/>'
                            + ''.join(f'<rect x="{x}" y="0" width="70" height="1700" fill="#4a2028"/>' for x in range(30, 1350, 190))
                            + f'<g {OUT}><rect x="430" y="520" width="490" height="300" fill="#d8b43a"/></g><text x="675" y="712" font-size="120" font-weight="bold" text-anchor="middle" fill="#3a1e18">CHOPS</text>'
                            + glow(250, 900, 340, "#ffc870", .6) + glow(1100, 900, 340, "#ffc870", .6)
                            + f'<g {OUT}><circle cx="250" cy="900" r="44" fill="#fff1b0"/><circle cx="1100" cy="900" r="44" fill="#fff1b0"/></g>'),
                        mid="", fg="", glow="", actor=dict(box=(0, 1000, 1350, 2400), fn=_dinner), focus=[.5, .68], fog=False)


def _bye(ts, t):
    o = human(560, 2150, 1.85, t, "wave", look=(1, 0), expr="grin", **JUDGE)
    o += human(1010, 2110, 1.55, t + .6, "wave", flip=True, look=(1, 0), **SHOWGIRL)
    o += human(1190, 2130, 1.6, t + 1.4, "stand", flip=True, look=(1, 0), **LAWYER)
    return o


def clockface(x, y, r):
    o = f'<g {OUT}><circle cx="{x}" cy="{y}" r="{r}" fill="#f4f1e6"/><circle cx="{x}" cy="{y}" r="{r - 24}" fill="none" stroke-width="4"/>'
    for i in range(12):
        a = i * math.pi / 6
        o += f'<path d="M{x + math.sin(a) * (r - 50):.0f},{y - math.cos(a) * (r - 50):.0f} L{x + math.sin(a) * (r - 30):.0f},{y - math.cos(a) * (r - 30):.0f}" stroke-width="10"/>'
    # half past nine
    a = 9.5 * math.pi / 6
    o += f'<path d="M{x},{y} L{x + math.sin(a) * r * .45:.0f},{y - math.cos(a) * r * .45:.0f}" stroke-width="20" fill="none"/><path d="M{x},{y} V{y + r * .72:.0f}" stroke-width="12" fill="none"/></g>'
    return o


SCENES["bye"] = dict(bg=street(1051) + clockface(675, 720, 250) + lamp(150, 2060), mid="", fg="", glow="",
                     actor=dict(box=(0, 1150, 1350, 2400), fn=_bye), focus=[.5, .72])


def _taxi(ts, t):
    o = ""
    if ts < 2.9:
        # version one: he climbs in and the taxi drives off
        u = cl((ts - 1.3) / 1.6)
        if ts < 1.3:
            o += car(760, 2250, 1.25, t, body="#d8a82a", speed=0.0)
            o += human(180 + 220 * cl(ts / 1.3), 2260, 1.45, t, "walk", look=(1, 0), **JUDGE)
        else:
            o += car(760 - 1500 * u * u, 2250, 1.25, t, body="#d8a82a", speed=2.0 * u)
    else:
        # version two: he simply walks away down the street
        v = ts - 2.9
        o += car(1000 - 900 * cl(v / 2.2) ** 2 - 900 * cl((v - 2.0) / 1.0), 2010, .8, t, body="#d8a82a", speed=1.4)
        o += human(520 + 110 * v, 2270, 1.6 - .03 * v, t, "walk", look=(1, 0), **JUDGE)
    return o


SCENES["taxi"] = dict(bg=street(1052) + lamp(1220, 2070), mid="", fg="", glow="",
                      actor=dict(box=(0, 1100, 1350, 2400), fn=_taxi), focus=[.5, .74])


def _calendar(x, y, t):
    pages = ["6 AUG", "14 AUG", "25 AUG", "3 SEPT"]
    i = min(3, int(t / .9))
    o = f'<g {OUT}><rect x="{x - 250}" y="{y - 250}" width="500" height="500" fill="#f4f1e6"/><rect x="{x - 250}" y="{y - 250}" width="500" height="120" fill="#b0303a"/></g>'
    o += f'<text x="{x}" y="{y + 100}" font-size="{150 if i < 3 else 130}" font-weight="bold" text-anchor="middle" fill="#22222c">{pages[i]}</text>'
    u = (t % .9) / .9
    if i and u < .5:
        o += f'<g transform="translate({x + u * 500:.0f},{y + u * u * 1500:.0f}) rotate({u * 90:.0f})" opacity="{1 - u * 2:.2f}" {OUT}><rect x="-250" y="-130" width="500" height="380" fill="#f4f1e6"/></g>'
    return o


def _days(ts, t):
    o = _calendar(675, 760, ts)
    o += human(380, 2150, 1.75, t, "stand", look=(1, -.4), expr="shocked" if ts > 2 else "calm", coat="#2f5a4a", pants="#2f5a4a", hair="#5a3a22", longhair=True, skirt="#2f5a4a")
    o += human(960, 2150, 1.75, t + 1, "point", flip=True, look=(1, -.4), coat="#2a2a36", pants="#22222c", hair="#d8d8dc", shirt="#f4f4f6")
    return o


SCENES["days"] = dict(bg=(f'<rect width="1350" height="2400" fill="#34405a"/><g {OUT}><rect x="0" y="2150" width="1350" height="260" fill="#4a3428"/></g>'
                          + glow(675, 800, 700, "#ffcf7a", .3)), mid="", fg="", glow="",
                      actor=dict(box=(0, 400, 1350, 2400), fn=_days), focus=[.5, .62], fog=False)


def _search(ts, t):
    o = ""
    bx = 560 + sn(t * 1.1) * 330
    o += f'<path d="M430,1800 L{bx - 170:.0f},2330 L{bx + 170:.0f},2330Z" fill="#fff1b0" opacity=".35"/>'
    o += f'<ellipse cx="{bx:.0f}" cy="2330" rx="180" ry="44" fill="#fff1b0" opacity=".45"/>'
    o += human(300, 2160, 1.7, t, "reach", look=(1, .5), hold="lantern", **DET)
    o += human(1050, 2120, 1.6, t + 1, "walk" if int(t / 2) % 2 else "stand", flip=True, look=(sn(t), .4), **{**DET, "coat": "#4a5a6a"})
    for i in range(7):
        u = (t * .25 + i / 7) % 1.0
        o += _paper(1400 - u * 1500, 2050 + sn(u * 9 + i) * 180 - (i % 3) * 110, u * 700 + i * 50)
    return o


def _poster(x, y, rot):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><g {OUT}><rect x="-190" y="-250" width="380" height="500" fill="#e8dcb8"/></g>'
            '<text x="0" y="-160" font-size="78" font-weight="bold" text-anchor="middle" fill="#22222c">MISSING</text>'
            '<ellipse cx="0" cy="-40" rx="110" ry="24" fill="#2a2622"/><path d="M-60,-46 Q-58,-140 0,-142 Q58,-140 60,-46Z" fill="#2a2622"/>'
            '<circle cx="0" cy="30" r="56" fill="#3a3a44"/><path d="M-110,180 Q-100,80 0,80 Q100,80 110,180Z" fill="#3a3a44"/>'
            '<text x="0" y="232" font-size="44" font-weight="bold" text-anchor="middle" fill="#22222c">JUDGE CRATER</text></g>')


SCENES["search"] = dict(bg=street(1053, "") + _poster(330, 800, -5) + _poster(990, 780, 6), mid="", fg="", glow="",
                        actor=dict(box=(0, 1100, 1350, 2400), fn=_search), focus=[.5, .7], rain=True)


def _gone(ts, t):
    op = max(0.0, 1 - ts / 3.4)
    o = f'<g opacity="{op:.2f}">{human(675 + 26 * ts, 2090 - 90 * ts, 1.6 - .17 * ts, t, "walk", back=True, **JUDGE)}</g>'
    hy = 2210
    o += f'<g transform="translate(470,{hy}) rotate({-8 + sn(t * 1.5) * 3:.1f})" {OUT}><ellipse cx="0" cy="0" rx="130" ry="30" fill="#2a2622"/><path d="M-72,-4 Q-68,-104 0,-108 Q68,-104 72,-4Z" fill="#2a2622"/><path d="M-70,-24 H70" stroke="#8a6a44" stroke-width="16"/></g>'
    return o


SCENES["gone"] = dict(bg=(sky("#0c1028", "#4a4a6a") + moon(280, 380, 70) + skyline(1600, 1054, "#141a34") + f'<rect x="-10" y="1600" width="1370" height="810" fill="#2a2c38" {OUT}/>'
                          + road(1600, "#3a3c4a", 675, 60, 620) + lamp(1100, 2150) + fog(1450, 420, "#b8c0d8", .6)),
                      mid="", fg="", glow="", actor=dict(box=(0, 1000, 1350, 2400), fn=_gone), focus=[.5, .74])
