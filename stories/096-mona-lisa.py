"""Scenes for 096-mona-lisa (the theft of the Mona Lisa, Louvre, Paris, 21 August 1911; recovered in Florence, December 1913).
Animated: the thief in his white workman's smock (human rig: walk / reach / carry with the new "painting" hold / stand / scared),
the painter who finds the hooks, the gendarme with his whistle, visitors in the crowd, the Florence policemen.
The portrait is a simple original cartoon of a dark-haired lady; the 1503 painting itself is in the public domain."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
THIEF = dict(coat="#e8e4da", pants="#3a3a44", hair="#1a1410", mustache="#1a1410", skin="#e0bc92")
COP = dict(coat="#22305a", pants="#22305a", hair="#2a2018", mustache="#2a2018", hat=True)
WALL, WALL2 = "#7a3a34", "#6a2e2a"


def portrait(x, y, s=1.0, glow_=0.0):
    """Framed portrait of a dark-haired lady with folded hands and a faint smile, centred at (x, y), ~300x400 at s=1."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    if glow_:
        o += glow(0, 0, 330, "#ffd88a", .5 * glow_)
    o += ('<rect x="-150" y="-200" width="300" height="400" fill="#b8902e"/><rect x="-122" y="-172" width="244" height="344" fill="#5a6a4a" stroke-width="4"/>'
          '<path d="M-122,-60 Q-80,-90 -40,-70 Q20,-110 122,-80 V172 H-122Z" fill="#7a7a52" stroke="none"/>'
          '<path d="M-122,-20 Q-60,-40 0,-30 Q60,-46 122,-24" fill="none" stroke="#5a6a5a" stroke-width="6"/>'
          '<path d="M-84,172 Q-90,40 0,30 Q90,40 84,172Z" fill="#3a2a1e" stroke-width="4"/>'
          '<path d="M-52,-82 Q-56,-150 0,-148 Q56,-150 52,-82 L62,10 L36,-30 Q0,-130 -36,-30 L-62,10Z" fill="#2a1c14" stroke-width="4"/>'
          '<ellipse cx="0" cy="-74" rx="38" ry="50" fill="#d8b47a" stroke-width="4"/><rect x="-14" y="-30" width="28" height="40" fill="#d8b47a" stroke-width="3"/>'
          '<path d="M-24,22 Q0,34 24,22" fill="none" stroke="#d8b47a" stroke-width="10"/>'
          '<ellipse cx="-14" cy="-84" rx="5" ry="3" fill="#2a1c14" stroke="none"/><ellipse cx="14" cy="-84" rx="5" ry="3" fill="#2a1c14" stroke="none"/>'
          '<path d="M-12,-50 Q0,-44 12,-50" fill="none" stroke-width="3"/>'
          '<path d="M-56,120 Q0,90 56,120 Q0,140 -56,120Z" fill="#d8b47a" stroke-width="4"/>')
    return o + '</g>'


def gallery_wall(hooks_only=False, patch=False):
    o = f'<rect width="1350" height="2400" fill="{WALL}"/>'
    o += "".join(f'<path d="M{x},0 V2400" stroke="{WALL2}" stroke-width="30"/>' for x in range(80, 1400, 180))
    o += f'<rect x="-10" y="380" width="1370" height="60" fill="#c9a24a" {OUT}/><rect x="-10" y="1980" width="1370" height="50" fill="#5a3424" {OUT}/>'
    return o


