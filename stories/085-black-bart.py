"""Scenes for 085-black-bart (California stagecoach bandit). Animated: Black Bart (new bart() rig), stagecoach with horses, detectives (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
DET = dict(coat="#3a3a4a", pants="#22252d", hair="#2a2a2a", hat=True)
DET2 = dict(coat="#5a3a2a", pants="#22252d", hair="#6a4a2a", hat=True, beard="#5a4a3a")


def night(seed):
    return sky("#0a1226", "#4a4a66") + stars(seed, 40, 800) + moon(1050, 300, 90)


def hills(y, col, seed, hi=300):
    return hill_night(y, col, seed, hi)


def rocks(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-200,0 L-150,-200 L-30,-300 L90,-220 L200,0Z" fill="#4a4a54"/><path d="M-30,-300 L-10,-140 L90,-220Z" fill="#5a5a66" stroke="none"/></g>'


# 0 road: the stagecoach rolls along the mountain road
def _road(ts, t):
    return stagecoach(-150 + ts * 110, 1950, .75, t, "trot")


SCENES["road"] = dict(bg=night(8501) + hills(1400, "#1b2a24", 8502, 320) + ground(1800, "#4a3a2c", 8503), mid=road(1830, "#6a5a47", 675, 200, 900),
                      fg=grass(2380, "#1a2e22", 8504, 16), glow=glow(700, 1700, 700, "#f3c555", .12),
                      actor=dict(box=(0, 1100, 1350, 2100), fn=_road))


# 1-2 stop: Bart steps out of the rocks and aims at the stopped coach
def _stop(ts, t):
    k = cl(ts / 1.5)
    return (stagecoach(1480, 2050, .62, t, "stop", flip=True) + bart(180 + k * 120, 2260, 1.55, t, "aim"))


SCENES["stop"] = dict(bg=night(8505) + hills(1400, "#1b2a24", 8506, 320) + ground(1800, "#4a3a2c", 8507), mid=rocks(100, 1900, 1.5),
                      fg=grass(2380, "#1a2e22", 8508, 16), glow=glow(700, 1700, 700, "#f3c555", .12),
                      actor=dict(box=(0, 1000, 1350, 2400), fn=_stop))


# 3 poem: Bart leaves a poem on the empty strongbox
def _poem(ts, t):
    drift = f'<g transform="translate(980,{1800 + sn(t * 2) * 10:.0f}) rotate({-6 + sn(t * 1.5) * 4:.0f})"><rect x="-120" y="-150" width="240" height="300" fill="#efe6c8" {OUT}/><path d="M-84,-100 h160 M-84,-60 h130 M-84,-20 h150 M-84,20 h110 M-84,60 h140 M-84,100 h90" stroke="#3a2a18" stroke-width="7"/></g>'
    return bart(300, 2290, 1.75, t, "write") + drift


SCENES["poem"] = dict(bg='<rect width="1350" height="2400" fill="#14100c"/>' + sky("#0a1226", "#3a3a56") + stars(8509, 30, 800) + ground(1800, "#4a3a2c", 8510)
                      + f'<g {OUT}><rect x="560" y="2010" width="400" height="200" fill="#5a3a22"/><path d="M560,2010 Q760,1900 960,2010Z" fill="#6a4a2c"/><rect x="740" y="2060" width="40" height="50" fill="#c9a24a"/></g>',
                      mid='', fg='', glow=glow(300, 1900, 600, "#ffd98a", .2), actor=dict(box=(0, 1300, 1350, 2400), fn=_poem))


# 4 chase: detectives ride/run through the hills after a shadow
def _chase(ts, t):
    return (human(-80 + ts * 320, 2250, 1.5, t, "run", hold="lantern", look=(1, 0), **DET)
            + human(-300 + ts * 320, 2290, 1.4, t + .6, "run", look=(1, 0), **DET2)
            + bart(1100 + ts * 20, 1760, .55, t, "walk", alpha=.55))


SCENES["chase"] = dict(bg=night(8511) + hills(1300, "#1b2a24", 8512, 340) + hills(1650, "#14241c", 8513, 220) + ground(1800, "#4a3a2c", 8514) + fog(1650, 260, "#93a3bb", .3),
                       mid='', fg=grass(2380, "#1a2e22", 8515, 16), glow='', actor=dict(box=(0, 1500, 1350, 2400), fn=_chase))


# 5-6 clue: the dropped handkerchief and the detective who finds it
def _clue(ts, t):
    hk = (f'<g transform="translate(900,2230) rotate(-8)" {OUT}><path d="M-110,-80 L110,-90 L120,70 L-100,80Z" fill="#e8e4d8"/><path d="M-110,-80 L110,-90" stroke="#9a8a6a" stroke-width="8"/>'
          '<text x="-50" y="20" font-size="44" font-family="DejaVu Sans" fill="#3a4a8a" stroke="none">F.X.O.7</text></g>')
    return hk + human(380, 2210, 1.7, t, "reach", hold="lantern", expr="calm" if ts < 2 else "shocked", look=(1, 1), **DET)


SCENES["clue"] = dict(bg=night(8516) + treeline(1650, "#10151f", seed=8517, hmin=300, hmax=600) + ground(1750, "#3a2e22", 8518),
                      mid='', fg=grass(2390, "#1a2e22", 8519, 16), glow=glow(800, 2200, 600, "#ffd98a", .3),
                      actor=dict(box=(0, 1500, 1350, 2400), fn=_clue))


# 7-9 gate: Bart walks out of the prison gate and fades into the fog
def _gate(ts, t):
    k = cl(ts / 5)
    return bart(380 + k * 520, 2250, 1.6, t, "walk", sack=False, alpha=1 - cl((ts - 2.5) / 3.5) * .95)


SCENES["gate"] = dict(bg=sky("#14182c", "#7a6a7a") + stars(8520, 10, 400) + hills(1500, "#2a2a3a", 8521, 240)
                      + f'<g {OUT}><rect x="-20" y="1000" width="560" height="900" fill="#4a4a54"/><rect x="40" y="840" width="130" height="200" fill="#3a3a44"/><rect x="380" y="840" width="130" height="200" fill="#3a3a44"/>'
                      + ''.join(f'<rect x="{x}" y="1260" width="14" height="640" fill="#1c1c24"/>' for x in range(120, 420, 56)) + '</g>' + ground(1900, "#4a3a2c", 8522),
                      mid=fog(1900, 500, "#aab4c8", .5), fg='', glow=glow(900, 1900, 700, "#aab4c8", .2), actor=dict(box=(0, 1500, 1350, 2400), fn=_gate))
