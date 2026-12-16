"""Scenes for 110-yule-cat (Jolakotturinn, Iceland). Animated: the giant Yule Cat (walks, sits, peers, pounces),
a farmer at the window, a woman handing out socks, a lazy man who gets a fright and runs."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def mountains(y=1500, col="#35456a", cap="#dce6f4"):
    o = f'<path d="M-40,{y} L220,{y - 420} L420,{y - 190} L700,{y - 520} L960,{y - 160} L1160,{y - 360} L1400,{y} Z" fill="{col}" {OUT}/>'
    for px, py, w in ((220, y - 420, 90), (700, y - 520, 120), (1160, y - 360, 80)):
        o += f'<path d="M{px},{py} L{px + w},{py + w} L{px + w * .4:.0f},{py + w * .7:.0f} L{px},{py + w * 1.05:.0f} L{px - w * .5:.0f},{py + w * .7:.0f} L{px - w},{py + w}Z" fill="{cap}" {OUT}/>'
    return o


def night(seed, mx=1080, my=380, aurora=True):
    o = sky("#081030", "#34527a") + stars(seed, 90, 1100)
    if aurora:
        o += ('<path d="M-20,560 Q300,300 660,520 T1370,380" fill="none" stroke="#4fe0a0" stroke-width="90" opacity=".22"/>'
              '<path d="M-20,660 Q340,440 700,610 T1370,500" fill="none" stroke="#7a8ae8" stroke-width="60" opacity=".18"/>')
    return o + moon(mx, my, 95)


def _village(ts, t):
    o = snow_particles(t, 60, 4)
    o += yulecat(120 + 105 * ts, 2040, 1.55, t, "walk" if ts < 4.2 else "sit", look=(sn(t * .9), .5), meow=ease((ts - 4.6) / .5))
    return o


SCENES["village"] = dict(bg=night(11) + mountains(1520) + snow(1500),
                         mid=farmhouse(1120, 1760, .62) + farmhouse(200, 1680, .48),
                         fg=snow(2090) + farmhouse(330, 2300, .8, wall="#7a5a4a"), glow="",
                         actor=dict(box=(0, 600, 1350, 2200), fn=_village), focus=[.55, .6])


def _prowl(ts, t):
    o = yulecat(1200 - 110 * ts, 2140, 1.3, t, "walk", flip=True, look=(1 if sn(t * .7) > 0 else .2, .6))
    return o + snow_particles(t, 80, 9)


def _prints(x0, x1, y):
    return "".join(f'<ellipse cx="{x0 + i * 105}" cy="{y + (i % 2) * 34}" rx="34" ry="18" fill="#93a8c8"/>' for i in range(int((x1 - x0) / 105)))


SCENES["prowl"] = dict(bg=night(21, 260, 400) + mountains(1600, "#2a3858") + snow(1580),
                       mid=farmhouse(260, 1800, .55) + farmhouse(760, 1740, .42) + farmhouse(1150, 1830, .6) + snow(1980),
                       fg=fence(2400, "#3a2c22", 230), glow="", actor=dict(box=(0, 1000, 1350, 2320), fn=_prowl), focus=[.55, .66])


def room(wall="#6a4a3a", floor="#4a3326", y=1800):
    o = f'<rect width="1350" height="2400" fill="{wall}"/>'
    for x in range(60, 1350, 150):
        o += f'<path d="M{x},0 V{y}" stroke="#2a1c14" stroke-width="5" opacity=".45"/>'
    o += f'<rect x="-20" y="{y}" width="1390" height="{2400 - y + 20}" fill="{floor}" {OUT}/>'
    for yy in range(y + 110, 2400, 140):
        o += f'<path d="M-20,{yy} H1370" stroke="#2a1c14" stroke-width="5" opacity=".6"/>'
    return o


def _cat_window(ts, t):
    u = ease(ts / 1.8)
    return yulecat(675, 1560 - 660 * u, 2.3, t, "head", look=(sn(t * 1.5), .5), meow=.5 * ease((ts - 6) / .5))


def _farmer(ts, t):
    scared = ts > 1.7
    return human(360, 2300, 2.1, t, "scared" if scared else "stand", coat="#3a5a7a", beard="#6a3a22", hair="#6a3a22",
                 look=(.7, -.8), expr="shocked" if scared else "calm")


def _window_actor(ts, t):
    # cat drawn first so the frame in fg can crop it
    return _cat_window(ts, t)


def window_wall():
    wall = "#5a3c30"
    o = (f'<path d="M-20,-20 H1370 V2420 H-20Z M240,520 V1420 H1110 V520Z" fill="{wall}" fill-rule="evenodd" {OUT}/>'
         f'<rect x="214" y="494" width="922" height="952" fill="none" stroke="#3a2418" stroke-width="56"/>'
         '<path d="M675,520 V1420 M240,1130 H1110" stroke="#3a2418" stroke-width="30"/>'
         '<rect x="170" y="1446" width="1010" height="50" fill="#4a3020" stroke="#0d0f15" stroke-width="6"/>')
    o += f'<rect x="-20" y="1960" width="1390" height="460" fill="#3e2a20" {OUT}/>'
    return o


def _window_fg(ts, t):
    return window_wall() + human(400, 2380, 1.9, t, "scared" if ts > 1.7 else "stand", coat="#3a5a7a", beard="#6a3a22", hair="#6a3a22",
                                 look=(.7, -.8), expr="shocked" if ts > 1.7 else "calm") \
        + lantern(1180, 1380, 2.0) + glow(1180, 1380, 300, "#ffc060", .35)


SCENES["window"] = dict(bg=sky("#0a1434", "#2c4670") + stars(31, 50, 1300) + snow(1360),
                        mid="", glow="", fg="",
                        actor=dict(box=(0, 0, 1350, 2400), fn=lambda ts, t: _cat_window(ts, t) + snow_particles(t, 40, 12) + _window_fg(ts, t)),
                        focus=[.5, .4], fog=False)


def socks(x, y, s=1.0, rot=0.0):
    o = f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s})" {OUT}>'
    for dx in (-44, 20):
        o += (f'<path d="M{dx},-70 h46 v72 q34,6 36,34 q-4,28 -40,22 q-44,-8 -42,-48Z" fill="#c8303a"/>'
              f'<path d="M{dx},-70 h46 v22 h-46Z" fill="#f4f0e4" stroke-width="4"/>')
    return o + '</g>'


def _socks(ts, t):
    got = ts > 1.8
    o = human(330, 2230, 2.1, t, "stand" if got else "reach", coat="#7a3a5a", skirt="#4a2a4a", longhair=True, hair="#c89a4a", look=(1, 0), expr="grin")
    o += human(1000, 2230, 2.15, t, "cheer" if ts > 2.3 else "stand", coat="#3a6a5a", hair="#2a1c14", look=(-1, 0), expr="grin", flip=False)
    u = ease((ts - .8) / 1.1)
    sx, sy = 620 + 200 * u, 1700 - 140 * sn(math.pi * u)
    if ts > 2.3:
        sx, sy = 1000, 1010 + sn(t * 6) * 30
    o += socks(sx, sy, 1.7, sn(t * 4) * 10)
    if got:
        for i in range(8):
            a = i * .785 + t
            o += f'<circle cx="{sx + math.cos(a) * 190:.0f}" cy="{sy + sn(a) * 150:.0f}" r="{9 + 5 * sn(t * 6 + i):.0f}" fill="#fff4b0"/>'
    return o


def _cozy(extra=""):
    return (room() + window(120, 560, 320, 380, "#243a64") + glow(1120, 1500, 520, "#ff9a3a", .45)
            + f'<rect x="930" y="1300" width="420" height="500" fill="#6a6460" {OUT}/><rect x="990" y="1480" width="300" height="320" fill="#1a1012" {OUT}/>' + extra)


SCENES["socks"] = dict(bg=_cozy(), mid=campfire(1140, 1770, .9, 0), glow="", fg="",
                       actor=dict(box=(0, 700, 1350, 2400), fn=_socks), focus=[.55, .6], fog=False)


def _chair(x, y):
    return (f'<g {OUT}><rect x="{x - 210}" y="{y - 560}" width="110" height="560" rx="30" fill="#5a3020"/>'
            f'<rect x="{x - 170}" y="{y - 210}" width="340" height="80" rx="20" fill="#7a4228"/>'
            f'<path d="M{x - 140},{y - 130} V{y} M{x + 140},{y - 130} V{y}" stroke="#5a3020" stroke-width="40"/></g>')


def _lazy(ts, t):
    wake = ts > 2.0
    o = yulecat(1000, 860, .9, t, "head", look=(-1, .8), meow=ease((ts - 2.6) / .4)) if ts > 1.2 else ""
    o += '<path d="M780,620 h440 v480 h-440Z M1000,620 v480 M780,860 h440" fill="none" stroke="#3a2418" stroke-width="34"/>'
    o += _chair(560, 2200)
    if not wake:
        o += human(590, 2180, 2.0, t * .25, "stand", coat="#6a6a4a", hair="#8a5a2a", mask=None, look=(0, 1))
        o += (f'<path d="M420,1860 Q590,1800 760,1860 L790,2200 Q590,2240 390,2200Z" fill="#8a3a3a" {OUT}/>'
              '<path d="M420,1960 H770 M410,2070 H780 M520,1840 L510,2215 M660,1840 L672,2215" fill="none" stroke="#c89a6a" stroke-width="12"/>')
        o += '<path d="M550,1420 q40,26 80,0" fill="none" stroke="#0d0f15" stroke-width="10"/>'
        for i in range(3):
            v = (t * .5 + i / 3) % 1
            o += f'<text x="{700 + v * 160:.0f}" y="{1360 - v * 300:.0f}" font-size="{60 + v * 60:.0f}" font-weight="bold" fill="#dfe8ff" opacity="{1 - v:.2f}">z</text>'
    else:
        o += human(590, 2180, 2.0, t, "scared", coat="#6a6a4a", hair="#8a5a2a", look=(1, -1), expr="shocked")
    return o


SCENES["lazy"] = dict(bg=room("#54403a") + '<rect x="780" y="620" width="440" height="480" fill="#1c2e58" stroke="#3a2418" stroke-width="56"/>'
                      + glow(200, 1500, 500, "#ff9a3a", .3), mid="", glow="", fg="",
                      actor=dict(box=(0, 450, 1350, 2400), fn=_lazy), focus=[.55, .5], fog=False)


def _turkey(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><ellipse cx="0" cy="24" rx="110" ry="26" fill="#d8dce6"/>'
            '<path d="M-78,16 Q-70,-66 0,-66 Q70,-66 78,16Z" fill="#b0662a"/><path d="M60,-30 l50,-36 M-60,-30 l-50,-36" stroke="#b0662a" stroke-width="24"/>'
            '<circle cx="116" cy="-70" r="14" fill="#f4eee0"/><circle cx="-116" cy="-70" r="14" fill="#f4eee0"/></g>')


def _chase(ts, t):
    x = 520 + 115 * ts
    o = yulecat(x - 470, 2160, 1.35, t, "pounce" if ts > 1.2 else "walk", look=(1, .3), meow=.4 + .6 * abs(sn(t * 3)))
    o += human(x + 200, 2180, 1.35, t, "run", coat="#6a6a4a", hair="#8a5a2a", look=(-1, 0), expr="scared", hold=None)
    o += _turkey(x + 330, 1650 + sn(t * 9) * 26, 1.0)
    return o + snow_particles(t, 80, 15, 300, -600)


SCENES["chase"] = dict(bg=night(41, 1100, 360) + mountains(1640, "#2a3858") + snow(1620),
                       mid=farmhouse(200, 1840, .55) + snow(2040), glow="", fg="",
                       actor=dict(box=(0, 900, 1350, 2350), fn=_chase), focus=[.55, .65])


def _end(ts, t):
    o = yulecat(675, 2040, 2.3, t, "sit", look=(sn(t * .9), .2), meow=ease((ts - 2.2) / .4) * ease((4.2 - ts) / .4))
    return o + snow_particles(t, 70, 19)


SCENES["end"] = dict(bg=night(51, 675, 640, False) + glow(675, 640, 520, "#cfe0ff", .35) + mountains(1900, "#263452") + snow(1900),
                     mid=farmhouse(130, 2000, .4) + farmhouse(1230, 2000, .4), glow="", fg=snow(2180),
                     actor=dict(box=(0, 500, 1350, 2250), fn=_end), focus=[.55, .52])
