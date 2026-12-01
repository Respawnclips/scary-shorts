"""Scenes for 067-ankou (Breton death-cart folklore). Animated: the Ankou (new ankou() rig: stand, walk, raise, turn, face), the creaking cart (wcart), villagers (human rig), a ghost."""
import math
from toon import *

SCENES = {}
sn = math.sin
VIL = dict(coat="#5a4a6a", pants="#2a2a34", hair="#6a5a4a", skin="#e2c29a", hat=True)
VIL2 = dict(coat="#6a3a3a", pants="#2a2a34", hair="#2a1c14", skin="#e2c29a", longhair=True)


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def cottage(x, y, s=1.0, lit="#f3c555"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-260" y="-300" width="520" height="300" fill="#6a6a72"/>'
            '<path d="M-310,-290 L-200,-470 H200 L310,-290Z" fill="#6a5a3a"/>'
            f'<rect x="-190" y="-220" width="110" height="120" fill="{lit}"/><path d="M-135,-220 V-100 M-190,-160 H-80" stroke-width="5"/><rect x="60" y="-230" width="120" height="230" fill="#3a2a22"/>'
            '<g fill="none" stroke-width="3" opacity=".5"><path d="M-240,-260 h60 M-60,-280 h80 M200,-250 h50 M-240,-40 h70 M-20,-50 h70 M-120,-20 h50"/></g></g>')


def stonewall(y, col="#4a4a52", n=12):
    g = f'<g {OUT}>'
    for k in range(n):
        g += f'<rect x="{-30 + k * 125}" y="{y - 90 - (k % 3) * 12}" width="130" height="{90 + (k % 3) * 12}" rx="14" fill="{col}"/>'
    return g + '</g>'


# 1. a lonely Breton lane at night; a villager stops to listen
SCENES["lane"] = dict(
    bg=sky("#05070f", "#1c2640") + stars(6701, 40, 900) + moon(1050, 420, 110) + hill_night(1450, "#10181c", 6702, 220) + cottage(330, 1650, 1.2),
    mid=ground(1650, "#1c241e", 6703) + road(1660, "#2a2a30", 760, 70, 640) + stonewall(1760, "#3e3e46"),
    fg=fog(1750, 450, "#8aa0b8", .35), glow=glow(330, 1450, 450, "#ffcf70", .25),
    actor=dict(box=(0, 1500, 1350, 2400),
               fn=lambda ts, t: human(860, 2280, 1.5, t, "stand", expr="scared" if ts > 1.8 else "calm", look=(-1, 0), hold="lantern", **VIL)),
)

# 2. the cart rolls through the fog with the Ankou walking at its head
SCENES["cart"] = dict(
    bg=sky("#04060d", "#18223a") + stars(6711, 30, 800) + moon(250, 380, 100) + pineline(1550, "#0a1214", 6712, 380, 640),
    mid=ground(1750, "#161c1a", 6713) + road(1760, "#25252c", 675, 60, 700),
    fg=fog(2000, 500, "#8aa0b8", .45) + fog(1500, 300, "#8aa0b8", .25), glow='',
    actor=dict(box=(0, 1200, 1350, 2400),
               fn=lambda ts, t: wcart(200 + ts * 90, 2250, 1.1, t, 1.0) + ankou(200 + ts * 90 + 640, 2290, 1.15, t, "walk", look=(1, 0))),
)

# 3. close-up: the Ankou's skull under the wide hat swings to face you
SCENES["skull"] = dict(
    bg='<rect width="1350" height="2400" fill="#05070a"/>' + glow(675, 1300, 1000, "#10382c", .5),
    mid='', glow=glow(675, 1450, 500, "#9fe8c8", .1),
    fg='<g stroke="#0d0f15" stroke-width="6"><path d="M1400,300 Q900,320 700,700 Q1000,560 1400,520Z" fill="#aab4c0"/></g>',
    actor=dict(box=(0, 700, 1350, 2100), fn=lambda ts, t: ankou(675, 1500, 3.8, t, "turn", face_only=True, look=(sn(t * .8), 0))),
)


