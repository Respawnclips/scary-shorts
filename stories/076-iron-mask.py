"""Scenes for 076-iron-mask. Animated: the masked prisoner (human rig with new mask), guards and the jailer."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
PRIS = dict(coat="#4a3a5a", pants="#2a2632", hair="#4a3020", longhair=True, mask="#17141c")
GUARD = dict(coat="#2c4a7a", pants="#7c2f2b", hair="#3a2418", hat=True, longhair=True)
JAIL = dict(coat="#6a2a2a", pants="#22252d", hair="#8a8a88", hat=True, beard="#9a9a96")


def stones(x0, y0, x1, y1, col="#4a4654", seed=1):
    r = random.Random(seed); s = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{col}" {OUT}/>'
    for row, y in enumerate(range(y0, y1 - 20, 120)):
        s += f'<path d="M{x0},{y} H{x1}" stroke="#25222e" stroke-width="5"/>'
        for x in range(x0 + (row % 2) * 100 + 60, x1, 210):
            s += f'<path d="M{x},{y} V{min(y + 120, y1)}" stroke="#25222e" stroke-width="5"/>'
    return s


def floor(y=1850, col="#2e2a30"):
    return f'<rect x="-20" y="{y}" width="1390" height="{2440 - y}" fill="{col}" {OUT}/>'


def barwin(x, y, w=380, h=520):
    s = f'<path d="M{x},{y + h} V{y + 150} Q{x + w / 2},{y - 80} {x + w},{y + 150} V{y + h}Z" fill="#1d2a48" {OUT}/><circle cx="{x + w * .68}" cy="{y + 190}" r="56" fill="#ebe6d0"/>'
    return s + "".join(f'<rect x="{x + k * w / 5 - 9}" y="{y + 40}" width="18" height="{h - 40}" fill="#14141c"/>' for k in range(1, 5))


def candle(x, y):
    return f'<g {OUT}><rect x="{x - 16}" y="{y - 110}" width="32" height="110" fill="#e8e0c8"/><path d="M{x},{y - 110} q-26,-36 0,-76 q26,40 0,76Z" fill="#ffc04a"/></g>'


SCENES["cell"] = dict(
    bg=stones(-20, -20, 1370, 1850, seed=7601) + barwin(480, 560) + floor(),
    mid=f'<g {OUT} fill="#6a4a2a"><rect x="900" y="2010" width="330" height="50"/><rect x="930" y="2060" width="30" height="220"/><rect x="1170" y="2060" width="30" height="220"/></g>' + candle(1060, 2010),
    fg='', glow=glow(1060, 1850, 420, "#ffc04a", .35),
    actor=dict(box=(100, 1350, 900, 2400), fn=lambda ts, t: human(500, 2320, 1.8, t, "back" if ts < 1.3 else "stand", back=ts < 1.3, look=(sn(t), 0), **PRIS)),
)

SCENES["arrest"] = dict(
    bg=sky("#0a0e22", "#3a3458") + stars(7611, 50, 700) + moon(1040, 340, 100)
    + "".join(f'<path d="M{x},1800 V{y} L{x + 130},{y - 160} L{x + 260},{y} V1800Z" fill="#26243a" {OUT}/>' + window(x + 90, y + 90, 80, 110, "#f3c555" if x % 2 == 0 else "#14141e") for x, y in ((-20, 1300), (240, 1420), (800, 1380), (1080, 1260))),
    mid=floor(1800, "#3c3840") + f'<g {OUT}><path d="M20,2050 V1720 Q200,1600 380,1720 V2050Z" fill="#1a141c"/><rect x="110" y="1770" width="150" height="130" fill="#4a4a60"/><circle cx="100" cy="2070" r="80" fill="#3a2a1e"/><circle cx="330" cy="2070" r="80" fill="#3a2a1e"/></g>',
    fg='', glow='',
    actor=dict(box=(200, 1500, 1350, 2400), fn=lambda ts, t: human(1180 - ts * 85, 2340, 1.35, t, "walk", flip=True, look=(1, 0), **GUARD)
               + human(940 - ts * 85, 2340, 1.4, t + .4, "walk", flip=True, look=(0, 1), **PRIS)
               + human(710 - ts * 85, 2340, 1.35, t + .2, "walk", flip=True, hold="lantern", look=(1, 0), **GUARD)),
)


def fort(x, y):
    s = stones(x, y, x + 620, y + 600, "#6a6270", 7620)
    s += "".join(f'<rect x="{x + k * 140}" y="{y - 80}" width="90" height="82" fill="#6a6270" {OUT}/>' for k in range(5))
    s += stones(x + 420, y - 330, x + 620, y, "#585262", 7621)
    return s + "".join(window(x + k, y + 150, 60, 100, "#f3c555" if k == 280 else "#14141e") for k in (100, 280, 460))


SCENES["fortress"] = dict(
    bg=sky("#101c3a", "#7a6a8a") + stars(7622, 30, 500) + moon(250, 340, 100) + waves(1500, "#1d3a5a", 7623, 6, 26) + fort(660, 1000),
    mid=ground(1900, "#5a5048", 7624), fg='', glow='',
    actor=dict(box=(0, 1450, 1350, 2400), fn=lambda ts, t: human(120 + ts * 90, 2320, 1.4, t, "walk", hold="lantern", look=(1, 0), **JAIL)
               + human(0 + ts * 90 - 40, 2350, 1.35, t + .5, "walk", look=(1, 0), **PRIS)
               + human(360 + ts * 90, 2300, 1.2, t + .2, "walk", look=(1, 0), **GUARD)),
)

SCENES["mask"] = dict(
    bg='<rect width="1350" height="2400" fill="#17141e"/>' + glow(675, 900, 800, "#7a5a3a", .5),
    mid='', fg=candle(140, 2200) + candle(1210, 2200), glow=glow(140, 2050, 300, "#ffc04a", .35) + glow(1210, 2050, 300, "#ffc04a", .35),
    actor=dict(box=(100, 100, 1250, 2400), fn=lambda ts, t: human(675, 2330, 3.7, t, "stand", look=(sn(t * 1.3), 0), **PRIS)),
)

SCENES["bastille"] = dict(
    bg=sky("#141a30", "#8a7a80") + clouds(7641, "#222840")
    + "".join(stones(x, 850, x + 270, 1850, "#5a5662", 7642 + x) + "".join(f'<rect x="{x + k}" y="770" width="60" height="82" fill="#5a5662" {OUT}/>' for k in (0, 105, 210)) + window(x + 105, 1050, 60, 100, "#14141e") for x in (-20, 1100))
    + stones(250, 1150, 1100, 1850, "#4a4652", 7649) + f'<path d="M540,1850 V1500 Q675,1330 810,1500 V1850Z" fill="#0c0a10" {OUT}/>',
    mid=floor(1850, "#4a4448"), fg='', glow='',
    actor=dict(box=(0, 1450, 1350, 2400), fn=lambda ts, t: human(-20 + min(ts, 5) * 100, 2300, 1.4, t, "walk", look=(1, 0), **PRIS)
               + human(1130, 2330, 1.45, t, "point", flip=True, look=(1, 0), **GUARD)),
)


def _burn(ts, t):
    f = ""
    for k in range(5):
        x = 330 + k * 60; h = 190 + sn(t * 9 + k * 2) * 55 - abs(k - 2) * 45
        f += f'<path d="M{x - 55},2060 Q{x - 60},{2060 - h * .6:.0f} {x + sn(t * 6 + k) * 24:.0f},{2060 - h:.0f} Q{x + 60},{2060 - h * .6:.0f} {x + 55},2060Z" fill="{("#e8622a", "#ffb02a")[k % 2]}" {OUT}/>'
    g = human(1000, 2340, 1.6, t, "wash", flip=False, look=(1, 0), **GUARD)
    return f + g


SCENES["burn"] = dict(
    bg=stones(-20, -20, 1370, 1850, "#56505a", 7650) + barwin(480, 520, 300, 420) + floor()
    + "".join(f'<path d="M{x},{y} l90,-30 M{x + 10},{y + 40} l100,-34 M{x + 20},{y + 80} l70,-24" stroke="#c8c2b0" stroke-width="8" fill="none"/>' for x, y in ((1080, 1580), (1150, 1420), (1020, 1750))),
    mid=f'<path d="M180,1850 V1650 Q450,1430 720,1650 V2080 H180Z" fill="#14101a" {OUT}/>',
    fg=f'<g {OUT} fill="#5a3a22"><rect x="270" y="2050" width="360" height="40" transform="rotate(4 450 2070)"/><rect x="270" y="2060" width="360" height="40" transform="rotate(-5 450 2080)"/></g>',
    glow=glow(450, 1900, 520, "#ff8a2a", .45), actor=dict(box=(150, 1500, 1350, 2400), fn=_burn),
)


def portrait(x, y):
    return (f'<g {OUT}><rect x="{x}" y="{y}" width="320" height="430" fill="#a8863a"/><rect x="{x + 30}" y="{y + 30}" width="260" height="370" fill="#2a2434"/>'
            f'<path d="M{x + 70},{y + 400} Q{x + 160},{y + 220} {x + 250},{y + 400}Z" fill="#0d0b12"/><circle cx="{x + 160}" cy="{y + 190}" r="66" fill="#0d0b12"/>'
            f'<text x="{x + 160}" y="{y + 222}" font-size="96" font-weight="bold" fill="#f3c555" stroke="none" text-anchor="middle">?</text></g>')


SCENES["suspects"] = dict(
    bg='<rect width="1350" height="2400" fill="#3a2438"/>' + portrait(110, 540) + portrait(515, 420) + portrait(920, 540) + floor(1850, "#2a1c24"),
    mid='', fg='', glow=glow(675, 1900, 600, "#ffc04a", .2),
    actor=dict(box=(250, 1350, 1100, 2400), fn=lambda ts, t: human(675, 2330, 1.9, t, "stand", look=(sn(t * 1.6), -.5 if ts < 2.5 else 0), **PRIS)),
)


LIFT = {"cell": 150, "arrest": 170, "fortress": 170, "bastille": 150, "burn": 140, "suspects": 160, "mask": 90}


def _lift(name, dy):
    a = SCENES[name]["actor"]; f = a["fn"]; x0, y0, x1, y1 = a["box"]
    a["fn"] = lambda ts, t: f'<g transform="translate(0,{-dy})">{f(ts, t)}</g>'
    a["box"] = (x0, max(0, y0 - dy), x1, y1)


for _n, _d in LIFT.items():
    _lift(_n, _d)


for _l in ("fg", "glow"):
    SCENES["burn"][_l] = f'<g transform="translate(0,-140)">{SCENES["burn"][_l]}</g>'
