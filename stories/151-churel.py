"""Scenes for 151-churel. Animated: the Churel (new rig: glides, beckons, feet point backwards, true face) and the young traveler (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
TRV = dict(coat="#d8d0b8", pants="#d8d0b8", skin="#c89a72", hair="#17181d")
NIGHT = lambda sd=5: sky("#0a0e24", "#2c3a5a") + stars(sd, 60, 900)
VILL = lambda: hill_night(1700, "#101a22", 3, 200) + coconut_palm(150, 1750, 800, "#16302a", 2) + coconut_palm(1220, 1760, 700, "#16302a", 5)


# 1. a lovely woman walks the village road at night
def _road(ts, t):
    return churel(150 + ts * 70, 2250, 1.2, t, "walk", look=(1, 0))


SCENES["road"] = dict(bg=NIGHT(3) + moon(1020, 560, 150, "#f0ead0") + VILL(), mid=ground(1950, "#2a2a22", 4) + road(1950, "#4a4232", 675, 140, 800),
                      fg=fog(2000, 300, "#8aa0c0", .25), glow=glow(1020, 560, 700, "#f0ead0", .14), actor=dict(box=(0, 1500, 1350, 2400), fn=_road))


# 2. the sorrowful spirit under the moon
def _spirit(ts, t):
    return churel(520, 2200, 1.5, t, "stand", look=(sn(t * .5), 0), alpha=.95)


SCENES["spirit"] = dict(bg=NIGHT(8) + moon(900, 700, 200, "#f0ead0") + VILL(), mid=ground(1900, "#1c2a28", 5), fg=fog(2000, 300, "#8aa0c0", .3),
                        glow=glow(520, 1800, 600, "#bfd0ff", .16), actor=dict(box=(100, 1300, 1000, 2400), fn=_spirit))


# 3. under the banyan she beckons, the traveler comes
def _banyan(ts, t):
    o = churel(980, 2150, 1.3, t, "beckon", flip=True, look=(-1, 0))
    o += human(120 + ts * 90, 2330, 1.45, t, "walk", hold="lantern", expr="calm", look=(1, 0), **TRV)
    return o


SCENES["banyan"] = dict(bg=NIGHT(12) + VILL() + banyan(1000, 2050, 1.5), mid=ground(2050, "#1c2a28", 6) + grass(2150, "#1a2c22", 3, 14),
                        fg=fog(2050, 280, "#8aa0c0", .28), glow=glow(300, 2000, 500, "#ffcf6a", .12), actor=dict(box=(0, 1500, 1350, 2400), fn=_banyan))


# 4. close-up: her feet turn backwards
def _feet(ts, t):
    return churel(675, 2160, 2.0, t, "walk")


SCENES["feet"] = dict(bg=sky("#0a0e1c", "#2a3a4a"), mid=ground(2100, "#2a2a22", 7) + grass(2250, "#1a2c22", 9, 16), fg="",
                      glow=glow(675, 2200, 700, "#bfd0ff", .18), actor=dict(box=(0, 900, 1350, 2400), fn=_feet))


# 5. her face changes
def _face(ts, t):
    k = min(1.0, max(0.0, (ts - .4) / 1.2))
    o = churel(675, 2200, 2.5, t, "stand", true=k, look=(0, 0))
    return o


SCENES["face"] = dict(bg=sky("#0a0612", "#2a1a30") + stars(5, 20, 700), mid="", fg="", glow=glow(675, 1250, 700, "#ff3a3a", .2),
                      actor=dict(box=(0, 500, 1350, 2400), fn=_face))


# 6. the traveler runs home past a door with iron and mustard seeds
def _seeds():
    s = ""
    for k in range(30):
        s += f'<circle cx="{150 + (k * 83) % 1000}" cy="{2090 + (k * 37) % 120}" r="7" fill="#e0c040" stroke="#0d0f15" stroke-width="2"/>'
    return s


def _run(ts, t):
    return human(80 + ts * 190, 2330, 1.5, t, "run", hold="lantern", expr="scared", look=(1, 0), **TRV)


SCENES["run"] = dict(bg=NIGHT(21) + VILL() + farmhouse(1050, 2000, 1.5, snow_=False) + '<path d="M1040,1660 a40,40 0 1,1 40,0" fill="none" stroke="#9aa2b0" stroke-width="12"/>',
                     mid=ground(2050, "#1c2a28", 8) + _seeds(), fg=fog(2000, 280, "#8aa0c0", .25), glow="",
                     actor=dict(box=(0, 1500, 1350, 2400), fn=_run))


# 7. she still waits under the banyan, far away
def _end(ts, t):
    return churel(560, 1950, .7, t, "beckon", alpha=.7)


SCENES["end"] = dict(bg=NIGHT(33) + moon(1000, 600, 170, "#f0ead0") + VILL() + banyan(600, 2000, 1.2), mid=ground(2000, "#1c2a28", 9), fg=fog(2000, 280, "#8aa0c0", .3),
                     glow=glow(560, 1700, 500, "#bfd0ff", .15), actor=dict(box=(250, 1300, 900, 2100), fn=_end))
