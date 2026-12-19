"""Scenes for 121-domovoi (Slavic / Russian house spirit). Animated: the domovoi (new rig) waving, emerging from behind the stove, eating bread, calming a cow, raging in the kitchen, riding a cart, peeking; villagers, a mother and a father carrying a coal."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
WOOD, WOOD2 = "#5a3a24", "#4a2e1c"


def snowy_night(seed, mx=1050, my=360, r=95):
    return sky("#0a1028", "#34426a") + stars(seed, 100, 1100) + moon(mx, my, r)


def izba_wall(seed=1, lit=True):
    """Interior: plank wall, floor, small frosty window."""
    o = f'<rect width="1350" height="2400" fill="{WOOD}"/>'
    for x in range(0, 1400, 150):
        o += f'<path d="M{x},0 V2400" stroke="#2a1a10" stroke-width="6" opacity=".7"/>'
    o += f'<rect x="-20" y="2050" width="1400" height="370" fill="#3a2418" {OUT}/><path d="M-20,2050 H1370" stroke="#0d0f15" stroke-width="8"/>'
    o += f'<g {OUT}><rect x="900" y="560" width="300" height="380" fill="#9fb8d8"/><path d="M1050,560 V940 M900,750 H1200" fill="none"/></g><rect x="880" y="940" width="340" height="36" fill="#3a2418" {OUT}/>'
    return o


def stove(x, y, s=1.0):
    """Big whitewashed Russian stove with a dark gap and a glowing mouth."""
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-300" y="-620" width="600" height="620" fill="#d8d0c0"/><path d="M-300,-620 H300" stroke="#0d0f15" stroke-width="10"/>'
            '<rect x="-300" y="-700" width="600" height="90" fill="#cbc2b0"/><path d="M-170,0 V-210 Q-170,-330 0,-330 Q170,-330 170,-210 V0Z" fill="#1a0f0a"/>'
            '<path d="M-120,0 V-190 Q-120,-270 0,-270 Q120,-270 120,-190 V0Z" fill="#ff8a3a" opacity=".55" stroke="none"/>'
            '<path d="M-250,-560 h90 M60,-540 h130 M-120,-470 h100" stroke="#a89f8a" stroke-width="6" fill="none"/></g>')


def mother(x, y, s, t, mode="stand", flip=False, **kw):
    return human(x, y, s, t, mode, coat="#8a4a4a", pants="#3a3a4a", skin="#e2c29a", hair="#4a3020", longhair=True, skirt="#5a4a8a", flip=flip, **kw)


def villager(x, y, s, t, mode="walk", flip=False, **kw):
    return human(x, y, s, t, mode, coat="#4a5a6a", pants="#3a3030", hat=True, flip=flip, beard="#a89a88", **kw)


def cow(x, y, s, t, flip=False):
    f = -1 if flip else 1
    hb = sn(t * 1.4) * 8
    return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><path d="M-210,-300 Q-230,-40 -170,0 H-130 V-120 H-60 V0 H0 V-120 H110 V0 H170 Q230,-40 210,-300 Q100,-380 -100,-360Z" fill="#e8e0d0"/>'
            '<path d="M-150,-300 q60,-40 80,10 q-10,60 -70,40Z M70,-350 q80,10 90,70 q-50,30 -90,-20Z" fill="#3a3030" stroke="none"/>'
            f'<g transform="translate(220,-290) rotate({hb * .8:.1f})"><path d="M-30,-30 Q50,-70 100,0 Q120,70 60,110 Q-10,120 -40,50Z" fill="#e8e0d0"/><circle cx="40" cy="-4" r="9" fill="#0d0f15"/><ellipse cx="86" cy="76" rx="30" ry="22" fill="#e8b0a0"/>'
            '<path d="M-14,-24 l-30,-46 l40,18Z M30,-44 l10,-52 l20,48Z" fill="#c8b8a0"/></g>'
            f'<path d="M-210,-290 q-60,40 -50,{140 + sn(t * 2) * 30:.0f}" fill="none" stroke="#3a3030" stroke-width="14"/></g>')


# 1. village: a villager walks past, from a window a small shape waves
def _village(ts, t):
    o = villager(520 + 130 * ts, 2320, 1.05, t, "walk", hold="lantern")
    if ts > .8:
        o += domovoi(170, 1925, .45, t, "wave", look=(1, 0))
    return o


SCENES["village"] = dict(bg=snowy_night(61) + pineline(1450, "#0c1620", 41, 400, 800, 130) + farmhouse(330, 2060, 1.1, "#f3c555", "#6a4a30", "#2a1c18", True) + farmhouse(1120, 2030, .8, "#f3c555", "#6a4a30", "#2a1c18", True),
                         mid=snow(2150, "#cfd9e6"), fg="", glow=glow(330, 1850, 420, "#ffb060", .2),
                         actor=dict(box=(0, 1500, 1350, 2400), fn=_village), focus=[.3, .7])


# 2. stove: he comes out from behind the stove at night
def _stove(ts, t):
    k = ease((ts - .8) / 2.4)
    return domovoi(380 + 420 * k, 2290, 2.1, t, "walk" if 0 < k < 1 else "stand", look=(1, 0))


SCENES["stove"] = dict(bg=izba_wall(), mid="", fg=stove(260, 2300, 1.15), glow=glow(260, 2150, 600, "#ff8a3a", .2), actor=dict(box=(0, 1100, 1350, 2400), fn=_stove), focus=[.5, .65], fog=False)


# 3. offering: the mother leaves bread, salt and milk; he eats
def _offer(ts, t):
    o = mother(340 + (0 if ts < 1.2 else -330 * ease((ts - 1.2) / 1.5)), 2330, 1.6, t, "stand" if ts < 1.2 else "walk", flip=ts >= 1.2)
    if ts > 1.6:
        o += domovoi(930, 2060, 1.7, t, "eat", flip=True, look=(-1, 0))
    return o


SCENES["offering"] = dict(bg=izba_wall(), mid=f'<rect x="500" y="2040" width="740" height="70" fill="#7a5230" {OUT}/><path d="M540,2110 V2400 M1200,2110 V2400" stroke="#0d0f15" stroke-width="20"/>'
                          f'<ellipse cx="680" cy="2030" rx="80" ry="26" fill="#c98a45" {OUT}/><ellipse cx="840" cy="2036" rx="52" ry="16" fill="#e8e0d0" {OUT}/><ellipse cx="840" cy="2028" rx="36" ry="9" fill="#f6f2ea"/>'
                          f'<path d="M1000,2030 l12,-22 h30 l12,22Z" fill="#e8e0d0" {OUT}/><ellipse cx="1010" cy="2040" rx="14" ry="6" fill="#a89f8a"/>' + '<rect x="1040" y="1990" width="26" height="40" fill="#f3c555"/>',
                          fg="", glow=glow(1053, 1970, 300, "#ffd070", .3), actor=dict(box=(0, 1200, 1350, 2400), fn=_offer), focus=[.65, .65], fog=False)


# 4. calm: a happy domovoi calms the cow in the barn
def _calm(ts, t):
    o = cow(1000, 2250, 1.4, t, flip=True)
    o += domovoi(430, 2300, 2.0, t, "wave" if int(ts) % 2 == 0 else "stand", look=(1, .2))
    return o


SCENES["calm"] = dict(bg=f'<rect width="1350" height="2400" fill="#3a2a1c"/><path d="M0,200 H1350 M0,600 H1350 M0,1000 H1350 M0,1400 H1350" stroke="#1c120a" stroke-width="10"/>'
                      '<path d="M200,0 V2400 M600,0 V2400 M1000,0 V2400" stroke="#2a1c12" stroke-width="30"/><rect x="900" y="400" width="320" height="320" fill="#f3c555" ' + OUT + '/>' + f'<rect x="-20" y="2150" width="1400" height="270" fill="#a8883a" {OUT}/>',
                      mid="", fg=f'<path d="M-20,2260 H1370 V2400 H-20Z" fill="#a8883a" {OUT}/>' + "".join(f'<path d="M{x},2300 l30,-70 M{x + 40},2300 l-10,-60" stroke="#e8c85a" stroke-width="10"/>' for x in range(30, 1350, 130)),
                      glow=glow(1060, 560, 500, "#ffb060", .2), actor=dict(box=(0, 1100, 1350, 2400), fn=_calm), focus=[.5, .65], fog=False)


# 5. rage: pots rattle, the door slams, a furious domovoi jumps about
def _rage(ts, t):
    o = ""
    for i, px in enumerate((200, 420, 640)):
        o += f'<g transform="translate({px + sn(t * 30 + i) * 9:.0f},{700 + sn(t * 25 + i * 2) * 8:.0f}) rotate({sn(t * 28 + i) * 7:.1f})" {OUT}><path d="M-70,0 H70 L58,120 Q0,150 -58,120Z" fill="#6a707c"/><ellipse cx="0" cy="0" rx="70" ry="16" fill="#98a0ac"/></g>'
    a = abs(sn(t * 2.8))
    w = 240 * a
    o += f'<g {OUT}><rect x="{1180 - w:.0f}" y="1180" width="{w + 8:.0f}" height="900" fill="#4a2e1c"/></g>'
    o += domovoi(700, 2300, 2.2, t, "angry", look=(0, 0))
    return o


SCENES["rage"] = dict(bg=izba_wall().replace('fill="#9fb8d8"', 'fill="#3a4a6a"') + f'<rect x="-20" y="780" width="900" height="40" fill="#3a2418" {OUT}/><rect x="1180" y="1180" width="12" height="900" fill="#0d0f15"/>',
                      mid="", fg="", glow="", actor=dict(box=(0, 500, 1350, 2400), fn=_rage), focus=[.5, .6], fog=False)


# 6. moving: the family leaves with a glowing coal from the old stove; he rides along
def _moving(ts, t):
    o = wcart(160 + 150 * ts, 2330, 1.1, t, 1.0)
    o += domovoi(160 + 150 * ts + 300, 2110 + sn(t * 9) * 3, 1.2, t, "wave", look=(1, 0))
    fx = 760 + 150 * ts
    o += villager(fx, 2330, 1.1, t, "walk", hold="pot")
    o += glow(fx + 110, 2160, 120, "#ff7a2a", .5 + .15 * sn(t * 9))
    return o


SCENES["moving"] = dict(bg=snowy_night(63, 220, 340, 90) + pineline(1550, "#0c1620", 43, 450, 800, 130), mid=snow(2150, "#cfd9e6") + hoofprints(60, 2350, 1250, 2250, 12, "#9fb0c8"),
                        fg="", glow="", actor=dict(box=(0, 1300, 1350, 2400), fn=_moving), focus=[.5, .68])


# 7. kitchen: something peeks over the table edge in the dark kitchen
def _kitchen(ts, t):
    up = .6 + .4 * ease(ts / 2.0)
    o = domovoi(700, 2300 + 140 * (1 - up) + 20, 2.3, t, "stand", look=(0, 0))
    k = ease((ts - 2.2) / .6)
    o += f'<text x="1020" y="1050" font-size="300" font-weight="bold" fill="#ffd97a" {OUT} text-anchor="middle" opacity="{k:.2f}" transform="rotate({sn(t * 3) * 5:.1f} 1020 950)">?</text>'
    return o


SCENES["kitchen"] = dict(bg=izba_wall().replace('fill="#9fb8d8"', 'fill="#1a2644"').replace(WOOD, "#2a1a10") + stove(1020, 2050, .7),
                         mid="", fg=f'<rect x="-20" y="2010" width="1400" height="80" fill="#7a5230" {OUT}/><rect x="-20" y="2090" width="1400" height="330" fill="#4a3020" {OUT}/><path d="M300,2090 V2400 M1050,2090 V2400" stroke="#0d0f15" stroke-width="10"/>'
                            f'<rect x="150" y="1900" width="70" height="110" rx="8" fill="#c8ced8" {OUT}/><path d="M160,1920 h50" stroke="#fff" stroke-width="6"/>',
                         glow=glow(680, 1500, 600, "#ffb060", .06), actor=dict(box=(0, 1200, 1350, 2400), fn=_kitchen), focus=[.5, .6], fog=False)
