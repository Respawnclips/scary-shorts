"""Scenes for 094-borley-rectory (Borley, Essex, England; built 1862, nun seen 28 July 1900, fire 27 February 1939).
Animated: the ghost nun (new nun() rig: glide / bow / look / reach), the rector, the sisters and a later resident (human rig),
swinging bells, writing that scrawls itself, flames."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
BRICK = "#8a3e2e"


def rectory(x, y, s=1.0, lit="#f3c555", dark="#2a2430", wins_lit=(1, 4)):
    """Big Victorian red-brick rectory: two gables, tall chimneys, eight windows. Window k centre is returned by rect_win()."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    for cx in (-300, 250):
        o += f'<rect x="{cx - 30}" y="-1020" width="70" height="260" fill="#6a2e22"/><rect x="{cx - 40}" y="-1040" width="90" height="30" fill="#4a2018"/>'
    o += f'<rect x="-460" y="-760" width="920" height="760" fill="{BRICK}"/>'
    o += '<path d="M-500,-740 L-300,-980 L-100,-740Z M60,-740 L260,-1000 L470,-740Z" fill="#7a3426"/><path d="M-100,-760 H60 V-840 H-100Z" fill="#3a2a2e"/>'
    o += '<path d="M-520,-730 L-300,-1000 L-80,-730 M40,-730 L260,-1020 L490,-730" fill="none" stroke="#2a1e22" stroke-width="26"/>'
    o += "".join(f'<path d="M-460,{yy} H460" stroke="#0d0f15" stroke-width="2" opacity=".35"/>' for yy in range(-700, 0, 60))
    for k, (wx, wy) in enumerate(_WINS):
        col = lit if k in wins_lit else dark
        o += (f'<path d="M{wx - 55},{wy + 90} V{wy - 50} Q{wx},{wy - 110} {wx + 55},{wy - 50} V{wy + 90}Z" fill="{col}"/>'
              f'<path d="M{wx},{wy - 85} V{wy + 90} M{wx - 55},{wy + 10} H{wx + 55}" fill="none" stroke-width="6"/>')
    o += '<path d="M-80,0 V-230 Q0,-300 80,-230 V0Z" fill="#3a2418"/><rect x="-120" y="-260" width="240" height="30" fill="#6a2e22"/>'
    return o + '</g>'


_WINS = [(-330, -560), (-150, -560), (130, -560), (330, -560), (-330, -250), (-200, -250), (200, -250), (330, -250)]


def flames(x, y, w, h, t, seed=0, n=9):
    r = random.Random(seed); o = ""
    for i in range(n):
        fx = x + (i + .5) * w / n + r.uniform(-15, 15)
        fh = h * (.55 + .45 * abs(sn(t * (3 + r.random() * 2) + i)))
        fw = w / n * 1.3
        for col, k in (("#e8402a", 1.0), ("#ff9a3a", .7), ("#ffe07a", .4)):
            o += (f'<path d="M{fx - fw * k / 2:.0f},{y} Q{fx - fw * k / 2:.0f},{y - fh * k * .5:.0f} {fx + sn(t * 4 + i) * 14 * k:.0f},{y - fh * k:.0f} '
                  f'Q{fx + fw * k / 2:.0f},{y - fh * k * .5:.0f} {fx + fw * k / 2:.0f},{y}Z" fill="{col}" stroke="{"#0d0f15" if k == 1 else "none"}" stroke-width="5"/>')
    return o


RECTOR = dict(coat="#1c1c24", pants="#1c1c24", hair="#8a8a90", beard="#8a8a90", shirt="#f0f0f0", hat=True)


# 0 house: the rectory at night; a dark figure drifts past the gate
def _house(ts, t):
    x = 220 + ts * 110
    return nun(x, 2260, 1.1, t, "glide", alpha=.55 + .1 * sn(t * 2))


SCENES["house"] = dict(bg=sky("#060a1a", "#2a3450") + stars(9401, 50, 900) + moon(1100, 330, 80) + rectory(675, 1960, 1.05, wins_lit=(4,)) + treeline(1980, "#141e22", 9401, 200, 420),
                       mid=ground(1960, "#1e2a20", 9402, pebbles=False),
                       fg=f'<path d="M-20,2330 H1370" stroke="#0d0f15" stroke-width="34"/><path d="M-20,2330 H1370" stroke="#3a3430" stroke-width="20"/>'
                          + "".join(f'<path d="M{x},2380 V2150 l20,-40 l20,40 V2380" fill="#3a3430" stroke="#0d0f15" stroke-width="6"/>' for x in range(-10, 1400, 90)),
                       glow=glow(1100, 330, 300, "#ebe6d0", .25) + glow(340, 1700, 200, "#f3c555", .3),
                       actor=dict(box=(60, 1600, 1100, 2300), fn=_house), focus=[.5, .5])


