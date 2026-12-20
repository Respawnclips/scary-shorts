"""Scenes for 124-el-silbon (El Silbon, the Whistler, Venezuelan llanos). Animated: El Silbon (new rig: walking, whistling with music notes, counting bones, reaching), a herdsman/traveller (human rig)."""
import math
from toon import *
from toon import _bone

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
LLANERO = dict(coat="#c8b48a", pants="#3a3046", hat=True, cowboy=True)


def llano(y, col="#3a4a2a", col2="#2a3820", seed=4):
    r = random.Random(seed)
    o = f'<rect x="-20" y="{y}" width="1400" height="{2420 - y}" fill="{col}" {OUT}/>'
    for k in range(40):
        x, yy = r.randint(0, 1350), y + r.randint(30, 2380 - y)
        o += f'<path d="M{x},{yy} l-10,-40 M{x},{yy} l2,-52 M{x},{yy} l12,-40" stroke="{col2}" stroke-width="7" stroke-linecap="round" fill="none"/>'
    return o


def hut(x, y, s=1.0, lit="#f3c555"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT} stroke-linejoin="round"><rect x="-230" y="-250" width="460" height="250" fill="#a8845a"/>'
            '<path d="M-290,-240 L0,-420 L290,-240Z" fill="#6a5a2e"/>'
            f'<rect x="-170" y="-190" width="110" height="110" fill="{lit}"/><path d="M-115,-190 V-80 M-170,-135 H-60" fill="none"/>'
            '<rect x="60" y="-200" width="100" height="200" fill="#4a3220"/></g>')


# 1. plains: a herdsman rides home across the empty llanos; a faint tune drifts in from far away
def _plains(ts, t):
    return human(150 + 140 * ts, 2300, 1.2, t, "walk", hold="lantern", **LLANERO) + notes(1180, 1500, t, 3, "#d8f0a0", -150, 200, .5, 1.0, 2)


SCENES["plains"] = dict(bg=sky("#1a1c44", "#c8785a") + stars(41, 60, 800) + moon(980, 700, 120, "#f0e4c0") + llano(1650, "#3a4a2a", "#2a3820", 4),
                        mid=hut(1100, 1760, .55) + coconut_palm(170, 1680, 380, "#1c3a2c", 3), fg=grass(2370, "#22351f", 5, 16), glow=glow(1100, 1650, 220, "#ffc070", .3),
                        actor=dict(box=(0, 1700, 1350, 2400), fn=_plains), focus=[.35, .78])


# 2. silbon: a tall thin shape on the hill, whistling under a huge moon
SCENES["silbon"] = dict(bg=sky("#0c0e26", "#34406a") + stars(42, 80, 1100) + moon(680, 1560, 300, "#f2ecd0"), mid=f'<path d="M-20,2400 V2250 Q400,2150 700,2210 Q1100,2150 1400,2270 V2400Z" fill="#10141c" {OUT}/>',
                        fg="", glow=glow(680, 1560, 900, "#f0e6c0", .22),
                        actor=dict(box=(0, 400, 1350, 2400), fn=lambda ts, t: silbon(680, 2270, 1.15, t, "whistle", look=(0, 0))), focus=[.5, .5], fog=True)


# 3. curse: he trudges across the plain forever, sack of bones on his back
def _curse(ts, t):
    return silbon(20 + 170 * ts, 2300, 1.05, t, "walk", look=(1, 0))


SCENES["curse"] = dict(bg=sky("#2a1030", "#a04a4a") + stars(43, 40, 700) + llano(1800, "#2e3a28", "#1e2a1c", 6),
                       mid=coconut_palm(1100, 1830, 520, "#14281f", 7) + coconut_palm(250, 1800, 420, "#14281f", 8) + f'<ellipse cx="700" cy="2370" rx="900" ry="60" fill="#10141c" opacity=".35"/>',
                       fg="", glow=glow(680, 1700, 800, "#ff6a5a", .12), actor=dict(box=(-250, 1300, 1450, 2400), fn=_curse), focus=[.45, .7])


# 4. count: night camp, he sits among his bones, counting them with a slow whistle
def _count(ts, t):
    o = campfire(1000, 2300, 1.6, t) + glow(1000, 2200, 400, "#ff9a3a", .3)
    o += "".join(_bone(250 + k * 110, 2290 + (k % 2) * 20, 70 * (-1) ** k + k * 14, 70) for k in range(7))
    o += silbon(520, 2200, 1.15, t, "count", look=(0, .3), sack=True)
    return o + notes(560, 1500, t, 3, "#d8f0a0", 300, 300, .7, 1.0, 5)


SCENES["count"] = dict(bg=sky("#080a1c", "#262c48") + stars(44, 70, 1100) + moon(250, 500, 100), mid=llano(1800, "#222c20", "#161e16", 9), fg="", glow="",
                       actor=dict(box=(0, 1200, 1350, 2400), fn=_count), focus=[.5, .75])


# 5. far: the whistle sounds far away, but he looms right behind the traveller
def _far(ts, t):
    k = ease(ts / 2.5)
    o = silbon(920, 2400, 1.6, t, "reach", flip=True, look=(-1, 0), alpha=.6 + .4 * k)
    o += human(350, 2310, 1.6, t, "stand", look=(1 - ts * .5 if ts < 2 else 0, .2), **LLANERO) if False else human(350, 2310, 1.6, t, "scared", **LLANERO)
    o += notes(160, 900, t, 3, "#d8f0a0", 200, 200, .45, 1.0, 9)
    return o


SCENES["far"] = dict(bg=sky("#101230", "#3a2a4a") + stars(45, 60, 900) + moon(1100, 520, 120, "#e8e0c0") + llano(1900, "#26301f", "#18201a", 11), mid="", fg="", glow="",
                     actor=dict(box=(0, 100, 1350, 2400), fn=_far), focus=[.45, .65])


# 6. near: the whistle is deafening, but he is a tiny speck on the horizon
def _near(ts, t):
    o = human(430, 2310, 1.7, t, "stand", look=(1, 0), **LLANERO)
    o += notes(520, 1560, t, 5, "#d8f0a0", 380, 380, 1.5, 1.0, 4)
    o += silbon(1180, 1790, .28, t, "walk", flip=True, look=(-1, 0))
    return o


SCENES["near"] = dict(bg=sky("#14122e", "#6a3a4a") + stars(46, 50, 800) + llano(1780, "#2a3422", "#1a2418", 12), mid="", fg="", glow="",
                      actor=dict(box=(0, 800, 1350, 2400), fn=_near), focus=[.4, .65])


# 7. house: the family hides indoors as he passes by; at the end he stops and whistles
def _house(ts, t):
    o = silbon(1250 - 260 * ts, 2000, .9, t, "walk" if ts < 5.0 else "whistle", flip=True, look=(-1, 0), alpha=.9)
    return o


SCENES["house"] = dict(bg=sky("#0a0c20", "#2a2e50") + stars(47, 80, 1100) + moon(300, 500, 110) + llano(1950, "#232c1e", "#161d14", 13), mid="",
                       fg=hut(430, 2400, 1.6, "#f3c555") + f'<path d="M520,2400 V2230 Q460,2200 450,2400Z" fill="#14100c"/>', glow=glow(300, 2100, 500, "#ffc070", .22),
                       actor=dict(box=(0, 600, 1350, 2400), fn=_house), focus=[.5, .6])
