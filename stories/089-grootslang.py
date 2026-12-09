"""Scenes for 089-grootslang (South African diamond-cave monster). Animated: the Grootslang (new grootslang() rig) and fortune hunters (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
HUNT = dict(coat="#8a6a3a", pants="#3a2e26", hair="#5a3418", hat=True, mustache="#5a3418")
MATE = dict(coat="#4a5a78", pants="#2a2a34", hair="#17181d", hat=True)


def night(seed):
    return sky("#0a1030", "#7a4a5a") + stars(seed, 55, 900)


def mountains(y, seed):
    return (mesa(-120, y, 620, 520, "#4a3040", "#5e3c48") + mesa(780, y, 700, 640, "#42293a", "#573646")
            + mesa(380, y + 40, 520, 340, "#3a2434", "#4c3040"))


def aloe(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-14,0 L-8,-190 H8 L14,0Z" fill="#6a5238"/>'
    for a in (-80, -52, -26, 0, 26, 52, 80):
        o += f'<path d="M-13,0 Q-8,-70 0,-130 Q8,-70 13,0Z" transform="translate(0,-188) rotate({a})" fill="#4e7a5a"/>'
    return o + '</g>'


def gemrow(pts, t=0.0, r=26):
    cols = ("#9fe8ff", "#e8f6ff", "#b8d4ff", "#c8fff0")
    return "".join(gem(x, y, r + (i % 3) * 6, cols[i % 4], (i * 37) % 50 - 25) for i, (x, y) in enumerate(pts))


def twinkles(pts, t, r=34):
    return "".join(sparkle(x, y, r, t, i * 1.9) for i, (x, y) in enumerate(pts))


def cavewall(seed, base="#1c1620", rock="#2e2430"):
    r = random.Random(seed)
    o = f'<rect width="1350" height="2400" fill="{base}"/>'
    for _ in range(46):
        x, y = r.randint(-60, 1350), r.randint(0, 2300)
        a, b = r.randint(80, 200), r.randint(60, 140)
        o += f'<path d="M{x},{y + b} L{x + a * .2:.0f},{y} L{x + a * .75:.0f},{y - b * .2:.0f} L{x + a},{y + b * .7:.0f} L{x + a * .5:.0f},{y + b * 1.4:.0f}Z" fill="{rock}" stroke="#0d0f15" stroke-width="4" opacity=".75"/>'
    for i in range(9):
        x = -60 + i * 170
        h = r.randint(220, 460)
        o += f'<path d="M{x},-20 L{x + 76},{h} L{x + 160},-20Z" fill="#120e16" {OUT}/>'
    return o


import random

# 0 desert: a dark cave mouth full of sparkle, two bright eyes inside
_mouth = '<path d="M250,2020 Q250,1420 675,1390 Q1100,1420 1100,2020Z" fill="#07050a" stroke="#0d0f15" stroke-width="9"/>'
_rockring = ('<path fill-rule="evenodd" d="M70,2080 Q90,1330 675,1270 Q1260,1330 1280,2080Z M250,2080 Q250,1420 675,1390 Q1100,1420 1100,2080Z" '
             'fill="#5a3a34" stroke="#0d0f15" stroke-width="9"/><path d="M140,1700 l90,40 M1130,1620 l80,60 M420,1330 l40,60 M880,1320 l-30,70" fill="none" stroke="#0d0f15" stroke-width="6"/>')
_gp = [(330, 2000), (390, 1960), (460, 2010), (900, 2000), (970, 1950), (1020, 2010)]


def _desert(ts, t):
    k = cl((ts - .5) / 2.0)
    head = grootslang(675, 1860 - 150 * k, .86, t, "head", look=(sn(t * .7) * .6, .3))
    clip = '<defs><clipPath id="c89m"><path d="M250,2020 Q250,1420 675,1390 Q1100,1420 1100,2020Z"/></clipPath></defs>'
    return clip + f'<g clip-path="url(#c89m)" opacity="{.18 + .82 * k:.2f}">{head}</g>' + twinkles(_gp, t, 44)


SCENES["desert"] = dict(bg=night(8901) + moon(1010, 430, 130) + mountains(1560, 8902) + ground(1980, "#6a4634", 8903),
                        mid=_rockring + _mouth + gemrow(_gp),
                        fg=aloe(150, 2300, 1.5) + aloe(1240, 2180, 1.1), glow=glow(675, 1900, 420, "#8fe8ff", .28),
                        actor=dict(box=(250, 1380, 1100, 2060), fn=_desert))


# 1-2 rise: the full Grootslang rises out of its coils and trumpets
def _rise(ts, t):
    k = cl(ts / 2.2)
    tr = cl((ts - 3.2) / .6) * cl((5.4 - ts) / .6)
    return grootslang(640, 2120, 1.35, t, rise=.12 + .74 * k * k * (3 - 2 * k), trumpet=tr, look=(sn(t * .8) * .7, .4))


SCENES["rise"] = dict(bg=night(8904) + moon(250, 360, 120) + mountains(1900, 8905) + ground(1960, "#5e3e30", 8906),
                      mid=gemrow([(180, 2180), (260, 2230), (1080, 2200), (1170, 2150)]),
                      fg=aloe(80, 2380, 1.3), glow=glow(660, 1100, 600, "#8fe8ff", .14),
                      actor=dict(box=(0, 500, 1350, 2400), fn=_rise))


# 3-4 hole: cutaway of the Wonder Hole, a tunnel winding down to the sea
_tun = "M360,760 C260,1100 760,1150 640,1450 C540,1700 260,1700 380,1950 C470,2120 800,2050 1130,2060"


def _bez(p, u):
    a, b, c, d = p
    v = 1 - u
    return (v ** 3 * a[0] + 3 * v * v * u * b[0] + 3 * v * u * u * c[0] + u ** 3 * d[0],
            v ** 3 * a[1] + 3 * v * v * u * b[1] + 3 * v * u * u * c[1] + u ** 3 * d[1])


_segs = [((360, 760), (260, 1100), (760, 1150), (640, 1450)), ((640, 1450), (540, 1700), (260, 1700), (380, 1950)),
         ((380, 1950), (470, 2120), (800, 2050), (1130, 2060))]


def _path(u):
    u = cl(u) * 2.999
    return _bez(_segs[int(u)], u - int(u))


def _hole(ts, t):
    head_u = .16 + ts * .105
    pts = []
    for i in range(16):
        u = max(0.0, head_u - i * .017)
        x, y = _path(u)
        pts.append((x + sn(t * 7 - i * .9) * 14, y + sn(t * 6 - i) * 6))
    o = ""
    from toon import _cap
    o += _cap(list(reversed(pts)), 66, "#6a7a62")
    for x, y in pts[2::2]:
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="#c9c08a" stroke="none"/>'
    return o + grootslang(pts[0][0], pts[0][1], .48, t, "head", look=(.4, .6))


SCENES["hole"] = dict(
    bg=sky("#0a1030", "#7a4a5a") + stars(8907, 20, 450) + mountains(720, 8908)
       + f'<path d="M-20,720 H1370 V2420 H-20Z" fill="#6a4630" {OUT}/><path d="M-20,1120 Q500,1060 1370,1150 V2420 H-20Z" fill="#573826"/>'
         '<path d="M-20,1640 Q700,1560 1370,1680 V2420 H-20Z" fill="#442c20"/>'
       + f'<path d="M930,1960 Q1100,1900 1370,1930 V2200 Q1100,2240 940,2140Z" fill="#1f5a7a" {OUT}/>'
         '<path d="M1010,1990 q50,-26 100,0 t100,0 t100,0" fill="none" stroke="#9fd4f0" stroke-width="9"/>',
    mid=f'<path d="{_tun}" fill="none" stroke="#0d0f15" stroke-width="196"/><path d="{_tun}" fill="none" stroke="#180f14" stroke-width="180"/>'
        + f'<ellipse cx="360" cy="745" rx="130" ry="46" fill="#120c10" {OUT}/>'
        + gemrow([(250, 1030), (700, 1230), (560, 1560), (300, 1800), (560, 2110), (800, 2010)], r=18),
    fg=aloe(980, 740, .9) + aloe(110, 750, .7),
    glow=glow(600, 1500, 480, "#8fe8ff", .12), actor=dict(box=(0, 600, 1350, 2260), fn=_hole))


# 5 hunters: two fortune hunters walk up with lanterns and ropes to the hole
def _hunters(ts, t):
    a = min(430, 120 + ts * 200)
    b = min(200, -150 + ts * 210)
    return (human(b, 2200, 1.7, t + .4, "walk" if b < 200 else "stand", look=(1, .5), **MATE, hold="lantern")
            + human(a, 2170, 1.85, t, "walk" if a < 430 else "point", look=(1, .6), hold_l="lantern", **HUNT))


_rope = ('<g fill="none"><ellipse cx="690" cy="2230" rx="90" ry="34" stroke="#0d0f15" stroke-width="22"/><ellipse cx="690" cy="2230" rx="90" ry="34" stroke="#c9a86a" stroke-width="12"/>'
         '<ellipse cx="690" cy="2216" rx="66" ry="26" stroke="#0d0f15" stroke-width="22"/><ellipse cx="690" cy="2216" rx="66" ry="26" stroke="#c9a86a" stroke-width="12"/>'
         '<path d="M776,2224 Q870,2180 940,2120" stroke="#0d0f15" stroke-width="20"/><path d="M776,2224 Q870,2180 940,2120" stroke="#c9a86a" stroke-width="10"/></g>')
SCENES["hunters"] = dict(bg=night(8909) + moon(1040, 380, 110) + mountains(1620, 8910) + ground(1760, "#6a4634", 8911),
                         mid=f'<ellipse cx="1060" cy="2120" rx="260" ry="100" fill="#8a6044" {OUT}/><ellipse cx="1060" cy="2115" rx="200" ry="68" fill="#07050a" {OUT}/>' + _rope,
                         fg=aloe(60, 2390, 1.2), glow=glow(1060, 2090, 300, "#8fe8ff", .4) + glow(480, 1850, 380, "#ffd27a", .25),
                         actor=dict(box=(0, 1250, 1100, 2300), fn=_hunters))


# 6 gems: deep underground, the walls sparkle; the hunter stares in wonder
_wallg = [(150, 800), (270, 900), (1120, 720), (1230, 860), (980, 560), (330, 520), (1040, 1460), (1170, 1560), (1220, 1380),
          (130, 1500), (210, 1640), (940, 2080), (1100, 2130), (1210, 2040), (150, 2150), (700, 640), (560, 880), (860, 940)]


def _gems(ts, t):
    x = min(520, 260 + ts * 170)
    look = (sn(t * 1.6), -.8)
    return (human(x, 2170, 1.9, t, "walk" if x < 520 else "stand", expr="shocked" if x >= 520 else "calm", look=look, hold="lantern", **HUNT)
            + twinkles(_wallg, t, 52))


SCENES["gems"] = dict(bg=cavewall(8912, "#162030", "#28344a") + gemrow(_wallg, r=30),
                      mid=ground(2100, "#241c26", 8913) + gemrow([(860, 2200), (960, 2250), (1070, 2190), (250, 2280)], r=32),
                      fg='<path d="M-20,-20 H90 Q40,1200 130,2420 H-20Z" fill="#0c0a10" stroke="#0d0f15" stroke-width="8"/>',
                      glow=glow(700, 1700, 700, "#8fe8ff", .2), actor=dict(box=(0, 400, 1350, 2400), fn=_gems))


# 7 eyes: two lights blink in the dark, then the head comes forward; the hunter recoils
def _eyes(ts, t):
    k = cl((ts - 1.5) / .5)
    shut = 1.0 if (.7 < ts < .85) else 0.0
    eyes = ""
    if k < 1:
        for ex in (760, 950):
            eyes += (f'<ellipse cx="{ex}" cy="880" rx="52" ry="{4 if shut else 34}" fill="#8ff4ff" opacity="{cl(ts * 3) * (1 - k):.2f}"/>')
    head = f'<g opacity="{k:.2f}">{grootslang(855, 930 + (1 - k) * 60, 1.25, t, "head", look=(-.8, .8), trumpet=cl((ts - 2.0) / .5) * .8)}</g>' if k > 0 else ""
    hx = 400 - 100 * k
    return head + eyes + human(hx, 2200, 1.75, t, "scared" if ts > 1.4 else "stand", look=(1, -1), expr="shocked", **HUNT)


SCENES["eyes"] = dict(bg='<rect width="1350" height="2400" fill="#06050a"/>' + glow(850, 950, 700, "#183848", .8),
                      mid=ground(2150, "#17121a", 8914) + gemrow([(1020, 2210), (1130, 2260), (880, 2250)], r=28)
                          + f'<rect x="130" y="2150" width="70" height="90" rx="10" fill="#f3c555" {OUT}/><rect x="122" y="2134" width="86" height="20" fill="#3a3d49" {OUT}/>',
                      fg=f'<path d="M1370,-20 H1260 Q1310,1100 1200,2420 H1370Z" fill="#0b0910" {OUT}/>',
                      glow=glow(170, 2180, 380, "#ffd27a", .35), actor=dict(box=(0, 450, 1350, 2330), fn=_eyes))


# 8-9 offer: the hunter holds up one stone; the great head leans in close
def _offer(ts, t):
    lean = cl(ts / 3.0)
    snake = grootslang(950 - 70 * lean, 960 + 170 * lean, 1.05 + .12 * lean, t, "head", look=(-.9, 1.0), flip=False)
    man = human(380, 2190, 1.8, t, "reach", look=(1, -1), expr="scared", **HUNT)
    # the stone floats just above his outstretched hand
    return snake + man + gem(752, 1580 + sn(t * 3) * 3, 56, "#c8f8ff") + sparkle(790, 1545, 70, t, 0) + sparkle(720, 1610, 46, t, 2.4)


SCENES["offer"] = dict(bg=cavewall(8915) + gemrow([(140, 700), (250, 560), (180, 1300), (1200, 1700), (1090, 1820), (1180, 1950)], r=28),
                       mid=ground(2140, "#241c26", 8916) + gemrow([(700, 2230), (810, 2200), (900, 2260), (1010, 2210), (1130, 2250), (620, 2280)], r=34),
                       fg='', glow=glow(755, 1580, 320, "#8fe8ff", .5), actor=dict(box=(0, 500, 1350, 2330), fn=_offer))