# 1 built: the Reverend walks up to his brand-new house with a lantern at dusk
def _built(ts, t):
    x = 1250 - ts * 170
    return human(max(x, 900), 2200, 1.5, t, "walk" if x > 900 else "stand", flip=True, hold="lantern", look=(-1, -.5), **RECTOR)


SCENES["built"] = dict(bg=sky("#2a2440", "#c88a5a") + clouds(9403, "#3a2a40", 4, 600, .6) + rectory(560, 1950, 1.0, wins_lit=(0, 1, 2, 3, 4, 5, 6, 7)),
                       mid=ground(1950, "#3a4a2a", 9404) + road(1950, "#8a7a5a", 560, 80, 600),
                       fg=bare_tree(1290, 2420, 1300, "#1a1414", 9405) + bush(80, 2330, 1.6, "#1e2a1a"),
                       glow=glow(560, 1500, 600, "#ffd27a", .2),
                       actor=dict(box=(650, 1400, 1350, 2260), fn=_built), focus=[.6, .65])


# 2 legend: the nun among old ruined arches and graves lifts her head; her eyes glow
def _legend(ts, t):
    m = "bow" if ts < 1.4 else "look"
    return nun(675, 2150, 2.0, t, m, look=(sn(t * .8), 0), alpha=.82)


SCENES["legend"] = dict(bg=sky("#0a0e1e", "#3a4058") + moon(675, 420, 120)
                        + "".join(f'<path d="M{x},1900 V900 Q{x + 160},640 {x + 320},900 V1900 H{x + 250} V960 Q{x + 160},800 {x + 70},960 V1900Z" fill="#4a4a52" stroke="#0d0f15" stroke-width="7"/>' for x in (-200, 1080)),
                        mid=ground(1900, "#1e2420", 9406) + gravestone(260, 1990, 1.1) + gravestone(1080, 2010, 1.0),
                        fg=gravestone(150, 2350, 1.4) + gravestone(1210, 2380, 1.5) + grass(2380, "#141a16", 9407),
                        glow=glow(675, 420, 400, "#ebe6d0", .3) + glow(675, 1500, 400, "#bfe8ff", .25),
                        actor=dict(box=(300, 1050, 1050, 2200), fn=_legend), focus=[.5, .6])


# 3-4 lawn: four sisters on the lawn at twilight watch the nun glide along her path, head bowed
def _lawn(ts, t):
    x = 380 + (ts * 90) % 700
    n = nun(x, 1700, .95, t, "glide" if ts < 3.2 else "bow", alpha=.75)
    girls = ""
    for i, (gx, col) in enumerate(((330, "#5a7aa8"), (560, "#a85a6a"), (800, "#6a9a6a"), (1030, "#c8a85a"))):
        sc = ts > .9 + i * .25
        girls += human(gx, 2260, 1.05, t + i * .7, "scared" if sc else "stand", back=False, look=(0, -1), expr="shocked" if sc else "calm",
                       coat=col, pants=col, skirt=col, hair=("#6a3a1e", "#d8b45a", "#3a2418", "#8a5a2a")[i])
    return n + girls


SCENES["lawn"] = dict(bg=sky("#1e2244", "#a8708a") + stars(9408, 20, 500) + rectory(675, 1560, .6, wins_lit=(1, 5)) + treeline(1580, "#1a2228", 9409, 150, 330),
                      mid=f'<path d="M-20,1560 Q675,1520 1370,1580 V2420 H-20Z" fill="#3a5032" {OUT}/><path d="M-20,1730 Q675,1640 1370,1720 L1370,1780 Q675,1700 -20,1790Z" fill="#8a7a5a" {OUT}/>',
                      fg=grass(2390, "#24341f", 9410),
                      glow=glow(675, 1550, 500, "#bfe8ff", .18),
                      actor=dict(box=(150, 1150, 1300, 2300), fn=_lawn), focus=[.5, .62])


