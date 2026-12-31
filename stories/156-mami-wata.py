"""Scenes for 156-mami-wata (West African water spirit). Animated: Mami Wata (new rig mamiwata: rises, sways, beckons, snake, mirror) and the fisherman (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
FISH = dict(coat="#c8503a", pants="#e8dcc0", skin="#7a4a30", hair="#14101a", hat=False)
WY = 1950
NIGHT = lambda sd=5: sky("#070b1e", "#1c3050") + stars(sd, 70, 900)


def canoe(x, y, s=1.0, t=0.0, cargo=False):
    r = sn(t * 1.3) * 2
    o = f'<g transform="translate({x},{y + sn(t * 1.7) * 4:.1f}) rotate({r:.1f}) scale({s})" {OUT}><path d="M-300,-30 Q-340,-60 -380,-90 Q-200,0 0,10 Q200,0 380,-90 Q340,-60 300,-30 Q150,30 0,34 Q-150,30 -300,-30Z" fill="#6a4426"/><path d="M-300,-30 Q0,10 300,-30" fill="none" stroke-width="6"/>'
    if cargo:
        o += "".join(f'<path d="M{-150 + i * 60},-34 q20,-34 50,-20 q-10,24 -50,20Z" fill="{["#9ab4c8", "#c8d4dc", "#e0a050"][i % 3]}" stroke-width="3"/>' for i in range(6))
        o += "".join(f'<circle cx="{-120 + i * 52}" cy="{-50 - (i % 2) * 14}" r="14" fill="#f0c040" stroke-width="3"/>' for i in range(6))
    return o + '</g>'


def hut(x, y, s=1.0, lit="#f3c555"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-120" y="-190" width="240" height="190" fill="#8a6a44"/><path d="M-170,-180 L0,-330 L170,-180Z" fill="#b89a50"/>'
            f'<rect x="-30" y="-120" width="60" height="120" fill="{lit}"/><path d="M-90,-170 v170 M90,-170 v170" stroke="#5a4426" stroke-width="5"/></g>')


# 1. dusk over a lagoon village: a fisherman walks to his canoe
def _lagoon(ts, t):
    return human(150 + ts * 55, 2340, 1.45, t, "walk", expr="calm", look=(1, 0), **FISH)


SCENES["lagoon"] = dict(bg=sky("#1c1240", "#e0784a") + stars(3, 14, 500) + hill_night(1650, "#1b2a24", 4, 200) + coconut_palm(1100, 1750, 900, "#1e3a2c", 5) + coconut_palm(1260, 1750, 760, "#1e3a2c", 6),
                        mid=ground(1900, "#3a3020", 7) + hut(260, 1990, 1.1) + hut(520, 1960, .8) + lakewater(2060, "#1c2a48", "#3a4a70", 8) + canoe(900, 2150, .9),
                        fg=reeds(2420, 9, 10, "#10191a"), glow=glow(800, 1500, 800, "#ff9a55", .3), actor=dict(box=(0, 1700, 1350, 2400), fn=_lagoon))


# 2. Mami Wata rises: mirror, snake, long hair
def _spirit(ts, t):
    return mamiwata(675, WY + 120, 1.15, t, "rise", rise=min(1, .15 + ts * .22), look=(sn(t * .5) * .5, 0))


SCENES["spirit"] = dict(bg=NIGHT(10) + moon(1000, 480, 150) + coconut_palm(120, 1700, 800, "#10201a", 11),
                        mid=lakewater(WY, "#10223a", "#1c3a5a", 12), fg="", glow=glow(1000, 480, 800, "#d8e8ff", .2) + glow(675, 1500, 500, "#9fe8ff", .12),
                        actor=dict(box=(0, 900, 1350, 2400), fn=_spirit))


# 3. the fisherman alone in the canoe, the lagoon unnaturally still
def _canoe(ts, t):
    return canoe(675, 2150, 1.2, t) + human(650, 2140, 1.35, t, "stand", expr="calm" if ts < 2 else "shocked", look=(sn(t * .7), 0), **FISH)


SCENES["canoe"] = dict(bg=NIGHT(13) + moon(300, 520, 130) + treeline(1750, "#0c1a18", 14, 200, 380),
                       mid=lakewater(1900, "#10223a", "#1c3a5a", 15), fg=reeds(2420, 16, 8, "#10191a"), glow=glow(300, 520, 800, "#d8e8ff", .2),
                       actor=dict(box=(100, 1450, 1250, 2400), fn=_canoe))


# 4. a shining shape rises: huge close-up
def _rise(ts, t):
    return mamiwata(675, 2330, 1.9, t, "beckon", rise=min(1, .2 + ts * .3), look=(0, 0))


SCENES["rise"] = dict(bg=sky("#050a18", "#14283e") + stars(17, 40, 700) + moon(675, 420, 200), mid=lakewater(2200, "#0e1c32", "#1a3452", 18), fg="",
                      glow=glow(675, 1100, 800, "#9fe8ff", .2), actor=dict(box=(0, 700, 1350, 2400), fn=_rise))


# 5. riches for those who honour her; the fisherman cheers, then freezes
def _gifts(ts, t):
    ex = "grin" if ts < 3 else "scared"
    return canoe(675, 2200, 1.25, t, True) + human(660, 2190, 1.4, t, "cheer" if ts < 3 else "scared", expr=ex, look=(0, 0), **FISH) + mamiwata(1100, 1760, .7, t, "rise", rise=.9, alpha=.55)


SCENES["gifts"] = dict(bg=sky("#0a1226", "#2a4a6a") + stars(19, 50, 700) + moon(250, 520, 120) + treeline(1700, "#0c1a18", 20, 200, 360),
                       mid=lakewater(1760, "#10223a", "#1c3a5a", 21), fg="", glow=glow(675, 2000, 600, "#ffd060", .22), actor=dict(box=(0, 1350, 1350, 2400), fn=_gifts))


# 6. calm lagoon again; the spirit sinks back
def _end(ts, t):
    return canoe(500, 2200, 1.2, t) + human(480, 2190, 1.4, t, "stand", expr="calm", look=(1, 0), **FISH) + mamiwata(1000, 1900, .9, t, "emerge", rise=max(0, 1 - ts * .22), alpha=.8)


SCENES["end"] = dict(bg=sky("#0a1226", "#3a4a6a") + stars(22, 40, 600) + moon(850, 520, 170) + treeline(1750, "#0c1a18", 23, 200, 360),
                     mid=lakewater(1900, "#10223a", "#1c3a5a", 24), fg=reeds(2420, 25, 8, "#10191a"), glow=glow(850, 520, 800, "#d8e8ff", .22), actor=dict(box=(0, 1300, 1350, 2400), fn=_end))
