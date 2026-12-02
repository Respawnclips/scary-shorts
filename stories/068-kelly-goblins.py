"""Scenes for 068-kelly-goblins (Kelly-Hopkinsville encounter, Kentucky 1955). Animated: the silvery little men (new visitor() rig: stand, hover, walk, peek), the farm family (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
DAD = dict(coat="#4a6a8a", pants="#3a3a46", hair="#3a2c22", skin="#e2c29a", hat=True)
MOM = dict(coat="#8a4a5a", pants="#3a3a46", hair="#4a2c1c", skin="#e2c29a", longhair=True)
KID = dict(coat="#6a7a4a", pants="#2a2a34", hair="#c8a45a", skin="#e2c29a")


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def owl(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><ellipse cx="0" cy="0" rx="60" ry="80" fill="#6a5a46"/>'
            '<path d="M-48,-60 L-58,-110 L-14,-76Z M48,-60 L58,-110 L14,-76Z" fill="#6a5a46"/>'
            '<circle cx="-24" cy="-30" r="22" fill="#ffd84a"/><circle cx="24" cy="-30" r="22" fill="#ffd84a"/>'
            '<circle cx="-24" cy="-30" r="8" fill="#0d0f15" stroke="none"/><circle cx="24" cy="-30" r="8" fill="#0d0f15" stroke="none"/>'
            '<path d="M-8,-8 L0,12 L8,-8Z" fill="#c8883a"/></g>')


def hay(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-120,0 Q-130,-110 -70,-150 Q0,-180 70,-150 Q130,-110 120,0Z" fill="#a89150"/>'
            '<path d="M-80,-40 q40,-20 80,0 M-60,-100 q60,-24 120,0" fill="none" stroke-width="3" opacity=".5"/></g>')


# 1. a warm August night on a Kentucky farm: a glowing object drifts down while the father points
SCENES["farm"] = dict(
    bg=sky("#060a16", "#27345a") + stars(6801, 60, 1000) + moon(1040, 380, 100) + hill_night(1480, "#0f1a1e", 6802, 200) + farmhouse(930, 1760, 1.15, "#ffd98a", "#8a7a66", "#3a2c28", False),
    mid=ground(1760, "#1d2a1f", 6803) + fence(1900, "#4a3a2e") + hay(210, 1930, 1.2),
    fg=fog(2000, 300, "#8aa0b8", .2), glow=glow(930, 1560, 380, "#ffcf70", .22),
    actor=dict(box=(0, 0, 1350, 2400),
               fn=lambda ts, t: orb(640, 520 + ease(ts / 5.0) * 520, 1.8, t, "float", "#c8ffe0") + human(300, 2300, 1.5, t, "point", look=(1, -.4), **DAD)),
)

# 2. the first little man shuffles out of the dark gully toward the farmhouse
SCENES["gully"] = dict(
    bg=sky("#05070f", "#1c2a3e") + stars(6811, 40, 900) + hill_night(1400, "#0d1618", 6812, 230) + farmhouse(240, 1620, .7, "#ffd98a", "#8a7a66", "#3a2c28", False),
    mid=ground(1650, "#17231b", 6813) + fence(1760, "#3a2c22") + bush(1100, 1760, 1.1, "#1c2e22"),
    fg=fog(1900, 400, "#8aa0b8", .35), glow=glow(240, 1450, 300, "#ffcf70", .2),
    actor=dict(box=(0, 1200, 1350, 2400), fn=lambda ts, t: visitor(1150 - ts * 130, 2250, 1.7, t, "walk", flip=True, look=(-1, 0))),
)

# 3. two of them float across the yard toward the house, arms stretched up
SCENES["hover"] = dict(
    bg=sky("#060a16", "#27345a") + stars(6821, 50, 900) + moon(300, 400, 100) + hill_night(1480, "#0f1a1e", 6822, 200) + farmhouse(900, 1740, 1.05, "#ffd98a", "#8a7a66", "#3a2c28", False),
    mid=ground(1740, "#1d2a1f", 6823) + hay(140, 1930, 1.1),
    fg=fog(2050, 300, "#8aa0b8", .22), glow=glow(900, 1560, 360, "#ffcf70", .22),
    actor=dict(box=(0, 1300, 1350, 2400), fn=lambda ts, t: visitor(300 + ts * 40, 1980, 1.0, t + 1.3, "hover", look=(1, 0)) + visitor(620 + ts * 50, 2300, 1.6, t, "hover", look=(1, 0))),
)


# 4. inside: the family cowers while a face floats in the window
def _window(ts, t):
    vis = visitor(1000, 1480, 2.3, t, "peek", look=(-.6, 0), peek=min(1.0, ts / 1.0))
    return vis + human(300, 2270, 1.5, t, "scared", look=(1, 0), **MOM) + human(720, 2330, 1.1, t, "scared", look=(1, 0), **KID)


SCENES["window"] = dict(
    bg='<rect width="1350" height="2400" fill="#33261c"/><rect y="1900" width="1350" height="500" fill="#4a3624"/>'
       + f'<g {OUT}><rect x="740" y="640" width="520" height="720" fill="#0a1020"/></g>' + glow(1000, 1000, 420, "#d8ffe0", .12),
    mid=f'<g {OUT}><rect x="540" y="1700" width="140" height="200" fill="#6a4a30"/><rect x="580" y="1640" width="60" height="70" fill="#f3c555"/></g>' + glow(610, 1650, 300, "#ffcf70", .3),
    fg=f'<g {OUT} fill="none"><rect x="740" y="640" width="520" height="720" stroke-width="22" stroke="#5a4430"/><path d="M1000,640 V1360 M740,1000 H1260" stroke-width="16" stroke="#5a4430"/></g>'
       + '<g opacity=".4"><rect x="740" y="1380" width="520" height="40" fill="#000"/></g>',
    glow='', actor=dict(box=(0, 600, 1350, 2400), fn=_window),
)

# 5. one lands on the roof while the father runs for the yard
def _roof(ts, t):
    return visitor(450, 1420, 1.3, t, "stand", look=(1, 0), tilt=-8) + human(1050, 2330, 1.4, t, "scared", look=(-1, -.3), **DAD)


SCENES["roof"] = dict(
    bg=sky("#05070f", "#1c2a3e") + stars(6831, 50, 900) + moon(1100, 360, 90) + treeline(1500, "#0c1418", 6832, 200, 360),
    mid=ground(1900, "#17231b", 6833) + farmhouse(675, 1950, 1.6, "#ffd98a", "#8a7a66", "#3a2c28", False),
    fg=fog(2100, 300, "#8aa0b8", .25), glow=glow(675, 1650, 500, "#ffcf70", .18),
    actor=dict(box=(0, 700, 1350, 2400), fn=_roof),
)


# 6. the family races down the dark road toward town; two little men watch from the field
def _flee(ts, t):
    x = 520 + ts * 70
    return (visitor(1150, 1850, .9, t, "stand", flip=True, look=(-1, 0))
            + human(x, 2300, 1.5, t, "run", look=(1, 0), **DAD) + human(x - 230, 2330, 1.3, t, "run", look=(1, 0), **MOM))


SCENES["flee"] = dict(
    bg=sky("#05070f", "#1c2a3e") + stars(6841, 40, 800) + hill_night(1400, "#0d1618", 6842, 200) + hotel(980, 1560, .6, "#f3c555", "#5a4a42", "#2d2623", 4, 3, 6843) + church(260, 1580, .5),
    mid=ground(1600, "#17231b", 6844) + road(1610, "#2a2a30", 675, 60, 680),
    fg=fog(1900, 400, "#8aa0b8", .3), glow=glow(980, 1380, 300, "#ffcf70", .2),
    actor=dict(box=(0, 1500, 1350, 2400), fn=_flee),
)

# 7. close-up: huge yellow eyes in the dark ... and an owl in the tree?
SCENES["end"] = dict(
    bg='<rect width="1350" height="2400" fill="#04060a"/>' + glow(675, 1250, 900, "#4a4a1a", .35) + bare_tree(1150, 1000, 700, "#161d28", 6851) + owl(1060, 760, 1.0),
    mid='', fg=fog(1900, 600, "#8aa0b8", .2), glow='',
    actor=dict(box=(0, 150, 1350, 2000), fn=lambda ts, t: visitor(560, 1700, 3.6, t, "peek", look=(sn(t * .7), 0), peek=1.0)),
)