# 5-6 inside: the row of servants' bells rings by itself; then writing scrawls across the wall
def _inside(ts, t):
    o = ""
    for i in range(6):
        bx = 230 + i * 180
        ring = ts < 4.0 and (sn(t * 3 + i * 1.7) > .2)
        a = sn(t * 22 + i) * 26 if ring else 0
        o += (f'<g transform="translate({bx},560) rotate({a:.1f})" {OUT}><path d="M0,0 V60" stroke-width="8"/>'
              f'<path d="M-50,150 Q-50,60 0,56 Q50,60 50,150Z" fill="#c9a24a"/><circle cx="0" cy="158" r="14" fill="#8a6a2a"/></g>')
        if ring:
            o += f'<path d="M{bx - 70},500 q-20,40 0,80 M{bx + 70},500 q20,40 0,80" fill="none" stroke="#f4f0e4" stroke-width="7" opacity=".7"/>'
    k = cl((ts - 3.0) / 2.4)
    if k > 0:
        L = 1400
        for j, (wd, yy) in enumerate((("please", 860), ("help me", 1040))):
            kk = cl(k * 2 - j)
            o += (f'<text x="{620 + j * 90}" y="{yy}" font-size="160" font-family="DejaVu Serif" font-style="italic" fill="none" stroke="#3a1a14" stroke-width="8" '
                  f'stroke-dasharray="{L}" stroke-dashoffset="{L * (1 - kk):.0f}" text-anchor="middle" transform="rotate(-6 675 950)">{wd}</text>')
    woman = human(950, 2250, 1.5, t, "scared" if ts > 1.2 else "stand", hold="lantern" if ts <= 1.2 else None, flip=True, look=(-1, -1),
                  expr="shocked" if ts > 1.2 else "calm", coat="#6a5a7a", pants="#3a3448", skirt="#6a5a7a", hair="#3a2418")
    return o + woman


SCENES["inside"] = dict(bg='<rect width="1350" height="2400" fill="#a89a7a"/>' + "".join(f'<path d="M{x},0 V2400" stroke="#968a6a" stroke-width="40"/>' for x in range(60, 1400, 160))
                        + f'<rect x="120" y="470" width="1110" height="50" fill="#5a3a24" {OUT}/>' + '<rect x="-20" y="1500" width="1390" height="920" fill="#5a3a28"/>'
                        + f'<rect x="-20" y="1460" width="1390" height="50" fill="#3a2418" {OUT}/>' + f'<path d="M80,2420 V1600 H460 V2420" fill="#3a2418" {OUT}/>',
                        mid=f'<rect x="-20" y="2240" width="1390" height="180" fill="#4a2e1e" {OUT}/>',
                        fg="", glow=glow(675, 900, 600, "#ffd8a0", .15),
                        actor=dict(box=(120, 440, 1250, 2300), fn=_inside), focus=[.5, .4], fog=False)


# 7-9 fire: the rectory burns; a pale nun watches from an upstairs window, then turns her eyes to us
S = 1.3
HX, HY = 675, 2280
_wx, _wy = HX + 130 * S, HY - 560 * S


def _fire(ts, t):
    a = cl((ts - 2.4) / 1.4)
    o = ""
    if a > 0:
        clip = (f'<defs><clipPath id="c94w"><path d="M{_wx - 55 * S:.0f},{_wy + 90 * S:.0f} V{_wy - 50 * S:.0f} Q{_wx:.0f},{_wy - 110 * S:.0f} {_wx + 55 * S:.0f},{_wy - 50 * S:.0f} V{_wy + 90 * S:.0f}Z"/></clipPath></defs>')
        o += clip + f'<g clip-path="url(#c94w)"><g opacity="{a:.2f}">' + nun(_wx, _wy + 330, .72, t, "look" if ts > 5 else "bow", look=(0, .3), alpha=.95) + '</g></g>'
        o += f'<path d="M{_wx:.0f},{_wy - 85 * S:.0f} V{_wy + 90 * S:.0f} M{_wx - 55 * S:.0f},{_wy + 10 * S:.0f} H{_wx + 55 * S:.0f}" stroke="#0d0f15" stroke-width="8"/>'
    o += flames(HX - 480 * S, HY - 760 * S, 960 * S, 380, t, 3, 10)
    o += flames(HX - 480 * S, HY, 960 * S, 300 + 60 * sn(t), t + 1, 4, 9)
    for i in range(10):
        u = (t * .4 + i / 10) % 1
        o += f'<circle cx="{200 + i * 100 + sn(t + i) * 40:.0f}" cy="{1000 - u * 800:.0f}" r="{40 + u * 90:.0f}" fill="#2a2228" opacity="{(1 - u) * .5:.2f}" stroke="none"/>'
    for i in range(14):
        u = (t * .7 + i / 14) % 1
        o += f'<circle cx="{150 + (i * 97) % 1050 + sn(t * 2 + i) * 30:.0f}" cy="{1800 - u * 1300:.0f}" r="6" fill="#ffb040" opacity="{1 - u:.2f}" stroke="none"/>'
    return o


_house_burn = rectory(HX, HY, S, lit="#ff8a2a", dark="#ff6a1a", wins_lit=(0, 1, 3, 4, 5, 6, 7))
SCENES["fire"] = dict(bg=sky("#1a0a0e", "#8a3a1e") + _house_burn,
                      mid=ground(HY, "#2a1a14", 9411),
                      fg=bare_tree(60, 2420, 1200, "#140a0a", 9412) + grass(2390, "#1a120e", 9413),
                      glow=glow(675, 1500, 800, "#ff6a2a", .4),
                      actor=dict(box=(0, 300, 1350, 2400), fn=_fire), focus=[.62, .62])
