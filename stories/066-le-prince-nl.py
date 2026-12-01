"""Scenes for 066-le-prince (Louis Le Prince vanishes from a train, France, 1890). Animated: Le Prince (human rig), friend waving, conductor, ghost, filmed walkers."""
import math
from toon import *

SCENES = {}
sn = math.sin
LP = dict(coat="#4a4a5a", pants="#2a2a34", hair="#5a3a22", skin="#e2c29a", hat=True)
FRIEND = dict(coat="#6a4a3a", pants="#3a3430", hair="#2a2018", skin="#d8b08a", hat=False)
GREY = dict(coat="#9a9a9a", pants="#6a6a6a", hair="#4a4a4a", skin="#c8c8c8", hat=True)


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def lamppost(x, y, s=1.0, lit="#ffd98a"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-12" y="-560" width="24" height="560" fill="#2a2c34"/><rect x="-34" y="-30" width="68" height="30" fill="#2a2c34"/>'
            f'<path d="M-40,-560 L40,-560 L28,-640 H-28Z" fill="#2a2c34"/><rect x="-26" y="-630" width="52" height="64" fill="{lit}" stroke="none"/></g>')


def puffs(t, x, y, n=7, seed=1):
    g = ""
    for k in range(n):
        u = ((t * .35 + k / n) % 1)
        g += f'<circle cx="{x + k * 60 - 180 + u * 120:.0f}" cy="{y - u * 420:.0f}" r="{40 + u * 90:.0f}" fill="#c8d0dc" opacity="{.5 * (1 - u):.2f}"/>'
    return g


# 1. Dijon station at night: Le Prince walks along the platform toward the train
SCENES["station"] = dict(
    bg=sky("#080c1a", "#2a3452") + stars(6601, 30, 700)
       + f'<g {OUT}><rect x="100" y="900" width="1150" height="700" fill="#5a4a46"/><path d="M60,900 L675,700 L1290,900Z" fill="#2a2228"/><rect x="520" y="1000" width="310" height="110" rx="8" fill="#e4d8b4"/>'
         '<text x="675" y="1084" font-size="74" font-weight="bold" text-anchor="middle" fill="#2a1c14" stroke="none" font-family="DejaVu Sans">DIJON</text>'
         '<circle cx="675" cy="800" r="46" fill="#e4d8b4"/><path d="M675,800 V770 M675,800 l20,10" stroke-width="5" fill="none"/></g>'
       + "".join(window(160 + k * 230, 1200, 120, 190) for k in range(5) if k != 2),
    mid=ground(1600, "#3a3a40", 6602) + carriage(700, 1740, 1.15) + puffs(0, 700, 1700),
    fg=lamppost(1170, 2200, 1.8) + fog(1900, 400, "#93a3bb", .35),
    glow=glow(1170, 1250, 500, "#ffd98a", .3),
    actor=dict(box=(0, 1500, 1350, 2400), fn=lambda ts, t: human(180 + min(ts, 5) * 110, 2280, 1.5, t, "walk", look=(1, 0), **LP)),
)

# 2. Leeds workshop: he cranks the camera (crank is part of the actor), then gestures
def _workshop(ts, t):
    cam = ('<g stroke="#0d0f15" stroke-width="6">'
           '<path d="M980,1880 L880,2260 M980,1880 L1100,2260 M980,1880 L1000,2200" stroke="#3a2a1c" stroke-width="16" fill="none"/>'
           '<rect x="880" y="1670" width="200" height="210" fill="#6a4a30"/><rect x="1080" y="1740" width="90" height="70" fill="#2a2a34"/><circle cx="1170" cy="1775" r="42" fill="#8ab0c8"/>'
           '<circle cx="940" cy="1640" r="52" fill="#2a2a34"/><circle cx="1040" cy="1640" r="52" fill="#2a2a34"/></g>')
    a = t * 6
    crank = (f'<g transform="translate(878,1770)"><circle r="14" fill="#8a8f9a" stroke="#0d0f15" stroke-width="5"/>'
             f'<path d="M0,0 L{44 * math.cos(a):.1f},{44 * math.sin(a):.1f}" stroke="#8a8f9a" stroke-width="12" stroke-linecap="round"/><circle cx="{44 * math.cos(a):.1f}" cy="{44 * math.sin(a):.1f}" r="12" fill="#c8c8d0" stroke="#0d0f15" stroke-width="4"/></g>')
    glowc = glow(1300, 1775, 300, "#fff2b0", .12 + .08 * sn(t * 24))
    man = human(400, 2270, 1.5, t, "reach" if ts < 6 else "point", look=(1, 0), **LP)
    return cam + man + crank + glowc


