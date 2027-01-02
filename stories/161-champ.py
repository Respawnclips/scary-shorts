"""Scenes for 161-champ (Champ, the lake monster of Lake Champlain, New York / Vermont, USA). Top style: see champ_rig.py."""
from toon import *
from silbon_rig import *
from champ_rig import *
from pukwudgie_rig import pines

SCENES = {}


def oars_fg(t, y=2350):
    """Two oars of the viewer's own boat: shafts come in from the bottom corners, the blades rest on the water."""
    o = ""
    for g, x in ((-1, 215), (1, 1135)):
        bx = x + sn(t * .8 + g) * 6; by = y + sn(t * 1.1 + g * 2) * 5
        sx, sy = bx + g * 330, by + 330
        o += ln(f"M{sx:.0f},{sy:.0f} L{bx:.0f},{by:.0f}", INK, 40) + ln(f"M{sx:.0f},{sy:.0f} L{bx:.0f},{by:.0f}", "#a88052", 26) + ln(f"M{sx - g * 20:.0f},{sy + 20:.0f} L{bx:.0f},{by:.0f}", "#d8b880", 5, .7)
        o += f'<g transform="translate({bx:.0f},{by:.0f}) rotate({g * -18})">' + sh("M-62,-44 Q0,-62 62,-44 L78,0 Q0,30 -78,0Z", "#8a6238", w=6, sx=6, sy=3, extra=ln("M-56,-16 Q0,-4 56,-16", "#d8b880", 4, .6)) + '</g>'
        o += rings(bx, by + 18, t + g, 3, .55, "#c8dcec", 2.6)
    return o


def above(y, body, x0=-40, x1=1400):
    """Cut a far-away creature off at the water line (no plate over the lake)."""
    i = uid(); return f'<clipPath id="{i}"><rect x="{x0}" y="{y - 2400}" width="{x1 - x0}" height="2400"/></clipPath><g clip-path="url(#{i})">{body}</g>'


def _shore(ts, t):
    k = ease((ts - 1.2) / 3.2)
    o = f'<g style="filter:brightness(.42) saturate(.6)">' + above(1606, champ(1010, 1610, .17, t, "stand", look=(.5, 0), rise=mix(.25, 1, k), feet=False)) + '</g>'
    o += rings(1010, 1610, t, 2, .16, "#ffc890", 3.4)
    bx = 560 + 16 * ts
    o += lantern_light(bx + 1.15 * 268, 2130 - 1.15 * 128, t, 1.3) + rowboat(bx, 2130, 1.15, t, rowing=1.0, look=(.6, 0))
    o += rings(bx, 2150, t, 3, 1.1, "#ffd8b0", 3.0)
    return o + reeds(t, 2430, 430, 22, "#07080c", 4)


SCENES["shore"] = dict(
    bg=sky("#1a1838", "#f0935a") + stars(71, 60, 700) + glow(900, 1480, 1000, "#ffb070", .5) + streaks(900, 1400, "#5a2c52", 10, 3, .7) + streaks(1300, 1500, "#ffc080", 5, 4, .35)
       + texture(ridge(1470, "#3e2c4e", 2, 120, sd=5) + ridge(1505, "#241c34", 5, 70), .004, .01, .4, 6) + pines(1530, "#160f20", 7, 120, 260, 56, sd=2),
    mid=lake(1525, "#7a4a62", "#0b0f16", "#ffc890", 2, 26, 900, "#ffc890") + mist(1545, "#e8a080", .3, 36),
    fg="", glow=glow(900, 1480, 800, "#ffb070", .2), actor=dict(box=(0, 1300, 1350, 2400), fn=_shore), focus=[.6, .7], cap=.84)


