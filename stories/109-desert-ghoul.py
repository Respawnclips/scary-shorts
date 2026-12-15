"""Scenes for 109-desert-ghoul (the shape-shifting ghoul of old Arabian desert tales).
Animated: the ghoul (beckons, changes, shows her hooves, flees), the camel and its rider, a lost wanderer."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def desert(seed=3, top="#0c1030", bot="#5a3a68", mx=1050, my=420):
    return (sky(top, bot) + stars(seed, 90, 1200) + moon(mx, my, 100) + dunes(1500, "#4a3450", seed, 200, 520)
            + dunes(1720, "#6a4a48", seed + 1, 150, 420) + dunes(2000, "#8a6444", seed + 2, 90, 600))


def _desert(ts, t):
    o = camel(150 + 75 * min(ts, 8), 2180, 1.35, t, "walk", look=(1, 0), point=ts > 2.2, expr="calm")
    fl = .8 + .2 * sn(t * 9)
    o += glow(1120, 1560, 130 * fl, "#ffb23a", .95) + campfire(1120, 1580, .5, t)
    return o


SCENES["desert"] = dict(bg=desert(31), mid="", glow="", fg="", actor=dict(box=(0, 1200, 1350, 2350), fn=_desert), focus=[.4, .68])


def rocks(y=2180):
    return (f'<g {OUT}><path d="M560,2420 Q600,{y} 760,{y + 20} Q840,{y - 40} 950,{y + 10} Q1100,{y + 40} 1150,2420Z" fill="#3a2a34"/>'
            f'<path d="M-20,2420 Q60,2240 220,2300 Q330,2260 380,2420Z" fill="#2e2230"/></g>')


def _fire(ts, t):
    o = campfire(400, 2140, 1.7 * ease(ts / 1.2) + .01, t) + glow(400, 1980, 560 * ease(ts / 1.5) + 1, "#ff9a3a", .45)
    u = ease((ts - 2.4) / 1.2)
    if u > 0:
        o += f'<g opacity="{u:.2f}">' + ghoula(860, 2260, 1.75, t, "beckon" if ts > 3.6 else "stand", look=(-1, 0)) + '</g>'
    return o


SCENES["fire"] = dict(bg=desert(41), mid="", glow="", fg=rocks(2150), actor=dict(box=(0, 1150, 1350, 2400), fn=_fire), focus=[.62, .66])


def _change(ts, t):
    tr = 1.0 if ts > 1.7 else (1.0 if (ts > .9 and sn(ts * 30) > 0) else 0.0)
    o = ""
    for i in range(14):
        u = (t * .5 + i / 14) % 1.0
        a = i * 2.4 + t * 1.5
        o += f'<circle cx="{675 + math.cos(a) * (260 + 200 * u):.0f}" cy="{1500 - 900 * u + math.sin(a) * 60:.0f}" r="{50 * (1 - u) + 12:.0f}" fill="#8a5ac8" opacity="{.45 * (1 - u) * cl(ts):.2f}"/>'
    k = 3.0 + .25 * ease(ts / 3)
    return o + ghoula(675, 800 + 388 * k, k, t, "stand", look=(sn(t * .9), 0), true=tr)


SCENES["change"] = dict(bg=sky("#0a0618", "#3a1c48") + stars(33, 60, 900) + glow(675, 1200, 900, "#7a2a8a", .4), mid="", glow="", fg="",
                        actor=dict(box=(0, 0, 1350, 2400), fn=_change), focus=[.5, .4], fog=False)


def _hooves(ts, t):
    lift = ease((ts - 2.0) / 1.6)
    o = camel(300, 2240, 1.35, t, "stand", look=(1, 1), expr="shocked" if ts > 3.6 else "calm", point=ts > 4.2)
    o += ghoula(960, 2260, 2.2, t, "stand", look=(-1, -.3), true=1.0 if ts > 4.6 else 0.0, lift=lift)
    if lift > .8:
        o += glow(960, 2170, 260, "#fff0b0", .35 + .1 * sn(t * 6))
    return o


SCENES["hooves"] = dict(bg=desert(51, "#101438", "#7a4a68", 250, 420), mid=campfire(640, 2280, 1.0, 0) + glow(640, 2180, 420, "#ff9a3a", .35), glow="", fg="",
                        actor=dict(box=(0, 1150, 1350, 2400), fn=_hooves), focus=[.68, .76], fog=False)


def _prints(n, x0, y0, x1, y1, col="#4a3428"):
    o = ""
    for i in range(n):
        u = i / max(1, n - 1)
        x = x0 + (x1 - x0) * u + sn(u * 9) * 160 + (i % 2) * 40
        y = y0 + (y1 - y0) * u
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{14 + 26 * u:.0f}" ry="{8 + 12 * u:.0f}" fill="{col}"/>'
    return o


def _lost(ts, t):
    u = ease(ts / 4.5)
    o = ghoula(1100 - 30 * u, 1780, .75, t, "beckon", look=(-1, 0))
    o += human(230 + 110 * ts, 2230 - 40 * ts, 1.7 - .1 * ts, t, "walk", look=(sn(t * 2), -.2), expr="scared" if ts > 2 else "calm",
               coat="#e4dcc4", pants="#c8bc9c", hair="#17181d", beard="#2a1c14", skirt="#e4dcc4", skin="#c89870")
    r = random.Random(7)
    for i in range(40):
        x = (r.randint(0, 1350) + t * 420) % 1350
        y = r.randint(1500, 2350) + sn(t * 3 + i) * 20
        o += f'<path d="M{x:.0f},{y:.0f} h{r.randint(30, 90)}" stroke="#e8c890" stroke-width="6" opacity=".45" fill="none"/>'
    return o


SCENES["lost"] = dict(bg=desert(61, "#181438", "#8a5460", 260, 400) + _prints(12, 900, 1800, 200, 2340), mid="", glow="",
                      fg="", actor=dict(box=(0, 1150, 1350, 2400), fn=_lost), focus=[.5, .66])


def _flee(ts, t):
    u = ease((ts - 1.2) / 2.6)
    o = glow(380, 1850, 420 + 40 * sn(t * 3), "#fff6c8", .5 * ease(ts))
    o += camel(330, 2230, 1.35, t, "stand", look=(1, 0), point=True)
    for i in range(3):
        v = (t * .8 + i / 3) % 1.0
        o += f'<path d="M{560 + v * 320:.0f},{1600 - v * 60:.0f} q90,110 0,220" fill="none" stroke="#fff6c8" stroke-width="14" opacity="{(1 - v) * ease(ts):.2f}"/>'
    o += ghoula(960 + 420 * u, 2220 - 330 * u, 1.6 - .8 * u, t, "flee" if ts > .8 else "stand", look=(-1, 0), true=1.0, lift=.55)
    for i in range(10):
        if u > 0.05:
            o += f'<circle cx="{900 + 420 * u - i * 46:.0f}" cy="{2210 - 320 * u + sn(t * 8 + i) * 24:.0f}" r="{18 + i * 4}" fill="#b89870" opacity="{.5 * (1 - i / 10):.2f}"/>'
    return o


SCENES["flee"] = dict(bg=desert(71, "#141a44", "#8a5a70"), mid="", glow="", fg="", actor=dict(box=(0, 1000, 1350, 2400), fn=_flee), focus=[.55, .66])


def _end(ts, t):
    lift = ease((ts - 1.8) / 1.5)
    o = campfire(320, 2150, 1.6, t) + glow(320, 1990, 520, "#ff9a3a", .45)
    o += ghoula(830, 2250, 2.2, t, "beckon", look=(sn(t * .8) * .3, .1), lift=lift, true=1.0 if ts > 3.0 else 0.0)
    return o


SCENES["end"] = dict(bg=desert(81), mid="", glow="", fg="", actor=dict(box=(0, 1150, 1350, 2400), fn=_end), focus=[.6, .66])
