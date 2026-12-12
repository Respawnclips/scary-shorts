"""Scenes for 098-mad-trapper (The Mad Trapper of Rat River, Canada, Dec 1931 - Feb 1932).
Animated: the trapper (human rig: stand with lantern / run / walk backwards / back view), the Mountie (walk, knock, scared), a bush plane (plane rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
TRAP = dict(coat="#5a3a28", pants="#2a2a30", hair="#2a1c12", hat=True, beard="#3a2a1e")
MOUNTIE = dict(coat="#b02a2a", pants="#2a3050", hat=True, hair="#2a1c12")


def prints(x0, x1, y, n=9, col="#8fa0b8"):
    return "".join(f'<ellipse cx="{x0 + (x1 - x0) * i / (n - 1):.0f}" cy="{y + (i % 2) * 26}" rx="22" ry="9" fill="{col}"/>' for i in range(n))


def mountains(y, seed=1):
    return (volcano(300, y, 900, 700, "#3a4660", "#dce4ee") + volcano(1000, y, 1000, 900, "#2e3a54", "#e8eef6"))


# 0-1 cabin: a lone trapper stands by his cabin on the Rat River, lantern swinging, window glowing
def _cabin(ts, t):
    return human(1000, 2260, 1.4, t, "stand" if ts < 2.5 else "walk", look=(-1, 0), hold="lantern", **TRAP) if ts < 2.5 else human(1000 - 90 * cl((ts - 2.5) / 1.2), 2260, 1.4, t, "walk", flip=True, look=(-1, 0), hold="lantern", **TRAP)


SCENES["cabin"] = dict(bg=sky("#040816", "#1c2c48") + stars(9801, 70, 900) + moon(1050, 360, 90) + pineline(1620, "#0c1614", 9802, 300, 560),
                       mid=snow(1700, "#cfd9e6") + cabin(450, 2000, 1.5, lit="#f6c860"),
                       fg=snow(2330, "#e4ecf6"), glow=glow(313, 1790, 320, "#f6c860", .45) + glow(1000, 1950, 240, "#f6c860", .25),
                       actor=dict(box=(700, 1500, 1350, 2400), fn=_cabin), focus=[.7, .75], fog=False)

# 2 door: a Mountie walks up and knocks; a flash and bang from the window, he leaps back
KNOCK, BANG = 1.6, 3.2


def _door(ts, t):
    if ts < KNOCK:
        return human(250 + 650 * cl(ts / KNOCK), 2300, 1.4, t, "walk", **MOUNTIE)
    if ts < BANG:
        return human(900, 2300, 1.4, t, "reach", **MOUNTIE)
    k = cl((ts - BANG) / .5)
    return human(900 - 220 * k, 2300, 1.4, t, "scared", flip=True, expr="shocked", **MOUNTIE) + (glow(740, 1710, 380, "#fff6c0", .9 * (1 - cl((ts - BANG) / .4))) if ts - BANG < .4 else "")


SCENES["door"] = dict(bg=sky("#040816", "#1c2c48") + stars(9803, 40, 700) + pineline(1500, "#0c1614", 9804, 300, 520),
                      mid=snow(1650, "#cfd9e6") + cabin(1000, 2060, 2.1, lit="#f6c860"),
                      fg=snow(2380, "#e4ecf6"), glow=glow(740, 1700, 300, "#f6c860", .4),
                      actor=dict(box=(0, 1500, 1350, 2400), fn=_door), focus=[.6, .72], fog=False)


# 3 blizzard: he runs through the storm at night
def _blizz(ts, t):
    return human(150 + 1000 * cl(ts / 4.5), 2250, 1.5, t, "run", look=(1, 0), **TRAP) + snow_particles(t, 90, 7, 500, -380)


SCENES["blizzard"] = dict(bg=sky("#050a18", "#26364f") + clouds(9805, "#10182a", 6, 800, .8) + pineline(1560, "#0a1210", 9806, 380, 700),
                          mid=snow(1700, "#c4d0e0") + "".join(pine(x, 1760, h, "#101c18", x) for x, h in ((90, 600), (1250, 700))),
                          fg=snow(2340, "#dfe8f4"), glow=glow(700, 1800, 500, "#bcd2f0", .2),
                          actor=dict(box=(0, 1500, 1350, 2400), fn=_blizz), focus=[.5, .75])


# 4 rocks: he walks backwards over bare rock so the tracks stop; the prints end at the stone
def _rocks(ts, t):
    return human(480 + 300 * cl(ts / 4), 2200, 1.45, t, "walk", flip=True, look=(-1, 0), **TRAP)


SCENES["rocks"] = dict(bg=sky("#08101e", "#33465f") + stars(9807, 30, 700) + mountains(1500),
                       mid=snow(1560, "#d3deec") + prints(40, 480, 1930, 10) + '<path d="M470,2100 Q700,2020 1000,2090 Q1250,2060 1400,2140 V2360 H470Z" fill="#6a6e7a" stroke="#0d0f15" stroke-width="6"/>'
                       '<path d="M560,2200 q120,-40 240,0 M900,2160 q100,-30 220,10" stroke="#4a4e5a" stroke-width="7" fill="none"/>',
                       fg="", glow=glow(700, 1500, 500, "#bcd2f0", .2),
                       actor=dict(box=(250, 1400, 1250, 2350), fn=_rocks), focus=[.55, .75], fog=False)


# 5-6 plane: a pilot's little plane searches above the mountains while the tiny trapper trudges along a ridge
def _plane(ts, t):
    o = plane(-250 + 1750 * cl(ts / 6.5), 760 + 120 * sn(ts * .7), .95, t)
    o += human(250 + 650 * cl(ts / 7), 2000, .6, t, "walk", look=(0, -1), **TRAP)
    return o


SCENES["plane"] = dict(bg=sky("#0a1226", "#556a8a") + stars(9808, 30, 500) + moon(260, 320, 70) + mountains(1750),
                       mid=snow(1860, "#dbe5f0"), fg=snow(2300, "#e8f0f8"),
                       glow=glow(700, 1200, 600, "#cfdcf0", .15),
                       actor=dict(box=(0, 400, 1350, 2150), fn=_plane), focus=[.5, .55], fog=False)


# 7 river: dawn on the frozen Eagle River; Mounties line the far bank, the trapper stands on the ice
def _river(ts, t):
    return human(1050 - 330 * cl(ts / 3), 2250, 1.3, t, "walk" if ts < 3 else "stand", flip=True, look=(-1, 0), expr="calm" if ts < 3 else "scared", **TRAP)


SCENES["river"] = dict(bg=sky("#2a2a50", "#e0a070") + glow(300, 1400, 600, "#ffd49a", .5) + pineline(1450, "#12201e", 9809, 340, 600),
                       mid=snow(1500, "#e4ecf6") + '<path d="M-20,1900 Q500,1800 900,1860 T1400,1800 V2400 H-20Z" fill="#b9d2e8" stroke="#0d0f15" stroke-width="6"/>'
                       + person(180, 1620, .5, **{k: v for k, v in MOUNTIE.items() if k in ("coat", "pants", "hat")}) + person(320, 1650, .5, coat="#b02a2a", pants="#2a3050", hat=True, arm="hold")
                       + person(470, 1620, .5, coat="#b02a2a", pants="#2a3050", hat=True),
                       fg="", glow=glow(300, 1400, 400, "#ffd49a", .35),
                       actor=dict(box=(300, 1650, 1350, 2400), fn=_river), focus=[.55, .72], fog=False)


# 8-9 who: seen from behind, the trapper faces the northern lights and a question mark glows in the sky
def _who(ts, t):
    q = f'<text x="675" y="760" font-size="460" font-family="DejaVu Sans" font-weight="bold" fill="#dff4ff" stroke="#0d0f15" stroke-width="10" text-anchor="middle" opacity="{.55 + .3 * sn(t * 1.6):.2f}">?</text>'
    return q + human(675, 2300, 1.9, t, "back", back=True, **TRAP)


def aurora():
    return ('<path d="M-20,700 Q300,420 600,640 T1400,480 L1400,900 Q1000,1100 600,900 T-20,1000Z" fill="#46d6a0" opacity=".28"/>'
            '<path d="M-20,900 Q400,640 700,820 T1400,700 L1400,1050 Q900,1200 500,1060 T-20,1150Z" fill="#6a8aff" opacity=".22"/>')


SCENES["who"] = dict(bg=sky("#030610", "#14223c") + stars(9810, 80, 1000) + aurora() + pineline(1750, "#0a1210", 9811, 300, 520),
                     mid=snow(1900, "#c4d0e0"), fg=snow(2400, "#dfe8f4"),
                     glow=glow(675, 700, 600, "#9fe8ff", .25),
                     actor=dict(box=(150, 350, 1200, 2400), fn=_who), focus=[.5, .4], fog=False)
