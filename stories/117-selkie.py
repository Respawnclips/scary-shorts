"""Scenes for 117-selkie (Orkney / Scotland). Animated: the rigged seal, selkie women dancing, the fisherman, the wife."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
SEA = "#1d3552"


def wavestrip(y, col=SEA, seed=3, h=700, amp=24):
    r = random.Random(seed)
    d = f'M-20,{y} '
    for xx in range(-20, 1400, 110):
        d += f'q55,{-amp - r.randint(0, 14)} 110,0 '
    return f'<path d="{d} V{y + h} H-20Z" fill="{col}" {OUT}/>'


def night(seed, mx=1050, my=420, r=120):
    return sky("#080c26", "#2a3a5e") + stars(seed, 90, 1100) + moon(mx, my, r)


def rocks(x, y, s=1.0, col="#2a2a34"):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{col}" {OUT} stroke-linejoin="round"><path d="M-260,0 L-230,-120 L-120,-190 L10,-150 L60,-60 L110,-100 L220,-50 L260,0Z"/>'
            '<path d="M-120,-190 L-60,-110 L10,-150 M60,-60 L0,-20" fill="none" stroke-width="5"/></g>')


def sailor(x, y, s, t, mode="stand", flip=False, expr="calm", look=(1, 0), **kw):
    return human(x, y, s, t, mode, coat="#3a4a5a", pants="#2a2a34", hat=True, flip=flip, expr=expr, look=look, beard="#6a4a30", **kw)


def selkie_woman(x, y, s, t, mode="stand", flip=False, expr="calm", look=(1, 0), **kw):
    return human(x, y, s, t, mode, coat="#8a9ab0", pants="#5a6a80", skin="#e6d0c0", hair="#2a2a38", longhair=True, skirt="#6a7a94", flip=flip, expr=expr, look=look, **kw)


# 1. seals that weren't seals
def _shore(ts, t):
    o = ('<clipPath id="shoreclip"><rect x="0" y="0" width="1350" height="1890"/></clipPath><g clip-path="url(#shoreclip)">'
         + seal(760, 1800, 1.7, t, "swim", flip=True, look=(-1, .2), up=ease(ts / 1.5)) + '</g>' + wavestrip(1870, SEA, 5, 110, 20))
    o += seal(1100, 2230, .8, t + 2, "rock", flip=True, look=(-1, 0))
    x = -150 + 115 * ts
    o += sailor(x, 2330, 1.2, t, "walk", hold="lantern", look=(1, 0))
    return o


SCENES["shore"] = dict(
    bg=night(171) + waves(1620, SEA, 4, 4, 30),
    mid=(f'<path d="M-20,2160 Q500,2100 900,2160 Q1200,2200 1370,2160 V2400 H-20Z" fill="#4a4034" {OUT}/>' + rocks(1100, 2220, .9)),
    fg=grass(2395, "#1c2a22", 172, 12), glow="",
    actor=dict(box=(0, 1150, 1350, 2400), fn=_shore), focus=[.62, .62])


# 2. dancing on moonlit sand
def _dance(ts, t):
    o = ""
    for i, x in enumerate((260, 675, 1090)):
        o += selkie_woman(x + sn(t * 1.1 + i) * 40, 2150 + (i % 2) * 60, 1.3, t + i * 1.7, "dance", expr="grin")
    return o


SCENES["dance"] = dict(
    bg=night(173, 675, 520, 170) + waves(1500, SEA, 6, 3, 28),
    mid=f'<path d="M-20,1850 Q600,1780 1370,1860 V2400 H-20Z" fill="#6a5f50" {OUT}/>' + rocks(130, 2330, 1.0) + sealskin(120, 2300, .7) + rocks(1240, 2340, .8) + sealskin(1250, 2310, .6, "#3f424c", 8),
    fg="", glow=glow(675, 1300, 800, "#cfe0ff", .18), actor=dict(box=(0, 1500, 1350, 2400), fn=_dance), focus=[.5, .78])


# 3. the fisherman steals a skin
def _steal(ts, t):
    fx = min(-120 + 175 * ts, 740)
    reaching = fx >= 738
    o = selkie_woman(280, 1850, .65, t, "dance", expr="grin")
    o += sailor(fx, 2200, 1.55, t, "reach" if reaching else "walk", expr="grin" if reaching else "calm", look=(1, 0))
    if reaching and ts > 4.2:
        k = ease((ts - 4.2) / .8)
        o += sealskin(fx + 170 + 20 * k, 2200 - 230 - 60 * k, .6, rot=-30 + 20 * k)
    else:
        o += sealskin(1030, 2200, .9)
    return o


SCENES["steal"] = dict(
    bg=night(174, 220, 460, 110) + waves(1550, SEA, 7, 3, 28),
    mid=f'<path d="M-20,1900 Q600,1840 1370,1900 V2400 H-20Z" fill="#5a5044" {OUT}/>' + rocks(1030, 2240, 1.3), fg=grass(2395, "#1c2a22", 175, 14),
    glow=glow(1030, 2000, 360, "#cfe0ff", .15), actor=dict(box=(0, 1450, 1350, 2400), fn=_steal), focus=[.6, .72])


# 4. stuck on land, singing sadly at the window
def _window(ts, t):
    sing = ts > 2.3
    return selkie_woman(420, 2200, 1.55, t, "sing" if sing else "stand", expr="sad" if not sing else "sing", look=(1, -.1))


SCENES["window"] = dict(
    bg=('<rect width="1350" height="2400" fill="#2e2428"/>' + '<rect x="660" y="520" width="560" height="820" fill="#0a0e28"/>' + stars(176, 30, 1300).replace('cx="', 'cx="').replace('r="2"', 'r="2"')
        + moon(1020, 760, 70) + f'<rect x="660" y="1050" width="560" height="290" fill="{SEA}"/>' + '<rect y="2000" width="1350" height="400" fill="#1e1618" ' + OUT + '/>'),
    mid=('<rect x="640" y="500" width="600" height="860" fill="none" stroke="#6a4a30" stroke-width="40"/><path d="M940,500 V1360 M640,930 H1240" stroke="#6a4a30" stroke-width="26"/>'
         '<rect x="90" y="1800" width="300" height="200" fill="#5a3a28" ' + OUT + '/><rect x="120" y="1700" width="14" height="100" fill="#d8d0b0"/>' + glow(127, 1690, 130, "#ffcf8a", .7)),
    fg="", glow="", actor=dict(box=(0, 1000, 1000, 2400), fn=_window), focus=[.4, .65], fog=False)


# 5. she finds her skin in the thatch
def _find(ts, t):
    o = ""
    if ts < 2.8:
        o += selkie_woman(520, 2200, 1.6, t, "reach", look=(1, -1), expr="shocked" if ts > 1.5 else "calm")
        o += sealskin(960, 1010, .9, rot=-10 + sn(t * 8) * 2)
    else:
        k = ease((ts - 2.8) / .6)
        o += selkie_woman(520, 2200, 1.6, t, "cheer", expr="grin")
        o += sealskin(560 + 20 * sn(t * 6), 1480 - 80 * k - abs(sn(t * 6)) * 20, .9 + .1 * k, rot=sn(t * 6) * 6)
    return o


SCENES["find"] = dict(
    bg='<rect width="1350" height="2400" fill="#2a2022"/><rect y="2000" width="1350" height="400" fill="#1a1416" ' + OUT + '/>',
    mid=('<path d="M-20,-20 H1370 V700 L675,1100 L-20,700Z" fill="#6a5a3a" ' + OUT + '/><path d="M-20,700 L675,1100 L1370,700" fill="none" stroke="#3a2c1c" stroke-width="40"/>'
         '<path d="M100,300 L700,980 M1250,300 L650,980 M675,-20 V1100" stroke="#4a3a24" stroke-width="36"/>' + '<path d="M780,1160 q150,60 300,-10 l-10,70 q-150,60 -300,10Z" fill="#4a3c24" ' + OUT + '/>'),
    fg="", glow=glow(300, 1900, 600, "#ffcf8a", .2), actor=dict(box=(0, 1000, 1350, 2400), fn=_find), focus=[.5, .6], fog=False)


# 6. she walks into the waves and a seal swims out
def _sea(ts, t):
    o = ""
    wx = 150 + 135 * ts
    gone = wx > 1060
    if not gone:
        wy = 1990 + .12 * wx + max(0, wx - 880) * .9
        o += selkie_woman(wx, wy, 1.4, t, "walk", look=(1, 0))
        o += sealskin(wx + 120, wy - 250, .5, rot=-25 + sn(t * 5) * 6)
    if ts > 2.9:
        u = ease((ts - 2.9) / 1.2)
        o += seal(1120, 2060, 1.4, t, "swim", flip=True, look=(-1, .1), up=u)
        if ts > 4.2:
            o += f'<g transform="translate(930,1420) rotate({sn(t * 5) * 8:.1f})" {OUT}><ellipse rx="150" ry="90" fill="#efe8dc"/><path d="M80,70 L130,150 L40,80Z" fill="#efe8dc"/><text y="34" font-size="100" font-weight="bold" fill="#17120d" stroke="none" text-anchor="middle">♥</text></g>'
    return o


SCENES["sea"] = dict(
    bg=night(178, 300, 480, 130) + waves(1640, SEA, 8, 4, 30),
    mid=f'<path d="M-20,1960 Q400,1900 820,2040 Q1000,2160 1100,2400 H-20Z" fill="#6a5f50" {OUT}/>', fg=wavestrip(2090, SEA, 9, 330, 22), glow="",
    actor=dict(box=(0, 1300, 1350, 2400), fn=_sea), focus=[.7, .65])
