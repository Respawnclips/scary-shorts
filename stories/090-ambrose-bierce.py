"""Scenes for 090-ambrose-bierce (writer who vanished in Mexico, 1913). Animated: Bierce (human rig with moustache, new rider() rig)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
BIERCE = dict(coat="#3a3f4e", pants="#262832", hair="#e8e4da", mustache="#f0ece2", shirt="#e4dfd0")


def lamp(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><ellipse cx="0" cy="0" rx="60" ry="18" fill="#8a6a2a"/>'
            '<path d="M-14,-6 V-60 H14 V-6Z" fill="#b8943a"/><path d="M-36,-60 Q-52,-130 -20,-160 H20 Q52,-130 36,-60Z" fill="#ffe7a0"/>'
            '<path d="M0,-80 q-16,-26 0,-52 q16,26 0,52Z" fill="#ff9a2e" stroke-width="3"/><rect x="-24" y="-176" width="48" height="18" fill="#8a6a2a"/></g>')


def room(wall="#33281f", floor="#241a14", stripes="#3e3128"):
    o = f'<rect width="1350" height="2400" fill="{wall}"/>'
    for x in range(0, 1400, 150):
        o += f'<rect x="{x}" y="0" width="56" height="2000" fill="{stripes}"/>'
    return o + f'<rect x="-20" y="2000" width="1390" height="420" fill="{floor}" {OUT}/>'


def nightwin(x, y, w, h, extra=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1a2748" {OUT}/><circle cx="{x + w * .68}" cy="{y + h * .24}" r="{w * .12}" fill="#ebe6d0"/>'
            + extra + f'<path d="M{x + w / 2},{y} V{y + h} M{x},{y + h / 2} H{x + w}" stroke="#4a3322" stroke-width="22" fill="none"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#4a3322" stroke-width="30"/>')


def desk(y, x0=90, x1=1260):
    return (f'<path d="M{x0},{y} H{x1} L{x1 + 30},{y + 70} H{x0 - 30}Z" fill="#7a5030" {OUT}/>'
            f'<rect x="{x0}" y="{y + 70}" width="{x1 - x0}" height="420" fill="#5a3820" {OUT}/>'
            f'<rect x="{x0 + 70}" y="{y + 130}" width="{x1 - x0 - 140}" height="220" fill="none" stroke="#0d0f15" stroke-width="6" opacity=".6"/>')


def paper(x, y, w=300, rot=-4):
    o = f'<g transform="translate({x},{y}) rotate({rot})"><path d="M0,0 H{w} L{w + 24},84 H-24Z" fill="#eee4c8" {OUT}/>'
    for i in range(4):
        o += f'<path d="M{16 - i * 4},{18 + i * 17} q20,-9 40,0 t40,0 t40,0 t40,0 t40,0" fill="none" stroke="#4a3a2a" stroke-width="5"/>'
    return o + '</g>'


def quill(x, y, t):
    a = sn(t * 9) * 7
    return (f'<g transform="translate({x + sn(t * 2.2) * 36:.1f},{y + sn(t * 9) * 5:.1f}) rotate({a:.1f})" {OUT}>'
            '<path d="M0,0 Q40,-90 130,-150 Q120,-70 40,-30Z" fill="#f4f0e4"/><path d="M0,0 L90,-110" fill="none" stroke-width="5"/></g>')


# 0-1 desk: the writer at work; on the wall a figure from his tales fades away
def _desk(ts, t):
    fade = max(0.0, 1 - cl((ts - 1.4) / 2.0))
    vanish = f'<g opacity="{fade * .55:.2f}">{human(1000, 1180, 1.0, t, "walk", coat="#9fb0c8", pants="#8a9ab4", skin="#c8d4e4", hair="#9fb0c8", hat=True)}</g>'
    puffs = ""
    if .1 < fade < .99:
        for i in range(7):
            u = (t * .7 + i / 7) % 1
            puffs += f'<circle cx="{950 + i * 18 + sn(t * 3 + i) * 20:.0f}" cy="{1100 - u * 380:.0f}" r="{8 + i % 3 * 5}" fill="#cfdcf0" opacity="{(1 - u) * .7:.2f}" stroke="none"/>'
    writer = human(540, 2150, 1.9, t, "wash", look=(sn(t * .5), .8), **BIERCE)
    return vanish + puffs + writer


SCENES["desk"] = dict(bg=room() + nightwin(840, 560, 330, 700),
                      mid='', fg=desk(1880) + paper(390, 1890) + quill(640, 1915, 0) + lamp(1070, 1900, 1.4)
                      + f'<rect x="120" y="1790" width="190" height="42" fill="#7a2c2c" {OUT}/><rect x="140" y="1832" width="190" height="46" fill="#2f5a4a" {OUT}/>',
                      glow=glow(1070, 1750, 600, "#ffcf70", .34), actor=dict(box=(150, 500, 1230, 2200), fn=_desk))


# 2 south: an old man with suitcase walks past a waiting steam train
def _south(ts, t):
    return human(min(820, 150 + ts * 150), 2210, 1.8, t, "walk", hat=True, hold="case", look=(1, 0), **BIERCE)


SCENES["south"] = dict(bg=sky("#20123a", "#c8785a") + stars(9002, 18, 400) + mesa(-80, 1500, 500, 300, "#4a2c3a", "#5e3844") + mesa(900, 1500, 560, 380, "#42283a", "#563446")
                       + ground(1500, "#6a4a38", 9003),
                       mid=f'<rect x="-20" y="1700" width="1390" height="40" fill="#3a2c22" {OUT}/>' + steam_engine(640, 1710, 1.25, 1.0, speed=0.0)
                       + f'<rect x="-20" y="1880" width="1390" height="540" fill="#5a4030" {OUT}/><path d="M-20,2030 H1370 M-20,2200 H1370" fill="none" stroke="#0d0f15" stroke-width="5" opacity=".6"/>',
                       fg=f'<rect x="60" y="1500" width="26" height="800" fill="#2a2420" {OUT}/>' + lamp(73, 1500, 1.2),
                       glow=glow(73, 1370, 320, "#ffd27a", .45), actor=dict(box=(0, 1300, 1250, 2300), fn=_south))


# 3 revolution: distant riders and smoke; he watches from a ridge
def sombrero_rider(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="#1c1020" stroke="#0d0f15" stroke-width="5">'
            '<path d="M-70,-90 Q0,-120 70,-90 Q90,-60 60,-50 L64,0 H50 L36,-46 H-30 L-52,0 H-66 L-54,-56 Q-90,-66 -70,-90Z"/>'
            '<path d="M56,-92 L90,-140 L120,-128 L110,-110 L92,-116 L72,-76Z"/><path d="M-20,-110 L-14,-170 H20 L24,-110Z"/><circle cx="4" cy="-182" r="18"/>'
            '<ellipse cx="4" cy="-196" rx="48" ry="11"/><path d="M-10,-196 Q4,-236 18,-196Z"/><path d="M20,-150 L70,-210" stroke-width="9"/></g>')


def _revolution(ts, t):
    o = ""
    for i, (x0, y0, k) in enumerate(((520, 1560, 1.0), (760, 1600, 1.15), (1040, 1545, .9))):
        o += sombrero_rider(x0 + (ts * 60) % 300, y0 + sn(t * 11 + i * 2) * 9, k)
    for i in range(5):
        u = (t * .22 + i / 5) % 1
        o += f'<circle cx="{1080 - u * 90:.0f}" cy="{1380 - u * 560:.0f}" r="{50 + u * 90:.0f}" fill="#4a3a48" opacity="{(1 - u) * .7:.2f}" stroke="none"/>'
    return o + human(340, 2200, 1.75, t, "point" if ts > 1.2 else "stand", hat=True, look=(1, -.2), **BIERCE)


SCENES["revolution"] = dict(bg=sky("#2a1230", "#e0804a") + mesa(-60, 1420, 460, 360, "#5a2c34", "#6e3a3c") + mesa(700, 1420, 520, 240, "#4e2832", "#62343a")
                            + ground(1430, "#7a4a34", 9004) + f'<rect x="1020" y="1340" width="150" height="110" fill="#2a1820" {OUT}/>',
                            mid=glow(1090, 1380, 240, "#ff7a2a", .7) + f'<path d="M-20,2020 Q260,1860 560,2070 Q900,2200 1370,2080 V2420 H-20Z" fill="#4a2e28" {OUT}/>',
                            fg=saguaro(1190, 2300, 1.7, "#1e3428"), glow=glow(700, 1200, 800, "#ff9a50", .2),
                            actor=dict(box=(0, 700, 1350, 2300), fn=_revolution))


# 4 ride: on horseback across the border into Chihuahua
def adobe(x, y, w, h, col="#b8784a", lit=True):
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{col}" {OUT}/><rect x="{x - 10}" y="{y - h - 22}" width="{w + 20}" height="26" fill="#8a5636" {OUT}/>'
            f'<rect x="{x + w * .18}" y="{y - h * .62}" width="{w * .2}" height="{h * .26}" fill="{"#f3c555" if lit else "#241a20"}" {OUT}/>'
            f'<path d="M{x + w * .55},{y} V{y - h * .55} Q{x + w * .68},{y - h * .7} {x + w * .81},{y - h * .55} V{y}Z" fill="#4a2c1e" {OUT}/>')


def _ride(ts, t):
    return rider(300 + ts * 130, 2170, 1.4, t, 1.0)


SCENES["ride"] = dict(bg=sky("#141838", "#c06a60") + stars(9005, 26, 600) + moon(240, 380, 90) + mesa(-100, 1520, 560, 420, "#46283a", "#5a3646")
                      + ground(1520, "#7a5238", 9006) + adobe(620, 1590, 220, 200) + adobe(860, 1620, 260, 250, "#c28a58") + adobe(1130, 1580, 200, 170, "#a86c44", False)
                      + f'<path d="M900,1370 V1120 H960 V1370 M890,1120 L930,1050 L970,1120Z" fill="#c28a58" {OUT}/>',
                      mid=road(1640, "#9a704a", 800, 60, 760) + signpost(390, 2010, "CHIHUAHUA", 1.35),
                      fg=saguaro(1230, 2380, 1.1, "#1e3428") + grass(2390, "#4a3a28", 9007, 12), glow=glow(900, 1500, 420, "#ffcf80", .2),
                      actor=dict(box=(0, 1150, 1350, 2300), fn=_ride))


# 5-6 letter: by lamplight he writes his last letter, then looks up toward the window
def _letter(ts, t):
    done = ts > 3.4
    writer = human(520, 2120, 2.0, t, "stand" if done else "wash", look=(1, -.5) if done else (.2, 1), **BIERCE)
    return writer


SCENES["letter"] = dict(bg=room("#3a2418", "#241610", "#46301f") + nightwin(820, 640, 360, 640, '<path d="M820,1180 L900,1080 L1000,1170 L1090,1060 L1180,1140 V1280 H820Z" fill="#0c1022"/>'),
                        mid='', fg=desk(1840) + paper(360, 1846, 340, -2) + quill(600, 1880, 0) + lamp(1050, 1860, 1.5)
                        + f'<rect x="170" y="1790" width="86" height="76" rx="14" fill="#20242e" {OUT}/><rect x="190" y="1770" width="46" height="26" fill="#8a6a2a" {OUT}/>',
                        glow=glow(1050, 1700, 620, "#ffbc60", .38) + glow(540, 1900, 300, "#ffe0a0", .2), actor=dict(box=(150, 1000, 950, 2150), fn=_letter))


# 7 gone: he walks off into the desert haze and fades; only the hat stays behind
def _gone(ts, t):
    k = cl(ts / 3.2)
    y = 2120 - 480 * k
    s = 1.75 - .95 * k
    a = 1 - cl((ts - 1.8) / 1.5)
    walker = f'<g opacity="{a:.2f}">{human(675 + sn(k * 3) * 40, y, s, t, "walk", back=True, **BIERCE)}</g>'
    hat = (f'<g transform="translate(790,{2160 - max(0, .5 - ts) * 200:.0f}) rotate({-8 + sn(t * 2) * 2:.1f})" {OUT}><ellipse cx="0" cy="0" rx="110" ry="28" fill="#2a2622"/>'
           '<path d="M-56,-4 Q-54,-90 0,-86 Q54,-90 56,-4 Q0,14 -56,-4Z" fill="#2a2622"/><path d="M-55,-20 Q0,-6 55,-20" fill="none" stroke="#7a2c2c" stroke-width="14"/></g>') if ts > .3 else ""
    dust = ""
    for i in range(16):
        u = (t * .3 + i / 16) % 1
        dust += f'<circle cx="{(u * 1500 - 80):.0f}" cy="{1500 + (i * 97) % 520 + sn(t * 2 + i) * 20:.0f}" r="{6 + i % 4 * 4}" fill="#d8b48a" opacity="{.35 * sn(u * math.pi):.2f}" stroke="none"/>'
    return walker + dust + hat


_tracks = "".join(f'<ellipse cx="{675 + (30 if i % 2 else -30) * (1 - i / 14):.0f}" cy="{2260 - i * 46}" rx="{26 - i * 1.4:.0f}" ry="{11 - i * .5:.0f}" fill="#4a2e26"/>' for i in range(13))
SCENES["gone"] = dict(bg=sky("#101434", "#8a5a6a") + stars(9008, 50, 900) + moon(675, 640, 170) + mesa(-160, 1620, 520, 260, "#3a2438", "#4c3044") + mesa(1000, 1620, 480, 300, "#36223a", "#4a2e44")
                      + ground(1610, "#6a4a40", 9009), mid=_tracks, fg=saguaro(110, 2330, 1.3, "#14241e"),
                      glow=glow(675, 1550, 520, "#e8b090", .22), actor=dict(box=(0, 900, 1350, 2260), fn=_gone))


# 8-9 crossroads: he stops, turns to us, then rides away
def _cross(ts, t):
    if ts < 3.0:
        return rider(640, 2150, 1.45, t, 0.0, wave=ts > 1.8)
    return rider(640 + (ts - 3.0) * 90, 2150, 1.45, t, 1.0)


SCENES["crossroads"] = dict(bg=sky("#080c24", "#4a3a5a") + stars(9010, 80, 1100) + moon(1060, 420, 110) + mesa(-100, 1640, 620, 360, "#2c1e34", "#3a2844")
                            + mesa(820, 1640, 640, 240, "#261a30", "#34243e") + ground(1640, "#4e3834", 9011),
                            mid=road(1660, "#765444", 675, 40, 300) + f'<path d="M-20,2040 H1370 V2190 H-20Z" fill="#765444" {OUT}/>'
                                + signpost(270, 2040, "?", 1.7),
                            fg=grass(2390, "#2a2420", 9012, 14), glow=glow(660, 1650, 420, "#b8a0d0", .16),
                            actor=dict(box=(0, 1150, 1350, 2300), fn=_cross))
