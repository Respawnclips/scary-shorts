"""Scenes for 134-piasa-bird (Mississippi bluffs near Alton, Illinois; Marquette 1673; Piasa legend).
Animated: the Piasa (new rig: flies, perches, roars), Father Marquette and a paddler in a rocking canoe (human rig), the chief (human rig), quarry workers."""
import math
from toon import *

SCENES = {}
sn = math.sin
cs = math.cos
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
PAINT = dict(col="#a8442c", col2="#1e1612", eyec="#ecdca0")


def bluff(x0, x1, ytop, ybot, col="#6a5a4c", hi="#8a7662"):
    """Tall river cliff, layered rock."""
    o = f'<path d="M{x0},{ybot} L{x0},{ytop + 80} Q{(x0 + x1) / 2},{ytop - 50} {x1},{ytop + 40} L{x1},{ybot}Z" fill="{col}" {OUT}/>'
    for i in range(1, 6):
        yy = ytop + 160 * i
        o += f'<path d="M{x0},{yy} Q{(x0 + x1) / 2},{yy - 30 + 20 * (i % 2)} {x1},{yy + 10}" fill="none" stroke="#0d0f15" stroke-width="5" opacity=".55"/>'
    o += f'<path d="M{x0 + 40},{ytop + 120} q60,-30 120,-8 M{x1 - 260},{ytop + 90} q80,-34 170,-6" fill="none" stroke="{hi}" stroke-width="14" stroke-linecap="round"/>'
    return o


def river(y, col="#25405a"):
    return waves(y, col, seed=7, rows=8, hi=30)


def canoe(cx, cy, rock):
    return (f'<g transform="translate({cx},{cy}) rotate({rock:.1f})" {OUT}><path d="M-300,-50 Q0,70 300,-50 L250,-10 Q0,60 -250,-10Z" fill="#7a5230"/>'
            f'<path d="M-300,-50 Q0,-20 300,-50" fill="none"/></g>')


NIGHT = lambda: sky("#0a1026", "#3a4466") + stars(9, 60, 800)

# 1. Marquette paddles past the painted cliff
def _canoe(ts, t):
    rock = 2.2 * sn(t * 1.3)
    cx, cy = 700 + 60 * sn(ts * .4), 2090
    o = f'<g transform="translate({cx},{cy}) rotate({rock:.1f})">'
    o += human(-130, -8, 1.25, t, "point", coat="#17171c", pants="#17171c", hat=True, hair="#2a2018", look=(-1, -.4), expr="shocked")
    o += human(150, -8, 1.2, t + 1, "stand", coat="#8a6a44", pants="#6a4a2c", hair="#14141a", feather=True, look=(-1, 0), flip=True)
    o += f'<path d="M-300,-50 Q0,70 300,-50 L250,-10 Q0,60 -250,-10Z" fill="#7a5230" {OUT}/>'
    return o + '</g>'


SCENES["cliff"] = dict(
    bg=sky("#2a2a4a", "#c8946a") + glow(900, 1100, 600, "#ffd8a0", .3) + bluff(-40, 960, 560, 2000) + piasa(480, 1360, 1.15, 0, "perch", **PAINT)
       + treeline(1000, "#1c2a2a", 4, 120, 260, 90, x0=900, x1=1400),
    mid=river(1960, "#34506a"), fg=waves(2330, "#1c2f44", seed=8, rows=5, hi=24), glow="", actor=dict(box=(300, 1500, 1350, 2400), fn=_canoe))


# 2. close-up of the painted monster, red eyes
def _face(ts, t):
    o = piasa(675, 1150, 2.6, t, "face", look=(sn(t * .7), .2), **PAINT)
    o += f'<circle cx="675" cy="1100" r="{380 + 20 * sn(t * 2):.0f}" fill="none" stroke="#ecdca0" stroke-width="4" opacity=".12"/>'
    o += human(1050 + 8 * sn(t), 2280, 1.2, t, "point", coat="#17171c", pants="#17171c", hat=True, hair="#2a2018", look=(-1, -1), expr="shocked", flip=True)
    return o


SCENES["paint"] = dict(bg='<rect width="1350" height="2400" fill="#6a5a4c"/>' + "".join(f'<path d="M0,{300 + 260 * i} Q675,{260 + 260 * i + 40 * (i % 2)} 1350,{300 + 260 * i}" fill="none" stroke="#0d0f15" stroke-width="6" opacity=".5"/>' for i in range(9)),
                       mid="", fg="", glow=glow(675, 1100, 600, "#ff5a3a", .22), actor=dict(box=(0, 400, 1350, 2400), fn=_face))


# 3. the beast flies over the river at night
def _fly(ts, t):
    a = ts * .55 + 1.2
    x, y = 675 + 470 * sn(a), 1080 + 90 * sn(ts * 1.1)
    return piasa(x, y, 1.55, t, "fly", flip=cs(a) < 0)


SCENES["fly"] = dict(bg=NIGHT() + moon(900, 560, 190, "#f0ecd8") + clouds(5, "#0a0e1c", 5, 700, .6) + bluff(-60, 520, 1300, 2000, "#2a3040", "#3a4256"),
                     mid=river(1960, "#16243a"), fg=waves(2340, "#0e1828", seed=9, rows=4, hi=20), glow=glow(900, 560, 700, "#f0ecd8", .12),
                     actor=dict(box=(0, 400, 1350, 1800), fn=_fly))


