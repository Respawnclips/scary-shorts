"""Scenes for 100-night-marchers (The Night Marchers / huaka'i po, Hawaii, Oahu; ancestral warrior procession folklore).
Animated: the marching warriors (human rig walk with torch, feather helmet and cape), the hiker (walk with lantern, scared, lies face down, gets up)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
HIKER = dict(coat="#3a7a8a", pants="#2a2e3a", hair="#17181d", skin="#d8a878")
WAR = dict(coat="#7a4a28", pants="#7a4a28", hair="#17181d", skin="#a87850", cape="#c8302a", feather="#e8c040", hold="torch")


def march(x, y, s, t, flip=False, ph=0.0):
    return glow(x, y - 330 * s, 230 * s, "#ffa84a", .35) + human(x, y, s, t + ph, "walk", flip=flip, **WAR)


def trail(y0=1600, col="#2a2a22"):
    return (f'<path d="M560,{y0} Q700,{y0 + 300} 560,{y0 + 600} Q300,{y0 + 800} 1400,2400 L-20,2400 Q300,{y0 + 900} 640,{y0 + 600} Q780,{y0 + 300} 700,{y0}Z" fill="{col}" {OUT}/>')


def jungle(y, seed, col="#10261e"):
    return hill_night(y - 120, "#0e2018", seed, 240) + hill_night(y, col, seed + 1, 160) + "".join(coconut_palm(x, y + 60, h, "#173a2c", x) for x, h in ((120, 800), (1180, 950)))


# 0-1 road: a hiker walks the lonely mountain road on Oahu, lantern in hand
def _road(ts, t):
    return human(120 + 700 * cl(ts / 7), 2280, 1.4, t, "walk", hold="lantern", look=(1, 0), **HIKER)


SCENES["road"] = dict(bg=sky("#040a16", "#1e3a3a") + stars(10001, 60, 900) + moon(300, 420, 90) + volcano(900, 1700, 1500, 1050, "#17302c", "#17302c") + fog(1450, 400, "#5a7a80", .3),
                      mid=ground(1900, "#1c2a22", 10002, pebbles=False), fg=grass(2390, "#0e1a14", 10003),
                      glow=glow(700, 2050, 300, "#f3c555", .25),
                      actor=dict(box=(0, 1500, 1350, 2400), fn=_road), focus=[.5, .75])


# 2 march: far down the trail, torches appear and a column of warriors marches toward us
def _march(ts, t):
    o = ""
    for i, (x, y, s) in enumerate(((620, 1780, .45), (730, 1900, .6), (590, 2040, .78), (720, 2200, 1.0))):
        d = 30 * ts
        o += march(x, y + d * (s + .3), s * (1 + .03 * ts), t, ph=i * .9)
    return o


SCENES["march"] = dict(bg=sky("#040810", "#17283a") + stars(10004, 50, 800) + jungle(1700, 10005) + fog(1500, 400, "#4a6a70", .3),
                       mid=ground(1750, "#1a241c", 10006, pebbles=False) + trail(1750), fg="",
                       glow=glow(680, 1900, 600, "#ffa84a", .22),
                       actor=dict(box=(250, 1500, 1100, 2400), fn=_march), focus=[.5, .75])


# 3 hiker: he stops, hears drums, and a row of torches glows on the ridge behind him
def _hiker(ts, t):
    o = ""
    for i in range(6):
        o += march(900 + i * 70, 1560 + i * 6, .3, t, ph=i * .7)
    o += human(420, 2300, 1.5, t, "stand" if ts < 1 else "scared", look=(1, 0), hold="lantern" if ts < 1 else None, **HIKER)
    return o


SCENES["hiker"] = dict(bg=sky("#040810", "#17283a") + stars(10007, 50, 800) + volcano(1000, 1620, 1400, 800, "#12261f", "#12261f"),
                       mid=ground(1650, "#1a241c", 10008, pebbles=False), fg=grass(2390, "#0e1a14", 10009),
                       glow=glow(1100, 1500, 500, "#ffa84a", .25),
                       actor=dict(box=(0, 1300, 1350, 2400), fn=_hiker), focus=[.4, .75])


# 4-5 down: the one rule: do not run, do not look; he lies face down on the trail
def _down(ts, t):
    a = 90 * cl((ts - 1.0) / 1.4)
    o = "".join(march(1000 + i * 90, 1750 + i * 8, .34, t, ph=i * .7) for i in range(5))
    mode = "scared" if ts < 1 else "bow"
    o += f'<g transform="rotate({a:.1f} 500 2130)">' + human(500, 2130, 1.5, t, mode, expr="scared", **HIKER) + '</g>'
    return o


SCENES["down"] = dict(bg=sky("#040810", "#17283a") + stars(10010, 50, 800) + jungle(1800, 10011),
                      mid=ground(1850, "#1a241c", 10012, pebbles=False), fg=grass(2390, "#0e1a14", 10013),
                      glow=glow(1100, 1750, 500, "#ffa84a", .25),
                      actor=dict(box=(0, 1350, 1500, 2400), fn=_down), focus=[.4, .8])


# 6-7 pass: the warriors stride past, huge, only a few steps from where he lies
def _pass(ts, t):
    o = ""
    for i in range(3):
        x = -300 + (ts * 150 + i * 520) % 1700
        o += march(x, 1930, 1.3, t, ph=i * 1.1)
    o += '<g transform="rotate(90 300 2110)">' + human(300, 2110, 1.1, t, "bow", **HIKER) + '</g>'
    return o


SCENES["pass"] = dict(bg=sky("#040810", "#17283a") + stars(10014, 40, 700) + jungle(1650, 10015),
                      mid=ground(1750, "#1a241c", 10016, pebbles=False), fg=grass(2390, "#0e1a14", 10017),
                      glow=glow(675, 1900, 700, "#ffa84a", .25),
                      actor=dict(box=(-250, 1000, 1500, 2400), fn=_pass), focus=[.5, .72])


# 8-9 dawn: morning light; the forest sounds normal again and he slowly stands up
def _dawn(ts, t):
    a = 90 * (1 - cl((ts - .8) / 1.6))
    return f'<g transform="rotate({a:.1f} 675 2200)">' + human(675, 2200, 1.6, t, "stand" if a < 1 else "bow", look=(sn(t) * .8, 0), **HIKER) + '</g>'


SCENES["dawn"] = dict(bg=sky("#3a3a6a", "#f0a870") + glow(675, 1500, 700, "#ffe0a0", .55) + waves(1500, "#2a5a78", 10018, 3, 20) + jungle(1560, 10019, "#1a3a2c"),
                      mid=ground(1900, "#2a4430", 10020, pebbles=False), fg=grass(2390, "#16281e", 10021),
                      glow=glow(675, 1500, 400, "#ffe8b0", .3),
                      actor=dict(box=(100, 1300, 1250, 2400), fn=_dawn), focus=[.5, .72], fog=False)
