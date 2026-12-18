"""Scenes for 118-brown-mountain-lights (North Carolina, USA). Animated: drifting light orbs, hikers, torch-bearing women, surveyors, a train and a car."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
RED, WHITE, GOLD = "#ff7a5a", "#f4f0ff", "#ffd97a"


def night(seed, mx=1100, my=380, r=100):
    return sky("#060820", "#22305a") + stars(seed, 110, 1300) + moon(mx, my, r)


def ridge(y=1500, far="#121a30", near="#0c1220", seed=1):
    return hill_night(y - 120, far, seed, 200) + hill_night(y, near, seed + 1, 160)


def hiker(x, y, s, t, mode="stand", flip=False, expr="calm", look=(1, 0), coat="#6a5a3a", **kw):
    return human(x, y, s, t, mode, coat=coat, pants="#2a2a34", hat=True, flip=flip, expr=expr, look=look, **kw)


# 1. a hiker watches the ridge
def _ridge(ts, t):
    o = orb(900, 1280, 1.4, t, "float", RED, 1) + orb(430, 1160, 1.1, t, "float", WHITE, 2)
    x = 100 + 130 * ts
    o += hiker(x, 2250, 1.4, t, "walk", hold="lantern", look=(1, -1))
    return o


SCENES["ridge"] = dict(bg=night(181) + ridge(1500, "#121a30", "#0c1220", 21), mid=f'<path d="M-20,2300 Q500,2150 1370,2260 V2400 H-20Z" fill="#1a1c16" {OUT}/>' + pine(1220, 2300, 700, "#0a1410", 3),
                       fg=grass(2395, "#0e1a14", 182, 14), glow="", actor=dict(box=(0, 600, 1350, 2400), fn=_ridge), focus=[.6, .6])


# 2. the lights: red, white, gold
def _lights(ts, t):
    o = orb(300, 1200, 1.5, t, "dance", RED, 0) + orb(720, 1050, 1.8, t, "flicker", WHITE, 3) + orb(1080, 1250, 1.4, t, "float", GOLD, 5)
    if 3.0 < ts:
        k = ease((ts - 3.0) / 1.5)
        o += orb(520 + 500 * k, 1450 - 200 * k, .9, t, "flicker", GOLD, 7)
    o += hiker(300, 2300, 1.7, t, "point" if ts > 1.0 else "stand", back=True, look=(1, -1))
    return o


SCENES["lights"] = dict(bg=night(183, 150, 330, 90) + ridge(1700, "#10182e", "#080e1c", 23), mid=f'<rect x="0" y="2100" width="1350" height="300" fill="#2a1f18" {OUT}/><rect x="-20" y="2060" width="1400" height="40" fill="#4a3424" {OUT}/>',
                        fg=('<path d="M-20,2120 H1370 M100,2120 V2400 M500,2120 V2400 M900,2120 V2400 M1280,2120 V2400" stroke="#2a1c12" stroke-width="30"/>'), glow="",
                        actor=dict(box=(0, 600, 1350, 2400), fn=_lights), focus=[.55, .55], fog=True)


# 3. the legend: women with torches
def _legend(ts, t):
    o = ""
    for i in range(4):
        x = ((ts * 95 + i * 330) % 1700) - 250
        o += human(x, 1950 + (i % 2) * 70, 1.25, t + i, "walk", coat="#5a4a6a", pants="#3a3040", skin="#d9b89a", hair="#1a1418", longhair=True, skirt="#4a3a5a", hold="lantern", look=(1, 0))
    return o


SCENES["legend"] = dict(bg=night(185, 1050, 460, 130) + ridge(1650, "#14203a", "#0e1628", 25), mid=fog(1750, 500, op=.5) + f'<path d="M-20,2050 Q500,1980 1370,2060 V2400 H-20Z" fill="#161c18" {OUT}/>',
                        fg=fog(2100, 300, op=.25), glow=glow(675, 1900, 900, "#ffb060", .12), actor=dict(box=(0, 1300, 1350, 2300), fn=_legend), focus=[.5, .78])


# 4. 1913: scientists come to investigate
def _survey(ts, t):
    o = hiker(300, 2150, 1.6, t, "point" if ts > .6 else "stand", coat="#7a6a4a", look=(1, -.6))
    o += hiker(1020, 2150, 1.6, t + 1, "stand", flip=True, coat="#4a5a6a", expr="calm", look=(-1, -.3))
    if ts > 1.5:
        a = ease((ts - 1.5) / .5)
        o += (f'<g transform="translate(675,640) rotate({-3 + sn(t) * 2:.1f}) scale({.5 + .5 * a:.2f})" opacity="{a:.2f}" {OUT}><rect x="-300" y="-110" width="600" height="220" fill="#e8e0c8"/>'
              '<text y="40" font-size="150" font-weight="bold" fill="#17120d" stroke="none" text-anchor="middle">1913</text></g>')
    return o


SCENES["survey"] = dict(bg=sky("#7a9ac0", "#e8d0a0") + clouds(41, "#aab8cc", 5, 700, .7) + ridge(1500, "#4a6a5a", "#2e4a3c", 27) + ground(1900, "#4a5a34", 10),
                        mid='<g stroke="#2a2018" stroke-width="16" fill="none"><path d="M560,2160 L650,1760 L740,2160 M650,1760 L650,2200"/></g><rect x="600" y="1700" width="170" height="60" rx="14" fill="#7a5a2c" ' + OUT + '/>',
                        fg="", glow="", actor=dict(box=(0, 500, 1350, 2300), fn=_survey), focus=[.5, .75], fog=False)


# 5. blamed on train lights and car headlights
def _valley(ts, t):
    o = steam_engine(1500 - 170 * ts, 1900, .55, t, 1.0, False)
    o += car(1700 - 260 * ts, 2060, .55, t, False)
    o += hiker(230, 2300, 1.6, t, "point", coat="#7a6a4a", look=(1, -.2))
    o += orb(980, 1180, 1.0, t, "float", GOLD, 4)
    return o


SCENES["valley"] = dict(bg=night(186, 220, 340, 90) + ridge(1500, "#10182e", "#080e1c", 29),
                        mid=f'<path d="M-20,1950 Q600,1870 1370,1960 V2400 H-20Z" fill="#141a14" {OUT}/><path d="M-20,1990 H1370" stroke="#3a3228" stroke-width="14"/><path d="M-20,2110 Q600,2080 1370,2120" stroke="#5a5a4a" stroke-width="40" fill="none"/>',
                        fg="", glow="", actor=dict(box=(0, 800, 1350, 2400), fn=_valley), focus=[.5, .7])


# 6. a flood cuts the trains off, but the lights still glow
def _flood(ts, t):
    lvl = 2300 - 200 * ease(ts / 4.0)
    o = steam_engine(330, lvl - 20, .7, t, 0.0, False)
    o += orb(480, 1100, 1.6, t, "flicker", WHITE, 2) + orb(900, 960, 1.2, t, "float", RED, 6) + orb(1120, 1300, 1.3, t, "dance", GOLD, 9)
    o += hiker(1050, 1980, 1.5, t, "scared" if ts > 3.0 else "stand", expr="shocked", look=(-1, -1))
    d = f'M-20,{lvl:.0f} ' + ''.join(f'q60,{-26 + 10 * sn(t * 2 + k):.0f} 120,0 ' for k in range(12)) + 'V2420 H-20Z'
    o += f'<path d="{d}" fill="#1d3a5a" {OUT} opacity=".92"/>'
    return o


SCENES["flood"] = dict(bg=sky("#0a0c20", "#2a3050") + clouds(43, "#0c1022", 8, 900, .9) + ridge(1500, "#10182e", "#080e1c", 31),
                       mid=f'<path d="M-20,1850 Q500,1800 1370,1880 V2400 H-20Z" fill="#141a14" {OUT}/><path d="M-20,2000 H1370" stroke="#3a3228" stroke-width="14"/>',
                       fg="", glow="", actor=dict(box=(0, 500, 1350, 2400), fn=_flood), focus=[.5, .62], rain=True)


# 7. would you wait on that ridge?
def _wait(ts, t):
    o = orb(300, 1000, 1.5, t, "dance", RED, 0) + orb(760, 850, 1.9, t, "flicker", WHITE, 3) + orb(1100, 1100, 1.4, t, "float", GOLD, 5)
    o += campfire(700, 2250, 1.4, t) + glow(700, 2150, 460, "#ff8a3a", .4)
    o += hiker(380, 2230, 1.6, t, "stand", back=True, look=(1, -1))
    k = ease((ts - 2.0) / .6)
    o += f'<text x="1050" y="1700" font-size="300" font-weight="bold" fill="#ffd97a" {OUT} text-anchor="middle" opacity="{k:.2f}" transform="rotate({sn(t * 3) * 5:.1f} 1050 1600)">?</text>'
    return o


SCENES["wait"] = dict(bg=night(188, 200, 300, 90) + ridge(1500, "#10182e", "#080e1c", 33), mid=f'<path d="M-20,2160 Q600,2080 1370,2170 V2400 H-20Z" fill="#1a1c14" {OUT}/>' + pine(100, 2200, 800, "#0a1410", 5) + pine(1260, 2200, 650, "#0a1410", 6),
                      fg=grass(2395, "#0e1a14", 189, 14), glow="", actor=dict(box=(0, 450, 1350, 2400), fn=_wait), focus=[.6, .6])
