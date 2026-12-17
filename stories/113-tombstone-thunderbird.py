"""Scenes for 113-tombstone-thunderbird (Arizona 1890). Animated: the Thunderbird, two cowboys on horseback and on foot,
a newspaper seller, six men posing, a lone cowboy under the night sky."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def desert(y=1650, top="#2a1c4a", bot="#e8875a"):
    return (sky(top, bot) + mesa(60, y, 330, 420, "#6a3a3a", "#8a4a40") + mesa(900, y, 380, 300, "#5a3040", "#7a4048")
            + f'<path d="M-20,{y} Q340,{y - 40} 675,{y} T1370,{y - 20} V2420 H-20Z" fill="#b8784a" {OUT}/>'
            + f'<path d="M-20,{y + 260} Q420,{y + 190} 800,{y + 280} T1370,{y + 240} V2420 H-20Z" fill="#9a5e3c" {OUT}/>')


def cow(x, y, s, t, mode="stand", flip=False, coat="#3a5a7a", expr="calm", look=(1, 0), hat="#8a6a42"):
    return human(x, y, s, t, mode, coat=coat, pants="#4a3a2e", hair="#5a3418", cowboy=hat, flip=flip, expr=expr, look=look, mustache="#4a2a14")


def rdr(x, y, s, t, speed, coat, horse, hat="#8a6a42", wave=False):
    return rider(x, y, s, t, speed=speed, coat=coat, horse=horse, hair="#4a2a18", hat=hat, wave=wave)


def _ride(ts, t):
    u = ts / 4.0
    o = f'<ellipse cx="{-200 + 500 * ts:.0f}" cy="1980" rx="320" ry="60" fill="#000" opacity=".32"/>'
    o += thunderbird(-250 + 430 * ts, 760 + 40 * sn(ts), .8, t, "fly")
    o += rdr(150 + 85 * ts, 2060, 1.05, t + .4, 1.0, "#7a3a2a", "#8a5a36")
    o += rdr(470 + 85 * ts, 2180, 1.2, t, 1.0, "#3a5a7a", "#4a3a34", "#5a4632", wave=ts > 2.4)
    return o


SCENES["ride"] = dict(bg=desert() + glow(1050, 1250, 600, "#ffc070", .5), mid=saguaro(150, 1800, 1.2) + saguaro(1200, 1880, 1.5),
                      fg=saguaro(1310, 2440, 2.2, "#1e3628"), glow="", actor=dict(box=(0, 300, 1350, 2320), fn=_ride), focus=[.5, .62])


def _paper(ts, t):
    o = human(330, 2200, 1.9, t, "reach", coat="#4a4a5a", pants="#2a2a34", hat=True, mustache="#2a1c14", expr="shocked", look=(1, -.3))
    a = ease(ts / .7)
    o += f'<g transform="translate(810,1080) rotate({-5 + sn(t * 1.6) * 2:.1f}) scale({.5 + .5 * a:.2f})" {OUT}>'
    o += ('<rect x="-330" y="-400" width="660" height="800" fill="#e8dcb8"/>'
          '<text x="0" y="-300" font-size="74" font-weight="bold" fill="#17120d" stroke="none" text-anchor="middle">TOMBSTONE NEWS</text>'
          '<path d="M-290,-268 H290 M-290,-246 H290" fill="none" stroke-width="5"/>'
          '<text x="0" y="-166" font-size="80" font-weight="bold" fill="#8a1a1a" stroke="none" text-anchor="middle">MONSTER!</text>')
    o += thunderbird(-20, 20, .46, 0, "spread", hide="#4a4438", belly="#6a624e", wingc="#3a322a")
    for i in range(6):
        o += f'<path d="M-280,{170 + i * 36} H-20 M20,{170 + i * 36} H{280 - (i % 3) * 50}" fill="none" stroke="#6a6458" stroke-width="10"/>'
    o += '</g>'
    o += human(1080, 2230, 1.7, t + 1.3, "point", coat="#7a2c2c", cowboy="#5a4632", flip=True, look=(1, -.5), expr="grin")
    return o


def _street():
    o = sky("#4a3a6a", "#f0a868") + mesa(380, 1500, 560, 420, "#7a4448", "#8a5450")
    for x, w, h, c in ((-40, 420, 700, "#6a4430"), (980, 430, 760, "#5a3a3a")):
        o += f'<g {OUT}><rect x="{x}" y="{1800 - h}" width="{w}" height="{h}" fill="{c}"/><rect x="{x - 10}" y="{1800 - h - 70}" width="{w + 20}" height="90" fill="#8a6444"/></g>'
        o += window(x + 70, 1800 - h + 140, 100, 150) + window(x + 250, 1800 - h + 140, 100, 150, "#3a2c3a")
        o += f'<rect x="{x + 140}" y="1540" width="130" height="260" fill="#2a1c18" {OUT}/>'
    return o + f'<path d="M-20,1800 H1370 V2420 H-20Z" fill="#a86c46" {OUT}/>'


SCENES["paper"] = dict(bg=_street(), mid="", glow="", fg="", actor=dict(box=(0, 550, 1350, 2320), fn=_paper), focus=[.55, .6], fog=False)


def _found(ts, t):
    scared = ts > 1.6
    o = thunderbird(890, 1860 - 6 * sn(t), .86, t, "rest", flip=True, roar=.9 * ease((ts - 4.6) / .4) * (1 - ease((ts - 6.2) / .4)), look=(1, .4))
    o += cow(130 + 110 * ease(ts / 1.6), 2220, 1.45, t, "scared" if scared else "walk", expr="shocked" if scared else "calm")
    o += cow(330 + 90 * ease(ts / 1.6), 2330, 1.3, t + .7, "point" if scared else "walk", coat="#7a3a2a", expr="scared" if scared else "calm", hat="#5a4632")
    return o


SCENES["found"] = dict(bg=desert(1500, "#1c1a44", "#c86a5a") + moon(230, 500, 80),
                       mid=saguaro(1230, 1620, 1.0) + needle(150, 1700, 1.1) + f'<path d="M560,2090 Q640,1950 880,1970 Q1120,1940 1240,2100Z" fill="#6a4436" {OUT}/>',
                       fg=saguaro(40, 2450, 1.6, "#1e3628"), glow="", actor=dict(box=(0, 1000, 1350, 2400), fn=_found), focus=[.6, .66])


def _chase(ts, t):
    fall = ease((ts - 2.6) / 1.2)
    bx, by = 800 + 60 * sn(ts * 1.3) + 70 * fall, 760 + 90 * sn(ts * 2) * (1 - fall) + 1020 * fall
    o = thunderbird(bx, by, .72, t if fall < .95 else t * .15, "fly" if fall < .5 else "rest", look=(-1, .6), roar=.8)
    o += f'<g transform="rotate(0)">{rdr(120 + 90 * ts, 2150, 1.1, t, 1.9 if fall < 1 else 0, "#3a5a7a", "#4a3a34")}</g>'
    o += rdr(230 + 80 * ts, 2330, 1.0, t + .5, 1.9 if fall < 1 else 0, "#7a3a2a", "#8a5a36", "#5a4632")
    if ts < 2.8:
        for k, (gx, gy) in enumerate(((300 + 90 * ts, 1780), (120 + 80 * ts, 1960))):
            v = (ts * 1.7 + k * .5) % 1
            if v < .3:
                o += f'<g transform="translate({gx + 60},{gy})"><path d="M0,0 L60,-50 L48,-14 L100,-22 L54,6 L80,40 L26,14Z" fill="#fff0a0" {OUT}/></g>'
    if fall > .9:
        for i in range(9):
            a = cl((ts - 3.8) / 1.6)
            o += f'<circle cx="{bx - 300 + i * 75:.0f}" cy="{1900 - 60 * sn(i) - 120 * a:.0f}" r="{40 + 70 * a:.0f}" fill="#d8a878" opacity="{.75 * (1 - a):.2f}"/>'
    return o


SCENES["chase"] = dict(bg=desert(1650, "#2a1c4a", "#d86a4a") + moon(1080, 420, 80), mid=saguaro(360, 1780, .9) + saguaro(1100, 1760, 1.1),
                       fg="", glow="", actor=dict(box=(0, 250, 1350, 2400), fn=_chase), focus=[.55, .55])


def _photo(ts, t):
    o = thunderbird(660, 920, 1.0, 0, "spread", hide="#8a7a5a", belly="#b8a67a", wingc="#6a5238", look=(.2, .6))
    for i in range(6):
        a = ease((ts - .5 - i * .45) / .4)
        if a > 0:
            x = 220 + i * 182
            o += f'<g opacity="{a:.2f}">' + human(x, 1800, .95, t * .5 + i, "stand", coat=["#5a4632", "#4a3a2c", "#6a5640"][i % 3], pants="#3a2e22", skin="#d8bc92",
                                                    hair="#3a2a1a", cowboy="#4a3a26", mustache="#3a2a1a" if i % 2 else None, look=(0, 0)) + '</g>'
    if 3.9 < ts < 4.15 or 6.0 < ts < 6.2:
        o += '<rect x="0" y="0" width="1350" height="2400" fill="#fff" opacity=".65"/>'
    return o


def _sepia():
    o = '<rect width="1350" height="2400" fill="#2a1c14"/>'
    o += f'<rect x="70" y="420" width="1210" height="1560" fill="#e8d8b0" {OUT}/><rect x="120" y="480" width="1110" height="1360" fill="#b89c6c" {OUT}/>'
    for x in range(180, 1220, 130):
        o += f'<path d="M{x},480 V1680" stroke="#8a7048" stroke-width="7"/>'
    o += f'<path d="M120,1680 H1230 V1840 H120Z" fill="#8a7048" {OUT}/>'
    o += '<text x="675" y="1930" font-size="54" fill="#4a3a26" text-anchor="middle" font-weight="bold">ARIZONA TERRITORY</text>'
    return o


SCENES["photo"] = dict(bg=_sepia(), mid="", glow="", fg="", actor=dict(box=(70, 420, 1280, 1980), fn=_photo), focus=[.5, .55], fog=False)


def _lost(ts, t):
    o = f'<g transform="translate(720,920) rotate({sn(t * 1.2) * 2:.1f})" {OUT}><rect x="-270" y="-220" width="540" height="420" fill="#e8d8b0"/><rect x="-230" y="-180" width="460" height="320" fill="#3a2c20"/>'
    o += f'<text x="0" y="60" font-size="240" font-weight="bold" fill="#e8d8b0" stroke="none" text-anchor="middle" opacity="{.55 + .45 * sn(t * 4):.2f}">?</text></g>'
    o += human(330, 2180, 2.0, t, "reach" if ts % 2.4 < 1.4 else "stand", coat="#4a5a4a", hat=True, mustache="#5a5a5a", hair="#6a6a6a", look=(sn(t * 1.4), -.5), expr="shocked")
    for i in range(12):
        v = (t * .35 + i / 12) % 1
        o += f'<rect x="{560 + 420 * sn(i * 2.3):.0f}" y="{1350 + 900 * v:.0f}" width="90" height="120" fill="#e8dcc0" transform="rotate({sn(t * 2 + i) * 30:.0f},{605 + 420 * sn(i * 2.3):.0f},{1410 + 900 * v:.0f})" {OUT}/>'
    return o


def _archive():
    o = '<rect width="1350" height="2400" fill="#3a2a22"/>'
    for y in range(300, 1800, 300):
        o += f'<rect x="-20" y="{y}" width="1390" height="34" fill="#6a4a30" {OUT}/>'
        x = 20
        for i in range(17):
            w = 50 + (i * 37 + y) % 40
            o += f'<rect x="{x}" y="{y - 190 - (i * 53) % 50}" width="{w}" height="{190 + (i * 53) % 50}" fill="{["#7a3a2e", "#3a5a4a", "#4a4a6a", "#8a6a3a"][(i + y // 300) % 4]}" {OUT}/>'
            x += w + 14
    o += f'<rect x="-20" y="1950" width="1390" height="470" fill="#5a3c28" {OUT}/>' + glow(720, 1100, 700, "#ffc060", .45)
    return o


SCENES["lost"] = dict(bg=_archive(), mid="", glow="", fg="", actor=dict(box=(0, 700, 1350, 2400), fn=_lost), focus=[.5, .58], fog=False)


def _sky(ts, t):
    o = thunderbird(150 + 190 * ts, 830 - 20 * ts, 1.0, t, "fly", hide="#14121e", belly="#1e1a2a", wingc="#100e1a", look=(.4, .8))
    o += cow(520, 2180, 1.8, t, "scared" if ts > 1.8 else "stand", look=(.3, -1), expr="scared" if ts > 1.8 else "calm")
    return o


SCENES["sky"] = dict(bg=sky("#080c28", "#4a4a8a") + stars(131, 110, 1500) + moon(675, 800, 260) + mesa(-60, 1850, 420, 380, "#1c1830", "#262040")
                     + mesa(980, 1850, 460, 460, "#1c1830", "#262040") + f'<path d="M-20,1850 Q675,1790 1370,1850 V2420 H-20Z" fill="#3a2c3c" {OUT}/>',
                     mid=saguaro(1130, 2100, 1.6, "#12202a"), fg="", glow="", actor=dict(box=(0, 100, 1350, 2250), fn=_sky), focus=[.5, .4])
