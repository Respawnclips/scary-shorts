"""Scenes for 126-stewart-grave (the theft of A. T. Stewart's body, New York 1878). Animated: the grave robbers, the sexton, the man with the ransom (human rig)."""
import math
from toon import *
from toon import _limb

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ROB = dict(coat="#2a2c36", pants="#1c1e26", hat=True, mask="#14151c")


def brick(x, y, w, h, col="#7a4238", lit="#f3c555", cols=4, rows=3):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" {OUT}/><rect x="{x - 20}" y="{y - 40}" width="{w + 40}" height="46" fill="#4a2a28" {OUT}/>'
    cw = w / cols
    for i in range(cols):
        for j in range(rows):
            o += f'<path d="M{x + i * cw + 24},{y + 80 + j * 190} v120 h{cw - 48} v-120 q{-(cw - 48) / 2},-50 {-(cw - 48)},0Z" fill="{lit if (i + j) % 2 == 0 else "#2a2434"}" {OUT}/>'
    return o


def cobbles(y, col="#4a4654"):
    o = f'<rect x="-20" y="{y}" width="1400" height="{2420 - y}" fill="{col}" {OUT}/>'
    for j, yy in enumerate(range(y + 40, 2400, 70)):
        for x in range(-40 + (j % 2) * 55, 1400, 112):
            o += f'<ellipse cx="{x}" cy="{yy}" rx="46" ry="22" fill="#5a5666" stroke="#33303e" stroke-width="4"/>'
    return o


def gaslamp(x, y):
    return (f'<g {OUT}><rect x="{x - 10}" y="{y - 560}" width="20" height="560" fill="#22242e"/><path d="M{x - 44},{y - 560} L{x - 30},{y - 660} H{x + 30} L{x + 44},{y - 560}Z" fill="#f7d76e"/>'
            f'<path d="M{x - 50},{y - 660} L{x},{y - 700} L{x + 50},{y - 660}Z" fill="#22242e"/></g>')


def bell(x, y, s, a):
    return (f'<g transform="translate({x},{y}) rotate({a:.1f}) scale({s})" {OUT}><path d="M0,0 v30" fill="none"/><path d="M-60,130 Q-48,116 -44,70 Q-40,30 0,30 Q40,30 44,70 Q48,116 60,130Z" fill="#d8a93a"/><circle cx="{sn(a / 8) * 18:.0f}" cy="142" r="14" fill="#8a6a1e"/></g>')


# 1. New York, 1878: the grand store, the merchant strolls by
def _city(ts, t):
    return human(200 + 130 * ts, 2180, 1.45, t, "walk", coat="#23283a", pants="#3a3a44", hat=True, beard="#b8b4ac")


SCENES["city"] = dict(bg=sky("#1c1a3a", "#c8826a") + stars(21, 30, 500) + brick(120, 600, 1100, 1180, "#8a4a3c", cols=5, rows=6),
                      mid=f'<rect x="250" y="470" width="840" height="120" fill="#e8dcc0" {OUT}/><text x="670" y="558" font-size="84" font-weight="bold" fill="#3a2a20" text-anchor="middle" font-family="DejaVu Serif">STEWART &amp; CO.</text>'
                      + cobbles(1800) + gaslamp(170, 1920) + gaslamp(1180, 1920), fg="", glow=glow(170, 1310, 260, "#ffd070", .4) + glow(1180, 1310, 260, "#ffd070", .4),
                      actor=dict(box=(0, 1350, 1350, 2400), fn=_city), focus=[.4, .75])


# 2. night: two masked men creep into the churchyard
def _rob(ts, t):
    k = cl(ts / 2.6)
    a = human(-60 + 520 * k, 2190, 1.5, t, "walk" if k < 1 else "stand", hold="lantern", look=(sn(t * 1.6), 0), **ROB)
    b = human(-330 + 520 * k, 2260, 1.4, t + .4, "walk" if k < 1 else "stand", hold="stick", look=(sn(t * 1.9 + 2), 0), **ROB)
    return b + a


_yard = gravestone(1000, 1880, 1.6) + gravestone(1210, 2000, 1.2) + gravestone(150, 1820, 1.1) + gravestone(780, 1800, .9)
SCENES["churchyard"] = dict(bg=sky("#080a1c", "#2a3050") + stars(22, 60, 900) + moon(1050, 420, 110) + church(380, 1640, 1.8),
                            mid=ground(1700, "#22281f") + _yard, fg=fence(2420, 520) if False else grass(2360, "#141a14", 23, 14), glow=glow(600, 1900, 420, "#ffc870", .2),
                            actor=dict(box=(0, 1100, 1350, 2400), fn=_rob), focus=[.4, .75])


# 3. morning: the sexton finds the slab moved
def _sexton(ts, t):
    mode = "walk" if ts < 1.0 else "scared"
    return human(80 + 260 * min(ts, 1.0), 2150, 1.8, t, mode, coat="#4a4038", pants="#2c2a30", hair="#c8c4bc", look=(1, .6), expr="calm" if ts < 1.0 else "shocked")


