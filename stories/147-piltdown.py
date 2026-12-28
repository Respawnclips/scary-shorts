"""Scenes for 147-piltdown (Piltdown Man hoax, England 1912-1953). Animated: the forged skull (new rig: jaw slips, looks worried, turns into an orange ape jaw), the gravel-pit digger, scientists and a lawyer (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
LAW = dict(coat="#3a3a4a", pants="#22222c", hat=True, mustache="#3a2a20")
LAB = dict(coat="#e4e0d4", pants="#3a3a44", beard="#9a9a98")
DAWN = lambda: sky("#2a2e48", "#c89a78") + clouds(4, "#3a3448", 5, 700, .6)


def _paper(x, y, w, h, txt=""):
    return f'<g {OUT}><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e8e0c8"/></g>'


# 1. the lawyer proudly announces the find, with the skull hovering beside him
def _announce(ts, t):
    o = human(430, 2330, 1.6, t, "point", expr="grin", look=(1, 0), **LAW)
    o += piltdown(930, 1500, .95, t, "show", look=(-1, 0))
    return o


SCENES["announce"] = dict(bg=DAWN() + dunes(1500, "#2a3a2c", 3, 160, 500), mid=ground(1950, "#2a3426", 4) + hotel(1000, 1800, .5, rows=3, cols=3) ,
                          fg=fog(2050, 260, "#d8b898", .2), glow=glow(930, 1500, 500, "#ffe9a8", .25), actor=dict(box=(0, 1000, 1350, 2400), fn=_announce))


# 2. workmen dig in a gravel pit
def _pit(ts, t):
    o = digger(330, 2300, 1.5, t, "dig", coat="#6a5a3a", hat=True)
    o += digger(1000, 2250, 1.4, t + .6, "dig", flip=True, coat="#4a5a6a", hat=True)
    return o


SCENES["pit"] = dict(bg=DAWN() + treeline(1450, "#1c2a22", 3, 260, 420, 110), mid=f'<path d="M-20,1750 L300,2050 L1050,2050 L1370,1750 L1370,2420 L-20,2420Z" fill="#7a6a52" {OUT}/>' + ground(2150, "#6a5a44", 9),
                     fg=f'<path d="M-20,2300 q300,-60 520,0 T1370,2300 L1370,2420 L-20,2420Z" fill="#5a4a38" {OUT}/>', glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_pit))


# 3. scientists in a London lab study the skull
def _lab(ts, t):
    o = human(280, 2330, 1.5, t, "point", expr="shocked", look=(1, 0), **LAB)
    o += human(1070, 2330, 1.5, t + 1, "stand", expr="calm", look=(-1, 0), flip=True, **dict(LAB, coat="#6a7a6a"))
    o += piltdown(675, 1780, .9, t, "show", look=(sn(t * .6), 0))
    return o


SCENES["lab"] = dict(bg=sky("#1c1a22", "#3a3038") + f'<rect x="0" y="1200" width="1350" height="1200" fill="#4a3c36"/>' + window(240, 700, 280, 420, "#9fb4d8") + window(830, 700, 280, 420, "#9fb4d8"),
                     mid=f'<rect x="420" y="1980" width="510" height="40" fill="#6a4a30" {OUT}/><rect x="450" y="2020" width="36" height="400" fill="#4a3322" {OUT}/><rect x="860" y="2020" width="36" height="400" fill="#4a3322" {OUT}/>' + ground(2380, "#2a2224", 2, False),
                     fg="", glow=glow(675, 1700, 600, "#ffe9a8", .18), actor=dict(box=(0, 1200, 1350, 2400), fn=_lab))


# 4. close-up: the jaw never quite fits
def _jaw(ts, t):
    return piltdown(675, 1000, 2.2, t, "slip", look=(sn(t * .9), .3))


SCENES["jaw"] = dict(bg=sky("#14121a", "#2c2630"), mid="", fg="", glow=glow(675, 1000, 800, "#ffe9a8", .22), actor=dict(box=(0, 100, 1350, 2000), fn=_jaw))


# 5. new tests: a scientist dabs chemicals on the bones
def _test(ts, t):
    o = human(430, 2330, 1.6, t, "reach", expr="shocked", look=(1, 0), **LAB)
    o += piltdown(930, 1900, 1.0, t, "show", look=(-1, 0), bone="#e0d4b0" if ts > 1.5 else "#b89a64")
    k = (ts * 1.2) % 1.0
    o += f'<circle cx="{700 + k * 90:.0f}" cy="{1700 + k * 150:.0f}" r="12" fill="#7fe0a8" stroke="none" opacity="{1 - k:.2f}"/>'
    return o


SCENES["test"] = dict(bg=sky("#101820", "#2a3a44") + f'<rect x="0" y="1300" width="1350" height="1100" fill="#2a3640"/>',
                      mid=f'<rect x="640" y="2000" width="620" height="40" fill="#6a4a30" {OUT}/><rect x="680" y="2040" width="36" height="380" fill="#4a3322" {OUT}/><rect x="1180" y="2040" width="36" height="380" fill="#4a3322" {OUT}/>',
                      fg="", glow=glow(930, 1850, 500, "#7fe0a8", .18), actor=dict(box=(0, 1300, 1350, 2400), fn=_test))


# 6. the jaw turns out to be an orangutan's
def _orang(ts, t):
    return piltdown(675, 1000, 2.2, t, "grin", look=(sn(t * 1.1), 0))


SCENES["orang"] = dict(bg=sky("#2a1a10", "#6a3a1c"), mid="", fg="", glow=glow(675, 1000, 900, "#ff9a3a", .22), actor=dict(box=(0, 100, 1350, 2000), fn=_orang))


# 7. who did it? three shadowy suspects point at each other
def _who(ts, t):
    sus = dict(coat="#1c1c26", pants="#14141c", skin="#6a6a76", hair="#0c0c10")
    o = human(250, 2330, 1.4, t, "point", expr="shocked", look=(1, 0), hat=True, **{k: v for k, v in sus.items() if k != 'x'})
    o += human(675, 2330, 1.4, t + .7, "scared", expr="scared", look=(0, 0), **sus)
    o += human(1100, 2330, 1.4, t + 1.3, "point", expr="grin", look=(-1, 0), flip=True, hat=True, **sus)
    return o


SCENES["who"] = dict(bg=sky("#0c0c18", "#2a2a44") + stars(6, 40, 800), mid=ground(2050, "#1a1a24", 6), fg=fog(1950, 400, "#7a7a9a", .2),
                     glow=glow(675, 1200, 800, "#8a8ac8", .15), actor=dict(box=(0, 1500, 1350, 2400), fn=_who))
