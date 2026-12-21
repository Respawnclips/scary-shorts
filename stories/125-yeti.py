"""Scenes for 125-yeti (the Yeti, Shipton's 1951 footprints). Animated: the Yeti (new rig: walk, whistle, roar, reach), a climber (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
CLIMB = dict(coat="#c0462e", pants="#2c3550", flycap="#5a4030")


def mountains(y, col="#56648a", cap="#dfe6f2", seed=3, h=520):
    r = random.Random(seed); o = ""
    x = -200
    while x < 1500:
        w, hh = r.randint(420, 640), r.randint(int(h * .6), h)
        px = x + w / 2
        o += f'<path d="M{x},{y} L{px},{y - hh} L{x + w},{y}Z" fill="{col}" {OUT}/>'
        o += f'<path d="M{px - w * .14},{y - hh * .72} L{px},{y - hh} L{px + w * .14},{y - hh * .72} L{px + w * .06},{y - hh * .76} L{px},{y - hh * .68} L{px - w * .07},{y - hh * .77}Z" fill="{cap}" stroke="none"/>'
        x += r.randint(260, 380)
    return o


def snowfield(y, col="#c3cde0"):
    return (f'<path d="M-20,{y + 40} Q350,{y - 60} 700,{y + 20} Q1050,{y + 80} 1400,{y - 30} V2420 H-20Z" fill="{col}" {OUT}/>'
            f'<path d="M80,{y + 260} q200,-40 380,10 M760,{y + 420} q220,-50 430,0 M200,{y + 600} q180,-30 330,20" fill="none" stroke="#98a6c4" stroke-width="10"/>')


def footprint(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-40,40 Q-56,-50 -10,-70 Q48,-84 48,-20 Q52,60 8,74 Q-30,78 -40,40Z" fill="#7a89ab" stroke="#4a5678" stroke-width="7"/>'
            '<g fill="#7a89ab" stroke="#4a5678" stroke-width="6"><ellipse cx="-36" cy="-90" rx="22" ry="26"/><ellipse cx="6" cy="-102" rx="15" ry="19"/><ellipse cx="34" cy="-92" rx="13" ry="16"/><ellipse cx="56" cy="-72" rx="11" ry="14"/></g></g>')


def flakes(t, n=60, seed=5):
    r = random.Random(seed); o = ""
    for _ in range(n):
        x, y, v = r.randint(0, 1350), r.randint(0, 2400), r.uniform(90, 220)
        o += f'<circle cx="{(x + 40 * sn(t + y) - 60 * t) % 1350:.0f}" cy="{(y + v * t) % 2400:.0f}" r="{r.choice([4, 5, 7])}" fill="#fff" opacity=".8"/>'
    return o


# 1. climbers trudge through the snow
def _climb(ts, t):
    return (human(180 + 120 * ts, 2160, 1.35, t, "walk", **CLIMB) + human(-20 + 120 * ts, 2230, 1.25, t + .5, "walk", coat="#2e6a8a", pants="#2c3040", flycap="#3a3030")
            + flakes(t))


SCENES["climb"] = dict(bg=sky("#1a2448", "#8fa4c8") + stars(5, 30, 600) + mountains(1720, seed=3, h=900), mid=snowfield(1800), fg="", glow="",
                       actor=dict(box=(0, 0, 1350, 2400), fn=_climb), focus=[.4, .8], fog=True)

# 2. a line of giant prints across the glacier, the climber stops and stares
_trail = "".join(footprint(1180 - k * 130 + (50 if k % 2 else -50), 1480 + k * 130, .45 + k * .11, -38) for k in range(8))


def _prints(ts, t):
    return human(280, 2150, 1.5, t, "stand" if ts < 1.4 else "point", look=(1, .5), expr="shocked", **CLIMB) + flakes(t, 30, 8)


SCENES["prints"] = dict(bg=sky("#25305a", "#b0c0dc") + mountains(1350, "#6a789c", seed=9, h=600), mid=snowfield(1330) + _trail, fg="", glow="",
                        actor=dict(box=(0, 0, 1350, 2400), fn=_prints), focus=[.45, .72])


# 3. the famous photo: ice axe beside one huge print
def _axe(x, y, rot):
    return (f'<g transform="translate({x},{y}) rotate({rot})" {OUT}><rect x="-13" y="-200" width="26" height="420" rx="10" fill="#a8743c"/>'
            '<path d="M-110,-190 Q0,-250 90,-214 L20,-186 L-20,-186Z" fill="#aab2c2"/><path d="M-12,214 L0,270 L12,214Z" fill="#aab2c2"/></g>')


def _photo(ts, t):
    k = min(1, ts / 1.2); k = k * k * (3 - 2 * k)
    o = _axe(960 + 500 * (1 - k), 1620, 14 + 30 * (1 - k))
    o += human(230, 1060, 1.35, t, "reach", look=(1, 1), **CLIMB)
    if 1.9 < ts < 2.15:
        o += '<rect width="1350" height="2400" fill="#fff" opacity=".7"/>'
    return o + flakes(t, 25, 11)


SCENES["photo"] = dict(bg=sky("#5a6c98", "#c3cde0") + mountains(760, "#6a789c", seed=12, h=420), mid=snowfield(760) + footprint(640, 1620, 4.2, 8), fg="", glow="",
                       actor=dict(box=(0, 0, 1350, 2400), fn=_photo), focus=[.55, .68], fog=False)


# 4. the Yeti walks the ridge under a big moon
def _walker(ts, t):
    return yeti(150 + 190 * ts, 2000, 1.45, t, "walk", look=(.6, .2)) + flakes(t, 40, 14)


SCENES["yeti"] = dict(bg=sky("#0c1230", "#3a4a78") + stars(15, 80, 1100) + moon(720, 700, 260) + mountains(1900, "#2a3458", "#9aa8cc", 15, 700),
                      mid=snowfield(1940, "#aab8d4"), fg="", glow=glow(720, 700, 800, "#dfe8ff", .2),
                      actor=dict(box=(0, 0, 1350, 2400), fn=_walker), focus=[.5, .55])


# 5. night whistle beside the tent
def _whistle(ts, t):
    o = yeti(860, 2110, 1.5, t, "whistle", flip=True, look=(-1, .4))
    o += notes(720, 1150, t, 4, "#dff0ff", -380, 420, .7, 1.1, 3)
    return o + flakes(t, 40, 17)


SCENES["whistle"] = dict(bg=sky("#060a1e", "#222e58") + stars(16, 90, 1200) + mountains(1700, "#1e2746", "#7a8ab4", 17, 640), mid=snowfield(1780, "#8c9abc"),
                         fg=tent(250, 2350, 1.8), glow=glow(250, 2180, 420, "#ffbe6a", .35),
                         actor=dict(box=(0, 500, 1350, 2400), fn=_whistle), focus=[.6, .6])


# 6. monastery: a monk shows the scalp in its glass box
def _scalp(x, y):
    return (f'<g transform="translate({x},{y})" {OUT}><path d="M-110,0 Q-120,-190 -20,-240 L0,-268 L22,-240 Q120,-190 110,0Z" fill="#7a3a22"/>'
            '<path d="M-60,-10 l8,-90 M-14,-40 l2,-150 M36,-20 l14,-110 M70,-6 l10,-60" fill="none" stroke="#4a2012" stroke-width="10"/>'
            '<rect x="-160" y="-310" width="320" height="320" fill="#bfe0ef" opacity=".18"/><rect x="-170" y="0" width="340" height="40" fill="#8a5a2e"/></g>')


def _monk(ts, t):
    return human(340, 2180, 2.1, t, "stand" if ts < 1.0 else "point", coat="#8a2a22", pants="#8a2a22", skirt="#8a2a22", hair="#e2b48a", skin="#d8a57a", look=(1, 0))


_lamps = "".join(f'<g transform="translate({x},1880)"><path d="M-36,0 h72 l-14,40 h-44Z" fill="#c9a24a" {OUT}/><path d="M0,-70 Q-26,-30 0,-4 Q26,-30 0,-70Z" fill="#ffd36a"/></g>' for x in (760, 1210))
SCENES["scalp"] = dict(bg='<rect width="1350" height="2400" fill="#3a1c18"/>' + "".join(f'<rect x="{x}" y="0" width="90" height="1900" fill="#7a2a20" {OUT}/><rect x="{x - 14}" y="330" width="118" height="70" fill="#c9a24a" {OUT}/>' for x in (60, 620, 1200))
                       + f'<rect x="-20" y="1900" width="1400" height="520" fill="#5a3a24" {OUT}/>',
                       mid=f'<rect x="780" y="1780" width="420" height="330" fill="#6a4020" {OUT}/>' + _scalp(990, 1740) + _lamps, fg="",
                       glow=glow(985, 1600, 520, "#ffc060", .3), actor=dict(box=(0, 900, 1100, 2400), fn=_monk), focus=[.65, .66], fog=False)


# 7. something follows: the Yeti looms behind the climber, then roars
def _follow(ts, t):
    o = yeti(980, 2200, 1.75, t, "reach" if ts < 2.2 else "roar", flip=True, look=(-1, .4))
    o += human(300, 2250, 1.5, t, "walk" if ts < 1.2 else "scared", look=(1 if ts > 1.2 else 0, 0), **CLIMB)
    return o + flakes(t, 70, 19)


SCENES["follow"] = dict(bg=sky("#0a0e28", "#46507c") + stars(18, 60, 900) + moon(220, 480, 100) + mountains(1800, "#242e52", "#8a9ac0", 20, 700),
                        mid=snowfield(1900, "#9eacc9") + footprint(120, 2330, .9, 80), fg="", glow="",
                        actor=dict(box=(0, 0, 1350, 2400), fn=_follow), focus=[.55, .55])
