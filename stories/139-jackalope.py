"""Scenes for 139-jackalope (Wyoming cowboy folklore). Animated: the jackalope (new rig: sits, hops in a storm, sings along), cowboys, brothers and a rancher (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
NIGHT = lambda: sky("#0a0c26", "#3a3258") + stars(11, 80, 900)
CW = dict(cowboy="#5a3a24")


def plains(y=1750, col="#4a4a30"):
    return mesa(900, y, 700, 380, "#5a3a34", "#7a4a3c") + ground(y, col)


def sage(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" {OUT}><ellipse cx="0" cy="-30" rx="70" ry="36" fill="#6a7a5e"/><ellipse cx="-34" cy="-18" rx="40" ry="24" fill="#58684c"/><ellipse cx="38" cy="-16" rx="38" ry="22" fill="#58684c"/></g>'


# 1. plains: jackalope watches
def _plains(ts, t):
    return jackalope(380, 2150, 2.4, t, "sit", look=(1, -.2))


SCENES["plains"] = dict(bg=NIGHT() + moon(1000, 460, 120, "#f0ecd8") + plains(1500), mid=ground(1550, "#3a3c28") + sage(1100, 1900, 1.8) + sage(200, 1700, 1.2), fg=sage(1250, 2400, 2.4),
                        glow=glow(1000, 460, 520, "#f0ecd8", .12), actor=dict(box=(0, 1100, 1350, 2400), fn=_plains))


# 2. lightning storm: it hops
def _storm(ts, t):
    return jackalope(150 + ts * 150, 2200, 2.4, t, "hop")


SCENES["storm"] = dict(bg=sky("#0a0c1c", "#2a2a44") + clouds(5, "#0a0c18", 9, 1100, .95) + bolt(900, 0, 1.6), mid=plains(1600, "#2c2e22"), fg="", glow=glow(900, 800, 700, "#cfd8ff", .22),
                       actor=dict(box=(0, 900, 1350, 2400), fn=_storm))


# 3. two brothers mount antlers on a rabbit
def _brothers(ts, t):
    o = human(260, 2330, 1.6, t, "reach" if int(ts * 1.2) % 2 == 0 else "stand", coat="#7a4a3a", pants="#3a4a6a", look=(1, .3), expr="grin", **CW)
    o += human(1110, 2330, 1.6, t, "point", coat="#3a5a7a", pants="#4a3a2a", flip=True, look=(-1, .3), expr="grin", **CW)
    return o


SCENES["brothers"] = dict(bg='<rect width="1350" height="2400" fill="#4a3624"/>' + "".join(f'<rect x="{x}" y="0" width="150" height="2300" fill="#5a4230" stroke="#0d0f15" stroke-width="5"/>' for x in range(0, 1350, 150)) + window(560, 300, 260, 300, "#3a4a7a"),
                         mid=f'<rect x="-20" y="2300" width="1400" height="120" fill="#2a1e18" {OUT}/><rect x="400" y="1980" width="550" height="60" fill="#8a6a44" {OUT}/><rect x="440" y="2040" width="40" height="270" fill="#6a4a30" {OUT}/><rect x="870" y="2040" width="40" height="270" fill="#6a4a30" {OUT}/>'
                         + jackalope(640, 1980, .75, 0.0, "stare", alpha=1.0), fg="", glow=glow(675, 1500, 700, "#f3a845", .3), actor=dict(box=(0, 1300, 1350, 2400), fn=_brothers))


# 4. an old rancher swears it was real
def _rancher(ts, t):
    o = human(430, 2300, 1.7, t, "point", coat="#6a4a3a", pants="#3a4a6a", beard="#d8d4cc", hair="#d8d4cc", look=(1, 0), expr="calm", **CW)
    o += jackalope(1050, 1800, .9, t, "stare", look=(-1, 0), flip=True)
    return o


SCENES["rancher"] = dict(bg=sky("#2a2a4a", "#d89a6a") + stars(3, 20, 500) + plains(1650, "#5a5232"), mid=fence(1850) + ground(1900, "#4a4430") + sage(1100, 1840, 1.2), fg="",
                         glow=glow(675, 1500, 700, "#ffb070", .2), actor=dict(box=(0, 1300, 1350, 2400), fn=_rancher))


# 5. cowboy sings by the campfire
def _camp(ts, t):
    o = human(560, 2330, 1.7, t, "sing", coat="#3a5a7a", pants="#4a3a2a", look=(1, -.2), **CW)
    o += campfire(930, 2330, 1.7, t) + notes(700, 1650, t, n=5, col="#f3d98a", spread=300, rise=600, s=1.2)
    return o


SCENES["camp"] = dict(bg=NIGHT() + moon(250, 480, 110, "#f0ecd8") + plains(1700, "#2c2e22"), mid=ground(1750, "#2c2a22") + sage(1150, 1990, 1.4), fg="", glow=glow(930, 2150, 700, "#ff9a3a", .35),
                      actor=dict(box=(100, 1400, 1350, 2400), fn=_camp))


# 6. a second voice answers from the dark
def _echo(ts, t):
    o = human(330, 2330, 1.6, t, "sing" if ts < 1.6 else "scared", coat="#3a5a7a", pants="#4a3a2a", look=(1, 0), expr="calm" if ts < 1.6 else "scared", **CW)
    o += campfire(660, 2330, 1.3, t)
    o += jackalope(1020, 2180, 2.2, t, "sing", flip=True, look=(-1, 0)) + notes(1030, 1650, t, n=5, col="#9ff0e0", spread=300, rise=600, s=1.2)
    return o


SCENES["echo"] = dict(bg=NIGHT() + plains(1700, "#2c2e22"), mid=ground(1750, "#2c2a22") + f'<path d="M820,2420 Q850,2150 1000,2160 Q1250,2150 1400,2420Z" fill="#4a4a50" {OUT}/>', fg="", glow=glow(660, 2150, 600, "#ff9a3a", .3),
                      actor=dict(box=(0, 1300, 1350, 2400), fn=_echo))


# 7. he falls silent, the singing goes on
def _end(ts, t):
    o = human(360, 2330, 1.9, t, "scared", coat="#3a5a7a", pants="#4a3a2a", look=(1, 0), expr="scared", **CW)
    o += jackalope(1000, 2000, 2.3, t, "sing", flip=True, look=(-1, 0)) + notes(1000, 1500, t, n=6, col="#9ff0e0", spread=380, rise=700, s=1.4)
    return o


SCENES["end"] = dict(bg=NIGHT() + moon(950, 420, 150, "#f0ecd8") + plains(1800, "#222418"), mid=ground(1850, "#222418") + sage(120, 2050, 1.3), fg=sage(1250, 2400, 2.6), glow=glow(1000, 1900, 600, "#ffd23a", .12),
                     actor=dict(box=(0, 1200, 1350, 2400), fn=_end))