# 4. the chief drives it away
def _chief(ts, t):
    o = human(330, 2250, 1.7, t, "point", coat="#8a6a44", pants="#6a4a2c", hair="#14141a", feather=True, look=(1, -.3), expr="calm")
    for i, (wx, sc) in enumerate(((120, 1.05), (80, .95))):
        pass
    if ts < 2.0:
        o += piasa(1020, 1700, 1.5, t, "roar", flip=True, look=(-1, .2))
    else:
        u = ts - 2.0
        o += piasa(1120 + u * 330, 1350 - u * 300, 1.4 - u * .1, t, "fly")
    return o


SCENES["chief"] = dict(bg=NIGHT() + moon(260, 600, 130, "#f0ecd8") + treeline(1500, "#0e1620", 6, 200, 420, 110),
                       mid=ground(1850, "#2a2824") + bush(1050, 1850, 2.2, "#1c2c26") + person(760, 2150, 1.15, coat="#6a4a2c", hat=False) + person(900, 2180, 1.0, coat="#8a6a44"),
                       fg=bush(100, 2400, 1.8, "#14201c"), glow="", actor=dict(box=(0, 700, 1350, 2400), fn=_chief))


# 5. the painting watches the river for two hundred years (day and night pass)
def _years(ts, t):
    a = ts * .9
    sx, sy = 1150 - 900 * cl(ts / 5.5), 380 + 110 * sn(ts * .9)
    o = f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="95" fill="#f7e8b0" {OUT}/>'
    o += steamer(250 + ts * 120, 2090, .55, t, smoke=1.0, lights=True)
    return o


SCENES["years"] = dict(bg=sky("#26305a", "#d49a70") + bluff(-40, 1100, 460, 2000) + piasa(520, 1280, 1.3, 0, "perch", **PAINT), mid=river(1960, "#34506a"),
                       fg="", glow=glow(940, 1150, 360, "#ecdca0", .14), actor=dict(box=(0, 400, 1350, 2250), fn=_years))


# 6. quarry: the cliff is blasted away
def _quarry(ts, t):
    o = human(220, 2290, 1.5, t, "chop", coat="#6a5a44", pants="#3a3a44", hat=True, hair="#3a2a1c", hold="hatchet", look=(1, -.3))
    o += human(980, 2300, 1.5, t + 1.4, "chop", coat="#4a5a6a", pants="#3a3a44", hat=True, hair="#3a2a1c", hold="hatchet", flip=True, look=(-1, -.3))
    for i in range(7):
        u = (ts * .55 + i / 7) % 1
        o += f'<path d="M{330 + i * 110 + 20 * sn(i)},{900 + u * 1200:.0f} l36,-10 l8,30 l-34,14Z" fill="#7a6a5a" {OUT} transform="rotate({u * 300:.0f} {350 + i * 110},{900 + u * 1200:.0f})"/>'
    for i in range(5):
        u = (ts * .4 + i * .2) % 1
        o += f'<circle cx="{300 + i * 190}" cy="{1700 - u * 500:.0f}" r="{70 + u * 150:.0f}" fill="#b8a890" opacity="{.5 * (1 - u):.2f}" stroke="none"/>'
    return o


SCENES["quarry"] = dict(bg=sky("#3a3a56", "#c8946a") + bluff(-40, 1400, 800, 2100, "#7a6a5a") + piasa(660, 1500, 1.1, 0, "perch", **PAINT).replace('<g transform', '<g opacity=".5" transform', 1),
                        mid=ground(2150, "#3a3228"), fg="", glow="", actor=dict(box=(0, 700, 1350, 2400), fn=_quarry))


# 7. today: a new painting; at the end something flies across the moon
def _today(ts, t):
    if ts < 3.2:
        o = human(330, 2300, 1.55, t, "stand", coat="#2a4a6a", pants="#2a2a34", hair="#3a2a1c", look=(.6, -1), expr="calm")
    else:
        o = human(330, 2300, 1.55, t, "scared", coat="#2a4a6a", pants="#2a2a34", hair="#3a2a1c", look=(.8, -1), expr="shocked")
        u = ts - 3.2
        o += piasa(150 + u * 280, 740 - u * 70, 1.0, t, "fly", col="#07070c", col2="#07070c", eyec="#ff3a2a")
    return o


SCENES["today"] = dict(bg=NIGHT() + moon(780, 760, 220, "#f0ecd8") + bluff(-60, 1000, 1180, 2100, "#2a3040", "#3a4256") + piasa(760, 1700, .7, 0, "perch", **PAINT),
                       mid=river(2160, "#16243a") + '<path d="M0,2290 H1350" stroke="#0d0f15" stroke-width="10"/>', fg='<path d="M0,2360 H1350 M80,2360 v-110 M500,2360 v-110 M920,2360 v-110" stroke="#0d0f15" stroke-width="14"/>',
                       glow=glow(780, 760, 700, "#f0ecd8", .12), actor=dict(box=(0, 500, 1350, 2400), fn=_today))
