"""Scenes for 060-beale-ciphers-nl (Lynchburg, Virginia, 1820). Animated: stranger, innkeeper, treasure hunter (human rig), digger rig."""
import math
from toon import *

SCENES = {}
sn = math.sin
STRANGER = dict(coat="#3a3a4a", pants="#1e1e26", hair="#14141a", skin="#d8b08a", hat=True)
KEEPER = dict(coat="#8a6a4a", pants="#3a2e26", hair="#6a5a4a", skin="#e2c29a")
HUNTER = dict(coat="#4a5a3a", pants="#2a2a30", hair="#2a1a12", skin="#c8946a")


def dusk(seed):
    return sky("#1a2040", "#d88a5a") + stars(seed, 20, 500) + glow(300, 1500, 800, "#ffb070", .35)


def room(wall="#4a3626", floor_y=1900, floor="#2e2018"):
    planks = "".join(f'<path d="M{x},0 V{floor_y}" stroke="#0d0f15" stroke-width="4" opacity=".35"/>' for x in range(0, 1350, 150))
    return (f'<rect width="1350" height="2400" fill="{wall}"/>{planks}<rect y="{floor_y}" width="1350" height="520" fill="{floor}" {OUT}/>')


def desk(x, y, w=900, h=240):
    return (f'<g {OUT}><rect x="{x - w // 2}" y="{y}" width="{w}" height="46" fill="#7a5a3a"/><rect x="{x - w // 2 + 40}" y="{y + 46}" width="46" height="{h}" fill="#5a4028"/>'
            f'<rect x="{x + w // 2 - 86}" y="{y + 46}" width="46" height="{h}" fill="#5a4028"/></g>')


def candle(x, y, t, s=1.0):
    fl = sn(t * 11) * 4
    return (glow(x, y - 90 * s, 380 * s, "#ffb860", .45)
            + f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-18" y="-80" width="36" height="80" fill="#efe6c8"/>'
              f'<path d="M0,-84 Q-22,-120 0,-160 Q22,-120 0,-84Z" fill="#f3b640" transform="translate({fl:.1f},0)" stroke-width="4"/></g>')


def floating_numbers(t, seed=7):
    import random
    r = random.Random(seed); o = ''
    for k in range(26):
        x = r.randint(60, 1290); y0 = r.randint(300, 1700); sp = r.uniform(.04, .1)
        y = y0 - ((t * sp * 400 + k * 90) % 500)
        o += f'<text x="{x + sn(t + k) * 14:.0f}" y="{y:.0f}" font-size="{r.randint(36, 70)}" fill="#f3d27a" opacity="{r.uniform(.35, .85):.2f}" stroke="none" font-family="DejaVu Sans Mono">{r.choice([73, 95, 26, 811, 14, 8, 218, 5, 37, 114, 301, 12])}</text>'
    return o


# 1. a stranger rides into Lynchburg and walks into the inn while the innkeeper greets him
SCENES["inn"] = dict(
    bg=dusk(6001) + treeline(1850, "#242a3a", 6002, 300, 520),
    mid=ground(1950, "#6a5438", 6003) + farmhouse(560, 2000, 1.45, "#f3c555", "#8a5a44", "#3a2430", False) + road(1980, "#7a6648", 675, 120, 560),
    fg=fence(2300, "#3a2f26"),
    glow='',
    actor=dict(box=(0, 1300, 1350, 2400), fn=lambda ts, t: (
        human(1250 - min(ts, 4) * 130, 2340, 1.2, t, "walk" if ts < 4 else "stand", flip=True, look=(-1, 0), **STRANGER)
        + human(560, 2020, .9, t, "reach", expr="calm", look=(1, 0), **KEEPER))),
)

