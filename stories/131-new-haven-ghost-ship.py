"""Scenes for 131-new-haven-ghost-ship (New Haven Colony, 1646-47). Animated: the ghost galleon (sails, rolls, fades to smoke),
colonists (human rig: wave, chop, scared, reach, back), the minister."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def pier(y=2060, col="#4a3626"):
    o = f'<rect x="-20" y="{y}" width="1400" height="{2420 - y}" fill="{col}" {OUT}/>'
    for x in range(-20, 1400, 150):
        o += f'<path d="M{x},{y} V2420" stroke="#1c140e" stroke-width="5" opacity=".6"/>'
    for x in (60, 1280):
        o += f'<rect x="{x - 24}" y="{y - 170}" width="48" height="190" fill="#3a2a1c" {OUT}/>'
    return o


def smoke(ts, x, y, n=9, col="#7a8a86"):
    o = '<g stroke="none">'
    for i in range(n):
        u = cl(ts / 3.0 - i * .04)
        o += f'<circle cx="{x + (i - n / 2) * 52 + sn(i * 2.1) * 30:.0f}" cy="{y - u * 260 - (i % 3) * 40:.0f}" r="{40 + 90 * u:.0f}" fill="{col}" opacity="{.75 * u * (1 - u * .4):.2f}"/>'
    return o + '</g>'


# 1. 1647: the lost ship sails back into the harbor
def _dock(ts, t):
    o = galleon(860 - ts * 22, 1780, .56, t, ghost=True, flip=True, alpha=.88)
    o += human(330, 2290, 1.55, t, "scared", coat="#5a4a3a", pants="#2a2a34", hat=True, hair="#3a2a20", expr="shocked", hold="lantern", look=(1, -.2))
    return o


SCENES["dock"] = dict(bg=sky("#0a1630", "#3a5a6a") + stars(5, 70, 1000) + moon(300, 420, 100) + pineline(1380, "#0e1c1c", 3, 200, 380, 110),
                      mid=waves(1700, "#1c3a4a", 7, 5, 30), fg=pier(2090), glow=glow(1000, 1700, 500, "#7fffc8", .18),
                      actor=dict(box=(0, 1000, 1350, 2400), fn=_dock))


# 2. the colony's finest ship leaves in winter
def _depart(ts, t):
    o = galleon(620 + ts * 26, 1730, .62, t, ghost=False)
    o += snow_particles(t, 45, 6, h=2400)
    o += human(260, 2290, 1.6, t, "wave", coat="#7a3a3a", pants="#2a2a34", hat=True, hair="#3a2a20", look=(1, -.3))
    o += human(560, 2310, 1.4, t + 1, "wave", coat="#3a5a7a", pants="#2a2a34", skirt="#5a7a9a", longhair=True, hair="#6a4020", look=(1, -.3), expr="calm")
    return o


SCENES["depart"] = dict(bg=sky("#8a9ab0", "#e0d4c0") + glow(900, 1300, 600, "#fff0c8", .5) + pineline(1450, "#4a5a5a", 4, 160, 300, 100),
                        mid=waves(1700, "#5a7a92", 9, 5, 26, "#2a3a4a"), fg=pier(2120, "#6a5a48") + snow(2400), glow="",
                        actor=dict(box=(0, 900, 1350, 2400), fn=_depart))


# 3. sawing through the ice
def _ice(ts, t):
    o = galleon(980, 1650, .5, t, ghost=False, roll=.15)
    o += human(330, 2150, 1.6, t, "chop", hold="hatchet", coat="#6a4a3a", pants="#2a2a34", hat=True, hair="#3a2a20", look=(1, .3))
    o += human(850, 2300, 1.7, t + .8, "chop", hold="hatchet", coat="#3a5a4a", pants="#2a2a34", hat=True, hair="#c8c0b0", flip=True, look=(-1, .3))
    return o


SCENES["ice"] = dict(bg=sky("#6a7a92", "#c8d4e0") + glow(500, 1100, 600, "#fff", .35) + pineline(1400, "#3a4a52", 6, 180, 320, 100),
                     mid=icefield(1560, 5), fg=snow(2400), glow="", actor=dict(box=(0, 1000, 1350, 2400), fn=_ice))


# 4. the minister prays at the shore; months pass
def _pray(ts, t):
    o = human(840, 2300, 1.85, t, "reach", coat="#1c1c26", pants="#1c1c26", hat=True, hair="#d8d4cc", beard="#d8d4cc", flip=True, look=(-1, -.2), expr="calm")
    o += human(230, 2330, 1.5, t + 2, "stand", coat="#5a4a6a", pants="#2a2a34", skirt="#7a6a8a", longhair=True, hair="#3a2a20", look=(1, -.1), expr="scared")
    return o


SCENES["prayer"] = dict(bg=sky("#2a2a50", "#e0905a") + glow(300, 1500, 700, "#ffb060", .5) + church(1000, 1450, .6) + pineline(1450, "#1c2430", 8, 200, 380, 110),
                        mid=waves(1650, "#3a4a6a", 4, 6, 28), fg=ground(2150, "#2a2a22") + grass(2390, "#1c2a1c", 30, 16), glow="",
                        actor=dict(box=(0, 1300, 1350, 2400), fn=_pray))


# 5. the thunderstorm and the phantom ship
def _storm(ts, t):
    o = galleon(1050 - ts * 60, 1790, .72, t, ghost=True, flip=True, alpha=min(1.0, ts / 1.0) * .92)
    o += human(260, 2310, 1.55, t, "scared", coat="#5a4a3a", pants="#2a2a34", hat=True, hair="#3a2a20", expr="shocked", look=(1, -.3))
    o += human(560, 2330, 1.35, t + 1, "scared", coat="#3a5a7a", pants="#2a2a34", skirt="#5a7a9a", longhair=True, hair="#6a4020", expr="scared", look=(1, -.3))
    return o


SCENES["storm"] = dict(bg=sky("#10142a", "#3a4a62") + clouds(4, "#0a0d1c", 9, 800, .95) + bolt(260, 180, 1.0), mid=waves(1700, "#1c3048", 11, 6, 40),
                       fg=ground(2200, "#1c1c1a") + grass(2390, "#10201a", 30, 16), glow=glow(800, 1700, 600, "#7fffc8", .2),
                       actor=dict(box=(0, 900, 1350, 2400), fn=_storm))


# 6. it fades from mast to hull and only smoke remains
def _vanish(ts, t):
    k = ease(ts / 3.2)
    o = galleon(700, 1790, .72, t, ghost=True, flip=True, alpha=max(0.0, .9 * (1 - k)), roll=1 + k * 2)
    o += smoke(ts, 700, 1800)
    o += human(300, 2320, 1.7, t, "back", coat="#5a4a3a", pants="#2a2a34", hat=True, hair="#3a2a20", back=True)
    return o


SCENES["vanish"] = dict(bg=sky("#1a1c32", "#4a5a6a") + clouds(8, "#10132a", 7, 700, .8), mid=waves(1700, "#1c3048", 12, 6, 30),
                        fg=ground(2200, "#1c1c1a") + grass(2390, "#10201a", 30, 16), glow=glow(700, 1700, 560, "#7fffc8", .15),
                        actor=dict(box=(0, 1100, 1350, 2400), fn=_vanish))


# 7. the minister's answer
def _end(ts, t):
    o = human(520, 2310, 1.85, t, "point" if ts > 1 else "stand", coat="#1c1c26", pants="#1c1c26", hat=True, hair="#d8d4cc", beard="#d8d4cc", look=(1, -.4), expr="calm")
    o += f'<g opacity="{.35 + .15 * sn(t):.2f}" stroke="none">' + "".join(f'<circle cx="{980 + 60 * i + 20 * sn(t * .6 + i):.0f}" cy="{1620 - 40 * i:.0f}" r="{70 - i * 8}" fill="#9ab0aa"/>' for i in range(5)) + '</g>'
    return o


SCENES["end"] = dict(bg=sky("#0a1230", "#2a4258") + stars(9, 100, 1100) + moon(950, 480, 110) + pineline(1450, "#0c1a1a", 5, 200, 380, 110),
                     mid=waves(1650, "#17304a", 13, 6, 22), fg=ground(2200, "#1c1c1a") + grass(2390, "#10201a", 30, 16), glow="",
                     actor=dict(box=(0, 1300, 1350, 2400), fn=_end))
