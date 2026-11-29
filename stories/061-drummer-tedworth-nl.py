"""Scenes for 061-drummer-tedworth-nl (Wiltshire, England, 1662). Animated: the phantom drummer (phantom_drummer rig), magistrate / villagers / writer (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
SQUIRE = dict(coat="#3a4a6a", pants="#2a2a34", hair="#5a4a3a", skin="#e2c29a", longhair=True)
VILLAGER = dict(coat="#6a5a3a", pants="#3a3430", hair="#2a2018", skin="#d8b08a")
WRITER = dict(coat="#2a2a3a", pants="#1e1e26", hair="#8a8a90", skin="#e2c29a", longhair=True)


def cottage(x, y, s=1.0, lit="#f3c555", wall="#8a7a66", roof="#6a5a3a"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-220" y="-240" width="440" height="240" fill="{wall}"/>'
            f'<path d="M-270,-230 Q-150,-250 0,-400 Q150,-250 270,-230Z" fill="{roof}"/>'
            f'<path d="M-170,-230 H170 M-120,-250 q10,40 0,70 M0,-300 q10,40 0,70 M120,-250 q10,40 0,70" stroke-width="3" fill="none" opacity=".4"/>'
            f'<rect x="-160" y="-170" width="80" height="80" fill="{lit}"/><path d="M-120,-170 V-90 M-160,-130 H-80" stroke-width="4"/>'
            f'<rect x="60" y="-150" width="80" height="150" fill="#3a2a22"/><rect x="150" y="-420" width="50" height="110" fill="#5a4a46"/></g>')


def manor(x, y, s=1.0, lit="#f3c555", shake=0.0, t=0.0):
    sh = sn(t * 36) * shake
    g = (f'<g transform="translate({x + sh:.1f},{y}) scale({s})" {OUT}><rect x="-400" y="-380" width="800" height="380" fill="#7a6a5a"/>'
         f'<path d="M-450,-370 L-300,-560 L300,-560 L450,-370Z" fill="#3a2c34"/><path d="M-300,-560 L-210,-640 L210,-640 L300,-560Z" fill="#2c2230"/>'
         f'<rect x="-50" y="-210" width="100" height="210" fill="#3a2a22"/>')
    for wx in (-330, -220, 120, 230):
        g += f'<rect x="{wx}" y="-310" width="70" height="90" fill="{lit}"/><path d="M{wx + 35},-310 v90 M{wx},-265 h70" stroke-width="4"/>'
        g += f'<rect x="{wx}" y="-140" width="70" height="90" fill="{lit}"/><path d="M{wx + 35},-140 v90 M{wx},-95 h70" stroke-width="4"/>'
    return g + '</g>'


def drum_prop(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-70" y="-84" width="140" height="84" rx="8" fill="#c8a050"/>'
            f'<path d="M-70,-68 L-40,-14 L-10,-68 L20,-14 L50,-68 L70,-44" fill="none" stroke="#a82a2a" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-84" rx="70" ry="20" fill="#efe8d0"/></g>')


def candle(x, y, t, s=1.0):
    fl = sn(t * 11) * 4
    return (glow(x, y - 90 * s, 380 * s, "#ffb860", .45)
            + f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-18" y="-80" width="36" height="80" fill="#efe6c8"/>'
              f'<path d="M0,-84 Q-22,-120 0,-160 Q22,-120 0,-84Z" fill="#f3b640" transform="translate({fl:.1f},0)" stroke-width="4"/></g>')


def nightsky(seed, a="#0a1020", b="#2a3650"):
    return sky(a, b) + stars(seed, 50, 900)


# 1. Tedworth village at night, a drum is heard (small ghost drummer glides on the road)
SCENES["village"] = dict(
    bg=nightsky(6101) + moon(1000, 520, 100),
    mid=hill_night(1800, "#1a2a2a", 6102, 200) + cottage(260, 1980, 1.1) + cottage(1060, 1960, 1.0, "#f3c555", "#7a6a56", "#5a4a30") + ground(2000, "#2a2e24", 6103) + road(1950, "#5a4e3a", 675, 70, 420),
    fg=fog(1900, 350, "#8aa0b8", .3),
    glow='',
    actor=dict(box=(200, 1300, 1150, 2400), fn=lambda ts, t: phantom_drummer(675, 2250 - ts * 6, .8, t, "march", False, (1, 0), alpha=.6 + .1 * sn(t * 2))),
)

# 2. the magistrate takes the drum from the wandering drummer
SCENES["magistrate"] = dict(
    bg=sky("#2a3050", "#c8905a") + glow(1000, 1500, 700, "#ffb070", .3) + treeline(1700, "#2a3040", 6112, 260, 460),
    mid=ground(1850, "#5a4a34", 6113) + road(1800, "#6a5a42", 675, 80, 560) + cottage(1100, 1900, .9),
    fg='',
    glow='',
    actor=dict(box=(0, 1300, 1350, 2400), fn=lambda ts, t: (
        human(430, 2340, 1.3, t, "reach", expr="grin", look=(1, 0), **SQUIRE)
        + human(920, 2330, 1.2, t, "scared", flip=True, expr="shocked", look=(-1, 0), **VILLAGER)
        + (drum_prop(610, 2150, .85) if ts < 2.5 else drum_prop(560 - min(ts - 2.5, 1) * 60, 2020 + 0, .85)))),
)

# 3. the manor shakes with drumming from nowhere (lightning)
SCENES["house"] = dict(
    bg=nightsky(6121, "#06091a", "#242c48") + clouds(6122, "#0a0e1e", 7, 800, .85),
    mid=hill_night(1900, "#161e22", 6123, 180) + ground(2050, "#20261e", 6124),
    fg=fog(1950, 300, "#8090a8", .3),
    glow=glow(675, 1600, 700, "#ffd890", .18),
    actor=dict(box=(0, 700, 1350, 2400), fn=lambda ts, t: (
        manor(675, 2060, 1.5, "#f3c555", 5 + 2 * sn(t * 3), t)
        + phantom_drummer(675, 2300, .5, t, "drum", False, (0, 0), alpha=.45))),
)

# 4. bedroom: beds rattle, doors bang, the ghost drummer in the corner (interior)
SCENES["bedroom"] = dict(
    bg='<rect width="1350" height="2400" fill="#2a2030"/>' + "".join(f'<path d="M{x},0 V1900" stroke="#0d0f15" stroke-width="4" opacity=".3"/>' for x in range(0, 1350, 150)) + '<rect y="1900" width="1350" height="520" fill="#241a1e" stroke="#0d0f15" stroke-width="6"/>',
    mid=window(900, 420, 300, 380, "#2a3a6a") + bed(430, 2100, 1.2),
    fg='',
    glow=glow(1000, 1700, 800, "#8affd8", .12),
    actor=dict(box=(0, 800, 1350, 2400), fn=lambda ts, t: (
        phantom_drummer(1010, 2300, 1.0, t, "drum", True, (-1, 0))
        + human(450 + sn(t * 30) * 4, 2280, 1.0, t, "scared", expr="shocked", look=(1, 0), **VILLAGER))),
)

# 5. visitors flee into the night
SCENES["flee"] = dict(
    bg=nightsky(6141, "#080c1c", "#2a3450") + moon(1100, 500, 90) + treeline(1800, "#1a2434", 6142, 260, 460),
    mid=ground(1900, "#2a2e24", 6143) + road(1850, "#4a4234", 675, 70, 560) + cottage(220, 1960, .95),
    fg=fog(1900, 300, "#8aa0b8", .25),
    glow=glow(220, 1800, 500, "#ffb860", .2),
    actor=dict(box=(0, 1000, 1350, 2400), fn=lambda ts, t: (
        phantom_drummer(280, 2150, .9, t, "drum", False, (1, 0), alpha=.55)
        + human(520 + ts * 170, 2330, 1.15, t, "run", expr="scared", look=(1, 0), **VILLAGER)
        + human(300 + ts * 190, 2290, 1.05, t, "run", expr="shocked", look=(-1, 0), coat="#7a3a3a", pants="#2a2a34", hair="#14141a", skin="#d8b08a"))),
)

# 6. Joseph Glanvill writes it all down by candlelight (interior)
SCENES["writer"] = dict(
    bg='<rect width="1350" height="2400" fill="#33261c"/>' + "".join(f'<path d="M{x},0 V1900" stroke="#0d0f15" stroke-width="4" opacity=".3"/>' for x in range(0, 1350, 150)) + '<rect y="1900" width="1350" height="520" fill="#2a1e16" stroke="#0d0f15" stroke-width="6"/>',
    mid=window(200, 420, 280, 340, "#1a2444") + f'<g {OUT}><rect x="200" y="1800" width="950" height="46" fill="#7a5a3a"/><rect x="240" y="1846" width="46" height="250" fill="#5a4028"/><rect x="1064" y="1846" width="46" height="250" fill="#5a4028"/><rect x="520" y="1770" width="260" height="34" fill="#e4d8b4"/></g>',
    fg='',
    glow=glow(900, 1500, 800, "#ffb860", .25),
    actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: (
        human(560, 2380, 1.3, t, "reach", expr="calm", look=(.4, 1), **WRITER) + candle(990, 1800, t, 1.2))),
)

# 7. the ghost drum fades: giant ghost face in the dark
SCENES["end"] = dict(
    bg=nightsky(6161, "#04060e", "#1a2238"),
    mid=pineline(2100, "#0c141a", 6162, 500, 900),
    fg=fog(1900, 400, "#8aa0b8", .3),
    glow=glow(675, 1300, 700, "#8affd8", .15),
    actor=dict(box=(0, 500, 1350, 2400), fn=lambda ts, t: phantom_drummer(675, 1800, 1.7, t, "drum", False, (0, 0), alpha=.75 - min(ts, 5) * .05)),
)