# 4. the graveyard: the newest ghost walks up and takes the Ankou's place
def _grave(ts, t):
    gh = ghostman(1150 - ease(ts / 4.5) * 380, 2260, 1.35, t, "walk" if ts < 4.5 else "stand", flip=True, alpha=.55, look=(-1, 0))
    return ankou(420, 2290, 1.25, t, "stand", look=(1, 0)) + gh


SCENES["grave"] = dict(
    bg=sky("#05070f", "#1c2640") + stars(6721, 36, 800) + moon(1100, 380, 100) + church(950, 1560, .9) + treeline(1500, "#0c1418", 6722, 200, 360),
    mid=ground(1560, "#1a221c", 6723) + "".join(gravestone(150 + k * 270, 1750 + (k % 2) * 90, 1.0 + (k % 2) * .4) for k in range(5)) + stonewall(1620, "#35353d"),
    fg=fog(1900, 500, "#8aa0b8", .4), glow=glow(950, 1250, 400, "#f3c555", .12),
    actor=dict(box=(0, 1200, 1350, 2400), fn=_grave),
)


# 5. the cart stops at a cottage door; the Ankou raises his scythe toward the window
def _halt(ts, t):
    u = ease(ts / 3.0)
    cx = 1950 - 800 * u
    moving = ts < 3.0
    return (wcart(cx, 2250, 1.1, t, 1.0 if moving else 0.0, flip=True)
            + ankou(cx - 640, 2290, 1.15, t, "walk" if moving else "raise", flip=True, look=(-1, 0)))


SCENES["halt"] = dict(
    bg=sky("#05070f", "#1c2640") + stars(6731, 30, 700) + hill_night(1450, "#10181c", 6732, 200) + cottage(330, 1800, 1.25, "#ffd98a"),
    mid=ground(1800, "#1c241e", 6733) + road(1810, "#2a2a30", 760, 70, 640),
    fg=fog(2000, 450, "#8aa0b8", .4), glow=glow(260, 1560, 420, "#ffcf70", .3),
    actor=dict(box=(0, 1300, 1350, 2400), fn=_halt),
)


# 6. inside: a villager cowers while the Ankou's skull waits behind the window
def _window(ts, t):
    ank = ankou(1015, 1120, 2.0, t, "stand", face_only=True, look=(-.6, 0))
    vil = human(330, 2270, 1.5, t, "scared", look=(1, 0), **VIL2)
    return ank + vil


SCENES["window"] = dict(
    bg='<rect width="1350" height="2400" fill="#2a1c1c"/><rect y="1900" width="1350" height="500" fill="#3a2a22"/>'
       + f'<g {OUT}><rect x="740" y="640" width="520" height="720" fill="#0a1020"/></g>' + glow(1000, 1000, 400, "#9fe8c8", .15),
    mid=f'<g {OUT}><rect x="560" y="1700" width="140" height="200" fill="#6a4a30"/><rect x="600" y="1640" width="60" height="70" fill="#f3c555"/></g>' + glow(630, 1650, 300, "#ffcf70", .3),
    fg=f'<g {OUT} fill="none"><rect x="740" y="640" width="520" height="720" stroke-width="22" stroke="#4a3a2a"/><path d="M1000,640 V1360 M740,1000 H1260" stroke-width="16" stroke="#4a3a2a"/></g>'
       + '<g opacity=".4"><rect x="740" y="1380" width="520" height="40" fill="#000"/></g>',
    glow='', actor=dict(box=(0, 600, 1350, 2400), fn=_window),
)


# 7. the creaking wheel, and the Ankou's eyes in the fog
def _end(ts, t):
    return (ankou(930, 1220, 2.4, t, "turn", face_only=True, look=(-.4, 0))
            + wcart(120, 2330, 2.3, t, .6, lantern=False))


SCENES["end"] = dict(
    bg='<rect width="1350" height="2400" fill="#04060a"/>' + glow(930, 1220, 900, "#0f3a2c", .5),
    mid='', fg=fog(1800, 700, "#8aa0b8", .22), glow='',
    actor=dict(box=(0, 600, 1350, 2400), fn=_end),
)
