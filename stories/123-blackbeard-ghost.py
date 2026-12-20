"""Scenes for 123-blackbeard-ghost (Blackbeard's ghost, Ocracoke Island, North Carolina, 1718). Animated: Blackbeard (new rig: laughing, fighting, swimming headless, searching with a ghost light, beckoning), Lieutenant Maynard and a fisherman (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
NAVY = dict(coat="#27406e", pants="#e4e0d0", hat=True)
FISH = dict(coat="#8a6a2a", pants="#3a3a46", hat=True)


def sun(x, y, r=150, col="#ffd9a0"):
    return glow(x, y, r * 4, "#ffb070", .45) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" {OUT}/>'


def deck(y=2060, col="#6a4a2e"):
    o = f'<rect x="-20" y="{y}" width="1400" height="{2400 - y + 20}" fill="{col}" {OUT}/>'
    for k in range(-2, 12):
        o += f'<path d="M{k * 150 + 300},{y} L{k * 260 + 675 - 340},2400" stroke="#2c1c10" stroke-width="6" opacity=".6"/>'
    return o


def rigging(x0, x1, ytop, ybot, n=7):
    o = ""
    for k in range(n):
        xa = x0 + (x1 - x0) * k / (n - 1)
        o += f'<path d="M{xa},{ytop} L{(x0 + x1) / 2 + (xa - (x0 + x1) / 2) * 1.8},{ybot}" stroke="#2a2016" stroke-width="8" opacity=".8"/>'
    return o


def cannonflash(x, y, t, ph=0.0, r=90):
    k = max(0.0, sn(t * 9 + ph)) ** 6
    return glow(x, y, r * (1.2 + 1.5 * k), "#ffcf70", .15 + .8 * k) + f'<circle cx="{x}" cy="{y}" r="{r * .35 * k:.0f}" fill="#fff4c0" stroke="none"/>' if k > .05 else ""


def night_sea(top="#080c1c", bot="#26365a", hy=1600, seed=6, col="#1b2c4a"):
    return sky(top, bot) + stars(seed, 80, 1200) + f'<rect x="0" y="{hy}" width="1350" height="{2400 - hy}" fill="{col}"/>' + waves(hy, col, seed, 12, 30)


# 1. pirate: Blackbeard laughs on his deck at night, fuses smoking in his beard
def _pirate(ts, t):
    return blackbeard(680, 2340, 2.1, t, "stand", look=(0, 0))


SCENES["pirate"] = dict(bg=sky("#10142c", "#3a4a72") + stars(31, 70, 1100) + moon(1060, 480, 120) + rigging(100, 1250, 100, 1700, 8) + deck(2060),
                        mid='<path d="M-20,1750 H1370" stroke="#0d0f15" stroke-width="12"/>', fg=f'<rect x="-20" y="2250" width="1400" height="170" fill="#3a2614" {OUT}/>',
                        glow=glow(680, 1500, 520, "#ff9a3a", .1), actor=dict(box=(100, 1000, 1250, 2400), fn=_pirate), focus=[.5, .5], fog=False)


# 2. battle: the last fight against Lieutenant Maynard's men
def _battle(ts, t):
    o = blackbeard(430, 2290, 1.9, t, "fight", look=(1, 0))
    o += human(980, 2300, 1.5, t, "stand", flip=True, look=(-1, 0), hold="sword", expr="grin", **NAVY)
    return o


SCENES["battle"] = dict(bg=sky("#2a2a40", "#8a6a5a") + clouds(12, "#1c1c2c", 6, 900, .85) + f'<rect x="0" y="1500" width="1350" height="900" fill="#27364e"/>' + waves(1500, "#27364e", 9, 8, 30),
                        mid="", fg=deck(2150, "#5a3e28"), glow="", focus=[.5, .6], fog=False,
                        actor=dict(box=(0, 1100, 1350, 2400), fn=lambda ts, t: galleon(1050, 1750, .55, t, flip=True) + cannonflash(780, 1600, t) + cannonflash(1150, 1550, t, 2.0) + _battle(ts, t)))


# 3. bowsprit: Maynard points at the trophy hanging from the bow
def _bow(ts, t):
    o = human(330, 2250, 1.7, t, "point", **NAVY)
    sw = sn(t * 1.6) * 5
    o += f'<g transform="translate(1180,1640) rotate({sw:.1f})" {OUT}><path d="M0,0 V120" stroke-width="10"/><path d="M-60,120 Q-70,260 0,290 Q70,260 60,120Z" fill="#3a2e22"/><path d="M-40,130 H40" stroke-width="12"/></g>'
    return o


SCENES["bowsprit"] = dict(bg=sky("#3a3a62", "#e8a87a") + sun(1000, 1500, 150, "#ffe0b0") + f'<rect x="0" y="1850" width="1350" height="550" fill="#44506e"/>' + waves(1850, "#44506e", 3, 6, 26),
                          mid=f'<path d="M-20,2300 L1100,2120 L1390,1640" stroke="#2a1c10" stroke-width="36" fill="none"/>' + '<path d="M-20,2300 L1100,2120 L1390,1640" stroke="#0d0f15" stroke-width="44" fill="none" opacity=".4"/>',
                          fg=deck(2300, "#6a4a2e") + f'<path d="M-20,2300 H900 L860,2220 H-20Z" fill="#4a3322" {OUT}/>', glow=glow(1000, 1500, 600, "#ffcf90", .25),
                          actor=dict(box=(0, 1500, 1350, 2400), fn=_bow), focus=[.55, .65], fog=False)


# 4. swim: moonlit water, the headless body swims circles round a ship
def _swim(ts, t):
    u = (ts * .13) % 1.0
    x = -250 + 1900 * u
    return blackbeard(x, 1960 + sn(t * 2) * 6, 1.3, t, "swim", head=False, ghost=True, orb=True, alpha=.88)


SCENES["swim"] = dict(bg=night_sea("#05081a", "#1c2c52", 1500, 7, "#14223c") + moon(300, 560, 150, "#e8f0f8"), mid="", fg=waves(2040, "#10203a", 11, 8, 34),
                      glow=glow(300, 560, 800, "#bcd4f0", .2), focus=[.5, .75],
                      actor=dict(box=(-400, 1500, 1750, 2200), fn=lambda ts, t: galleon(950, 1640, .8, t, ghost=True) + _swim(ts, t)))


# 5. light: a pale light drifts along the shallows (the headless ghost wades, searching)
def _light(ts, t):
    u = (ts * .09) % 1.0
    gx = 1250 - 600 * u
    o = blackbeard(gx, 2110, 1.5, t, "search", head=False, ghost=True, orb=True, flip=True, alpha=.88)
    o += human(340, 2330, 1.3, t, "stand", look=(1, 0), hold="lantern", **FISH)
    return o


SCENES["light"] = dict(bg=night_sea("#070a1a", "#2a3a60", 1700, 5, "#16263e") + moon(950, 480, 110),
                       mid=f'<path d="M-20,2260 Q600,2160 1400,2210 V2400 H-20Z" fill="#8a7a5a" {OUT}/>', fg=grass(2370, "#1f3326", 4, 18), glow="",
                       actor=dict(box=(-200, 1500, 1400, 2400), fn=_light), focus=[.5, .75])


# 6. beach: he beckons from the surf while the viewer stands frozen on the sand
def _beach(ts, t):
    return blackbeard(980, 1980, 1.2, t, "call", head=False, ghost=True, orb=True, flip=True, alpha=.8) + human(330, 2310, 1.7, t, "scared", look=(1, 0), **FISH)


SCENES["beach"] = dict(bg=night_sea("#04061a", "#243458", 1650, 14, "#121e38") + moon(300, 520, 190, "#f0eedd"),
                       mid=f'<path d="M-20,2150 Q600,2080 1400,2150 V2400 H-20Z" fill="#9a8a6a" {OUT}/>', fg=f'<path d="M-20,2380 Q400,2300 1400,2360 V2400 H-20Z" fill="#7a6a4a" {OUT}/>' + grass(2390, "#1f3326", 4, 14),
                       glow="", actor=dict(box=(0, 1300, 1350, 2400), fn=_beach), focus=[.5, .6])
