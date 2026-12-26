"""Scenes for 142-dokkaebi-wrestler (Korean folklore). Animated: the dokkaebi (new rig: strolls, swings its magic club, wrestles, laughs) and a traveler (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
TRAV = dict(coat="#e4e0d0", pants="#d8d4c4", hat=True)
NIGHT = lambda: sky("#080a24", "#2c2c58") + stars(9, 80, 1000)
BLUE = "#7fe8ff"


def mount(y=1500, col="#1c2440", seed=2):
    return dunes(y, col, seed, 420, 560)


def orbs(t, n=4, seed=1, ymin=1500, ymax=2100):
    import random
    r = random.Random(seed)
    return "".join(orb(r.randint(80, 1270), r.randint(ymin, ymax), 1.0 + r.random() * .5, t + i, "float", BLUE, i) for i in range(n))


# 1. a traveler walks the mountain road at night
def _road(ts, t):
    return human(500 + ts * 30, 2330, 1.6, t, "walk", look=(1, 0), hold="lantern", **TRAV)


SCENES["road"] = dict(bg=NIGHT() + moon(1000, 480, 120, "#f0ecd8") + mount(1350) + pineline(1750, "#0e1a1c", 3, 300, 600, 100), mid=ground(1800, "#26261e") + road(1800, "#6a5a47", 675, 30, 600), fg=pine(1330, 2420, 1700, "#0a1214", 5),
                      glow=glow(1000, 480, 600, "#f0ecd8", .14), actor=dict(box=(100, 1500, 1350, 2400), fn=_road))


# 2. a dokkaebi steps out of the mist
def _mist(ts, t):
    return dokkaebi(950 - ts * 90, 2250, 1.8, t, "walk", flip=True, look=(-1, 0))


SCENES["mist"] = dict(bg=NIGHT() + moon(260, 500, 110, "#f0ecd8") + mount(1400) + pineline(1800, "#0e1a1c", 4, 300, 600, 100), mid=ground(1850, "#26261e") + road(1850, "#6a5a47", 675, 30, 600),
                      fg=fog(1900, 400, "#9fb4d8", .35), glow=glow(675, 1900, 700, BLUE, .12) , actor=dict(box=(0, 1300, 1350, 2400), fn=_mist))


# 3. close-up of the glowing magic club
def _club(ts, t):
    return dokkaebi(675, 2350, 2.1, t, "club", look=(0, 0)) + "".join(sparkle(380 + (i * 173) % 700, 1500 + (i * 97) % 700, 34, t, i * 1.1, "#ffe27a") for i in range(8))


SCENES["club"] = dict(bg=sky("#15122a", "#3a2c58") + stars(3, 40, 900) + mount(1700, "#241c3c"), mid=ground(2050, "#241c2a") + orbs(0, 0), fg="", glow=glow(675, 1700, 900, BLUE, .2),
                      actor=dict(box=(0, 1200, 1350, 2400), fn=_club))


# 4. the traveler meets the stranger
def _meet(ts, t):
    return human(330, 2330, 1.6, t, "stand", look=(1, 0), expr="calm" if ts < 2 else "scared", hold="lantern", **TRAV) + dokkaebi(1010, 2330, 1.6, t, "stand", flip=True, look=(-1, 0))


SCENES["meet"] = dict(bg=NIGHT() + moon(700, 450, 120, "#f0ecd8") + mount(1400) + pineline(1800, "#0e1a1c", 6, 300, 600, 100), mid=ground(1850, "#26261e") + road(1850, "#6a5a47", 675, 30, 600), fg="",
                     glow=glow(675, 2000, 800, BLUE, .1), actor=dict(box=(0, 1500, 1350, 2400), fn=_meet))


# 5. wrestling all night
def _wrestle(ts, t):
    sh = sn(t * 5) * 22
    o = human(430 + sh, 2330, 1.7, t, "reach", look=(1, 0), expr="scared" if ts > 2 else "grin", **TRAV)
    o += dokkaebi(920 + sh * 1.2, 2330, 1.7, t, "wrestle", flip=True, look=(-1, 0))
    return o


SCENES["wrestle"] = dict(bg=NIGHT() + moon(1050, 420, 110, "#f0ecd8") + mount(1500) , mid=ground(1900, "#26261e") + bare_tree(1130, 1950, 900, "#1a1626", 3, 40) + bare_tree(150, 1950, 700, "#1a1626", 5, 30) + orbs(0, 0), fg=fog(2000, 400, "#9fb4d8", .3),
                         glow=glow(675, 2000, 800, BLUE, .12), actor=dict(box=(150, 1400, 1250, 2400), fn=_wrestle))


# 6. sunrise: an old broom hangs from the tree
def _dawn(ts, t):
    return human(330, 2330, 1.7, t, "stand", look=(1, 0), expr="shocked", **TRAV)


SCENES["dawn"] = dict(bg=sky("#6a5a8a", "#f6b878") + mount(1650, "#6a5a6a") + glow(900, 1650, 700, "#ffe6a0", .6) , mid=ground(1950, "#4a4a30") + f'<path d="M820,2420 L860,900 L1040,900 L1080,2420Z" fill="#4a3a2c" {OUT}/>'
                      + '<g fill="none" stroke="#4a3a2c" stroke-width="30" stroke-linecap="round"><path d="M950,900 L720,720 M950,950 L1200,760"/></g>'
                      + f'<path d="M850,1440 Q950,1500 1050,1440 L1050,1480 Q950,1540 850,1480Z" fill="#8a4a24" {OUT}/>' + broom(950, 1880, 1.15, 4), fg="", glow="",
                      actor=dict(box=(0, 1300, 700, 2400), fn=_dawn))


# 7. final shot: the goblin's laughter in the dark
def _end(ts, t):
    return dokkaebi(820, 2350, 2.0, t, "laugh", look=(-1, 0), alpha=.95)


SCENES["end"] = dict(bg=NIGHT() + moon(250, 430, 130, "#f0ecd8") + mount(1500, "#1a2040") + pineline(1900, "#0e1a1c", 8, 300, 600, 100), mid=ground(2000, "#1e1e1c"), fg=orbs(0, 0) , glow=glow(820, 1900, 800, BLUE, .16),
                     actor=dict(box=(100, 1300, 1350, 2400), fn=_end))
