"""Scenes for 157-captain-kidd (Captain Kidd's treasure, Gardiners Island 1699). Animated: Kidd, Gardiner, soldiers and treasure hunters (human and digger rigs), the galleon, the glowing chest."""
import math
from toon import *

SCENES = {}
sn = math.sin
KIDD = dict(coat="#7a2a2a", pants="#2a2a34", skin="#d8a880", hair="#14101a", hat=True, beard="#14101a", mustache="#14101a")
OLD = dict(coat="#5a6a5a", pants="#3a3a44", skin="#e2c29a", hair="#c8c8c8", hat=True)
SOLD = dict(coat="#3a4a8a", pants="#e8e0d0", skin="#e2c29a", hair="#3a2a1a", hat=True)
NIGHT = lambda sd=5: sky("#0a0e24", "#2c3a5a") + stars(sd, 60, 900)


def chest(x, y, s=1.0, lid=0.0, t=0.0, shine=False):
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    if shine: o += f'<g {ND_}>{glow(0, -80, 260, "#ffd060", .5 + .15 * sn(t * 3))}</g>'
    o += '<rect x="-110" y="-110" width="220" height="110" fill="#6a4426"/><path d="M-110,-70 H110 M-50,-110 V0 M50,-110 V0" stroke="#2a1a0e" stroke-width="7" fill="none"/>'
    o += f'<g transform="translate(-110,-110) rotate({-lid:.0f})"><path d="M0,0 Q0,-80 110,-80 Q220,-80 220,0Z" fill="#7a5030"/><path d="M0,-6 H220 M110,-80 V0" stroke="#2a1a0e" stroke-width="7" fill="none"/></g>'
    if lid > 20: o += "".join(f'<ellipse cx="{-70 + i * 28}" cy="{-112 - (i % 3) * 8}" rx="16" ry="9" fill="#f0c040" stroke-width="3"/>' for i in range(6))
    o += '<rect x="-14" y="-56" width="28" height="30" fill="#d8b040" stroke-width="4"/></g>'
    return o


ND_ = 'stroke="none"'


# 1. Kidd's galleon creeps through the night toward Long Island
def _ship(ts, t):
    return galleon(500 + ts * 20, 1950, .62, t)


SCENES["ship"] = dict(bg=NIGHT(4) + moon(1050, 520, 120) + treeline(1760, "#10151f", 5, 90, 200), mid=waves(1950, "#14283e", 6, 7, 30), fg=waves(2300, "#0e1c2c", 7, 4, 40), glow=glow(1050, 520, 800, "#ebe6d0", .2),
                      actor=dict(box=(-100, 900, 1450, 2150), fn=_ship))


# 2. rowing ashore: Kidd carries the chest up the beach
def _beach(ts, t):
    return human(150 + ts * 70, 2330, 1.5, t, "walk", expr="calm", look=(1, 0), **KIDD)


SCENES["beach"] = dict(bg=NIGHT(8) + moon(300, 520, 100) + treeline(1500, "#10151f", 9, 160, 320) + f'<g {OUT}><path d="M-20,1700 L1370,1700 V1900 H-20Z" fill="#14283e"/></g>',
                       mid=dunes(1900, "#5a4a38", 10, 90, 380) + f'<g {OUT}><path d="M900,2150 Q1100,2090 1340,2160 L1250,2230 Q1050,2250 930,2220Z" fill="#6a4426"/></g>' + chest(980, 2150, .6),
                       fg=grass(2420, 11, 8), glow=glow(300, 520, 700, "#ebe6d0", .15), actor=dict(box=(0, 1600, 1350, 2400), fn=_beach))


# 3. the burying: Kidd digs, the island's owner holds the lantern
def _dig(ts, t):
    return digger(420, 2320, 1.45, t, "dig", **{k: v for k, v in KIDD.items() if k in ("coat", "pants", "skin", "hair", "hat")}) + human(1030, 2330, 1.45, t, "stand", flip=True, hold="lantern", expr="calm", look=(-1, 0), **OLD)


SCENES["dig"] = dict(bg=NIGHT(12) + moon(1050, 500, 100) + treeline(1650, "#0c120e", 13, 220, 420), mid=dunes(2100, "#5a4a38", 14, 70, 420) + chest(700, 2290, .55),
                     fg=grass(2420, 15, 8), glow=glow(1000, 1900, 600, "#ffcf6a", .25), actor=dict(box=(0, 1500, 1350, 2400), fn=_dig))


# 4. Boston: soldiers arrest Kidd on the dock
def _boston(ts, t):
    o = human(660, 2330, 1.5, t, "scared", expr="shocked", look=(1, 0), **KIDD)
    o += human(230, 2340, 1.5, t, "reach", coat="#3a4a8a", pants="#e8e0d0", expr="calm", look=(1, 0), hat=True)
    o += human(1110, 2340, 1.5, t + 1, "reach", flip=True, coat="#3a4a8a", pants="#e8e0d0", expr="calm", look=(-1, 0), hat=True)
    return o


SCENES["boston"] = dict(bg=sky("#1a2240", "#e8905a") + stars(16, 10, 300) + hotel(260, 1700, .5, rows=4, cols=3, wall="#7a5a4a") + hotel(1080, 1700, .45, rows=5, cols=3, wall="#5a5a6a") + ship(675, 1750, .6),
                        mid=ground(1760, "#4a4036", 17) + f'<g {OUT}><rect x="-20" y="1760" width="1400" height="660" fill="#5a4a38"/><path d="M0,1900 H1350 M0,2050 H1350 M0,2200 H1350" stroke="#2a2018" stroke-width="6"/></g>', fg="", glow=glow(1000, 1500, 600, "#ffb060", .2),
                        actor=dict(box=(0, 1500, 1350, 2400), fn=_boston))


# 5. treasure hunters dig along the shore for three centuries
def _hunters(ts, t):
    D = dict(coat="#6a5a3a", pants="#2a2a34", skin="#e2c29a", hair="#3a2a1a", hat=True)
    return digger(230, 2250, 1.1, t, "dig", **D) + digger(1080, 2270, 1.1, t + .6, "dig", flip=True, **dict(D, coat="#3a5a6a")) + digger(660, 2330, 1.45, t + 1.2, "dig", **dict(D, coat="#8a4a3a"))


SCENES["hunters"] = dict(bg=NIGHT(18) + treeline(1500, "#10151f", 19, 160, 320) + f'<g {OUT}><path d="M-20,1650 L1370,1650 V1850 H-20Z" fill="#14283e"/></g>',
                         mid=dunes(1850, "#5a4a38", 20, 80, 380) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="90" ry="26" fill="#2a2018" stroke="#0d0f15" stroke-width="5"/>' for x, y in ((120, 2300), (560, 2380), (1230, 2310), (900, 2350))),
                         fg="", glow=glow(660, 1900, 800, "#ffcf6a", .2) + glow(200, 2000, 400, "#ffcf6a", .15), actor=dict(box=(0, 1600, 1350, 2400), fn=_hunters))


# 6. the half-buried chest glows in the sand
def _end(ts, t):
    return chest(675, 2200, 1.8, 28 + 8 * sn(t * 1.1), t, True)


SCENES["end"] = dict(bg=sky("#05070f", "#142030") + stars(26, 70, 800) + moon(675, 650, 260), mid=dunes(2050, "#4a3c2c", 27, 60, 420), fg=grass(2420, 28, 6),
                     glow=glow(675, 2000, 700, "#ffd060", .2), actor=dict(box=(100, 1500, 1250, 2400), fn=_end))
