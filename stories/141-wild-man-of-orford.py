"""Scenes for 141-wild-man-of-orford (Suffolk, c. 1170). Animated: the wild man (new rig: thrashes, gnaws a fish, runs, dives, laughs) plus fishermen and soldiers (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
SEA = lambda: sky("#1a2038", "#6a6a82") + stars(5, 40, 700)
FISH = dict(coat="#5a6a7a", pants="#3a3a2a", hat=True)
SOLD = dict(coat="#7a2a2a", pants="#3a3d49", helmet=True)


def boat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-230,-60 L230,-60 L170,40 L-170,40Z" fill="#6a4a2c"/><path d="M-230,-60 L230,-60" stroke="#c8a060" stroke-width="10"/>'
            f'<rect x="-8" y="-340" width="16" height="280" fill="#4a3a2a"/><path d="M8,-330 L150,-100 L8,-100Z" fill="#d6cfb8"/></g>')


STONE = '<rect width="1350" height="2400" fill="#1c1a22"/><rect x="-20" y="-20" width="1390" height="1990" fill="#585c68" stroke="#0d0f15" stroke-width="6"/>' + "".join(f'<path d="M-20,{y} H1370" stroke="#0d0f15" stroke-width="4" opacity=".6"/>' + "".join(f'<path d="M{x + (110 if (y // 130) % 2 else 0)},{y} v130" stroke="#0d0f15" stroke-width="4" opacity=".6"/>' for x in range(0, 1400, 220)) for y in range(0, 1970, 130))


def beach(y=2000):
    return ground(y, "#8a7c5c", 4, False) + "".join(f'<ellipse cx="{x}" cy="{yy}" rx="30" ry="9" fill="none" stroke="#0d0f15" stroke-width="3" opacity=".4"/>' for x, yy in ((200, 2200), (600, 2300), (1000, 2180), (800, 2360)))


# 1. coast: fishermen haul in the nets
def _coast(ts, t):
    return (human(420, 2300, 1.5, t, "reach", look=(-1, 0), flip=True, **FISH) + human(700, 2300, 1.5, t, "reach", look=(-1, 0), flip=True, **FISH))


SCENES["coast"] = dict(bg=SEA() + moon(1000, 520, 110, "#f0ecd8") + waves(1250, "#24385a", 3, 6, 26), mid=boat(330, 1620, 1.1) + beach(2000), fg="", glow=glow(1000, 520, 600, "#f0ecd8", .14),
                       actor=dict(box=(0, 1500, 1350, 2400), fn=_coast))


# 2. the net: a hairy man thrashes inside
def _net(ts, t):
    o = wildman(675, 2300, 2.1, t, "thrash", look=(1, 0))
    o += human(160, 2330, 1.3, t, "scared", look=(1, 0), **FISH) + human(1190, 2330, 1.3, t, "scared", flip=True, look=(-1, 0), **FISH)
    return o


SCENES["net"] = dict(bg=SEA() + waves(1500, "#24385a", 3, 5, 26), mid=beach(1950), fg=fishnet(180, 1180, 1180, 2380, "#d8d0b0", 11, 40), glow=glow(675, 1800, 700, "#cfd8ff", .12),
                     actor=dict(box=(0, 1200, 1350, 2400), fn=_net))


# 3. soldiers lock him in the castle keep
def _keep(ts, t):
    o = human(420, 2330, 1.4, t, "stand", look=(1, 0), hold="spear", **SOLD) + wildman(675, 2330, 1.5, t, "stand", look=(-.5, 0))
    o += human(930, 2330, 1.4, t, "point", flip=True, look=(-1, 0), **SOLD)
    return o


SCENES["keep"] = dict(bg=sky("#10142a", "#4a4a62") + stars(8, 50, 800) + moon(250, 430, 100, "#f0ecd8") + keep(675, 1850, 1.5), mid=ground(1850, "#3a3a30") + road(1900, "#6a5a47", 675, 60, 520), fg="", glow=glow(675, 1300, 800, "#f3c555", .1),
                     actor=dict(box=(0, 1500, 1350, 2400), fn=_keep))


# 4. in the cell he gnaws a raw fish and stares out
def _cell(ts, t):
    return wildman(675, 2330, 2.0, t, "eat", look=(1, 0))


SCENES["cell"] = dict(bg=STONE + window(675 - 150, 360, 300, 380, "#6a7a9a"), mid=f'<rect x="-20" y="2000" width="1400" height="420" fill="#3a3226" {OUT}/>' + "".join(f'<path d="M{x},2060 l40,-30 M{x + 40},2200 l-50,-24" stroke="#8a7a3a" stroke-width="6"/>' for x in range(60, 1350, 190)),
                      fg="".join(f'<rect x="{x}" y="330" width="16" height="450" fill="#2a2c34" {OUT}/>' for x in range(560, 800, 70)) + torch(150, 1250, 1.3, 0) , glow=glow(150, 1150, 500, "#ff9a3a", .3),
                      actor=dict(box=(100, 1250, 1250, 2400), fn=_cell))


# 5. he escapes: runs for the waves and dives in
def _escape(ts, t):
    wx = 120 + ts * 330
    if ts < 1.9:
        o = wildman(wx, 2250, 1.6, t, "run", look=(1, 0))
    else:
        o = wildman(wx, 2250, 1.6, t, "dive", k=min(1.0, (ts - 1.9) / 1.2))
    o += human(max(-100, wx - 480), 2330, 1.4, t, "run", look=(1, 0), expr="shocked", **SOLD)
    return o


SCENES["escape"] = dict(bg=SEA() + moon(300, 480, 100, "#f0ecd8") + waves(1650, "#24385a", 3, 5, 26), mid=ground(2130, "#8a7c5c", 4, False) + ground(2330, "#7a6e50", 4, False), fg="", glow=glow(300, 480, 600, "#f0ecd8", .12),
                        actor=dict(box=(0, 1500, 1350, 2400), fn=_escape))


# 6. his head bobs up in the waves, laughing
def _sea(ts, t):
    return wildman(780, 2150 + sn(t * 2) * 14, 2.0, t, "laugh", look=(-1, 0)) + human(180, 2000, .9, t, "scared", look=(1, 0), **SOLD)


SCENES["sea"] = dict(bg=SEA() + moon(1050, 420, 100, "#f0ecd8") + waves(1500, "#24385a", 3, 3, 26), mid=ground(2060, "#8a7c5c", 4, False).replace("L1370,2420 L-20,2420Z", "L300,2420 L-20,2420Z"), fg=waves(2000, "#1d3552", 6, 4, 30),
                     glow=glow(1050, 420, 600, "#f0ecd8", .12), actor=dict(box=(0, 1350, 1350, 2400), fn=_sea))


# 7. gone: only the grey water
def _end(ts, t):
    return wildman(675, 2250, 2.2, t, "stand", look=(0, 0), alpha=.92)


SCENES["end"] = dict(bg=SEA() + moon(675, 520, 140, "#f0ecd8") + waves(1400, "#24385a", 6, 6, 26), mid="", fg=waves(1980, "#1d3552", 7, 5, 32), glow=glow(675, 520, 800, "#f0ecd8", .16),
                     actor=dict(box=(200, 1300, 1150, 2400), fn=_end))
