"""Scenes for 064-maco-light-nl (North Carolina railroad ghost lantern). Animated: flagman Joe Baldwin (human rig with swinging lantern, ghost version), approaching train, travelers."""
import math
from toon import *

SCENES = {}
sn = math.sin
JOE = dict(coat="#3a4a6a", pants="#2a2a34", hair="#5a3a22", skin="#e2c29a", hat=True)
TRAV = [dict(coat="#6a4a3a", pants="#3a3430", hair="#2a2018", skin="#d8b08a", hat=True), dict(coat="#5a3a5a", pants="#2a2a34", hair="#8a8a90", skin="#e2c29a", longhair=True)]


def nightsky(seed, a="#080c1a", b="#26324a"):
    return sky(a, b) + stars(seed, 50, 900)


def ghostly(svg, a=.6):
    return f'<g opacity="{a}">{svg}</g>'


def depot(x, y, s=1.0, lit="#f3c555"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-260" y="-250" width="520" height="250" fill="#6a4a3a"/>'
            f'<path d="M-310,-240 L-250,-340 H250 L310,-240Z" fill="#3a2a24"/><rect x="-200" y="-190" width="90" height="90" fill="{lit}"/>'
            f'<path d="M-155,-190 V-100 M-200,-145 H-110" stroke-width="4"/><rect x="80" y="-180" width="100" height="180" fill="#2a1c14"/>'
            f'<rect x="-220" y="-420" width="300" height="70" rx="8" fill="#e4d8b4"/><text x="-70" y="-368" font-size="44" font-weight="bold" text-anchor="middle" fill="#2a1c14" stroke="none" font-family="DejaVu Sans">MACO</text></g>')


def railcar(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-300" y="-300" width="600" height="250" fill="#7a2a2a"/><rect x="-320" y="-320" width="640" height="30" fill="#2a1c14"/>'
            f'<rect x="-240" y="-250" width="90" height="90" fill="#f3c555"/><rect x="-60" y="-250" width="90" height="90" fill="#f3c555"/><rect x="120" y="-250" width="90" height="90" fill="#f3c555"/>'
            f'<circle cx="-200" cy="-30" r="44" fill="#2a2a34"/><circle cx="200" cy="-30" r="44" fill="#2a2a34"/></g>')


def poles(y, n=4):
    return "".join(f'<g {OUT}><rect x="{150 + k * 330 - 12}" y="{y - 700}" width="24" height="700" fill="#3a2c22"/><rect x="{150 + k * 330 - 90}" y="{y - 700}" width="180" height="20" fill="#3a2c22"/></g>' for k in range(n))


# 1. night tracks into the pines, a ghost lantern floats along the rails
SCENES["tracks"] = dict(
    bg=nightsky(6401) + moon(1000, 460, 90) + pineline(1560, "#0c1618", 6402, 400, 700),
    mid=ground(1560, "#1c241e", 6403) + rails(1560, 2400, 675, 60, 640),
    fg=fog(1650, 450, "#8aa0b8", .35),
    glow='',
    actor=dict(box=(0, 1300, 1350, 2400), fn=lambda ts, t: orb(675 + sn(t * .9) * 150, 1900 - ts * 10, 1.5, t, "float", "#ffcc80", 1)),
)

# 2. 1867: Joe walks to the stopped car with his lantern, the car sits loose on the line
SCENES["depot"] = dict(
    bg=nightsky(6411) + treeline(1750, "#101c1c", 6412, 260, 480),
    mid=ground(1900, "#241e18", 6413) + depot(260, 1960, 1.0) + railcar(960, 2060, .9) + f'<path d="M-20,2090 H1400" stroke="#8a8f9a" stroke-width="12"/>',
    fg=fog(1900, 300, "#8aa0b8", .25),
    glow=glow(700, 1900, 600, "#ffb860", .15),
    actor=dict(box=(0, 1300, 1350, 2400), fn=lambda ts, t: human(300 + min(ts, 4) * 100, 2340, 1.25, t, "walk" if ts < 4 else "scared", expr="calm" if ts < 4 else "scared", look=(1, 0), hold="lantern", **JOE)),
)

# 3. the other train races closer, Joe waves the lantern
SCENES["train"] = dict(
    bg=nightsky(6421, "#06091a", "#242c48") + pineline(1500, "#0a1214", 6422, 400, 700),
    mid=ground(1500, "#1a201c", 6423) + rails(1500, 2400, 675, 60, 620),
    fg='',
    glow='',
    actor=dict(box=(0, 600, 1350, 2400), fn=lambda ts, t: (
        engine_front(675, 1560 + min(ts, 5) * 70, .35 + min(ts, 5) * .12, t, 1.0)
        + human(675, 2400, 1.0, t, "scared", expr="shocked", look=(0, -1), hold="lantern", back=False, **JOE))),
)

# 4. the ghost of Joe with the lantern, translucent, searching along the tracks
SCENES["glow"] = dict(
    bg=nightsky(6431) + moon(260, 520, 90) + pineline(1560, "#0c1618", 6432, 400, 700),
    mid=ground(1560, "#1c241e", 6433) + rails(1560, 2400, 675, 60, 640),
    fg=fog(1700, 500, "#8aa0b8", .4),
    glow=glow(675, 1900, 700, "#ffcc80", .2),
    actor=dict(box=(0, 1200, 1350, 2400), fn=lambda ts, t: ghostly(human(675 + sn(t * .8) * 90, 2300, 1.15, t, "walk", expr="calm", look=(1, 0), hold="lantern", **JOE), .55 + .1 * sn(t * 2))),
)

# 5. travelers beside the tracks point at the swinging light
SCENES["travelers"] = dict(
    bg=nightsky(6441) + treeline(1700, "#101c1c", 6442, 260, 480),
    mid=ground(1850, "#1e241c", 6443) + rails(1850, 2400, 675, 50, 520) + poles(1900),
    fg=fog(1900, 300, "#8aa0b8", .25),
    glow='',
    actor=dict(box=(0, 1000, 1350, 2400), fn=lambda ts, t: (
        orb(1000 + sn(t * 1.2) * 90, 1650 + sn(t * 1.7) * 40, 1.1, t, "flicker", "#ff6a50" if int(t) % 2 == 0 else "#ffe9a8", 2)
        + human(330, 2330, 1.2, t, "point", expr="shocked", look=(1, -.3), **TRAV[0])
        + human(560, 2340, 1.1, t, "scared", expr="scared", look=(1, -.3), **TRAV[1]))),
)

# 6. the tracks are gone: empty bed, a far light still swings
SCENES["end"] = dict(
    bg=nightsky(6451, "#04060e", "#1a2238") + moon(900, 500, 100) + pineline(1700, "#0a1214", 6452, 420, 720),
    mid=ground(1700, "#161c18", 6453) + '<path d="M600,1700 L260,2400 L1100,2400 L700,1700Z" fill="#3a3024" stroke="#0d0f15" stroke-width="6"/>',
    fg=fog(1850, 450, "#8aa0b8", .4),
    glow=glow(675, 1750, 500, "#ffcc80", .12),
    actor=dict(box=(100, 1200, 1250, 2300), fn=lambda ts, t: orb(675 + sn(t * .7) * 70, 1850, .8 + ts * .03, t, "float", "#ffcc80", 3)),
)
