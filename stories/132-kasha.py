"""Scenes for 132-kasha (Japan, fire-cat funeral legend). Animated: the two-tailed Kasha (new rig: sits, hisses, flames, face in the cloud),
mourners carrying the coffin (human rig: walk, scared, reach) and the old priest (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
DUSK = lambda: sky("#1a1a3a", "#7a5a6a") + stars(3, 40, 700) + glow(1000, 600, 500, "#ffd8a0", .25)


def pagoda(x, y, s=1.0, wall="#4a3a3a", roof="#2a2430"):
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    for i in range(4):
        w = 230 - i * 36
        yy = -i * 150
        o += f'<rect x="{-w + 30}" y="{yy - 110}" width="{2 * w - 60}" height="110" fill="{wall}"/>'
        o += f'<path d="M{-w - 60},{yy - 100} Q{-w},{yy - 110} {-w + 40},{yy - 150} H{w - 40} Q{w},{yy - 110} {w + 60},{yy - 100}Z" fill="{roof}"/>'
    o += f'<path d="M0,-620 v-120" stroke-width="10" fill="none"/>'
    return o + '</g>'


def stonelantern(x, y, s=1.0, lit=True):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-26" y="-220" width="52" height="220" fill="#6a6a70"/>'
            f'<rect x="-60" y="-300" width="120" height="84" fill="#7a7a80"/><rect x="-26" y="-286" width="52" height="56" fill="{"#f3c555" if lit else "#2a2a30"}"/>'
            f'<path d="M-100,-300 L0,-380 L100,-300Z" fill="#5a5a60"/></g>')


def torii(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-210" y="-520" width="44" height="520" fill="#7a2a2a"/><rect x="166" y="-520" width="44" height="520" fill="#7a2a2a"/>'
            f'<path d="M-300,-540 Q0,-500 300,-540 L280,-590 Q0,-550 -280,-590Z" fill="#2a1c1c"/><rect x="-230" y="-460" width="460" height="36" fill="#7a2a2a"/></g>')


def cart_wheel_bg():
    return ""


# 1. the funeral procession in a gathering storm
def _proc(ts, t):
    ox = -40 + ts * 60
    o = ""
    for i, x in enumerate((300, 520, 740, 960)):
        o += human(x + ox, 2280 + (i % 2) * 20, 1.45, t + i * .7, "walk", coat="#d8d4cc", pants="#c8c4bc", hat=True, hair="#1a1a22", hold="lantern" if i in (0, 3) else None, look=(1, 0))
    o += coffin(630 + ox, 1700 + 8 * sn(t * 5), .78, t)
    return o


SCENES["proc"] = dict(bg=DUSK() + pagoda(1000, 1500, .8) + treeline(1500, "#1c2230", 4, 200, 400, 110), mid=ground(1700, "#3a3030") + road(1700, "#5a4a42", 40, 520),
                      fg=stonelantern(120, 2390, 1.3), glow="", actor=dict(box=(0, 1450, 1350, 2400), fn=_proc))


# 2. the Kasha appears: eyes and burning tails
def _cat(ts, t):
    return kasha(660, 2160, 1.7, t, "sit", look=(sn(t * .8), .2))


SCENES["cat"] = dict(bg=sky("#10122a", "#3a2a4a") + stars(7, 80, 1000) + moon(300, 520, 120, "#e8d8c0") + treeline(1500, "#10161e", 6, 200, 420, 110) + pagoda(1020, 1560, .7, "#2a2228", "#16141c"),
                     mid=ground(1750, "#1c1a22") + f'<path d="M300,2280 Q660,2120 1080,2280 L1100,2420 L280,2420Z" fill="#2a2830" {OUT}/>', fg=bamboo(60, 2400, 900, "#2a4a3a", 3), glow=glow(660, 1700, 700, "#ff8a2a", .22),
                     actor=dict(box=(0, 600, 1350, 2400), fn=_cat))


# 3. thunder and a black cloud swallow the procession
def _cloud(ts, t):
    k = ease(ts / 3.0)
    o = '<g stroke="none">'
    for i in range(14):
        o += f'<circle cx="{(i * 130 + 40) % 1400 + 30 * sn(t * .8 + i):.0f}" cy="{500 + (i % 4) * 160 + k * 700 + 25 * sn(t + i):.0f}" r="{150 + (i % 3) * 40 + k * 50:.0f}" fill="#06060e" opacity="{.85 + .1 * (i % 2)}"/>'
    o += '</g>'
    px = 170 + ts * 20
    for i, x in enumerate((0, 190, 380, 570)):
        o += human(px + x, 2300 + (i % 2) * 20, 1.35, t + i, "walk", coat="#d8d4cc", pants="#c8c4bc", hat=True, hair="#1a1a22", look=(1, -.5), hold="lantern" if i == 0 else None)
    o += '<g opacity=".5" stroke="#cfd8e8" stroke-width="6" fill="none">' + "".join(
        f'<path d="M{(i * 170 + ts * 900) % 1500 - 100:.0f},{1700 + (i % 4) * 150} q80,-14 160,0"/>' for i in range(14)) + '</g>'
    return o


SCENES["cloud"] = dict(bg=sky("#10142a", "#3a3a54") + clouds(3, "#08080f", 8, 700, .9), mid=ground(1900, "#2a2428") + road(1900, "#4a3c38", 40, 560), fg="",
                       glow=bolt(1000, 120, .9), actor=dict(box=(0, 400, 1350, 2400), fn=_cloud))


# 4. the coffin rises; the mourners freeze
def _rise(ts, t):
    k = ease(ts / 3.5)
    o = f'<g opacity="{.55 + .25 * sn(t * 2):.2f}">' + kasha(675, 1120, 1.15, t, "face", look=(0, .3)) + '</g>'
    o += coffin(675, 1900 - 340 * k, .78, t, "shake", angle=-8 * k)
    o += human(260, 2310, 1.6, t, "reach", coat="#d8d4cc", pants="#c8c4bc", hat=True, hair="#1a1a22", expr="shocked", look=(1, -.8))
    o += human(1080, 2310, 1.6, t + 1, "scared", coat="#d8d4cc", pants="#c8c4bc", hat=True, hair="#1a1a22", flip=True, expr="scared", look=(-1, -.8))
    o += human(670, 2340, 1.3, t + 2, "scared", coat="#d8d4cc", pants="#c8c4bc", skirt="#e0dcd4", longhair=True, hair="#1a1a22", expr="shocked", look=(0, -.8))
    return o


SCENES["rise"] = dict(bg=sky("#06060e", "#2a2438") + clouds(5, "#04040a", 8, 1100, .95) + glow(675, 1150, 520, "#ff8a2a", .2), mid=ground(2050, "#1c181e"), fg="", glow="",
                      actor=dict(box=(0, 500, 1350, 2400), fn=_rise))


# 5. the old priest steps forward and chants
def _priest(ts, t):
    o = human(520, 2310, 1.9, t, "reach", coat="#6a3a1a", pants="#4a2a14", hair="#c8b49a", skin="#d8b890", look=(1, -.2), expr="calm", hold_l=None)
    for i in range(4):
        u = (ts * .7 + i * .25) % 1
        o += f'<circle cx="{820 + u * 400:.0f}" cy="1720" r="{40 + u * 150:.0f}" fill="none" stroke="#f3e0a0" stroke-width="6" opacity="{.7 * (1 - u):.2f}"/>'
    return o


SCENES["priest"] = dict(bg=sky("#10122a", "#4a3a4a") + clouds(6, "#08080f", 6, 700, .7) + torii(1000, 1780, 1.1) + treeline(1600, "#10161e", 7, 200, 400, 110),
                        mid=ground(1900, "#241e24") + stonelantern(250, 2000, 1.2), fg=stonelantern(1250, 2390, 1.2), glow=glow(500, 1700, 500, "#f3c555", .2),
                        actor=dict(box=(0, 1300, 1350, 2400), fn=_priest))


# 6. the cat hisses and backs away
def _back(ts, t):
    o = human(260, 2340, 1.55, t, "reach", coat="#6a3a1a", pants="#4a2a14", hair="#c8b49a", skin="#d8b890", look=(1, 0))
    o += kasha(700 + ts * 45, 2210, 1.5, t, "hiss", flip=True, look=(-1, 0))
    return o


SCENES["back"] = dict(bg=sky("#0a0c20", "#2a2a40") + stars(8, 60, 800) + moon(1050, 450, 100, "#e8d8c0") + treeline(1550, "#0c1018", 9, 200, 420, 110),
                      mid=ground(1900, "#1c181e"), fg="", glow=glow(900, 1900, 600, "#ff8a2a", .25), actor=dict(box=(0, 1000, 1350, 2400), fn=_back))


# 7. today: cats kept away, but a watcher on the roof
def _end(ts, t):
    o = kasha(1020, 1620, .95, t, "sit", look=(-1, .3))
    o += human(420, 2300, 1.75, t, "stand", coat="#d8d4cc", pants="#c8c4bc", hat=True, hair="#1a1a22", hold="lantern", look=(sn(t * .4) * .5 + .4, -.4), expr="scared")
    return o


def _roof():
    return (f'<path d="M560,1650 L1350,1650 L1350,1740 L560,1740Z" fill="#241e28" {OUT}/><path d="M520,1760 Q700,1720 800,1640 L1400,1640 L1400,1780Z" fill="#1c1822" {OUT}/>'
            f'<rect x="660" y="1760" width="700" height="700" fill="#4a3a3a" {OUT}/>' + window(740, 1900, 160, 200, "#f3c555") + window(1060, 1900, 160, 200, "#2a2230"))


SCENES["end"] = dict(bg=sky("#080a1e", "#2a2640") + stars(2, 90, 1100) + moon(260, 420, 110, "#e8d8c0"), mid=_roof(), fg="", glow="",
                     actor=dict(box=(250, 900, 1350, 2400), fn=_end))
