"""Scenes for 065-chupacabra (Puerto Rico 1995 goat-sucker legend). Animated: farmer (human rig), the Chupacabra (new chupa() rig: prowl, upright, run, face), scientist."""
import math
from toon import *

SCENES = {}
sn = math.sin
FARMER = dict(coat="#5a6a3a", pants="#3a3a44", hair="#3a2a1c", skin="#c89a70", hat=True)


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def barn(x, y, s=1.0, wall="#7a2f2a", dark="#0a0a10", door_open=True):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-330" y="-420" width="660" height="420" fill="{wall}"/>'
            f'<path d="M-370,-420 L-250,-600 H250 L370,-420Z" fill="#3a2a2a"/><rect x="-150" y="-330" width="300" height="330" fill="{dark if door_open else "#4a1f1c"}"/>'
            f'<path d="M-150,-330 L150,0 M150,-330 L-150,0" stroke-width="8" fill="none" opacity="{0 if door_open else 1}"/>'
            f'<rect x="-60" y="-520" width="120" height="70" fill="#1c1a24"/></g>')


# 1. dawn on the farm: the farmer finds the empty pen
SCENES["farm"] = dict(
    bg=sky("#2c3a5c", "#e8a070") + hill_night(1450, "#3a4a3a", 6501, 200) + barn(300, 1700, 1.0),
    mid=ground(1700, "#4a4a30", 6502) + fence(1760, "#4a3a2a", 150) + bush(1180, 1750, 1.4, "#3a5a3a"),
    fg=grass(2350, "#2a3a26", 6503, 14),
    glow=glow(700, 1450, 800, "#ffb070", .3),
    actor=dict(box=(0, 1500, 1350, 2400),
               fn=lambda ts, t: human(180 + min(ts, 3.6) * 120, 2260, 1.5, t, "walk" if ts < 3.6 else "scared",
                                      expr="calm" if ts < 3.6 else "shocked", look=(1, 0), **FARMER)),
)


# 2. the radio names it
def _radio(ts, t):
    g = ""
    for k in range(4):
        r = 130 + ((t * 120 + k * 90) % 360)
        g += f'<path d="M{675 + 250},{1250} m{-r * .2},{-r} a{r},{r} 0 0 1 0,{2 * r}" fill="none" stroke="#ffe08a" stroke-width="10" opacity="{max(0, 1 - (r - 130) / 360):.2f}"/>'
    g += glow(675, 1280, 380, "#ffcf70", .25 + .1 * sn(t * 3))
    return g


SCENES["radio"] = dict(
    bg='<rect width="1350" height="2400" fill="#2a1f22"/><rect y="1500" width="1350" height="900" fill="#3a2a22"/>'
       + f'<g {OUT}><rect x="120" y="500" width="320" height="420" fill="#1c2a3a"/><rect x="150" y="530" width="260" height="360" fill="#f3c555" opacity=".6"/><path d="M280,530 V890 M150,710 H410" stroke-width="5"/></g>',
    mid=f'<g {OUT}><rect x="330" y="1000" width="690" height="480" rx="50" fill="#6a4a30"/><rect x="380" y="1050" width="400" height="380" rx="24" fill="#2a2018"/>'
        '<g fill="none" stroke="#c8b078" stroke-width="6"><path d="M420,1090 h320 M420,1130 h320 M420,1170 h320 M420,1210 h320 M420,1250 h320 M420,1290 h320 M420,1330 h320 M420,1370 h320"/></g>'
        '<rect x="810" y="1070" width="170" height="90" rx="10" fill="#d8c8a0"/><text x="895" y="1128" font-size="34" font-weight="bold" text-anchor="middle" fill="#2a1c14" stroke="none" font-family="DejaVu Sans">CHUPA</text>'
        '<circle cx="860" cy="1290" r="48" fill="#8a6a40"/><circle cx="950" cy="1290" r="34" fill="#8a6a40"/><path d="M860,1250 v30 M950,1268 v20" stroke-width="6"/>'
        '<path d="M520,1000 L420,820" stroke-width="10" fill="none"/></g>'
        f'<g {OUT}><rect x="0" y="1480" width="1350" height="60" fill="#5a3a26"/><rect x="1060" y="1380" width="110" height="100" rx="12" fill="#c8c8d0"/><path d="M1170,1410 q50,10 0,50" fill="none" stroke-width="8"/></g>',
    fg='', glow='',
    actor=dict(box=(300, 900, 1350, 1700), fn=_radio),
)


# 3. the creature: prowls, stands up on two legs, hisses, then runs
def _creature(ts, t):
    if ts < 3.0:
        return chupa(180 + ts * 140, 2200, 1.45, t, "prowl", look=(1, 0))
    if ts < 5.6:
        return chupa(600, 2200, 1.45, t, "hiss" if ts > 4.2 else "upright", look=(1, 0), mouth=.9 if ts > 4.2 else 0)
    return chupa(600 + (ts - 5.6) * 520, 2200, 1.45, t, "run", look=(1, 0))


