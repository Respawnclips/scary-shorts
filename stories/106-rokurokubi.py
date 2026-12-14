"""Scenes for 106-rokurokubi (Japanese yokai of Edo-period ghost stories).
Animated: the rokurokubi (breathing quilt, stretching neck, blinking head), the frightened master with a lantern."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
MASTER = dict(coat="#34465a", pants="#22252d", hair="#17181d", skirt="#2a3848", skin="#e8c8a8")
MAID = dict(coat="#5a7a9a", pants="#3a4a6a", hair="#14121a", skirt="#3a4a6a", longhair=True, skin="#f0d4b8")


def shoji(x, y, w, h, paper="#d8ccaa", wood="#3a2a20"):
    o = f'<g {OUT}><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{paper}"/></g>'
    for i in range(1, 4):
        o += f'<path d="M{x + w * i / 4:.0f},{y} v{h}" stroke="{wood}" stroke-width="14"/>'
    for j in range(1, 7):
        o += f'<path d="M{x},{y + h * j / 7:.0f} h{w}" stroke="{wood}" stroke-width="10"/>'
    return o + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{wood}" stroke-width="30"/>'


def tatami(y=1850):
    o = f'<g {OUT}><rect x="-10" y="{y}" width="1370" height="{2410 - y}" fill="#8a8450"/></g>'
    for i, yy in enumerate(range(y + 130, 2400, 170)):
        o += f'<path d="M0,{yy} H1350 M{(i % 2) * 300 + 250},{yy} v170 M{(i % 2) * 300 + 900},{yy} v170" stroke="#4a4628" stroke-width="10" fill="none"/>'
    return o


def andon(x, y, s=1.0):
    """Paper floor lamp; top of the oil dish at (x, y-250*s)."""
    return (glow(x, y - 190 * s, 420 * s, "#ffc86a", .55) + f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-86,0 L-70,-60 H70 L86,0" fill="#3a2a20"/>'
            '<path d="M-70,-60 L-82,-300 H82 L70,-60Z" fill="#f8e0a0"/><path d="M-27,-300 v240 M27,-300 v240 M-76,-180 h152" stroke="#3a2a20" stroke-width="9" fill="none"/>'
            '<rect x="-92" y="-322" width="184" height="26" fill="#3a2a20"/></g>')


def night_room(win=True):
    o = f'<rect width="1350" height="2400" fill="#2c2438"/>' + shoji(90, 420, 640, 1430, "#8a90a8")
    if win:
        o += f'<g {OUT}><circle cx="1040" cy="640" r="170" fill="#1a2448"/></g>' + moon(1080, 610, 70) + '<path d="M880,720 q120,-90 250,-60" stroke="#0d0f15" stroke-width="18" fill="none"/>'
    return o + tatami(1850)


def _inn(ts, t):
    o = human(560 + 40 * min(ts, 4), 2170, 1.9, t, "walk" if ts < 4 else "stand", look=(sn(t * .7), 0), expr="grin", **MAID)
    return o


SCENES["inn"] = dict(bg=sky("#101838", "#3a3a68") + stars(106, 60, 700) + moon(280, 360, 90) + inn(760, 1760, 1.45) + ground(1760, "#3a4038", 106) + bamboo(90, 2100, 1300, "#2f5a44", 3) + bamboo(1280, 2000, 1200, "#2f5a44", 5),
                     mid="", fg="", glow="", actor=dict(box=(0, 1150, 1350, 2400), fn=_inn), focus=[.52, .72])


def _sleeper(t, ts, face="sleep", head=(330, 1900), x=760, y=2090, s=1.5, amp=50):
    sx, sy = x - 190 * s, y - 82 * s
    hx, hy = head
    if math.hypot(hx - sx, hy - sy) < 90:
        return futon(x, y, s, t) + longneck(sx, sy, hx, hy, s * .95, t, face=face, amp=0)
    return futon(x, y, s, t) + longneck(sx, sy, hx, hy, s * .95, t, face=face, amp=amp, look=(sn(t), .3))


def _grow(ts, t):
    u = ease((ts - .5) / 2.6)
    hx = 280 + 330 * u + sn(t * 1.2) * 40 * u
    hy = 1960 - 520 * u
    face = "sleep" if ts < 2.4 else "awake"
    o = _sleeper(t, ts, face, (hx, hy), x=760, y=2130)
    for i in range(3):
        uu = (t * .4 + i / 3) % 1.0
        o += f'<text x="{hx + 90 + uu * 120:.0f}" y="{hy - 80 - uu * 220:.0f}" font-size="{50 + uu * 60:.0f}" font-weight="bold" fill="#e8ecf8" opacity="{(1 - uu) * (1 if face == "sleep" else 0):.2f}">z</text>'
    return o


SCENES["grow"] = dict(bg=night_room() + andon(1180, 2000, 1.1), mid="", fg="", glow="",
                      actor=dict(box=(0, 800, 1350, 2400), fn=_grow), focus=[.42, .7], fog=False)


def _yokai(ts, t):
    hx = 675 + sn(t * 1.1) * 250
    hy = 1420 + sn(t * 2.2) * 90 - 60 * ease(ts / 2)
    o = human(675, 2380, 2.0, t, "stand", back=False, **{**MAID, "longhair": False, "hair": "#14121a"})
    # cover the standing head: the neck starts at the collar
    o += longneck(675, 1650, hx, hy, 1.7, t, face="smile", look=(-sn(t * 1.1), .5), amp=110)
    return o


def _yokai2(ts, t):
    # kneeling body in a kimono with a wandering head
    o = (f'<g {OUT}><path d="M430,2250 Q470,1900 560,1800 Q675,1740 790,1800 Q880,1900 920,2250Z" fill="#5a7a9a"/>'
         '<path d="M590,1800 L675,1930 L760,1800" fill="#f0d4b8"/><path d="M590,1800 L675,1930 L760,1800" fill="none" stroke="#e8dcc0" stroke-width="26"/>'
         '<rect x="490" y="2000" width="370" height="90" fill="#c8303a"/><path d="M360,2250 Q675,2170 990,2250 L990,2310 H360Z" fill="#3a4a6a"/>'
         '<circle cx="640" cy="2140" r="34" fill="#f0d4b8"/><circle cx="710" cy="2140" r="34" fill="#f0d4b8"/></g>')
    u = ease(ts / 1.8)
    hx = 675 + sn(t * 1.1) * 300 * u
    hy = 1690 - 560 * u + sn(t * 2.2) * 70 * u
    return o + longneck(675, 1850, hx, hy, 1.7, t, face="smile" if ts > 1.2 else "awake", look=(-sn(t * 1.1), .6), amp=120 * u)


SCENES["yokai"] = dict(bg=sky("#1c1030", "#5a2c48") + moon(675, 760, 300, "#e8b8a0") + clouds(106, "#1c1028", 5, 700, .8) + tatami(2080),
                       mid="", fg="", glow="", actor=dict(box=(0, 700, 1350, 2400), fn=_yokai2), focus=[.5, .6])


def _master(ts, t):
    u = ease((ts - 1.0) / 2.0)
    face = "sleep"
    o = _sleeper(t, ts, face, (730 + sn(t) * 24 * u, 2000 - 440 * u), x=1040, y=2150, s=1.3)
    o += human(240, 2200, 1.75, t, "scared" if ts > 2.2 else "stand", look=(1, -.3 if ts > 2 else .3),
               expr="shocked" if ts > 1.8 else "calm", hold="lantern", **MASTER)
    return o


SCENES["master"] = dict(bg=night_room(False) + andon(1230, 1880, .9), mid="", fg="", glow="",
                        actor=dict(box=(0, 900, 1350, 2400), fn=_master), focus=[.4, .72], fog=False)


def _sway(ts, t):
    hx = 660 + sn(t * 1.3) * 270
    hy = 1470 + sn(t * 2.6) * 60
    o = _sleeper(t, ts, "awake" if (t % 4) > 2 else "sleep", (hx, hy), x=780, y=2180, s=1.6, amp=90)
    return o


SCENES["sway"] = dict(bg=night_room(), mid="", fg="", glow="",
                      actor=dict(box=(0, 900, 1350, 2400), fn=_sway), focus=[.5, .62], fog=False)


def _lamp(ts, t):
    u = ease(ts / 2.2)
    hx = 360 + 500 * u + sn(t * 2) * 12
    hy = 1850 - 330 * u - sn(u * math.pi) * 250
    lick = max(0.0, sn(t * 6)) if u >= .98 else 0.0
    o = futon(520, 2200, 1.3, t)
    o += longneck(280, 2090, hx, hy, 1.35, t, face="smile" if u > .8 else "awake", look=(1, .6), amp=90, tongue=lick)
    return o


SCENES["lamp"] = dict(bg=(f'<rect width="1350" height="2400" fill="#20182c"/>' + shoji(60, 380, 560, 1470, "#4a4a64") + tatami(1850)
                          + andon(1060, 2160, 1.9)),
                      mid="", fg="", glow="", actor=dict(box=(0, 900, 1350, 2400), fn=_lamp), focus=[.6, .7], fog=False)


def _morning(ts, t):
    stretch = 1.0 < ts < 3.0
    o = human(470, 2180, 2.1, t, "cheer" if False else ("scared" if False else "stand"), look=(sn(t * .6), -.4),
              expr="shocked" if stretch else "calm", **MAID)
    if ts > 1.2:
        bx, by = 900, 1420 + sn(t * 1.5) * 14
        o += (f'<g {OUT}><circle cx="690" cy="1640" r="26" fill="#f4f4f8"/><circle cx="750" cy="1570" r="42" fill="#f4f4f8"/>'
              f'<ellipse cx="{bx}" cy="{by}" rx="270" ry="200" fill="#f4f4f8"/></g>')
        o += longneck(bx - 90, by + 130, bx + 70 + sn(t * 2) * 50, by - 60 + sn(t * 1.6) * 24, .8, t, face="smile", amp=70)
    return o


SCENES["morning"] = dict(bg=(sky("#e8a878", "#f4dcb0") + f'<g {OUT}><circle cx="300" cy="640" r="150" fill="#ffe9a0"/></g>' + glow(300, 640, 700, "#fff0b0", .6)
                             + shoji(820, 400, 470, 1450, "#f4ecd8", "#6a4a30") + tatami(1850)),
                         mid="", fg="", glow="", actor=dict(box=(0, 1150, 1350, 2400), fn=_morning), focus=[.5, .68], fog=False)


def _shadow(ts, t):
    u = ease(ts / 3.0)
    hx = 420 + 520 * u + sn(t * 1.4) * 40
    hy = 1600 - 700 * u + sn(t * 2) * 30
    d = f"M430,1850 C{300 + sn(t * 2) * 60:.0f},{1400 - 200 * u:.0f} {900 + sn(t * 1.6) * 80:.0f},{1500 - 300 * u:.0f} {hx:.0f},{hy:.0f}"
    o = (f'<g fill="#1c1420"><path d="M230,2100 Q270,1880 370,1840 Q440,1810 510,1845 Q610,1900 640,2100Z"/>'
         f'<path d="{d}" fill="none" stroke="#1c1420" stroke-width="62" stroke-linecap="round"/>'
         f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="105"/><circle cx="{hx - 20:.0f}" cy="{hy - 115:.0f}" r="55"/>'
         f'<path d="M{hx - 90:.0f},{hy - 130:.0f} L{hx + 40:.0f},{hy - 80:.0f}" stroke="#1c1420" stroke-width="16"/></g>')
    if u > .85 and (t % 2.6) > .15:
        o += f'<ellipse cx="{hx - 34:.0f}" cy="{hy:.0f}" rx="18" ry="12" fill="#ffd23a"/><ellipse cx="{hx + 34:.0f}" cy="{hy:.0f}" rx="18" ry="12" fill="#ffd23a"/>'
    o += human(1110, 2320, 1.6, t, "scared" if u > .8 else "stand", flip=True, look=(1, -.6), expr="scared" if u > .8 else "calm", hold="lantern", **MASTER)
    return o


SCENES["shadow"] = dict(bg=f'<rect width="1350" height="2400" fill="#241a28"/>' + shoji(90, 500, 1170, 1650, "#e8cc88") + glow(675, 1400, 850, "#ffd27a", .45) + tatami(2150),
                        mid="", fg="", glow="", actor=dict(box=(0, 600, 1350, 2400), fn=_shadow), focus=[.55, .55], fog=False)
