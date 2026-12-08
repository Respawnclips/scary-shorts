"""Scenes for 086-lambton-worm. Animated: the worm (new wyrm() rig: small, growing, coiled round a hill, crushing),
the young knight (human rig with new helmet / spikes), the wise woman and the father."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
YOUTH = dict(coat="#2f6a5a", pants="#4a3a2a", hair="#8a4a22")
KNIGHT = dict(coat="#7f8a9e", pants="#5a6478", hair="#8a4a22", helmet=True)
WISE = dict(coat="#4a3256", pants="#2a2230", hair="#c9ccd6", longhair=True, skirt="#3a2846", skin="#d8b892")
FATHER = dict(coat="#8a2f34", pants="#2a2a34", hair="#c8c8c8", beard="#d4d4d4", skirt="#6a232a")


def dusk(seed):
    return sky("#141a38", "#a86a6a") + stars(seed, 22, 600)


def hills(y, col, seed, hi=300):
    return hill_night(y, col, seed, hi)


def water(y, col="#24506a"):
    return waves(y, col, 8611, 11, 26)


def well(x, y, s=1.0, front=True):
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    if not front:
        g += ('<path d="M-190,-230 V-560 M190,-230 V-560" fill="none" stroke="#5a3a24" stroke-width="26"/>'
              '<path d="M-260,-530 L0,-680 L260,-530Z" fill="#4a2c28"/><path d="M-190,-500 H190" fill="none" stroke="#5a3a24" stroke-width="16"/>'
              '<ellipse cx="0" cy="-230" rx="210" ry="56" fill="#05080c"/>')
    else:
        g += '<path d="M-210,-230 Q0,-118 210,-230 L204,0 Q0,70 -204,0Z" fill="#6a6c78"/>'
        g += '<path d="M-208,-150 Q0,-50 207,-150 M-206,-74 Q0,22 205,-74 M-110,-182 v78 M80,-176 v78 M0,-96 v80 M-60,-30 v70 M130,-70 v76" fill="none" stroke-width="5"/>'
    return g + '</g>'


# 0 fish: the young man hauls the little worm out of the river
def _fish(ts, t):
    k = cl((ts - .8) / 1.4)
    wx, wy = 987, 2070 - k * 300
    line = f'<path d="M987,{1435 + sn(t * 1.6) * 4:.0f} L{wx},{wy:.0f}" fill="none" stroke="#e8e2d0" stroke-width="5"/>'
    worm = wyrm([(wx + sn(t * 9) * 40, wy + 230), (wx - 50 + sn(t * 7) * 30, wy + 150), (wx + 40, wy + 80), (wx, wy + 8)],
                t, 8, 24, 12, 10, True, .5 + .3 * sn(t * 8), (-1, 0), hs=40)
    return human(340, 2150, 1.6, t, "reach", hold="rod", expr="calm" if ts < 2.2 else "shocked", look=(1, 0), **YOUTH) + line + worm


SCENES["fish"] = dict(bg=dusk(8601) + moon(1060, 320, 80) + hills(1420, "#1e3430", 8602, 300) + treeline(1560, "#14262a", 8603, 160, 330) + ground(1600, "#2c3a2c", 8604),
                      mid=water(1900) + '<path d="M-20,2120 Q300,2080 560,2160 L660,2420 L-20,2420Z" fill="#3a3326" stroke="#0d0f15" stroke-width="6"/>',
                      fg=grass(2390, "#1c3024", 8605, 18), glow=glow(987, 1800, 330, "#c8ffb0", .22),
                      actor=dict(box=(0, 1200, 1150, 2400), fn=_fish))


# 2 well: he throws it in and marches away
def _well(ts, t):
    k = cl(ts / 1.1)
    out = ""
    if k < 1:
        wx, wy = 400 + 380 * k, 1560 - sn(k * math.pi) * 330 + k * k * 300
        out += wyrm([(wx - 90, wy + 40 + sn(t * 12) * 30), (wx - 40, wy - 10), (wx, wy), (wx + 46, wy + 10)], t, 9, 24, 12, 12, True, .8, hs=40)
        out += human(300, 2140, 1.7, t, "reach", expr="scared", look=(1, 0), **YOUTH)
    else:
        u = ts - 1.1
        out += human(300 - u * 90, 2140 + u * 12, 1.7, t, "walk", flip=True, expr="calm", **KNIGHT)
    return out


SCENES["well"] = dict(bg=dusk(8606) + hills(1450, "#1e3430", 8607, 320) + ground(1750, "#33402e", 8608) + road(1760, "#6a5a47", 140, 40, 300),
                      mid=well(840, 2060, 1.2, False) + well(840, 2060, 1.2, True), fg=grass(2380, "#1c3024", 8609, 18),
                      glow=glow(840, 1790, 300, "#a8ff8a", .18), actor=dict(box=(0, 1050, 1150, 2330), fn=_well))


# 3 grow: down inside the well shaft the thing swells, eyes glowing
def _shaft():
    r = __import__("random").Random(8610)
    s = '<rect width="1350" height="2400" fill="#12171c"/>'
    for row in range(0, 2400, 130):
        off = (row // 130) % 2 * 110
        for x in range(-220 + off, 1350, 220):
            s += f'<rect x="{x}" y="{row}" width="212" height="122" rx="18" fill="{r.choice(["#303a42", "#2a333a", "#36414a"])}" {OUT}/>'
    return s + '<ellipse cx="675" cy="170" rx="330" ry="190" fill="#4a5a8a" stroke="#0d0f15" stroke-width="14"/><circle cx="780" cy="130" r="60" fill="#ebe6d0"/>'


def _grow(ts, t):
    k = cl(ts / 2.4); g = 0.45 + 0.55 * k
    hx, hy = 640 + sn(t * 1.3) * 40, 1720 - 260 * k
    pts = [(160, 2200), (1050, 2150), (1080 - 200 * (1 - g), 1850), (300 + 200 * (1 - g), 1980), (280 + 160 * (1 - g), 1650), (hx - 90, hy - 40), (hx, hy + 60 * k)]
    return wyrm(pts, t, 24 * g, 150 * g, 18, 3.0, True, .25 + .5 * cl(ts - 1.4), (sn(t) * .5, -.3), hs=190 * g)


SCENES["grow"] = dict(bg=_shaft(), mid='', fg='<path d="M-20,2230 Q340,2190 675,2240 T1370,2220 V2420 H-20Z" fill="#12303a" opacity=".92" stroke="#0d0f15" stroke-width="6"/>',
                      glow=glow(675, 1600, 600, "#7ac86a", .2) + glow(780, 140, 340, "#cfe0ff", .3),
                      actor=dict(box=(0, 900, 1350, 2400), fn=_grow))


# 4 hill: gigantic worm wound around the hill
def _coils(ts, t):
    lift = sn(t * 1.4) * 40
    pts = [(120, 1900), (420, 1830), (820, 1850), (1120, 1720), (900, 1610), (520, 1610), (290, 1530), (450, 1410), (780, 1440),
           (1020, 1350), (860, 1240), (560, 1250), (440, 1130), (600, 1050), (850, 1080), (930, 950), (760 + lift * .5, 850), (640 + lift, 720), (840 + lift, 660 + lift * .5)]
    return wyrm(pts, t, 20, 72, 9, 3.0, True, .55 + .4 * max(0, sn(t * 2)), (.4, .6), hs=108)


SCENES["hill"] = dict(bg=sky("#0c1028", "#4a4a72") + stars(8612, 40, 800) + moon(240, 320, 100) + hills(1750, "#1a2c30", 8613, 260),
                      mid='<path d="M60,1920 Q340,1760 480,1220 Q560,860 690,850 Q840,860 900,1230 Q1030,1760 1300,1920Z" fill="#34503a" stroke="#0d0f15" stroke-width="7"/>'
                          + ground(1880, "#2a3a2a", 8614)
                          + "".join(f'<g transform="translate({x},{y})" stroke="#0d0f15" stroke-width="5"><path d="M-30,26 v34 M26,26 v34" fill="none"/><ellipse rx="56" ry="36" fill="#e4e0d4"/><circle cx="56" cy="-14" r="22" fill="#2a2a2e"/></g>'
                                    for x, y in ((220, 2140), (430, 2220), (1060, 2100))),
                      fg=grass(2385, "#1c3024", 8615, 18), glow=glow(700, 800, 360, "#c8e86a", .16),
                      actor=dict(box=(40, 450, 1240, 1990), fn=_coils))


# 5-6 witch: the wise woman explains the plan; the blades appear on the armour
def _witch(ts, t):
    armed = ts > 3.6
    return (human(330, 2200, 1.85, t, "point", expr="calm", look=(1, 0), **WISE)
            + human(960, 2200, 1.85, t, "stand", flip=True, expr="shocked" if ts > 2.2 and not armed else "calm", spikes=armed, hold="sword", look=(1, 0), **KNIGHT))


def _hut():
    s = '<rect width="1350" height="2400" fill="#241a1c"/>'
    s += "".join(f'<rect x="{x}" y="0" width="30" height="1950" fill="#3a2a22" {OUT}/>' for x in (30, 420, 900, 1290))
    s += '<rect x="0" y="880" width="1350" height="34" fill="#3a2a22" stroke="#0d0f15" stroke-width="6"/>'
    s += "".join(f'<path d="M{x},914 v70 q-26,50 0,110 q26,-60 0,-110" fill="#5a7a4a" stroke="#0d0f15" stroke-width="5"/>' for x in (130, 220, 320, 1010, 1130))
    s += f'<g {OUT}><rect x="520" y="1280" width="330" height="360" fill="#0c1428"/><path d="M685,1280 v360 M520,1460 h330" fill="none" stroke-width="14"/></g><circle cx="760" cy="1360" r="40" fill="#ebe6d0"/>'
    s += '<rect x="0" y="1950" width="1350" height="450" fill="#4a362a" stroke="#0d0f15" stroke-width="7"/>'
    return s


SCENES["witch"] = dict(bg=_hut(), mid='<g stroke="#0d0f15" stroke-width="7"><path d="M590,2150 q-60,-170 80,-180 q150,10 90,180Z" fill="#22242c"/><ellipse cx="675" cy="1975" rx="80" ry="18" fill="#6ac84a"/></g>',
                       fg='', glow=glow(675, 1960, 420, "#8aff6a", .3) + glow(120, 1700, 500, "#ff9a3a", .22),
                       actor=dict(box=(60, 1200, 1300, 2260), fn=_witch))


# 7-8 fight: the worm wraps the armoured knight in the river and cuts itself on the blades
def _fight(ts, t):
    sq = cl(ts / 1.2); burst = cl((ts - 2.6) / .8)
    back = wyrm([(40, 2060), (330, 1900), (640, 1780), (960, 1880)], t, 40, 66, 16, 5, False)
    kn = human(620, 2230, 1.9, t, "point", expr="grin" if burst > 0 else "calm", spikes=True, hold="sword", look=(1, -1), **KNIGHT)
    if burst <= 0:
        r = 70 - 6 * sq
        front = wyrm([(960, 1880), (780, 2010 - 20 * sq), (520, 1990 - 20 * sq), (330, 1860), (260, 1560), (400, 1340 + sn(t * 4) * 25)], t, 66, r, 12, 6, True,
                     .85, (.6, .4), hs=100)
        return back + kn + front
    out = kn
    for i, (px, py, a) in enumerate(((220, 2050, -1.0), (420, 1830, -.7), (900, 1850, .8), (1080, 2060, 1.1), (300, 1560, -1.2))):
        dx, dy = a * 150 * burst, (burst * burst) * 380 - 140 * burst + (ts - 3.4 > 0) * (ts - 3.4) * 30
        out += wyrm([(px + dx - 70, py + dy + 30 * a), (px + dx, py + dy - 20), (px + dx + 70, py + dy + 20)], t + i, 46, 46, 10, 6, False)
    return out


SCENES["fight"] = dict(bg=sky("#10142a", "#3a4a6a") + clouds(8616, "#0a0e1e", 8, 700) + treeline(1560, "#121c24", 8617, 260, 520) + ground(1580, "#243024", 8618),
                       mid=water(1760, "#1f4660"), fg=waves(2170, "#17384e", 8619, 4, 28), glow=glow(620, 1700, 520, "#cfe8ff", .18),
                       actor=dict(box=(0, 1150, 1260, 2400), fn=_fight))


# 9-10 father: the old man runs out with open arms; the knight lowers his sword
def _father(ts, t):
    k = cl(ts / 1.6)
    dad = human(1140 - 190 * k, 2190, 1.75, t, "run" if k < 1 else "stand", flip=True, expr="grin", look=(1, 0), **FATHER)
    kn = human(330, 2210, 1.85, t, "stand", expr="shocked" if ts < 4 else "sad", spikes=True, hold="sword", look=(1, 0 if ts < 4 else 1), **KNIGHT)
    return kn + dad


def _castle():
    s = f'<g {OUT} fill="#4a4658"><rect x="700" y="900" width="560" height="800"/><rect x="620" y="720" width="170" height="980"/><rect x="1180" y="760" width="160" height="940"/>'
    s += "".join(f'<rect x="{x}" y="{y}" width="44" height="60"/>' for x, y in ((620, 668), (683, 668), (746, 668), (1180, 708), (1238, 708), (1296, 708), (800, 850), (900, 850), (1000, 850), (1100, 850)))
    s += '<path d="M900,1700 V1430 Q980,1340 1060,1430 V1700Z" fill="#f3c555"/></g>'
    return s + "".join(window(x, y, 54, 90) for x, y in ((680, 900), (840, 1080), (1090, 1080), (1230, 960)))


SCENES["father"] = dict(bg=sky("#141230", "#7a4a62") + stars(8620, 30, 700) + moon(250, 340, 90) + hills(1550, "#1e2a34", 8621, 240) + _castle() + ground(1700, "#33402e", 8622)
                        + road(1710, "#6a5a47", 980, 70, 420),
                        mid='', fg=grass(2385, "#1c3024", 8623, 18), glow=glow(980, 1560, 360, "#ffd98a", .35),
                        actor=dict(box=(60, 1300, 1330, 2260), fn=_father))
