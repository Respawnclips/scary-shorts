"""Scenes for 146-leshy (Slavic forest spirit). Animated: the Leshy (new rig: grows pine-tall, beckons, laughs, backwards shoes) and the lost traveler (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
TRV = dict(coat="#7a4a2c", pants="#2a2a36", hat=True)
NIGHT = lambda sd=5: sky("#05100f", "#24443c") + stars(sd, 50, 800)
WOODS = lambda: pineline(1500, "#0b1816", 4, 500, 820, 120) + pineline(1650, "#0f2220", 8, 420, 700, 100)


def _tree_mark(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70,0 L-54,-900 L54,-900 L70,0Z" fill="#1c1a14" {OUT}/>'
            f'<path d="M-24,-520 L24,-440 M24,-520 L-24,-440" stroke="#e8d8a8" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-50,-300 q-20,10 -30,40 M40,-640 q30,20 40,50" stroke="#0d0f15" stroke-width="5" fill="none"/></g>')


# 1. a traveler enters the dark forest, something watches from far behind a pine
def _edge(ts, t):
    o = leshy(1020, 1900, .5, t, "stand", look=(-1, 0), alpha=.8)
    o += human(120 + ts * 90, 2330, 1.45, t, "walk", hold="lantern", expr="calm", look=(1, 0), **TRV)
    return o


SCENES["edge"] = dict(bg=NIGHT() + moon(280, 460, 110, "#dfe8d8") + WOODS(), mid=ground(1900, "#16221c") + grass(2000, "#1a2c22", 3, 14),
                      fg=trunk(-60, 230, "#0c1210", 40) + trunk(1180, 240, "#0c1210", -50) + fog(2050, 260, "#7fa090", .25),
                      glow=glow(500, 1950, 500, "#ffcf6a", .12), actor=dict(box=(0, 1500, 1350, 2400), fn=_edge))


# 2. the Leshy grows as tall as the pines
def _giant(ts, t):
    kk = 1.0 + 1.5 * min(1, ts / 1.8)
    o = leshy(760, 1980, .9, t, "loom", k=kk, look=(-1, 0))
    o += human(250, 2340, 1.1, t, "scared", expr="scared", look=(1, -.5), hold="lantern", **TRV)
    return o


SCENES["giant"] = dict(bg=NIGHT(9) + moon(1050, 380, 100, "#dfe8d8") + WOODS(), mid=ground(2150, "#16221c"),
                       fg=fog(1900, 400, "#7fa090", .22), glow=glow(760, 1300, 700, "#9fff7a", .1), actor=dict(box=(0, 0, 1350, 2400), fn=_giant))


# 3. close-up: shoes on the wrong feet, no shadow
def _shoes(ts, t):
    return leshy(675, 2320, 1.9, t, "stand", look=(sn(t * .7), 0))


SCENES["shoes"] = dict(bg=sky("#08150f", "#2c4a3a") + pineline(1700, "#0b1816", 6, 500, 800, 130), mid=ground(2150, "#2a3a2a", 7) + grass(2250, "#33503a", 9, 20),
                       fg="", glow=glow(675, 2300, 600, "#e8f4c8", .22), actor=dict(box=(0, 700, 1350, 2400), fn=_shoes))


# 4. a voice copies the traveler's calls from behind a tree
def _copy(ts, t):
    o = human(330, 2330, 1.5, t, "scared", expr="shocked", look=(1, 0), hold="lantern", **TRV)
    o += leshy(900, 2300, 1.2, t, "beckon", look=(-1, 0), flip=False)
    ring = ((ts * .9) % 1.0)
    o += f'<ellipse cx="540" cy="1700" rx="{40 + ring * 120:.0f}" ry="{26 + ring * 80:.0f}" fill="none" stroke="#9fff7a" stroke-width="6" opacity="{(1 - ring) * .6:.2f}"/>'
    return o


SCENES["copy"] = dict(bg=NIGHT(14) + WOODS(), mid=ground(2100, "#16221c", 11), fg=trunk(960, 260, "#0c1210", -20) + trunk(-80, 220, "#0c1210", 50) + fog(1950, 300, "#7fa090", .25),
                      glow=glow(400, 2000, 500, "#ffcf6a", .12), actor=dict(box=(0, 1000, 1000, 2400), fn=_copy))


# 5. the same marked tree, again and again
def _loop(ts, t):
    return human(100 + ((ts * 150) % 1100), 2330, 1.5, t, "walk", hold="lantern", expr="shocked", look=(1, 0), **TRV)


SCENES["loop"] = dict(bg=NIGHT(21) + WOODS(), mid=ground(2150, "#16221c", 13) + _tree_mark(980, 2150, 1.6), fg=trunk(-80, 200, "#0c1210", 40) + fog(2000, 300, "#7fa090", .28),
                      glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_loop))


# 6. coat inside out, shoes swapped
def _inside(ts, t):
    c = TRV["coat"] if ts < 1.3 else "#d8c8a0"
    o = human(560, 2340, 1.7, t, "reach" if ts < 1.3 else "stand", expr="calm" if ts > 1.3 else "scared", look=(1, 0), hold="lantern", **dict(TRV, coat=c))
    return o


SCENES["inside"] = dict(bg=sky("#08150f", "#2c4a3a") + pineline(1800, "#0b1816", 3, 520, 820, 130), mid=ground(2200, "#2a3a2a", 4),
                        fg="", glow=glow(560, 1900, 700, "#ffcf6a", .14), actor=dict(box=(100, 1400, 1100, 2400), fn=_inside))


# 7. the trail appears at dawn, the Leshy waves goodbye
def _dawn(ts, t):
    o = leshy(1050, 1850, .55, t, "beckon", look=(-1, 0), alpha=max(.15, .8 - ts * .12))
    o += human(420 + ts * 40, 2330, 1.4, t, "walk", hold="lantern", expr="calm", look=(1, 0), **TRV)
    return o


SCENES["dawn"] = dict(bg=sky("#2a2a50", "#e8a070") + stars(3, 10, 500) + pineline(1650, "#1a2a28", 5, 480, 760, 120), mid=ground(1900, "#2a3a2a") + road(1900, "#8a7050", 675, 110, 900),
                      fg=trunk(1160, 220, "#0c1210", -40) + fog(2000, 260, "#f0c8a0", .2), glow=glow(675, 1650, 900, "#ffd090", .3), actor=dict(box=(0, 1500, 1350, 2400), fn=_dawn))