_hole = (f'<path d="M620,2060 L1180,2040 L1270,2300 L560,2320Z" fill="#0b0a10" {OUT}/>'
         f'<path d="M930,1900 L1330,1930 L1340,2100 L960,2060Z" fill="#9aa0ae" {OUT}/><path d="M1000,1950 l260,20 M1010,1995 l220,18" stroke="#5a6070" stroke-width="12" fill="none"/>')
SCENES["empty"] = dict(bg=sky("#6a7aa0", "#e8b890") + church(1000, 1680, 1.5) + bare_tree(120, 1700, 1.3, 24, "#3a3038"),
                       mid=ground(1720, "#4a5238") + gravestone(820, 1870, 1.5) + _hole, fg="", glow=glow(300, 800, 700, "#ffe0b0", .25),
                       actor=dict(box=(0, 1200, 850, 2400), fn=_sexton), focus=[.55, .78], fog=True)


# 4. ransom letters: the lawyer reads by lamplight
def _letter(ts, t):
    o = human(560, 2200, 1.75, t, "reach", hold="paper", coat="#2c3448", hair="#8a8078", mustache="#8a8078", expr="calm" if ts < 1.2 else "shocked", look=(1, .3))
    for k in range(3):
        u = cl(ts * 1.1 - k * .7)
        o += (f'<g transform="translate({1100 - k * 70},{500 + 1180 * u + k * 30:.0f}) rotate({30 * (1 - u) + k * 14 - 12:.0f})" {OUT}><rect x="-110" y="-70" width="220" height="140" fill="#ece4cc"/>'
              '<path d="M-110,-70 L0,10 L110,-70" fill="none"/><circle cy="14" r="22" fill="#a8242e"/></g>')
    return o


SCENES["letter"] = dict(bg='<rect width="1350" height="2400" fill="#2c2030"/>' + "".join(f'<path d="M{x},0 V1700" stroke="#3a2a3c" stroke-width="40"/>' for x in range(60, 1350, 180))
                        + f'<rect x="140" y="300" width="420" height="560" fill="#1a2040" {OUT}/><path d="M350,300 v560 M140,580 h420" stroke="#6a4a30" stroke-width="22"/>' + moon(460, 430, 50),
                        mid=f'<rect x="-20" y="1700" width="1400" height="720" fill="#4a3020" {OUT}/>',
                        fg=f'<rect x="-20" y="1940" width="1400" height="480" fill="#6a4426" {OUT}/><rect x="1080" y="1800" width="120" height="140" fill="#f3c555" {OUT}/><path d="M1060,1800 h160 l-30,-70 h-100Z" fill="#3a6a4a" {OUT}/>',
                        glow=glow(1140, 1800, 700, "#ffc060", .35), actor=dict(box=(0, 500, 1350, 2400), fn=_letter), focus=[.5, .45], fog=False)


# 5. midnight: a man drives out alone with the money
def _drive(ts, t):
    x = 120 + 140 * ts
    bob = abs(sn(t * 7)) * 10
    o = f'<g transform="translate(0,{-bob:.1f})">' + human(x + 40, 1990, 1.15, t, "stand", coat="#2c3448", hat=True, look=(1, 0), expr="scared")
    o += f'<g {OUT}><path d="M{x - 190},1840 H{x + 190} L{x + 150},1990 H{x - 150}Z" fill="#5a2c24"/><path d="M{x + 190},1880 L{x + 420},1900" fill="none" stroke-width="16"/></g>'
    o += lantern(x + 190, 1810, 1.6) + glow(x + 200, 1790, 260, "#ffd070", .45)
    for wx in (x - 110, x + 110):
        a = t * 260
        o += (f'<g transform="translate({wx},2010) rotate({a:.0f})"><circle r="92" fill="none" stroke="#0d0f15" stroke-width="30"/><circle r="92" fill="none" stroke="#8a5a2e" stroke-width="16"/>'
              '<path d="M-88,0 H88 M0,-88 V88 M-62,-62 L62,62 M-62,62 L62,-62" stroke="#8a5a2e" stroke-width="10"/></g>')
    o += "</g>"
    # horse
    hx = x + 520
    for k, lx in enumerate((-110, -60, 70, 120)):
        a = sn(t * 8 + k * 1.7) * 24
        o += f'<g transform="translate({hx + lx},1920) rotate({a:.1f})">{_limb(0, 0, 0, 165, 30, "#4a3428")}</g>'
    o += (f'<g transform="translate(0,{-bob:.1f})" {OUT}><ellipse cx="{hx}" cy="1880" rx="170" ry="92" fill="#4a3428"/><path d="M{hx + 100},1860 L{hx + 180},1690 L{hx + 280},1740 L{hx + 268},1788 L{hx + 208},1776 L{hx + 170},1900Z" fill="#4a3428"/>'
          f'<path d="M{hx + 186},1694 l4,-56 l34,48Z" fill="#4a3428"/><circle cx="{hx + 218}" cy="1726" r="9" fill="#fff" stroke-width="3"/><path d="M{hx + 170},1700 Q{hx + 90},1760 {hx + 100},1850 M{hx - 160},1840 q-90,30 -60,140" fill="none" stroke="#1c120e" stroke-width="30"/></g>')
    return o


