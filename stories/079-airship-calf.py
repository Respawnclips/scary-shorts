"""Scenes for 079-airship-calf. Animated: the airship (airship()), the calf (calf() rig), the farmer and neighbours (human rig)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
HAM = dict(coat="#8a5a30", pants="#34405a", hair="#8a8a88", beard="#b0b0aa", hat=True)


def prairie(y=1750, col="#4a4428", seed=7901):
    return ground(y, col, seed, False) + grass(y + 20, "#5a5430", seed + 1, 40)


def rails(y):
    s = f'<g {OUT} fill="#6a4a30">'
    for x in range(30, 1350, 190):
        s += f'<rect x="{x}" y="{y}" width="34" height="250"/>'
    return s + f'<rect x="-20" y="{y + 40}" width="1390" height="30"/><rect x="-20" y="{y + 140}" width="1390" height="30"/></g>'


def night(seed):
    return sky("#0b1230", "#3a4a70") + stars(seed, 70, 1300)


def rope(x0, y0, x1, y1):
    return f'<path d="M{x0:.0f},{y0:.0f} Q{(x0 + x1) / 2 + 40:.0f},{(y0 + y1) / 2:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="#d8c48a" stroke-width="11"/>'


def _calfup(ts, t):
    cy = 1900 - cl(ts / 4.5) * 520
    return (airship(675, 620, 1.0, t, beam=1.0) + rope(675, 820, 590 + sn(t * 2) * 30, cy - 190)
            + calf(675 + sn(t * 2) * 30, cy, 1.15, t, "dangle", tilt=sn(t * 2.4) * 10)
            + human(230, 2250, 1.3, t, "scared", look=(1, -1), **HAM))


SCENES["calfup"] = dict(bg=night(7902) + moon(1130, 280, 80) + prairie(), mid='', fg=rails(2150), glow='',
                        actor=dict(box=(0, 350, 1350, 2400), fn=_calfup))


def _lights(ts, t):
    s = ''
    for k, (x, y, sp) in enumerate(((100, 420, 90), (700, 660, 60), (1250, 300, -75))):
        px, py = x + sp * ts, y + sn(t * 2 + k) * 26
        s += glow(px, py, 120, "#fff2b0", .8) + f'<circle cx="{px:.0f}" cy="{py:.0f}" r="22" fill="#fff8d0"/>'
    s += (human(300, 2200, 1.45, t, "point", look=(1, -1), coat="#5a3a5a", hat=True)
          + human(700, 2220, 1.35, t + 1, "stand", look=(sn(t), -1), coat="#3a6a6a", longhair=True, skirt="#3a5a6a", expr="shocked")
          + human(1080, 2210, 1.4, t + .5, "point", flip=True, look=(1, -1), coat="#6a5a34", beard="#3a2418"))
    return s


SCENES["lights"] = dict(
    bg=night(7903) + "".join(f'<g {OUT}><rect x="{x}" y="{y}" width="300" height="{1850 - y}" fill="#2c2a44"/><path d="M{x - 20},{y} L{x + 150},{y - 150} L{x + 320},{y}Z" fill="#1c1a30"/></g>' + window(x + 110, y + 100, 80, 110)
                             for x, y in ((-30, 1400), (330, 1520), (700, 1450), (1070, 1380))),
    mid=ground(1850, "#4a3c34", 7904), fg='', glow='', actor=dict(box=(0, 200, 1350, 2400), fn=_lights),
)


def _ship(ts, t):
    return (airship(1000 - cl(ts / 3) * 325, 700, 1.15, t, beings=ts > 4, beam=1.0)
            + calf(950, 1950, 1.0, t, "struggle") + calf(330, 1850, .75, t + 1, "stand", flip=True)
            + human(560, 2040, 1.25, t, "point" if ts < 3 else "scared", hold="lantern" if ts < 3 else None, expr="shocked", look=(0, -1), **HAM))


SCENES["ship"] = dict(
    bg=night(7905) + prairie(1650),
    mid=rails(1620), fg='', glow='', actor=dict(box=(0, 350, 1350, 2400), fn=_ship),
)


def _rope(ts, t):
    cx = 800 + sn(t * 5) * 22
    return (airship(980, 330, .62, t, beam=.8) + rope(870, 500, cx - 110, 1920) + calf(cx, 2130, 1.55, t, "struggle", look=(0, -1), tilt=sn(t * 6) * 5)
            + f'<ellipse cx="{cx - 150:.0f}" cy="1900" rx="62" ry="30" fill="none" stroke="#d8c48a" stroke-width="14"/>'
            + human(220, 2250, 1.35, t, "reach", expr="shocked", look=(1, 0), **HAM))


SCENES["rope"] = dict(bg=night(7906) + glow(900, 300, 700, "#fff2b0", .45) + prairie(1750), mid=rails(1700), fg='', glow='',
                      actor=dict(box=(0, 0, 1350, 2400), fn=_rope))


def _away(ts, t):
    k = cl(ts / 5.5)
    x, y, s = 540 + k * 420, 900 - k * 520, 1.0 - k * .45
    return (airship(x, y, s, t, beings=True) + rope(x, y + 180 * s, x + sn(t * 2) * 20, y + 560 * s)
            + calf(x + sn(t * 2) * 20, y + 800 * s, .9 * s, t, "dangle", tilt=sn(t * 2.3) * 12)
            + human(320, 2230, 1.5, t, "scared" if ts < 2.5 else "point", look=(1, -1), **HAM))


SCENES["away"] = dict(bg=night(7907) + moon(200, 300, 90) + prairie(1800), mid=rails(1780),
                      fg=f'<g {OUT} fill="#6a4a30"><rect x="760" y="2230" width="300" height="30" transform="rotate(14 900 2240)"/><rect x="820" y="2300" width="280" height="30" transform="rotate(-11 960 2310)"/></g>',
                      glow='', actor=dict(box=(0, 100, 1350, 2400), fn=_away))


def _sign(ts, t):
    s = (human(250, 2120, 1.55, t, "reach", flip=False, look=(1, 1), coat="#2c3a5a", beard="#4a3020")
         + human(1100, 2120, 1.55, t + .8, "stand", look=(-1, 1), coat="#5a2c34", hat=True)
         + human(675, 2000, 1.45, t, "stand", expr="grin", look=(sn(t), .5), **HAM))
    px = 470 + sn(t * 7) * 40
    table = (f'<g {OUT}><rect x="180" y="1830" width="990" height="70" fill="#8a5a34"/><rect x="240" y="1900" width="60" height="340" fill="#6a4426"/><rect x="1050" y="1900" width="60" height="340" fill="#6a4426"/>'
             '<path d="M470,1760 H860 L890,1840 H440Z" fill="#f0e6c8"/><path d="M500,1778 H820 M495,1796 H830" fill="none" stroke-width="4"/></g>'
             f'<path d="M520,1822 q20,-22 40,0 t40,0 t40,0" fill="none" stroke="#1c2c5a" stroke-width="6"/><path d="M{px + 100},1822 l50,-110 q20,10 10,30Z" fill="#e8e8f0" {OUT}/>')
    return s + table


SCENES["sign"] = dict(
    bg='<rect width="1350" height="2400" fill="#4a3630"/>' + "".join(f'<path d="M{x},0 V1900" stroke="#2e2018" stroke-width="7"/>' for x in range(80, 1400, 150))
    + window(500, 620, 350, 380, "#1d2a4a") + f'<rect x="-20" y="1980" width="1390" height="440" fill="#3a2818" {OUT}/>',
    mid='', fg='', glow=glow(675, 1500, 650, "#ffd98a", .28), actor=dict(box=(0, 1150, 1350, 2400), fn=_sign),
)


def _club(ts, t):
    s = (human(220, 2200, 1.4, t, "cheer" if ts > 1.5 else "stand", expr="grin", look=(1, 0), coat="#3a5a44", beard="#6a3a20")
         + human(1130, 2200, 1.4, t + .7, "cheer" if ts > 2 else "stand", expr="grin", look=(-1, 0), coat="#4a3a6a", hat=True)
         + human(675, 2220, 1.9, t, "wave", expr="grin", look=(sn(t), 0), **HAM))
    return s


SCENES["club"] = dict(
    bg='<rect width="1350" height="2400" fill="#2e2a40"/>' + "".join(f'<path d="M{x},0 V1850" stroke="#383250" stroke-width="40"/>' for x in range(70, 1400, 180))
    + f'<g {OUT}><rect x="330" y="500" width="690" height="440" fill="#a8863a"/><rect x="365" y="535" width="620" height="370" fill="#1d2a4a"/></g>'
    + airship(675, 720, .5, 0) + f'<rect x="-20" y="1850" width="1390" height="570" fill="#4a3020" {OUT}/>',
    mid='', fg='', glow=glow(675, 1500, 600, "#ffd98a", .25), actor=dict(box=(0, 1150, 1350, 2400), fn=_club),
)
