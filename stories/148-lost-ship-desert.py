"""Scenes for 148-lost-ship-desert (California desert buried-galleon legend). Animated: the old galleon (sails billow, rises from the dunes) , ghostly sailors and the prospector (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
PRO = dict(coat="#8a6a3a", pants="#3a3a4a", hat=True, beard="#6a5a4a")
NIGHT = lambda sd=5: sky("#0c1030", "#5a4a5a") + stars(sd, 70, 900)
DUNE = lambda y=1700, c="#6a5238": dunes(y, c, 5, 190, 460)


def sand(t, n=40, y0=1500, speed=700, op=.55):
    out = ""
    for i in range(n):
        x = (i * 211 + t * speed * (.6 + (i % 5) * .15)) % 1500 - 80
        y = y0 + (i * 97) % 800 + sn(t * 3 + i) * 12
        out += f'<path d="M{x:.0f},{y:.0f} l{50 + i % 4 * 14},{sn(t + i) * 4:.0f}" stroke="#d8b878" stroke-width="5" opacity="{op}" stroke-linecap="round"/>'
    return out


# 1. the prospector trudges through moonlit dunes
def _dunes(ts, t):
    return human(150 + ts * 110, 2330, 1.5, t, "walk", expr="calm", look=(1, 0), **PRO)


SCENES["dunes"] = dict(bg=NIGHT() + moon(950, 450, 120, "#f4ecd0") + DUNE(1400, "#3a3040"), mid=DUNE(1850, "#5a4430") + ground(2150, "#6a5238", 3),
                       fg=fog(2100, 250, "#d8b890", .2), glow=glow(950, 450, 700, "#f4ecd0", .15), actor=dict(box=(0, 1600, 1350, 2400), fn=_dunes))


# 2. the ghostly galleon sits in the sand, sails stirring
def _ship(ts, t):
    return galleon(675, 1900 - min(1, ts / 2) * 0, .8, t, ghost=True, roll=.25)


SCENES["ship"] = dict(bg=NIGHT(8) + moon(300, 420, 110, "#f4ecd0") + DUNE(1500, "#3a3040"), mid=DUNE(1950, "#5a4430"),
                      fg=DUNE(2080, "#6a5238") + f'<path d="M-20,2300 Q300,2200 675,2300 T1370,2260 L1370,2420 L-20,2420Z" fill="#7a6040" {OUT}/>' + fog(2000, 250, "#d8b890", .2),
                      glow=glow(675, 1300, 700, "#9fe8c8", .15), actor=dict(box=(0, 700, 1350, 2100), fn=_ship))


# 3. its crew of old sailors drifts across the dune
def _crew(ts, t):
    o = ""
    for i, x in enumerate((200, 520, 840)):
        o += ghostman(x + ts * 30, 2330 - i * 40, 1.2 - i * .1, t + i * .7, "walk", expr="calm", look=(1, 0), alpha=.6)
    return o


SCENES["crew"] = dict(bg=NIGHT(12) + moon(1000, 500, 100, "#f4ecd0") + DUNE(1450, "#3a3040"), mid=DUNE(1900, "#5a4430") + ground(2150, "#6a5238", 6),
                      fg=fog(2050, 300, "#a8d8c8", .3), glow=glow(675, 2000, 700, "#9fe8c8", .12), actor=dict(box=(0, 1500, 1350, 2400), fn=_crew))


# 4. a windstorm shifts the dunes and the hull rises
def _storm(ts, t):
    rise = min(1, ts / 2.5)
    o = galleon(675, 2150 - 250 * rise, .75, t, ghost=True, roll=0)
    o += sand(t, 36, 800, 900, .7)
    return o


SCENES["storm"] = dict(bg=sky("#2a1c20", "#8a6040") + clouds(6, "#3a2a2a", 6, 800, .8) + DUNE(1500, "#4a3830"), mid=DUNE(1950, "#6a5238"),
                       fg=DUNE(2150, "#7a6040") + fog(1800, 400, "#d8a870", .35), glow="", actor=dict(box=(0, 0, 1350, 2400), fn=_storm))


# 5. the prospector peers into the hold: pearls
def _hold(ts, t):
    o = human(420, 2340, 1.7, t, "reach", expr="shocked", look=(1, .3), **PRO)
    return o


SCENES["hold"] = dict(bg=f'<rect width="1350" height="2400" fill="#1a1410"/>' + f'<path d="M700,1200 L1350,1100 L1350,2300 L650,2300Z" fill="#2c2018" {OUT}/>',
                      mid=''.join(f'<circle cx="{820 + (i * 83) % 420}" cy="{1900 + (i * 61) % 360}" r="{26 + i % 3 * 8}" fill="#f4f0e8" {OUT}/>' for i in range(14)) + f'<path d="M640,2300 L1350,2300 L1350,2420 L640,2420Z" fill="#3a2a1c" {OUT}/>',
                      fg="", glow=glow(1000, 2050, 700, "#fff4d0", .45), actor=dict(box=(100, 1300, 1000, 2400), fn=_hold))


# 6. morning: the wind buries the ship again
def _morning(ts, t):
    sink = min(1, ts / 3)
    o = galleon(675, 1950 + 420 * sink, .75, t, ghost=True, roll=0, alpha=1 - .4 * sink)
    o += human(1050, 2340, 1.3, t, "stand", expr="shocked", look=(-1, 0), flip=True, **PRO)
    o += sand(t, 24, 1400, 600, .5)
    return o


SCENES["morning"] = dict(bg=sky("#4a4a78", "#f0b878") + DUNE(1500, "#8a6a58"), mid=DUNE(1950, "#b08858"),
                         fg=DUNE(2330, "#c09a64"), glow=glow(300, 1500, 900, "#ffd890", .35), actor=dict(box=(0, 700, 1350, 2400), fn=_morning))


# 7. only dunes, one mast tip still showing
def _end(ts, t):
    return galleon(675, 2300, .7, t, ghost=True, roll=0, alpha=.45 + .2 * sn(t))


SCENES["end"] = dict(bg=NIGHT(31) + moon(675, 520, 140, "#f4ecd0") + DUNE(1500, "#3a3040"), mid=DUNE(1850, "#5a4430"),
                     fg=DUNE(2000, "#6a5238") + DUNE(2200, "#7a6040") + fog(1900, 300, "#9fe8c8", .2), glow=glow(675, 520, 800, "#f4ecd0", .2), actor=dict(box=(0, 700, 1350, 2400), fn=_end))
