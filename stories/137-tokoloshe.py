"""Scenes for 137-tokoloshe (Zulu/Xhosa folklore, South Africa).
Animated: the Tokoloshe (new rig: rises from the river, swallows a pebble and fades, creeps, whispers, jumps at the bed, peeks), a witch (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
NIGHT = lambda: sky("#070b22", "#2c3a5e") + stars(7, 70, 900)


def reeds(y, n=14, seed=4, col="#2a4a36"):
    import random
    r = random.Random(seed)
    o = ""
    for i in range(n):
        x = r.randint(-20, 1370); h = r.randint(260, 520)
        o += f'<path d="M{x},{y} Q{x + r.randint(-40, 40)},{y - h / 2} {x + r.randint(-70, 70)},{y - h}" fill="none" stroke="#0d0f15" stroke-width="22" stroke-linecap="round"/>'
        o += f'<path d="M{x},{y} Q{x + 0},{y - h / 2} {x + 12},{y - h}" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
    return o


def hut(x, y, s=1.0, lit="#9af08a"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-170" y="-230" width="340" height="230" fill="#8a6a48"/>'
            f'<path d="M-230,-220 Q0,-480 230,-220Z" fill="#b89a58"/><path d="M-150,-230 H150" stroke-width="4"/>'
            f'<path d="M-40,0 V-120 Q0,-160 40,-120 V0Z" fill="{lit}"/></g>')


# 1. rises from the river
def _river(ts, t):
    y = 2560 - ease(ts / 2.4) * 410
    return tokoloshe(675, y, 2.6, t, "stand", look=(sn(t * .7) * .7, 0))


SCENES["river"] = dict(bg=NIGHT() + moon(1000, 460, 130, "#f0ecd8") + treeline(1500, "#10182a") + reeds(1800, 10, 3),
                       mid=ground(1500, "#1c2a2c") + f'<rect x="-20" y="1850" width="1400" height="600" fill="#1d3552" {OUT}/>',
                       fg=f'<rect x="-20" y="2150" width="1400" height="300" fill="#1d3552" opacity=".82"/><path d="M-20,2150 q80,-24 160,0 t160,0 t160,0 t160,0 t160,0 t160,0 t160,0 t160,0 t160,0" fill="none" stroke="#9fb4d4" stroke-width="6" opacity=".7"/>' + reeds(2400, 7, 9),
                       glow=glow(1000, 460, 520, "#f0ecd8", .12), actor=dict(box=(0, 1300, 1350, 2400), fn=_river))


# 2. swallows a pebble and vanishes
def _pebble(ts, t):
    k = cl(ts / 2.6)
    a = 1 - .9 * ease((ts - 2.6) / 1.3)
    return tokoloshe(675, 2330, 3.3, t, "swallow", k=k, alpha=a, look=(0, -.3))


SCENES["pebble"] = dict(bg=NIGHT() + moon(260, 520, 150, "#f0ecd8") + treeline(1600, "#10182a"), mid=ground(1850, "#2a2c28") + reeds(1900, 6, 8),
                        fg="", glow=glow(675, 1700, 500, "#ffe04a", .1), actor=dict(box=(100, 1400, 1250, 2400), fn=_pebble))


# 3. a witch sends him to a house
def _witch(ts, t):
    o = human(330, 2300, 1.7, t, "point", coat="#3a2a4a", pants="#3a2a4a", skirt="#3a2a4a", hair="#cfcbd4", longhair=True, hat=True, look=(1, 0), expr="grin")
    o += tokoloshe(560 + ts * 150, 2310, 2.0, t, "walk")
    return o


SCENES["witch"] = dict(bg=NIGHT() + moon(1050, 420, 110, "#e8f0d8") + treeline(1500, "#10182a") + hut(1000, 1900, 1.8),
                       mid=ground(1900, "#243024") + campfire(160, 2380, 1.6, 0.0).replace("<g ", "<g opacity='0' ", 1),
                       fg="", glow=glow(1000, 1750, 520, "#9af08a", .3), actor=dict(box=(0, 1300, 1350, 2400), fn=_witch))


def room_bg():
    return ('<rect width="1350" height="2400" fill="#3a2e34"/>' + "".join(f'<rect x="{x}" y="0" width="12" height="2200" fill="#2a2026"/>' for x in range(0, 1350, 150))
            + f'<rect y="2200" width="1350" height="200" fill="#2a1e1a" {OUT}/>' + window(900, 560, 330, 520, "#7a92c8"))


def sleeper(y, bx=560):
    o = bed(bx, y, 1.3)
    o += f'<circle cx="{bx - 230}" cy="{y - 262}" r="56" fill="#c89a76" {OUT}/><path d="M{bx - 286},{y - 270} Q{bx - 230},{y - 340} {bx - 174},{y - 270} Q{bx - 230},{y - 300} {bx - 286},{y - 270}Z" fill="#17181d" stroke-width="4"/>'
    o += f'<path d="M{bx - 245},{y - 258} q8,6 16,0 M{bx - 215},{y - 258} q8,6 16,0" fill="none" stroke-width="4"/>'
    return o


# 4. creeps in and whispers beside the bed
def _bedroom(ts, t):
    if ts < 1.7:
        return tokoloshe(1480 - ease(ts / 1.7) * 420, 2330, 2.2, t, "creep", flip=True, look=(-1, 0))
    return tokoloshe(1060, 2330, 2.2, t, "whisper", flip=True, look=(-1, .2))


SCENES["bedroom"] = dict(bg=room_bg(), mid=sleeper(2200), fg="", glow=glow(1065, 820, 520, "#7a92c8", .3), actor=dict(box=(300, 1300, 1350, 2400), fn=_bedroom))


def bricks_under(bx, y):
    o = ""
    for sx in (bx - 280, bx + 190):
        for r in range(6):
            o += f'<rect x="{sx + (r % 2) * 14}" y="{y + r * 60}" width="110" height="60" fill="#a8523a" {OUT}/>'
    return o


# 5. the bed on bricks: he cannot climb
def _bricks(ts, t):
    return tokoloshe(1130, 2330, 2.3, t, "jump", flip=True, look=(-1, -.4))


SCENES["bricks"] = dict(bg=room_bg(), mid=bricks_under(560, 1900) + sleeper(1900), fg="", glow=glow(1065, 820, 520, "#7a92c8", .3), actor=dict(box=(500, 1300, 1350, 2400), fn=_bricks))


# 6. peering through the window
def _end(ts, t):
    return tokoloshe(675, 2010, 2.3, t, "peek", look=(sn(t * .8) * .8, .3))


SCENES["end"] = dict(bg=NIGHT() + moon(950, 560, 150, "#f0ecd8") + treeline(1700, "#10182a"), mid=ground(1900, "#1c2a2c"),
                     fg=f'<path d="M0,0 H1350 V2400 H0Z M170,300 V1950 H1180 V300Z" fill="#3a2e34" fill-rule="evenodd" stroke="#0d0f15" stroke-width="8"/><path d="M675,300 V1950 M170,1100 H1180" stroke="#0d0f15" stroke-width="14"/>'
                        f'<rect x="130" y="1950" width="1090" height="70" fill="#5a4636" {OUT}/>'
                        f'<path d="M0,0 Q220,900 60,2400 H0Z M1350,0 Q1130,900 1290,2400 H1350Z" fill="#6a2a3a" {OUT}/>',
                     glow=glow(675, 1700, 500, "#ffe04a", .12), actor=dict(box=(170, 1250, 1180, 2000), fn=_end))
