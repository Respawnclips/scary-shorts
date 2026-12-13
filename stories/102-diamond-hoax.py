"""Scenes for 102-diamond-hoax (The Great Diamond Hoax of 1872, San Francisco).
Animated: the two prospectors (walk, point, carry, run), the banker, the jeweler with a loupe, the investors (cheer), the geologist (walk, bow, point)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ARN = dict(coat="#8a5a32", pants="#3a3044", hair="#5a3a22", beard="#5a3a22", hat=True, skin="#d8a878")
SLK = dict(coat="#4a5a44", pants="#4a3a2a", hair="#22201e", mustache="#22201e", hat=True, skin="#e2c29a")
BANK = dict(coat="#22252d", pants="#22252d", hair="#8a8a90", shirt="#e8e4da", mustache="#8a8a90")
JEW = dict(coat="#5a2a3a", pants="#22252d", hair="#d8d8dc", beard="#d8d8dc", shirt="#e8e4da")
GEO = dict(coat="#3a6a7a", pants="#6a5a42", hair="#8a3f22", beard="#8a3f22", hat=True, skin="#e2c29a")


def room(wall="#4a3a3a", floor="#5a4030", y=1780, seed=1):
    s = f'<rect width="1350" height="{y}" fill="{wall}"/>'
    for x in range(40, 1350, 130):
        s += f'<path d="M{x},0 V{y}" stroke="#00000030" stroke-width="30"/>'
    s += f'<rect x="-10" y="{y}" width="1370" height="{2400 - y}" fill="{floor}" {OUT}/>'
    for yy in range(y + 90, 2400, 110):
        s += f'<path d="M0,{yy} H1350" stroke="#0d0f15" stroke-width="4" opacity=".5" fill="none"/>'
    return s


def counter(x, y, w, h, col="#6a4228", top="#8a5a36"):
    s = f'<g {OUT}><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/><rect x="{x - 24}" y="{y - 36}" width="{w + 48}" height="46" fill="{top}"/>'
    for px in range(x + 30, x + w - 200, 240):
        s += f'<rect x="{px}" y="{y + 60}" width="190" height="{h - 120}" fill="none"/>'
    return s + '</g>'


def lamp(x, y):
    return (f'<g {OUT}><path d="M{x},0 V{y}" fill="none"/><path d="M{x - 90},{y + 70} Q{x},{y - 60} {x + 90},{y + 70}Z" fill="#3a5a4a"/>'
            f'<ellipse cx="{x}" cy="{y + 74}" rx="54" ry="20" fill="#ffe29a"/></g>')


def cactus_land(y, seed):
    return (mesa(40, y, 460, 420) + mesa(820, y, 500, 560, "#4e3038", "#6a404a") + ground(y, "#7a5238", seed, pebbles=False)
            + saguaro(150, y + 130, 1.3) + saguaro(1220, y + 90, 1.0))


def _trek(ts, t):
    x = 180 + 300 * cl(ts / 6)
    return (human(x + 420, 2180, 1.45, t + .5, "walk", look=(1, 0), **SLK)
            + human(x, 2230, 1.55, t, "walk", look=(1, 0), **ARN)
            + gemsack(x + 130, 2060 + sn(t * 10) * 8, .9, t, open_=False))


SCENES["trek"] = dict(bg=sky("#2a1c4a", "#f08a50") + glow(675, 1500, 700, "#ffd080", .55) + f'<circle cx="675" cy="760" r="150" fill="#ffd27a" {OUT}/>',
                      mid=cactus_land(1700, 10201), fg=grass(2395, "#3a2a1c", 10202, 12), glow="",
                      actor=dict(box=(0, 1350, 1350, 2400), fn=_trek), focus=[.45, .72], fog=False)


def _bank(ts, t):
    k = cl((ts - 2.2) / .5)
    o = human(1020, 2000, 1.6, t, "stand" if ts < 2.8 else "scared", flip=True, look=(1, -.1), expr="calm" if ts < 2.8 else "shocked", **BANK)
    o += counter(720, 1760, 640, 700)
    o += human(150, 2260, 1.55, t + 1, "stand", look=(1, 0), expr="grin", **SLK)
    o += human(430, 2270, 1.65, t, "reach" if ts > 1.4 else "walk", look=(1, 0), expr="grin", **ARN)
    o += gemsack(850, 1726, 1.35, t, open_=k > .5)
    if k > .5:
        for i, (gx, gy) in enumerate(((730, 1690), (800, 1560), (900, 1520), (975, 1640), (855, 1610))):
            o += sparkle(gx, gy, 46, t, i * 1.4)
    return o


SCENES["bank"] = dict(bg=room("#3a4a44", "#4a3428", 1900) + window(120, 500, 300, 420, "#c8d8e8") + window(930, 500, 300, 420, "#c8d8e8")
                         + f'<g {OUT}><rect x="470" y="420" width="410" height="140" fill="#1d2a22"/></g><text x="675" y="520" font-size="90" font-weight="bold" fill="#e8c04a" text-anchor="middle" font-family="DejaVu Serif">BANK</text>',
                      mid=lamp(675, 700), fg="", glow=glow(675, 900, 560, "#ffe29a", .25),
                      actor=dict(box=(0, 1150, 1350, 2400), fn=_bank), focus=[.55, .68], fog=False)


def _field(ts, t):
    o = human(360, 2200, 1.65, t, "point", look=(1, 0), expr="grin", **ARN)
    o += human(160, 2300, 1.3, t + 1.7, "stand", look=(1, 0), expr="grin", **SLK)
    for i, (gx, gy) in enumerate(((820, 2040), (960, 2130), (1100, 2000), (730, 2180), (1190, 2190), (900, 1940), (1040, 2270), (860, 2250))):
        o += gem(gx, gy, 30, ("#9fe8ff", "#e8f4ff", "#ff6a7a", "#6ae89a")[i % 4], sn(i) * 20) + sparkle(gx + 20, gy - 24, 44, t, i * 1.1)
    return o


SCENES["field"] = dict(bg=sky("#070b22", "#35406a") + stars(10203, 90, 1200) + moon(1060, 430, 100) + mesa(520, 1800, 800, 760, "#3a2a44", "#4e3a58") + mesa(-80, 1800, 500, 420, "#2e2238", "#40304c"),
                       mid=ground(1800, "#4a3440", 10204, pebbles=True), fg=saguaro(1300, 2450, 1.4, "#182a22"), glow=glow(950, 2050, 450, "#bfe8ff", .3),
                       actor=dict(box=(0, 1350, 1350, 2400), fn=_field), focus=[.55, .74])


def _jeweler(ts, t):
    o = human(675, 2500, 2.5, t, "stand", look=(sn(t * 1.3) * .5, .6), expr="calm" if ts < 2.2 else "shocked", **JEW)
    o += counter(60, 2210, 1230, 520, "#4a2a30", "#2a3a5a")
    ly = 1150 + 0 * ts
    ex, ey = 712, 1490
    lx = ex + sn(t * 1.4) * 14
    o += (f'<g {OUT}><circle cx="{lx:.0f}" cy="{ey}" r="62" fill="#bfe8ff" fill-opacity=".3" stroke="#e8c04a" stroke-width="18"/>'
          f'<path d="M{lx + 46:.0f},{ey + 46} l110,120" stroke="#e8c04a" stroke-width="28" fill="none"/><circle cx="{lx + 166:.0f}" cy="{ey + 180}" r="40" fill="#e2c29a"/></g>')
    for i, (gx, c) in enumerate(((330, "#ff6a7a"), (520, "#6ae89a"), (830, "#9fe8ff"), (1010, "#e8f4ff"))):
        o += gem(gx, 2148, 48, c) + sparkle(gx + 30, 2100, 56, t, i * 1.6)
    return o


SCENES["jeweler"] = dict(bg=room("#3a2438", "#3a2a22", 2300) + f'<g {OUT} fill="#6a4a2c"><rect x="60" y="620" width="340" height="30"/><rect x="950" y="620" width="340" height="30"/></g>'
                            + gem(150, 570, 44, "#9fe8ff") + gem(290, 570, 40, "#ff6a7a") + gem(1060, 570, 40, "#6ae89a") + gem(1200, 570, 46, "#e8c04a"),
                         mid=lamp(675, 420), fg="", glow=glow(675, 1300, 600, "#ffe29a", .2),
                         actor=dict(box=(0, 1100, 1350, 2400), fn=_jeweler), focus=[.5, .55], fog=False)


def moneybag(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-80,0 Q-120,-90 -30,-130 L-46,-168 H46 L30,-130 Q120,-90 80,0Z" fill="#b8a06a"/>'
            '<path d="M-34,-128 H34" fill="none" stroke="#6a4a2c" stroke-width="10"/><text x="0" y="-38" font-size="80" font-weight="bold" fill="#2a4a2a" stroke="none" text-anchor="middle" font-family="DejaVu Sans">$</text></g>')


def _money(ts, t):
    o = ""
    for i, (x, c, h) in enumerate(((190, "#22252d", "#2a2622"), (675, "#3a2a44", "#8a8a90"), (1160, "#2a3a5a", "#5a3a22"))):
        o += human(x, 2000, 1.45, t + i * .8, "cheer" if ts > 1.2 else "stand", coat=c, pants="#22252d", hair=h, shirt="#e8e4da", mustache=h, expr="grin")
        o += tallhat(x, 2000 - 1.45 * 436 + (-abs(sn((t + i * .8) * 6)) * 38 * 1.45 if ts > 1.2 else 0), 1.3)
    o += counter(40, 1900, 1270, 600, "#4a2a22", "#3a5a3a")
    for i, x in enumerate((300, 520, 830, 1050)):
        d = cl((ts - .4 * i) / .5)
        o += moneybag(x, 1500 + 366 * d * d, 1.15)
    for i in range(26):
        yy = (i * 177 + t * 260) % 1500 + 500
        o += f'<rect x="{(i * 211) % 1300 + 20}" y="{yy:.0f}" width="66" height="34" fill="#8ac08a" stroke="#0d0f15" stroke-width="4" transform="rotate({sn(t * 3 + i) * 40:.0f} {(i * 211) % 1300 + 53} {yy + 17:.0f})"/>'
    return o


SCENES["money"] = dict(bg=room("#2e3a48", "#3a2a22", 2000) + window(180, 360, 260, 380, "#f3c555") + window(910, 360, 260, 380, "#f3c555"),
                       mid=lamp(675, 380), fg="", glow=glow(675, 1500, 700, "#ffe29a", .22),
                       actor=dict(box=(0, 500, 1350, 2400), fn=_money), focus=[.5, .66], fog=False)


def _survey(ts, t):
    if ts < 2.6:
        x = 100 + 190 * ts
        g = human(x, 2200, 1.7, t, "walk", look=(1, .4), **GEO)
    else:
        g = human(590, 2200, 1.7, t, "point", look=(1, 0), expr="shocked", **GEO)
    o = g
    o += (f'<g {OUT}><path d="M900,2260 L930,1850 Q1050,1790 1180,1850 L1220,2260Z" fill="#8a5a3a"/><ellipse cx="1055" cy="1848" rx="126" ry="34" fill="#c89a68"/><ellipse cx="1055" cy="1848" rx="78" ry="21" fill="none" stroke-width="4"/><path d="M960,1960 q10,120 -8,230 M1090,1930 q-10,150 10,270" fill="none" stroke-width="5"/></g>')
    o += gem(1050, 1792, 70, "#e8f4ff") + sparkle(1100, 1730, 80, t, 0) + gem(975, 1832, 26, "#ff6a7a") + gem(1130, 1832, 30, "#6ae89a")
    return o


SCENES["survey"] = dict(bg=sky("#3a5a8a", "#e8c89a") + clouds(10205, "#f4e4d0", 4, 600, .6),
                        mid=cactus_land(1680, 10206), fg="", glow=glow(1050, 1800, 300, "#ffffff", .3),
                        actor=dict(box=(0, 1300, 1350, 2400), fn=_survey), focus=[.62, .72], fog=False)


def _gone(ts, t):
    d = 70 * ts
    o = ""
    for i, (x, y, s, who) in enumerate(((420, 2150, 1.45, ARN), (90, 2230, 1.55, SLK))):
        xx = x + d * 2.1
        o += human(xx, y, s, t + i * .6, "run", look=(1, 0), expr="grin", **who)
        o += moneybag(xx - 80 * s, y - 180 * s + sn((t + i * .6) * 18) * 14, .95)
    for i in range(14):
        xx = (i * 137 + 60) % 1300
        yy = 2150 + (i * 53) % 220
        o += gem(xx, yy, 20, "#8aa8b8", i * 30)
    return o


SCENES["gone"] = dict(bg=sky("#050a1c", "#2a3a5c") + stars(10207, 80, 1100) + moon(330, 500, 160) + mesa(560, 1780, 560, 520, "#1e2038", "#2a2c48") + mesa(-100, 1780, 460, 360, "#181a30", "#22243c"),
                      mid=ground(1780, "#3a2e3a", 10208) + signpost(1080, 1980, "DIAMONDS →", 1.0), fg=saguaro(1270, 2420, 1.7, "#101c18"), glow="",
                      actor=dict(box=(0, 1350, 1350, 2400), fn=_gone), focus=[.45, .72])
