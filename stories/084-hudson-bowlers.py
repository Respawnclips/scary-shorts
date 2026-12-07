"""Scenes for 084-hudson-bowlers (Catskills thunder legend). Animated: ghostly bowler rig (new bowler()), Rip Van Winkle (human rig), ghost galleon."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
RIP = dict(coat="#6a4a2a", pants="#4a3a2a", hair="#6a4a30", hat=True)


def storm(seed):
    return sky("#0a0d1c", "#2a2f4c") + stars(seed, 12, 500) + clouds(seed, "#0c1122", 8, 900, .9)


def peaks(y, col, seed, n=6, hi=520):
    r = random.Random(seed)
    xs = [-80 + i * 1500 / n for i in range(n + 2)]
    d = f"M-100,{y + 600} L-100,{y}"
    for x in xs:
        d += f" L{x + r.randrange(-40, 40):.0f},{y - r.randrange(hi // 3, hi)} L{x + 1500 / n / 2:.0f},{y - r.randrange(0, hi // 4)}"
    d += f" L1450,{y} L1450,{y + 600}Z"
    return f'<path d="{d}" fill="{col}" {OUT}/>'


# 0-1 ship: Hudson's ghost ship sails in the storm clouds over the mountains
def _ship(ts, t):
    return galleon(900 - cl(ts / 8) * 260, 1500, .85, t, ghost=True, roll=1.3)


SCENES["ship"] = dict(bg=storm(8401) + peaks(1750, "#141c2c", 8402) , mid=peaks(2000, "#0c1320", 8403, 5, 420),
                      fg=clouds(8404, "#0c1122", 5, 1700, .5), glow=glow(700, 1300, 800, "#7fffc8", .14),
                      actor=dict(box=(0, 500, 1350, 1800), fn=_ship))


# 2-3 bowl: in a mountain hollow the ghost sailors bowl ninepins
def _bowl(ts, t):
    return (bowler(660, 1980, .7, t, "stand", look=(1, 0)) + bowler(880, 1960, .66, t + 1.3, "drink", flip=True)
            + bowler(120, 2230, 1.1, t, "bowl", pins=True, period=4.0, off=.6))


SCENES["bowl"] = dict(bg=storm(8405) + peaks(1500, "#141c2c", 8406, 5, 500) + ground(1850, "#2a3a2c", 8407) + glow(700, 1700, 700, "#7fffc8", .1),
                      mid='', fg=grass(2380, "#1a2e22", 8408, 14), glow=glow(700, 2000, 800, "#7fffc8", .14),
                      actor=dict(box=(0, 1500, 1350, 2400), fn=_bowl))


# 4 climb: Rip climbs the dark mountain path
def _climb(ts, t):
    return human(90 + cl(ts / 5) * 620, 2250, 1.55, t, "walk", hold="lantern", look=(1, -.2), **RIP)


SCENES["climb"] = dict(bg=storm(8409) + peaks(1450, "#141c2c", 8410, 5, 560) + pineline(1750, "#0c1a18", 8411) + ground(1900, "#2a3a2c", 8412),
                       mid='', fg=grass(2380, "#1a2e22", 8413, 16), glow=glow(700, 2000, 500, "#ffd98a", .15),
                       actor=dict(box=(0, 1300, 1350, 2400), fn=_climb))


# 5-6 watch: Rip hides behind a boulder while the ghosts bowl and stare
def _watch(ts, t):
    return (bowler(980, 1950, .8, t + .5, "stare") + bowler(700, 1900, .75, t + 1.7, "stare") + bowler(420, 1960, .8, t, "bowl", period=4.0)
            + human(230, 2290, 1.6, t, "scared", expr="scared", look=(1, 0), **RIP))


SCENES["watch"] = dict(bg=storm(8414) + peaks(1450, "#141c2c", 8415, 5, 500) + ground(1850, "#2a3a2c", 8416),
                       mid='', fg=f'<path d="M-60,2420 L-40,2150 Q120,2060 300,2130 Q420,2200 470,2420Z" fill="#2a2c34" {OUT}/>' + grass(2400, "#1a2e22", 8417, 12),
                       glow=glow(700, 1900, 800, "#7fffc8", .14), actor=dict(box=(0, 1500, 1350, 2400), fn=_watch))


# 7 sleep: time-lapse, Rip lies asleep, sun and moon race by, beard turns grey
def _sleep(ts, t):
    k = cl((ts - 1.2) / 2.5)
    grey = "#d8d8d8" if k > .5 else None
    man = human(1000, 2080, 1.6, t, "stand", hair="#d0d0d0" if k > .5 else "#6a4a30", beard=grey, **{c: v for c, v in RIP.items() if c != "hair"})
    lie = f'<g transform="rotate(-90,1000,2080)">{man}</g>'
    a = ts * .9
    cx = 200 + (ts * 260) % 1100
    sun = f'<circle cx="{cx:.0f}" cy="{900 - 380 * sn((cx - 200) / 1100 * 3.14):.0f}" r="{90 if int(ts * .6) % 2 == 0 else 70}" fill="{"#ffd870" if int(ts * .6) % 2 == 0 else "#ebe6d0"}" opacity=".9" stroke="none"/>'
    zz = ''.join(f'<text x="{560 + i * 40}" y="{2000 - i * 70 - (t * 30) % 70:.0f}" font-size="{60 + i * 12}" font-family="DejaVu Sans" fill="#dfe8f0" opacity=".7" stroke="none">z</text>' for i in range(3)) if k < .5 else ''
    keg = f'<g {OUT}><rect x="1140" y="1990" width="150" height="110" rx="26" fill="#6a4a2c"/><path d="M1140,2110 h110 M1140,2160 h110" stroke="#2a1c12" stroke-width="7"/></g>'
    return sun + lie + zz + keg


SCENES["sleep"] = dict(bg=sky("#101a30", "#6a7a9a") + peaks(1500, "#1c2a38", 8418, 5, 480) + ground(1900, "#2a3a2c", 8419), mid='', fg=grass(2380, "#1a2e22", 8420, 16),
                       glow='', actor=dict(box=(0, 400, 1350, 2400), fn=_sleep))


# 8-9 end: a village in the valley, a man looks at the storm, the ghost ship far above
def _end(ts, t):
    return (galleon(1000, 1000, .35, t, ghost=True, alpha=.55, roll=1.3)
            + human(400, 2250, 1.5, t, "back", look=(0, -1), coat="#3a4a5a", pants="#22252d", hair="#2a2a2a", hat=True))


SCENES["end"] = dict(bg=storm(8421) + peaks(1500, "#141c2c", 8422, 5, 480)
                     + ''.join(f'<g {OUT}><rect x="{x}" y="{1750 - h}" width="150" height="{h}" fill="#4a3a44"/><path d="M{x - 14},{1750 - h} L{x + 75},{1750 - h - 90} L{x + 164},{1750 - h}Z" fill="#2a2228"/><rect x="{x + 50}" y="{1750 - h + 40}" width="50" height="60" fill="#f3c555"/></g>' for x, h in ((700, 190), (900, 230), (1120, 170))),
                     mid=ground(1750, "#2a3a2c", 8423), fg=grass(2380, "#1a2e22", 8424, 16), glow=glow(1000, 1000, 700, "#7fffc8", .12),
                     actor=dict(box=(0, 600, 1350, 2400), fn=_end))
