"""Scenes for 159-el-silbon-fluit-nl (El Silbon, the Whistler, Venezuelan llanos). Third-generation picture: see silbon_rig.py."""
from toon import *
from silbon_rig import *

SCENES = {}
LLANERO = dict(coat="#8f7a54", pants="#2c2836", hat=True, cowboy=True, cape="#5a2a28")
STEP = 135.5                                                    # units per second at walking speed 1, scale 1: keeps the feet planted


def mouth(x, y, s, f=1): return x + 40 * s * f, y - 690 * s


# 1. plains: dusk over an endless grass sea; a herdsman with a lantern, far behind him something stands in front of the moon
def _plains(ts, t):
    o = silbon3(960, 1600, .17, t, "whistle", flip=True, feet=False)
    o += wind_grass(t, 1625, 60, 40, "#1c1a26", 3, 800, 1130)
    hx = 430 + 60 * ts
    o += glow(hx + 130, 2020, 560, "#ffb050", .30 + .03 * sn(t * 11)) + human(hx, 2330, 1.25, t, "walk", hold="lantern", look=(.6, 0), **LLANERO)
    return o + wind_grass(t, 2430, 330, 46, "#0b0a12", 5)


SCENES["plains"] = dict(bg=sky("#1b1638", "#e0784a") + stars(41, 90, 900) + bigmoon(960, 1420, 190, "#ffd9a0", .5) + streaks(900, 1500, "#5a2c4a", 12, 4, .7) + streaks(1300, 1560, "#ffb070", 6, 5, .35)
                        + moriche(250, 1570, 250, "#33203a", 1, 2) + moriche(120, 1575, 190, "#33203a", 2, 2) + moriche(1240, 1572, 210, "#33203a", 3, 2),
                        mid=meadow(1560, "#4a2c40", "#120f18", "#d07a4c", 2, 9) + mist(1610, "#c8785a", .22, 34) + moriche(110, 1880, 720, "#150f1c", 5),
                        fg="", glow=glow(960, 1420, 700, "#ffb070", .25), actor=dict(box=(0, 700, 1350, 2400), fn=_plains), focus=[.5, .74])


# 2. silbon: first full look, huge cold moon behind him, his breath whistles out
def _silbon(ts, t):
    y = 2230
    return silbon3(640, y, 1.28, t, "whistle", look=(.2 + .4 * sn(t * .7), 0)) + breath(*mouth(668, y, 1.28), t, 1, 4, 620, "#5f8f78", 1.35, .9) + wind_grass(t, 2430, 380, 60, "#05070c", 8)


SCENES["silbon"] = dict(bg=sky("#070a1c", "#31446e") + stars(42, 120, 1500) + bigmoon(700, 1330, 430, "#eef0dc", .42) + streaks(900, 1900, "#0d142c", 12, 7, .8) + moriche(140, 2010, 420, "#0d1428", 4, 3) + moriche(1240, 2000, 350, "#0d1428", 6, 3),
                        mid=meadow(1990, "#1d2c48", "#070a10", "#8fb0d0", 3, 7) + mist(2010, "#90a8d0", .32, 46), fg="", glow=glow(700, 1330, 900, "#dfe8ff", .20),
                        actor=dict(box=(0, 700, 1350, 2400), fn=_silbon), focus=[.5, .57])


# 3. curse: he trudges past a dead tree under a blood-red sky, forever
def _curse(ts, t):
    x = 90 + STEP * 1.18 * .58 * ts
    return silbon3(x, 2290, 1.18, t, "walk", speed=.58, grin=.1) + wind_grass(t, 2430, 260, 50, "#0c0508", 9)


SCENES["curse"] = dict(bg=sky("#1c0a20", "#c2402e") + stars(43, 40, 700) + bigmoon(1010, 1560, 250, "#ff9a5a", .5) + streaks(1000, 1900, "#3a0f22", 14, 11, .8) + streaks(1500, 1900, "#ff8a4a", 6, 12, .3) + moriche(180, 1935, 300, "#380f20", 7, 2) + moriche(420, 1940, 220, "#380f20", 8, 2),
                       mid=meadow(1920, "#5a1c24", "#12070c", "#e0603a", 4, 7) + mist(1945, "#e0704a", .22, 40) + deadtree(1130, 2110, 520, "#14080e", 5), fg="", glow=glow(1010, 1560, 800, "#ff7a48", .20),
                       actor=dict(box=(-250, 900, 1450, 2400), fn=_curse), focus=[.42, .68])


