"""Scenes for 129-tunguska (Siberia, 30 June 1908). Animated: the fireball (fireball rig), a Siberian herder, a Londoner and the 1927 expedition leader (human rig)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
DAWN = lambda: sky("#2a3a6a", "#e8a070") + stars(3, 30, 500)


def taiga(y, col="#10241c", seed=2):
    return pineline(y, col, seed, 420, 760, 100)


def felled(cx, cy, n=44, seed=1, col="#3a2a20", L=(240, 420), spread=900):
    """Trunks lying flat, all pointing away from the blast centre (cx, cy)."""
    r = random.Random(seed); o = ""
    for i in range(n):
        x = r.randint(-40, 1390); y = r.randint(cy, 2300)
        dx, dy = x - cx, (y - cy) * .35
        d = math.hypot(dx, dy) or 1; ln = r.randint(*L)
        o += (f'<path d="M{x},{y} l{dx / d * ln:.0f},{dy / d * ln * .5:.0f}" stroke="#0d0f15" stroke-width="40" stroke-linecap="round"/>'
              f'<path d="M{x},{y} l{dx / d * ln:.0f},{dy / d * ln * .5:.0f}" stroke="{col}" stroke-width="28" stroke-linecap="round"/>')
    return o


def newspaper(x, y, s=1.0, rot=0.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT}><rect x="-130" y="-90" width="260" height="180" fill="#e8e0c8"/>'
            '<path d="M-110,-60 h100 M-110,-36 h100 M-110,-12 h100 M-110,12 h100 M10,-60 h100 M10,-36 h100 M10,-12 h100 M10,12 h100 M-110,50 h220" stroke="#5a5448" stroke-width="7" fill="none"/></g>')


def lamp(x, y, s=1.0, on=True):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M0,0 V-520" stroke-width="22" fill="none"/><rect x="-40" y="-600" width="80" height="90" fill="{"#f3c555" if on else "#555"}"/>'
            '<path d="M-52,-600 L0,-650 L52,-600Z" fill="#2a2a30"/></g>')


# 1. a fireball splits the dawn sky over the taiga
def _fire(ts, t):
    return fireball(1500 - 430 * ts, 330 + 200 * ts, 1.5, t, -1.0, -.45, face=False)


SCENES["sky"] = dict(bg=DAWN() + clouds(5, "#5a4a6a", 4, 900, .6), mid=taiga(1750), fg=grass(2360, "#0c1a14", 32, 16), glow="",
                     actor=dict(box=(0, 0, 1350, 1500), fn=_fire), focus=[.6, .35], fog=False)


# 2. the flash: a herder shields his eyes
def _flash(ts, t):
    o = human(620, 2250, 1.9, t, "scared", coat="#7a5a3a", pants="#2a2a34", hat=True, expr="shocked", look=(0, -1))
    k = cl(1 - abs(ts - .5) / 1.6) ** 2
    return o + f'<rect x="-50" y="0" width="1450" height="2400" fill="#fffbe8" opacity="{k:.2f}"/>'


SCENES["flash"] = dict(bg=DAWN() + glow(900, 700, 800, "#fff2b8", .7), mid=taiga(1800), fg=grass(2360, "#0c1a14", 32, 16), glow="",
                       actor=dict(box=(0, 0, 1350, 2400), fn=_flash), focus=[.46, .7], fog=False)


# 3. eighty million trees lie flat
def _hunter(ts, t):
    return human(300 + 80 * ts, 2060, 1.4, t, "walk" if ts < 2.0 else "scared", coat="#7a5a3a", pants="#2a2a34", hat=True, expr="shocked", look=(1, 0))


SCENES["trees"] = dict(bg=sky("#5a6a8a", "#e8c8a0") + glow(1000, 900, 700, "#fff0c0", .4), mid=ground(1500, "#3a3a2c") + felled(675, 1450, 26, 3, "#3a2a20", (200, 360)),
                       fg=felled(675, 1500, 14, 8, "#2a1c14", (280, 460)), glow="", actor=dict(box=(0, 1000, 1350, 2400), fn=_hunter), focus=[.3, .78], fog=False)


# 4. that night, London is bright enough to read by
def _london(ts, t):
    o = human(560, 2300, 1.7, t, "stand", coat="#4a4a5a", pants="#22252d", hat=True, hair="#2a2018", look=(.4, -.6), mustache="#3a2a20")
    return o + newspaper(960, 1980 + 12 * sn(t * 2), 1.2, -6 + 3 * sn(t * 1.5))


def _row(y, seed):
    r = random.Random(seed); o = ""
    for i in range(7):
        w = 190; x = i * w - 30; h = r.randint(420, 700)
        o += f'<rect x="{x}" y="{y - h}" width="{w - 6}" height="{h}" fill="{r.choice(["#6a5a52", "#5a5260", "#74645a"])}" {OUT}/>'
        for k in range(h // 130):
            o += f'<rect x="{x + 30}" y="{y - h + 40 + k * 130}" width="40" height="64" fill="#3a3a58" stroke="#0d0f15" stroke-width="4"/><rect x="{x + 100}" y="{y - h + 40 + k * 130}" width="40" height="64" fill="#3a3a58" stroke="#0d0f15" stroke-width="4"/>'
    return o


SCENES["london"] = dict(bg=sky("#9aa8c8", "#f0e0c0") + stars(2, 14, 500) + glow(675, 500, 900, "#fff4c8", .5), mid=_row(1900, 4) + f'<rect x="-20" y="1900" width="1400" height="600" fill="#4a4a50" {OUT}/>',
                        fg=lamp(210, 2400, 1.0, False), glow="", actor=dict(box=(100, 1500, 1350, 2400), fn=_london), focus=[.5, .72], fog=False)


# 5. 1927: an expedition leader trudges into the silent forest
def _kulik(ts, t):
    return human(-100 + 380 * ts, 2150, 1.5, t, "walk", coat="#5a6a4a", pants="#3a3226", hat=True, beard="#4a3a2a", look=(1, 0), hold=None)


SCENES["kulik"] = dict(bg=sky("#6a7a96", "#d8c8a8") + clouds(6, "#8a8ea0", 3, 700, .6), mid=ground(1560, "#4a4a38") + f'<path d="M0,1560 q300,-70 700,-30 t650,30" fill="none"/>' + felled(260, 1500, 40, 5, "#3a2c20", (220, 420)),
                      fg=felled(675, 1600, 12, 11, "#2a1c14", (300, 480)), glow="", actor=dict(box=(0, 1400, 1350, 2350), fn=_kulik), focus=[.4, .75], fog=False)


# 6. no crater, only matchstick trees
def _look(ts, t):
    return human(480, 2230, 1.8, t, "point" if ts > .7 else "stand", coat="#5a6a4a", pants="#3a3226", hat=True, beard="#4a3a2a", expr="shocked", look=(1, 0))


SCENES["silent"] = dict(bg=sky("#76849c", "#e0d0b0"), mid=ground(1450, "#4a4a38") + felled(1000, 1420, 60, 7, "#3a2c20", (240, 480)),
                        fg=felled(675, 1700, 10, 13, "#2a1c14", (300, 480)), glow="", actor=dict(box=(100, 1300, 1000, 2400), fn=_look), focus=[.4, .72], fog=False)


# 7. what really came down?
def _up(ts, t):
    return human(600, 2300, 1.8, t, "stand", coat="#7a5a3a", pants="#2a2a34", hat=True, expr="calm", look=(.3, -1))


SCENES["end"] = dict(bg=sky("#1a2448", "#9a6a7a") + stars(13, 120, 1300) + glow(1000, 500, 500, "#ffd8a0", .25), mid=taiga(1800, "#0e1c18", 5),
                     fg=grass(2370, "#0a140e", 32, 16), glow="", actor=dict(box=(100, 1300, 1100, 2400), fn=_up), focus=[.45, .74])
