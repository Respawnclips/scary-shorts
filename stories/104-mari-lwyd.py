"""Scenes for 104-mari-lwyd (the Mari Lwyd, South Wales midwinter custom).
Animated: the Mari Lwyd horse skull (walks, snaps, ribbons), the singing party and the household."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
M1 = dict(coat="#5a3a2a", pants="#2a2a34", hair="#8a3f22", hat=True)
M2 = dict(coat="#2f5a4a", pants="#22252d", hair="#e8e4da", beard="#e8e4da")
M3 = dict(coat="#7c2f2b", pants="#22252d", hair="#17181d", skirt="#4a3a6a", longhair=True)
HOME = dict(coat="#3a5a8a", pants="#2a2a34", hair="#5a3a22", shirt="#f4f4f6")


def cottage(x, y, s=1.0, lit="#f3c555", wall="#c8c2b4"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="120" y="-560" width="70" height="140" fill="#6a5a50"/>'
            f'<rect x="-260" y="-340" width="520" height="340" fill="{wall}"/><path d="M-310,-320 L0,-540 L310,-320Z" fill="#3a3442"/>'
            f'<path d="M-270,-346 L0,-538 L270,-346" fill="none" stroke="#eef2f8" stroke-width="22"/>'
            f'<rect x="-52" y="-200" width="104" height="200" fill="#5a2a20"/><circle cx="30" cy="-100" r="9" fill="#e8c04a"/>'
            f'<rect x="-205" y="-230" width="100" height="100" fill="{lit}"/><path d="M-155,-230 v100 M-205,-180 h100" stroke-width="7"/>'
            f'<rect x="108" y="-230" width="100" height="100" fill="{lit}"/><path d="M158,-230 v100 M108,-180 h100" stroke-width="7"/></g>'
            + glow(x - 155 * s, y - 180 * s, 180 * s, "#ffb45a", .4) + glow(x + 158 * s, y - 180 * s, 180 * s, "#ffb45a", .4))


def wreath(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="40" fill="none" stroke="#2f6a44" stroke-width="22"/><circle cx="0" cy="40" r="12" fill="#c8303a"/><circle cx="-34" cy="-18" r="8" fill="#c8303a"/><circle cx="34" cy="-18" r="8" fill="#c8303a"/></g>'


VILLAGE = (sky("#0b1230", "#3c4c74") + stars(104, 60, 800) + moon(1040, 380, 80)
           + '<path d="M-20,1500 Q300,1220 640,1420 Q960,1200 1370,1380 L1370,1900 L-20,1900Z" fill="#8494b4" stroke="#0d0f15" stroke-width="6"/>'
           + cottage(250, 1700, .8) + cottage(1110, 1660, .7) + snow(1700))


def _knock(ts, t):
    # the horse comes up to a door and lifts its head towards it
    u = cl(ts / 2.6)
    x = 180 + 330 * u
    o = mari(x, 2150, 1.3, t, "walk" if u < 1 else "stand", tilt=-6, look=(1, 0))
    o += notes(330, 1500, t, 4, "#ffe08a", 200, 300)
    return o + snow_particles(t, 60, 104, 130, -40)


SCENES["knock"] = dict(bg=VILLAGE + cottage(960, 2120, 1.55), mid="", fg="", glow="",
                       actor=dict(box=(0, 0, 1350, 2400), fn=_knock), focus=[.55, .7])


def _skull(ts, t):
    o = mari(600 + sn(t * .7) * 20, 2900, 2.3, t, "stand", tilt=sn(t * 1.1) * 10 - 4, look=(sn(t * .9), sn(t * .6) * .5))
    return o + snow_particles(t, 55, 105, 120, -30)


SCENES["skull"] = dict(bg=sky("#070b20", "#2c3a62") + stars(105, 80, 1400) + moon(300, 520, 150) + treeline(2250, "#141c30", 104),
                       mid="", fg="", glow="", actor=dict(box=(0, 0, 1350, 2400), fn=_skull), focus=[.55, .66], fog=False)


def _party(ts, t):
    d = 34 * ts
    o = human(130 + d, 2120, 1.2, t, "walk", hold="lantern", **M1)
    o += human(340 + d, 2150, 1.25, t + .4, "walk", **M3)
    o += human(540 + d, 2110, 1.15, t + .8, "walk", **M2)
    o += mari(890 + d, 2180, 1.15, t, "walk")
    o += notes(380 + d, 1540, t, 6, "#ffe08a", 260, 340)
    return o + snow_particles(t, 60, 106, 130, -40)


SCENES["party"] = dict(bg=VILLAGE + cottage(680, 1760, .6), mid="", fg="", glow="",
                       actor=dict(box=(0, 900, 1350, 2400), fn=_party), focus=[.55, .72])


def _sing(ts, t):
    o = mari(720, 2180, 1.2, t, "stand", tilt=-4)
    o += human(170, 2190, 1.4, t, "sing", **M1) + human(390, 2220, 1.45, t + .7, "sing", **M3)
    o += notes(230, 1540, t, 6, "#ffe08a", 500, 420, 1.2) + notes(400, 1600, t, 5, "#9ff0e0", 400, 380, 1.0, seed=3)
    return o + snow_particles(t, 45, 107, 120, -30)


def _doorway(open_=False):
    o = sky("#0e1430", "#2a3458") + f'<g {OUT}><rect x="560" y="300" width="810" height="1900" fill="#b8b2a6"/>'
    o += '<path d="M560,560 h810 M560,860 h810 M760,300 v260 M980,560 v300 M640,860 v240" fill="none" stroke="#948e84" stroke-width="8"/>'
    o += '<rect x="900" y="1180" width="380" height="990" fill="#5a2a20"/><path d="M990,1180 v990 M1090,1180 v990 M1180,1180 v990" fill="none" stroke="#3a1a14" stroke-width="7"/>'
    o += '<circle cx="940" cy="1660" r="24" fill="#e8c04a"/><rect x="640" y="1250" width="190" height="230" fill="#f3c555"/><path d="M735,1250 v230 M640,1365 h190" stroke-width="10"/></g>'
    return o + wreath(1090, 1340, 1.6) + snow(2150) + glow(735, 1360, 420, "#ffb45a", .5)


SCENES["sing"] = dict(bg=_doorway(), mid="", fg="", glow="", actor=dict(box=(0, 900, 1350, 2400), fn=_sing), focus=[.4, .7])


def _reply(ts, t):
    o = human(430, 2250, 2.0, t, "sing", look=(1, 0), **HOME)
    o += human(150, 2200, 1.45, t + 1, "scared" if ts > 3.2 else "stand", look=(1, 0), **M3)
    o += notes(520, 1400, t, 7, "#9ff0e0", 380, 420, 1.3)
    return o


def _window_horse(ts, t):
    return f'<g transform="translate(0,0)">{mari(1020 + sn(t * 1.2) * 26, 2000, 1.15, t, "stand", flip=True, tilt=-10, look=(1, .3))}</g>'


ROOM_BG = (f'<rect width="1350" height="2400" fill="#5a3a30"/><path d="M0,520 H1350" stroke="#3a241c" stroke-width="30"/>'
           f'<g {OUT}><rect x="0" y="2120" width="1350" height="290" fill="#6a4a30"/></g>')


def _window_scene(ts, t):
    # horse peers in through the window behind the family
    win = '<clipPath id="win104"><rect x="760" y="800" width="500" height="760"/></clipPath>'
    o = f'<defs>{win}</defs><rect x="760" y="800" width="500" height="760" fill="#16224a"/>'
    o += f'<g clip-path="url(#win104)">{_window_horse(ts, t)}{snow_particles(t, 40, 108, 130, -30)}</g>'
    o += f'<g {OUT} fill="none"><rect x="760" y="800" width="500" height="760" stroke="#3a241c" stroke-width="34"/><path d="M1010,800 v760 M760,1300 h500" stroke="#3a241c" stroke-width="20"/></g>'
    return o + _reply(ts, t)


SCENES["reply"] = dict(bg=ROOM_BG + glow(200, 900, 600, "#ffb45a", .4), mid="", fg="", glow="",
                       actor=dict(box=(0, 700, 1350, 2400), fn=_window_scene), focus=[.45, .65], fog=False)


def _inside(ts, t):
    x = 120 + 190 * min(ts, 3.6) + sn(t * 4) * 20
    o = human(min(1180, 700 + 150 * ts), 2200, 1.4, t, "run", look=(-1, 0), expr="scared", **HOME)
    o += human(1150, 2120, 1.15, t + .5, "scared", look=(-1, 0), **M3)
    o += mari(min(x, 700), 2260, 1.4, t, "charge")
    return o


def _table(x, y):
    return (f'<g {OUT}><rect x="{x - 220}" y="{y}" width="440" height="44" fill="#8a5a36"/><rect x="{x - 190}" y="{y + 44}" width="36" height="240" fill="#5a3a22"/><rect x="{x + 154}" y="{y + 44}" width="36" height="240" fill="#5a3a22"/>'
            f'<rect x="{x - 130}" y="{y - 90}" width="80" height="90" rx="10" fill="#c8a050"/><ellipse cx="{x - 90}" cy="{y - 92}" rx="44" ry="14" fill="#f4eccf"/>'
            f'<ellipse cx="{x + 90}" cy="{y - 24}" rx="90" ry="34" fill="#b0743a"/></g>')


SCENES["inside"] = dict(bg=ROOM_BG + f'<g {OUT}><rect x="140" y="760" width="420" height="480" fill="#2a1c18"/><path d="M200,1240 q60,-200 130,-90 q40,-160 100,-10 q50,-40 70,100Z" fill="#e8892a"/></g>'
                        + wreath(900, 860, 2.0) + _table(1000, 1700) + glow(350, 1150, 700, "#ff9a3a", .5),
                        mid="", fg="", glow="", actor=dict(box=(0, 900, 1350, 2400), fn=_inside), focus=[.45, .7], fog=False)


def _ask(ts, t):
    u = cl(ts / 3)
    o = mari(690, 2680 + 120 * (1 - u), 1.95, t, "stand", tilt=-8 + sn(t) * 6, look=(sn(t * .8), .2))
    o += notes(300, 1900, t, 5, "#9ff0e0", 220, 360, 1.1)
    return o + snow_particles(t, 60, 109, 140, -40)


SCENES["ask"] = dict(bg=_doorway(), mid="", fg="", glow="", actor=dict(box=(0, 0, 1350, 2400), fn=_ask), focus=[.55, .66], fog=False)
