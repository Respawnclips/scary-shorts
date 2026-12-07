"""Scenes for 083-gef-mongoose (Isle of Man, 1931). Animated: Gef the mongoose (new gef() rig), farmer family and ghost hunter (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
FARMER = dict(coat="#5a4a3a", pants="#2a2a34", hair="#3a2a1c", hat=True)
WIFE = dict(coat="#7a3a4a", pants="#2a2a34", hair="#5a3a22", longhair=True, skirt="#4a2a3a")
HUNT = dict(coat="#3a3a4a", pants="#22252d", hair="#2a2a2a", hat=True, beard=None)


def night(seed):
    return sky("#0a1226", "#3a4a66") + stars(seed, 40, 800) + moon(1050, 300, 90)


def planks(x0, y0, x1, y1, col="#5a4030", seed=1):
    s = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{col}"/>'
    for x in range(x0, x1, 120):
        s += f'<path d="M{x},{y0} V{y1}" stroke="#2a1c12" stroke-width="7"/>'
    r = random.Random(seed)
    for _ in range(18):
        x = r.randrange(x0, x1); y = r.randrange(y0, y1 - 80)
        s += f'<path d="M{x},{y} q8,30 0,70" stroke="#3a281a" stroke-width="4" fill="none"/>'
    return s


def stonewall(y, col="#4a4a50", seed=3):
    r = random.Random(seed)
    s = f'<g {OUT}>'
    for i in range(-1, 14):
        h = 130 + r.randrange(0, 50)
        s += f'<rect x="{i * 110 + r.randrange(0, 12)}" y="{y - h + r.randrange(0, 20)}" width="{108}" height="{h + 400}" rx="26" fill="{col}"/>'
    return s + '</g>'


# 0 farm: a lonely farmhouse on the hill, Gef scurries along the foreground
def _farm(ts, t):
    return gef(-250 + ts * 330, 2230, 1.0, t, "run")


SCENES["farm"] = dict(bg=night(8301) + hill_night(1500, "#1b2a24", 8302, 200),
                      mid=farmhouse(640, 1760, 1.7, "#f3c555", "#8a7a66", "#3a2c28", False) + ground(1780, "#243a2c", 8303),
                      fg=grass(2350, "#1a2e22", 8304, 20), glow=glow(640, 1500, 600, "#f3c555", .22),
                      actor=dict(box=(0, 1850, 1350, 2400), fn=_farm))


# 1-2 wall: the family listens, Gef peeks over the partition and chatters
def _wall(ts, t):
    return (human(250, 2250, 1.7, t, "stand", expr="shocked" if ts > 1 else "calm", look=(1, -.3), **FARMER)
            + human(470, 2300, 1.45, t + 1, "scared" if ts > 2 else "stand", expr="scared", look=(1, -.3), **WIFE)
            + gef(930, 1500, 1.15, t, "peek", peek=cl(ts / 1.5), look=(-.5, 0)))


SCENES["wall"] = dict(bg='<rect width="1350" height="2400" fill="#1c1410"/>' + planks(-20, 0, 1370, 2100, "#4a3626", 1)
                      + window(120, 500, 260, 320, "#2a3a5a") + f'<g {OUT}><rect x="560" y="700" width="260" height="200" fill="#6a5a44"/></g>',
                      mid='', fg=f'<g {OUT}>' + planks(640, 1580, 1400, 2420, "#3a281c", 2) + '<rect x="620" y="1560" width="780" height="40" fill="#2a1c12"/></g>',
                      glow=glow(300, 1900, 700, "#ffd98a", .2), actor=dict(box=(0, 1050, 1350, 2400), fn=_wall))


# 3-4 sing: Gef upright, singing and joking, notes float up
def _sing(ts, t):
    n = ''
    for i in range(5):
        u = (t * .5 + i * .2) % 1
        n += f'<text x="{300 + i * 190 + sn(t * 2 + i) * 30:.0f}" y="{1700 - u * 700:.0f}" font-size="90" font-family="DejaVu Sans" fill="#f3d58a" opacity="{1 - u:.2f}" stroke="none">{"♪♫"[i % 2]}</text>'
    return gef(675, 2220, 1.9, t, "sit", look=(sn(t * .8) * .8, 0)) + n


SCENES["sing"] = dict(bg='<rect width="1350" height="2400" fill="#1c1410"/>' + planks(-20, 0, 1370, 2000, "#4a3626", 3) + f'<rect x="-20" y="1980" width="1390" height="500" fill="#2a1c12" {OUT}/>'
                      + window(120, 420, 260, 300, "#2a3a5a"), mid='', fg='', glow=glow(675, 1700, 800, "#ffd98a", .2),
                      actor=dict(box=(0, 1000, 1350, 2400), fn=_sing))


# 5 visit: visitors search the room, Gef flashes across the back
def _visit(ts, t):
    g = gef(-300 + max(0, ts - 1.2) * 1500, 2020, .55, t, "run") if ts > 1.2 else ''
    return (human(250 + sn(t * .7) * 20, 2300, 1.6, t, "scared" if ts > 2 else "stand", hold="lantern", expr="shocked", look=(1 if sn(t) > 0 else -1, 0), **FARMER)
            + human(1000, 2280, 1.5, t + .8, "point", expr="shocked", look=(-1, 0), **WIFE) + g)


SCENES["visit"] = dict(bg='<rect width="1350" height="2400" fill="#1c1410"/>' + planks(-20, 0, 1370, 1950, "#4a3626", 5) + f'<rect x="-20" y="1930" width="1390" height="560" fill="#2a1c12" {OUT}/>'
                       + window(520, 520, 300, 360, "#2a3a5a"), mid='', fg='', glow=glow(300, 1800, 600, "#ffd98a", .22),
                       actor=dict(box=(0, 1000, 1350, 2400), fn=_visit))


# 6-7 hunter: the ghost hunter holds up the hairs, Gef watches over the stone wall
def _hunter(ts, t):
    return (human(900, 2200, 1.7, t, "reach", hold="lantern", expr="calm" if ts < 2 else "shocked", look=(-1, 0), **HUNT)
            + gef(300, 2020, 1.3, t, "peek", peek=cl((ts - .8) / 1.4), look=(1, 0)))


SCENES["hunter"] = dict(bg=night(8306) + hill_night(1450, "#1b2a24", 8307, 200) + ground(1700, "#243a2c", 8308) + f'<g {OUT}><rect x="1000" y="1100" width="260" height="620" fill="#6a5a50"/><path d="M1000,1100 L1130,960 L1260,1100Z" fill="#3a2c28"/></g>',
                        mid='', fg=stonewall(2290) + grass(2380, "#1a2e22", 8309, 14), glow=glow(900, 1900, 500, "#ffd98a", .2),
                        actor=dict(box=(0, 1400, 1350, 2400), fn=_hunter))


# 8 end: extreme close-up, two eyes watch from the dark
SCENES["end"] = dict(bg='<rect width="1350" height="2400" fill="#0b0806"/>' + glow(675, 1300, 1000, "#6a4a2a", .35), mid='',
                     fg=f'<g {OUT}>' + planks(-20, 1800, 1370, 2420, "#2a1c12", 7) + '<rect x="-20" y="1780" width="1390" height="44" fill="#1a1008"/></g>',
                     glow=glow(675, 1300, 600, "#ffd98a", .15),
                     actor=dict(box=(0, 600, 1350, 2000), fn=lambda ts, t: gef(675, 1560, 2.8, t, "peek", peek=1, look=(sn(t * .7) * .6, .1), talk=0.0 if ts < 2 else None)))
