"""Scenes for 138-earhart (Pacific, July 1937). Animated: the pilot (human rig, flying cap), the silver twin-engine plane (propellers, bobbing),
the radio operator on the Coast Guard cutter (human rig), static needles and a fuel gauge."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
SILVER = "#c8ced8"
DUSK = lambda: sky("#1a2a52", "#e8a46a") + stars(5, 25, 600)


def sea(y, col="#1d3552"):
    return f'<rect x="-20" y="{y}" width="1400" height="{2420 - y}" fill="{col}" {OUT}/>' + waves(y + 40, col, 11, 6, 30)


def cutter(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-380,-90 L380,-90 L300,40 L-330,40Z" fill="#e8e8ee"/><path d="M-380,-90 H380 v-26 H-380Z" fill="#2a3a5a"/>'
            f'<rect x="-120" y="-250" width="220" height="160" fill="#d8dce6"/><rect x="-80" y="-340" width="150" height="90" fill="#d8dce6"/>'
            f'<rect x="-100" y="-220" width="50" height="50" fill="#f3c555"/><rect x="-20" y="-220" width="50" height="50" fill="#f3c555"/>'
            f'<path d="M-10,-340 V-560 M-70,-520 H50" stroke-width="8"/><rect x="170" y="-200" width="26" height="110" fill="#8a3a2a"/></g>')


# 1. takeoff at dawn from a jungle strip
def _takeoff(ts, t):
    p = ease(ts / 3.5)
    return plane(250 + p * 900, 2000 - p * 420, 1.3, t, body=SILVER)


SCENES["takeoff"] = dict(bg=sky("#2a3050", "#f0a860") + glow(300, 1500, 600, "#ffd890", .6) + treeline(1600, "#1c2c2a"), mid=ground(1900, "#3a4a30") + f'<path d="M-20,2000 H1370 V2150 H-20Z" fill="#6a5a47" {OUT}/>',
                         fg=coconut_palm(1250, 2300, 1100) + coconut_palm(80, 2300, 900, seed=3), glow="", actor=dict(box=(0, 900, 1350, 2400), fn=_takeoff))


# 2. tiny plane over endless ocean, a speck of island ahead
def _ocean(ts, t):
    return plane(420 + ts * 120, 1500 + sn(t * .8) * 14, 1.1, t, body=SILVER)


SCENES["ocean"] = dict(bg=DUSK() + clouds(4, "#c07a68", 6, 1000, .5), mid=sea(1750) + f'<ellipse cx="1060" cy="1752" rx="120" ry="16" fill="#8a7a56" {OUT}/><g {OUT}><path d="M1050,1740 q-6,-50 10,-70 M1070,1740 q8,-40 -6,-66" fill="none"/></g>', fg="", glow=glow(300, 1700, 700, "#ffb070", .3),
                       actor=dict(box=(0, 1100, 1350, 1900), fn=_ocean))


def cockpit_fg(extra=""):
    return (f'<path d="M0,0 H1350 V2400 H0Z M120,260 Q675,120 1230,260 V1950 H120Z" fill="#3a3d49" fill-rule="evenodd" stroke="#0d0f15" stroke-width="8"/>'
            f'<path d="M675,200 V1950" stroke="#0d0f15" stroke-width="16"/>'
            f'<rect x="-20" y="1950" width="1400" height="490" fill="#2a2d38" {OUT}/>' + extra)


# 3. the pilot scans an empty sea
def _cockpit(ts, t):
    return human(675, 2520, 2.0, t, "stand", coat="#7a5a3a", pants="#6a5a40", flycap="#5a3a22", hair="#c8a870", longhair=False, look=(sn(t * .7) * 1.0, -.2), expr="calm")


SCENES["cockpit"] = dict(bg=DUSK() + clouds(6, "#c07a68", 5, 900, .5) + sea(1250), mid="", fg=cockpit_fg(
    "".join(f'<circle cx="{300 + i * 250}" cy="2110" r="70" fill="#14161c" {OUT}/><path d="M{300 + i * 250},2110 L{300 + i * 250 + 45},2075" stroke="#f3c555" stroke-width="6"/>' for i in range(4))),
    glow=glow(675, 700, 600, "#ffb070", .2), actor=dict(box=(250, 900, 1100, 2400), fn=_cockpit))


# 4. radio operator listens on the cutter
def _ship(ts, t):
    mode = "stand" if ts < 2.2 else "scared"
    return human(420, 2300, 1.7, t, mode, coat="#2a3a5a", pants="#2a3a5a", hat=True, look=(-.4, -.2), expr="calm" if ts < 2.2 else "shocked")


SCENES["ship"] = dict(bg=sky("#0a1030", "#3a4a70") + stars(8, 60, 900) + moon(1050, 400, 110, "#f0ecd8") + cutter(900, 1700, 1.2), mid=sea(1700, "#14304a"),
                      fg="", glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_ship))


def gauge(x, y, r, ang):
    a = math.radians(ang)
    return (f'<g {OUT}><circle cx="{x}" cy="{y}" r="{r}" fill="#e8e4d4"/><path d="M{x - r * .8},{y + r * .3} A{r * .85},{r * .85} 0 0 1 {x + r * .8},{y + r * .3}" fill="none" stroke="#8a2a2a" stroke-width="14" opacity=".0"/>'
            f'<path d="M{x - r * .75},{y + r * .1} A{r * .8},{r * .8} 0 0 1 {x - r * .45},{y - r * .6}" fill="none" stroke="#c0392b" stroke-width="16"/>'
            f'<path d="M{x},{y} L{x + r * .78 * math.cos(a):.1f},{y + r * .78 * math.sin(a):.1f}" stroke="#14161c" stroke-width="12" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="16" fill="#14161c"/></g>')


# 5. fuel low, last message
def _fuel(ts, t):
    return human(330, 2330, 1.6, t, "scared", coat="#7a5a3a", pants="#6a5a40", flycap="#5a3a22", hair="#c8a870", look=(1, .3), expr="scared")


SCENES["fuel"] = dict(bg='<rect width="1350" height="2400" fill="#1a1d28"/>',
                      mid="", fg=f'<rect x="-20" y="1800" width="1400" height="650" fill="#2a2d38" {OUT}/>' + gauge(850, 2030, 190, 190) + gauge(1170, 1900, 85, 40)
                      + f'<g {OUT}><rect x="480" y="2090" width="260" height="100" rx="12" fill="#14161c"/><circle cx="540" cy="2140" r="30" fill="#c0392b"/><circle cx="680" cy="2140" r="30" fill="#3a5a8a"/></g>',
                      glow=glow(850, 2000, 520, "#c0392b", .25), actor=dict(box=(0, 900, 800, 2400), fn=_fuel))


def _fuel_needle(ts, t):
    return ""


# 6. search: ships and planes
def _search(ts, t):
    o = plane(1500 - ts * 260, 1250, .9, t, flip=True, body=SILVER)
    o += plane(-200 + ts * 220, 900, .6, t, body="#7a8aa8")
    return o


SCENES["search"] = dict(bg=sky("#2a4a78", "#9fc4e0") + clouds(2, "#e8eef6", 7, 900, .9), mid=sea(1650, "#2a5a88") + cutter(400, 1740, .8) + cutter(1050, 1700, .55), fg="",
                        glow="", actor=dict(box=(0, 600, 1350, 1500), fn=_search))


# 7. lonely reef (legend)
def _reef(ts, t):
    o = plane(930, 2030, 1.0, 0.0, body=SILVER)
    o += human(360 + ts * 40, 2230, 1.5, t, "wave" if ts > 1.5 else "walk", coat="#7a5a3a", pants="#6a5a40", flycap="#5a3a22", hair="#c8a870", look=(1, -.2), expr="calm")
    return o


SCENES["reef"] = dict(bg=sky("#1a2a52", "#e8a46a") + stars(9, 30, 500) + glow(300, 1650, 700, "#ffb070", .35), mid=sea(1750, "#1d4a62") + f'<path d="M-40,2420 Q100,2000 500,1960 Q1000,1900 1400,2000 V2420Z" fill="#c8b488" {OUT}/>',
                      fg="", glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_reef))
