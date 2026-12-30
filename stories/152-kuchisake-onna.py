"""Scenes for 152-kuchisake-onna. Animated: Kuchisake-onna (new rig: walks, beckons, lowers her mask) and a boy/man and parents (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin


def jhouse(x, y, w, h, wall, roof, lit=True):
    s = f'<g {OUT}><rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{wall}"/>'
    s += f'<path d="M{x - 30},{y - h} Q{x + w / 2},{y - h - 90} {x + w + 30},{y - h} L{x + w + 10},{y - h + 30} L{x - 10},{y - h + 30}Z" fill="{roof}"/>'
    s += f'<rect x="{x + 40}" y="{y - h + 80}" width="{w - 80}" height="90" fill="{"#f3c555" if lit else "#1c2030"}"/><path d="M{x + w / 2},{y - h + 80} v90" stroke="#0d0f15" stroke-width="5"/>'
    return s + '</g>'


def pole(x, y, h=900):
    return (f'<g {OUT}><rect x="{x - 14}" y="{y - h}" width="28" height="{h}" fill="#3a3430"/><rect x="{x - 130}" y="{y - h + 40}" width="260" height="16" fill="#3a3430"/>'
            f'<path d="M{x - 400},{y - h + 140} Q{x - 200},{y - h + 190} {x},{y - h + 48} Q{x + 200},{y - h + 190} {x + 400},{y - h + 140}" fill="none" stroke-width="4"/></g>')


DUSK = lambda sd=5: sky("#2a1838", "#d0724e") + stars(sd, 20, 500)
TOWN = lambda: jhouse(-30, 1650, 420, 330, "#6b5a58", "#2c2a3a") + jhouse(460, 1650, 380, 280, "#59606e", "#2a2230", lit=False) + jhouse(930, 1650, 430, 340, "#6e5f50", "#2c2a3a")

# 1. children huddle at the school gate, afraid to walk home alone
SCENES["school"] = dict(
    bg=DUSK(3) + TOWN() + fence(1700, "#3a3a44", 150),
    mid=ground(1750, "#2c2b30", 4) + person(300, 2150, 1.4, coat="#2f6aa3", scared=True) + person(480, 2160, 1.25, coat="#a34a2f", scared=True, hat=False)
        + person(650, 2150, 1.3, coat="#3d8a5a", scared=True) + person(900, 2160, 1.7, coat="#3a3f4a", arm="hold"),
    fg=grass(2350, "#222a28", 6, 10), glow=glow(1000, 1000, 700, "#ff9a55", .3))


# 2. she walks the quiet dusk street in her white mask
def _walk(ts, t):
    return kuchisake(300 + ts * 70, 2250, 1.35, t, "walk", look=(1, 0))


SCENES["street"] = dict(
    bg=DUSK(8) + TOWN() + pole(1100, 1700, 1100),
    mid=ground(1700, "#26262c", 5) + road(1710, "#3a3840", 675, 80, 760),
    fg=fog(1800, 320, "#8aa0c0", .25), glow=glow(300, 1500, 600, "#ffcf80", .16), actor=dict(box=(0, 1400, 1350, 2400), fn=_walk))


# 3. she steps out from behind a pole and speaks to a lone man (both animated)
def _ask(ts, t):
    o = kuchisake(980, 2200, 1.45, t, "beckon" if ts > 1.2 else "stand", flip=True, look=(-1, 0))
    o += human(160 + min(ts, 2.4) * 120, 2300, 1.45, t, "walk" if ts < 2.4 else "scared", coat="#4a5a7a", pants="#22252d", expr="calm" if ts < 2.4 else "scared", look=(1, 0))
    return o


SCENES["ask"] = dict(
    bg=sky("#0a0e24", "#2c2a50") + stars(12, 50, 800) + TOWN(),
    mid=ground(1750, "#201f26", 7) + road(1750, "#34323a", 675, 90, 800),
    fg=pole(1280, 2400, 1700) + fog(1900, 300, "#8aa0c0", .25), glow=glow(1000, 1700, 500, "#ffe9a8", .16),
    actor=dict(box=(0, 1300, 1350, 2400), fn=_ask))


# 4. extreme close-up: the mask comes down
def _mask(ts, t):
    k = min(1.0, max(0.0, (ts - .5) / 1.6))
    return kuchisake(675, 2360, 3.6, t, "stand", reveal=k, scissors=False, look=(0, 0), tilt=sn(t * .8) * 3)


SCENES["mask"] = dict(
    bg=sky("#0a0612", "#2a1a30") + stars(5, 20, 700), mid="", fg='<rect width="1350" height="2400" fill="#000" opacity=".1"/>',
    glow=glow(675, 1250, 800, "#ff3a4a", .18), actor=dict(box=(100, 400, 1250, 2400), fn=_mask))


# 5. parents walk the children home in a group
def _group(ts, t):
    o = human(160 + ts * 80, 2330, 1.55, t, "walk", coat="#5a3a4a", expr="calm", look=(1, 0))
    o += human(420 + ts * 80, 2340, 1.0, t + 1, "walk", coat="#2f6aa3", expr="scared", look=(1, 0))
    o += human(620 + ts * 80, 2340, 0.95, t + 2, "walk", coat="#3d8a5a", expr="scared", look=(1, 0))
    o += human(820 + ts * 80, 2330, 1.55, t + .5, "walk", coat="#3a4a3a", expr="calm", look=(1, 0))
    return o


SCENES["group"] = dict(
    bg=sky("#10122c", "#4a3a60") + stars(14, 40, 700) + TOWN() + gaslamp(300, 1700, 1.4),
    mid=ground(1750, "#26262c", 8) + road(1760, "#3a3840", 675, 80, 760), fg=fog(1850, 300, "#8aa0c0", .22),
    glow=glow(300, 1380, 500, "#ffd88a", .28), actor=dict(box=(0, 1500, 1350, 2400), fn=_group))


# 6. a boy hands her hard candy; she tilts her head and looks at it
def _candy(ts, t):
    o = kuchisake(900, 2200, 1.5, t, "stand", flip=True, look=(-1, 0), tilt=-8 * min(1, ts / 1.5) + sn(t * 2) * 2, scissors=False)
    o += human(330, 2300, 1.2, t, "reach", coat="#2f6aa3", expr="calm", look=(1, 0))
    o += (f'<g transform="translate(560,{1930 + sn(t * 2) * 6:.0f})" {OUT}><circle r="22" fill="#d89a2a"/><path d="M-22,0 l-20,-12 v24Z M22,0 l20,-12 v24Z" fill="#e8c860" stroke-width="4"/></g>')
    return o


SCENES["candy"] = dict(
    bg=sky("#0e1230", "#4a3a60") + stars(18, 40, 700) + TOWN(),
    mid=ground(1750, "#26262c", 10) + road(1760, "#3a3840", 675, 80, 760), fg=fog(1850, 300, "#8aa0c0", .2),
    glow=glow(560, 1930, 220, "#ffd060", .35), actor=dict(box=(0, 1400, 1350, 2400), fn=_candy))


# 7. last: she looks straight at us from the dark
def _end(ts, t):
    return kuchisake(675, 2420, 2.6, t, "stand", look=(sn(t * .7) * .3, 0), reveal=.15 + .1 * sn(t), scissors=False)


SCENES["end"] = dict(
    bg=sky("#05030a", "#241830") + stars(21, 20, 700), mid="", fg='<rect width="1350" height="2400" fill="#000" opacity=".08"/>',
    glow=glow(675, 1250, 700, "#cfd0ff", .12), actor=dict(box=(100, 700, 1250, 2400), fn=_end))