SCENES["workshop"] = dict(
    bg='<rect width="1350" height="2400" fill="#2a2026"/><rect y="1900" width="1350" height="500" fill="#3a2c24"/>'
       + f'<g {OUT}><rect x="140" y="540" width="330" height="480" fill="#0c1428"/><path d="M305,540 V1020 M140,780 H470" stroke-width="6"/><circle cx="380" cy="700" r="40" fill="#ebe6d0" stroke="none"/></g>'
       + f'<g {OUT}><rect x="700" y="700" width="540" height="24" fill="#4a3424"/><rect x="700" y="1000" width="540" height="24" fill="#4a3424"/></g>'
       + '<g stroke="#0d0f15" stroke-width="5"><circle cx="800" cy="650" r="40" fill="#8a7a50"/><circle cx="900" cy="640" r="30" fill="#6a5a3a"/><rect x="1020" y="610" width="90" height="90" fill="#8a8f9a"/><rect x="1130" y="920" width="60" height="80" fill="#5a6a7a"/><circle cx="800" cy="950" r="46" fill="#6a5a3a"/></g>',
    mid='', fg='', glow=glow(300, 760, 700, "#8fa8ff", .12) + glow(1000, 1800, 700, "#ffb860", .12),
    actor=dict(box=(0, 1500, 1350, 2400), fn=_workshop),
)


# 3. the platform: a friend waves, Le Prince walks to the carriage door and steps aboard
def _platform(ts, t):
    lp = human(480 + min(ts, 3.6) * 140, 2290, 1.45, t, "walk", look=(1, 0), **LP)
    a = 1.0 if ts < 3.5 else max(0.0, 1 - (ts - 3.5) * 2.5)
    return f'<g opacity="{a:.2f}">{lp}</g>' + human(230, 2330, 1.5, t, "wave", look=(1, 0), expr="calm", **FRIEND)


SCENES["platform"] = dict(
    bg=sky("#080c1a", "#2a3452") + stars(6611, 24, 600) + f'<g {OUT}><rect x="-20" y="1000" width="1400" height="900" fill="#3a3238"/></g>' + "".join(window(100 + k * 250, 1150, 130, 210, "#d8a850") for k in range(5)),
    mid=ground(1850, "#35353c", 6612) + carriage(700, 2000, 1.5) + puffs(0, 400, 1900),
    fg=fog(2000, 400, "#93a3bb", .3), glow=glow(675, 1500, 800, "#ffd98a", .15),
    actor=dict(box=(0, 1500, 1350, 2400), fn=_platform),
)


# 4. the empty seat: the conductor finds nothing but a dent in the cushion
def _seat(ts, t):
    sh = "".join(f'<path d="M{200 + ((t * 700 + k * 380) % 1400):.0f},1010 v220" stroke="#0a0f1a" stroke-width="{18 + k * 4}"/>' for k in range(4))
    cond = human(330, 2280, 1.5, t, "stand", coat="#2a3a5a", pants="#2a2a34", hair="#3a3a40", skin="#d8b08a", hat=True,
                 expr="shocked" if ts > .8 else "calm", look=(1, .3), hold="lantern")
    return cond


