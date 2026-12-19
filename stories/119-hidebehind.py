"""Scenes for 119-hidebehind (American lumberjack folklore). Animated: the hidebehind (new rig) creeping, peeking and hiding behind trees; loggers chopping, walking, turning, scared, running."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
EYE = "#e8f2c8"


def woods_bg(seed, top="#0a1022", bot="#2a3858", mx=1050, my=380, r=100):
    return sky(top, bot) + stars(seed, 90, 1000) + moon(mx, my, r) + pineline(1500, "#0f1a22", seed, 500, 900, 120) + pineline(1750, "#0a1218", seed + 1, 500, 900, 140)


def logger(x, y, s, t, mode="stand", flip=False, look=(1, 0), expr="calm", old=False, **kw):
    if old:
        return human(x, y, s, t, mode, coat="#6a3a2a", pants="#3a3a44", hat=True, flip=flip, expr=expr, look=look, beard="#c9c8c0", **kw)
    return human(x, y, s, t, mode, coat="#8a3a2a", pants="#2a3040", hat=True, flip=flip, expr=expr, look=look, **kw)


def floor(y=2150, col="#1c261c", seed=3):
    return f'<path d="M-20,{y} Q400,{y - 70} 800,{y - 20} T1370,{y - 50} V2420 H-20Z" fill="{col}" {OUT}/>' + grass(2395, "#0e1a14", seed, 14)


# 1. camp: loggers chop, the old logger warns, something peeks from the trees
def _camp(ts, t):
    o = logger(170, 2260, 1.5, t, "chop", hold="hatchet", look=(1, 0))
    o += logger(470, 2300, 1.45, t + .6, "chop", hold="hatchet", look=(1, 0))
    o += logger(790, 2290, 1.55, t, "point" if int(t * .5) % 2 == 0 else "wave", old=True, flip=True, look=(-1, 0))
    o += hidebehind(1190, 2210, 1.1, t, "peek", flip=True, look=(-1, 0))
    return o


SCENES["camp"] = dict(bg=woods_bg(191) + cabin(250, 1850, 1.0, "#f3c555", "#5a3a28", "#2a1c18"), mid=floor(),
                      fg=trunk(1090, 190, "#1a1612", 10) + trunk(-80, 190, "#1a1612", 10), glow=glow(250, 1750, 500, "#ffb060", .16),
                      actor=dict(box=(0, 1200, 1350, 2400), fn=_camp), focus=[.5, .7])


# 2. trail: logger walks home at dusk, creature follows, ducking behind trunks
def _trail(ts, t):
    lx = 260 + 150 * ts
    o = hidebehind(lx - 520 + 40 * math.sin(ts), 2260, 1.15, t, "stalk", look=(1, 0))
    o += logger(lx, 2300, 1.5, t, "walk", hold="lantern", look=(1, 0))
    return o


SCENES["trail"] = dict(bg=woods_bg(193, "#1a1a30", "#6a4a5a", 220, 330, 90),
                       mid=floor(2180, "#1e241a", 7) + fog(1950, 300, op=.3),
                       fg=trunk(330, 110, "#14110f", 14) + trunk(900, 120, "#14110f", -20), glow="",
                       actor=dict(box=(0, 1300, 1350, 2400), fn=_trail), focus=[.5, .65])


# 3. turn: every time he turns, it slips behind a tree
def _turn(ts, t):
    turned = ts > 1.4
    k = ease((ts - 1.4) / .5)
    cx = 760 - 400 * k
    o = hidebehind(cx, 2250, 1.3, t, "stalk" if (ts < 1.4 or 0 < k < 1) else "peek", look=(1, 0))
    o += logger(1000, 2300, 1.6, t, "stand" if turned else "walk", flip=turned, look=(-1, 0), hold="lantern")
    return o


SCENES["turn"] = dict(bg=woods_bg(195, "#0a1022", "#2a3050", 1100, 300, 90), mid=floor(2200, "#182018", 9) + fog(2000, 260, op=.35),
                      fg=trunk(260, 230, "#14110f", 16), glow="", actor=dict(box=(0, 1200, 1350, 2400), fn=_turn), focus=[.45, .62])


# 4. unseen: only pale eyes between the trunks
def _unseen(ts, t):
    o = ""
    spots = [(330, 1250), (900, 1500), (560, 1820), (1050, 1150)]
    for i, (ex, ey) in enumerate(spots):
        a = max(0.0, sn(ts * 1.3 + i * 1.7)) ** 3
        if a > .02:
            o += (f'<g opacity="{a:.2f}"><ellipse cx="{ex - 34}" cy="{ey}" rx="22" ry="32" fill="{EYE}"/><ellipse cx="{ex + 34}" cy="{ey}" rx="22" ry="32" fill="{EYE}"/>'
                  f'<circle cx="{ex - 30}" cy="{ey + 4}" r="9" fill="#0b0d08"/><circle cx="{ex + 38}" cy="{ey + 4}" r="9" fill="#0b0d08"/></g>')
    o += f'<text x="675" y="2150" font-size="360" font-weight="bold" fill="{EYE}" {OUT} text-anchor="middle" opacity=".85" transform="rotate({sn(t * 2) * 4:.1f} 675 2000)">?</text>'
    return o


SCENES["unseen"] = dict(bg=sky("#03050c", "#0e1626") + trunk(60, 200, "#0c0e10", 10) + trunk(520, 170, "#0a0c0e", -14) + trunk(940, 220, "#0c0e10", 18) + pineline(2000, "#070a0e", 11, 700, 1100, 140),
                        mid=fog(1700, 500, "#506078", .22), fg=trunk(-120, 220, "#050608", 22) + trunk(1180, 240, "#050608", -20), glow="",
                        actor=dict(box=(0, 900, 1350, 2400), fn=_unseen), focus=[.5, .5], fog=True)


# 5. snap: young logger hears a branch snap, spins around, the trail is empty
def _snap(ts, t):
    o = ""
    if ts < 3.3:
        o += hidebehind(250, 2260, 1.3, t, "freeze" if ts > 1.2 else "peek", look=(1, 0))
    if ts < 1.6:
        o += logger(820, 2300, 1.6, t, "walk", hold="lantern", look=(1, 0))
    elif ts < 3.3:
        o += logger(870, 2300, 1.6, t, "stand", expr="shocked", look=(-1, 0), hold="lantern")
        if ts < 2.6:
            o += f'<path d="M470,1560 l50,-40 l-20,50 l60,-20 l-50,56" fill="none" stroke="#f3e8b0" stroke-width="10"/><text x="560" y="1500" font-size="120" font-weight="bold" fill="#f3e8b0" {OUT}>CRACK</text>'
    else:
        o += logger(870, 2300, 1.6, t, "scared", flip=True, expr="shocked", look=(-1, 0), hold="lantern")
    return o


SCENES["snap"] = dict(bg=woods_bg(197, "#0a0e1e", "#26304e", 200, 340, 90), mid=floor(2200, "#161e18", 13) + fog(2050, 240, op=.3),
                      fg=trunk(130, 240, "#120f0d", 14), glow="", actor=dict(box=(0, 1200, 1350, 2400), fn=_snap), focus=[.5, .65], rain=False)


# 6. run: he runs for the lit cabin; far behind, something stays hidden
def _run(ts, t):
    o = hidebehind(210, 2230, .8, t, "peek", look=(1, 0))
    o += logger(280 + 190 * ts, 2300, 1.6, t, "run", expr="scared", hold="lantern", look=(1, 0))
    return o


SCENES["run"] = dict(bg=woods_bg(199, "#0a1022", "#2a3858", 150, 340, 90) + cabin(1060, 1900, 1.1, "#ffd070", "#5a3a28", "#2a1c18"), mid=floor(2200, "#182018", 15) + fog(2000, 260, op=.3),
                     fg=trunk(60, 190, "#120f0d", 12), glow=glow(1000, 1850, 700, "#ffb060", .2), actor=dict(box=(0, 1300, 1350, 2400), fn=_run), focus=[.5, .7])


# 7. ask: someone stands alone; behind him a tall shape leans out from a trunk
def _ask(ts, t):
    o = hidebehind(1010, 2300, 1.7, t, "peek", flip=True, look=(-1, 0))
    o += logger(520, 2350, 1.6, t, "back", back=True, look=(0, -.3))
    return o


SCENES["ask"] = dict(bg=sky("#060a18", "#1a2240") + stars(201, 100, 1100) + moon(300, 420, 120) + pineline(1650, "#0b121a", 21, 600, 1000, 130), mid=floor(2250, "#141c16", 17) + fog(2100, 260, op=.3),
                     fg=trunk(930, 220, "#0e0c0a", 12) + trunk(-100, 200, "#0e0c0a", 10), glow="", actor=dict(box=(0, 1200, 1350, 2400), fn=_ask), focus=[.5, .55])
