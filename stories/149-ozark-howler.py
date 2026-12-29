"""Scenes for 149-ozark-howler. Animated: the Ozark Howler (new rig: walks, prowls, rears up and howls) and the lone hunter (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
HUNT = dict(coat="#6a4a2c", pants="#2a2a30", hat=True, beard="#4a3a2a")
NIGHT = lambda sd=5: sky("#070d1a", "#2a3a52") + stars(sd, 50, 800)
WOODS = lambda: pineline(1500, "#0b1613", 4, 500, 820, 120) + pineline(1650, "#0e1d19", 8, 420, 700, 100)


def _eyes(x, y, t, s=1.0, ph=0.0):
    b = 0.15 if ((t + ph) % 4.1) < .14 else 1.0
    return "".join(f'<g transform="translate({x + d * 44 * s},{y})"><circle r="{44 * s}" fill="#ff3b2a" opacity=".25"/><ellipse rx="{15 * s}" ry="{12 * s * b:.1f}" fill="#ff3b2a"/></g>' for d in (-1, 1))


# 1. a howl from the ridge
def _ridge(ts, t):
    return howler(560, 1780, 1.6, t, "howl")


SCENES["ridge"] = dict(bg=NIGHT(3) + moon(900, 700, 190, "#e8e4d0") + hill_night(1500, "#0d1a18", 3, 300) + hill_night(1650, "#0b1613", 7, 220),
                       mid=ground(1950, "#0b1613", 3), fg=fog(1650, 350, "#6a8090", .3), glow=glow(900, 700, 800, "#e8e4d0", .15),
                       actor=dict(box=(100, 900, 1250, 1850), fn=_ridge))


# 2. close-up of the face with glowing eyes
def _face(ts, t):
    return howler(675, 1200, 2.5, t, "face", look=(sn(t * .6), 0))


SCENES["face"] = dict(bg=sky("#050a10", "#1a2a28") + pineline(1900, "#0b1613", 6, 500, 800, 130), mid="", fg="",
                      glow=glow(675, 1200, 700, "#ff3b2a", .2), actor=dict(box=(0, 300, 1350, 2100), fn=_face))


# 3. a hunter walks the foggy woods; red eyes far behind
def _walk(ts, t):
    o = _eyes(1000, 1780, t, .8)
    o += human(100 + ts * 80, 2330, 1.45, t, "walk", hold="lantern", expr="calm", look=(1, 0), **HUNT)
    return o


SCENES["walk"] = dict(bg=NIGHT(9) + WOODS(), mid=ground(1900, "#16221c", 4) + grass(2000, "#1a2c22", 3, 14),
                      fg=trunk(-60, 230, "#0a110f", 40) + trunk(1200, 240, "#0a110f", -50) + fog(2000, 300, "#7fa090", .3),
                      glow=glow(500, 1950, 500, "#ffcf6a", .12), actor=dict(box=(0, 1600, 1350, 2400), fn=_walk))


# 4. lantern up, two eyes stare back
def _stare(ts, t):
    o = howler(1010, 2160, 1.15, t, "prowl", flip=True, look=(-1, 0))
    o += human(380, 2340, 1.7, t, "scared" if ts > 1.2 else "stand", expr="shocked", look=(1, 0), hold="lantern", **HUNT)
    return o


SCENES["stare"] = dict(bg=NIGHT(14) + WOODS(), mid=ground(2100, "#16221c", 7), fg=trunk(560, 200, "#0a110f", -20) + fog(2000, 300, "#7fa090", .25),
                       glow=glow(400, 1900, 500, "#ffcf6a", .14), actor=dict(box=(0, 1000, 1350, 2400), fn=_stare))


# 5. the hunter runs, the Howler lopes behind
def _chase(ts, t):
    hx = 420 + ts * 130
    o = howler(hx - 440 + ts * 40, 2290, 1.2, t * 1.6, "walk")
    o += human(hx, 2335, 1.5, t, "run", hold="lantern", expr="scared", look=(1, 0), **HUNT)
    return o


SCENES["chase"] = dict(bg=NIGHT(21) + WOODS(), mid=ground(2150, "#16221c", 9),
                       fg=trunk(-80, 220, "#0a110f", 50) + trunk(1230, 220, "#0a110f", -40) + fog(2000, 300, "#7fa090", .3),
                       glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_chase))


# 6. dawn: huge tracks in the mud
def _tracks(ts, t):
    return human(420, 2340, 1.6, t, "point", expr="shocked", look=(1, .5), **HUNT)


def _paws(x0, y0, n=6):
    s = ""
    for k in range(n):
        x, y = x0 + k * 190, y0 + (k % 2) * 70
        s += (f'<g transform="translate({x},{y})" {OUT}><ellipse rx="70" ry="50" fill="#1c140e"/>'
              + "".join(f'<ellipse cx="{dx}" cy="-62" rx="18" ry="26" fill="#1c140e"/>' for dx in (-46, -16, 16, 46)) + '</g>')
    return s


SCENES["tracks"] = dict(bg=sky("#2a2a50", "#e8a070") + stars(3, 10, 500) + pineline(1650, "#1a2a28", 5, 480, 760, 120),
                        mid=ground(1900, "#4a3a2a", 5) + _paws(560, 2130, 4) + fog(1900, 300, "#f0c8a0", .2), fg="",
                        glow=glow(675, 1650, 900, "#ffd090", .3), actor=dict(box=(100, 1500, 800, 2400), fn=_tracks))


# 7. the howl again from the ridge, far away
def _end(ts, t):
    return howler(800, 1700, .7, t, "howl", flip=True)


SCENES["end"] = dict(bg=NIGHT(33) + moon(450, 620, 170, "#e8e4d0") + hill_night(1500, "#0d1a18", 11, 300) + hill_night(1700, "#0b1613", 5, 220),
                     mid=ground(1990, "#0b1613", 3), fg=fog(1700, 350, "#6a8090", .3), glow=glow(450, 620, 800, "#e8e4d0", .15),
                     actor=dict(box=(300, 1000, 1250, 1800), fn=_end))
