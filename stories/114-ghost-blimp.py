"""Scenes for 114-ghost-blimp (L-8, 1942). Animated: the blimp, its two airmen, onlookers on the beach and street."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))

CAP = dict(coat="#8a6a42", pants="#4a4434", flycap="#5a3a22")


def bay(y=1500, top="#2a3a6a", bot="#f0b080", sea="#24476a"):
    return (sky(top, bot) + f'<path d="M-20,{y} Q300,{y - 180} 620,{y} Q900,{y - 130} 1370,{y - 30} V{y + 40} H-20Z" fill="#3a3a5a" {OUT}/>'
            + waves(y + 40, sea, 7, 9, 30))


def bridge(y=1500):
    o = f'<g stroke="#8a3a2e" fill="none"><path d="M250,{y} V{y - 430} M760,{y} V{y - 430}" stroke-width="26"/><path d="M-20,{y - 90} H1370" stroke-width="20"/>'
    o += f'<path d="M-20,{y - 180} Q130,{y - 200} 250,{y - 430} Q505,{y - 40} 760,{y - 430} Q930,{y - 160} 1370,{y - 140}" stroke-width="9"/></g>'
    return o


def _launch(ts, t):
    u = ease(ts / 7.0)
    o = blimp(600 + 120 * u, 1330 - 620 * u, .92, t, tilt=-6 * sn(cl(ts / 7) * math.pi))
    o += human(230, 2240, 1.55, t, "wave" if ts > 1.2 else "stand", look=(1, -1), expr="grin", **CAP)
    o += human(1110, 2250, 1.5, t + .9, "walk" if ts < 1 else "wave", flip=True, look=(1, -1), coat="#34466a", pants="#22252d", flycap="#e8e8e8")
    return o


SCENES["launch"] = dict(bg=bay(1480) + bridge(1480) + glow(1050, 1420, 500, "#ffd090", .6),
                        mid=f'<path d="M-20,1960 Q675,1890 1370,1960 V2420 H-20Z" fill="#59606e" {OUT}/><path d="M100,2080 H1250 M40,2250 H1310" stroke="#e8e2d0" stroke-width="9" stroke-dasharray="70 50"/>',
                        fg="", glow="", actor=dict(box=(0, 450, 1350, 2350), fn=_launch), focus=[.5, .55])


def _patrol(ts, t):
    o = clouds(14, "#8a9ac0", 4, 500, .55)
    bx = 300 + 70 * ts
    a = sn(t * 1.1) * 14
    o += f'<path d="M{bx - 20},1160 L{bx - 260 + a * 8},1900 L{bx + 260 + a * 8},1900Z" fill="#fff6c0" opacity=".2"/>'
    o += f'<g opacity=".8" transform="translate({900 - 55 * ts:.0f},{1920 + sn(t) * 12:.0f})"><ellipse rx="260" ry="46" fill="#0d1a2a"/><rect x="-50" y="-84" width="100" height="62" rx="16" fill="#0d1a2a"/><path d="M14,-84 V-150 h30" stroke="#0d1a2a" stroke-width="14" fill="none"/></g>'
    o += blimp(bx, 960 + 20 * sn(t * .8), .82, t)
    return o


SCENES["patrol"] = dict(bg=sky("#34508a", "#c8d8e8") + waves(1520, "#2a5478", 17, 9, 36), mid="", fg="", glow="",
                        actor=dict(box=(0, 300, 1350, 2150), fn=_patrol), focus=[.5, .55])


def _radio(ts, t):
    quiet = ts > 4.6
    o = ""
    if not quiet:
        o += human(390, 2120, 2.6, t, "reach", look=(1, .2), expr="sing" if 1 < ts < 4 else "calm", **CAP)
        o += human(1080, 2150, 2.3, t + 1, "point", coat="#34466a", pants="#22252d", flycap="#4a3018", flip=True, look=(-1, 1), expr="shocked")
        for i in range(3):
            v = (t * 1.3 + i / 3) % 1
            o += f'<path d="M{800 + 220 * v:.0f},{1420 - 90 * v:.0f} q{60 + 60 * v:.0f},{80:.0f} 0,{160 + 60 * v:.0f}" fill="none" stroke="#ffe9a8" stroke-width="12" opacity="{1 - v:.2f}"/>'
    else:
        u = ts - 4.6
        o += f'<path d="M620,1560 Q{700 + 60 * sn(u * 4):.0f},1800 {640 + 90 * sn(u * 3):.0f},1960" fill="none" stroke="#14161b" stroke-width="16"/>'
        o += f'<g transform="translate({640 + 90 * sn(u * 3):.0f},1980) rotate({20 * sn(u * 3):.0f})" {OUT}><rect x="-44" y="-20" width="88" height="120" rx="30" fill="#2a2e38"/></g>'
        o += f'<text x="660" y="1150" font-size="120" font-weight="bold" fill="#e8eef8" text-anchor="middle" opacity="{.5 + .5 * sn(t * 3):.2f}">. . .</text>'
    return o


def _gondola(open_door=False):
    o = sky("#4a6a9a", "#c8d8e8") + waves(1150, "#2a5478", 19, 3, 30)
    wall = ('<path fill-rule="evenodd" d="M-20,-20 H1370 V2420 H-20Z M90,520 h1170 v920 h-1170Z" fill="#4a505e" stroke="#0d0f15" stroke-width="10"/>'
            '<path d="M480,520 v920 M870,520 v920" stroke="#4a505e" stroke-width="44"/>')
    o += wall
    for x in range(60, 1340, 90):
        o += f'<circle cx="{x}" cy="480" r="9" fill="#2a2e38"/><circle cx="{x}" cy="1480" r="9" fill="#2a2e38"/>'
    o += f'<rect x="-20" y="2150" width="1390" height="270" fill="#2e323c" {OUT}/>'
    o += f'<g {OUT}><rect x="560" y="1540" width="400" height="300" rx="20" fill="#59616f"/><circle cx="660" cy="1660" r="62" fill="#e8e2d0"/><path d="M660,1660 l30,-38" fill="none"/><circle cx="820" cy="1760" r="26" fill="#2a2e38"/><circle cx="900" cy="1760" r="26" fill="#2a2e38"/><circle cx="870" cy="1610" r="22" fill="#d8402a"/></g>'
    return o


SCENES["radio"] = dict(bg=_gondola(), mid="", glow="", fg="", actor=dict(box=(0, 700, 1350, 2300), fn=_radio), focus=[.5, .6], fog=False)


def beach(y=1650):
    o = sky("#3a4a6a", "#c8c0c0") + waves(1250, "#3a5a78", 23, 4, 28)
    o += f'<path d="M-20,{y} Q400,{y - 70} 675,{y} T1370,{y - 40} V2420 H-20Z" fill="#c8aa7a" {OUT}/>'
    o += f'<path d="M870,{y} L1010,{y - 520} L1200,{y - 440} L1370,{y - 600} V{y}Z" fill="#8a6a50" {OUT}/>'
    return o


def _drift(ts, t):
    o = blimp(230 + 110 * ts, 760 + 55 * ts, .9, t, sag=.55, door=1, crew=False, props=False, tilt=7 + 3 * sn(t))
    o += human(250, 2180, 1.45, t, "point", coat="#7a2c2c", look=(1, -1), expr="shocked", hat=True)
    o += human(520, 2250, 1.35, t + .6, "stand", coat="#3a6a5a", skirt="#3a6a5a", longhair=True, hair="#8a4a1a", look=(1, -1), expr="scared")
    o += human(820 + 40 * ts, 2230, 1.2, t, "run" if ts > 1.5 else "stand", coat="#4a6aa8", look=(1, -1), expr="shocked")
    return o


SCENES["drift"] = dict(bg=beach(), mid="", glow="", fg=fog(1100, 500, op=.35), actor=dict(box=(0, 350, 1350, 2320), fn=_drift), focus=[.5, .48])


def house(x, y, w, h, wall, roof):
    o = f'<g {OUT}><rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{wall}"/><path d="M{x - 26},{y - h} L{x + w / 2},{y - h - 150} L{x + w + 26},{y - h}Z" fill="{roof}"/></g>'
    return o + window(x + 40, y - h + 70, 90, 110) + window(x + w - 130, y - h + 70, 90, 110, "#2a3450") + f'<rect x="{x + w / 2 - 45}" y="{y - 170}" width="90" height="170" fill="#3a2a22" {OUT}/>'


def _street(ts, t):
    u = ease(ts / 3.2)
    land = cl((ts - 3.2) / 1.0)
    o = blimp(640 + 30 * u, 700 + 850 * u, .95, t if ts < 3.2 else t * .2, sag=.4 + .6 * land, door=1, crew=False, props=False, tilt=8 * (1 - land) + 3)
    o += human(190, 2260, 1.4, t, "scared" if 2.4 < ts < 4.5 else "point", coat="#6a4a8a", look=(1, -1), expr="shocked")
    o += human(1190, 2270, 1.4, t + .5, "run" if ts < 2 else "stand", flip=True, coat="#34507a", hat=True, look=(1, -1), expr="shocked")
    return o


SCENES["street"] = dict(bg=sky("#4a5a7a", "#d0c8c0") + house(-30, 1700, 420, 420, "#a89078", "#5a3a34") + house(480, 1620, 400, 360, "#8a9aa8", "#3a3a4a")
                        + house(980, 1700, 420, 440, "#a8a080", "#4a3a2c") + f'<path d="M-20,1700 H1370 V2420 H-20Z" fill="#59606a" {OUT}/><path d="M675,1760 V2400" stroke="#e8e2d0" stroke-width="16" stroke-dasharray="90 70"/>',
                        mid="", glow="", fg="", actor=dict(box=(0, 300, 1350, 2350), fn=_street), focus=[.5, .6])


def chute(x, y):
    return (f'<g transform="translate({x},{y})" {OUT}><rect x="-70" y="-90" width="140" height="180" rx="40" fill="#8a8a5a"/><path d="M-40,-90 V90 M40,-90 V90" fill="none" stroke="#3a3a24" stroke-width="14"/>'
            '<rect x="-24" y="-20" width="48" height="40" fill="#c9a24a"/></g>')


def _cabin(ts, t):
    sw = sn(t * 1.5)
    o = f'<g transform="rotate({sw * 9:.1f},1000,520)"><rect x="888" y="520" width="370" height="920" fill="#6a7282" opacity=".25"/></g>'
    a = 34 + 28 * sn(t * 1.8)
    o += f'<g transform="translate(1262,520) skewY({a * .25:.1f}) scale({.35 + a / 140:.2f},1)" {OUT}><rect x="-390" y="0" width="390" height="920" fill="#69717f"/><rect x="-300" y="90" width="210" height="240" rx="30" fill="#bfe0ef"/><circle cx="-340" cy="520" r="22" fill="#c9a24a"/></g>'
    for i in range(3):
        o += f'<g transform="rotate({sn(t * 1.5 + i) * 4:.1f},{190 + i * 170},1540)">' + chute(190 + i * 170, 1650) + '</g>'
    o += f'<g transform="translate(560,2070) rotate({sw * 2:.1f})" {OUT}><ellipse rx="330" ry="120" fill="#e8b42a"/><ellipse rx="200" ry="54" fill="#2e323c"/></g>'
    if (t % 1.0) < .55:
        o += glow(870, 1610, 110, "#ff5a3a", .95)
    for i in range(3):
        v = (t * .9 + i / 3) % 1
        o += f'<path d="M{990 + 130 * v:.0f},{1600 - 70 * v:.0f} q{40 + 40 * v:.0f},60 0,{120 + 40 * v:.0f}" fill="none" stroke="#ffe9a8" stroke-width="10" opacity="{1 - v:.2f}"/>'
    return o


SCENES["cabin"] = dict(bg=_gondola(), mid="", glow="", fg="", actor=dict(box=(0, 420, 1350, 2250), fn=_cabin), focus=[.5, .66], fog=False)


def _end(ts, t):
    o = blimp(300 + 120 * ts, 1000 - 40 * ts, .7, t, door=1, crew=False, props=False)
    for k, (cx, cy, d) in enumerate(((200, 1100, 60), (1050, 900, -40), (700, 1420, 30))):
        o += f'<g transform="translate({cx + d * ts:.0f},{cy})" opacity=".65">' + "".join(f'<ellipse cx="{i * 90 - 180}" cy="{(i % 2) * 24}" rx="130" ry="62" fill="#55648a"/>' for i in range(5)) + '</g>'
    return o


SCENES["end"] = dict(bg=sky("#080c28", "#34467a") + stars(141, 100, 1500) + moon(980, 620, 150) + waves(1650, "#14284a", 29, 8, 32), mid="", glow="", fg="",
                     actor=dict(box=(0, 400, 1350, 1700), fn=_end), focus=[.5, .5])