# 2. he rides away and never comes back; the innkeeper waits on the empty road
SCENES["road"] = dict(
    bg=dusk(6011) + treeline(1700, "#242a3a", 6012, 260, 460) + glow(675, 1650, 600, "#ffd090", .3),
    mid=ground(1750, "#6a5438", 6013) + road(1700, "#7a6648", 675, 60, 620),
    fg='',
    glow='',
    actor=dict(box=(0, 1500, 1350, 2400), fn=lambda ts, t: (
        human(675 + sn(ts * .9) * 6, 1900 - min(ts, 6) * 8, max(.22, .52 - ts * .06), t, "walk", back=True, **STRANGER)
        + human(380, 2350, 1.25, t, "back", back=True, look=(1, 0), **KEEPER))),
)

# 3. years later the innkeeper opens the box and finds pages of numbers (interior)
SCENES["pages"] = dict(
    bg=room("#3a2a20"),
    mid=window(900, 500, 300, 360, "#1a2444") + desk(675, 1750, 1000) + cipher_page(480, 1650, .62, -8, 1) + cipher_page(690, 1640, .62, 4, 2) + cipher_page(900, 1650, .62, 10, 3) + iron_box(675, 1760, 1.0, 1.0),
    fg='',
    glow=glow(675, 1500, 900, "#ffb860", .25),
    actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: (
        human(300, 2350, 1.35, t, "reach" if ts < 3 else "scared", expr="shocked", look=(1, .5), **KEEPER) + candle(1130, 1750, t, 1.2))),
)

# 4. the legend: gold and silver buried in a Virginia hillside (digger rig)
SCENES["hill"] = dict(
    bg=sky("#101830", "#6a5a78") + stars(6031, 40, 800) + moon(1050, 500, 90) + treeline(1750, "#1b2434", 6032, 300, 520),
    mid=hill_night(1900, "#2a3a2a", 6033, 220) + ground(2060, "#3a3a28", 6034),
    fg=fog(1950, 250, "#98a8c0", .22),
    glow=glow(560, 2200, 700, "#ffd04a", .35),
    actor=dict(box=(0, 1300, 1350, 2400), fn=lambda ts, t: digger(560, 2260, 1.2, t, "dig", False, **dict(coat="#4a5a3a", hat=True))),
)

# 5. one page cracked with the Declaration of Independence as the key
SCENES["desk"] = dict(
    bg=room("#33261c"),
    mid=window(220, 420, 280, 340, "#1a2444") + desk(675, 1800, 1000) + cipher_page(560, 1700, .6, -6, 11),
    fg='',
    glow=glow(675, 1500, 900, "#ffb860", .25),
    actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: (
        human(980, 2380, 1.3, t, "cheer" if ts < 2.4 else "point", flip=True, expr="grin", look=(-1, .3), **HUNTER)
        + candle(1130, 1800, t, 1.1))),
)

# 6. the other two pages are still unsolved: a wall of ciphers and a puzzled hunter
SCENES["unsolved"] = dict(
    bg=room("#2b2420") + cipher_page(250, 700, 1.1, -4, 21) + cipher_page(680, 640, 1.1, 3, 22) + cipher_page(1100, 720, 1.1, -2, 23),
    mid=desk(675, 1900, 1100),
    fg='',
    glow=glow(675, 1300, 900, "#ffb860", .18),
    actor=dict(box=(0, 1000, 1350, 2400), fn=lambda ts, t: (
        human(675, 2380, 1.3, t, "stand", expr="sad", look=(sn(t * 1.1), -.5 + sn(t * .7) * .3), **HUNTER)
        + candle(1100, 1900, t, 1.1))),
)

# 7. would you crack the code? numbers floating over the hills
SCENES["end"] = dict(
    bg=sky("#080c22", "#2a3a60") + stars(6061, 60, 900) + moon(300, 520, 100),
    mid=hill_night(1900, "#1a2a2a", 6062, 240) + ground(2100, "#24301f", 6063),
    fg='',
    glow='',
    actor=dict(box=(0, 200, 1350, 2400), fn=lambda ts, t: (
        floating_numbers(t) + human(675, 2330, 1.25, t, "reach", back=True, look=(0, -1), **HUNTER))),
)
