"""Scenes for 122-brocken-spectre (Brocken, Harz mountains, Germany). Animated: hiker (human rig) walking, waving, trembling; the giant shadow 'spectre' (new rig) copying him; flying witches."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
HIKER = dict(coat="#3f7a52", pants="#4a3a2a", hat=True)


def ridge(y, col, seed=1, hi=220, step=170, line=True):
    r = random.Random(seed)
    pts = [(-40, 2400)]
    x = -40
    while x < 1420:
        pts.append((x, y - r.randint(0, hi)))
        x += step + r.randint(-40, 40)
    pts += [(1420, y - r.randint(0, hi)), (1420, 2400)]
    d = "M" + " L".join(f"{a},{b}" for a, b in pts) + "Z"
    return f'<path d="{d}" fill="{col}" ' + (OUT if line else "") + ' stroke-linejoin="round"/>'


def cloudsea(y, col="#e8d8cc", col2="#c9b4b0", n=16, seed=3, rows=3, step=170):
    r = random.Random(seed); o = ""
    for row in range(rows):
        c = col2 if row % 2 == 0 else col
        for k in range(n):
            cx = -80 + k * (1500 / n) + r.randint(-30, 30)
            cy = y + row * 120 + r.randint(-25, 25)
            o += f'<ellipse cx="{cx}" cy="{cy}" rx="{r.randint(130, 230)}" ry="{r.randint(60, 100)}" fill="{c}"/>'
    return o + f'<rect x="-20" y="{y + rows * 120}" width="1400" height="{2400 - y - rows * 120}" fill="{col2}"/>'


def sun(x, y, r=150, col="#ffd9a0"):
    return glow(x, y, r * 4, "#ffb070", .45) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" {OUT}/>'


def rock_ledge(x0, y, x1, col="#3a3a44"):
    return f'<path d="M{x0},2400 L{x0},{y + 60} Q{(x0 + x1) / 2},{y - 70} {x1},{y + 20} L{x1},2400Z" fill="{col}" {OUT} stroke-linejoin="round"/>'


def broomwitch(x, y, t, s=1.0, ph=0.0):
    b = sn(t * 3 + ph) * 8
    return (f'<g transform="translate({x:.0f},{y + b:.0f}) scale({s}) rotate({-6 + sn(t * 2 + ph) * 4:.1f})" {OUT} stroke-linejoin="round">'
            '<path d="M-110,18 L110,-4" stroke-width="12" stroke-linecap="round"/><path d="M-110,18 L-170,6 M-110,18 L-176,26 M-110,18 L-166,44" stroke-width="8" fill="none"/>'
            '<path d="M-24,0 Q-34,-60 -4,-96 L26,-96 Q40,-50 30,0Z" fill="#14101c"/><circle cx="6" cy="-112" r="20" fill="#14101c"/>'
            '<path d="M-24,-124 L8,-196 L38,-124Z" fill="#14101c"/><path d="M-34,-122 H48" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-22,-70 Q-90,-60 -{110 + sn(t * 5 + ph) * 12:.0f},-20 L-30,-30Z" fill="#14101c"/></g>')


# 1. peaks: hiker climbs a path in the Harz at dawn
def _peaks(ts, t):
    return human(160 + 120 * ts, 2260 - 14 * ts, 1.15, t, "walk", hold="stick", **HIKER)


SCENES["peaks"] = dict(bg=sky("#262a55", "#d89a74") + stars(21, 40, 600) + sun(1000, 1180, 120, "#ffe0b0") + ridge(1500, "#4a4a72", 2, 260) + ridge(1750, "#33385e", 5, 200, 150),
                       mid=ridge(2050, "#24283f", 9, 120, 190) + f'<path d="M-20,2330 Q500,2250 1000,2170 L1400,2120 L1400,2400 L-20,2400Z" fill="#2c3a34" {OUT} stroke-linejoin="round"/>' + pineline(2200, "#14201e", 7, 220, 380, 150),
                       fg="", glow="", actor=dict(box=(0, 1450, 1000, 2400), fn=_peaks), focus=[.3, .78])


# 2. witches: Walpurgis night, witches cross the moon above the bare summit
def _witches(ts, t):
    o = ""
    for i in range(3):
        u = (ts * .12 + i * .33) % 1.0
        o += broomwitch(1500 - u * 1800, 760 + i * 190 + sn(u * 6 + i) * 40, t, .75 + i * .15, i)
    return o


SCENES["witches"] = dict(bg=sky("#080b1c", "#26305a") + stars(23, 90, 1200) + moon(675, 800, 260, "#f0ead2") + clouds(4, "#0c1022", 5, 1300),
                         mid=ridge(1950, "#10142a", 4, 300, 230) + bare_tree(180, 2050, 520, "#0a0c18", 5) + bare_tree(1130, 2040, 600, "#0a0c18", 6),
                         fg=ridge(2260, "#080a16", 8, 100, 200), glow=glow(675, 800, 700, "#e8e0c0", .25),
                         actor=dict(box=(-200, 400, 1400, 1500), fn=_witches), focus=[.5, .35], fog=False)


# 3. mist: the hiker (right, facing the cloud sea) sees a giant dark figure rise in the mist
def _mist(ts, t):
    k = ease((ts - .6) / 2.2)
    o = spectre(500, 2060, 2.0 + 1.0 * k, t, "stand", alpha=.58 * k) if k > .01 else ""
    o += human(1000, 2300, 1.3, t, "stand", flip=True, look=(-1, .2), **HIKER)
    return o


SCENES["mist"] = dict(bg=sky("#3a3a68", "#f0b88a") + sun(1320, 1500, 190) + cloudsea(1850, "#f4e4d4", "#d8c0bc"),
                      mid="", fg=rock_ledge(780, 2290, 1420), glow="", actor=dict(box=(-200, 200, 1400, 2400), fn=_mist), focus=[.35, .6])


# 4. copy: it stands still when he stands still, raises its arms when he raises his
def _copy(ts, t):
    m = "stand" if ts < 2.4 else "wave"
    return spectre(500, 2080, 3.0, t, m, alpha=.6) + human(1010, 2310, 1.5, t, m, flip=True, look=(-1, 0), **HIKER)


SCENES["copy"] = dict(bg=sky("#4a3a6a", "#ffcf98") + sun(1330, 1330, 170, "#fff0c8") + cloudsea(1950, "#fbeede", "#e4cac0", rows=2),
                      mid="", fg=rock_ledge(760, 2300, 1420), glow="", actor=dict(box=(-300, 0, 1400, 2400), fn=_copy), focus=[.5, .55])


# 5. terror: he trembles, the huge shadow trembles back
def _terror(ts, t):
    return spectre(660, 2080, 2.9, t, "scared", alpha=.7) + human(1060, 2310, 1.4, t, "scared", flip=True, **HIKER)


SCENES["terror"] = dict(bg=sky("#1c1c34", "#8a7a88") + cloudsea(1900, "#a8a0b0", "#807890", rows=3) + clouds(8, "#14142a", 6, 900, .7),
                        mid="", fg=rock_ledge(760, 2300, 1420, "#26262e"), glow=glow(380, 1100, 600, "#c06a6a", .14),
                        actor=dict(box=(-300, 0, 1400, 2400), fn=_terror), focus=[.55, .6])


# 6. sun: low sun behind the hiker throws his shadow on the clouds in front of him
def _sun(ts, t):
    sw = "stand"
    return human(430, 2300, 1.45, t, sw, look=(1, 0), **HIKER) + spectre(1010, 2060, 2.8, t, sw, alpha=.6)


SCENES["sun"] = dict(bg=sky("#2a2a58", "#ffc890") + sun(120, 1700, 210, "#fff0c8") + cloudsea(1950, "#fbeede", "#e4cac0", rows=2),
                     mid="", fg=rock_ledge(-120, 2300, 600) + f'<path d="M-20,2400 V2290 H600 V2400Z" fill="#3a3a44"/>', glow=glow(120, 1700, 700, "#ffd090", .35),
                     actor=dict(box=(-100, 0, 1400, 2400), fn=_sun), focus=[.6, .6])


# 7. wave: he waves, the giant waves back
def _wave(ts, t):
    return spectre(990, 2150, 3.4, t, "wave", alpha=.55) + human(500, 2330, 1.8, t, "wave", look=(1, 0), expr="grin", **HIKER)


SCENES["wave"] = dict(bg=sky("#34305e", "#f4b88a") + sun(100, 1250, 170) + cloudsea(1850, "#f8e8d8", "#dcc2bc", rows=2),
                      mid="", fg=f'<path d="M-20,2400 V2270 Q200,2230 500,2300 V2400Z" fill="#33333c" {OUT}/>', glow="",
                      actor=dict(box=(-200, 0, 1400, 2400), fn=_wave), focus=[.45, .55])
