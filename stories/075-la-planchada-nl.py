"""Scenes for 075-la-planchada. Animated: the ghost nurse (human rig with new nursecap, gliding and translucent), patient, doctor, Eulalia."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
NUR = dict(coat="#eef2f6", pants="#eef2f6", skirt="#eef2f6", hair="#1c1a20", longhair=True, nursecap=True, socks="#e4e8ee")
DOC = dict(coat="#e4e0d4", pants="#2c303c", hair="#2a1c14")


def ghostly(x, y, s, t, mode="stand", op=.88, **kw):
    """The ghost nurse: floats a little above the floor with a pale halo."""
    fy = y - 34 + sn(t * 1.8) * 16
    kw = {**NUR, "skin": "#d4e0e4", **kw}
    return glow(x, fy - 230 * s, 270 * s, "#bfe8ff", .45) + f'<g opacity="{op}">' + human(x, fy, s, t, mode, **kw) + '</g>'


def ward(wall="#2c4048", floor="#3a3634", win="#16223e"):
    s = f'<rect width="1350" height="2400" fill="{wall}"/><rect y="1500" width="1350" height="360" fill="#000" opacity=".18"/>'
    for x in (140, 900):
        s += f'<path d="M{x},1150 V620 Q{x + 155},430 {x + 310},620 V1150Z" fill="{win}" {OUT}/><path d="M{x + 155},530 V1150 M{x},850 H{x + 310}" {OUT} fill="none"/>'
    return s + f'<rect x="-20" y="1850" width="1390" height="580" fill="{floor}" {OUT}/>' + "".join(f'<path d="M{x},1850 L{x * 1.7 - 470},2420" stroke="#201c1c" stroke-width="5" fill="none"/>' for x in range(0, 1400, 170))


def bed(x, y, w=720, blanket="#5a7a8a"):
    return (f'<g {OUT}><g fill="#8a8e98"><rect x="{x - 20}" y="{y - 250}" width="34" height="440"/><rect x="{x + w}" y="{y - 90}" width="34" height="280"/></g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="90" fill="#e8e4da"/><rect x="{x + 22}" y="{y - 70}" width="190" height="80" rx="36" fill="#f6f4ee"/></g>')


def sleeper(x, y, t, awake=False, blanket="#5a7a8a"):
    b = sn(t * 1.8) * 7
    blink = 1 if awake else .12
    if awake and (t % 3.1) < .12:
        blink = .12
    s = f'<g {OUT}><circle cx="{x + 130}" cy="{y - 100}" r="66" fill="#c99a74"/><path d="M{x + 64},{y - 104} q10,-84 100,-60 q-60,10 -66,70Z" fill="#2a1c16"/>'
    for ex in (118, 160):
        s += f'<ellipse cx="{x + ex}" cy="{y - 108}" rx="11" ry="{11 * blink:.1f}" fill="#fff" stroke-width="3"/><circle cx="{x + ex + 3}" cy="{y - 108}" r="{4 if blink > .5 else .5}" fill="#0d0f15" stroke="none"/>'
    s += f'<path d="M{x + 130},{y - 70} q12,6 24,0" fill="none" stroke-width="4"/>'
    s += f'<path d="M{x + 190},{y - 30} Q{x + 420},{y - 110 - b:.0f} {x + 720},{y - 40} V{y + 70} H{x + 190}Z" fill="{blanket}"/></g>'
    return s


def candle(x, y):
    return f'<g {OUT}><rect x="{x - 14}" y="{y - 90}" width="28" height="90" fill="#e8e0c8"/><path d="M{x},{y - 90} q-22,-30 0,-64 q22,34 0,64Z" fill="#ffc04a"/></g>'


# 1. the nurse glides down the corridor
def _corr_bg():
    s = '<rect width="1350" height="2400" fill="#1a2a34"/>'
    for i, (x0, y0, x1, y1) in enumerate(((120, 330, 1230, 2080), (270, 600, 1080, 1850), (400, 830, 950, 1650))):
        s += f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{("#223844", "#2a4450", "#345260")[i]}" {OUT}/>'
    s += f'<rect x="580" y="1180" width="190" height="470" fill="#0c141c" {OUT}/>'
    s += f'<path d="M-20,2420 L400,1650 H950 L1370,2420Z" fill="#4a4440" {OUT}/><path d="M200,2420 L540,1650 M520,2420 L640,1650 M830,2420 L715,1650 M1150,2420 L815,1650" fill="none" stroke="#201c1c" stroke-width="5"/>'
    return s + '<path d="M0,0 L400,830 M1350,0 L950,830" stroke="#0d0f15" stroke-width="6"/>'


SCENES["corridor"] = dict(bg=_corr_bg(), mid='', fg='', glow=glow(675, 760, 360, "#ffd98a", .3),
                          actor=dict(box=(200, 1100, 1150, 2400), fn=lambda ts, t: ghostly(675, 1850 + min(ts, 5) * 90, .85 + min(ts, 5) * .12, t, "stand", look=(sn(t * .7), 0))))


def _bedside(ts, t):
    s = bed(80, 2020) + sleeper(80, 2020, t, awake=ts > 2.5)
    x = 1250 - min(ts, 2) * 135
    s += ghostly(x, 2360, 1.65, t, "reach" if ts > 1.4 else "walk", flip=True, look=(1, .5))
    if ts > 1.4:
        gy = 1835 + sn(t * 1.8) * 16
        s += f'<g {OUT}><path d="M{x - 275},{gy:.0f} l10,80 h44 l10,-80Z" fill="#cfeaff"/></g>'
    return s


SCENES["bedside"] = dict(bg=ward(), mid=f'<g {OUT} fill="#6a4a2a"><rect x="860" y="2060" width="130" height="190"/></g>' + candle(920, 2060), fg='',
                         glow=glow(920, 1940, 260, "#ffc04a", .35), actor=dict(box=(0, 1350, 1350, 2400), fn=_bedside))


def _morning(ts, t):
    s = bed(60, 2020, blanket="#5a7a8a") + sleeper(60, 2020, t, awake=True)
    s += human(1050, 2340, 1.55, t, "point" if ts < 2.2 else "stand", flip=True, expr="shocked", look=(1, 0),
               coat="#d8e0e8", pants="#d8e0e8", skirt="#d8e0e8", hair="#6a3a22", nursecap=True)
    return s


SCENES["morning"] = dict(bg=ward("#8a9a9a", "#7a6a58", "#e8b878") + '<circle cx="295" cy="760" r="80" fill="#fff0b0"/>', mid='', fg='',
                         glow=glow(300, 900, 500, "#ffe0a0", .35), actor=dict(box=(0, 1450, 1350, 2400), fn=_morning))

SCENES["eulalia"] = dict(
    bg=ward("#9a8a6a", "#6a5644", "#a8c8e0"),
    mid=f'<g {OUT} fill="#7a5232"><rect x="820" y="1960" width="460" height="50"/><rect x="850" y="2010" width="34" height="230"/><rect x="1210" y="2010" width="34" height="230"/></g>'
    + f'<g {OUT} fill="#eef2f6"><rect x="880" y="1900" width="180" height="60"/><rect x="880" y="1850" width="180" height="50"/><path d="M1100,1960 q0,-90 100,-76 l36,40 -26,36Z" fill="#5a6270"/></g>',
    fg='', glow='',
    actor=dict(box=(0, 1350, 900, 2400), fn=lambda ts, t: human(180 + min(ts, 2.2) * 150, 2330, 1.7, t, "walk" if ts < 2.2 else "stand", expr="grin", look=(1, 0), **NUR)),
)


def _leaving(ts, t):
    s = human(780 + ts * 75, 2230, 1.35, t, "walk", hat=True, look=(1, 0), **DOC)
    s += human(930 + ts * 75, 2230, 1.28, t + .3, "walk", coat="#8a2a4a", skirt="#8a2a4a", longhair=True, hair="#6a3a1a", look=(1, 0))
    s += human(270, 2340, 1.6, t, "reach" if ts < 1.8 else "stand", expr="sad", look=(1, 0), **NUR)
    return s


SCENES["leaving"] = dict(
    bg=sky("#2a1c44", "#c0706a") + clouds(7551, "#2a1c3a")
    + f'<g {OUT} fill="#8a6a54"><rect x="-20" y="1180" width="520" height="700"/></g>' + "".join(window(x, y, 90, 130, "#f3c555") for x in (60, 270) for y in (1260, 1500)),
    mid=ground(1850, "#5a4c42", 7552), fg='', glow='', actor=dict(box=(0, 1400, 1350, 2400), fn=_leaving),
)

SCENES["garden"] = dict(
    bg=sky("#0c1222", "#303c58") + clouds(7561, "#12182a")
    + f'<g {OUT} fill="#3a3c4c"><rect x="120" y="900" width="1110" height="950"/><path d="M80,900 L675,640 L1270,900Z"/></g>'
    + "".join(window(x, y, 90, 140, "#f3c555" if (x, y) == (850, 1050) else "#141a2a") for x in (250, 450, 850, 1050) for y in (1050, 1350)),
    mid=ground(1850, "#2c3430", 7562), fg=grass(2370, "#1c2a22", 7563, 18), glow=glow(895, 1120, 200, "#f3c555", .4),
    actor=dict(box=(250, 1400, 1100, 2400), fn=lambda ts, t: human(675, 2300, 1.7, t, "stand", expr="sad", look=(0, 1), **NUR)),
)

SCENES["returns"] = dict(
    bg=_corr_bg(), mid='', fg='', glow='',
    actor=dict(box=(100, 100, 1250, 2400), fn=lambda ts, t: ghostly(675, 2440 + ts * 8, 3.5 + ts * .04, t, "stand", op=.95, expr="calm", look=(sn(t * 1.2), 0))),
)


LIFT = {"bedside": 150, "morning": 150, "eulalia": 150, "leaving": 150, "garden": 150, "returns": 230}


def _lift(name, dy):
    a = SCENES[name]["actor"]; f = a["fn"]; x0, y0, x1, y1 = a["box"]
    a["fn"] = lambda ts, t: f'<g transform="translate(0,{-dy})">{f(ts, t)}</g>'
    a["box"] = (x0, max(0, y0 - dy), x1, y1)


for _n, _d in LIFT.items():
    _lift(_n, _d)
