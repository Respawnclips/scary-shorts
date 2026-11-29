"""Scenes for 059-wendigo-nl (Algonquian winter spirit, Canada). Animated: the Wendigo (wendigo rig), a trapper (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
TRAPPER = dict(coat="#5a4a6a", pants="#2a2a34", hair="#2a1a12", skin="#c8946a", hat=True)


def wnight(seed, top="#0a1226", bot="#3a5470"):
    return sky(top, bot) + stars(seed, 55, 900)


def drift(x, y, s=1.0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{260 * s}" ry="{50 * s}" fill="#dce6f0" {OUT}/>'


def empty_pot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-120,-170 L120,-170 M-100,-170 Q-130,-30 -70,0 L70,0 Q130,-30 100,-170Z" fill="#3a3d49"/>'
            f'<ellipse cx="0" cy="-170" rx="100" ry="22" fill="#14161b"/><path d="M-100,-170 Q0,-300 100,-170" fill="none" stroke-width="7"/>'
            f'<path d="M-90,6 L-120,40 M90,6 L120,40" stroke-width="8"/></g>')


# 1. frozen forest, the Wendigo stands far away between the pines and starts to walk
SCENES["forest"] = dict(
    bg=wnight(5901) + moon(980, 520, 100) + pineline(1750, "#0f1c24", 5902, 500, 900),
    mid=pineline(1900, "#14262c", 5903, 450, 800, 140) + snow(1950, "#c4d2e4"),
    fg=pine(110, 2400, 1300, "#0c161c") + pine(1260, 2400, 1200, "#0c161c") + fog(1800, 400, "#a8c0dc", .3),
    glow=glow(675, 1500, 700, "#7ff0ff", .08),
    actor=dict(box=(100, 1250, 1250, 2050), fn=lambda ts, t: wendigo(675 + max(0, ts - 2) * 25, 2040, .85, t, "stand" if ts < 2 else "walk", False, (1, 0))),
)

# 2. close-up of the gaunt face and antlers
SCENES["close"] = dict(
    bg=wnight(5911, "#06101c", "#26405a") + glow(675, 1300, 800, "#7ff0ff", .15),
    mid=pineline(1900, "#101e26", 5912, 600, 1000, 130),
    fg='',
    glow=glow(675, 1350, 500, "#7ff0ff", .1),
    actor=dict(box=(60, 700, 1290, 2400), fn=lambda ts, t: wendigo(675, 2330, 1.55, t, "stand", False, (sn(t * .8) * .6, .1))),
)

# 3. a winter without food: empty pot, cold hut, hungry hunter, spirit drifting behind
SCENES["hunger"] = dict(
    bg=wnight(5921, "#101828", "#4a5a74") + moon(300, 560, 90),
    mid=snow(1900, "#c4d2e4") + cabin(380, 1960, 1.55, "#1a1a22", "#5a4a3a", "#e8eef6") + empty_pot(990, 2220, 1.1),
    fg=fog(1850, 300, "#c8d8ec", .3),
    glow='',
    actor=dict(box=(0, 1100, 1350, 2400), fn=lambda ts, t: (
        wendigo(1130 + sn(t * .4) * 20, 1930, .5, t, "stand", True, (-1, 0))
        + human(640, 2330, 1.15, t, "stand", expr="sad", look=(1, .5), **TRAPPER))),
)

# 4. the howl: Wendigo on a ridge under a huge moon
SCENES["howl"] = dict(
    bg=wnight(5931, "#060c1c", "#2a4466") + moon(675, 760, 230) + clouds(5932, "#0a1226", 5, 700, .7),
    mid=hill_night(1950, "#1a2a3a", 5933, 200) + snow(2050, "#c4d2e4"),
    fg=pine(60, 2400, 1100, "#0a141c") + pine(1290, 2400, 1000, "#0a141c") + fog(1950, 350, "#a8c0dc", .3),
    glow='',
    actor=dict(box=(100, 900, 1250, 2200), fn=lambda ts, t: wendigo(675, 2100, 1.1, t, "howl", False, (0, -.5))),
)

# 5. the trapper walks with a lantern, the Wendigo watches from behind the trees
SCENES["trapper"] = dict(
    bg=wnight(5941, "#080e1e", "#2a3e58"),
    mid=pineline(1850, "#0f1c24", 5942, 500, 900, 130) + snow(1950, "#c4d2e4"),
    fg=pine(1170, 2400, 1500, "#0a141c") + pine(1320, 2400, 1300, "#0a141c") + fog(1900, 300, "#a8c0dc", .25),
    glow='',
    actor=dict(box=(0, 1000, 1350, 2400), fn=lambda ts, t: (
        wendigo(930, 2060, .95, t, "reach" if ts > 1.5 else "stand", True, (-1, 0))
        + human(300 + min(ts, 3) * 80, 2330, 1.2, t, "walk" if ts < 3 else "scared", hold="lantern" if ts < 3 else None, expr="calm" if ts < 2.5 else "scared", look=(1, .2), **TRAPPER))),
)

# 6. share your food and keep the fire burning: a fire keeps the dark away
SCENES["fire"] = dict(
    bg=wnight(5951, "#080e1e", "#2a3e58") + pineline(1850, "#0f1c24", 5952, 500, 900),
    mid=snow(1950, "#c4d2e4") + tent(300, 2060, 1.1, "#6a5a48"),
    fg=fog(1900, 300, "#a8c0dc", .2),
    glow=glow(760, 2150, 650, "#ff9a3a", .45),
    actor=dict(box=(0, 1050, 1350, 2400), fn=lambda ts, t: (
        wendigo(160 + 0, 1900, .5, t, "stand", False, (1, 0)) if False else
        wendigo(1180, 1980, .55, t, "stand", True, (-1, 0))
        + campfire(760, 2250, 1.5, t)
        + human(520, 2340, 1.2, t, "reach" if ts % 4 > 2 else "stand", expr="calm", look=(1, .5), **TRAPPER))),
)

# 7. would you walk into those woods tonight? Cabin light and the dark forest
SCENES["end"] = dict(
    bg=wnight(5961, "#05091a", "#1e3350") + moon(1050, 520, 90) + pineline(1800, "#0b161e", 5962, 600, 1000),
    mid=snow(1950, "#b8c8dc") + cabin(300, 2050, 1.2, "#f3c555", "#6a4a30", "#e8eef6"),
    fg=fog(1850, 450, "#a8c0dc", .38),
    glow=glow(300, 1900, 500, "#ffb860", .3),
    actor=dict(box=(0, 1200, 1350, 2300), fn=lambda ts, t: (
        wendigo(960, 2000, 1.0, t, "stand", True, (-1, 0))
        + human(560, 2290, 1.1, t, "back", back=True, look=(1, 0), **TRAPPER))),
)