def hooks(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    o += '<rect x="-160" y="-210" width="320" height="420" fill="#8a443c" stroke="none"/>'
    for hx, hy in ((-130, -180), (130, -180), (-130, 180), (130, 180)):
        o += f'<g transform="translate({hx},{hy})"><rect x="-10" y="-10" width="20" height="20" fill="#3a3a44"/><path d="M0,10 v24 q0,18 18,10" fill="none" stroke="#2a2a30" stroke-width="9"/></g>'
    return o + '</g>'


def louvre(y=1900):
    o = f'<g {OUT}>'
    o += f'<rect x="-20" y="{y - 600}" width="1390" height="600" fill="#a89a80"/>'
    o += f'<path d="M-20,{y - 600} L60,{y - 760} H1290 L1370,{y - 600}Z" fill="#4a5a6a"/>'
    o += f'<path d="M470,{y - 600} V{y - 950} Q675,{y - 1120} 880,{y - 950} V{y - 600}Z" fill="#b8aa90"/><path d="M450,{y - 940} Q675,{y - 1180} 900,{y - 940}Z" fill="#4a5a6a"/>'
    o += f'<rect x="470" y="{y - 1000}" width="410" height="400" fill="#b8aa90"/>'
    for x in range(20, 1350, 110):
        if 450 < x < 880:
            continue
        o += f'<path d="M{x},{y - 80} V{y - 300} Q{x + 35},{y - 350} {x + 70},{y - 300} V{y - 80}Z" fill="#2a3040"/>'
        o += f'<rect x="{x}" y="{y - 520}" width="70" height="130" fill="#2a3040"/>'
    for x in (520, 640, 760):
        o += f'<path d="M{x},{y} V{y - 380} Q{x + 35},{y - 430} {x + 70},{y - 380} V{y}Z" fill="#1a2030"/>'
    o += f'<circle cx="675" cy="{y - 800}" r="70" fill="#e8e0c8"/><path d="M675,{y - 800} V{y - 850} M675,{y - 800} L{710},{y - 790}" stroke-width="7"/>'
    return o + '</g>'


def gaslamp(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-12" y="-560" width="24" height="560" fill="#2a2e38"/>'
            '<path d="M-40,-640 L40,-640 L28,-560 H-28Z" fill="#f3d58a"/><path d="M-48,-650 H48 L0,-690Z" fill="#2a2e38"/></g>')


def eiffel(x, y, s=1.0, col="#1c2236"):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{col}" stroke="#0d0f15" stroke-width="5">'
            '<path d="M-150,0 Q-60,-260 -24,-640 L-10,-900 H10 L24,-640 Q60,-260 150,0 H90 Q50,-140 0,-150 Q-50,-140 -90,0Z"/>'
            '<rect x="-70" y="-300" width="140" height="20"/><rect x="-36" y="-640" width="72" height="16"/></g>')


def easel(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-80,0 L-10,-520 M80,0 L10,-520 M0,0 L0,-480" fill="none" stroke="#8a5a30" stroke-width="16"/>'
            '<rect x="-120" y="-480" width="240" height="280" fill="#ece4cc"/><path d="M-90,-300 Q-20,-420 40,-330 Q80,-260 100,-380" fill="none" stroke="#5a8a6a" stroke-width="12"/>'
            '<rect x="-130" y="-210" width="260" height="20" fill="#8a5a30"/></g>')


def qmark(x, y, s=1.0, op=1.0):
    return (f'<text x="{x}" y="{y}" font-size="{150 * s:.0f}" font-weight="bold" font-family="DejaVu Sans" fill="#f4e6b0" stroke="#0d0f15" '
            f'stroke-width="7" opacity="{op:.2f}" text-anchor="middle">?</text>')


# 0 louvre: the palace at night; a man in a white smock walks past the dark windows with something under his arm
def _louvre(ts, t):
    x = 60 + ts * 180
    return human(x, 2240, 1.2, t, "carry", hold="painting", look=(1, 0), hat=True, **THIEF)


SCENES["louvre"] = dict(bg=sky("#0a0e22", "#3a4466") + stars(9601, 40, 700) + moon(1120, 300, 70) + louvre(1900),
                        mid=f'<rect x="-20" y="1900" width="1390" height="520" fill="#8a7e6a" {OUT}/>' + "".join(f'<path d="M-20,{yy} H1370" stroke="#6a604e" stroke-width="5"/>' for yy in range(1960, 2400, 70)),
                        fg=gaslamp(150, 2420, 1.3) + gaslamp(1220, 2420, 1.3),
                        glow=glow(150, 1610, 200, "#f3d58a", .45) + glow(1220, 1610, 200, "#f3d58a", .45) + glow(1120, 300, 230, "#ebe6d0", .25),
                        actor=dict(box=(0, 1500, 1350, 2400), fn=_louvre), focus=[.5, .72])


