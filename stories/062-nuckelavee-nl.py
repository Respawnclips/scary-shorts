"""Scenes for 062-nuckelavee-nl (Orkney, Scotland). Animated: the Nuckelavee (new rig: horse with long-armed rider), fishermen / villagers (human rig), sea spirit (banshee rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
FISHER = dict(coat="#2a4a6a", pants="#2a2a34", hair="#7a4a2a", skin="#e2c29a", hat=True)
VILLAGER = dict(coat="#6a5a3a", pants="#3a3430", hair="#2a2018", skin="#d8b08a")
CROFTER = dict(coat="#5a3a4a", pants="#2a2a34", hair="#8a8a90", skin="#d8b08a", longhair=True)


def nightsky(seed, a="#0a1020", b="#2a3650"):
    return sky(a, b) + stars(seed, 50, 900)


def sea_cliff(x, y, w=700, h=500, col="#3a3a40"):
    return (f'<path d="M{x},{y} L{x + 40},{y - h} Q{x + w * .5},{y - h - 60} {x + w},{y - h + 20} L{x + w + 60},{y}Z" fill="{col}" {OUT}/>'
            f'<path d="M{x + 120},{y - h * .6} l60,40 M{x + 300},{y - h * .3} l-50,50 M{x + 480},{y - h * .7} l40,30" stroke="#22222a" stroke-width="6" fill="none"/>')


def croft(x, y, s=1.0, lit="#f3c555"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-230" y="-200" width="460" height="200" fill="#7a7466"/>'
            f'<path d="M-260,-190 L-200,-290 H200 L260,-190Z" fill="#4a4a3a"/><rect x="-170" y="-150" width="80" height="70" fill="{lit}"/>'
            f'<path d="M-130,-150 V-80 M-170,-115 H-90" stroke-width="4"/><rect x="40" y="-170" width="90" height="170" fill="#3a2a22"/></g>')


def boat(x, y, s=1.0, t=0.0):
    r = sn(t * 1.4 + x) * 3
    return (f'<g transform="translate({x},{y + sn(t * 1.1 + x) * 5:.1f}) rotate({r:.1f}) scale({s})" {OUT}><path d="M-190,-60 L190,-60 Q150,30 90,40 H-90 Q-150,30 -190,-60Z" fill="#6a4a2c"/>'
            f'<path d="M0,-60 V-340" stroke-width="10"/><path d="M6,-330 L150,-90 H6Z" fill="#d6cfb8"/></g>')


def stalks(y, wither=0.0, seed=3, n=18):
    r = random.Random(seed); s = ''
    for k in range(n):
        x = 30 + k * 76 + r.randint(-14, 14); h = r.randint(180, 280)
        c = "#8a7a3a" if wither > .5 else "#4a7a3a"
        bend = wither * r.randint(30, 80) * (1 if k % 2 else -1)
        s += f'<path d="M{x},{y} Q{x + bend * .3},{y - h * .6} {x + bend},{y - h * (1 - wither * .4)}" stroke="#0d0f15" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M{x},{y} Q{x + bend * .3},{y - h * .6} {x + bend},{y - h * (1 - wither * .4)}" stroke="{c}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    return s


# 1. the monster wades ashore through the surf at night
SCENES["shore"] = dict(
    bg=nightsky(6201) + moon(1020, 520, 100) + waves(1500, "#14283f", 6202, 5, 26),
    mid=sea_cliff(-60, 2000, 560, 560) + ground(2150, "#2a2e2a", 6203),
    fg=fog(1850, 350, "#8aa0b8", .35),
    glow='',
    actor=dict(box=(300, 1250, 1350, 2300), fn=lambda ts, t: nuckelavee(1150 - ts * 55, 2050 + min(ts, 6) * 5, .72, t, "walk", True, (-1, 0), steam=.8)),
)

# 2. fishermen at the harbour look out in fear
SCENES["harbour"] = dict(
    bg=nightsky(6211, "#0c1424", "#34445e") + moon(260, 560, 90) + waves(1650, "#17304a", 6212, 5, 24),
    mid=boat(300, 1950, 1.0, 0) + ground(2050, "#3a3630", 6213) + f'<g {OUT}><rect x="-20" y="2040" width="1400" height="60" fill="#4a3a2a"/></g>',
    fg=fog(1850, 300, "#8aa0b8", .3),
    glow=glow(900, 1900, 500, "#ffb860", .15),
    actor=dict(box=(0, 1500, 1350, 2400), fn=lambda ts, t: (
        human(560, 2320, 1.25, t, "point", expr="scared", look=(-1, 0), flip=True, **FISHER)
        + human(900, 2330, 1.2, t, "scared", expr="shocked", look=(-1, 0), flip=True, **VILLAGER))),
)

# 3. big close-up: horse with a rider growing from its back, one glowing eye
SCENES["monster"] = dict(
    bg=nightsky(6221, "#06091a", "#242c48") + clouds(6222, "#0a0e1e", 6, 800, .85) + waves(1900, "#101e34", 6223, 4, 22),
    mid=ground(2150, "#22262a", 6224),
    fg=fog(1950, 300, "#8090a8", .3),
    glow=glow(560, 1100, 600, "#ff6a30", .16),
    actor=dict(box=(0, 600, 1350, 2400), fn=lambda ts, t: nuckelavee(560, 2300, 1.15, t, "stand", False, (1, 0), steam=1.0)),
)

# 4. fields: crops wither as the monster passes, cattle (cows) cower
def cow(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-110" y="-150" width="220" height="100" rx="30" fill="#8a7a6a"/>'
            f'<rect x="-100" y="-60" width="26" height="60" fill="#8a7a6a"/><rect x="70" y="-60" width="26" height="60" fill="#8a7a6a"/>'
            f'<rect x="100" y="-170" width="60" height="70" rx="16" fill="#8a7a6a"/><circle cx="144" cy="-148" r="5" fill="#0d0f15"/></g>')


SCENES["fields"] = dict(
    bg=nightsky(6231, "#0e1630", "#4a5a6a") + hill_night(1750, "#1a2a24", 6232, 200),
    mid=ground(1900, "#3a3a24", 6233) + cow(200, 2080, .9) + cow(1150, 2130, .8),
    fg='',
    glow='',
    actor=dict(box=(0, 1100, 1350, 2400), fn=lambda ts, t: (
        f'<g>{stalks(2300, min(1, ts / 3.0), 6234)}</g>'
        + nuckelavee(1250 - ts * 90, 2200, .85, t, "walk", True, (-1, 0), steam=1.0))),
)

# 5. village: the crofter bolts the door as fog rolls in
SCENES["village"] = dict(
    bg=nightsky(6241, "#0a1020", "#344058"),
    mid=hill_night(1800, "#1a2a2a", 6242, 200) + croft(900, 2080, 1.4) + ground(2100, "#2a2e24", 6243),
    fg=fog(1800, 450, "#aab8c8", .5),
    glow=glow(780, 1850, 400, "#ffb860", .25),
    actor=dict(box=(0, 1100, 1350, 2400), fn=lambda ts, t: human(min(560, 100 + ts * 160), 2330, 1.25, t, "run" if ts < 3.2 else "scared", expr="scared", look=(1, 0), **CROFTER)),
)

# 6. a stream: the villager hops across, the monster stops at the bank
SCENES["stream"] = dict(
    bg=nightsky(6251, "#0a1020", "#2a3650") + moon(300, 500, 90) + treeline(1750, "#1a2434", 6252, 220, 420),
    mid=ground(1900, "#2a3a2a", 6253) + '<path d="M470,1900 Q640,2100 580,2400 L820,2400 Q780,2100 880,1900Z" fill="#3a6a8a" stroke="#0d0f15" stroke-width="6"/>'
        + '<path d="M600,2050 q40,-14 80,0 M580,2220 q50,-14 100,0 M640,1960 q30,-10 60,0" stroke="#bfe4f0" stroke-width="5" fill="none" opacity=".8"/>',
    fg=fog(1900, 300, "#8aa0b8", .25),
    glow='',
    actor=dict(box=(0, 1200, 1350, 2400), fn=lambda ts, t: (
        human(1010 - min(ts, 3) * 20, 2330, 1.15, t, "stand" if ts > 1 else "run", expr="scared", look=(-1, 0), flip=True, **VILLAGER)
        + nuckelavee(420, 2250, .85, t, "rear" if ts > 1.5 else "gallop", False, (1, 0), steam=.8))),
)

# 7. end: sunny memory of the spirit fades, autumn storm, the monster on the cliff
SCENES["end"] = dict(
    bg=sky("#10162a", "#4a5870") + clouds(6261, "#0a0e1e", 8, 900, .9) + waves(1800, "#12243a", 6262, 5, 36),
    mid=sea_cliff(250, 2100, 800, 700, "#34343c") + ground(2100, "#222622", 6263),
    fg=fog(1950, 300, "#8aa0b8", .3),
    glow=glow(200, 800, 600, "#8affe0", .14),
    actor=dict(box=(0, 400, 1350, 2400), fn=lambda ts, t: (
        banshee(190, 1150, .6, t, "float", False, (1, 0), alpha=max(0.0, .75 - ts * .12), gown="#8ad8c8", hair="#b0f0e0")
        + nuckelavee(700, 1450, 1.0, t, "stand", True, (-1, 0), steam=1.0)
        + human(1060, 1450, .7, t, "scared", expr="shocked", look=(-1, 0), flip=True, **FISHER) if False else
        banshee(190, 1150, .6, t, "float", False, (1, 0), alpha=max(0.0, .75 - ts * .12), gown="#8ad8c8", hair="#b0f0e0")
        + nuckelavee(780, 1500, 1.05, t, "stand", True, (-1, 0), steam=1.0))),
)