SCENES["seat"] = dict(
    bg='<rect width="1350" height="2400" fill="#2a1c1c"/>'
       + f'<g {OUT}><rect x="60" y="700" width="1230" height="1100" fill="#4a2c26"/><rect x="420" y="800" width="560" height="440" fill="#0b1226"/><path d="M700,800 V1240" stroke-width="8"/>'
         '<path d="M0,0" /></g>' + '<g stroke="#2a3a5a" stroke-width="10" opacity=".6">' + "".join(f'<path d="M{440 + k * 120},1160 v-60" />' for k in range(4)) + '</g>',
    mid=f'<g {OUT}><rect x="520" y="1500" width="760" height="300" rx="30" fill="#6a2e2e"/><rect x="520" y="1300" width="760" height="240" rx="30" fill="#7a3434"/>'
        '<path d="M760,1560 Q900,1600 1040,1560" fill="none" stroke="#4a1c1c" stroke-width="10"/><rect x="480" y="1800" width="800" height="40" fill="#2a1c1c"/>'
        '<rect x="600" y="500" width="250" height="140" rx="10" fill="#3a2a22"/></g>',
    fg='', glow=glow(675, 620, 700, "#ffcf80", .25),
    actor=dict(box=(0, 1500, 1350, 2400), fn=_seat),
)


# 5. foggy street: his ghost walks away and fades
def _street(ts, t):
    a = max(0.12, .65 - ts * .09)
    return ghostman(900 - ts * 60, 2250, 1.5, t, "walk", flip=True, alpha=a, look=(-1, 0), expr="calm")


SCENES["street"] = dict(
    bg=sky("#05070f", "#1c2640") + stars(6621, 20, 600) + f'<g {OUT}>' + "".join(f'<rect x="{k * 300 - 20}" y="{900 + (k % 2) * 140}" width="280" height="{900 - (k % 2) * 140}" fill="{["#2a2a38", "#32303c", "#262634"][k % 3]}"/>' for k in range(5)) + '</g>'
       + "".join(window(20 + k * 300, 1100 + (k % 2) * 100, 100, 150, "#d8a850" if k % 2 else "#1c2030") for k in range(5)),
    mid=ground(1800, "#25262e", 6622) + lamppost(240, 2100, 1.6) + lamppost(1100, 2000, 1.3),
    fg=fog(1900, 500, "#93a3bb", .4), glow=glow(240, 1150, 500, "#ffd98a", .3) + glow(1100, 1250, 400, "#ffd98a", .25),
    actor=dict(box=(0, 1500, 1350, 2400), fn=_street),
)


# 6. the first film: ghostly walkers flicker on the screen
def _screen(ts, t):
    fl = .8 + .2 * sn(t * 31) * sn(t * 7)
    walkers = "".join(human(300 + ((ts * 70 + k * 330) % 800), 1450, .8, t + k, "walk", look=(1, 0), **GREY) for k in range(3))
    return (f'<defs><clipPath id="scr"><rect x="200" y="640" width="950" height="840"/></clipPath></defs>'
            f'<polygon points="140,2100 200,640 1150,640 1150,1480" fill="#fff6c0" opacity=".08"/>'
            f'<g clip-path="url(#scr)" opacity="{fl:.2f}"><rect x="200" y="640" width="950" height="840" fill="#d8d8cc"/><rect x="200" y="1380" width="950" height="100" fill="#8a8a80"/>{walkers}'
            f'<rect x="200" y="640" width="950" height="840" fill="#000" opacity=".25"/></g>')


SCENES["screen"] = dict(
    bg='<rect width="1350" height="2400" fill="#07070c"/>',
    mid=f'<g {OUT}><rect x="60" y="2060" width="200" height="130" fill="#3a3a44"/><circle cx="260" cy="2120" r="44" fill="#8a8f9a"/><circle cx="130" cy="2030" r="50" fill="#2a2a34"/></g>',
    fg='', glow=glow(675, 1060, 900, "#e8e8d8", .12),
    actor=dict(box=(0, 600, 1350, 2200), fn=_screen),
)