# 1-2 gallery: the thief walks up to the portrait, glances around, lifts it off its hooks and carries it away
PX, PY = 860, 1600
LIFT = 5.1


def _gallery(ts, t):
    o = ""
    if ts < LIFT + .8:
        o += portrait(PX, PY, 1.0)
    else:
        o += hooks(PX, PY, 1.0)
    if ts < 3.0:
        x = -80 + ts * 200
        o += human(x, 2300, 1.6, t, "walk", look=(1, 0), **THIEF)
    elif ts < LIFT:
        lk = (sn(t * 2.2), 0)
        o += human(520, 2300, 1.6, t, "stand", look=lk, flip=sn(t * 2.2) < -.6, **THIEF)
    elif ts < LIFT + .9:
        o += human(520, 2300, 1.6, t, "reach", look=(1, -1), expr="grin", **THIEF)
    else:
        x = 520 + (ts - LIFT - .9) * 220
        o += human(x, 2300, 1.6, t, "carry", hold="painting", look=(1, 0), expr="grin", **THIEF)
    return o


SCENES["gallery"] = dict(bg=gallery_wall() + hooks(PX, PY, 1.0),
                         mid=f'<rect x="-10" y="2030" width="1370" height="380" fill="#5a3a26" {OUT}/>' + "".join(f'<path d="M{x},2030 L{x - 120},2400" stroke="#3a2418" stroke-width="5"/>' for x in range(0, 1500, 150)),
                         fg="", glow=glow(PX, 900, 500, "#ffe8b0", .2),
                         actor=dict(box=(0, 1300, 1350, 2400), fn=_gallery), focus=[.5, .7], fog=False)


# 3 hooks: next morning a painter at his easel looks up and finds only four iron hooks
def _hooks(ts, t):
    shock = ts > 1.2
    return human(420, 2300, 1.55, t, "scared" if shock else "stand", flip=False, look=(1, -1), expr="shocked" if shock else "calm",
                 coat="#4a5a7a", pants="#2a2a34", hair="#5a3a22", beard="#5a3a22", skin="#ecc8a0", hat=True)


SCENES["hooks"] = dict(bg=gallery_wall() + hooks(675, 1000, 1.1),
                       mid=f'<rect x="-10" y="2030" width="1370" height="380" fill="#5a3a26" {OUT}/>' + easel(930, 2330, 1.3),
                       fg="", glow=glow(675, 1000, 420, "#ffe8b0", .25),
                       actor=dict(box=(120, 1400, 760, 2400), fn=_hooks), focus=[.5, .62], fog=False)


# 4 police: a gendarme blows his whistle and questions a young artist on a Paris street; question marks hang in the air
def _police(ts, t):
    o = human(330, 2280, 1.45, t, "point", hold="whistle", look=(1, 0), expr="shocked", **COP)
    o += human(960, 2280, 1.4, t, "scared" if ts > 1.4 else "stand", flip=True, look=(-1, 0), expr="scared",
               coat="#2a2a30", pants="#4a4a52", hair="#14141a", shirt="#e8e4da", skin="#d8b08a")
    for i, (qx, qy) in enumerate(((650, 1520), (820, 1420), (520, 1380))):
        op = cl((ts - .4 - i * .5) / .5)
        if op > 0:
            o += qmark(qx + sn(t * 2 + i) * 14, qy + sn(t * 1.5 + i) * 10, 1.0, op)
    return o


