"""Scenes for 155-moon-hoax (Great Moon Hoax, New York Sun, August 1835). Animated: the moon bat-men (new rig moonbat), Herschel, newsboy, crowd and reader (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
NIGHT = lambda sd=5: sky("#0a0e24", "#2c3a5a") + stars(sd, 60, 900)
LOCKE = dict(coat="#4a5a7a", pants="#2a2a34", skin="#e2c29a", hair="#c8c8c8", beard="#c8c8c8")
BOY = dict(coat="#8a6a3a", pants="#3a3a44", skin="#e2c29a", hair="#5a3a1a", hat=True)


def paper(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT}><rect x="-70" y="-50" width="140" height="100" fill="#e8dfc4"/><rect x="-56" y="-38" width="112" height="14" fill="#2a2418" stroke="none"/>'
            + "".join(f'<path d="M-56,{-12 + i * 12} h50 M6,{-12 + i * 12} h50" stroke="#6a6250" stroke-width="3"/>' for i in range(4)) + '</g>')


def crystals(y, seed, n, cols=("#d8404a", "#e8704a", "#b83a5a"), x0=-40, x1=1400):
    import random
    r = random.Random(seed); o = f'<g {OUT}>'
    for _ in range(n):
        x = r.randint(x0, x1); h = r.randint(160, 520); w = r.randint(40, 90); c = r.choice(cols)
        o += f'<path d="M{x - w},{y} L{x - w * .5:.0f},{y - h * .7:.0f} L{x},{y - h} L{x + w * .6:.0f},{y - h * .6:.0f} L{x + w},{y}Z" fill="{c}"/><path d="M{x},{y - h} L{x - w * .1:.0f},{y}" stroke="#ffd0b0" stroke-width="4" fill="none" opacity=".6"/>'
    return o + '</g>'


def bison(x, y, s=1.0, col="#4a6aa8"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-110,-40 Q-100,-120 -30,-110 Q40,-130 90,-90 Q130,-60 110,-20 L100,40 L80,40 L76,-10 L-60,-10 L-70,40 L-92,40 L-96,-10Z" fill="{col}"/>'
            f'<path d="M96,-70 Q130,-90 140,-60 L126,-30Z" fill="{col}"/><path d="M118,-80 q10,-30 24,-30" fill="none" stroke-width="6"/><circle cx="116" cy="-60" r="4" fill="#0d0f15" stroke="none"/></g>')


# 1. New York street at night: a newsboy shouts the news
def _city(ts, t):
    return human(560, 2330, 1.5, t, "cheer", expr="grin", look=(1, 0), **BOY) + paper(760, 2090, 1.1, -20 + 8 * sn(t * 5))


SCENES["city"] = dict(bg=NIGHT(4) + hotel(200, 1750, .55, rows=5, cols=3, wall="#6a5a4a") + hotel(1060, 1750, .5, rows=6, cols=3, wall="#5a5a6a") + moon(1000, 500, 90),
                      mid=ground(1760, "#2e2c30", 6) + road(1770, "#3a3840", 675, 90, 780) + gaslamp(120, 2100, 1.5) + gaslamp(1240, 2100, 1.5) + speech(950, 1500, "EXTRA!", .8, 230, 120, 110, (-60, 110)),
                      fg="", glow=glow(120, 1800, 500, "#ffd88a", .22), actor=dict(box=(250, 1650, 1000, 2400), fn=_city))

# 2. Herschel at his giant telescope in South Africa
def _scope(ts, t):
    return human(1040, 2350, 1.45, t, "point", flip=True, expr="calm", look=(-1, -1), **LOCKE)


SCENES["telescope"] = dict(bg=NIGHT(8) + moon(300, 520, 230) + hill_night(1700, "#1a2a24", 9, 240),
                           mid=ground(1950, "#2a3020", 10) + f'<g {OUT}><path d="M690,2060 L580,2380 M750,2060 L750,2390 M810,2060 L920,2380" fill="none" stroke="#3a2a1a" stroke-width="22"/>'
                               '<g transform="translate(760,2050) rotate(-128) scale(.8)"><rect x="-10" y="-52" width="860" height="104" rx="16" fill="#8a6a3a"/><rect x="560" y="-62" width="60" height="124" fill="#5a4426"/><rect x="800" y="-70" width="70" height="140" rx="14" fill="#a8844a"/></g></g>',
                           fg=grass(2420, 11, 10), glow=glow(300, 520, 800, "#e8e6d0", .22), actor=dict(box=(500, 1500, 1350, 2400), fn=_scope))

# 3. Moon landscape: blue lake, red crystal cliffs, strange animals
SCENES["moonland"] = dict(bg=sky("#1a1040", "#5a3a7a") + stars(12, 120, 1000) + '<circle cx="1000" cy="500" r="150" fill="#3a7ac8" stroke="#0d0f15" stroke-width="6"/><path d="M900,450 q60,-40 120,0 q20,40 -20,60 q-60,10 -100,-60Z" fill="#4aa860" stroke="none"/>' + crystals(1600, 13, 7),
                          mid=ground(1650, "#5a4a6a", 14) + lakewater(1950, "#2a6ac8", "#5aa0e8", 15) + bison(260, 1900, 1.1) + bison(1040, 1860, .8, "#6a4aa8") + bison(650, 1820, .6),
                          fg=crystals(2420, 16, 4), glow=glow(675, 1500, 800, "#ff9a7a", .18))

# 4. The bat-men glide and wave above the red valley
def _bats(ts, t):
    return (moonbat(260, 1500, .8, t, "fly", ph=0) + moonbat(1030, 1380, .7, t, "fly", flip=True, ph=2) + moonbat(700, 2120, 1.1, t, "wave", look=(0, 0)))


SCENES["bats"] = dict(bg=sky("#2a0f3a", "#c0506a") + stars(17, 50, 700) + '<circle cx="300" cy="420" r="120" fill="#3a7ac8" stroke="#0d0f15" stroke-width="6"/>' + crystals(1900, 18, 9, ("#a8304a", "#c85a3a", "#8a2a5a")),
                      mid=ground(2150, "#4a3a5a", 19) + crystals(2200, 20, 5, ("#d8404a", "#e8704a")), fg="", glow=glow(700, 1800, 700, "#ff7a6a", .2),
                      actor=dict(box=(0, 950, 1350, 2400), fn=_bats))

# 5. Crowds line up to buy the paper
def _crowd(ts, t):
    o = human(220 + ts * 40, 2330, 1.35, t, "walk", coat="#6a3a3a", expr="grin", look=(1, 0), hat=True)
    o += human(520, 2340, 1.4, t + 1, "cheer", coat="#3a6a5a", expr="grin", look=(1, 0), hat=True)
    o += human(980, 2330, 1.45, t, "point", flip=True, coat="#2a3a6a", expr="shocked", look=(-1, 0), hat=True)
    return o + paper(760, 2200, .8, 8)


SCENES["crowd"] = dict(bg=sky("#35507a", "#f0b878") + clouds(5, "#e8dccc", 4, 600, .7) + hotel(240, 1750, .5, rows=5, cols=3, wall="#8a6a5a") + hotel(1080, 1750, .5, rows=6, cols=3, wall="#6a7a8a"),
                       mid=ground(1760, "#6a6a5a", 21) + road(1770, "#7a7a72", 675, 90, 780) + gaslamp(1180, 2150, 1.3), fg="", glow=glow(1000, 600, 800, "#fff0c0", .3),
                       actor=dict(box=(0, 1600, 1350, 2400), fn=_crowd))

# 6. A professor reads the paper by the fire, amazed, then realises it is a joke
def _parlor(ts, t):
    ex = "shocked" if ts < 3.5 else "grin"
    return human(700, 2330, 1.55, t, "stand" if ts < 3.5 else "wave", expr=ex, look=(0, 0), coat="#6a2a3a", pants="#2a2a34", hair="#b8b8b8", beard=None) + paper(520, 1950, 1.2, -10)


SCENES["parlor"] = dict(bg='<rect width="1350" height="2400" fill="#4a2e2a"/><rect x="0" y="1980" width="1350" height="420" fill="#2a1a16"/>' + window(140, 640, 300, 480, "#2a3a6a")
                        + f'<g {OUT}><rect x="820" y="1400" width="440" height="600" fill="#6a5a50"/><rect x="880" y="1600" width="320" height="400" fill="#1a1210"/><rect x="800" y="1370" width="480" height="40" fill="#4a3a30"/></g>'
                        + f'<g {OUT}><rect x="560" y="520" width="240" height="320" fill="#2a1a16"/><circle cx="680" cy="680" r="80" fill="#ebe6d0"/></g>',
                        mid=f'<g {OUT}><path d="M60,2000 Q40,1700 180,1680 L330,1680 Q420,1700 400,2000Z" fill="#7a3a2a"/><rect x="60" y="1960" width="340" height="60" fill="#5a2a1e"/></g>' + campfire(1040, 1930, .9, 0.0),
                        fg="", glow=glow(1040, 1850, 700, "#ff9a3a", .4), actor=dict(box=(300, 1500, 1100, 2400), fn=_parlor))

# 7. The moon, with one last bat-man waving from the shadows
def _end(ts, t):
    return moonbat(675, 2250, 1.5, t, "wave", look=(0, 0))


SCENES["end"] = dict(bg=sky("#05070f", "#1a2040") + stars(26, 70, 800) + moon(675, 800, 420, "#f2ecd4"),
                     mid=ground(2150, "#12151f", 27), fg="", glow=glow(675, 800, 900, "#f2ecd4", .3), actor=dict(box=(100, 1450, 1250, 2400), fn=_end))