# 4. count: at the camp fire he takes bone after bone and holds it to the light
def _count(ts, t):
    o = "".join(bone(560 + k * 62, 2300 + (k % 3) * 26, 70 + k * 47, 88) for k in range(5)) + skull(850, 2300, 12, 1.0) + bone(1180, 2330, 100, 100)
    o += silbon3(420, 2280, 1.22, t, "count", look=(.7, .2), grin=.5) + fire(1000, 2310, 1.35, t)
    return o + wind_grass(t, 2440, 150, 46, "#0a0806", 12)


SCENES["count"] = dict(bg=sky("#05070f", "#1c2440") + stars(44, 160, 1700) + streaks(700, 1700, "#101a34", 8, 14, .7) + moriche(1150, 1900, 380, "#0a101e", 9, 3) + moriche(960, 1890, 260, "#0c1322", 10, 3),
                       mid=meadow(1880, "#1c2434", "#150f0a", "#c07a3a", 5, 7) + glow(1000, 2300, 760, "#ff8a30", .30), fg="", glow=glow(1000, 2200, 780, "#ff9a40", .28),
                       actor=dict(box=(0, 900, 1350, 2400), fn=_count), focus=[.52, .64])


# 5. far: the tune sounds far away. The herdsman listens; behind him the Whistler bends out of the dark
def _far(ts, t):
    k = ease((ts - .3) / 1.7)
    o = breath(1330, 900, t, -1, 2, 420, "#bfe0c0", .6)
    o += silbon3(mix(840, 760, k), 2440, 1.72, t, "loom", flip=True, k=k, alpha=mix(.25, 1, ease(ts / 1.2)), look=(.4, .7), feet=False)
    return o + human(380, 2420, 1.6, t, "stand" if ts < 1.9 else "scared", look=(-1 if ts < 1.2 else 1, 0), **LLANERO) + wind_grass(t, 2440, 200, 44, "#04060a", 14)


SCENES["far"] = dict(bg=sky("#060818", "#243458") + stars(45, 110, 1500) + bigmoon(230, 780, 150, "#e6ecdc", .4) + streaks(700, 1800, "#0b1228", 12, 16, .8) + moriche(1200, 2010, 460, "#0a1122", 11, 4),
                     mid=meadow(1980, "#18263e", "#06080e", "#7a9cc0", 6, 6) + mist(2000, "#8098c4", .36, 60), fg="", glow=glow(230, 780, 900, "#dfe8ff", .14),
                     actor=dict(box=(0, 500, 1350, 2400), fn=_far), focus=[.5, .62], cap=.78)


# 6. near: now it screams in his ears, yet the Whistler is only a speck on the horizon
def _near(ts, t):
    o = silbon3(1085 - 11 * ts, 1838, .16, t, "walk", flip=True, feet=False, speed=.4) + wind_grass(t, 1860, 60, 34, "#141a2a", 3, 930, 1240)
    o += human(500, 2520, 1.75, t, "stand", look=(1, -.2), expr="scared", **LLANERO)
    for j in range(3): o += breath(1300, 1150 + j * 210, t + j * 1.3, -1, 3, 780, s=1.5)
    return o + wind_grass(t, 2440, 260, 48, "#07080e", 16)


SCENES["near"] = dict(bg=sky("#120f2c", "#7a4a62") + stars(46, 80, 1100) + bigmoon(1080, 1660, 170, "#ffe2c0", .5) + streaks(900, 1750, "#2a1c40", 12, 18, .8) + moriche(180, 1830, 300, "#241a34", 12, 3) + moriche(340, 1832, 210, "#241a34", 13, 3),
                      mid=meadow(1815, "#3a2c48", "#0c0a12", "#c89080", 7, 8) + mist(1840, "#c89aa0", .26, 36), fg="", glow=glow(1080, 1660, 700, "#ffd0a0", .20),
                      actor=dict(box=(0, 600, 1350, 2400), fn=_near), focus=[.5, .66], cap=.78)


# 7. house: seen from inside. Door barred, one candle, the family prays; he walks past the window, stops, and looks in
WX0, WY0, WX1, WY1 = 420, 760, 1110, 1660


def _house(ts, t):
    v = STEP * 1.5 * .7; stop = 3.9; x = 1240 - v * min(ts, stop)
    m = "walk" if ts < stop else "whistle"
    o = silbon3(x, 2425, 1.5, t if m == "walk" else t, m, flip=True, speed=.7, look=(0 if ts > stop + .5 else .3, .3 if ts > stop else 0), feet=False, legs=False)
    if ts > stop: o += breath(*mouth(x, 2425, 1.5, -1), t, -1, 3, 420, s=1.2)
    return o