SCENES["police"] = dict(bg=sky("#2a2a44", "#b89a8a") + eiffel(1000, 1850, 1.25, "#2a2a40")
                        + "".join(f'<rect x="{x}" y="{1850 - h}" width="200" height="{h}" fill="#4a4250" stroke="#0d0f15" stroke-width="6"/>' for x, h in ((-40, 700), (160, 560), (1180, 640))),
                        mid=f'<rect x="-20" y="1850" width="1390" height="560" fill="#6a6252" {OUT}/>' + "".join(f'<path d="M-20,{yy} H1370" stroke="#544c40" stroke-width="5"/>' for yy in range(1910, 2400, 60)),
                        fg=gaslamp(80, 2420, 1.2),
                        glow=glow(80, 1650, 200, "#f3d58a", .4),
                        actor=dict(box=(80, 1240, 1300, 2400), fn=_police), focus=[.45, .72])


# 5 crowd: visitors queue behind a rope to stare at the empty patch of wall
def _crowd(ts, t):
    o = human(430, 2320, 1.35, t, "point", look=(1, -1), expr="shocked", coat="#6a3a5a", pants="#6a3a5a", skirt="#6a3a5a", hair="#3a2418", longhair=True)
    o += human(860, 2320, 1.35, t, "stand", look=(sn(t * 1.3), -1), hat=True, coat="#2a2a30", pants="#3a3a44", hair="#8a8a90", mustache="#8a8a90")
    return o


SCENES["crowd"] = dict(bg=gallery_wall() + hooks(675, 900, 1.0),
                       mid=f'<rect x="-10" y="2030" width="1370" height="380" fill="#5a3a26" {OUT}/>'
                       + "".join(person(x, 2120, .95, coat=c, hat=h, back=True) for x, c, h in ((120, "#3a4a6a", True), (1230, "#5a4a3a", False), (330, "#4a5a3a", False), (1040, "#6a2e2e", True))),
                       fg=f'<path d="M-20,1960 Q340,2060 675,1960 Q1010,2060 1370,1960" fill="none" stroke="#0d0f15" stroke-width="26"/><path d="M-20,1960 Q340,2060 675,1960 Q1010,2060 1370,1960" fill="none" stroke="#a8303a" stroke-width="14"/>'
                          + "".join(f'<rect x="{x - 14}" y="1940" width="28" height="460" fill="#c9a24a" {OUT}/>' for x in (40, 675, 1310)),
                       glow=glow(675, 900, 400, "#ffe8b0", .2),
                       actor=dict(box=(150, 1400, 1200, 2400), fn=_crowd), focus=[.5, .6], fog=False)


# 6 trunk: in a small attic room the thief lifts the lid of his trunk; the hidden portrait glows inside
def _trunk(ts, t):
    a = cl(ts / 1.6) * 100
    o = (f'<g {OUT}><rect x="420" y="2000" width="560" height="300" fill="#6a4a2c"/><path d="M420,2080 H980 M420,2220 H980" stroke="#3a2614" stroke-width="12"/>'
         f'<rect x="440" y="1990" width="520" height="40" fill="#2a1c10"/></g>')
    if a > 20:
        o += glow(700, 1980, 320, "#ffd88a", .5 * cl((a - 20) / 60))
        o += f'<g transform="translate(700,1990) scale(1,-.35)">{portrait(0, 0, 1.2)}</g>'
    o += (f'<g transform="translate(420,2000) rotate({-a:.1f})" {OUT}><rect x="0" y="-90" width="560" height="90" rx="20" fill="#7a5632"/>'
          '<path d="M20,-70 H540" stroke="#3a2614" stroke-width="10"/></g>')
    o += human(1110, 2320, 1.4, t, "reach" if a > 60 else "stand", flip=True, look=(-1, 1), expr="grin", **THIEF)
    return o


