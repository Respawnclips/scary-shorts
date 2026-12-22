"""Scenes for 128-dullahan (Ireland). Animated: the Dullahan (horseman rig carrying a grinning head), a villager (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def cottage(x, y, s=1.0, wall="#7a7468", roof="#6a5a3a", lit="#f3c555", door=True):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
            f'<rect x="-230" y="-230" width="460" height="230" fill="{wall}"/><path d="M-270,-220 L-190,-330 L190,-330 L270,-220Z" fill="{roof}"/>'
            f'<rect x="-180" y="-170" width="100" height="90" fill="{lit}"/><path d="M-130,-170 v90 M-180,-125 h100" fill="none"/>'
            f'<rect x="60" y="-170" width="110" height="170" fill="#3a2418"/><rect x="190" y="-380" width="44" height="90" fill="#59544a"/></g>')


def stonewall(y, col="#4a4a50", step=120):
    o = ""
    for i, x in enumerate(range(-40, 1400, step)):
        o += f'<rect x="{x}" y="{y - 90 - (i % 2) * 20}" width="{step - 8}" height="{110 + (i % 2) * 20}" rx="14" fill="{col}" {OUT}/>'
    return o


def gate(x, y, openk=0.0):
    a = -80 * openk
    return (f'<g transform="translate({x},{y})" {OUT}><rect x="-30" y="-300" width="30" height="300" fill="#3a3028"/><rect x="330" y="-300" width="30" height="300" fill="#3a3028"/>'
            f'<g transform="translate(0,-40) rotate({a:.1f})"><path d="M0,0 H330 M0,-80 H330 M0,-160 H330 M0,-240 H330 M0,-250 V0 M110,-250 V0 M220,-250 V0 M330,-250 V0" fill="none" stroke="#4a3a2e" stroke-width="16"/></g></g>')


MOON = lambda: sky("#070a1c", "#27304e") + stars(8, 80, 1100) + moon(1060, 380, 110) + clouds(4, "#0c1022", 4, 700, .8)
HILLS = lambda y=1560: treeline(y, "#0f1a18", 3, 160, 320, 130) + ground(y + 120, "#17261f")

# 1. a headless rider gallops down a lonely Irish road
SCENES["road"] = dict(
    bg=MOON() + HILLS(1500), mid=road(1600, "#4a4238", 675, 40, 700) + stonewall(1620),
    fg=grass(2360, "#0c1812", 32, 16), glow="",
    actor=dict(box=(0, 1020, 1350, 2060), fn=lambda ts, t: horseman(1500 - 560 * ts, 1960, 1.0, t, "gallop", held="head")),
    focus=[.5, .62])

# 2. close-up: he carries his own grinning head
SCENES["head"] = dict(
    bg=sky("#0a0c1e", "#3a3a5a") + stars(9, 40, 800) + moon(250, 420, 90),
    mid=treeline(1700, "#0d1614", 5, 200, 420, 120) + ground(1800, "#17261f"),
    fg=fog(1700, 500, "#aab8c8", .35), glow=glow(675, 1100, 700, "#9fe8a8", .22),
    actor=dict(box=(100, 700, 1250, 1900), fn=lambda ts, t: horseman(760 + 20 * sn(ts), 1840, 1.35, t, "stand", flip=True, held="head")),
    focus=[.5, .52], fog=False)

# 3. black horse and a whip made of a spine
SCENES["whip"] = dict(
    bg=MOON() + HILLS(1520), mid=road(1580, "#4a4238", 675, 40, 700),
    fg=grass(2360, "#0c1812", 32, 16), glow="",
    actor=dict(box=(0, 1000, 1350, 2100), fn=lambda ts, t: horseman(-250 + 520 * ts, 1980, 1.0, t, "gallop", flip=True, held="head")),
    focus=[.5, .6])


# 4. dogs go quiet, gates swing open
def _dog(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><ellipse cx="0" cy="-70" rx="90" ry="46" fill="#4a3a2e"/>'
            f'<circle cx="86" cy="-100" r="36" fill="#4a3a2e"/><path d="M96,-128 l14,-34 l8,34Z" fill="#33281f"/><rect x="-70" y="-40" width="22" height="42" fill="#33281f"/><rect x="40" y="-40" width="22" height="42" fill="#33281f"/>'
            f'<path d="M-86,-90 q-40,-30 -30,-70" fill="none" stroke-width="16"/></g>')


SCENES["gate"] = dict(
    bg=MOON() + HILLS(1500), mid=cottage(330, 1700, 1.3) + stonewall(1760) + _dog(1050, 2000, 1.3, True),
    fg=gate(640, 2200, 0.0) if False else "",
    glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=lambda ts, t: gate(500, 2250, ease(ts / 1.8))
                         + human(1050 + 0 * ts, 2300, 1.4, t, "scared", coat="#6a4a3a", hat=True, expr="scared", look=(-1, 0), flip=True) if False else
                         gate(560, 2250, ease(ts / 1.6)) + _dog(160, 2330, 1.5, False)),
    focus=[.5, .8])


# 5. he halts at the door and calls a name
def _door(ts, t):
    o = horseman(1020, 2000, .95, t, "stand" if ts > .9 else "trot", held="head")
    return o


SCENES["door"] = dict(
    bg=MOON() + HILLS(1500), mid=cottage(330, 1950, 1.7) + stonewall(2010),
    fg=grass(2370, "#0c1812", 32, 16), glow=glow(330, 1750, 500, "#f3c555", .3),
    actor=dict(box=(520, 1150, 1350, 2150), fn=lambda ts, t: horseman(1400 - 380 * ease(ts / 1.1), 2060, .95, t, "trot" if ts < 1.1 else "stand", held="head")),
    focus=[.65, .62])


# 6. a golden pin sends him away
def _gold(ts, t):
    o = human(430, 2250, 1.8, t, "point" if ts > .8 else "stand", coat="#5a4a6a", pants="#2a2a34", hair="#3a2a20", expr="scared", look=(1, 0))
    o += glow(560, 1850, 140, "#ffd84a", .6 + .2 * sn(t * 6)) + f'<path d="M548,1830 l24,0 l-4,70 l-16,0Z" fill="#ffd84a" {OUT}/><circle cx="560" cy="1822" r="14" fill="#ffe98a" {OUT}/>'
    k = ease((ts - .9) / 1.2)
    o += horseman(1000 + 300 * k, 2200, 1.0, t, "rear" if ts < 2.2 else "gallop", flip=True, held="head")
    return o


SCENES["gold"] = dict(
    bg=MOON() + HILLS(1500), mid=cottage(1050, 1900, 1.2, lit="#f3c555") + stonewall(1990),
    fg=grass(2370, "#0c1812", 32, 16), glow="", actor=dict(box=(100, 1200, 1350, 2400), fn=_gold), focus=[.45, .72])


# 7. an empty road, hooves in the dark, a face at the window
def _watch(ts, t):
    return human(620, 2330, 1.9, t, "stand", coat="#6a4a3a", pants="#2a2a34", hair="#2a2018", expr="scared", look=(sn(t * 1.2), 0))


SCENES["end"] = dict(
    bg=sky("#05071a", "#1c2442") + stars(11, 90, 1300) + moon(900, 500, 120),
    mid=treeline(1500, "#0d1614", 6, 180, 380, 120) + ground(1620, "#12201a") + road(1700, "#3a342c", 675, 30, 600),
    fg=grass(2370, "#0a140e", 32, 16), glow="", actor=dict(box=(200, 1250, 1100, 2400), fn=_watch), focus=[.46, .72])
