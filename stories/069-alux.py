"""Scenes for 069-alux (Maya guardian spirits of the Yucatan milpa). Animated: the aluxes (new alux() rig: stand, walk, throw, whistle, wave, peek), the farmer (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
FARMER = dict(coat="#e8e0cc", pants="#d8d0bc", hair="#14141a", skin="#c8946a", hat=False)


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def corn(x, y, h=420, s=1.0, col="#3f6a3a"):
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT} fill="{col}"><path d="M-6,0 L-4,{-h} L6,{-h} L8,0Z" fill="#5a7a3a"/>'
    for k, (side, yy) in enumerate(((-1, .85), (1, .7), (-1, .55), (1, .4), (-1, .25))):
        g += f'<path d="M0,{-h * yy:.0f} Q{side * 90},{-h * yy - 70:.0f} {side * 150},{-h * yy + 30:.0f} Q{side * 80},{-h * yy - 20:.0f} 0,{-h * yy + 24:.0f}Z"/>'
    g += f'<path d="M0,{-h * .6:.0f} q24,-14 14,-60 q-30,22 -14,60Z" fill="#c8b24a"/>'
    return g + '</g>'


def cornrow(y, n=9, h=420, s=1.0, seed=1, col="#3f6a3a"):
    import random
    r = random.Random(seed); g = ""
    for k in range(n):
        g += corn(60 + k * (1250 / (n - 1)) + r.randint(-30, 30), y + r.randint(-14, 14), h * r.uniform(.85, 1.15), s, col)
    return g


def hut(x, y, s=1.0, lit="#ffd36a"):
    """Tiny stone house for the aluxes with a candle and a gift bowl."""
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-150" y="-170" width="300" height="170" fill="#7a7a74"/>'
            '<path d="M-180,-160 L0,-270 L180,-160Z" fill="#5a5a54"/>'
            f'<path d="M-40,0 V-100 Q0,-130 40,-100 V0Z" fill="#1c1a1a"/><rect x="-150" y="-20" width="300" height="20" fill="#5a5a54"/>'
            '<g fill="none" stroke-width="3" opacity=".5"><path d="M-140,-120 h70 M60,-130 h70 M-100,-60 h60 M70,-70 h60"/></g>'
            f'<ellipse cx="-95" cy="-26" rx="30" ry="12" fill="#a8714a"/><path d="M-120,-30 q25,22 50,0" fill="#e8d8a8" stroke-width="3"/>'
            f'<rect x="80" y="-52" width="16" height="42" fill="#efe6c8" stroke-width="3"/><path d="M88,-56 q-8,-14 0,-26 q8,12 0,26Z" fill="{lit}" stroke-width="3"/></g>'
            + glow(x + 88 * s, y - 70 * s, 160 * s, lit, .4))


def jungle(y, seed=1, col="#0c1a14"):
    return treeline(y, col, seed, 320, 620, 120) + banyan(260, y + 40, 1.0, "#12261c", "#2a2a26")


# 1. a Maya farmer walks into his cornfield at night with a lantern; the maize rustles
SCENES["field"] = dict(
    bg=sky("#05080f", "#1c2a38") + stars(6901, 60, 1000) + moon(1060, 380, 100) + jungle(1500, 6902) + pyramid(330, 1560, 1.1, "#4a5a4a", "#34423a"),
    mid=ground(1620, "#1a2a1c", 6903) + cornrow(1700, 9, 380, 1.0, 6904, "#34583a"),
    fg=cornrow(2420, 7, 260, 1.0, 6905, "#2a4a30") + fog(1800, 400, "#8aa0b8", .3), glow=glow(700, 2100, 400, "#ffcf70", .12),
    actor=dict(box=(0, 1500, 1350, 2400),
               fn=lambda ts, t: human(200 + ts * 90, 2230, 1.25, t, "walk", hold="lantern", **FARMER)),
)

# 2. a tiny stone house in the field; an alux peeks over the wall as the sun sets
SCENES["hut"] = dict(
    bg=sky("#0a0814", "#3a2a3a") + stars(6911, 30, 700) + jungle(1480, 6912, "#0a1612"),
    mid=ground(1700, "#1a2a1c", 6913) + hut(675, 1960, 1.7),
    fg=f'<g {OUT}><path d="M-20,2420 L-20,2170 Q300,2120 675,2150 T1370,2140 L1370,2420Z" fill="#6a6a64"/></g>' + fog(2100, 300, "#8aa0b8", .22),
    glow='', actor=dict(box=(0, 1500, 1350, 2400), fn=lambda ts, t: alux(1010, 2150, 1.6, t, "peek", look=(-1, 0), peek=min(1.0, ts / 1.2))),
)


# 3. the farmer leaves a gift of food and drink at the little house; the alux looks on
def _gift(ts, t):
    return (human(250, 2330, 1.5, t, "reach", look=(1, 0), **FARMER)
            + alux(1100, 2330, 1.6, t, "wave" if ts > 2.5 else "stand", flip=True, look=(-1, 0)))


SCENES["gift"] = dict(
    bg=sky("#080a14", "#2a3040") + stars(6921, 40, 800) + jungle(1450, 6922, "#0a1612") + moon(260, 420, 90),
    mid=ground(1650, "#1a2a1c", 6923) + hut(700, 2170, 1.45),
    fg=fog(2100, 300, "#8aa0b8", .22), glow='',
    actor=dict(box=(0, 1500, 1350, 2400), fn=_gift),
)

# 4. rain falls on the corn; the alux stands guard and the maize grows
SCENES["rain"] = dict(
    bg=sky("#05070c", "#18222a") + clouds(6931, "#0a0e16", 8, 800, .95) + jungle(1450, 6932, "#08120e"),
    mid=ground(1640, "#16261a", 6933) + cornrow(1720, 9, 440, 1.2, 6934, "#34583a"),
    fg=cornrow(2420, 7, 300, 1.0, 6935, "#2a4a30"), glow='',
    actor=dict(box=(0, 1400, 1350, 2400), fn=lambda ts, t: alux(675, 2200, 2.0, t, "wave", look=(0, -.5))),
)


# 5. forgotten: pebbles fly out of the dark at the farmer
def _trick(ts, t):
    return (human(300, 2300, 1.5, t, "scared", look=(1, 0), **FARMER)
            + alux(1120, 2300, 1.7, t, "throw", flip=True, look=(-1, 0)))


SCENES["trick"] = dict(
    bg=sky("#05060c", "#141a24") + stars(6941, 30, 700) + jungle(1450, 6942, "#07100c") + moon(1000, 380, 90),
    mid=ground(1650, "#15241a", 6943) + cornrow(1740, 9, 420, 1.1, 6944, "#2c4a32") + f'<g transform="translate(700,2330)"><g {OUT}><path d="M-90,0 L-60,-40 L60,-40 L90,0Z" fill="#8a7a56"/></g></g>',
    fg=fog(2050, 350, "#8aa0b8", .3), glow='',
    actor=dict(box=(0, 1500, 1350, 2400), fn=_trick),
)


# 6. a thin whistle slips through the maize
def _whistle(ts, t):
    notes = "".join(f'<path d="M{200 + k * 120},{1500 - k * 60 + sn(t * 4 + k) * 18} q40,-40 80,0 q-40,30 -80,0" fill="none" stroke="#9fffd0" stroke-width="6" opacity="{max(0, .8 - k * .18):.2f}"/>' for k in range(4))
    return alux(900, 2300, 2.2, t, "whistle", flip=True, look=(-1, 0)) + notes + human(260 + ts * 20, 2330, 1.0, t, "run", look=(1, 0), **FARMER)


SCENES["whistle"] = dict(
    bg=sky("#05060c", "#141a24") + stars(6951, 30, 700) + jungle(1450, 6952, "#07100c"),
    mid=ground(1650, "#15241a", 6953) + cornrow(1740, 9, 420, 1.1, 6954, "#2c4a32"),
    fg=cornrow(2420, 7, 260, 1.0, 6955, "#223f2a") + fog(2000, 300, "#8aa0b8", .28), glow='',
    actor=dict(box=(0, 1200, 1350, 2400), fn=_whistle),
)

# 7. close-up: a small face with glowing eyes between the stalks, next to a gift
SCENES["end"] = dict(
    bg='<rect width="1350" height="2400" fill="#04080a"/>' + glow(675, 1150, 800, "#1a4a3a", .4),
    mid='', fg=cornrow(2420, 6, 480, 1.0, 6961, "#1c3524") + fog(1800, 500, "#8aa0b8", .2), glow='',
    actor=dict(box=(0, 300, 1350, 2000), fn=lambda ts, t: alux(675, 1350, 3.9, t, "peek", look=(sn(t * .8), 0), peek=1.0)),
)