def _champ(ts, t):
    rz = ease(ts / 2.4); lk = (.55 + .35 * sn(t * .5), .1)
    o = champ(470, 2130, 1.1, t, "stand", look=lk, rise=rz, mouth=.12 + .1 * sn(t * .9))
    o += lakefront(2130, t, "#1a2e46", "#03070c", "#b8d4ec", 320, 5) + rings(960, 2150, t, 4, 1.0, "#dff0f4", 3.4) + rings(560, 2150, t + 1, 3, 1.2, "#dff0f4", 4.0)
    return o + reeds(t, 2440, 330, 20, "#04070b", 6, -60, 420) + reeds(t, 2440, 300, 16, "#04070b", 8, 980, 1410)


SCENES["champ"] = dict(
    bg=sky("#060b1c", "#274060") + stars(72, 110, 1200) + bigmoon(780, 1150, 340, "#eef0dc", .45) + streaks(800, 1500, "#0b1430", 10, 7, .8)
       + texture(ridge(1480, "#0c1628", 3, 130, sd=4) + ridge(1520, "#070e1a", 6, 80), .004, .01, .4, 8) + pines(1545, "#050a12", 9, 140, 300, 60, sd=2),
    mid=lake(1545, "#1c3250", "#04080e", "#a8c8e0", 3, 26, 780, "#f4f0d8") + mist(1575, "#90a8d0", .34, 50),
    fg="", glow=glow(780, 1150, 900, "#dfe8ff", .2), actor=dict(box=(0, 700, 1350, 2400), fn=_champ), focus=[.62, .55], cap=.85)


def _loom(ts, t):
    k = ease((ts - .2) / 3.0); al = ease((ts - 1.3) / .9)
    o = champ(1100, 1780, 1.02, t, "loom", flip=True, k=k, look=(.6, .3), rise=ease(ts / 1.2), mouth=.0 + .35 * k)
    o += lakefront(1780, t, "#10343a", "#03090a", "#9ad0c0", 300, 7) + rings(1020, 1800, t, 3, 1.0, "#bfe8dc", 3.6)
    o += lantern_light(600 - 1.25 * 268, 2150 - 1.25 * 128, t, 1.6) + rowboat(600, 2150, 1.25, t, flip=True, rowing=1.0, alarm=al, look=(.4 + .5 * al, .2), lantern=True)
    o += rings(600, 2170, t, 3, 1.3, "#ffd8b0", 3.0)
    return o + reeds(t, 2440, 260, 18, "#03080a", 10, -60, 300) + reeds(t, 2440, 330, 18, "#03080a", 11, 1000, 1410)


SCENES["loom"] = dict(
    bg=sky("#03100f", "#1d4a48") + stars(73, 60, 900) + glow(300, 1150, 800, "#9ad0c0", .16) + bigmoon(250, 1020, 120, "#cfe8e0", .4) + streaks(800, 1500, "#08221f", 10, 9, .8)
       + texture(ridge(1480, "#0a2224", 4, 120, sd=5) + ridge(1515, "#061614", 7, 70), .004, .01, .4, 9) + pines(1540, "#04100f", 11, 160, 340, 60, sd=2),
    mid=lake(1540, "#143c40", "#03090a", "#9ad0c0", 4, 26, 250, "#cfe8e0") + mist(1575, "#78b0a8", .42, 60) + mist(1940, "#78b0a8", .22, 50),
    fg="", glow=glow(250, 1020, 700, "#a8e0d0", .16), actor=dict(box=(0, 700, 1350, 2400), fn=_loom), focus=[.5, .62], cap=.86)


def _swim(ts, t):
    o = lighthouse(230, 1610, 440, t, sd=0) + sh("M-90,1640 Q180,1540 240,1600 Q330,1590 430,1650 Q200,1700 -90,1660Z", "#0c1218", w=4, sx=6, sy=3)
    x = 170 + 40 * ts; y = 1860
    o += champ(x, y, 1.02, t, "swim", look=(.7, .1), mouth=.05)
    o += lakefront(y, t, "#3a4e64", "#060b10", "#d8ecf8", 300, 9) + rings(x + 300, y + 16, t, 3, .8, "#e8f4fc", 2.8) + rings(x - 120, y + 22, t + .6, 3, 1.2, "#e8f4fc", 3.2)
    for j in (-1, 1): o += ln(f"M{x + 330:.0f},{y + 12:.0f} L{x - 150:.0f},{y + 12 + j * 70 + 18:.0f}", "#e8f4fc", 3, .3)          # wake
    return o + reeds(t, 2440, 300, 20, "#04070b", 12, -60, 520) + reeds(t, 2440, 260, 12, "#04070b", 13, 1080, 1410)