def _pray(x, y, s, col, hair, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>' + sh("M-120,0 Q-128,-190 -70,-262 Q-20,-300 40,-262 Q104,-190 112,0Z", col, sx=20, extra=folds(((-20, -250, -60, 0, 12), (20, -240, 40, 0, 12)), col))
            + sh("M-52,-300 Q-60,-384 6,-392 Q66,-388 62,-318 Q60,-270 12,-262 Q-44,-262 -52,-300Z", "#b98a64", w=5.5, sx=10) + sh("M-58,-300 Q-84,-404 0,-412 Q62,-412 62,-352 Q30,-372 6,-356 Q-10,-300 -30,-262 Q-56,-268 -58,-300Z", hair, w=5.5, sx=10)
            + ln("M34,-326 q12,8 22,2 M40,-296 q8,3 14,0", "#3a2018", 4) + sh("M10,-196 Q60,-230 92,-214 L96,-262 Q104,-276 110,-260 L112,-196 Q92,-160 30,-150Z", tint(col, -.1), w=5.5, sx=8) + sh("M94,-216 L98,-272 Q106,-284 112,-270 L116,-214Z", "#b98a64", w=4.5, sx=4) + '</g>')


_wall = (f'<path fill-rule="evenodd" d="M-20,-20 H1370 V2420 H-20Z M{WX0},{WY0} V{WY1} H{WX1} V{WY0}Z" fill="#4a3424"/>')
_ys = range(120, 2100, 170)
_boards = "".join(f'<path d="M-20,{y} H{WX0 if WY0 < y < WY1 else 1370}{f" M{WX1},{y} H1370" if WY0 < y < WY1 else ""}" stroke="#22150e" stroke-width="7" opacity=".6"/>' for y in _ys) + "".join(f'<path d="M{(y * 7) % 1200},{y} v170" stroke="#22150e" stroke-width="6" opacity=".5"/>' for y in _ys if not (WX0 < (y * 7) % 1200 < WX1 and WY0 - 170 < y < WY1))
_frame = (f'<path d="M{WX0},{(WY0 + WY1) // 2} H{WX1} M{(WX0 + WX1) // 2},{WY0} V{WY1}" stroke="{INK}" stroke-width="36"/><path d="M{WX0},{(WY0 + WY1) // 2} H{WX1} M{(WX0 + WX1) // 2},{WY0} V{WY1}" stroke="#6a4a30" stroke-width="24"/>'
          f'<path d="M{WX0 - 20},{WY0 - 20} H{WX1 + 20} V{WY1 + 20} H{WX0 - 20}Z" fill="none" stroke="{INK}" stroke-width="56"/><path d="M{WX0 - 20},{WY0 - 20} H{WX1 + 20} V{WY1 + 20} H{WX0 - 20}Z" fill="none" stroke="#7a5636" stroke-width="42"/><path d="M{WX0 - 70},{WY1 + 30} H{WX1 + 70} V{WY1 + 78} H{WX0 - 70}Z" fill="#8a623e" stroke="{INK}" stroke-width="7"/>')
_cross = ln("M200,900 V1180 M120,985 H280", INK, 38) + ln("M200,900 V1180 M120,985 H280", "#9a7040", 24)
_candle = f'<g transform="translate(700,1985)" {OUT}>' + sh("M-26,0 L-24,-120 Q-10,-136 6,-124 Q24,-134 26,-112 L28,0Z", "#e8dcb8", w=5, sx=8) + '<ellipse cx="0" cy="4" rx="62" ry="16" fill="#8a6a3a"/></g>' + flame(702, 1868, .52, .4)
SCENES["house"] = dict(bg=sky("#0a1024", "#4a6a9a") + stars(47, 90, 1500) + bigmoon(560, 980, 120, "#eef2e0", .5) + streaks(900, 1600, "#16223e", 9, 20, .7) + moriche(960, 1640, 420, "#101a30", 14, 3) + meadow(1540, "#22344e", "#101826", "#8fb0d0", 8, 5, 1800, 14, 90), mid="",
                       fg=texture(_wall, .004, .05, .5, 4) + _boards + _frame + f'<path d="M-20,-20 H1370 V2420 H-20Z" fill="#05040a" opacity=".34"/>' + _cross + glow(700, 1840, 820, "#ff9a40", .42) + _pray(330, 2240, 1.35, "#7a3a34", "#1c1418") + _pray(1040, 2240, 1.35, "#3a4a5e", "#2a1c18", True)
                       + sh("M-40,2050 Q675,1990 1390,2050 V2440 H-40Z", "#5a3c26", w=8, sx=4, sy=16, extra=ln("M0,2120 Q675,2070 1350,2120 M0,2220 Q675,2180 1350,2220", "#2e1c10", 5, .7)) + _candle + glow(702, 1830, 260, "#ffd070", .5),
                       glow=glow(700, 1840, 500, "#ffb050", .05), actor=dict(box=(0, 500, 1350, 2400), fn=_house), focus=[.54, .53])
