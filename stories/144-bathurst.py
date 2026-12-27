"""Scenes for 144-bathurst (1809 Perleberg mystery). Animated: Bathurst (human rig, walks round the horses and fades away), carriage with horses, servants."""
import math
from toon import *

SCENES = {}
sn = math.sin
BATH = dict(coat="#2c3a5c", pants="#d8d0b8", hat=True)
SERV = dict(coat="#6a4a3a", pants="#2a2a34")
NIGHT = lambda sd=9: sky("#0a0c20", "#363858") + stars(sd, 60, 900)


def cobble(y, col="#3a3a40"):
    s = ground(y, col, 6, False)
    for i in range(7):
        s += f'<path d="M-20,{y + 60 + i * 55} Q675,{y + 40 + i * 55} 1370,{y + 60 + i * 55}" fill="none" stroke="#0d0f15" stroke-width="3" opacity=".4"/>'
    return s


def shrink(o, a):
    return f'<g opacity="{max(0.0, min(1.0, a)):.2f}">{o}</g>'


# 1. the carriage rattles through the night
def _carriage(ts, t):
    return stagecoach(-1550 + ts * 520, 2300, 1.0, t, "trot")


SCENES["carriage"] = dict(bg=NIGHT() + moon(1000, 460, 110, "#e8e2cc") + dunes(1500, "#1c2036", 3, 300, 500) + pineline(1800, "#101820", 4, 300, 600, 100), mid=ground(1900, "#2a2a24") + road(1900, "#5a4e40", 675, 40, 700),
                          fg=fog(2050, 300, "#9fb4d8", .3), glow=glow(1000, 460, 600, "#e8e2cc", .12), actor=dict(box=(0, 1700, 1350, 2400), fn=_carriage))


# 2. the inn, he steps down
def _inn(ts, t):
    return human(420 + min(ts, 3) * 60, 2300, 1.6, t, "walk" if ts < 3 else "stand", look=(1, 0), hold="lantern", **BATH)


SCENES["inn"] = dict(bg=NIGHT(4) + moon(250, 430, 100, "#e8e2cc") + dunes(1400, "#1c2036", 6, 260, 400) + fachwerk(900, 1950, 1.7) + lantern(1220, 1900, 1.3), mid=cobble(1950),
                     fg=fog(2100, 300, "#9fb4d8", .25), glow=glow(900, 1700, 800, "#f3c555", .14), actor=dict(box=(100, 1500, 1000, 2400), fn=_inn))


# 3. he walks around the horses (hidden behind them) and is gone
def _horses(ts, t):
    a = 1.0 if ts < 2.6 else 1.0 - (ts - 2.6) * 1.5
    px = 1000 - ts * 150
    o = shrink(human(px, 2300, 1.5, t, "walk", look=(-1, 0), **BATH), a) if a > 0 else ""
    o += stagecoach(-640, 2330, 1.0, t, "stop")
    return o


SCENES["horses"] = dict(bg=NIGHT(7) + dunes(1500, "#1c2036", 2, 260, 400) + pineline(1850, "#101820", 3, 300, 600, 100), mid=cobble(1900) + fence(1860), fg="", glow=glow(675, 1900, 800, "#f3c555", .1),
                        actor=dict(box=(0, 1500, 1350, 2400), fn=_horses))


# 4. the servants wait
def _serv(ts, t):
    o = human(330, 2300, 1.6, t, "stand", look=(1, 0), expr="calm" if ts < 2 else "scared", hold="lantern", **SERV)
    o += human(680, 2300, 1.6, t + 1, "scared" if ts > 2.5 else "stand", look=(1, 0), expr="shocked", flip=True, **dict(SERV, coat="#4a5a3a"))
    return o


SCENES["servants"] = dict(bg=NIGHT(12) + moon(1050, 420, 110, "#e8e2cc") + dunes(1450, "#1c2036", 5, 260, 400) + fachwerk(1000, 1950, 1.5), mid=cobble(1950),
                          fg=fog(2100, 300, "#9fb4d8", .25), glow=glow(675, 2000, 800, "#f3c555", .1), actor=dict(box=(0, 1500, 1350, 2400), fn=_serv))


# 5. searching with lanterns, a fur coat on the ground
def _search(ts, t):
    o = human(250 + ts * 60, 2280, 1.55, t, "walk", look=(1, 0), hold="lantern", **SERV)
    o += human(900 - ts * 40, 2280, 1.55, t + 2, "walk", look=(-1, 0), hold="lantern", flip=True, **dict(SERV, coat="#4a5a3a"))
    return o


SCENES["search"] = dict(bg=sky("#06070f", "#1c1c30") + stars(2, 20, 700) + dunes(1500, "#14162a", 7, 260, 400) + fachwerk(250, 1900, 1.2, "#5a4a2a", "#4a4638", "#14100c", "#241a1a") + fachwerk(1150, 1900, 1.2, "#5a4a2a", "#4a4638", "#14100c", "#241a1a"), mid=cobble(1900, "#2c2c34") + furcoat(1000, 2380, 1.0),
                        fg=fog(2000, 350, "#9fb4d8", .35), glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_search))


# 6. the empty yard, a faint figure dissolves
def _empty(ts, t):
    return shrink(human(675, 2280, 1.6, t, "stand", look=(0, 0), expr="calm", **BATH), .22 + .18 * sn(t * 1.3))


SCENES["empty"] = dict(bg=NIGHT(21) + moon(300, 440, 130, "#e8e2cc") + dunes(1450, "#1c2036", 9, 260, 400) + pineline(1800, "#101820", 5, 300, 600, 100), mid=cobble(1900, "#2a2a30"),
                       fg=fog(1950, 450, "#9fb4d8", .4), glow=glow(675, 2000, 700, "#bfe8ff", .1), actor=dict(box=(250, 1500, 1100, 2400), fn=_empty))
