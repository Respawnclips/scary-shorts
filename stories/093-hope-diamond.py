"""Scenes for 093-hope-diamond (the cursed blue diamond; mailed to the Smithsonian on 8 November 1958).
Animated: the mailman, the thief, the trader, the king and queen, an owner, the jeweller and clerk, a museum visitor (human rig);
the diamond itself glints and glows."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
BLUE = "#3a6ad8"
MAIL = dict(coat="#3a4a6a", pants="#2a3448", hair="#2a2018", skin="#d8b48a")


def bluegem(x, y, r, t, ph=0.0):
    return glow(x, y, r * 3.2, "#6a9aff", .45 + .15 * sn(t * 3 + ph)) + gem(x, y, r, BLUE) + sparkle(x + r * .6, y - r * .7, r * .8, t, ph)


def capitol(x, y, s=1.0, col="#c8ccd4"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-420" y="-220" width="840" height="220" fill="{col}"/>'
            + "".join(f'<rect x="{-380 + k * 70}" y="-200" width="26" height="180" fill="#aeb4be"/>' for k in range(12))
            + f'<rect x="-200" y="-330" width="400" height="110" fill="{col}"/><path d="M-170,-330 Q-170,-560 0,-580 Q170,-560 170,-330Z" fill="{col}"/>'
            + '<path d="M-110,-330 Q-110,-520 0,-540 M110,-330 Q110,-520 0,-540" fill="none" stroke-width="4"/>'
            + '<rect x="-24" y="-650" width="48" height="80" fill="#aeb4be"/><circle cx="0" cy="-664" r="20" fill="#aeb4be"/></g>')


def streetlamp(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-10" y="-600" width="20" height="600" fill="#1c2030"/>'
            '<path d="M-44,-600 L-30,-700 H30 L44,-600Z" fill="#ffe7a0"/><path d="M-56,-700 L0,-740 L56,-700Z" fill="#1c2030"/></g>')


# 0 mail: Washington, 1958 - a mailman walks along with a small plain parcel
def _mail(ts, t):
    x = 200 + ts * 150
    return human(min(x, 1000), 2200, 1.55, t, "walk" if x < 1000 else "stand", hold="parcel", look=(1, 0), **MAIL)


SCENES["mail"] = dict(bg=sky("#0c1430", "#5a6a8a") + stars(9301, 40, 700) + capitol(675, 1500, 1.1) + glow(675, 900, 400, "#fff2c0", .18),
                      mid=f'<rect x="-20" y="1500" width="1390" height="920" fill="#5a5a62" {OUT}/><rect x="-20" y="1980" width="1390" height="440" fill="#7a7a84" {OUT}/>'
                          + "".join(f'<path d="M{x},1980 L{x - 60},2420" stroke="#0d0f15" stroke-width="4" opacity=".5"/>' for x in range(100, 1400, 220))
                          + f'<g {OUT}><rect x="1020" y="1880" width="140" height="190" rx="40" fill="#2a4a8a"/><rect x="1050" y="1920" width="80" height="18" fill="#0d0f15"/><rect x="1060" y="2070" width="60" height="110" fill="#2a4a8a"/></g>',
                      fg=streetlamp(160, 2300, 1.2), glow=glow(160, 1530, 330, "#ffd27a", .45),
                      actor=dict(box=(0, 1350, 1200, 2260), fn=_mail), focus=[.55, .7])


# 1 idol: legend says a thief pried the blue stone from the eye of a statue in an old temple
def _idol(ts, t):
    took = ts > 2.2
    eye = "" if took else bluegem(776, 1680, 28, t)
    thief = human(460, 2200, 1.6, t, "reach", hold="jewels" if took else None, look=(1, -1), expr="grin" if took else "calm",
                  coat="#3a2a3a", pants="#2a2028", hair="#14101a", mask="#2a2028")
    return eye + thief


def _statue(x, y, k=.8):
    return (f'<g transform="translate({x},{y}) scale({k})" {OUT}><rect x="-300" y="-200" width="600" height="200" fill="#6a6450"/>'
            '<path d="M-260,-200 Q-280,-560 0,-600 Q280,-560 260,-200Z" fill="#8a8468"/>'
            '<circle cx="0" cy="-760" r="200" fill="#8a8468"/><path d="M-200,-800 Q0,-1080 200,-800 Q0,-900 -200,-800Z" fill="#a8a07a"/>'
            '<ellipse cx="-80" cy="-750" rx="44" ry="30" fill="#1a1810"/><ellipse cx="80" cy="-750" rx="44" ry="30" fill="#3a3626"/>'
            '<path d="M-60,-650 Q0,-620 60,-650" fill="none" stroke-width="8"/></g>')


SCENES["idol"] = dict(bg='<rect width="1350" height="2400" fill="#2a2018"/>' + "".join(f'<rect x="{x}" y="200" width="120" height="1900" fill="#3a2e22" stroke="#0d0f15" stroke-width="6"/>' for x in (20, 1210))
                      + glow(840, 1500, 700, "#ff9a4a", .18),
                      mid=f'<rect x="-20" y="2100" width="1390" height="320" fill="#4a3a28" {OUT}/>' + _statue(840, 2280) + torch(1200, 1800, 1.3),
                      fg=torch(160, 1600, 1.3), glow=glow(1200, 1600, 300, "#ffb050", .45) + glow(160, 1400, 300, "#ffb050", .45),
                      actor=dict(box=(150, 1350, 1000, 2260), fn=_idol), focus=[.5, .66], fog=False)


# 2-3 palace: the French trader Tavernier brings the stone to the king, who lifts the diamond, then a queen in a tall powdered wig steps in beside him
def _palace(ts, t):
    T = 3.2
    if ts < T:
        x = 1300 - ts * 200
        trader = human(max(x, 840), 2200, 1.55, t, "walk" if x > 840 else "reach", flip=True, hold="jewels", look=(-1, 0),
                       coat="#6a2a2a", pants="#2a2020", hair="#5a3a22", hat=True, mustache="#5a3a22", cape="#3a1a1a")
        king = human(400, 2200, 1.6, t, "stand", look=(1, 0), coat="#2a3a8a", pants="#f0ecd8", hair="#e8e0d0", longhair=True, crown=True, cape="#8a1a2a", shirt="#f0ecd8")
        return king + trader
    u = ts - T
    king = human(400, 2200, 1.6, t, "cheer" if (u % 3) < 1.0 else "point", hold="jewels", look=(1, -.5), expr="grin",
                 coat="#2a3a8a", pants="#f0ecd8", hair="#e8e0d0", longhair=True, crown=True, cape="#8a1a2a", shirt="#f0ecd8")
    a = cl((u - .9) / 1.0)
    queen = (f'<g opacity="{a:.2f}">' + human(1000, 2200, 1.55, t + .3, "stand", flip=True, look=(-1, 0), coat="#d8a8c0", pants="#c890b0",
                                              skirt="#e8b8d0", hair="#eceae4", longhair=True, crown=True) + '</g>') if a > 0 else ""
    return king + queen


SCENES["palace"] = dict(bg='<rect width="1350" height="2400" fill="#4a3a2a"/>' + "".join(f'<path d="M{x},1900 V700 Q{x + 120},520 {x + 240},700 V1900Z" fill="#c9a24a" stroke="#0d0f15" stroke-width="7"/>'
                                                                                         f'<path d="M{x + 30},1880 V720 Q{x + 120},580 {x + 210},720 V1880Z" fill="#5a6a9a" stroke="#0d0f15" stroke-width="5"/>' for x in (-60, 340, 740, 1140))
                        + '<path d="M675,0 V240" stroke="#0d0f15" stroke-width="8"/>' + "".join(f'<circle cx="{675 + k * 70}" cy="{300 + abs(k) * 20}" r="20" fill="#ffe7a0" stroke="#0d0f15" stroke-width="5"/>' for k in range(-4, 5)),
                        mid=f'<rect x="-20" y="1900" width="1390" height="520" fill="#6a3a2a" {OUT}/>' + "".join(f'<rect x="{x}" y="{1900 + (x // 135 % 2) * 120}" width="135" height="120" fill="#7a4a34" opacity=".8"/>' for x in range(0, 1350, 270)),
                        fg="", glow=glow(675, 300, 420, "#ffe7a0", .35) + glow(600, 1500, 500, "#ffd27a", .15),
                        actor=dict(box=(120, 1050, 1300, 2260), fn=_palace), focus=[.45, .62], fog=False)


# 4 ruin: a rich owner in a dark room, the diamond glows on the table while the storm hits the window
def _ruin(ts, t):
    return (bluegem(600, 1745, 38, t)
            + human(1000, 2220, 1.55, t, "scared" if ts > 1.0 else "stand", flip=True, look=(-1, .5), expr="shocked" if ts > 1.0 else "calm",
                    coat="#2a2a34", pants="#1c1c24", hair="#8a8a90", mustache="#8a8a90", shirt="#eeeae0"))


SCENES["ruin"] = dict(bg='<rect width="1350" height="2400" fill="#1e1a22"/>' + f'<rect x="300" y="380" width="520" height="760" fill="#2a3a5a" {OUT}/>'
                      + '<path d="M560,380 V1140 M300,760 H820" stroke="#0d0f15" stroke-width="16"/>' + clouds(9304, "#141a2a", 3, 300, .8).replace('<g ', '<g clip-path="none" ', 1)
                      + f'<path d="M260,340 Q300,800 230,1260 H150 Q200,800 160,340Z" fill="#5a1a24" {OUT}/><path d="M860,340 Q820,800 890,1260 H970 Q920,800 960,340Z" fill="#5a1a24" {OUT}/>'
                      + '<rect x="-20" y="1700" width="1390" height="720" fill="#2a2228"/>',
                      mid=f'<ellipse cx="560" cy="1800" rx="330" ry="50" fill="#5a3a28" {OUT}/><rect x="530" y="1840" width="60" height="380" fill="#4a2e20" {OUT}/><ellipse cx="560" cy="2220" rx="160" ry="30" fill="#4a2e20" {OUT}/>'
                          + f'<rect x="300" y="1700" width="40" height="80" fill="#e8e0c8" {OUT}/>',
                      fg="", glow=glow(560, 760, 500, "#9fb8ff", .2),
                      actor=dict(box=(450, 1300, 1300, 2280), fn=_ruin), focus=[.6, .7], fog=False)


# 5-6 post: 1958 post office, the jeweller hands the parcel over the counter; the clerk stamps it
def _post(ts, t):
    give = ts < 2.0
    jeweller = human(330, 2260, 1.55, t, "reach" if give else "stand", hold="parcel" if give else None, look=(1, 0),
                     coat="#2a2a30", pants="#1c1c22", hair="#3a3a3a", hat=True, shirt="#eeeae0")
    clerk = human(1000, 2140, 1.45, t, "stand" if give else "wash", flip=True, look=(-1, .5), coat="#5a6a7a", pants="#2a3040", hair="#6a4a2a")
    parcel = "" if give else (f'<g {OUT}><rect x="700" y="1670" width="150" height="100" rx="6" fill="#b08a5a"/><path d="M775,1670 V1770 M700,1720 H850" stroke="#e8dcc0" stroke-width="7"/>'
                              f'<rect x="800" y="1680" width="36" height="26" fill="#c8303a" stroke-width="3"/></g>')
    return clerk + jeweller + parcel


SCENES["post"] = dict(bg='<rect width="1350" height="2400" fill="#5a6a5a"/>' + '<rect x="-20" y="1100" width="1390" height="40" fill="#3a4a3a"/>'
                      + "".join(f'<rect x="{x}" y="450" width="200" height="520" fill="#2a3a5a" stroke="#0d0f15" stroke-width="7"/>' for x in (120, 1030))
                      + f'<g {OUT}><rect x="430" y="420" width="490" height="300" fill="#ece4cc"/></g>'
                      + '<text x="675" y="530" font-size="64" font-weight="bold" fill="#1a2a4a" text-anchor="middle" font-family="DejaVu Serif">POSTAGE</text>'
                      + '<text x="675" y="660" font-size="110" font-weight="bold" fill="#8a1a14" text-anchor="middle" font-family="DejaVu Serif">$2.44</text>',
                      mid="", fg=f'<rect x="560" y="1770" width="830" height="650" fill="#6a4a30" {OUT}/><rect x="540" y="1740" width="850" height="50" fill="#8a6440" {OUT}/>'
                                 + "".join(f'<rect x="{x}" y="1840" width="160" height="500" fill="none" stroke="#4a3020" stroke-width="10"/>' for x in (620, 840, 1060)),
                      glow=glow(675, 560, 520, "#ffe7a0", .2),
                      actor=dict(box=(80, 1200, 1300, 2300), fn=_post), focus=[.5, .66], fog=False)


# 7 storm: legend says the mailman's luck turned bad - a black cloud follows him home
def _storm(ts, t):
    x = 1250 - ts * 160
    cx = x - 40 + sn(t * 1.3) * 30
    cloud = "".join(f'<ellipse cx="{cx + dx}" cy="{1300 + dy + sn(t * 2 + dx) * 6:.0f}" rx="{rx}" ry="{rx * .6:.0f}" fill="#1c1e2a" stroke="#0d0f15" stroke-width="6"/>'
                    for dx, dy, rx in ((-120, 20, 120), (0, -30, 150), (130, 10, 120)))
    drops = "".join(f'<path d="M{cx - 150 + k * 30},{1370 + ((t * 600 + k * 77) % 300):.0f} l-8,40" stroke="#9fb8e8" stroke-width="6"/>' for k in range(11))
    return drops + cloud + human(max(x, 420), 2200, 1.5, t, "walk" if x > 420 else "scared", flip=True, look=(-1, -1), expr="scared", **MAIL)


SCENES["storm"] = dict(bg=sky("#1a2030", "#4a5468") + "".join(f'<rect x="{x}" y="{h}" width="230" height="{2000 - h}" fill="#2e3444" stroke="#0d0f15" stroke-width="7"/>' for x, h in ((-40, 900), (200, 1100), (440, 800), (700, 1000), (950, 850), (1180, 1050))),
                       mid=f'<rect x="-20" y="1980" width="1390" height="440" fill="#4a4c56" {OUT}/>',
                       fg=streetlamp(120, 2330, 1.1), glow=glow(120, 1600, 300, "#ffd27a", .35),
                       actor=dict(box=(150, 1050, 1350, 2260), fn=_storm), focus=[.5, .62])


# 8-9 museum: the diamond behind glass glows red under ultraviolet light; a visitor reaches for the glass
def _museum(ts, t):
    red = cl((ts - .8) / 1.2)
    col = BLUE if red < .5 else "#d8303a"
    g = glow(675, 1460, 300, "#ff3a3a", .55 * red) + gem(675, 1460, 56, col) + sparkle(712, 1415, 40, t)
    visitor = human(1060, 2280, 1.45, t, "reach" if ts > 2.6 else "stand", flip=True, look=(-1, -.3), expr="shocked" if ts > 1.4 else "calm",
                    coat="#4a5a4a", pants="#2a2a30", hair="#3a2a20")
    return g + visitor


SCENES["museum"] = dict(bg='<rect width="1350" height="2400" fill="#14101e"/>' + glow(675, 1400, 700, "#6a3aff", .25),
                        mid=f'<rect x="475" y="1560" width="400" height="700" fill="#2a2834" {OUT}/><rect x="445" y="1540" width="460" height="40" fill="#3a3844" {OUT}/>'
                            + f'<rect x="-20" y="2260" width="1390" height="160" fill="#1e1a28" {OUT}/>',
                        fg=f'<rect x="495" y="1220" width="360" height="330" fill="#bfe8ff" fill-opacity=".12" {OUT}/><path d="M520,1250 l80,-0 M520,1250 l0,60" stroke="#eefcff" stroke-width="6" opacity=".5"/>',
                        glow=glow(675, 1460, 360, "#ff4a4a", .2),
                        actor=dict(box=(350, 1150, 1300, 2320), fn=_museum), focus=[.5, .58], fog=False)
