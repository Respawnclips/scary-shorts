"""Scenes for 074-hodag. Animated: the Hodag (new hodag() rig: stand / walk / roar / jerk), Eugene Shepard and the fair visitors (human rig)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
SHEP = dict(coat="#6a4a2c", pants="#2c2a30", hair="#4a2a1a", beard="#5a3a22", hat=True)


def pines(y, seed, col, hmin, hmax, step):
    r = random.Random(seed); s = ''
    for x in range(-40, 1420, step):
        h = r.randint(hmin, hmax); w = h * .22; x += r.randint(-30, 30)
        s += f'<path d="M{x},{y - h} L{x + w},{y - h * .55:.0f} L{x + w * .5:.0f},{y - h * .55:.0f} L{x + w * 1.4:.0f},{y} L{x - w * 1.4:.0f},{y} L{x - w * .5:.0f},{y - h * .55:.0f} L{x - w},{y - h * .55:.0f}Z" fill="{col}" {OUT}/>'
    return s


SCENES["woods"] = dict(
    bg=sky("#0a1426", "#35586a") + stars(7401, 60, 800) + moon(330, 380, 120) + pines(1650, 7402, "#1a3036", 500, 900, 150),
    mid=ground(1850, "#2c3a2a", 7403), fg=pines(2600, 7404, "#0e1a1c", 600, 800, 1320) + grass(2370, "#1c2e22", 7405, 20), glow='',
    actor=dict(box=(0, 1450, 1350, 2400), fn=lambda ts, t: hodag(1000 - ts * 70, 2180, 1.15, t, "walk" if ts < 4 else "roar", look=(-1, 0))),
)

SCENES["shepard"] = dict(
    bg=sky("#141c34", "#6a6a80") + stars(7411, 30, 600) + pines(1750, 7412, "#22303a", 400, 700, 170)
    + f'<g {OUT} fill="#5a3a24"><path d="M760,1850 V1520 L1050,1350 L1340,1520 V1850Z"/><rect x="990" y="1640" width="120" height="210" fill="#f3c555"/></g>'
    + "".join(f'<path d="M760,{y} H990 M1110,{y} H1340" stroke="#0d0f15" stroke-width="5"/>' for y in range(1560, 1850, 60)),
    mid=ground(1850, "#4a3c2e", 7413),
    fg=f'<g {OUT} fill="#7a5232">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="62" ry="58"/><circle cx="{x}" cy="{y}" r="28" fill="#c49a6a"/>' for x, y in ((1060, 2300), (1190, 2300), (1125, 2200))) + '</g>',
    glow=glow(1050, 1740, 260, "#f3c555", .35),
    actor=dict(box=(0, 1350, 1100, 2400), fn=lambda ts, t: human(480, 2280, 1.75, t, "point" if ts > 1.2 else "scared", flip=True, expr="shocked", look=(1, 0), **SHEP)),
)


def _blast(ts, t):
    b = max(0.0, min(1.0, (ts - 1.2) / .5))
    s = hodag(920, 2200, .95, t, "roar", look=(-1, 0))
    s += human(180, 2330, 1.25, t, "point" if ts < 1.2 else "scared", coat="#7c2f2b", hat=True, look=(1, 0))
    s += human(380, 2380, 1.1, t, "reach" if ts < 1.2 else "run", flip=ts >= 1.2, coat="#3a5a6a", hat=True, look=(1, 0))
    if b:
        r = 90 + b * 190 + sn(t * 20) * 14
        for col, k in (("#e8622a", 1), ("#ffb02a", .68), ("#fff0a0", .36)):
            pts = " ".join(f"{720 + math.cos(i * math.pi / 11) * r * k * (1 if i % 2 else .6):.0f},{1750 + sn(i * math.pi / 11) * r * k * (1 if i % 2 else .6):.0f}" for i in range(22))
            s += f'<polygon points="{pts}" fill="{col}" {OUT}/>'
    return s


SCENES["blast"] = dict(
    bg=sky("#1a1020", "#7a4a44") + clouds(7421, "#241420") + pines(1800, 7422, "#2a2024", 400, 800, 160),
    mid=ground(1900, "#4a3428", 7423), fg='', glow='', actor=dict(box=(0, 1250, 1350, 2400), fn=_blast),
)


def tent():
    s = '<rect width="1350" height="2400" fill="#4a1e24"/>'
    for i in range(9):
        s += f'<path d="M675,60 L{i * 170 - 40},900 L{i * 170 + 45},900Z" fill="#c8b48a" {OUT}/>'
    s += "".join(f'<path d="M{x},900 V1900" stroke="#2a0e14" stroke-width="22"/>' for x in range(0, 1400, 150))
    s += "".join(f'<path d="M{x},900 q75,110 150,0Z" fill="#c8b48a" {OUT}/>' for x in range(0, 1350, 150))
    return s + f'<rect x="-20" y="1900" width="1390" height="520" fill="#5a4630" {OUT}/>'


ROPE = f'<g {OUT} fill="#7a5232"><rect x="520" y="2120" width="26" height="220"/><rect x="1260" y="2120" width="26" height="220"/><path d="M533,2140 Q900,2240 1273,2140" fill="none" stroke="#caa96a" stroke-width="16"/></g>'

SCENES["tent"] = dict(
    bg=tent(), mid=f'<g {OUT} fill="#3a2a1e"><rect x="520" y="2010" width="780" height="90"/></g>',
    fg=ROPE, glow=glow(180, 1500, 300, "#ffd98a", .4),
    actor=dict(box=(0, 1350, 1350, 2400), fn=lambda ts, t: hodag(900, 2020, .95, t, "stand", look=(-1, .3))
               + human(230 + min(ts, 2) * 40, 2360, 1.35, t, "walk" if ts < 2 else "point", coat="#3a4a6a", hat=True, look=(1, 0))),
)


def _panic(ts, t):
    return (hodag(940, 2100, 1.0, t, "jerk", look=(-1, 0))
            + human(450 - ts * 75, 2340, 1.35, t, "run", flip=True, coat="#6a3a6a", longhair=True, skirt="#6a3a6a", expr="scared")
            + human(640 - ts * 80, 2390, 1.15, t + .4, "run", flip=True, coat="#3a6a4a", hat=True, expr="scared"))


SCENES["panic"] = dict(bg=tent(), mid=f'<g {OUT} fill="#3a2a1e"><rect x="560" y="2090" width="760" height="90"/></g>', fg='',
                       glow=glow(1000, 1700, 420, "#8aff9a", .18), actor=dict(box=(0, 1350, 1350, 2400), fn=_panic))


def _wires(ts, t):
    dy = sn(t * 6) * 28
    s = "".join(f'<path d="M1190,{1730 + dy:.0f} Q{x + 100},1240 {x},{y}" fill="none" stroke="#f4ecd0" stroke-width="7"/>' for x, y in ((330, 1760), (560, 1740), (840, 1860)))
    s += f'<g transform="translate(0,{dy * .6:.0f})">' + hodag(580, 2120, 1.0, t, "jerk") + '</g>'
    s += human(1150, 2340, 1.4, t, "reach", flip=True, expr="grin", look=(1, 0), **SHEP)
    return s


SCENES["wires"] = dict(
    bg='<rect width="1350" height="2400" fill="#241a20"/>' + "".join(f'<path d="M{x},0 Q{x + 60},900 {x},1900" fill="none" stroke="#3a2630" stroke-width="40"/>' for x in range(40, 1400, 190))
    + f'<rect x="-20" y="1900" width="1390" height="520" fill="#4a3826" {OUT}/>',
    mid=f'<g {OUT} fill="#8a6438"><rect x="200" y="2110" width="720" height="80"/><circle cx="280" cy="2230" r="50"/><circle cx="840" cy="2230" r="50"/></g>', fg='',
    glow=glow(600, 1700, 600, "#ffd98a", .2), actor=dict(box=(0, 1200, 1350, 2400), fn=_wires),
)

SCENES["mascot"] = dict(
    bg=sky("#1c2c54", "#c88a6a") + stars(7461, 25, 500) + pines(1650, 7462, "#2a3c48", 300, 500, 150)
    + "".join(f'<g {OUT}><path d="M{x},1750 V1500 L{x + 130},1390 L{x + 260},1500 V1750Z" fill="{c}"/><rect x="{x + 90}" y="1590" width="80" height="90" fill="#f3c555"/></g>' for x, c in ((20, "#7a3a34"), (1080, "#3a5470"))),
    mid=ground(1750, "#4a4a3e", 7463) + f'<g {OUT} fill="#8a8e98"><path d="M300,2150 H1060 L1100,2330 H260Z"/></g>',
    fg='', glow='',
    actor=dict(box=(0, 1500, 1350, 2400), fn=lambda ts, t: hodag(700, 2150, 1.05, t, "stand", look=(sn(t), 0))
               + human(170, 2390, 1.0, t, "wave", coat="#a8502c", expr="grin", look=(1, -1))),
)


LIFT = {"shepard": 170, "blast": 190, "tent": 130, "panic": 170, "wires": 130, "mascot": 150}


def _lift(name, dy):
    a = SCENES[name]["actor"]; f = a["fn"]; x0, y0, x1, y1 = a["box"]
    a["fn"] = lambda ts, t: f'<g transform="translate(0,{-dy})">{f(ts, t)}</g>'
    a["box"] = (x0, max(0, y0 - dy), x1, y1)


for _n, _d in LIFT.items():
    _lift(_n, _d)


def _up(name, layer, dy):
    SCENES[name][layer] = f'<g transform="translate(0,{-dy})">{SCENES[name][layer]}</g>'


for _n, _d in (("tent", 130), ("panic", 170), ("wires", 120), ("mascot", 150)):
    _up(_n, "mid", _d)
_up("tent", "fg", 60)
SCENES["panic"]["bg"] = tent()
SCENES["mascot"]["mid"] = '<rect x="-20" y="2150" width="1390" height="290" fill="#4a4a3e"/>' + SCENES["mascot"]["mid"]