SCENES["drive"] = dict(bg=sky("#060818", "#283258") + stars(25, 80, 1100) + moon(960, 500, 140) + treeline(1760, "#0e1420", seed=26, hmin=300, hmax=640),
                       mid=ground(1900, "#1e2420") + road(1900, x=675, far=400, near=900) if False else ground(1900, "#1e2420") + '<path d="M-20,2060 H1370 V2300 H-20Z" fill="#4a3c30"/>',
                       fg=grass(2370, "#0e140e", 27, 14), glow="", actor=dict(box=(0, 1400, 1350, 2300), fn=_drive), focus=[.45, .78])


# 6. masked men hand over the heavy sack
def _sack(x, y):
    return (f'<g transform="translate({x},{y})" {OUT}><path d="M-60,-150 Q-190,40 -100,110 Q0,150 100,110 Q190,40 60,-150Z" fill="#9a8258"/>'
            '<path d="M-60,-150 Q-80,-220 -20,-190 Q0,-230 30,-190 Q90,-214 60,-150Z" fill="#9a8258"/><path d="M-62,-148 H62" stroke="#4a3418" stroke-width="18" fill="none"/></g>')


def _deal(ts, t):
    k = cl((ts - .6) / 1.8)
    o = human(1060, 2210, 1.75, t, "reach", flip=True, look=(-1, 0), **ROB) + human(1250, 2130, 1.45, t + 1, "stand", look=(-1, 0), **ROB)
    o += human(280, 2220, 1.75, t, "reach", coat="#2c3448", hat=True, look=(1, 0), expr="scared")
    o += _sack(790 - 240 * k, 1830 + sn(t * 3) * 8)
    return o


SCENES["handover"] = dict(bg=sky("#04060f", "#1c2440") + stars(28, 70, 1000) + moon(675, 560, 90, "#d8d4c0") + treeline(1700, "#0a0f1a", seed=29, hmin=380, hmax=800),
                          mid=ground(1820, "#1a201c") + signpost(300, 2000, "WESTCHESTER", 1.3), fg=grass(2370, "#0c120c", 30, 14),
                          glow=glow(675, 2000, 620, "#ffc870", .16), actor=dict(box=(0, 1100, 1350, 2400), fn=_deal), focus=[.5, .73])


# 7. the new tomb: someone touches it and every bell rings
def _bells(ts, t):
    ring = ts > 1.3
    a = sn(t * 11) * 34 if ring else sn(t * 1.5) * 3
    o = "".join(bell(x, 560, 1.5, a * d) for x, d in ((360, 1), (675, -1), (990, 1)))
    if ring:
        for k in range(3):
            r = 110 + ((t * 320 + k * 120) % 360)
            o += f'<circle cx="675" cy="660" r="{r:.0f}" fill="none" stroke="#ffe9a0" stroke-width="10" opacity="{max(0, 1 - r / 470):.2f}"/>'
    o += human(360 if not ring else 360 - 60 * cl(ts - 1.3), 2220, 1.6, t, "scared" if ring else "reach", look=(0, -1) if ring else (1, 0), **ROB)
    return o


_tomb = (f'<g {OUT}><rect x="640" y="1760" width="520" height="340" fill="#b8bcc8"/><path d="M600,1760 L900,1600 L1200,1760Z" fill="#9aa0ae"/><rect x="760" y="1850" width="280" height="250" fill="#5a6070"/></g>'
         '<path d="M900,1600 V700 M900,700 H675" fill="none" stroke="#c9a24a" stroke-width="8" stroke-dasharray="22 14"/>')
SCENES["bells"] = dict(bg='<rect width="1350" height="2400" fill="#1a1c30"/>' + "".join(f'<path d="M{x},1500 V560 Q{x},260 {x + 150},160 Q{x + 300},260 {x + 300},560 V1500Z" fill="#2c3154" {OUT}/>' for x in (80, 525, 970))
                       + f'<rect x="120" y="500" width="1110" height="60" fill="#5a3a22" {OUT}/>',
                       mid=f'<rect x="-20" y="2080" width="1400" height="340" fill="#4a4654" {OUT}/>' + _tomb, fg="", glow=glow(675, 650, 620, "#ffd070", .2),
                       actor=dict(box=(0, 130, 1350, 2400), fn=_bells), focus=[.45, .72], fog=False)
