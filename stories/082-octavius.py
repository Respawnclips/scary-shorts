"""Scenes for 082-octavius. Animated: the ghost ship (galleon rig), two whalers (human rig), lantern and logbook."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
WH = dict(coat="#2a4a6a", pants="#2a2a38", hair="#6a5a4a", hat=True, beard="#8a8478")
WH2 = dict(coat="#6a3a2a", pants="#2a2a38", hair="#2a1c14", hat=True)


def arctic(seed):
    return sky("#0a1c30", "#7a9ab4") + stars(seed, 40, 700) + moon(1100, 260, 80, "#dfe8f0")


def bergs(y):
    s = ''
    for x, h in ((100, 330), (560, 220), (1000, 400)):
        s += f'<path d="M{x - 220},{y} L{x - 60},{y - h} L{x + 40},{y - h + 70} L{x + 220},{y}Z" fill="#c8dcec" {OUT}/><path d="M{x - 60},{y - h} L{x},{y} L{x - 120},{y}Z" fill="#9fb8d0" stroke="none"/>'
    return s


# 0-1 far: ghost galleon drifts through the ice
def _far(ts, t):
    return galleon(800 - cl(ts / 8) * 120, 1900, .85, t, ghost=True)


SCENES["far"] = dict(bg=arctic(8201) + bergs(1550) + icefield(1650, 8202), mid='', fg='', glow=glow(700, 1500, 800, "#7fffc8", .15),
                     actor=dict(box=(0, 700, 1350, 2100), fn=_far))


# 2 cross: two whalers walk over the ice toward the ship
def _cross(ts, t):
    k = cl(ts / 4.5)
    return (galleon(1000, 1500, .6, t, ghost=True) + human(120 + k * 480, 2250, 1.35, t, "walk", hold="lantern", look=(1, 0), **WH)
            + human(-60 + k * 480, 2230, 1.2, t + .7, "walk", look=(1, 0), **WH2))


SCENES["cross"] = dict(bg=arctic(8203) + bergs(1400) + icefield(1500, 8204), mid='', fg='', glow='',
                       actor=dict(box=(0, 400, 1350, 2400), fn=_cross))


# 3 hull: climbing the hull, ship name
def _hull(ts, t):
    ladder = ''.join(f'<path d="M{660 + (i % 2) * 6},{1100 + i * 100} h120" stroke="#d8c48a" stroke-width="10"/>' for i in range(9))
    lad = '<path d="M660,1000 V2000 M780,1000 V2000" stroke="#d8c48a" stroke-width="9"/>' + ladder
    return lad + human(720, 2200 - cl(ts / 5) * 380, 1.4, t, "reach", hold="lantern", expr="shocked", look=(0, -1), **WH)


SCENES["hull"] = dict(bg=arctic(8205) + f'<path d="M-20,700 Q700,500 1370,640 V2400 H-20Z" fill="#4a3a2c" {OUT}/>'
                      + "".join(f'<path d="M-20,{y} Q700,{y - 120} 1370,{y - 40}" fill="none" stroke="#2a2018" stroke-width="7"/>' for y in range(900, 2300, 190))
                      + f'<g {OUT}><rect x="380" y="430" width="560" height="130" rx="16" fill="#2a2018"/></g>'
                      + '<text x="660" y="525" font-size="84" font-family="serif" font-weight="bold" fill="#c8d8c0" text-anchor="middle">OCTAVIUS</text>',
                      mid='', fg='', glow=glow(700, 1500, 700, "#7fffc8", .15), actor=dict(box=(300, 900, 1350, 2400), fn=_hull))


def interior(seed):
    s = '<rect width="1350" height="2400" fill="#1c2630"/>'
    for x in range(40, 1350, 190):
        s += f'<path d="M{x},0 V1900" stroke="#2c3a48" stroke-width="30"/>'
    s += f'<rect x="-20" y="1900" width="1390" height="560" fill="#33404c" {OUT}/>'
    for x in range(-100, 1400, 160):
        s += f'<path d="M{x},1900 L{x + 40},2400" stroke="#0d0f15" stroke-width="5"/>'
    return s


def frost(t):
    s = ''
    for i, (x, y) in enumerate(((120, 1980), (380, 2200), (900, 2050), (1200, 2300), (650, 2350))):
        s += f'<circle cx="{x}" cy="{y}" r="{16 + sn(t + i) * 5:.0f}" fill="#e8f4ff" opacity=".5" stroke="none"/>'
    return s


# 4 below: a sailor with a lantern walks the frosty hold
def _below(ts, t):
    x = 150 + cl(ts / 3.5) * 450
    return human(x, 2250, 1.7, t, "walk" if ts < 3.5 else "scared", hold="lantern", expr="calm" if ts < 3.5 else "scared", look=(1, 0), **WH) + frost(t)


SCENES["below"] = dict(bg=interior(8206) + window(900, 500, 260, 260, "#7fa8c8") + window(250, 560, 200, 200, "#7fa8c8"), mid='',
                       fg='', glow=glow(700, 1700, 600, "#ffd98a", .18), actor=dict(box=(0, 1000, 1350, 2400), fn=_below))


# 5-7 log: the open logbook on the desk, lantern glow, sailor reads
def _log(ts, t):
    flick = .25 + sn(t * 9) * .05
    page = (f'<g {OUT}><rect x="360" y="1850" width="760" height="70" fill="#6a4a2c"/><rect x="420" y="1920" width="60" height="400" fill="#4a3220"/><rect x="1000" y="1920" width="60" height="400" fill="#4a3220"/>'
            '<path d="M450,1850 L560,1620 H740 L740,1850Z M740,1850 V1620 H930 L1040,1850Z" fill="#e8dcc0"/></g>'
            '<path d="M580,1690 h130 M570,1730 h140 M570,1770 h120 M790,1690 h120 M790,1730 h130 M800,1770 h90" stroke="#3a2a18" stroke-width="7" fill="none"/>'
            + (f'<text x="860" y="1790" font-size="46" font-family="serif" fill="#7a1c1c">1762</text>' if ts > 2.5 else '')
            + f'<g transform="translate(1210,1660)"><ellipse cx="0" cy="-10" rx="50" ry="64" fill="#ffd98a" opacity="{flick:.2f}" stroke="none"/><rect x="-26" y="-50" width="52" height="90" rx="10" fill="#f3c555" {OUT}/></g>')
    return page + human(240, 2250, 1.55, t, "reach", expr="shocked", look=(1, 1), **WH)


SCENES["log"] = dict(bg=interior(8207) + window(560, 460, 300, 300, "#7fa8c8") + f'<g {OUT}><rect x="400" y="1000" width="540" height="220" fill="#3a2a1c"/></g>', mid='', fg='',
                     glow=glow(1210, 1700, 600, "#ffd98a", .3), actor=dict(box=(0, 1300, 1350, 2400), fn=_log))


# 8-9 end: the ship drifts away into the ice, a rope ladder still hangs
def _end(ts, t):
    return galleon(780 + cl(ts / 8) * 140, 1850, .8, t, ghost=True, alpha=1 - cl((ts - 3) / 5) * .45)


SCENES["end"] = dict(bg=arctic(8208) + bergs(1500) + icefield(1620, 8209), mid='', fg='', glow=glow(700, 1400, 800, "#7fffc8", .18),
                     actor=dict(box=(0, 700, 1350, 2100), fn=_end))