SCENES["swim"] = dict(
    bg=sky("#0c1622", "#7a8aa0") + stars(74, 20, 500) + glow(680, 1450, 1000, "#c8d8e8", .32) + streaks(900, 1500, "#2a3a50", 10, 9, .7) + streaks(1250, 1520, "#d8e4ee", 6, 10, .3)
       + texture(ridge(1495, "#2a3c50", 5, 110, sd=5) + ridge(1530, "#18242f", 8, 70, sd=2), .004, .01, .4, 10) + pines(1545, "#0a121a", 12, 120, 260, 56, sd=2),
    mid=lake(1545, "#4a5e74", "#070c12", "#c8dce8", 5, 26, None) + mist(1575, "#a8b8c8", .44, 50),
    fg="", glow="", actor=dict(box=(0, 1100, 1350, 2400), fn=_swim), focus=[.55, .72], cap=.85)


def _steamer(ts, t):
    o = steamer(250 + 95 * ts, 1690, .78, t)
    o += lakefront(1690, t, "#5a3448", "#0d0f18", "#ffc090", 140, 12, 0, 1350) + rings(300 + 95 * ts, 1700, t, 2, 1.5, "#ffd8b0", 3.0)
    o += above(2014, champ_front(1040, 2010, .52, t, look=(-.9, 0), k=0.0)) + rings(1040, 2016, t, 3, .8, "#ffd8b0", 3.4) + ln("M930,2014 Q1040,2022 1150,2014", "#ffd8b0", 3, .5)
    o += dockpost(230, 2440, .9, t)
    return o + reeds(t, 2440, 220, 14, "#07080c", 15, 380, 1410)


SCENES["steamer"] = dict(
    bg=sky("#1c1030", "#f08a50") + stars(75, 30, 500) + glow(300, 1500, 1000, "#ffb060", .5) + streaks(900, 1450, "#6a2c4a", 10, 13, .7) + streaks(1280, 1500, "#ffc080", 6, 14, .4)
       + texture(ridge(1465, "#4a2a4a", 6, 120, sd=4) + ridge(1505, "#2a1a34", 9, 80, sd=2), .004, .01, .4, 11) + pines(1530, "#1a0e22", 13, 120, 250, 56, sd=2),
    mid=lake(1525, "#8a4a5a", "#0d0f18", "#ffc090", 6, 26, 300, "#ffc890") + mist(1550, "#e8a080", .28, 40),
    fg="", glow=glow(300, 1500, 800, "#ffb070", .22), actor=dict(box=(0, 900, 1350, 2400), fn=_steamer), focus=[.5, .66], cap=.86)


