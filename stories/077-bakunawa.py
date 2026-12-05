"""Scenes for 077-bakunawa. Animated: the Bakunawa (new bakunawa() rig) and the villagers (human rig with pots and sticks)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))


def mn(x, y, r):
    return moon(x, y, r, "#f4ecc4")


def sea(y=1500, seed=7701):
    return waves(y, "#14465a", seed, 9, 30)


def hut(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-120,0 V90 M120,0 V90 M0,0 V90" stroke-width="18" stroke="#3a2a1e"/>'
            '<rect x="-140" y="-170" width="280" height="180" fill="#8a6438"/><path d="M-190,-160 L0,-320 L190,-160Z" fill="#a8863a"/>'
            '<rect x="-40" y="-110" width="80" height="110" fill="#f3c555"/></g>')


def drum(x, y):
    return (f'<g {OUT}><path d="M{x - 80},{y} L{x - 60},{y + 190} H{x + 60} L{x + 80},{y}Z" fill="#8a3a2a"/><ellipse cx="{x}" cy="{y}" rx="80" ry="28" fill="#e8d8b0"/>'
            f'<path d="M{x - 70},{y + 30} l40,140 l30,-135 l30,135 l40,-140" fill="none"/></g>')


def sky7():
    return sky("#0a1230", "#2e5878") + stars(7702, 70, 1100)


MOONS = [(230, 560, 66), (420, 360, 58), (640, 260, 78), (880, 330, 54), (1100, 500, 70), (1020, 760, 46), (330, 800, 48)]
V1 = dict(coat="#a8503a", pants="#2c2a30", skin="#b8865c", hair="#17120e")
V2 = dict(coat="#3a6a5a", pants="#3a2a22", skin="#a8764c", hair="#17120e", longhair=True, skirt="#6a3a6a")
V3 = dict(coat="#b88a34", pants="#2c3040", skin="#c8966a", hair="#2a1a10")

SCENES["sevenmoons"] = dict(
    bg=sky7() + "".join(mn(*m) for m in MOONS) + sea(1550),
    mid=ground(1950, "#7a6444", 7703) + hut(1100, 1900, 1.1),
    fg='', glow='',
    actor=dict(box=(0, 1400, 900, 2300), fn=lambda ts, t: human(330, 2180, 1.4, t, "point", look=(1, -1), **V1)
               + human(620, 2210, 1.15, t + 1, "stand", look=(0, -1), **V2)),
)
SCENES["rise"] = dict(
    bg=sky7() + mn(250, 380, 100) + mn(620, 250, 60) + mn(1080, 420, 72),
    mid='', fg=sea(1500, 7704), glow='',
    actor=dict(box=(0, 300, 1350, 2400), fn=lambda ts, t: bakunawa(600, 1850 - cl(ts / 2.2) * 1050, 1.15, t, mouth=.1 + .3 * cl(ts - 2), base=(380, 1000), look=(-1, -1))),
)


def _swallow(ts, t):
    c = ts % 3.0
    g = cl(c / 1.2) if c < 1.4 else cl(1 - (c - 1.4) / .3)
    s = bakunawa(680, 760, 1.15, t, mouth=g, base=(380, 1000), moon_in=cl((c - 1.6) / 1.4) if c > 1.6 else 0, look=(-1, 0))
    if c < 1.7:
        k = cl((c - .8) / .8)
        x, y, r = 150 + k * 300, 620 + k * 160, 80 * (1 - .5 * k)
        s += glow(x, y, r * 2.4, "#fff4c0", .6) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#f4ecc4" {OUT}/>'
    return s


SCENES["swallow"] = dict(
    bg=sky("#160c30", "#4a3a68") + stars(7705, 60, 1100) + mn(1100, 300, 60),
    mid='', fg=sea(1650, 7706), glow='', actor=dict(box=(0, 250, 1350, 2400), fn=_swallow),
)


def _run(ts, t):
    return (human(560 + ts * 110, 2150, 1.35, t, "run", hold="pot", hold_l="stick", expr="scared", **V1)
            + human(360 + ts * 110, 2260, 1.4, t + .3, "run", hold="pot", expr="shocked", **V2)
            + human(160 + ts * 115, 2180, 1.25, t + .6, "run", hold="stick", expr="scared", **V3))


SCENES["run"] = dict(
    bg=sky7() + mn(980, 380, 120) + sea(1450, 7707) + hut(200, 1650, 1.2) + hut(1120, 1700, 1.0),
    mid=ground(1800, "#6a5438", 7708), fg='', glow=glow(200, 1580, 260, "#f3c555", .35),
    actor=dict(box=(0, 1400, 1350, 2400), fn=_run),
)


def _bang(ts, t):
    s = (human(300, 2150, 1.5, t, "cheer", hold="pot", hold_l="stick", look=(0, -1), **V1)
         + human(1050, 2150, 1.45, t + .35, "cheer", hold="stick", hold_l="pot", look=(0, -1), **V2)
         + human(670, 2080, 1.35, t + .7, "dance", hold="stick", hold_l="stick", look=(0, -1), **V3) + drum(680, 2060))
    for k, (x, y) in enumerate(((330, 1300), (690, 1380), (1040, 1290), (180, 1560), (1200, 1580))):
        p = (t * 2.2 + k * .37) % 1
        r = 30 + p * 110
        s += (f'<path d="M{x - r:.0f},{y} l-50,-14 M{x + r:.0f},{y} l50,-14 M{x},{y - r:.0f} v-50 M{x - r * .7:.0f},{y - r * .7:.0f} l-34,-34 M{x + r * .7:.0f},{y - r * .7:.0f} l34,-34" '
              f'fill="none" stroke="#ffe27a" stroke-width="11" opacity="{1 - p:.2f}"/>')
    return s


SCENES["bang"] = dict(
    bg=sky("#1a1030", "#6a3a4a") + stars(7709, 40, 800) + mn(675, 420, 90) + sea(1600, 7710),
    mid=ground(1850, "#6a5438", 7711), fg='', glow=glow(675, 2100, 600, "#ffb02a", .2),
    actor=dict(box=(0, 1100, 1350, 2400), fn=_bang),
)


def _spit(ts, t):
    k = cl((ts - .6) / 1.4)
    s = bakunawa(820, 880, 1.05, t, mouth=1.0 if ts > .3 else .3, base=(300, 950), moon_in=.7 * (1 - cl(ts / .6)) if ts < .6 else 0, look=(-1, -1))
    if ts > .6:
        x, y, r = 500 - k * 260, 900 - k * 500 - sn(k * math.pi) * 80, 50 + k * 60
        s += glow(x, y, r * 3, "#fff4c0", .6) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#f4ecc4" {OUT}/>'
    return s


SCENES["spit"] = dict(
    bg=sky7(), mid='', fg=sea(1700, 7712), glow='', actor=dict(box=(0, 150, 1350, 2400), fn=_spit),
)


SCENES["eclipse"] = dict(
    bg=sky("#14081c", "#5a2a34") + stars(7713, 60, 1000) + glow(675, 520, 520, "#d8502a", .55)
    + f'<circle cx="675" cy="520" r="190" fill="#b8442a" {OUT}/><circle cx="610" cy="470" r="150" fill="#3a0e18" opacity=".6"/>' + treeline(1750, "#1a1020", 7714, 300, 550, 130),
    mid=ground(1800, "#4a3428", 7715) + hut(180, 1850, 1.0), fg='', glow='',
    actor=dict(box=(200, 1400, 1350, 2400), fn=lambda ts, t: human(520, 2160, 1.5, t, "cheer", hold="pot", hold_l="stick", look=(0, -1), **V3)
               + human(950, 2190, 1.4, t + .4, "cheer", hold="stick", hold_l="pot", look=(0, -1), **V2)),
)
