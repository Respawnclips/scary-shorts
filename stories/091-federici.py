"""Scenes for 091-federici (theatre ghost, Melbourne 1888). Animated: Federici as Mephistopheles and as a ghost in evening dress (human rig with cape/costume)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
RED = dict(coat="#b81e2c", pants="#7a121c", skin="#e8c4a0", hair="#14101a", mustache="#14101a", goatee="#14101a", cape="#7a0e1a", feather="#ff7a2a")
EVE = dict(coat="#1c2030", pants="#14161f", skin="#cfe4e8", hair="#8a929c", mustache="#6a727c", shirt="#eef6f8")


def ghostly(svg, a=.78):
    return f'<g opacity="{a:.2f}">{svg}</g>'


def seat(x, y, s=1.0, col="#8a1e28"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-120,0 V-190 Q-120,-270 0,-274 Q120,-270 120,-190 V0Z" fill="{col}"/>'
            '<path d="M-82,-30 V-180 Q-80,-224 0,-228 Q80,-224 82,-180 V-30" fill="none" stroke="#b8404a" stroke-width="9"/>'
            '<rect x="-148" y="-70" width="34" height="130" rx="12" fill="#c9a24a"/><rect x="114" y="-70" width="34" height="130" rx="12" fill="#c9a24a"/>'
            '<rect x="-128" y="-14" width="256" height="74" rx="20" fill="#6a1420"/></g>')


def seatrow(y, s, x0=-20, n=6, step=290, col="#8a1e28", skip=()):
    return "".join(seat(x0 + i * step * s, y, s, col) for i in range(n) if i not in skip)


def curtains(top=True):
    o = ""
    for side in (0, 1):
        for i in range(3):
            x = i * 76 if not side else 1350 - i * 76
            d = 1 if not side else -1
            o += f'<path d="M{x - d * 20},-20 Q{x + d * 110},700 {x + d * 40},1400 Q{x - d * 10},1900 {x + d * 80},2420 H{x - d * 20}Z" fill="{("#7a1420", "#8f1c28", "#a02430")[2 - i]}" {OUT}/>'
    if top:
        o += '<path d="M-20,-20 H1370 V420 ' + " ".join(f"Q{1370 - 139 * i - 70},{600} {1370 - 139 * (i + 1)},420" for i in range(10)) + f' Z" fill="#8f1c28" {OUT}/>'
        o += '<path d="M-20,400 ' + " ".join(f"Q{-20 + 139 * i + 70},{580} {-20 + 139 * (i + 1)},400" for i in range(10)) + '" fill="none" stroke="#c9a24a" stroke-width="16"/>'
    return o


def stagefloor(y=1900):
    o = f'<rect x="-20" y="{y}" width="1390" height="{2420 - y}" fill="#7a5230" {OUT}/>'
    for x in range(-600, 2000, 170):
        o += f'<path d="M{675 + (x - 675) * .6:.0f},{y} L{x},2420" fill="none" stroke="#0d0f15" stroke-width="5" opacity=".6"/>'
    return o


def backdrop():
    return (sky("#2a0c1a", "#6a2430") + '<path d="M120,1900 V1100 Q220,900 330,1100 V760 L400,620 L470,760 V1200 H860 V880 Q960,700 1060,880 V1900Z" fill="#3a1624" stroke="#0d0f15" stroke-width="7"/>'
            + "".join(window(x, y, 60, 120, "#d87a3a") for x, y in ((370, 860), (580, 1320), (720, 1320), (930, 960))))


def footlights(y):
    return "".join(f'<path d="M{x - 44},{y} Q{x},{y - 70} {x + 44},{y}Z" fill="#2a2420" {OUT}/><ellipse cx="{x}" cy="{y - 8}" rx="26" ry="10" fill="#ffe7a0"/>' for x in range(150, 1300, 210))


# 0 seat: one empty seat in the dress circle; a pale man slowly appears in it
def _seat(ts, t):
    a = cl((ts - .6) / 1.8) * .8
    g = human(675, 2200, 1.9, t, "stand", look=(sn(t * .5), .1), **EVE)
    return ghostly(g, a + .04 * sn(t * 3) if a > 0 else 0)


_wall = ('<rect width="1350" height="2400" fill="#1e0e18"/>'
         + "".join(f'<path d="M{x},900 V420 Q{x + 150},240 {x + 300},420 V900Z" fill="#33141f" stroke="#c9a24a" stroke-width="14"/>' for x in (60, 525, 990))
         + '<rect x="-20" y="900" width="1390" height="70" fill="#c9a24a" stroke="#0d0f15" stroke-width="7"/>')
SCENES["seat"] = dict(bg=_wall + seatrow(1470, .8, 100, 6, 280, "#5a121c"),
                      mid=seat(675, 1960, 1.65),
                      fg=seat(140, 2050, 1.65) + seat(1210, 2050, 1.65)
                         + f'<rect x="-20" y="2020" width="1390" height="420" fill="#5a121c" {OUT}/><rect x="-20" y="2010" width="1390" height="60" fill="#c9a24a" {OUT}/>'
                         + "".join(f'<circle cx="{x}" cy="2180" r="60" fill="none" stroke="#c9a24a" stroke-width="14"/>' for x in range(80, 1350, 240)),
                      glow=glow(675, 1500, 500, "#bfe8ff", .22), actor=dict(box=(300, 1150, 1050, 2050), fn=_seat))


# 1 marquee: the Princess Theatre at night, the singer arrives at the doors
def _marq(ts, t):
    x = min(600, 120 + ts * 220)
    return human(x, 2200, 1.45, t, "walk" if x < 600 else "wave", coat="#2a2f44", pants="#1c1e28", hair="#14101a", mustache="#14101a",
                 goatee="#14101a", cape="#14121c", hat=True, look=(1 if x < 600 else 0, 0))


def _facade():
    o = f'<rect x="150" y="760" width="1050" height="1100" fill="#b8a488" {OUT}/>'
    for x in (150, 545, 940):
        o += f'<path d="M{x},760 Q{x},560 {x + 130},520 Q{x + 260},560 {x + 260},760Z" fill="#4a4a5a" {OUT}/><path d="M{x + 130},520 V430" stroke="#0d0f15" stroke-width="12"/><circle cx="{x + 130}" cy="420" r="18" fill="#c9a24a" {OUT}/>'
        for k in range(2):
            o += f'<path d="M{x + 40 + k * 100},1120 V920 Q{x + 80 + k * 100},850 {x + 120 + k * 100},920 V1120Z" fill="#f3c555" {OUT}/>'
    o += f'<rect x="130" y="750" width="1090" height="40" fill="#8a7860" {OUT}/><rect x="130" y="1150" width="1090" height="40" fill="#8a7860" {OUT}/>'
    o += (f'<rect x="230" y="1215" width="890" height="130" fill="#3a1420" {OUT}/>'
          '<text x="675" y="1305" font-size="70" font-weight="bold" fill="#ffd870" text-anchor="middle" stroke="none">PRINCESS THEATRE</text>')
    for x in (230, 555, 880):
        o += f'<path d="M{x},1860 V1540 Q{x + 120},1400 {x + 240},1540 V1860Z" fill="#5a2418" {OUT}/><path d="M{x + 120},1470 V1860" stroke="#0d0f15" stroke-width="6"/>'
    o += (f'<rect x="128" y="1480" width="170" height="260" fill="#efe4c4" {OUT}/><text x="213" y="1580" font-size="54" font-weight="bold" fill="#8a1420" text-anchor="middle" stroke="none">FAUST</text>'
          '<path d="M178,1700 Q213,1610 248,1700Z" fill="#8a1420"/><path d="M188,1640 l-14,-40 l34,22 M238,1640 l14,-40 l-34,22" fill="#8a1420" stroke="none"/>')
    return o


def gaslamp(x, y):
    return (f'<rect x="{x - 9}" y="{y - 560}" width="18" height="560" fill="#1c2030" {OUT}/><path d="M{x - 40},{y - 560} L{x - 52},{y - 660} H{x + 52} L{x + 40},{y - 560}Z" fill="#ffe7a0" {OUT}/>'
            f'<path d="M{x - 60},{y - 660} L{x},{y - 710} L{x + 60},{y - 660}Z" fill="#1c2030" {OUT}/>')


SCENES["marquee"] = dict(bg=sky("#080c24", "#3a3a5a") + stars(9102, 50, 700) + moon(210, 300, 80) + _facade(),
                         mid=f'<rect x="-20" y="1860" width="1390" height="560" fill="#3a3a48" {OUT}/><path d="M-20,2010 H1370 M-20,2190 H1370" fill="none" stroke="#0d0f15" stroke-width="5" opacity=".6"/>',
                         fg=gaslamp(1180, 2330), glow=glow(1180, 1720, 330, "#ffd27a", .5) + glow(675, 1650, 520, "#ffb060", .18),
                         actor=dict(box=(0, 1400, 900, 2260), fn=_marq))


# 2 stage: Mephistopheles in scarlet sings
def _stage(ts, t):
    return (human(675, 2160, 2.05, t, "sing", look=(sn(t * .9), 0), **RED)
            + notes(860, 1290, t, 6, "#ffd870", spread=330, rise=520, s=1.2) + notes(480, 1300, t, 4, "#ffd870", spread=-300, rise=500, s=1.1, seed=3))


SCENES["stage"] = dict(bg=backdrop(), mid=stagefloor(1900) + footlights(2290), fg=curtains(),
                       glow=glow(675, 1600, 620, "#ffd8a0", .24), actor=dict(box=(120, 700, 1230, 2250), fn=_stage))


# 3-4 trap: he sinks through the trapdoor in red smoke while the crowd cheers
def _trap(ts, t):
    k = cl((ts - .5) / 2.8)
    depth = k * k * (3 - 2 * k) * 900
    man = human(675, 2040 + depth, 1.8, t, "sing" if k < .25 else "reach", look=(0, -.5), **RED)
    smoke = ""
    for i in range(18):
        u = (t * .55 + i / 18) % 1
        x = 675 + sn(i * 2.4) * (140 + u * 220) + sn(t * 2 + i) * 18
        smoke += f'<circle cx="{x:.0f}" cy="{2040 - u * 700:.0f}" r="{30 + u * 70:.0f}" fill="{("#c8303a", "#e8603a", "#8a1e3a")[i % 3]}" opacity="{(1 - u) * .55 * cl(ts * 2):.2f}" stroke="none"/>'
    clip = '<defs><clipPath id="c91t"><rect x="0" y="0" width="1350" height="2040"/></clipPath></defs>'
    return clip + f'<g clip-path="url(#c91t)">{man}</g>' + smoke


def crowd(y, seed, col="#14101c"):
    r = random.Random(seed)
    o = ""
    for x in range(40, 1400, 165):
        yy = y + r.randint(-30, 30)
        o += f'<g fill="{col}" {OUT}><circle cx="{x}" cy="{yy}" r="62"/><path d="M{x - 105},2420 Q{x - 100},{yy + 60} {x},{yy + 55} Q{x + 100},{yy + 60} {x + 105},2420Z"/>'
        if r.random() < .6:
            o += f'<path d="M{x + 40},{yy + 90} L{x + 82},{yy - 80} L{x + 108},{yy - 70} L{x + 82},{yy + 100}Z"/>'
        o += '</g>'
    return o


SCENES["trap"] = dict(bg=backdrop(), mid=stagefloor(1820) + f'<ellipse cx="675" cy="2040" rx="230" ry="54" fill="#0a0408" stroke="#0d0f15" stroke-width="10"/>',
                      fg=curtains() + crowd(2260, 9104), glow=glow(675, 1900, 600, "#ff4a3a", .35),
                      actor=dict(box=(150, 900, 1200, 2110), fn=_trap))


# 5 below: under the stage by lantern light; his spirit rises quietly toward the trapdoor
def _below(ts, t):
    k = cl((ts - 1.2) / 3.2)
    a = cl((ts - .8) / 1.2) * .7
    g = human(675, 2150 - 520 * k + sn(t * 2) * 10, 1.65, t, "stand", look=(0, -1), **RED)
    motes_ = "".join(f'<circle cx="{675 + sn(t * 1.5 + i * 2) * 170:.0f}" cy="{2150 - ((t * 90 + i * 140) % 1100):.0f}" r="{6 + i % 3 * 3}" fill="#d8f4ff" opacity=".55" stroke="none"/>' for i in range(9))
    return motes_ + ghostly(g, a)


def _under():
    o = '<rect width="1350" height="2400" fill="#150d10"/>'
    for x in (90, 380, 970, 1260):
        o += f'<rect x="{x - 36}" y="560" width="72" height="1650" fill="#3a2618" {OUT}/>'
    o += '<path d="M90,700 L380,1200 M380,700 L90,1200 M970,700 L1260,1200 M1260,700 L970,1200" fill="none" stroke="#3a2618" stroke-width="30"/>'
    o += f'<rect x="-20" y="-20" width="1390" height="600" fill="#4a3020" {OUT}/>'
    for x in range(0, 1400, 150):
        o += f'<path d="M{x},-20 V580" fill="none" stroke="#0d0f15" stroke-width="6"/>'
    o += f'<rect x="470" y="330" width="410" height="250" fill="#a8303a" {OUT}/><path d="M470,580 L440,800 M880,580 L910,800" stroke="#4a3020" stroke-width="34"/>'
    return o


SCENES["below"] = dict(bg=_under(), mid=ground(2140, "#241a18", 9105) + f'<rect x="440" y="2150" width="470" height="60" fill="#5a3a24" {OUT}/>'
                       + '<path d="M470,2130 Q540,2070 640,2120 Q720,2060 830,2110 Q900,2130 880,2160 H460Z" fill="#7a0e1a" stroke="#0d0f15" stroke-width="7"/>',
                       fg=f'<rect x="1090" y="1960" width="90" height="130" rx="10" fill="#f3c555" {OUT}/><rect x="1080" y="1940" width="110" height="26" fill="#3a3d49" {OUT}/>'
                          f'<rect x="1030" y="2085" width="230" height="130" fill="#5a3a24" {OUT}/>',
                       glow=glow(1135, 2020, 480, "#ffc060", .35) + glow(675, 460, 420, "#ff4a3a", .4),
                       actor=dict(box=(300, 700, 1050, 2230), fn=_below))


# 6-7 bows: the cast bows; beside them one more figure in scarlet fades in and bows too
def _bows(ts, t):
    bowing = (ts % 2.4) > .9
    m = "bow" if bowing else "stand"
    a = cl((ts - 2.6) / 1.2) * .72
    cast = (human(300, 2160, 1.45, t, m, coat="#3a5a8a", pants="#22283a", hair="#7a4a1e", look=(0, 0), shirt="#e4dfd0")
            + human(600, 2190, 1.45, t + .3, m, coat="#d8c8e0", pants="#8a6a8a", skirt="#c8b0d4", hair="#d9b45a", longhair=True))
    ghost = ghostly(human(945, 2170, 1.55, t + .6, m, **RED), a) if a > 0 else ""
    flowers = ""
    for i in range(7):
        u = (t * .6 + i / 7) % 1
        fx = 160 + (i * 197) % 1000
        fy = 1500 + u * u * 760
        flowers += (f'<g transform="translate({fx},{fy:.0f}) rotate({u * 300:.0f})"><path d="M0,0 L10,46" stroke="#3a7a3a" stroke-width="8" fill="none"/>'
                    '<circle r="18" fill="#e84a6a" stroke="#0d0f15" stroke-width="4"/></g>')
    return cast + ghost + flowers


SCENES["bows"] = dict(bg=backdrop(), mid=stagefloor(1860) + footlights(2290), fg=curtains() + crowd(2370, 9106),
                      glow=glow(500, 1650, 620, "#ffd8a0", .24) + glow(950, 1750, 330, "#bfe8ff", .22),
                      actor=dict(box=(60, 1250, 1290, 2300), fn=_bows))


# 8-9 circle: the man in evening dress sits in the dress circle, then turns his eyes to us
def _circle(ts, t):
    watch = ts > 2.4
    look = (0, .2) if watch else (sn(t * .8) - .2, .8)
    g = human(675, 1750, 1.9, t, "stand", look=look, expr="grin" if ts > 4.2 else "calm", **EVE)
    return ghostly(g, .84 + .06 * sn(t * 3))


SCENES["circle"] = dict(bg=_wall + glow(675, 900, 520, "#bfe8ff", .22),
                        mid=seat(675, 1500, 1.5),
                        fg=seat(180, 1580, 1.4) + seat(1170, 1580, 1.4)
                           + f'<rect x="-20" y="1520" width="1390" height="180" fill="#6a1420" {OUT}/><rect x="-20" y="1500" width="1390" height="56" fill="#c9a24a" {OUT}/>'
                           + "".join(f'<circle cx="{x}" cy="1630" r="48" fill="none" stroke="#c9a24a" stroke-width="12"/>' for x in range(80, 1350, 240))
                           + '<rect x="-20" y="1700" width="1390" height="720" fill="#14080f"/>' + seatrow(2200, 1.1, 120, 5, 260, "#4a0e18") + seatrow(2450, 1.25, 0, 5, 270, "#380a12"),
                        glow=glow(675, 800, 420, "#bfe8ff", .2), actor=dict(box=(280, 600, 1070, 1560), fn=_circle))
