"""Scenes for 107-lizard-man (Scape Ore Swamp, South Carolina, summer 1988).
Animated: the lizard man (rises, charges, clings to the roof, peers), the young driver."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
MAN = dict(coat="#3a6a9a", pants="#2a2a34", hair="#5a3a1e")


def cypress(x, y, h, col="#14241c"):
    o = f'<g fill="{col}" {OUT}><path d="M{x - 70},{y} Q{x - 16},{y - 90} {x - 22},{y - h} L{x + 22},{y - h} Q{x + 16},{y - 90} {x + 70},{y}Z"/>'
    for i, (dx, dy, rx) in enumerate(((-60, 0, 150), (70, 110, 140), (-30, 230, 170))):
        o += f'<ellipse cx="{x + dx}" cy="{y - h + dy}" rx="{rx}" ry="58"/>'
    o += '</g>'
    for dx in (-150, -80, 40, 130):
        o += f'<path d="M{x + dx},{y - h + 140} q-12,90 4,170" fill="none" stroke="#52665a" stroke-width="10" opacity=".8"/>'
    return o


def swampsky(top="#0c1420", bot="#2c4a44"):
    return sky(top, bot) + stars(107, 40, 700) + moon(1060, 360, 90, "#e4ecc8")


def water(y):
    return waves(y, "#1c3a34", seed=17, rows=8, hi=12, line="#0d0f15")


def _rise(ts, t):
    u = ease((ts - .2) / 1.8)
    return lizardman(675, 2900 - 440 * u + sn(t * 2) * 6, 1.6, t, "stand", look=(sn(t * .7), 0))


SCENES["swamp"] = dict(bg=swampsky() + cypress(200, 1700, 1100) + cypress(1180, 1750, 1000) + cypress(560, 1550, 700, "#1c3028"),
                       mid=water(1650), glow=glow(675, 1650, 600, "#6adf8a", .18),
                       fg=('<path d="M-20,1990 Q340,1950 675,1990 T1370,1975 V2420 H-20Z" fill="#152e2a" stroke="#0d0f15" stroke-width="6"/>'
                           '<path d="M420,2040 h200 M760,2080 h180 M250,2160 h240 M850,2230 h220" stroke="#6a9a8a" stroke-width="8" fill="none" opacity=".6"/>'
                           + grass(2320, "#1c3a26", 7)),
                       actor=dict(box=(150, 900, 1200, 2100), fn=_rise), focus=[.5, .62])


def night_road(seed=3):
    return (swampsky("#0a1020", "#2a3c52") + treeline(1600, "#10201c", seed, 320, 640) + ground(1600, "#2c3a30", seed)
            + '<g fill="#3a3a44" stroke="#0d0f15" stroke-width="6"><path d="M-20,1860 H1370 V2260 H-20Z"/></g>'
            + '<path d="M0,2060 h160 M300,2060 h160 M600,2060 h160 M900,2060 h160 M1200,2060 h160" stroke="#d8c860" stroke-width="16"/>')


def _tire(ts, t):
    scared = ts > 2.4
    o = car(830, 2120, 1.35, 0, beams=True, speed=0.0, passengers=False)
    o += f'<g {OUT}><path d="M560,2180 l40,-60 40,60Z" fill="#c8303a"/></g>'
    o += human(420, 2200, 1.6, t, "scared" if scared else "wash", look=(-1, -.2) if ts > 1.6 else (1, .8), expr="shocked" if ts > 1.8 else "calm", **MAN)
    wx, wy = (200, 2130) if scared else (425 + sn(t * 8) * 8, 1975)
    o += f'<g {OUT}><circle cx="{wx:.0f}" cy="{wy}" r="100" fill="#14161b"/><circle cx="{wx:.0f}" cy="{wy}" r="46" fill="#aab0bc"/></g>'
    return o


SCENES["tire"] = dict(bg=night_road(4), mid="", glow=glow(150, 1980, 420, "#fff1b0", .25), fg="",
                      actor=dict(box=(0, 1300, 1350, 2320), fn=_tire), focus=[.45, .72])


def _charge(ts, t):
    u = ease(ts / 2.8)
    s = 1.0 + 1.85 * u
    return lizardman(675 + sn(t * 3) * 30 * (1 - u), 2120 + 420 * u, s, t, "run", look=(sn(t), .2))


SCENES["charge"] = dict(bg=night_road(5) + glow(675, 1400, 700, "#ff5a3a", .16), mid="", glow="", fg="",
                        actor=dict(box=(0, 350, 1350, 2400), fn=_charge), focus=[.5, .42], fog=False)


def _roof(ts, t):
    jolt = sn(t * 15) * 6
    o = car(690, 2270 + jolt * .3, 1.55, t, flip=False, body="#7a2a2a", speed=1.6)
    o += lizardman(720, 1970 + jolt, .9, t, "cling", look=(-.6, .8))
    for i in range(6):
        u = (t * 2.2 + i / 6) % 1.0
        o += f'<path d="M{1100 + u * 320:.0f},{2040 + i * 55} h{120 + i * 8}" stroke="#d8e4f0" stroke-width="10" opacity="{.7 * (1 - u):.2f}" fill="none"/>'
    return o


def _speed_trees(seed):
    return swampsky("#0a0e1c", "#32465a") + treeline(1700, "#132420", seed, 300, 700) + ground(1700, "#2a362e", seed)


SCENES["roof"] = dict(bg=_speed_trees(8) + '<g fill="#3a3a44" stroke="#0d0f15" stroke-width="6"><path d="M-20,2120 H1370 V2400 H-20Z"/></g>',
                      mid="", glow="", fg=grass(2330, "#1c3226", 9),
                      actor=dict(box=(0, 1100, 1350, 2380), fn=_roof), focus=[.52, .66])


def _scratches(x, y, s=1.0):
    return "".join(f'<path d="M{x + i * 34 * s},{y} l{-50 * s},{120 * s}" stroke="#e8e4d0" stroke-width="{11 * s}" fill="none"/>' for i in range(3))


def footprint(x, y, s=1.0, col="#1c120c"):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{col}" stroke="#0d0f15" stroke-width="4">'
            '<path d="M-30,60 Q-40,10 -70,-40 L-30,-20 L0,-80 L30,-20 L70,-40 Q40,10 30,60Q0,90 -30,60Z"/></g>')


def _cars(ts, t):
    o = human(1010, 2040, 1.35, t, "point" if ts > 1 else "stand", flip=True, look=(1, .5), expr="shocked",
              coat="#6a5a3a", pants="#3a3428", hair="#3a2a1e", hat=True)
    return o


SCENES["cars"] = dict(bg=sky("#3a4a6a", "#d8a878") + treeline(1500, "#2a3a34", 12, 300, 560) + ground(1500, "#5a4a38", 12),
                      mid=car(500, 1960, 1.4, beams=False, body="#4a6a8a", speed=0.0, passengers=False) + _scratches(250, 1690, 1.2) + _scratches(590, 1700, 1.0)
                          + '<path d="M760,1760 q30,40 0,80 q-34,-10 -20,-40 q-10,-20 20,-40Z" fill="#14161b"/>'
                          + "".join(footprint(x, y, s) for x, y, s in ((200, 2110, .9), (380, 2230, 1.1), (600, 2130, 1.0), (790, 2260, 1.25), (1030, 2180, 1.1))),
                      glow="", fg="", actor=dict(box=(150, 1350, 1350, 2100), fn=_cars), focus=[.45, .68])


def _radio(ts, t):
    o = human(330, 2230, 1.7, t, "cheer" if ts > 2.2 else "point", look=(1, -.4), expr="grin",
              coat="#a8603a", pants="#2a2a34", hair="#17181d")
    r = random.Random(5)
    for i in range(16):
        u = (t * .35 + i / 16) % 1.0
        x = r.randint(100, 1250) + sn(t * 2 + i) * 30
        o += (f'<g transform="translate({x:.0f},{300 + u * 700:.0f}) rotate({sn(t * 3 + i) * 30:.0f})"><rect x="-44" y="-22" width="88" height="44" fill="#7ab86a" {OUT}/>'
              '<circle r="13" fill="#d8eac8"/></g>')
    return o


def _poster():
    return (f'<g {OUT}><path d="M560,1330 H1230 V2080 H560Z" fill="#e8dcb8"/></g>'
            '<g font-family="DejaVu Sans" font-weight="bold" text-anchor="middle" fill="#2a1c14">'
            '<text x="895" y="1450" font-size="92">REWARD</text><text x="895" y="1980" font-size="104" fill="#8a1c1c">$1,000,000</text></g>'
            + lizardman(895, 1780, .62, 0, "head"))


SCENES["reward"] = dict(bg=sky("#1c2448", "#8a6a6a") + stars(71, 30, 500) + ground(2100, "#4a4038")
                            + f'<g {OUT}><rect x="630" y="2070" width="40" height="300" fill="#4a3322"/><rect x="1120" y="2070" width="40" height="300" fill="#4a3322"/></g>',
                        mid=_poster(), glow=glow(895, 1650, 600, "#ffe9a8", .2), fg="",
                        actor=dict(box=(0, 250, 1350, 2400), fn=_radio), focus=[.55, .66], fog=False)


def _eyes(ts, t):
    u = ease((ts - .6) / 2.8)
    o = car(360, 2190, 1.0, 0, flip=True, body="#6a2a2a", beams=True, speed=0.0, passengers=False)
    o += lizardman(950, 2560 - 470 * u + sn(t * 2) * 8, 1.15, t, "stand", look=(-1, .1))
    return o


SCENES["eyes"] = dict(bg=swampsky("#060a14", "#1e3438") + cypress(1150, 1750, 1100) + cypress(160, 1650, 900),
                      mid=water(1650) + ground(1900, "#22302a", 21), glow=glow(950, 1500, 500, "#ff3a2a", .14),
                      fg=bush(1180, 2330, 1.6, "#1c3a28") + bush(850, 2400, 1.3, "#162e20") + grass(2350, "#1c3a26", 22),
                      actor=dict(box=(0, 1100, 1350, 2400), fn=_eyes), focus=[.62, .62])
