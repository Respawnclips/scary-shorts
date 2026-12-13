"""Scenes for 103-kraken (The Kraken, Norway; Erik Pontoppidan's Natural History of Norway, 1750s).
Animated: the Kraken (breathing head, blinking eyes, waving suckered arms), the giant squid, the fishermen (row, scared, step ashore) and the writing bishop."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
F1 = dict(coat="#a8842e", pants="#2a2e3a", hair="#8a3f22", beard="#8a3f22", hat=True, skin="#e2c29a")
F2 = dict(coat="#3a6a7a", pants="#2a2e3a", hair="#e8e4da", beard="#e8e4da", skin="#e2c29a")
ARM = dict(col="#9a4450", sucker="#e8b0a8")


def swell(y, t, col, amp=26, sp=1.4, ph=0.0):
    d = f"M-20,{y} "
    for i in range(0, 1400, 100):
        d += f"Q{i + 30},{y - amp + sn(t * sp + i * .02 + ph) * amp:.0f} {i + 80},{y + sn(t * sp + i * .03 + ph) * amp * .5:.0f} "
    return f'<path d="{d} L1420,2420 L-20,2420Z" fill="{col}" {OUT}/>'


def boat(x, y, s, t, rock=1.0):
    return (f'<g transform="translate({x},{y}) rotate({sn(t * 1.3) * 3 * rock:.1f}) scale({s})" {OUT}>'
            '<path d="M-300,-90 Q-330,-190 -350,-200 Q-290,-70 -230,-70 H230 Q290,-70 350,-200 Q330,-190 300,-90 Q240,50 0,54 Q-240,50 -300,-90Z" fill="#6a4a30"/>'
            '<path d="M-286,-60 Q0,-20 286,-60 M-250,-10 Q0,30 250,-10" fill="none" stroke="#3a2a1c" stroke-width="10"/></g>')


def crew(x, y, s, t, mode="stand", look=(1, 0), expr="calm", oar=True):
    o = human(x - 130 * s, y - 10 * s + sn(t * 1.3) * 6, s * .82, t, mode, look=look, expr=expr, **F1)
    o += human(x + 120 * s, y - 10 * s + sn(t * 1.3 + 1) * 6, s * .82, t + 1.2, mode, flip=True, look=(-look[0], look[1]), expr=expr, **F2)
    o += boat(x, y, s, t)
    if oar:
        a = sn(t * 2.4) * 16
        o += f'<g transform="translate({x},{y - 80 * s}) rotate({a:.1f}) scale({s})" {OUT}><path d="M-20,-10 L-270,180" stroke="#8a6a44" stroke-width="18" fill="none"/><ellipse cx="-288" cy="196" rx="22" ry="52" transform="rotate(52 -288 196)" fill="#8a6a44"/></g>'
    return o


def island(x, y, s=1.0, trees=True):
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-460,20 Q-380,-150 -200,-190 Q-60,-300 120,-230 Q330,-220 470,20Z" fill="#54604a"/>'
    o += '<g fill="#3e4a38" stroke="none"><ellipse cx="-190" cy="-130" rx="90" ry="34"/><ellipse cx="80" cy="-190" rx="110" ry="30"/><ellipse cx="260" cy="-90" rx="80" ry="30"/></g>'
    if trees:
        for tx, ty, h in ((-120, -210, 90), (-50, -232, 120), (190, -190, 80)):
            o += f'<path d="M{tx - h * .3},{ty} L{tx},{ty - h} L{tx + h * .3},{ty}Z" fill="#24382c"/>'
    return o + '</g>'


def gull(x, y, t, ph=0.0, s=1.0):
    f = sn(t * 7 + ph) * 22
    return f'<path transform="translate({x},{y}) scale({s})" d="M-46,{-f:.0f} Q-20,-26 0,0 Q20,-26 46,{-f:.0f}" fill="none" stroke="#f0f2f6" stroke-width="9"/>'


SEA_SKY = sky("#1a2440", "#8a9ab0") + clouds(10301, "#4a5670", 6, 800, .8)


def _calm(ts, t):
    o = island(950, 1620, .75)
    o += swell(1620, t, "#2a4a64", 18)
    for i, (gx, gy) in enumerate(((760, 1330), (900, 1250), (1100, 1360))):
        o += gull(gx + sn(t * .6 + i) * 50, gy, t, i * 2)
    o += crew(470 + 120 * cl(ts / 6), 2060, 1.3, t, "stand", look=(1, -.2))
    return o + swell(2110, t, "#1c3650", 30, 1.8, 2)


SCENES["calm"] = dict(bg=SEA_SKY + moon(300, 420, 80), mid="", fg="", glow="",
                      actor=dict(box=(0, 1100, 1350, 2400), fn=_calm), focus=[.45, .75])


def _bishop(ts, t):
    wx = 800 + sn(t * 5) * 34 + (ts * 14) % 90
    o = human(470, 2120, 2.35, t, "stand", look=(1, .7), coat="#2a2a36", pants="#22222c", hair="#d8d8dc", shirt="#f4f4f6", longhair=True, skin="#e2c29a")
    o += f'<g {OUT}><rect x="120" y="1810" width="1180" height="70" fill="#8a5a36"/><rect x="180" y="1880" width="60" height="560" fill="#5a3a22"/><rect x="1180" y="1880" width="60" height="560" fill="#5a3a22"/>'
    o += '<path d="M640,1810 L700,1690 L1060,1690 L1100,1810Z" fill="#ece4cc"/><path d="M730,1720 h120 M722,1745 h150 M715,1770 h130" fill="none" stroke-width="7" stroke="#5a5248"/></g>'
    o += tentacle(970, 1785, 110, -100, t * .5, 0, 18, "#5a5248", "#ece4cc", .8) + tentacle(1010, 1785, 100, -60, t * .5, 2, 16, "#5a5248", "#ece4cc", .8, -1)
    o += f'<g {OUT}><path d="M560,1640 Q660,1720 {wx:.0f},1760" stroke="#2a2a36" stroke-width="70" fill="none"/><circle cx="{wx:.0f}" cy="1760" r="34" fill="#e2c29a"/>'
    o += f'<path d="M{wx:.0f},1765 q50,-110 130,-190 q-20,100 -112,176Z" fill="#f4f4f6"/></g>'
    fl = sn(t * 12) * 9
    o += (f'<g {OUT}><rect x="1130" y="1650" width="50" height="160" fill="#e8dcc0"/><path d="M1155,1646 Q1122,{1600 + fl * .4:.0f} 1155,{1545 - fl:.0f} Q1188,{1600 + fl * .4:.0f} 1155,1646Z" fill="#f6b33a"/></g>')
    return f'<g transform="translate(0,210)">{o}</g>'


SCENES["bishop"] = dict(bg=(f'<rect width="1350" height="2400" fill="#3a2c34"/>'
                           + f'<g {OUT}><rect x="120" y="360" width="420" height="560" fill="#1c2a48"/><path d="M330,360 v560 M120,640 h420" fill="none" stroke-width="12"/></g>'
                           + moon(430, 500, 50)
                           + f'<g {OUT}><rect x="760" y="420" width="470" height="400" fill="#d8ccaa"/></g>'
                           + kraken_head(995, 730, .34, 1.0, 1.0) + tentacle(900, 760, 250, -120, 1.0, 0, 34, "#9a4450", "#e8b0a8", .9) + tentacle(1090, 760, 250, -60, 2.0, 1, 34, "#9a4450", "#e8b0a8", .9, -1)
                           + f'<rect x="0" y="2210" width="1350" height="200" fill="#4a3428" {OUT}/>'),
                        mid="", fg="", glow=glow(1155, 1600, 600, "#ffb45a", .35),
                        actor=dict(box=(0, 1200, 1350, 2400), fn=_bishop), focus=[.52, .66], fog=False)


def _deep(ts, t):
    eye = .0 if ts < 1.6 else cl((ts - 1.6) / 1.2)
    o = ""
    for i, (x, a, ln) in enumerate(((320, -165, 520), (420, -200, 460), (960, -15, 520), (880, 25, 460))):
        o += tentacle(x, 1900, ln, a, t * .55, i * 1.7, 110, curl=.7, side=1 if i < 2 else -1, **ARM)
    o += kraken_head(675, 1950 + sn(t * .8) * 16, 1.15, t * .6, eye, (sn(t * .5) * .5, -.6))
    for i in range(22):
        yy = 2400 - ((t * 110 + i * 131) % 1900)
        o += f'<circle cx="{(i * 271) % 1300 + 25 + sn(t + i) * 14:.0f}" cy="{yy:.0f}" r="{8 + i % 4 * 4}" fill="none" stroke="#bfe0f0" stroke-width="4" opacity=".6"/>'
    fx = 1500 - (t * 120) % 1800
    for i in range(7):
        o += f'<g transform="translate({fx + i % 3 * 90 + i * 40:.0f},{520 + i * 52})" fill="#8ab0c0" stroke="#0d0f15" stroke-width="3"><ellipse rx="30" ry="12"/><path d="M26,0 l26,-16 v32Z"/></g>'
    return o


SCENES["deep"] = dict(bg=sky("#2a6a7a", "#030812") + ''.join(f'<path d="M{x},0 L{x + 90},0 L{x - 160},1700 L{x - 330},1700Z" fill="#bfe8ff" opacity=".07"/>' for x in (300, 640, 1000, 1300))
                         + boat(675, 330, .55, 0.0),
                      mid="", fg=f'<path d="M-20,2420 L-20,2180 Q200,2100 330,2240 Q520,2340 700,2260 Q900,2160 1100,2260 Q1240,2160 1370,2140 L1370,2420Z" fill="#06121c" {OUT}/>',
                      glow="", actor=dict(box=(0, 400, 1350, 2400), fn=_deep), focus=[.5, .72], fog=False)


def _land(ts, t):
    o = island(830, 1900, 1.15) + swell(1900, t, "#2a4a64", 18)
    for i, (gx, gy) in enumerate(((620, 1400), (880, 1300), (1140, 1430))):
        o += gull(gx + sn(t * .6 + i) * 60, gy, t, i * 2)
    o += boat(360, 2150, .95, t, .7)
    o += human(270, 2130, 1.05, t + 1, "stand", look=(1, -.3), **F2)
    if ts < 2.6:
        o += human(450, 2130, 1.1, t, "point", look=(1, -.3), expr="grin", **F1)
    else:
        u = cl((ts - 2.6) / 2.4)
        o += human(450 + 260 * u, 2130 - 380 * u - sn(u * math.pi) * 120, 1.1, t, "walk" if u < 1 else "stand", look=(1, 0), expr="grin", **F1)
    return o + swell(2190, t, "#1c3650", 24, 1.8, 2)


SCENES["land"] = dict(bg=SEA_SKY, mid="", fg="", glow="",
                      actor=dict(box=(0, 1150, 1350, 2400), fn=_land), focus=[.45, .72])


def _rise(ts, t):
    u = cl(ts / 2.4)
    hy = 2180 - 420 * u
    shake = sn(t * 31) * 7 * (1 - u * .6)
    o = ""
    for i, (x, a, ln) in enumerate(((180, -96, 1000), (1190, -82, 1100), (380, -110, 640), (1010, -70, 700))):
        o += tentacle(x, 2250, ln * (.25 + .75 * u), a, t, i * 1.9, 130, curl=.75, side=1 if i % 2 == 0 else -1, **ARM)
    o += kraken_head(690 + shake, hy, 1.1, t, cl((ts - .5) / .8), (-.5, .7))
    o += island(690 + shake, hy - 500, .5)
    o += swell(1990, t, "#24445e", 40, 2.6)
    o += crew(360, 2230, .95, t * 2.4, "scared", look=(1, -.6), expr="scared", oar=False)
    return o + swell(2280, t, "#16304a", 34, 3, 2)


SCENES["rise"] = dict(bg=sky("#0c1024", "#5a4a68") + clouds(10302, "#1a1c30", 9, 900, .9), mid="", fg="", glow="",
                      actor=dict(box=(0, 500, 1350, 2400), fn=_rise), focus=[.5, .65], rain=True)


def _whirl(ts, t):
    o = ""
    cx, cy = 675, 1800
    for i in range(9):
        rx = 700 - i * 72; ry = rx * .42
        col = ["#2a5070", "#244662", "#1e3c56", "#19334a", "#152c40", "#112536", "#0d1e2c", "#091622", "#050d16"][i]
        o += f'<ellipse cx="{cx}" cy="{cy + i * 26}" rx="{rx}" ry="{ry:.0f}" fill="{col}" {OUT}/>'
        o += f'<ellipse cx="{cx}" cy="{cy + i * 26}" rx="{rx - 34}" ry="{ry - 16:.0f}" fill="none" stroke="#cfe4f0" stroke-width="7" stroke-dasharray="{120 + i * 9} {190 - i * 9}" stroke-dashoffset="{-t * (260 + i * 90) % 2000:.0f}" opacity=".65"/>'
    o += tentacle(690, 2030, 620 - 40 * min(ts, 4), -93, t, 0, 120, curl=.8, **ARM)
    a = t * 2.0
    rad = max(130, 470 - 70 * ts)
    bx, by = cx + math.cos(a) * rad, cy + sn(a) * rad * .4 + min(ts, 5) * 30
    sc = .5 + .28 * cl(rad / 470) + .08 * sn(a)
    o += f'<g transform="rotate({sn(a * 1.3) * 22:.0f} {bx:.0f} {by:.0f})">' + crew(bx, by, sc * 1.1, t * 2, "scared", expr="scared", oar=False) + '</g>'
    return o


SCENES["whirl"] = dict(bg=sky("#0c1024", "#3a4a68") + clouds(10303, "#141828", 8, 800, .9) + f'<rect x="-10" y="1500" width="1370" height="910" fill="#335a7a" {OUT}/>',
                       mid="", fg="", glow="", actor=dict(box=(0, 900, 1350, 2400), fn=_whirl), focus=[.5, .75], rain=True)


def _squid(ts, t):
    o = squid(900 - 70 * ts, 1900 + sn(t * 1.2) * 40, 1.15, t)
    for i in range(16):
        yy = 2400 - ((t * 100 + i * 131) % 1400)
        o += f'<circle cx="{(i * 271) % 1300 + 25:.0f}" cy="{yy:.0f}" r="{7 + i % 4 * 4}" fill="none" stroke="#bfe0f0" stroke-width="4" opacity=".6"/>'
    o += crew(380 + 40 * ts, 960, .8, t, "stand", look=(1, .6))
    o += f'<path d="M-20,975 q85,-30 170,0 t170,0 t170,0 t170,0 t170,0 t170,0 t170,0 t170,0" fill="none" stroke="#e8f4f8" stroke-width="12"/>'
    return o


SCENES["squid"] = dict(bg=sky("#24304e", "#b0a8b8") + moon(1060, 380, 90)
                          + f'<rect x="-10" y="975" width="1370" height="1435" fill="#1f5068"/>' + sky("#1f5068", "#040c18").replace('height="2400" fill', 'y="990" height="1420" fill'),
                       mid="", fg="", glow="", actor=dict(box=(0, 500, 1350, 2400), fn=_squid), focus=[.5, .72], fog=False)
