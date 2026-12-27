"""Scenes for 143-la-llorona (Mexican folklore). Animated: La Llorona (new rig: floats, wails, reaches, glides) and a walking man (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
MAN = dict(coat="#8a5a3a", pants="#2a2a34", hat=True)
NIGHT = lambda sd=9: sky("#080c28", "#2e3c6a") + stars(sd, 80, 1000)
HILLS = lambda y=1380, c="#18203a": dunes(y, c, 4, 380, 520)


# 1. the river at night, a pale woman drifts over the water
def _river(ts, t):
    return llorona(430 + ts * 24, 1930, 1.15, t, "float", look=(1, 0))


SCENES["river"] = dict(bg=NIGHT() + moon(950, 520, 120, "#f0ecd8") + HILLS() + treeline(1560, "#10162a", 3, 300, 520, 100),
                       mid=lakewater(1580) + reeds(1620, 4, 7, "#0c1a1c", 900, 1350),
                       fg=reeds(2420, 7, 9, "#08120f", 0, 1350) + fog(1700, 300, "#9fb4d8", .3), glow=glow(950, 520, 700, "#f0ecd8", .15),
                       actor=dict(box=(0, 1250, 1000, 2100), fn=_river))


# 2. close-up: the wailing face
def _face(ts, t):
    return llorona(675, 2400, 2.2, t, "wail", look=(0, 0))


SCENES["face"] = dict(bg=sky("#070a20", "#1c2850") + stars(2, 40, 900) + moon(250, 480, 100, "#dfe6f5"), mid=lakewater(2100, "#0e1c30"), fg="", glow=glow(675, 1500, 900, "#9fe8ff", .14),
                      actor=dict(box=(0, 1150, 1350, 2420), fn=_face))


# 3. she glides along the shore, searching
def _search(ts, t):
    return llorona(160 + ts * 110, 2120, 1.35, t, "walk", look=(1, 0), alpha=.88)


SCENES["search"] = dict(bg=NIGHT(5) + moon(300, 480, 110, "#f0ecd8") + HILLS(1300, "#1a2240"), mid=lakewater(1450) + ground(1900, "#1e2420") + reeds(1920, 9, 8, "#0c1a1c"),
                        fg=pine(1250, 2420, 1700, "#080e10", 3) + fog(2050, 300, "#9fb4d8", .3), glow=glow(675, 1900, 800, "#bfe8ff", .1),
                        actor=dict(box=(0, 1350, 1350, 2200), fn=_search))


# 4. a man walks home along the bank
def _walker(ts, t):
    return human(300 + ts * 55, 2250, 1.6, t, "walk", look=(1, 0), hold="lantern", **MAN)


SCENES["walker"] = dict(bg=NIGHT(11) + moon(1000, 450, 110, "#f0ecd8") + HILLS(1400) + treeline(1700, "#0e1a1c", 5, 300, 560, 100), mid=lakewater(1550, "#12243a") + ground(1850, "#26261e") + road(1850, "#6a5a47", 675, 30, 600),
                        fg=pine(1330, 2420, 1700, "#0a1214", 5), glow=glow(675, 2000, 700, "#f3c555", .12), actor=dict(box=(100, 1500, 1350, 2400), fn=_walker))


# 5. the wailing right behind him
def _behind(ts, t):
    k = min(1.0, ts / 3.0)
    o = llorona(980 - k * 120, 2180, 0.9 + k * .9, t, "reach", look=(-1, 0))
    o += human(380, 2330, 1.7, t, "scared", look=(1, 0), hold="lantern", **MAN)
    return o


SCENES["behind"] = dict(bg=NIGHT(8) + moon(300, 430, 120, "#f0ecd8") + HILLS(1450, "#1a2240") + treeline(1750, "#0e1a1c", 6, 300, 560, 100), mid=lakewater(1650, "#12243a") + ground(1950, "#26261e"),
                        fg=fog(2000, 400, "#9fb4d8", .3), glow=glow(980, 1900, 800, "#bfe8ff", .14), actor=dict(box=(0, 1200, 1350, 2400), fn=_behind))


# 6. he runs
def _run(ts, t):
    o = llorona(120 + ts * 20, 2050, .9, t, "reach", look=(1, 0), alpha=.6)
    o += human(300 + ts * 60, 2230, 1.6, t, "run", look=(1, 0), expr="scared", **MAN)
    return o


SCENES["run"] = dict(bg=sky("#0a1030", "#4a4a78") + stars(4, 60, 1000) + HILLS(1500, "#1c2446") + treeline(1800, "#0e1a1c", 8, 300, 560, 100), mid=ground(1900, "#26261e") + road(1900, "#6a5a47", 675, 30, 600),
                     fg=pine(1330, 2420, 1700, "#0a1214", 5) + fog(2000, 400, "#9fb4d8", .3), glow="", actor=dict(box=(0, 1300, 1350, 2400), fn=_run))


# 7. final shot: she reaches toward you
def _end(ts, t):
    return llorona(675, 2420, 2.35, t, "reach", look=(0, 0), alpha=.95)


SCENES["end"] = dict(bg=sky("#05071a", "#16204a") + stars(6, 40, 900) + moon(1050, 440, 110, "#dfe6f5"), mid=lakewater(2150, "#0c1a2c"), fg="", glow=glow(675, 1500, 900, "#9fe8ff", .18),
                     actor=dict(box=(0, 1100, 1350, 2420), fn=_end))
