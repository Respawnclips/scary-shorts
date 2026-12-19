"""Scenes for 120-leatherman (Connecticut / New York, USA). Animated: the Leatherman (human rig in a boot-leather suit) walking, stitching, bowing, warming his hands, fading into snow; a farm wife; a walking figure on the loop map."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
LEATHER, LPANTS = "#7a5230", "#684424"


def lman(x, y, s, t, mode="walk", flip=False, look=(1, 0), expr="calm", **kw):
    return human(x, y, s, t, mode, coat=LEATHER, pants=LPANTS, skin="#d4a984", hair="#2a2018", hat=True, beard="#3a2e22", flip=flip, expr=expr, look=look, **kw)


def night(seed, mx=1050, my=380, r=100, top="#070a1c", bot="#26304e"):
    return sky(top, bot) + stars(seed, 100, 1200) + moon(mx, my, r)


def patchwork(x, y, s):
    """Pile of old boots (the leather he stitches)."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    for dx, rot in ((0, 0), (90, -12), (40, 10)):
        o += f'<g transform="translate({dx},{-dx * .2:.0f}) rotate({rot})"><path d="M-20,-90 L40,-90 L44,-30 Q110,-24 112,0 L-30,0Z" fill="#4a3220"/><path d="M-30,0 H112" stroke="#2a1c12" stroke-width="12"/></g>'
    return o + '</g>'


# 1. road: a silent man in a leather suit walks the country road
def _road(ts, t):
    return lman(120 + 200 * ts, 2250, 1.6, t, "walk", hold="stick")


SCENES["road"] = dict(bg=sky("#1a2240", "#c8785a") + clouds(51, "#8a6a7a", 5, 800, .6) + hill_night(1650, "#2a2a3a", 31, 220) + hill_night(1800, "#1a2028", 32, 160),
                      mid=f'<path d="M-20,2180 Q400,2120 900,2170 T1370,2150 V2400 H-20Z" fill="#3a3224" {OUT}/>' + fence(2150, "#2a2018", 190),
                      fg=grass(2395, "#1a2418", 52, 14), glow="", actor=dict(box=(0, 1300, 1350, 2400), fn=_road), focus=[.5, .7])


# 2. suit: stitching boot leather by the fire
def _suit(ts, t):
    o = campfire(900, 2250, 1.4, t) + glow(900, 2150, 520, "#ff8a3a", .4)
    o += lman(540, 2290, 1.9, t, "wash", look=(0, .3), hold_l=None)
    o += patchwork(250, 2300, 1.4)
    return o


SCENES["suit"] = dict(bg=night(53, 250, 340, 100) + pineline(1600, "#0a121a", 33, 500, 900, 130), mid=f'<path d="M-20,2200 Q500,2140 1370,2210 V2400 H-20Z" fill="#1c2018" {OUT}/>',
                      fg=grass(2395, "#10180e", 54, 14), glow=glow(900, 2150, 700, "#ff8a3a", .16), actor=dict(box=(0, 1150, 1350, 2400), fn=_suit), focus=[.5, .55], fog=False)


# 3. loop: the same loop on the map every 34 days
def _loop(ts, t):
    a = ts * 1.4
    px, py = 675 + 400 * math.cos(a), 1300 + 520 * math.sin(a)
    dxx = -math.sin(a)
    day = 1 + int(33 * ((a / (2 * math.pi)) % 1))
    o = '<ellipse cx="675" cy="1300" rx="400" ry="520" fill="none" stroke="#7a2a1c" stroke-width="14" stroke-dasharray="40 26" opacity=".85"/>'
    o += f'<g transform="translate({px:.0f},{py + 120:.0f})">{lman(0, 0, .6, t, "walk", flip=dxx < 0)}</g>'
    o += f'<rect x="440" y="520" width="470" height="170" fill="#e8dcb8" {OUT}/><text x="675" y="640" font-size="120" font-weight="bold" fill="#2a1c12" stroke="none" text-anchor="middle">DAY {day}</text>'
    return o


SCENES["loop"] = dict(bg='<rect width="1350" height="2400" fill="#cdb98a"/><path d="M-20,300 Q300,500 200,900 T240,1700 T120,2420" stroke="#4a7aa8" stroke-width="60" fill="none"/>'
                      '<path d="M-20,300 Q300,500 200,900 T240,1700 T120,2420" stroke="#0d0f15" stroke-width="6" fill="none" opacity=".4"/>'
                      '<text x="110" y="1250" font-size="64" font-weight="bold" fill="#2a4a6a" stroke="none" transform="rotate(-90 110 1250)">HUDSON RIVER</text>'
                      '<text x="1000" y="2050" font-size="70" font-weight="bold" fill="#5a4630" stroke="none" text-anchor="middle">CONNECTICUT</text>'
                      '<path d="M500,2150 h700" stroke="#5a4630" stroke-width="5"/>', mid="", fg="", glow="", actor=dict(box=(0, 400, 1350, 2100), fn=_loop), focus=[.5, .5], fog=False)


# 4. porch: farmers leave food, he nods his thanks
def _porch(ts, t):
    o = human(300, 2300, 1.55, t, "wave" if ts < 2.2 else "stand", coat="#5a6a8a", pants="#3a3a4a", longhair=True, skirt="#6a5a8a", hair="#4a3020", flip=False, look=(1, 0))
    k = ease(ts / 2.2)
    o += lman(1250 - 500 * k, 2330, 1.55, t, "walk" if ts < 2.2 else "bow", flip=True, look=(-1, 0))
    return o


