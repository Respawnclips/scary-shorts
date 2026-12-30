"""Scenes for 154-beast-of-busco. Animated: the giant turtle (new rig busco: swims, rises, walks, face), farmer and townsfolk (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
FARM = dict(coat="#6a7a8a", pants="#3a4a6a", skin="#d8a880", hair="#5a4a3a", hat=True)
NIGHT = lambda sd=5: sky("#0a0e24", "#2c3a5a") + stars(sd, 60, 900)
WATERY = 1800


def boat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-230,-60 L230,-60 L170,40 L-170,40Z" fill="#6a4a2c"/><path d="M-230,-60 H230" stroke-width="8"/></g>')


# 1. two fishermen in a small boat on a still lake; a huge shape glides under the water
def _lake(ts, t):
    return busco(760, WATERY + 110, 1.3, t, "swim", rise=0.45 + 0.1 * sn(t))


SCENES["lake"] = dict(bg=NIGHT(4) + moon(300, 560, 130) + treeline(1700, "#10151f", 5, 220, 420) + reeds(1760, 6, 14, "#1c2a24"),
                      mid=lakewater(WATERY, "#14283e", "#1e3c58", 7) + boat(330, WATERY + 40, 1.1) + person(250, WATERY - 10, 1.2, coat="#6a4a2c", hat=True) + person(400, WATERY - 10, 1.2, coat="#3a5a6a", hat=True, scared=True),
                      fg=reeds(2420, 8, 12, "#10191a"), glow=glow(300, 560, 700, "#ebe6d0", .12), actor=dict(box=(300, 1300, 1350, 2200), fn=_lake))


# 2. the beast rises: big close-up of the turtle's head and shell
def _turtle(ts, t):
    r = min(1.0, .5 + ts * .35)
    return busco(300, 2100, 1.75, t, "swim", rise=r, look=(sn(t * .6) * .5, 0), mouth=.2 * (ts > 1))


SCENES["turtle"] = dict(bg=sky("#0a1020", "#1c2a3a") + stars(9, 40, 700), mid=lakewater(1900, "#14283e", "#1e3c58", 9), fg="", glow=glow(900, 1300, 600, "#ffe27a", .1),
                        actor=dict(box=(0, 900, 1350, 2400), fn=_turtle))


# 3. the old farmer by the pond, remembering what he saw
def _farm(ts, t):
    return human(500 + ts * 25, 2330, 1.6, t, "scared" if ts > 1.2 else "stand", expr="shocked" if ts > 1.2 else "calm", look=(1, 0), **FARM)


SCENES["farm"] = dict(bg=NIGHT(11) + treeline(1600, "#10151f", 12, 240, 460) + farmhouse(240, 1800, 1.1, snow_=False),
                      mid=ground(1850, "#1e241c", 13) + lakewater(2050, "#14283e", "#1e3c58", 14) + fence(1860, "#3a2f26", 170),
                      fg=reeds(2420, 15, 10, "#10191a"), glow=glow(400, 1600, 500, "#ffcf6a", .14), actor=dict(box=(0, 1500, 1350, 2400), fn=_farm))


# 4. crowds, cars and police flood the little town
def _crowd(ts, t):
    o = human(150 + ts * 60, 2330, 1.4, t, "walk", coat="#8a3a3a", expr="grin", look=(1, 0))
    o += human(430 + ts * 60, 2340, 1.3, t + 1, "walk", coat="#3a6a5a", expr="calm", look=(1, 0))
    o += human(1000, 2330, 1.5, t, "point", flip=True, coat="#2a3a6a", pants="#2a3a6a", hat=True, expr="calm", look=(-1, 0))
    return o


SCENES["crowd"] = dict(bg=sky("#1a2240", "#e8905a") + stars(16, 10, 300) + hotel(300, 1700, .45, rows=3, cols=3) + farmhouse(900, 1700, .9, snow_=False),
                       mid=ground(1700, "#2c2a2c", 17) + road(1710, "#3a3840", 675, 80, 760) + car(1050, 1900, .7, 0, False, "#6a2a2a", False, 1.0, False),
                       fg="", glow=glow(900, 1500, 600, "#ffb060", .2), actor=dict(box=(0, 1500, 1350, 2400), fn=_crowd))


# 5. men pump the lake nearly dry; the turtle plods across the mud
def _pump(ts, t):
    o = busco(200 + ts * 90, 2150, 1.2, t, "walk", look=(1, 0))
    o += human(1050, 2330, 1.4, t, "point", flip=True, expr="shocked", look=(-1, 0), **FARM)
    return o


SCENES["pump"] = dict(bg=NIGHT(18) + treeline(1500, "#10151f", 19, 220, 440),
                      mid=ground(1700, "#3a3022", 20) + '<path d="M-20,1760 Q675,1700 1370,1760 L1370,2420 L-20,2420Z" fill="#4a3a2c" stroke="#0d0f15" stroke-width="6"/>'
                          + '<path d="M60,1850 q200,-30 400,0 M600,1900 q260,-40 500,0" fill="none" stroke="#2a2018" stroke-width="8"/>'
                          + '<g stroke="#0d0f15" stroke-width="6"><rect x="1120" y="1650" width="40" height="240" fill="#6a6a70"/><path d="M1140,1670 Q900,1700 700,1900" fill="none" stroke="#5a5a62" stroke-width="22"/></g>',
                      fg="", glow=glow(1000, 1500, 600, "#ffcf6a", .12), actor=dict(box=(0, 1400, 1350, 2400), fn=_pump))


# 6. the dam breaks and the water rushes back; the beast slips under
def _flood(ts, t):
    lvl = 2200 - min(1, ts / 2.4) * 520
    o = busco(640, lvl + 40, 1.2, t, "swim", rise=max(.15, 1 - ts * .3))
    o += (f'<path d="M-20,{lvl:.0f} ' + ''.join(f'Q{i * 100 + 30},{lvl + 14 * sn(t * 3 + i):.0f} {i * 100 + 80},{lvl:.0f} ' for i in range(14))
          + f'L1370,2420 L-20,2420Z" fill="#14283e" stroke="#0d0f15" stroke-width="6"/>')
    return o


SCENES["flood"] = dict(bg=NIGHT(22) + treeline(1500, "#10151f", 23, 220, 440) + '<path d="M900,1500 L1350,1400 V2000 H900Z" fill="#6a5a44" stroke="#0d0f15" stroke-width="6"/><path d="M900,1500 L1010,1700 L960,1900 M1100,1480 l60,300" fill="none" stroke="#0d0f15" stroke-width="6"/>',
                       mid=ground(1900, "#2a2218", 24), fg="", glow=glow(900, 1700, 500, "#9fd0ff", .12), actor=dict(box=(0, 1000, 1350, 2400), fn=_flood))


# 7. Turtle Days festival: parade and a stone turtle statue, daytime colours
def _fest(ts, t):
    o = human(160 + ts * 50, 2330, 1.4, t, "dance", coat="#c8503a", expr="grin", look=(1, 0))
    o += human(520 + ts * 50, 2340, 1.3, t + 1, "cheer", coat="#3a8a5a", expr="grin", look=(1, 0))
    o += human(1150, 2330, 1.4, t + 2, "wave", flip=True, coat="#2a5aa8", expr="grin", look=(-1, 0))
    return o


def _statue(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-200,0 Q-210,-160 0,-180 Q210,-160 200,0Z" fill="#8a8a82"/><path d="M-110,-110 Q0,-150 110,-110 M0,-170 V-20" fill="none" stroke-width="5"/>'
            '<path d="M180,-60 Q250,-80 260,-20 Q240,0 190,-10Z" fill="#8a8a82"/><circle cx="230" cy="-42" r="7" fill="#0d0f15" stroke="none"/></g>')


SCENES["fest"] = dict(bg=sky("#2a4a8a", "#f0c080") + clouds(5, "#e8dccc", 5, 700, .7) + hotel(260, 1750, .5, rows=3, cols=3, wall="#8a6a5a") + hotel(1100, 1750, .45, rows=3, cols=3, wall="#6a7a8a"),
                      mid=ground(1750, "#6a6a5a", 25) + road(1760, "#7a7a72", 675, 100, 780) + _statue(675, 2000, 1.2)
                          + ''.join(f'<path d="M{80 + i * 160},1450 L{160 + i * 160},1500" stroke="#0d0f15" stroke-width="3"/><path d="M{80 + i * 160},1450 l40,70 l40,-70Z" fill="{["#d8503a", "#f0c040", "#3a8a5a", "#2a5aa8"][i % 4]}" stroke="#0d0f15" stroke-width="3"/>' for i in range(8)),
                      fg="", glow=glow(1000, 600, 800, "#fff0c0", .3), actor=dict(box=(0, 1500, 1350, 2400), fn=_fest))


# 8. back at the lake at night: the shell slowly rises again
def _end(ts, t):
    return busco(640, 1400, 1.25, t, "face", look=(0, 0), mouth=.1)


SCENES["end"] = dict(bg=sky("#05080f", "#142030") + stars(26, 20, 700), mid=lakewater(1950, "#0e1c2c", "#162c40", 27), fg="",
                     glow=glow(675, 1300, 700, "#ffe27a", .12), actor=dict(box=(0, 700, 1350, 2400), fn=_end))
