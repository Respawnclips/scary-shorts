"""Scenes for 116-cardiff-giant (New York, 1869). Animated: diggers, George Hull and his helper, the crowd, the expert."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def man(x, y, s, t, mode="stand", flip=False, expr="calm", look=(1, 0), coat="#5a6a3a", hat=True, **kw):
    return human(x, y, s, t, mode, coat=coat, pants="#3a3430", hat=hat, flip=flip, expr=expr, look=look, **kw)


def hull(x, y, s, t, mode="stand", flip=False, expr="calm", look=(1, 0)):
    return human(x, y, s, t, mode, coat="#3a2c4a", pants="#2a2a34", hat=True, flip=flip, expr=expr, look=look, beard="#4a3020", mustache="#4a3020")


def room(wall="#3a2c30", fy=1900, floor="#241a1c"):
    return (f'<rect width="1350" height="2400" fill="{wall}"/><rect y="{fy}" width="1350" height="{2400 - fy}" fill="{floor}" {OUT}/>'
            f'<rect y="{fy - 70}" width="1350" height="70" fill="#2a1f22" {OUT}/>')


# 1. the discovery
def _pit(ts, t):
    o = digger(230, 1700, 1.5, t, "gaze", look=(1, 1)) + digger(1120, 1700, 1.5, t, "gaze", flip=True, look=(-1, 1))
    a = ease((ts - 3.6) / .5)
    if a > 0:
        o += (f'<g transform="translate(675,560) rotate({-4 + 2 * sn(t * 2):.1f}) scale({.4 + .6 * a:.2f})" opacity="{a:.2f}" {OUT}><rect x="-420" y="-200" width="840" height="400" fill="#e8e0c8"/>'
              '<text y="-100" font-size="80" font-weight="bold" fill="#17120d" stroke="none" text-anchor="middle">THE DAILY NEWS</text>'
              '<text y="40" font-size="150" font-weight="bold" fill="#8a1a22" stroke="none" text-anchor="middle">GIANT!</text>'
              '<path d="M-380,100 H380 M-380,140 H380 M-380,180 H200" stroke-width="10"/></g>')
    return o


SCENES["pit"] = dict(
    bg=sky("#101428", "#4a4a6a") + stars(161, 70, 900) + moon(1100, 380, 100) + hill_night(1650, "#1c2a22", 3, 160) + ground(1700, "#2f2a22", 6),
    mid=(f'<ellipse cx="675" cy="2050" rx="640" ry="360" fill="#14100c" {OUT}/><ellipse cx="675" cy="2060" rx="560" ry="300" fill="#1e1812"/>'
         + giant_stone(675, 2090, 760) + torch(120, 1900, 1.2) + torch(1230, 1900, 1.2)),
    fg=grass(2390, "#1a2a20", 162, 16), glow=glow(675, 2050, 700, "#ffcf8a", .25),
    actor=dict(box=(0, 1050, 1350, 1750), fn=_pit), focus=[.5, .7])


# 2. the crowd
def _crowd(ts, t):
    o = ""
    cols = ["#7a3a3a", "#3a5a7a", "#6a4a7a", "#5a6a3a", "#7a5a2a"]
    for i in range(5):
        stop = 1050 - i * 150
        x = min(-200 + ts * 190 - i * 230, stop)
        mode = "walk" if x < stop - 2 else ("point" if i % 2 == 0 else "stand")
        o += man(x, 2080 - (i % 2) * 40, 1.15, t + i, mode, coat=cols[i], expr="shocked" if mode != "walk" else "calm", hat=(i % 2 == 0), longhair=(i == 1), skirt=("#4a3a5a" if i == 1 else None))
    return o


SCENES["crowd"] = dict(
    bg=sky("#3a3a5e", "#c98a6a") + clouds(33, "#5a4a5e", 5, 800, .7) + hill_night(1500, "#3a3a34", 4, 160) + ground(1620, "#4a4234", 7),
    mid=tent(980, 1760, 1.5, "#8a7a5a") + signpost(190, 1700, "GIANT", 1.0), fg="", glow="",
    actor=dict(box=(0, 1300, 1350, 2200), fn=_crowd), focus=[.55, .75], )


# 3. George Hull's idea
def _hull(ts, t):
    mode = "point" if 2.4 < ts < 4.6 else "stand"
    o = hull(430, 2120, 1.85, t, mode, expr="grin" if ts > 1.4 else "calm", look=(1, -.4))
    a = ease((ts - 1.4) / .6)
    o += (f'<g opacity="{a:.2f}" transform="translate(780,860) scale({.5 + .5 * a:.2f})" {OUT}><circle cx="-200" cy="500" r="30" fill="#efe8dc"/><circle cx="-130" cy="410" r="48" fill="#efe8dc"/>'
          '<ellipse rx="420" ry="300" fill="#efe8dc"/>' + giant_stone(0, 90, 560).replace('stroke="#0d0f15"', 'stroke="#0d0f15"') + '</g>')
    return o


SCENES["hull"] = dict(
    bg=room("#3a2c30", 1900) + window(1020, 520, 260, 360, "#2a3a6a") + moon(1150, 700, 40),
    mid=('<rect x="60" y="1880" width="540" height="40" fill="#5a3a24" ' + OUT + '/><rect x="90" y="1760" width="170" height="120" fill="#7a5030" ' + OUT + '/>'
         '<path d="M110,1800 h130 M110,1830 h130" stroke="#d6b45a" stroke-width="8"/>'), fg="", glow=glow(430, 1900, 500, "#ffcf8a", .25),
    actor=dict(box=(0, 700, 1350, 2250), fn=_hull), focus=[.5, .6])


# 4. burying the giant at night
def _bury(ts, t):
    o = ""
    wx = min(-200 + ts * 210, 760)
    moving = wx < 758
    if moving:
        o += hull(wx + 330, 2160, 1.5, t, "walk") + man(wx - 330, 2160, 1.5, t + 1, "walk", coat="#6a4a2a")
    else:
        o += digger(430, 2160, 1.5, t, "dig") + digger(1060, 2160, 1.5, t + 1, "dig", flip=True)
    o += (f'<g transform="translate({wx},2130)" {OUT}><rect x="-300" y="-170" width="600" height="110" fill="#6a4a2c"/><rect x="-250" y="-250" width="500" height="80" fill="#8a8a7a" rx="20"/>'
          f'<circle cx="-190" cy="-30" r="50" fill="#3a2a1c" transform="rotate({wx * .4:.0f} -190 -30)"/><circle cx="190" cy="-30" r="50" fill="#3a2a1c" transform="rotate({wx * .4:.0f} 190 -30)"/></g>')
    return o


SCENES["bury"] = dict(
    bg=sky("#080a1e", "#2a2a4a") + stars(164, 90, 1100) + moon(220, 420, 120) + hill_night(1650, "#16221c", 5, 180) + ground(1750, "#241f1a", 8),
    mid=farmhouse(1050, 1760, .7, "#f3c555", "#6a5a4a", "#2a2022", False) + fog(1760, 300, op=.3), fg=grass(2390, "#121c16", 165, 16), glow="",
    actor=dict(box=(0, 1500, 1350, 2300), fn=_bury), focus=[.5, .7])


# 5. a year later: the well diggers
def _dig(ts, t):
    shock = ts > 4.4
    o = digger(300, 2150, 1.25, t, "gaze" if shock else "dig", look=(1, 1))
    o += digger(1050, 2150, 1.25, t + 1, "gaze" if shock else "dig", flip=True, look=(-1, 1))
    if shock:
        k = ease((ts - 4.4) / .25)
        o += (f'<g transform="translate(675,1700) scale({k:.2f})" {OUT}><path d="M0,-150 L30,-50 L130,-90 L70,0 L160,60 L50,60 L40,150 L0,70 L-50,150 L-60,50 L-160,60 L-70,0 L-130,-90 L-30,-50Z" fill="#f3c555"/>'
              '<text y="25" font-size="70" font-weight="bold" fill="#17120d" stroke="none" text-anchor="middle">CLUNK</text></g>')
    return o


SCENES["dig"] = dict(
    bg=sky("#4a5a8a", "#e0a070") + clouds(35, "#8a6a7a", 5, 800, .6) + hill_night(1500, "#4a5a3a", 6, 140) + ground(1620, "#5a4a34", 9),
    mid=farmhouse(260, 1650, .8, "#f3c555", "#9a8a72", "#4a3a34", False) + '<path d="M520,2150 q155,-170 310,0Z" fill="#4a3a2a" ' + OUT + '/>', fg="", glow="",
    actor=dict(box=(0, 1500, 1350, 2400), fn=_dig), focus=[.5, .75], fog=False)


# 6. the experts find chisel marks
def _truth(ts, t):
    o = man(300, 1830, 1.7, t, "point" if ts > .8 else "stand", coat="#2a3a4a", expr="shocked" if ts > .8 else "calm", look=(1, 1))
    o += hull(1030, 1830, 1.7, t, "stand", flip=True, expr="grin", look=(-1, 0))
    if 1.2 < ts < 3.8:
        o += speech(480, 880, "FRESH MARKS!", fs=64, rx=290, ry=110, tail=(-130, 280))
    if ts > 3.6:
        o += speech(1030, 900, "I MADE IT!", fs=70, rx=280, ry=110, tail=(0, 300), fill="#ffe9a8")
    return o


SCENES["truth"] = dict(
    bg=room("#3c3036", 1830) + window(1040, 420, 240, 320, "#2a3a6a") + window(120, 420, 240, 320, "#2a3a6a"),
    mid=giant_stone(675, 2200, 1100, marks=True), fg="", glow=glow(675, 1900, 700, "#ffcf8a", .2),
    actor=dict(box=(0, 700, 1350, 1900), fn=_truth), focus=[.5, .62], fog=False)


# 7. people keep paying
def _still(ts, t):
    o = ""
    cols = ["#7a3a3a", "#3a5a7a", "#6a4a7a", "#5a6a3a"]
    for i in range(4):
        x = ((ts * 120 + i * 480) % 1900) - 275
        o += man(x, 1720 + (i % 2) * 40, 1.2, t + i, "walk", coat=cols[i], hat=(i % 2 == 1), longhair=(i == 2), skirt=("#4a3a5a" if i == 2 else None), look=(1, 1))
    k = ease((ts - 2.0) / .6)
    o += f'<text x="675" y="760" font-size="360" font-weight="bold" fill="#e8d36a" {OUT} text-anchor="middle" opacity="{k:.2f}" transform="rotate({sn(t * 3) * 4:.1f} 675 600)">?</text>'
    return o


SCENES["still"] = dict(
    bg=room("#33282e", 1780) + '<rect x="200" y="260" width="950" height="170" fill="#8a1a22" ' + OUT + '/><text x="675" y="380" font-size="120" font-weight="bold" fill="#f3e6c0" stroke="none" text-anchor="middle">SEE THE GIANT</text>',
    mid=('<rect x="60" y="2150" width="1230" height="140" fill="#4a3424" ' + OUT + '/>' + giant_stone(675, 2150, 1050)),
    fg="", glow=glow(300, 1000, 500, "#ffcf8a", .2) + glow(1050, 1000, 500, "#ffcf8a", .2),
    actor=dict(box=(0, 1250, 1350, 1950), fn=_still), focus=[.5, .75], fog=False)
