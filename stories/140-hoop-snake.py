"""Scenes for 140-hoop-snake (American farm folklore). Animated: the hoop snake (new rig: coils, curls into a ring, rolls, strikes) and a farmer (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
FARM = dict(coat="#8a6a4a", pants="#3a4a6a", hat=True)
DUSK = lambda: sky("#2a2a4a", "#d89a6a") + stars(4, 25, 600)
NIGHT = lambda: sky("#0a0c26", "#3a3258") + stars(7, 70, 900)


def oak(x, y, w=380, h=1500, lean=0, canopy=True, dead=False, swell=0.0):
    col = "#4a3a2c" if not dead else "#5a4c3e"
    g = f'<g {OUT}><path d="M{x - w / 2 - swell},{y} Q{x - w / 2 + 30 - swell * .6},{y - h * .5} {x - w * .32 + lean},{y - h} L{x + w * .32 + lean},{y - h} Q{x + w / 2 - 30 + swell * .6},{y - h * .5} {x + w / 2 + swell},{y}Z" fill="{col}"/>'
    g += f'<path d="M{x - w * .1},{y - 80} Q{x - w * .15},{y - h * .5} {x - w * .05 + lean},{y - h + 60} M{x + w * .15},{y - 200} Q{x + w * .2},{y - h * .6} {x + w * .1 + lean},{y - h + 100}" fill="none" stroke-width="4" opacity=".6"/></g>'
    if canopy:
        for cx, cy, r in ((-260, -40, 230), (0, -150, 280), (270, -30, 230), (-80, 70, 210), (160, 60, 200)):
            g += f'<circle cx="{x + cx + lean}" cy="{y - h + cy}" r="{r}" fill="#1f3a2c" {OUT}/>'
    elif dead:
        g += f'<g fill="none" stroke="{col}" stroke-width="30" stroke-linecap="round" {OUT}><path d="M{x + lean},{y - h} L{x - 280 + lean},{y - h - 190} M{x + lean},{y - h} L{x + 300 + lean},{y - h - 220} M{x - 150 + lean},{y - h - 100} l-90,-200"/></g>'
        g += f'<g fill="none" stroke="{col}" stroke-width="18" stroke-linecap="round"><path d="M{x + lean},{y - h} L{x - 280 + lean},{y - h - 190} M{x + lean},{y - h} L{x + 300 + lean},{y - h - 220}"/></g>'
    return g


def plow(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT} fill="#6a4a2c"><path d="M0,-150 L-170,-160 L-190,-140 L-10,-120Z"/><path d="M-120,-150 L-160,0 L-110,0 L-80,-120Z"/>'
            f'<path d="M-170,0 L-100,0 L-70,-30 L-170,-30Z" fill="#9aa0ac"/></g>')


def hills(y=1500, col="#2c3c2c"):
    return dunes(y, col, 3, 200, 460)


# 1. hill: the snake rears up, tongue flicking
def _hill(ts, t):
    return hoopsnake(800, 1720, 2.1, t, "coil", look=(1, 0))


SCENES["hill"] = dict(bg=DUSK() + moon(240, 500, 100, "#f0ecd8") + hills(1400, "#3a4a34"), mid=hills(1650, "#2a3a28") + ground(1720, "#26361f"), fg=grass(2330, "#1c2a18") + bush(-40, 2400, 1.6, "#1f3326"),
                      glow=glow(675, 1700, 800, "#ffb070", .2), actor=dict(box=(0, 850, 1350, 1800), fn=_hill))


# 2. close-up: it curls and bites its own tail
def _tail(ts, t):
    return hoopsnake(675, 2020, 2.6, t, "loop", k=min(1.0, .12 + ts * .3), look=(0, 0))


SCENES["tail"] = dict(bg=NIGHT() + treeline(1500, "#1a2a24", 4, 300, 520, 95), mid=ground(1750, "#26361f") + grass(1800, "#1c2a18"), fg="", glow=glow(675, 1600, 700, "#e8f2a8", .16),
                      actor=dict(box=(60, 1050, 1290, 2120), fn=_tail))


# 3. it rolls downhill like a wheel
def _roll(ts, t):
    sx = -320 + ts * 560
    return hoopsnake(sx, 2080, 1.5, t, "roll")


SCENES["roll"] = dict(bg=DUSK() + hills(1350, "#3a4a34"), mid=hills(1700, "#2a3a28") + ground(2050, "#3a3a28") + road(1750, "#6a5a47", 675, 30, 700),
                      fg="".join(f'<path d="M{x},{y} h260" stroke="#d8d0b0" stroke-width="6" opacity=".35" stroke-linecap="round"/>' for x, y in ((100, 1500), (700, 1620), (300, 1900), (900, 2300), (-50, 2200))),
                      glow="", actor=dict(box=(0, 1550, 1350, 2150), fn=_roll))


# 4. the farmer plows his field and notices it far away
def _plow(ts, t):
    fx = 300 + ts * 34
    o = plow(fx - 70, 2300, 1.6) + human(fx, 2300, 1.7, t, "walk" if ts < 2.4 else "point", look=(1, 0), expr="calm" if ts < 2.4 else "shocked", **FARM)
    o += hoopsnake(1100 - ts * 40, 1780, .8, t, "roll") if ts > 1.0 else ""
    return o


SCENES["plow"] = dict(bg=DUSK() + hills(1350, "#3a4a34"), mid=hills(1700, "#2a3a28") + ground(1780, "#4a3a28") + "".join(f'<path d="M-20,{y} Q675,{y - 30} 1370,{y}" stroke="#2a1e16" stroke-width="10" fill="none"/>' for y in (1950, 2100, 2250)), fg="",
                      glow=glow(675, 1500, 800, "#ffb070", .2), actor=dict(box=(0, 1500, 1350, 2400), fn=_plow))


# 5. it charges: farmer runs, hoop snake chases
def _chase(ts, t):
    fx = 360 + ts * 120
    sx = -300 + ts * 480
    return hoopsnake(sx, 2150, 1.7, t, "roll") + human(fx, 2320, 1.7, t, "run", look=(1, 0), expr="scared", **FARM)


SCENES["chase"] = dict(bg=NIGHT() + moon(1000, 480, 110, "#f0ecd8") + hills(1500, "#2a3a2c"), mid=ground(1900, "#2c3a22") + fence(1950), fg=grass(2380, "#1c2a18"), glow=glow(1000, 480, 600, "#f0ecd8", .12),
                       actor=dict(box=(0, 1500, 1350, 2400), fn=_chase))


# 6. he dives behind the oak: the stinger strikes the trunk
def _tree(ts, t):
    o = hoopsnake(655, 2050, 1.3, t, "strike", look=(1, 0))
    o += human(1120, 2330, 1.6, t, "scared", look=(-1, 0), **FARM)
    return o


SCENES["tree"] = dict(bg=NIGHT() + hills(1600, "#1a2a22"), mid=ground(1900, "#2c3a22") + oak(830, 2330, 380, 1600, 0), fg="", glow=glow(500, 1800, 600, "#f0ecd8", .1),
                      actor=dict(box=(0, 1500, 1350, 2400), fn=_tree))


# 7. next morning: the swollen, dead tree
def _dead(ts, t):
    return human(330, 2330, 1.7, t, "scared", look=(1, 0), expr="shocked", **FARM)


SCENES["dead"] = dict(bg=sky("#6a5a7a", "#f0b878") + hills(1650, "#5a5a44"), mid=ground(1950, "#4a4a30") + oak(940, 2330, 380, 1400, 0, canopy=False, dead=True, swell=70)
                      + '<path d="M740,1760 L860,1790 L740,1815Z" fill="#c8ced8" stroke="#0d0f15" stroke-width="5"/>', fg="", glow=glow(300, 1700, 900, "#ffd0a0", .25),
                      actor=dict(box=(0, 1300, 700, 2400), fn=_dead))