SCENES["trunk"] = dict(bg='<rect width="1350" height="2400" fill="#8a7a62"/>' + "".join(f'<path d="M{x},0 V2400" stroke="#7a6a52" stroke-width="26"/>' for x in range(60, 1400, 140))
                       + f'<path d="M-20,-20 L1370,-20 L1370,500 L-20,1100Z" fill="#4a3a2c" {OUT}/>'
                       + f'<circle cx="300" cy="1300" r="150" fill="#1a2440" {OUT}/><path d="M160,1360 L200,1240 L260,1290 L300,1180 L360,1300 L440,1260 L440,1450 H160Z" fill="#0c1020"/>'
                       + f'<path d="M300,1150 V1450 M150,1300 H450" stroke="#2a1c10" stroke-width="14"/><circle cx="300" cy="1300" r="150" fill="none" stroke="#2a1c10" stroke-width="20"/>',
                       mid=f'<rect x="-10" y="2200" width="1370" height="210" fill="#5a3a26" {OUT}/>',
                       fg='<rect x="-20" y="1870" width="200" height="30" fill="#5a3a22" stroke="#0d0f15" stroke-width="6"/><rect x="40" y="1780" width="30" height="90" fill="#ece4cc" stroke="#0d0f15" stroke-width="5"/>'
                          + '<path d="M55,1780 q-12,-30 0,-50 q12,20 0,50Z" fill="#ffd060" stroke="#0d0f15" stroke-width="4"/>',
                       glow=glow(55, 1740, 200, "#ffd060", .4),
                       actor=dict(box=(380, 1560, 1350, 2400), fn=_trunk), focus=[.5, .72], fog=False)


# 7-8 florence: dusk in Florence; the thief proudly shows the portrait in front of an art dealer's shop; two policemen stride in
CAUGHT = 3.6


def _florence(ts, t):
    o = ""
    if ts < CAUGHT:
        o += human(420, 2300, 1.5, t, "stand", hold="painting", look=(1, 0), expr="grin", **THIEF)
    else:
        o += portrait(250, 2200, .62, glow_=cl((ts - CAUGHT - 3) / 2))
        o += human(470, 2300, 1.5, t, "scared", look=(1, 0), expr="shocked", **THIEF)
    k = cl((ts - CAUGHT + .8) / 1.6)
    for i, cx in enumerate((1450, 1760)):
        x = cx - k * (620 + i * 10)
        if x < 1460:
            o += human(x, 2300, 1.45, t + i * .5, "walk" if k < 1 else "point", flip=True, look=(-1, 0), **COP)
    return o


SCENES["florence"] = dict(bg=sky("#2a2244", "#d08a5a") + f'<g {OUT}><path d="M400,1500 V1300 Q560,1060 720,1300 V1500Z" fill="#b85a3a"/><rect x="540" y="1040" width="40" height="80" fill="#d8cca8"/>'
                          + '<rect x="880" y="1000" width="110" height="500" fill="#d8cca8"/><path d="M870,1000 h130 v-30 h-130Z" fill="#b85a3a"/>'
                          + '<rect x="-20" y="1300" width="420" height="220" fill="#c8a882"/><rect x="720" y="1320" width="700" height="200" fill="#c8a882"/></g>',
                          mid=f'<rect x="-20" y="1520" width="1390" height="900" fill="#d8c09a" {OUT}/>'
                          + f'<rect x="600" y="1600" width="700" height="520" fill="#8a5a3a" {OUT}/><rect x="660" y="1760" width="300" height="300" fill="#f3d58a" {OUT}/>'
                          + f'<rect x="1020" y="1760" width="200" height="360" fill="#3a2418" {OUT}/><rect x="640" y="1630" width="620" height="90" fill="#2a3a2a" {OUT}/>'
                          + '<text x="950" y="1700" font-size="64" font-family="DejaVu Serif" font-weight="bold" fill="#e8d8a8" text-anchor="middle">ARTE</text>'
                          + f'<rect x="-20" y="2120" width="1390" height="300" fill="#8a7e6a" {OUT}/>',
                          fg="", glow=glow(810, 1900, 300, "#f3d58a", .35),
                          actor=dict(box=(60, 1450, 1350, 2400), fn=_florence), focus=[.4, .72])
