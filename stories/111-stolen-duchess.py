"""Scenes for 111-stolen-duchess (Gainsborough's Duchess, stolen 1876 by Adam Worth, returned 1901).
Animated: the auctioneer and buyer, the visitor, the thief (climbs in, cuts, walks off, guards his trunk, hands it back)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))

WORTH = dict(coat="#23232e", pants="#1a1a22", hair="#3a2416", mustache="#3a2416", shirt="#e8e4da", hat=True)


def room(wall, floor="#4a3226", y=1780, stripes=True):
    o = f'<rect width="1350" height="2400" fill="{wall}"/>'
    if stripes:
        for x in range(40, 1350, 120):
            o += f'<path d="M{x},0 V{y}" stroke="#000" stroke-width="22" opacity=".12"/>'
    o += f'<rect x="-20" y="{y - 40}" width="1390" height="44" fill="#3a2418" {OUT}/><rect x="-20" y="{y}" width="1390" height="{2420 - y}" fill="{floor}" {OUT}/>'
    for x in range(-400, 1800, 220):
        o += f'<path d="M{675 + (x - 675) * .45:.0f},{y} L{x},2420" stroke="#1a100c" stroke-width="5" opacity=".6"/>'
    return o


def gaslamp(x, y):
    return (glow(x, y, 300, "#ffc66a", .5) + f'<g {OUT}><path d="M{x},{y + 90} V{y + 30}" stroke="#8a6a1e" stroke-width="14"/>'
            f'<path d="M{x - 34},{y - 40} h68 l-14,70 h-40Z" fill="#ffe29a"/><path d="M{x - 42},{y - 40} h84 l-42,-34Z" fill="#8a6a1e"/></g>')


def easel(x, y):
    return f'<path d="M{x - 170},{y} L{x - 40},{y - 700} M{x + 170},{y} L{x + 40},{y - 700} M{x},{y - 700} L{x},{y - 40}" stroke="#6a4424" stroke-width="30" fill="none"/>'


def _auction(ts, t):
    o = easel(675, 1800) + duchess_portrait(675, 1150, 1.0, t=t)
    o += human(1110, 2100, 1.9, t, "wave" if (ts % 3) > 1.8 else "point", coat="#4a2c22", hair="#d8d2c0", shirt="#e8e4da", flip=True, look=(1, 0), expr="grin")
    o += human(230, 2250, 2.0, t, "wave" if ts > 1.6 else "stand", coat="#2a3a5a", hat=True, mustache="#6a4a2a", look=(1, -.5), expr="grin" if ts > 2 else "calm")
    if ts > 2.6:
        for i in range(12):
            v = (t * .5 + i / 12) % 1
            cx, cy = 300 + (i * 83) % 760, 500 + v * 1100
            o += f'<circle cx="{cx}" cy="{cy:.0f}" r="26" fill="#e8c04a" stroke="#0d0f15" stroke-width="5"/><text x="{cx}" y="{cy + 12:.0f}" font-size="34" text-anchor="middle" fill="#6a4a10">£</text>'
    return o


SCENES["auction"] = dict(bg=room("#5a2a34") + gaslamp(190, 650) + gaslamp(1160, 650), mid="", glow="", fg="",
                         actor=dict(box=(0, 400, 1350, 2400), fn=_auction), focus=[.5, .48], fog=False)


def _crowdback(x, y, s, coat, hat=True):
    return person(x, y, s, coat=coat, back=True, hat=hat)


def _gallery(ts, t):
    u = cl(ts / 2.8)
    o = human(100 + 300 * u, 2130, 1.9, t, "walk" if u < 1 else "stand", coat="#6a5a3a", hat=True, look=(1, -.8), expr="calm" if u < 1 else "shocked")
    o += human(1110, 2110, 1.8, t + 1.3, "point" if ts > 3.4 else "stand", flip=True, coat="#5a2a5a", skirt="#5a2a5a", longhair=True, hair="#6a3a1a", look=(1, -.6), expr="grin")
    return o


SCENES["gallery"] = dict(bg=room("#24423a") + duchess_portrait(675, 1010, 1.15) + gaslamp(200, 700) + gaslamp(1150, 700),
                         mid=_crowdback(760, 2120, 1.6, "#2a2a3a"), glow="",
                         fg=_crowdback(330, 2520, 2.2, "#3a2430") + _crowdback(1000, 2540, 2.3, "#22303a", False)
                         + '<path d="M40,1960 Q675,2060 1310,1960" fill="none" stroke="#8a2a30" stroke-width="30"/>',
                         actor=dict(box=(0, 1000, 1350, 2250), fn=_gallery), focus=[.45, .55], fog=False)


def _climb(ts, t):
    u = ease((ts - .4) / 2.0)
    o = ""
    if u < 1:
        o += f'<g transform="translate({1010 - 120 * u:.0f},{1560 + 460 * u ** 3 - 160 * sn(math.pi * u):.0f}) rotate({-24 * (1 - u):.1f})">' + human(0, 0, 1.55, t, "reach", flip=True, look=(1, 0), **WORTH) + '</g>'
    else:
        x = 890 - 130 * max(0, ts - 2.5)
        o += human(max(560, x), 2020, 1.55, t, "walk" if x > 560 else "stand", flip=True, look=(sn(t * 2.4), 0), expr="grin", **WORTH)
    return o


def _window_open():
    return ('<rect x="800" y="780" width="430" height="820" fill="#1a2c58" stroke="#3a2418" stroke-width="46"/>'
            + moon(1110, 930, 60) + f'<path d="M1227,780 l110,60 v720 l-110,40Z" fill="#3a5080" opacity=".8" {OUT}/>'
            '<path d="M760,780 Q900,900 800,1200 Q880,1400 780,1640 L730,780Z" fill="#7a2a34" stroke="#0d0f15" stroke-width="6"/>')


SCENES["climb"] = dict(bg=room("#141c2e", "#1e1a22") + _window_open() + duchess_portrait(330, 1150, .85)
                       + '<path d="M820,1600 L1200,1600 L1100,2400 L520,2400Z" fill="#8fb0ff" opacity=".12"/>',
                       mid="", glow="", fg="", actor=dict(box=(250, 800, 1350, 2150), fn=_climb), focus=[.62, .58], fog=False)


def _cut(ts, t):
    u = ease((ts - .4) / 2.2)
    cut = ts > 2.7
    o = duchess_portrait(675, 1080, 1.25, cut=cut, t=t)
    if not cut:
        # the knife traces the canvas edge
        per = [(455, 785), (895, 785), (895, 1375), (455, 1375), (455, 785)]
        k = u * 4; i = min(3, int(k)); fr = k - i
        kx = per[i][0] + (per[i + 1][0] - per[i][0]) * fr; ky = per[i][1] + (per[i + 1][1] - per[i][1]) * fr
        pts = per[:i + 1] + [(kx, ky)]
        o += '<path d="M' + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts) + '" fill="none" stroke="#fff4c0" stroke-width="10"/>'
        o += (f'<path d="M{kx - 140:.0f},{ky + 420:.0f} L{kx - 30:.0f},{ky + 90:.0f}" stroke="#23232e" stroke-width="56" fill="none"/>'
              f'<g transform="translate({kx:.0f},{ky:.0f}) rotate(-18)" {OUT}><path d="M0,0 L-18,70 L4,72Z" fill="#e4ebf5"/><rect x="-22" y="66" width="28" height="60" fill="#5a3a22"/></g>'
              f'<circle cx="{kx - 24:.0f}" cy="{ky + 104:.0f}" r="34" fill="#e2c29a" stroke="#0d0f15" stroke-width="6"/>')
        o += human(250, 2260, 1.9, t, "stand", look=(1, -1), **WORTH)
    else:
        x = 360 + 200 * (ts - 2.7)
        o += human(x, 2260, 1.9, t, "walk", look=(1, 0), expr="grin", **WORTH)
        o += f'<g transform="translate({x + 90:.0f},1900) rotate({-28 + sn(t * 5) * 4:.1f})" {OUT}><rect x="-150" y="-36" width="300" height="72" rx="30" fill="#d8ccaa"/><ellipse cx="150" cy="0" rx="22" ry="36" fill="#8a7a5a"/><path d="M-20,-36 v72" stroke="#8a2a30" stroke-width="14"/></g>'
    return o


SCENES["cut"] = dict(bg=room("#141c2e", "#1e1a22") + glow(675, 1080, 520, "#ffcf80", .28), mid="", glow="", fg="",
                     actor=dict(box=(0, 700, 1350, 2400), fn=_cut), focus=[.45, .55], fog=False)


def _street(seed=5):
    o = sky("#141830", "#5a5a7a") + moon(1080, 420, 80)
    o += hotel(200, 1760, .95, seed=3, rows=8, cols=4) + hotel(1180, 1760, 1.05, wall="#4a3a48", seed=9, rows=7, cols=4)
    o += f'<rect x="-20" y="1760" width="1390" height="660" fill="#3a3a48" {OUT}/>'
    for yy in range(1860, 2400, 110):
        o += f'<path d="M-20,{yy} H1370" stroke="#22222e" stroke-width="6"/>'
    return o


def _napoleon(ts, t):
    stop = ts > 2.6
    x = 250 + 170 * min(ts, 2.6)
    o = human(x, 2200, 2.15, t, "stand" if stop else "walk", look=(0, 0) if stop else (1, 0), expr="grin", hold=None, **WORTH)
    if ts > 3.0:
        u = ease((ts - 3.0) / .6)
        o += (f'<g transform="translate({x},{1200 - 40 * u}) scale({u:.2f})" stroke="#0d0f15" stroke-width="7"><path d="M-130,30 L-156,-110 L-66,-40 L0,-140 L66,-40 L156,-110 L130,30Z" fill="#e8c04a"/>'
              '<circle cy="-20" r="20" fill="#c8303a"/></g>')
    return o


SCENES["napoleon"] = dict(bg=_street(), mid=f'<path d="M1110,2100 V1150" stroke="#14161b" stroke-width="26"/>' + gaslamp(1110, 1060), glow="", fg="",
                          actor=dict(box=(0, 900, 1350, 2350), fn=_napoleon), focus=[.5, .58])


def _trunk(ts, t):
    op = ease((ts - 1.2) / 1.0)
    o = human(300, 2210, 2.0, t, "reach" if .5 < ts < 1.8 else "stand", look=(1, .8), expr="grin" if op > .9 else "calm",
              coat="#4a2c3a", pants="#1a1a22", hair="#3a2416", mustache="#3a2416", shirt="#e8e4da")
    o += f'<g {OUT}><path d="M560,1800 h640 v380 h-640Z" fill="#6a4424"/><path d="M620,1800 v380 M1140,1800 v380" stroke="#c89a32" stroke-width="28"/>'
    if op > .05:
        o += f'<rect x="580" y="{1800 - 330 * op:.0f}" width="600" height="{330 * op:.0f}" fill="#4a2e18"/><rect x="590" y="1780" width="580" height="50" fill="#1a1014"/>'
    else:
        o += '<path d="M550,1800 Q880,1690 1210,1800Z" fill="#7a5030"/>'
    o += '<rect x="848" y="1880" width="64" height="76" fill="#e8c04a"/></g>'
    if op > .3:
        o += glow(880, 1640, 420 * op, "#ffe29a", .55) + duchess_portrait(880, 1780 - 260 * op, .62, frame=False, t=t)
        o += sparkle(700, 1420, 30, t, 0) + sparkle(1080, 1500, 24, t, 2)
        o += f'<path d="M560,1800 h640 v380 h-640Z" fill="#6a4424" {OUT}/><path d="M620,1800 v380 M1140,1800 v380" stroke="#c89a32" stroke-width="28"/><rect x="848" y="1880" width="64" height="76" fill="#e8c04a" {OUT}/>'
    return o


SCENES["trunk"] = dict(bg=room("#3a2c48") + window(140, 640, 300, 420, "#1c2a54") + gaslamp(1180, 700), mid="", glow="", fg="",
                       actor=dict(box=(0, 900, 1350, 2400), fn=_trunk), focus=[.55, .62], fog=False)


def _chicago_bg():
    o = room("#6a5a3a", "#3a2a22")
    o += '<rect x="330" y="420" width="690" height="720" fill="#8fb4d8" stroke="#3a2418" stroke-width="44"/>'
    for i, (x, h) in enumerate(((350, 420), (480, 560), (600, 330), (730, 500), (860, 390))):
        o += f'<rect x="{x}" y="{1120 - h}" width="140" height="{h}" fill="#{["5a6478", "4a5468", "6a6070"][i % 3]}" stroke="#0d0f15" stroke-width="5"/>'
        for yy in range(1140 - h, 1100, 70):
            o += f'<path d="M{x + 24},{yy} h24 M{x + 84},{yy} h24" stroke="#f3d77a" stroke-width="22"/>'
    o += '<path d="M675,420 V1140" stroke="#3a2418" stroke-width="26"/>'
    o += '<text x="675" y="330" font-size="90" font-weight="bold" fill="#f4ecd8" text-anchor="middle">CHICAGO 1901</text>'
    return o


def _chicago(ts, t):
    u = ease((ts - 1.0) / 1.6)
    given = ts > 2.8
    o = human(270, 2210, 2.0, t, "stand" if given else "reach", coat="#23232e", pants="#1a1a22", hair="#a8a8b0", mustache="#a8a8b0", shirt="#e8e4da", look=(1, 0))
    o += human(1080, 2210, 2.0, t + .7, "stand" if not given else "cheer", flip=True, coat="#5a4a2a", hat=True, beard="#6a5a4a", look=(1, 0), expr="grin" if given else "calm")
    px = 480 + 330 * u
    if not given:
        o += f'<g transform="translate({px:.0f},1700)" {OUT}><rect x="-130" y="-36" width="260" height="72" rx="30" fill="#d8ccaa"/><ellipse cx="130" cy="0" rx="22" ry="36" fill="#8a7a5a"/><path d="M-10,-36 v72" stroke="#8a2a30" stroke-width="14"/></g>'
    else:
        v = ease((ts - 2.8) / .8)
        o += f'<g transform="translate(675,1500) scale({.3 + .7 * v:.2f})">' + duchess_portrait(0, 0, .85, frame=False, t=t) + '</g>'
        o += sparkle(430, 1250, 34, t, 0) + sparkle(930, 1320, 28, t, 1.7) + sparkle(900, 1700, 22, t, 3)
    return o


SCENES["chicago"] = dict(bg=_chicago_bg(), mid="", glow="", fg="", actor=dict(box=(0, 1000, 1350, 2400), fn=_chicago), focus=[.5, .6], fog=False)