SCENES["creature"] = dict(
    bg=sky("#050814", "#1f2c48") + stars(6511, 40, 900) + moon(1050, 420, 120) + hill_night(1500, "#101c20", 6512, 240),
    mid=fog(1500, 360, op=.4) + ground(1650, "#1c2420", 6513) + fence(1760, "#2a2a2c", 170),
    fg=grass(2370, "#18261c", 6514, 16),
    glow=glow(1050, 420, 700, "#c8d8ff", .14),
    actor=dict(box=(0, 1300, 1350, 2400), fn=_creature),
)


# 4. glowing red eyes in the bushes
def _eyes(ts, t):
    e = ease(ts / 1.2)
    return chupa(675, 1330 - 280 * e, 3.4, t, "face", look=(sn(t * .7) * .8, .2), mouth=.1 + .1 * sn(t * 2))


SCENES["eyes"] = dict(
    bg='<rect width="1350" height="2400" fill="#04060c"/>' + glow(675, 1250, 900, "#5a1020", .5),
    mid='', glow=glow(675, 1250, 500, "#ff3030", .12),
    fg=(f'<g {OUT}><path d="M-40,2400 L-40,1560 Q100,1380 260,1560 Q420,1330 560,1560 Q700,1420 820,1560 Q980,1330 1140,1540 Q1260,1400 1400,1560 L1400,2400Z" fill="#0c1c14"/></g>'),
    actor=dict(box=(0, 600, 1350, 1700), fn=_eyes),
)

# 5. the legend spreads: dusk desert, a sign, a chupacabra prowling in the distance
SCENES["desert"] = dict(
    bg=sky("#2a1a3a", "#e87a4a") + stars(6521, 14, 500) + mesa(300, 1500, 560, 280, "#5a2f34", "#7a4a3c") + mesa(1000, 1500, 520, 200, "#4a2a30", "#6a3a38"),
    mid=ground(1500, "#6a4a3a", 6522) + road(1520, "#3a3036", 675, 60, 700) + saguaro(180, 1900, 1.5) + saguaro(1140, 1800, 1.2) + signpost(1050, 2150, "TEXAS", 1.5),
    fg='', glow=glow(675, 1500, 900, "#ff9a55", .3),
    actor=dict(box=(0, 1500, 1350, 2400), fn=lambda ts, t: chupa(100 + ts * 150, 1980, .8, t, "prowl", look=(1, 0))),
)


# 6. the scientist explains: just sick coyotes
def _coyote():
    return (f'<g transform="translate(675,760)" stroke="#e8e8e0" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M-150,40 Q-150,-30 -40,-30 H100 Q150,-30 160,20 L220,-10 L190,40 L160,50"/>'
            '<path d="M-150,40 L-180,110 M-100,50 L-110,120 M80,50 L90,120 M130,50 L150,120 M-150,-10 Q-210,-20 -240,40"/><path d="M-30,-30 l12,-34 l12,34 M30,-30 l12,-34 l12,34"/></g>')


SCENES["lab"] = dict(
    bg='<rect width="1350" height="2400" fill="#2a3a3a"/><rect y="1800" width="1350" height="600" fill="#3a3a38"/>'
       + f'<g {OUT}><rect x="140" y="380" width="1070" height="700" rx="14" fill="#1c3a30"/><rect x="170" y="410" width="1010" height="640" fill="#244a3c" stroke-width="3"/></g>' + _coyote()
       + '<text x="675" y="980" font-size="70" font-weight="bold" text-anchor="middle" fill="#e8e8e0" stroke="none" font-family="DejaVu Sans">MANGE</text>',
    mid='', fg='', glow=glow(675, 1000, 800, "#c8ffe0", .08),
    actor=dict(box=(0, 1400, 1350, 2400),
               fn=lambda ts, t: human(1000, 2250, 1.55, t, "point" if (ts % 6) > 1 else "stand", flip=True, coat="#e8e8f0", pants="#3a3a44", hair="#6a6a70", skin="#d8b08a", expr="calm", look=(1, 0))),
)


# 7. the farmer at the dark barn door; red eyes wake inside
def _barn(ts, t):
    a = ease((ts - 1.2) / 1.0)
    farmer = human(330, 2270, 1.5, t, "stand", expr="scared" if ts > 1.5 else "calm", look=(1, 0), hold="lantern", **FARMER)
    eyes = f'<g opacity="{a:.2f}">' + chupa(960, 1500, 1.3, t, "face", look=(-.6, 0), mouth=.15 + .1 * sn(t * 2)) + '</g>'
    return eyes + farmer


SCENES["barn"] = dict(
    bg=sky("#04060f", "#1a2440") + stars(6531, 36, 800) + moon(1100, 360, 100) + hill_night(1450, "#0e1a1c", 6532, 200),
    mid=ground(1700, "#1c2420", 6533) + barn(900, 1900, 1.5, "#4a1f24", "#050508"),
    fg='<rect x="780" y="1290" width="26" height="620" fill="#2a1c1c"/>' + fog(1800, 300, op=.3) + grass(2370, "#18261c", 6534, 14),
    glow=glow(330, 2000, 500, "#ffcf70", .3),
    actor=dict(box=(0, 1000, 1350, 2400), fn=_barn),
)