SCENES["porch"] = dict(bg=sky("#1a2240", "#d08a5a") + hill_night(1700, "#2a2a30", 34, 200) + farmhouse(380, 2020, 1.4, "#f3c555", "#8a7a66", "#3a2c28", False),
                       mid=f'<path d="M-20,2220 Q400,2180 900,2210 T1370,2200 V2400 H-20Z" fill="#3a3224" {OUT}/><rect x="40" y="2190" width="700" height="40" fill="#5a4630" {OUT}/>'
                           f'<ellipse cx="560" cy="2178" rx="70" ry="14" fill="#e8e0d0" {OUT}/><path d="M520,2170 q10,-30 0,-60 M570,2170 q10,-30 0,-60" fill="none" stroke="#e8e0d0" stroke-width="8" opacity=".6"/>',
                       fg="", glow=glow(380, 1900, 500, "#ffb060", .16), actor=dict(box=(0, 1300, 1350, 2400), fn=_porch), focus=[.5, .7])


# 5. cave: warming his hands in a rock shelter
def _cave(ts, t):
    o = campfire(760, 2290, 1.5, t) + glow(760, 2190, 500, "#ff8a3a", .45)
    o += lman(380, 2300, 1.8, t, "reach", look=(1, .2))
    return o


SCENES["cave"] = dict(bg='<rect width="1350" height="2400" fill="#0a0c12"/>' + sky("#05070e", "#141a2c") + stars(55, 40, 900) + moon(1050, 360, 90) + treeline(1500, "#0a0e12", 35, 300, 600),
                      mid='<path d="M-40,2420 L-40,700 Q100,500 400,560 Q700,420 1000,540 Q1300,520 1400,760 L1400,2420 L1250,2420 Q1260,1500 1100,1200 Q900,1000 700,1050 Q400,1000 250,1250 Q80,1500 100,2420Z" fill="#2a2a30" ' + OUT + '/>'
                          f'<path d="M-20,2300 Q600,2230 1370,2310 V2400 H-20Z" fill="#1c1a18" {OUT}/>',
                      fg="", glow=glow(760, 2150, 800, "#ff8a3a", .2), actor=dict(box=(0, 1150, 1350, 2400), fn=_cave), focus=[.5, .6], fog=False)


# 6. winter: 1889, footprints in the snow, the walker fades away
def _winter(ts, t):
    k = ease(ts / 4.5)
    o = f'<g opacity="{1 - k * .9:.2f}">{lman(200 + 520 * k, 2260, 1.5, t, "walk")}</g>'
    o += snow_particles(t, 80, 5, 240, -160, op=.8)
    if ts > .7:
        a = ease((ts - .7) / .5)
        o += (f'<g transform="translate(675,760) rotate({-3 + sn(t) * 2:.1f}) scale({.5 + .5 * a:.2f})" opacity="{a:.2f}" {OUT}><rect x="-300" y="-110" width="600" height="220" fill="#e8e0c8"/>'
              '<text y="40" font-size="150" font-weight="bold" fill="#17120d" stroke="none" text-anchor="middle">1889</text></g>')
    return o


SCENES["winter"] = dict(bg=night(56, 220, 1000, 90, "#0a0e22", "#3a4468") + pineline(1650, "#0e1a22", 36, 500, 900, 130), mid=snow(2150, "#cfd9e6") + hoofprints(60, 2330, 1250, 2200, 14, "#7f8fa8"),
                        fg="", glow="", actor=dict(box=(0, 600, 1350, 2400), fn=_winter), focus=[.5, .7])


# 7. plate: dinner on the porch and a lone figure far down the road
def _plate(ts, t):
    st = "".join(f'<path d="M{x0},1950 q-26,-60 0,-120 q26,-60 0,-120" fill="none" stroke="#e8e0d0" stroke-width="12" opacity="{.5 + .3 * sn(t * 2 + x0):.2f}" transform="translate({sn(t * 1.5 + x0) * 10:.0f},{-(t * 40 + x0) % 60:.0f})"/>' for x0 in (600, 675, 750))
    o = st + lman(700 + 60 * sn(ts * .4), 1540, .35, t, "walk", flip=True)
    k = ease((ts - 2.0) / .6)
    o += f'<text x="1020" y="1300" font-size="260" font-weight="bold" fill="#ffd97a" {OUT} text-anchor="middle" opacity="{k:.2f}" transform="rotate({sn(t * 3) * 5:.1f} 1020 1200)">?</text>'
    return o


SCENES["plate"] = dict(bg=night(57, 250, 330, 90) + hill_night(1550, "#10182e", 37, 200) + road(1500, "#5a5a68", 700, 40, 330),
                       mid=f'<rect x="-20" y="2050" width="1400" height="360" fill="#4a3424" {OUT}/><rect x="-20" y="2010" width="1400" height="50" fill="#6a4a30" {OUT}/>'
                           f'<ellipse cx="675" cy="1990" rx="190" ry="40" fill="#e8e0d0" {OUT}/><ellipse cx="675" cy="1978" rx="130" ry="26" fill="#a8683a"/><circle cx="620" cy="1966" r="22" fill="#d8a64a"/><circle cx="700" cy="1972" r="26" fill="#6a8a3a"/>',
                       fg="", glow=glow(300, 1800, 500, "#ffb060", .2), actor=dict(box=(0, 1000, 1350, 2000), fn=_plate), focus=[.55, .62], fog=False)
