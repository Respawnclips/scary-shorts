"""Scenes for 072-deacon-myrka. Animated: the deacon and grey horse (new deacon_ride() rig, hat blows off), Gudrun and the living deacon (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
DEA = dict(coat="#242a3a", pants="#1a1d28", hair="#7a5a34", skin="#e2c29a", hat=True)
GUD = dict(coat="#3a6a5a", pants="#e2c29a", skirt="#3a6a5a", hair="#c98a3a", longhair=True)


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def turf_house(x, y, s=1.0, door_open=False):
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    g += '<path d="M-300,0 V-260 L0,-480 L300,-260 V0Z" fill="#5a4030"/><path d="M-360,-230 L0,-520 L360,-230 L320,-200 L0,-450 L-320,-200Z" fill="#4a6a44"/>'
    g += '<path d="M-370,-236 L0,-535 L370,-236 Q200,-380 0,-500 Q-200,-380 -370,-236Z" fill="#e4ecf4"/>'
    g += f'<rect x="-80" y="-230" width="160" height="230" fill="{"#ffd98a" if door_open else "#3a281c"}"/>'
    g += '<rect x="-230" y="-190" width="90" height="90" fill="#ffd98a"/><path d="M-185,-190 v90 M-230,-145 h90" fill="none"/>'
    return g + '</g>'


def peaks(seed, y=1450):
    return (f'<g {OUT} fill="#33415c"><path d="M-60,{y} L300,{y - 560} L520,{y - 260} L860,{y - 640} L1400,{y}Z"/></g>'
            f'<g fill="#dbe4f0" stroke="none"><path d="M300,{y - 555} L222,{y - 435} L300,{y - 465} L378,{y - 435}Z M860,{y - 634} L770,{y - 495} L860,{y - 530} L955,{y - 510}Z"/></g>')


SNOWY = lambda y, seed: snow(y, "#c8d4e6")

# 1. the living deacon promises to fetch her for Christmas
SCENES["promise"] = dict(
    bg=sky("#101a34", "#5a6a90") + stars(7201, 40, 700) + peaks(7202) + turf_house(330, 1800, 1.1, True),
    mid=snow(1800, "#c8d4e6"), fg='', glow=glow(330, 1650, 320, "#ffd98a", .3),
    actor=dict(box=(0, 1300, 1350, 2400),
               fn=lambda ts, t: human(430, 2240, 1.7, t, "stand", look=(1, 0), expr="grin", **GUD)
               + human(900, 2240, 1.8, t, "wave", flip=True, look=(1, 0), **DEA) + snow_particles(t, 50, 7203, 200, -60)),
)


# 2. on the way home the ice breaks over the river
def _river(ts, t):
    u = ease((ts - 1.4) / 2.0)
    ice = lambda dx, rot: f'<path transform="translate({dx},{u * 90:.0f}) rotate({rot * u:.1f},675,1900)" d="M{480},1890 L{660},1860 L{690},1930 L{500},1950Z" fill="#dce8f4" {OUT}/>'
    horse = f'<g transform="rotate({u * 16:.1f},700,1900)">' + deacon_ride(480 + min(ts, 1.4) * 150, 1900 + u * 520, .95, t, "walk" if ts < 1.4 else "ride") + '</g>'
    water = ('<g>' + waves(2020, "#16324c", 7212, 4, 26 + 20 * u) + '</g>')
    return horse + ice(-40, -30) + ice(260, 34) + water + snow_particles(t, 60, 7213, 300, -200)


SCENES["river"] = dict(
    bg=sky("#0a1224", "#34466a") + clouds(7211) + peaks(7214),
    mid=snow(1560, "#aab8d0") + f'<path d="M-20,1780 H1370 V2420 H-20Z" fill="#16324c" {OUT}/><path d="M-20,1840 L480,1870 L440,1960 L-20,1990Z M1370,1840 L900,1880 L960,1960 L1370,2000Z" fill="#cddcee" {OUT}/>',
    fg='', glow='', actor=dict(box=(0, 900, 1350, 2400), fn=_river),
)


# 3. Christmas Eve: a knock; he waits outside with the grey horse
def _door(ts, t):
    g = human(250, 2200, 1.55, t, "stand" if ts < 2.6 else "reach", look=(1, 0), **GUD)
    return g + deacon_ride(900, 2250, .9, t, "stand", flip=True) + snow_particles(t, 50, 7223, 160, -40)


SCENES["door"] = dict(
    bg=sky("#070c1c", "#2a3a60") + stars(7221, 60, 900) + moon(1060, 380, 120) + peaks(7222) + turf_house(220, 1850, 1.25, True),
    mid=snow(1850, "#b4c2da"), fg='', glow=glow(220, 1680, 380, "#ffd98a", .4),
    actor=dict(box=(0, 1200, 1350, 2400), fn=_door),
)

# 4. the silent ride under a cold moon
SCENES["ride"] = dict(
    bg=sky("#050a1a", "#2c4270") + stars(7231, 90, 1000) + moon(380, 520, 210) + peaks(7232, 1700),
    mid=snow(1860, "#aebdd8") + hoofprints(60, 2200, 600, 2120, 7),
    fg=fog(2150, 250, "#c8d8f0", .3), glow='',
    actor=dict(box=(0, 1100, 1350, 2400), fn=lambda ts, t: deacon_ride(650 + sn(t * .7) * 40, 2120, 1.05, t, "ride", passenger=True) + snow_particles(t, 70, 7233, 200, -500)),
)

# 5. close: the wind lifts his hat and shows bare bone
SCENES["skull"] = dict(
    bg=sky("#050814", "#223258") + stars(7241, 60, 1200) + moon(1050, 420, 190) + clouds(7242, "#101830", 5, 700),
    mid='', fg='', glow=glow(650, 900, 450, "#9fd0ff", .2),
    actor=dict(box=(0, 150, 1350, 2400),
               fn=lambda ts, t: deacon_ride(560, 2420 + sn(t * 8) * 8, 2.3, t, "ride", passenger=True, hat_off=ease((ts - .6) / 1.2)) + snow_particles(t, 80, 7243, 200, -800)),
)


# 6. at the churchyard: an open grave; she clings to the gate
def gate(x, y):
    s = f'<g {OUT} fill="#20242e">'
    for k in range(6):
        s += f'<path d="M{x + k * 60},{y} v-420 l10,-30 l10,30 v420Z"/>'
    return s + f'<rect x="{x - 10}" y="{y - 330}" width="340" height="22"/><rect x="{x - 10}" y="{y - 100}" width="340" height="22"/></g>'


SCENES["grave"] = dict(
    bg=sky("#060a18", "#2a3858") + moon(250, 420, 130) + church(980, 1650, 1.1) + bare_tree(150, 1700, 700),
    mid=snow(1700, "#a8b6d0") + gravestone(620, 1850) + gravestone(1180, 1900, .9)
    + f'<path d="M640,2150 L1000,2130 L1080,2300 L690,2330Z" fill="#0b0a0e" {OUT}/><path d="M1060,2300 q90,-130 220,10Z" fill="#4a3a30" {OUT}/>' + gravestone(860, 2130, 1.2),
    fg=gate(60, 2260), glow='',
    actor=dict(box=(0, 1300, 1350, 2400),
               fn=lambda ts, t: human(430, 2240, 1.6, t, "scared", flip=True, look=(-1, 0), **GUD) + deacon_ride(1010 + ease(ts / 3) * 60, 2000, .62, t, "stand")),
)


# 7. dawn: the rider is gone, only she and his hat remain
def _dawn(ts, t):
    hat = (f'<g transform="translate(900,2180) rotate({-12 + sn(t * 2) * 4:.1f})" {OUT} fill="#14171f"><ellipse rx="110" ry="24"/><path d="M-60,-4 Q-56,-96 0,-100 Q56,-96 60,-4Z"/></g>')
    ghost = f'<g opacity="{max(0, .6 - ts * .22):.2f}">' + deacon_ride(950 + ts * 90, 1760, .5, t, "walk") + '</g>'
    return ghost + human(420, 2240, 1.7, t, "stand", look=(1, 0), expr="sad", **GUD) + hat


SCENES["dawn"] = dict(
    bg=sky("#3a4a78", "#f0b088") + glow(900, 1450, 600, "#ffd9a0", .7) + peaks(7261) + church(230, 1700, .8),
    mid=snow(1720, "#e4dce8") + gravestone(1180, 1880) + gravestone(130, 1950, .9), fg=gate(1040, 2420), glow='',
    actor=dict(box=(0, 1100, 1350, 2400), fn=_dawn),
)