def _deep(ts, t):
    o = ""
    for j in range(7):
        x = 150 + j * 190 + 60 * sn(t * .25 + j); w = 90 + 40 * sn(j * 2.1 + t * .3)
        o += f'<path d="M{x - w * .4:.0f},260 L{x + w * .4:.0f},260 L{x + 260 + w:.0f},2100 L{x + 80 - w:.0f},2100Z" fill="#a8f0e0" opacity="{.05 + .03 * sn(j + t * .6):.3f}" {ND}/>'
    for j in range(5): o += blurred(f'<path d="M{150 + j * 290},2440 q{sn(t * .9 + j) * 30},-200 {sn(t * 1.1 + j * 2) * 60},-{330 + j * 30}" stroke="#0a2a24" stroke-width="{26 - j * 2}" fill="none" stroke-linecap="round"/>', 2)
    x = 170 + 50 * ts
    o += f'<g style="filter:brightness(.8)">' + champ(x, 1250, .92, t, "under", look=(.5, .2 * sn(t * .6)), mouth=.05) + '</g>'
    for j in range(22):
        u = ((t * .16 + j * .0455) % 1); o += f'<circle cx="{(j * 137) % 1350 + 14 * sn(t * 1.3 + j):.0f}" cy="{2300 - u * 2000:.0f}" r="{3 + (j % 4) * 2}" fill="#d8fff4" opacity="{.5 * sn(u * 3.14):.2f}" {ND}/>'
    for j in range(16):                                                                                              # small fish
        fx = (j * 211 + t * (60 + j % 4 * 15)) % 1500 - 80; fy = 700 + (j * 97) % 900 + 20 * sn(t + j)
        o += f'<path d="M{fx:.0f},{fy:.0f} q16,-9 32,0 q-16,9 -32,0 M{fx + 32:.0f},{fy:.0f} l10,-7 v14Z" fill="#0a3034" opacity=".7" {ND}/>'
    return o


_bed = "".join(f'<ellipse cx="{(i * 173) % 1400}" cy="{2300 + (i * 61) % 90}" rx="{90 + (i * 37) % 120}" ry="{40 + (i * 29) % 40}" fill="#0a2e30" stroke="none"/>' for i in range(12))
_wreck = ('<g transform="translate(1030,2230) rotate(-14)">' + sh("M-200,-40 Q-120,40 0,50 Q120,40 210,-50 Q100,-18 0,-16 Q-100,-16 -200,-40Z", "#1e4a48", w=5, sx=6, sy=3, extra="".join(ln(f"M-180,{-30 + i * 16} Q0,{-6 + i * 16} 190,{-40 + i * 16}", "#0a2624", 3) for i in range(3))) + '</g>')
SCENES["deep"] = dict(
    bg=(f'<defs><linearGradient id="dp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3aa0a0"/><stop offset=".22" stop-color="#14606a"/><stop offset=".6" stop-color="#062c38"/><stop offset="1" stop-color="#010608"/></linearGradient></defs><rect width="1350" height="2400" fill="url(#dp)"/>'
        + glow(640, 200, 900, "#d8fff0", .55) + texture('<rect x="-20" y="2250" width="1400" height="200" fill="#061c20"/>' + _bed, .01, .03, .5, 5) + _wreck
        + f'<path d="M-20,250 Q340,230 700,256 T1380,246 L1380,-20 L-20,-20Z" fill="#dffff6" opacity=".45" stroke="none"/>'),
    mid="", fg=f'<rect width="1350" height="2400" fill="#010a0c" opacity=".1" stroke="none"/>', glow=glow(640, 260, 700, "#c8fff0", .2), actor=dict(box=(0, 240, 1350, 2440), fn=_deep), focus=[.5, .52], cap=.84)


def _end(ts, t):
    k = ease(ts / 2.6)
    o = champ_front(675, 2250, 1.9, t, look=(0, 0), k=k, mouth=.15 * k)
    o += lakefront(2250, t, "#14223e", "#02050a", "#c0d8f0", 260, 17) + rings(675, 2262, t, 4, 1.6, "#dfeefa", 3.0)
    return o + oars_fg(t, 2330)


SCENES["end"] = dict(
    bg=sky("#03050e", "#162040") + stars(76, 140, 1400) + bigmoon(675, 1000, 300, "#eef0dc", .5) + streaks(700, 1500, "#0a1228", 10, 16, .8)
       + texture(ridge(1560, "#0a1226", 7, 90, sd=4), .004, .01, .4, 12) + pines(1585, "#050810", 14, 120, 260, 56, sd=2),
    mid=lake(1585, "#18284a", "#03060c", "#a8c0e0", 7, 26, 675, "#f4f0d8") + mist(1610, "#90a8d0", .3, 44),
    fg="", glow=glow(675, 1000, 900, "#dfe8ff", .2), actor=dict(box=(0, 700, 1350, 2400), fn=_end), focus=[.5, .6], cap=.86)
