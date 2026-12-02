"""Scenes for 070-gumiho (Korean nine-tailed fox). Animated: the gumiho (new gumiho() rig: woman / walk / fox / foxwalk, tails fan out as reveal grows), the traveller (human rig)."""
import math
from toon import *
from toon import _tails

SCENES = {}
sn = math.sin
TRAV = dict(coat="#5a6a8a", pants="#d8d4c4", hair="#14141a", skin="#e2c29a", hat=True)


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def ridge(y, col, seed, hi=420, n=7):
    import random
    r = random.Random(seed); pts = [(-40, y)]
    for k in range(n):
        pts.append((-40 + (k + .5) * 1430 / n, y - r.randint(hi // 3, hi)))
        pts.append((-40 + (k + 1) * 1430 / n, y - r.randint(0, hi // 4)))
    d = "M-40,2420 " + " ".join(f"L{px:.0f},{py:.0f}" for px, py in pts) + " L1400,2420Z"
    return f'<path d="{d}" fill="{col}" {OUT} stroke-linejoin="round"/>'


def hanok(x, y, s=1.0, lit="#ffd98a"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-220" y="-190" width="440" height="190" fill="#d8ceb4"/>'
            '<path d="M-300,-180 Q-250,-200 -210,-250 L210,-250 Q250,-200 300,-180 Q200,-190 0,-190 Q-200,-190 -300,-180Z" fill="#2a2c34"/>'
            f'<rect x="-170" y="-150" width="110" height="120" fill="{lit}"/><rect x="60" y="-150" width="110" height="120" fill="{lit}"/>'
            '<path d="M-115,-150 V-30 M-170,-90 H-60 M115,-150 V-30 M60,-90 H170" stroke-width="4" fill="none"/></g>')


def stone_lantern(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT} fill="#6a6e76"><rect x="-26" y="-60" width="52" height="60"/><rect x="-36" y="-130" width="72" height="70"/>'
            '<rect x="-30" y="-120" width="60" height="50" fill="#ffd98a"/><path d="M-60,-130 L0,-190 L60,-130Z"/></g>')


def mountains(seed):
    return ridge(1250, "#1a2236", seed, 520, 5) + ridge(1500, "#10182a", seed + 1, 420, 6) + pineline(1700, "#0a1218", seed + 2, 300, 520, 130)


# 1. a lone traveller on a misty Korean mountain road; a far-off lantern glows in the mist
SCENES["road"] = dict(
    bg=sky("#05080f", "#1c2a42") + stars(7001, 60, 900) + moon(300, 380, 130) + mountains(7002),
    mid=ground(1800, "#16221c", 7003) + road(1810, "#2a2a2e", 780, 80, 600),
    fg=fog(1700, 400, "#a8bcd0", .4) + fog(2050, 300, "#a8bcd0", .3), glow='',
    actor=dict(box=(0, 1400, 1350, 2400),
               fn=lambda ts, t: gumiho(880, 1760, .55, t, "woman", reveal=0.0, hold="lantern", look=(-1, 0)) + human(170 + ts * 60, 2300, 1.5, t, "walk", **TRAV)),
)


# 2. a beautiful woman steps out of the mist and falls in beside him
def _mist(ts, t):
    u = ease(ts / 3.0)
    return (human(300, 2300, 1.5, t, "stand", look=(1, 0), **TRAV)
            + gumiho(1250 - u * 420, 2300, 1.35, t, "walk" if ts < 3.0 else "woman", reveal=0.0, flip=True, hold="lantern", look=(-1, 0)))


SCENES["mist"] = dict(
    bg=sky("#05080f", "#1c2a42") + stars(7011, 40, 800) + mountains(7012) + stone_lantern(200, 1840, 1.2),
    mid=ground(1800, "#16221c", 7013) + road(1810, "#2a2a2e", 780, 80, 600),
    fg=fog(1950, 500, "#a8bcd0", .45), glow=glow(200, 1700, 300, "#ffd98a", .25),
    actor=dict(box=(0, 1300, 1350, 2400), fn=_mist),
)


# 3. the truth: nine tails unfurl behind her while the traveller freezes
def _fox(ts, t):
    return (gumiho(850, 2300, 1.55, t, "woman", reveal=ease((ts - .5) / 2.2), look=(-1, 0), flip=True)
            + human(250, 2330, 1.3, t, "scared", look=(1, 0), **TRAV))


SCENES["fox"] = dict(
    bg=sky("#05070f", "#1c2640") + stars(7021, 50, 900) + moon(675, 700, 200) + mountains(7022),
    mid=ground(1800, "#16221c", 7023) + road(1810, "#2a2a2e", 780, 80, 600),
    fg=fog(2050, 300, "#a8bcd0", .3), glow=glow(675, 700, 600, "#9fc8ff", .25),
    actor=dict(box=(0, 400, 1350, 2400), fn=_fox),
)


# 4. close-up: the fox and her glowing magic bead
def _bead(ts, t):
    by = 980 + sn(t * 1.8) * 22
    bead = (glow(1150, by, 220, "#9fffe0", .55) + f'<circle cx="1150" cy="{by:.0f}" r="42" fill="#d8fff0" stroke="#0d0f15" stroke-width="6"/>'
            f'<circle cx="1137" cy="{by - 14:.0f}" r="12" fill="#fff" stroke="none" opacity=".8"/>')
    return gumiho(900, 2300, 1.9, t, "fox", reveal=1.0, look=(1, 0)) + bead


SCENES["bead"] = dict(
    bg='<rect width="1350" height="2400" fill="#060a12"/>' + glow(675, 1250, 900, "#1a3a4a", .5) + ridge(1700, "#0c1220", 7031, 400, 5),
    mid=ground(2000, "#10181c", 7032), fg=fog(2100, 300, "#a8bcd0", .25), glow='',
    actor=dict(box=(0, 700, 1350, 2400), fn=_bead),
)


# 5. the moonlit shadow gives her away: it has nine tails
def _shadow(ts, t):
    sh = (f'<g opacity=".78" transform="translate(900,2180) scale(-1.6,.34) rotate(0)">'
          + _tails(9, t, "#05070c", "#05070c", 1.0, 0, 0, 120, 360) +
          '<path d="M-40,0 Q-100,-360 -10,-560 L40,-560 Q130,-360 60,0Z" fill="#05070c"/><circle cx="10" cy="-610" r="60" fill="#05070c"/></g>')
    return (sh + gumiho(900, 2060, 1.3, t, "woman", reveal=0.0, hold="lantern", look=(-1, 0), flip=True)
            + human(260, 2330, 1.4, t, "point" if ts > 1.2 else "stand", look=(1, 0), **TRAV))


SCENES["shadow"] = dict(
    bg=sky("#05070f", "#1c2640") + stars(7041, 40, 800) + moon(1100, 420, 160) + mountains(7042),
    mid=ground(1800, "#1a2620", 7043) + road(1810, "#35353c", 700, 80, 700),
    fg=fog(2150, 250, "#a8bcd0", .25), glow='',
    actor=dict(box=(0, 700, 1350, 2400), fn=_shadow),
)


# 6. he runs down the road and never looks back; the fox stays on the hill
def _run(ts, t):
    return (gumiho(1030, 1700, .8, t, "fox", reveal=1.0, flip=True, look=(-1, 0))
            + human(200 + ts * 110, 2300, 1.5, t, "run", look=(1, 0), **TRAV))


SCENES["run"] = dict(
    bg=sky("#05070f", "#1c2640") + stars(7051, 40, 800) + mountains(7052) + hanok(260, 1790, .6),
    mid=ground(1800, "#16221c", 7053) + road(1810, "#2a2a2e", 780, 80, 640),
    fg=fog(1950, 450, "#a8bcd0", .4), glow=glow(260, 1650, 260, "#ffd98a", .2),
    actor=dict(box=(0, 1300, 1350, 2400), fn=_run),
)

# 7. the fox still waits on the misty road, her lantern glowing beside her
SCENES["end"] = dict(
    bg=sky("#05070f", "#1c2a42") + stars(7061, 60, 900) + moon(1000, 360, 110) + mountains(7062),
    mid=ground(1800, "#16221c", 7063) + road(1810, "#2a2a2e", 700, 80, 600) + stone_lantern(1100, 2060, 1.6),
    fg=fog(1750, 400, "#a8bcd0", .45) + fog(2150, 250, "#a8bcd0", .3), glow=glow(1100, 1850, 360, "#ffd98a", .3),
    actor=dict(box=(0, 1200, 1350, 2400), fn=lambda ts, t: gumiho(560, 2250, 1.7, t, "fox", reveal=1.0, look=(sn(t * .6), 0))),
)
