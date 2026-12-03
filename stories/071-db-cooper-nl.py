"""Scenes for 071-db-cooper. Animated: the man in the suit (human rig; jumper() rig for the fall and parachute), flight attendant, searchers, the boy-less family finder."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
DAN = dict(coat="#2a2f3c", pants="#2a2f3c", hair="#2a1e16", skin="#e2c29a")


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def case(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-60" y="0" width="120" height="80" rx="8" fill="#3a2a1e"/>'
            '<path d="M-22,0 v-22 h44 v22" fill="none"/></g>')


def jet(x, y, s=1.0, stairs=False, lights="#ffd98a"):
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    g += '<path d="M330,-70 L480,-300 L560,-300 L500,-60Z" fill="#9aa4b4"/><path d="M-560,10 Q-540,-80 -380,-90 L460,-90 L560,-40 L460,60 L-420,70 Q-540,60 -560,10Z" fill="#c4ccd8"/>'
    g += '<path d="M-540,-10 H520" stroke="#a83a30" stroke-width="22" fill="none"/>'
    g += "".join(f'<rect x="{k}" y="-60" width="34" height="42" rx="14" fill="{lights}"/>' for k in range(-390, 300, 70))
    g += '<path d="M-60,30 L220,200 L300,200 L130,30Z" fill="#8a94a6"/><ellipse cx="380" cy="-100" rx="90" ry="36" fill="#7a8496"/>'
    if stairs:
        g += '<path d="M320,60 L470,250 L540,240 L420,56Z" fill="#6a7486"/>' + "".join(f'<path d="M{345 + k * 28},{90 + k * 36} h62" stroke-width="6"/>' for k in range(5))
    return g + '</g>'


# 1. the man in the suit walks across the apron to the plane
SCENES["board"] = dict(
    bg=sky("#0a1020", "#3a4660") + clouds(7101) + pineline(1560, "#101a20", 7102, 200, 360, 100) + jet(700, 1520, 1.0),
    mid=ground(1700, "#2c313c", 7103, False) + '<path d="M0,2150 L1350,2100" stroke="#c8a84a" stroke-width="14" fill="none"/>',
    fg='', glow=glow(700, 1470, 500, "#ffd98a", .15),
    actor=dict(box=(0, 1200, 1350, 2400), fn=lambda ts, t: human(220 + ts * 100, 2240, 1.8, t, "walk", look=(1, 0), hold="case", **DAN)),
)


# 2. in the cabin seat he calmly opens the case for the flight attendant
def cabin_bg():
    s = '<rect width="1350" height="2400" fill="#3a3440"/><rect width="1350" height="560" fill="#2a2630"/>'
    for x in (110, 520, 930):
        s += f'<g {OUT}><rect x="{x}" y="700" width="300" height="420" rx="140" fill="#10182a"/><rect x="{x + 22}" y="722" width="256" height="376" rx="120" fill="#1d2a48"/></g>'
        s += f'<circle cx="{x + 90}" cy="860" r="5" fill="#fff"/><circle cx="{x + 190}" cy="960" r="4" fill="#fff"/>'
    return s + f'<rect x="-20" y="1900" width="1390" height="520" fill="#2e2428" {OUT}/>'


def seat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT} fill="#7a3a34"><rect x="-190" y="-620" width="170" height="560" rx="60"/>'
            '<rect x="-190" y="-150" width="380" height="110" rx="40"/><rect x="-120" y="-50" width="60" height="150" fill="#3a3d49"/></g>')


def table():
    return f'<g {OUT} fill="#5a4a3a"><rect x="725" y="1900" width="60" height="360"/><rect x="560" y="1885" width="390" height="36" rx="10"/></g>'


def bombcase(t):
    blink = "#ff4a3a" if (t * 2) % 1 < .5 else "#6a1a14"
    return (f'<g {OUT}><path d="M620,1810 L640,1650 L900,1650 L880,1810Z" fill="#3a2a1e"/><rect x="610" y="1800" width="290" height="90" fill="#3a2a1e"/>'
            + "".join(f'<rect x="{660 + k * 44}" y="1690" width="34" height="110" rx="14" fill="#b8382c"/>' for k in range(4))
            + f'<path d="M670,1695 Q740,1620 790,1695 T890,1740" fill="none" stroke="#e8c84a" stroke-width="7"/><circle cx="855" cy="1840" r="18" fill="{blink}"/></g>')


SCENES["seat"] = dict(
    bg=cabin_bg(), mid=seat(250, 2150, 1.5) + table(), fg='', glow=glow(675, 300, 600, "#ffd98a", .2),
    actor=dict(box=(0, 1000, 1350, 2400),
               fn=lambda ts, t: human(300, 2200, 1.9, t, "stand", look=(1, 0), **DAN) + bombcase(t)
               + human(1070, 2240, 1.9, t, "stand" if ts < 1.0 else "scared", coat="#2a5a8a", pants="#e2c29a", skirt="#2a5a8a", hair="#a8602a", longhair=True, flip=True, look=(1, 0))),
)


# 3. Seattle: passengers leave, parachutes and money bags are brought to him
def _tarmac(ts, t):
    pas = "".join(human(560 - i * 150 - ts * 130, 1900, 1.0, t + i * .7, "walk", flip=True, coat=c, hair=h)
                  for i, (c, h) in enumerate((("#4a6a4a", "#17181d"), ("#8a6a3a", "#6a4a2a"), ("#5a4a7a", "#aaa4a0"))))
    x = 1450 - ease(ts / 3.2) * 560
    bag = (f'<g {OUT} fill="#c8a868"><path d="M{x - 190},2140 q-30,80 10,130 h110 q40,-50 0,-130 q-20,-24 -60,-24 t-60,24Z"/></g>'
           f'<text x="{x - 125}" y="2232" font-size="80" font-weight="bold" fill="#2a4a2a" text-anchor="middle">$</text>')
    return pas + human(x, 2280, 1.6, t, "walk" if ts < 3.2 else "stand", flip=True, coat="#3a4a5a", hat=True, look=(1, 0)) + bag


SCENES["tarmac"] = dict(
    bg=sky("#101828", "#4a4a68") + stars(7121, 30, 600)
    + "".join(f'<rect x="{x}" y="{1300 - h}" width="110" height="{h}" fill="#141c2e" {OUT}/>' + window(x + 30, 1340 - h, 46, 46) for x, h in ((40, 320), (170, 460), (1060, 380), (1200, 260)))
    + '<g stroke="#0d0f15" stroke-width="6" fill="#3a4458"><path d="M670,1300 L690,820 L720,820 L740,1300Z"/><ellipse cx="705" cy="800" rx="120" ry="40"/><path d="M702,760 V600" fill="none"/></g>'
    + jet(760, 1520, .9),
    mid=ground(1700, "#2c313c", 7123, False), fg='', glow=glow(760, 1480, 450, "#ffd98a", .18),
    actor=dict(box=(0, 1350, 1350, 2400), fn=_tarmac),
)


# 4. rear stairs open over the stormy night; he leaps
def _stairs(ts, t):
    plane = jet(560 - ts * 20, 760 + sn(t * 2.3) * 14, 1.0, stairs=True)
    if ts < 1.6:
        return plane + jumper(1040 - ts * 20, 900 + ts * ts * 20, .55, t * .3)
    u = ts - 1.6
    return plane + jumper(1010 + sn(u * 2) * 40, 960 + min(900, u * u * 90 + u * 110), .55 + min(.6, u * .18), t)


SCENES["stairs"] = dict(
    bg=sky("#05070f", "#26304a") + clouds(7131, "#10162a", 12, 2100) + pineline(2420, "#060c10", 7132, 200, 420, 90),
    mid='', fg='', glow='', actor=dict(box=(0, 300, 1350, 2400), fn=_stairs),
)


# 5. search teams comb the dark woods with lanterns
SCENES["search"] = dict(
    bg=sky("#0a1018", "#2c3c46") + pineline(1500, "#14242a", 7141, 400, 700) + pineline(1780, "#0e1c1e", 7142, 500, 800, 190),
    mid=ground(1800, "#1c2a22", 7143),
    fg=pine(60, 2440, 1100, "#060e0e") + pine(1310, 2440, 1000, "#060e0e") + grass(2330, "#0e1a14"),
    glow='',
    actor=dict(box=(0, 1300, 1350, 2400),
               fn=lambda ts, t: human(180 + ts * 60, 2150, 1.45, t, "walk", coat="#6a4a2a", hat=True, hold="lantern", look=(1, 0))
               + human(1160 - ts * 55, 2250, 1.65, t + .9, "walk", flip=True, coat="#3a5a4a", hat=True, hold="lantern", look=(1, 0))),
)


# 6. years later, bundles of old bills in the river sand
def bills(x, y, rot, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT}><path d="M-130,-60 L110,-70 L130,50 L90,66 L60,48 L20,70 L-124,60Z" fill="#8a9a6a"/>'
            '<ellipse cx="0" cy="-4" rx="40" ry="34" fill="#aab888" stroke-width="4"/><text x="0" y="10" font-size="40" font-weight="bold" fill="#33452a" stroke="none" text-anchor="middle">20</text>'
            '<path d="M-84,-64 L-78,62" stroke="#b8603a" stroke-width="14" fill="none"/></g>')


SCENES["money"] = dict(
    bg=sky("#2a3050", "#c8906a") + pineline(1200, "#1c2c30", 7151, 220, 420, 100) + waves(1230, "#2c5068", 7152, 4, 18),
    mid=ground(1640, "#a8906a", 7153),
    fg=grass(2360, "#4a5a34", 7154, 14), glow=glow(850, 1900, 330, "#ffe9a8", .25),
    actor=dict(box=(0, 1000, 1350, 2400),
               fn=lambda ts, t: human(330, 2120, 1.6, t, "stand" if ts < 1.0 else "point", coat="#a83a30", pants="#3a4a6a", look=(1, 1), expr="shocked" if ts > 1.0 else "calm")
               + bills(830, 2060, -12, 1.1) + bills(990, 2160, 18) + bills(760, 2210, 6, .9)
               + f'<path d="M640,2120 Q850,{2000 + sn(t) * 4:.0f} 1140,2150 Q1160,2290 900,2290 Q660,2290 640,2200Z" fill="#a8906a" stroke="none" opacity=".35"/>'),
)

# 7. a parachute drifts down into the endless forest: did he make it?
SCENES["chute"] = dict(
    bg=sky("#080c1a", "#34486a") + stars(7161, 60, 900) + moon(1020, 380, 150) + pineline(1900, "#14242c", 7162, 300, 520, 90),
    mid=pineline(2180, "#0c181c", 7163, 360, 640, 120), fg=pineline(2460, "#060e10", 7164, 300, 520, 160) + fog(1900, 400, "#a8bcd0", .3), glow='',
    actor=dict(box=(100, 100, 1250, 2200), fn=lambda ts, t: jumper(560 + sn(t * .8) * 70, 1000 + ts * 90, .95, t, chute=1.0)),
)
