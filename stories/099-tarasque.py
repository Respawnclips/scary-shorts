"""Scenes for 099-tarasque (The Tarasque of Tarascon, Provence, France; Saint Martha tames it; the town festival since 1474).
Animated: the Tarasque (new tarasque() rig: roar / walk / tame), brave knights (human rig run, scared), Martha (human rig walk, reach, lead)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
KNIGHT = dict(coat="#8a93a6", pants="#6a7284", hair="#6a7284", helmet=True)
MARTHA = dict(coat="#c8b8a0", pants="#c8b8a0", skirt="#6a4a8a", hair="#3a2a1e", longhair=True)


def drops(ts, x0, y0, x1, y1, n=9):
    o = ""
    for i in range(n):
        u = ((ts * 1.2) + i / n) % 1
        o += f'<circle cx="{x0 + (x1 - x0) * u:.0f}" cy="{y0 + (y1 - y0) * u - 110 * sn(u * math.pi):.0f}" r="{9 - 4 * u:.1f}" fill="#bfe8ff" stroke="#0d0f15" stroke-width="3"/>'
    return o


def bunting(y0, y1, col1="#d8402a", col2="#e8c040", n=10):
    o = f'<path d="M-20,{y0} Q675,{y1} 1370,{y0}" fill="none" stroke="#0d0f15" stroke-width="6"/>'
    for i in range(n):
        u = (i + .5) / n
        x = -20 + 1390 * u
        y = y0 + (y1 - y0) * 2 * u * (1 - u) * 1.0
        o += f'<path d="M{x - 26:.0f},{y:.0f} L{x + 26:.0f},{y:.0f} L{x:.0f},{y + 60:.0f}Z" fill="{col1 if i % 2 else col2}" stroke="#0d0f15" stroke-width="4"/>'
    return o


# 0-2 river: the Tarasque heaves up out of the Rhone below the village
def _river(ts, t):
    k = cl(ts / 2.2)
    return tarasque(700, 2150 + 260 * (1 - k), 1.45, t, "roar" if ts > 2 else "walk")


SCENES["river"] = dict(bg=sky("#080c1e", "#2c3a5a") + stars(9901, 50, 800) + moon(1100, 360, 90) + hill_night(1450, "#141e26", 9902, 220)
                       + church(250, 1560, .45, lit="#f3c555") + waves(1560, "#1d3552", 9903, 4, 26),
                       mid=waves(1700, "#233f60", 9904, 3, 30), fg=waves(2150, "#1d3552", 9905, 3, 30) + waves(2290, "#162a44", 9906, 2, 30),
                       glow=glow(675, 1700, 500, "#9fd0b0", .18),
                       actor=dict(box=(0, 850, 1350, 2400), fn=_river), focus=[.5, .65])


# 3 knights: two knights charge, the beast roars and sweeps them back
def _knights(ts, t):
    o = tarasque(1000, 2250, 1.1, t, "roar")
    k = cl(ts / 1.8)
    if ts < 1.8:
        o += human(100 + 360 * k, 2300, 1.3, t, "run", hold="spear", **KNIGHT) + human(-130 + 360 * k, 2300, 1.3, t, "run", hold="spear", **KNIGHT)
    else:
        b = cl((ts - 1.8) / .6)
        o += human(460 - 330 * b, 2300, 1.3, t, "scared", flip=True, expr="shocked", **KNIGHT) + human(230 - 330 * b, 2300, 1.3, t, "scared", flip=True, expr="shocked", **KNIGHT)
    return o


SCENES["knights"] = dict(bg=sky("#0a1020", "#33425e") + stars(9907, 30, 700) + hill_night(1700, "#1a2830", 9908, 200),
                         mid=ground(1900, "#2a3a2c", 9909, pebbles=False), fg=grass(2390, "#18261e", 9910),
                         glow=glow(1000, 1900, 500, "#ffb860", .15),
                         actor=dict(box=(-150, 1250, 1350, 2400), fn=_knights), focus=[.6, .75])


# 4-5 martha: a lone woman walks up to the roaring beast, sprinkles holy water and sings; it calms
def _martha(ts, t):
    k = cl(ts / 2.4)
    mx = 160 + 330 * k
    tam = ts > 3.4
    o = tarasque(1010, 2260, 1.05, t, "tame" if tam else "roar")
    o += human(mx, 2300, 1.35, t, "walk" if ts < 2.4 else "reach", **MARTHA)
    if ts > 2.6:
        o += drops(ts, mx + 220, 2000, 800, 1960)
    if ts > 3.4:
        for i in range(3):
            u = ((ts - 3.4) * .5 + i / 3) % 1
            o += f'<text x="{mx + 60 + i * 50}" y="{1700 - 150 * u:.0f}" font-size="90" fill="#fff6c0" stroke="#0d0f15" stroke-width="5" opacity="{1 - u:.2f}" font-family="DejaVu Sans">♪</text>'
    return o


SCENES["martha"] = dict(bg=sky("#0c1226", "#46587a") + stars(9911, 30, 600) + moon(280, 420, 80) + hill_night(1650, "#18262c", 9912, 220)
                        + church(1150, 1680, .4, lit="#f3c555"),
                        mid=ground(1850, "#2a3a2c", 9913, pebbles=False), fg=grass(2390, "#18261e", 9914),
                        glow=glow(700, 1900, 500, "#bfe8ff", .15),
                        actor=dict(box=(0, 1200, 1350, 2400), fn=_martha), focus=[.5, .75])


# 6 lead: Martha leads the tamed beast into town by her belt
def _lead(ts, t):
    sh = 80 * cl(ts / 5)
    mx, tx = 860 + sh, 330 + sh
    o = tarasque(tx, 2280, .95, t, "walk", flip=True)
    hx, hy = tx + 190 * .95 + 20, 2280 - 215
    o += f'<path d="M{hx:.0f},{hy:.0f} Q{(hx + mx + 150) / 2:.0f},{hy + 120:.0f} {mx + 150:.0f},2060" fill="none" stroke="#0d0f15" stroke-width="16"/><path d="M{hx:.0f},{hy:.0f} Q{(hx + mx + 150) / 2:.0f},{hy + 120:.0f} {mx + 150:.0f},2060" fill="none" stroke="#c8a040" stroke-width="8"/>'
    o += human(mx, 2300, 1.35, t, "walk", **MARTHA)
    return o


SCENES["lead"] = dict(bg=sky("#10162c", "#c08a60") + glow(1100, 1500, 500, "#ffd49a", .4) + inn(300, 1750, .8) + inn(1100, 1750, .8, wall="#6a5a50"),
                      mid=road(1700, "#6a5a47", 675, 200, 560) if False else ground(1750, "#5a4a3a", 9915), fg="",
                      glow=glow(675, 1800, 500, "#ffd49a", .2),
                      actor=dict(box=(-100, 1500, 1350, 2400), fn=_lead), focus=[.5, .75], fog=False)


# 7-8 parade: today the town parades a giant Tarasque every June, with torches and cheering crowds
def _parade(ts, t):
    o = tarasque(-300 + 1200 * cl(ts / 7), 2250, 1.1, t, "walk", flip=True)
    o += human(210, 2330, 1.1, t, "cheer", coat="#d8402a", pants="#2a3050", hold="torch") + human(1120, 2330, 1.1, t, "cheer", coat="#e8c040", pants="#2a3050", hold_l="torch")
    return o


SCENES["parade"] = dict(bg=sky("#1a1230", "#5a3a5a") + stars(9916, 25, 500) + inn(300, 1650, .8, lit="#ffcf6a") + inn(1100, 1650, .8, lit="#ffcf6a", wall="#6a4a50") + bunting(520, 760),
                        mid=ground(1700, "#4a3a44", 9917, pebbles=False), fg="",
                        glow=glow(675, 1700, 600, "#ffb860", .25),
                        actor=dict(box=(-100, 1150, 1350, 2400), fn=_parade), focus=[.5, .72], fog=False)


# 9 close: the beast, calm now, rests its great head at the river's edge and slowly blinks
def _close(ts, t):
    return tarasque(1050, 2350, 2.3, t, "tame", look=(-1, 0))


SCENES["close"] = dict(bg=sky("#060a1a", "#24324e") + stars(9918, 60, 900) + moon(300, 380, 100),
                       mid=waves(1900, "#1d3552", 9919, 3, 26), fg=waves(2260, "#162a44", 9920, 3, 26),
                       glow=glow(420, 1750, 500, "#ffd88a", .2),
                       actor=dict(box=(0, 1000, 1350, 2400), fn=_close), focus=[.4, .7], fog=False)
