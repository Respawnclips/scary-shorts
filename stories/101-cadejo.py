"""Scenes for 101-cadejo (El Cadejo, spirit dogs of Guatemala and Central America).
Animated: the white and black Cadejo (walk, growl, leap, slink, sit) and the night walker (stumbling walk, scared, point)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
MAN = dict(coat="#a8552e", pants="#3a3f55", hair="#17181d", skin="#c48a62", mustache="#17181d")
WHITE = dict(col="#eef1f7", shade="#bcc6da", eyec="#6fd4ff")
BLACK = dict(col="#1b1922", shade="#100f16", eyec="#ff2a1a", chain=True, line="#6a7394")


def adobe(x, y, w, h, wall, roof="#8a3f2e", lit=True, door=True):
    s = f'<g {OUT}><rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{wall}"/>'
    s += f'<path d="M{x - 30},{y - h + 14} L{x + 20},{y - h - 80} H{x + w - 20} L{x + w + 30},{y - h + 14}Z" fill="{roof}"/>'
    if door:
        s += f'<path d="M{x + 40},{y} V{y - 170} a50,50 0 0 1 100,0 V{y}Z" fill="#3b2a1f"/>'
    s += f'<rect x="{x + w - 130}" y="{y - h + 80}" width="80" height="90" fill="{"#f3c555" if lit else "#171b2a"}"/><path d="M{x + w - 90},{y - h + 80} v90" fill="none"/>'
    return s + '</g>'


def cobbles(y, col="#4a4450", seed=4):
    r = random.Random(seed)
    s = ground(y, col, seed, pebbles=False)
    for _ in range(90):
        cx, cy = r.randint(0, 1350), r.randint(int(y) + 40, 2380)
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="{r.randint(24, 46)}" ry="{r.randint(10, 20)}" fill="#3a3542" stroke="#0d0f15" stroke-width="3"/>'
    return s


NIGHT = sky("#070a1c", "#35335c") + stars(10101, 60, 800)
VOLC = volcano(980, 1640, 1400, 850, "#1c2040", "#1c2040")


def _village(ts, t):
    mx = 1150 - 620 * cl(ts / 8)
    return (cadejo(1400 - 300 * cl(ts / 6), 1930, .8, t, "walk", **WHITE)
            + human(mx, 2230, 1.55, t, "walk", flip=True, look=(1, 0), hold="lantern", **MAN))


SCENES["village"] = dict(bg=NIGHT + moon(260, 430, 100) + VOLC,
                         mid=adobe(-60, 1700, 430, 380, "#6a5a6a") + adobe(960, 1690, 440, 420, "#7a5a50", lit=False) + cobbles(1700, seed=10102),
                         fg=grass(2390, "#14151c", 10103, 10), glow=glow(1280, 1500, 260, "#f3c555", .3),
                         actor=dict(box=(0, 1350, 1500, 2400), fn=_village), focus=[.55, .72])


def _pair(ts, t):
    return (glow(360, 1850, 420, "#6fd4ff", .18) + glow(1000, 1850, 420, "#ff2a1a", .22)
            + cadejo(440, 2120, 1.45, t, "growl" if ts > 1.5 else "stand", flip=True, **WHITE)
            + cadejo(940, 1640 - 0, 1.3, t + 1.3, "growl", **BLACK))


def _pair2(ts, t):
    w = cadejo(330, 2180, 1.25, t, "stand", flip=True, **WHITE)
    b = cadejo(1010, 2180, 1.25, t + 1.3, "growl" if ts > 1.4 else "stand", **BLACK)
    return glow(330, 1800, 430, "#6fd4ff", .2) + glow(1010, 1800, 430, "#ff2a1a", .25) + w + b


SCENES["pair"] = dict(bg=sky("#03040c", "#1b1c38") + stars(10104, 40, 700) + moon(675, 520, 150) + treeline(1900, "#141a2c", 10105, 260, 560),
                      mid=ground(2180, "#221f2a", 10106), fg="", glow="",
                      actor=dict(box=(0, 1300, 1350, 2400), fn=_pair2), focus=[.5, .75])


def _guard(ts, t):
    x = 180 + 520 * cl(ts / 7)
    return (glow(x + 340, 1980, 380, "#8fdcff", .3)
            + human(x, 2220, 1.55, t, "walk", look=(1, 0), hold="lantern", **MAN)
            + cadejo(x + 420, 2250, 1.05, t, "walk", flip=True, **WHITE))


SCENES["guard"] = dict(bg=sky("#0a1430", "#4a6a8a") + stars(10107, 50, 800) + moon(1050, 420, 110) + hill_night(1650, "#1f3440", 10108, 320),
                       mid=ground(1780, "#3a4040", 10109, pebbles=False) + road(1790, x=675, far=60, near=720, col="#6a5a47"),
                       fg=grass(2395, "#182a22", 10110), glow="",
                       actor=dict(box=(0, 1300, 1400, 2400), fn=_guard), focus=[.55, .72])


def _black(ts, t):
    x = 1180 - 520 * cl(ts / 6)
    return glow(x - 180, 1700, 360, "#ff2a1a", .25) + cadejo(x, 2140, 1.75, t, "slink" if ts < 3 else "growl", **BLACK)


SCENES["black"] = dict(bg=sky("#0a0308", "#3a1420") + stars(10111, 25, 600) + moon(330, 500, 130, "#e8b0a0") + treeline(1850, "#150a12", 10112, 300, 700),
                       mid=ground(2130, "#2a1c22", 10113), fg=bare_tree(30, 2400, 1300, "#0a0608", 10114) + bare_tree(1330, 2400, 1100, "#0a0608", 10115),
                       glow="", actor=dict(box=(0, 1300, 1500, 2400), fn=_black), focus=[.45, .7])


def _tale(ts, t):
    if ts < 3.0:
        x = 250 + 110 * ts + sn(t * 2.6) * 26
        man = f'<g transform="rotate({sn(t * 2.6) * 6:.1f} {x} 2230)">' + human(x, 2230, 1.6, t, "walk", look=(1, 0), **MAN) + '</g>'
    else:
        man = human(580, 2230, 1.6, t, "scared", flip=True, look=(1, 0), **MAN)
    dx = min(230, -300 + 120 * ts)
    dog = glow(dx + 140, 1900, 260, "#ff2a1a", .3) + cadejo(dx, 2120, 1.0, t, "slink", flip=True, **BLACK) if ts > 1.2 else ""
    return dog + man


SCENES["tale"] = dict(bg=NIGHT + moon(1100, 380, 80) + treeline(1500, "#141a30", 10116, 200, 420),
                      mid=adobe(820, 1800, 460, 420, "#5a4a5a", lit=True) + cobbles(1800, seed=10117),
                      fg=grass(2395, "#14151c", 10118, 10), glow=glow(1190, 1520, 240, "#f3c555", .3),
                      actor=dict(box=(0, 1300, 1350, 2400), fn=_tale), focus=[.4, .72])


def _fight(ts, t):
    man = human(245, 2260, 1.25, t, "scared", look=(1, 0), **MAN)
    a = cl(ts / .9)
    wx = 240 + 290 * a
    wy = 2150 - sn(a * math.pi) * 460
    if ts < .9:
        white = cadejo(wx, wy, 1.15, t, "leap", flip=True, **WHITE)
    else:
        lunge = max(0.0, sn((ts - .9) * 3.2)) * 70
        white = cadejo(530 + lunge, 2150 - max(0.0, sn((ts - .9) * 6.4)) * 60, 1.15, t, "growl", flip=True, **WHITE)
    back = cl((ts - 3.4) / 2.2)
    if back <= 0:
        black = cadejo(1060 - max(0.0, sn((ts - .9) * 3.2 + 2)) * 60, 2150, 1.15, t + 1, "growl", **BLACK)
    else:
        black = f'<g opacity="{1 - .5 * back:.2f}">' + cadejo(1060 + 420 * back, 2150 - 60 * back, 1.15 - .35 * back, t + 1, "walk", flip=True, **BLACK) + '</g>'
    return man + glow(560, 1850, 380, "#8fdcff", .3) + black + white


SCENES["fight"] = dict(bg=sky("#070a1c", "#4a2a4a") + stars(10119, 50, 800) + moon(675, 500, 170) + treeline(1850, "#161428", 10120, 250, 520),
                       mid=cobbles(2000, seed=10121), fg="", glow="",
                       actor=dict(box=(0, 1150, 1500, 2400), fn=_fight), focus=[.55, .74])


def _door(ts, t):
    ex = sn(t * .7) * 8
    op = .5 + .5 * cl(ts / 1.5)
    eyes = (f'<g opacity="{op:.2f}">' + glow(1100 + ex, 1780, 150, "#ff2a1a", .7)
            + ("" if (t % 2.9) < .14 else f'<ellipse cx="{1060 + ex}" cy="1780" rx="22" ry="13" fill="#ff3a22"/><ellipse cx="{1140 + ex}" cy="1780" rx="22" ry="13" fill="#ff3a22"/>') + '</g>')
    return (eyes + human(380, 2150, 1.5, t, "stand", look=(1, 0), expr="scared", hold="lantern", **MAN)
            + glow(720, 2000, 330, "#8fdcff", .22) + cadejo(700, 2200, 1.0, t, "sit", flip=True, **WHITE))


SCENES["door"] = dict(bg=sky("#03040c", "#171a36") + stars(10122, 50, 800) + moon(980, 420, 90) + treeline(1900, "#0b0f1e", 10123, 280, 520),
                      mid=adobe(-120, 2080, 640, 700, "#6a4f48", door=False, lit=False)
                          + f'<path d="M200,2150 V1500 a170,170 0 0 1 340,0 V2150Z" fill="#e8a94a" {OUT}/>' + cobbles(2100, seed=10124),
                      fg=grass(2395, "#10121a", 10125, 12), glow=glow(370, 1780, 420, "#f3c555", .35),
                      actor=dict(box=(100, 1350, 1300, 2400), fn=_door), focus=[.55, .74])
