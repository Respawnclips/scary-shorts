"""Scenes for 130-cottingley-fairies (Yorkshire, 1917). Animated: the fairies (new fairy rig), two girls, Arthur Conan Doyle and the old woman (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
DUSK = lambda: sky("#3a4a6a", "#d8a878") + glow(1000, 1000, 700, "#ffe0a8", .4)


def stream(y, h=260):
    return (f'<path d="M-20,{y} Q400,{y - 40} 700,{y + 20} T1380,{y} V{y + h} H-20Z" fill="#4a7a98" {OUT}/>'
            f'<path d="M80,{y + 90} q120,-20 240,0 M600,{y + 150} q120,-20 240,0 M980,{y + 70} q120,-20 240,0" stroke="#a8d0e0" stroke-width="8" fill="none"/>')


def ferns(y, seed=1, col="#2c5a38"):
    return bush(-60, y + 60, 1.8, col) + bush(1400, y + 50, 1.9, col) + bush(690, y + 140, 1.6, "#244a30")


def camera(x, y, s=1.0, rot=0.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT}><path d="M-110,0 L-60,-110 H60 L110,0Z" fill="#8a6a44"/>'
            '<rect x="-60" y="-110" width="120" height="70" fill="#5a4630"/><rect x="-26" y="0" width="52" height="130" fill="#3a2c20"/>'
            '<circle cx="0" cy="-140" r="40" fill="#222" /><circle cx="0" cy="-140" r="18" fill="#7fa8c0"/></g>')


def frame(x, y, w, h, inner="", s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w / 2 - 36}" y="{-h / 2 - 36}" width="{w + 72}" height="{h + 72}" fill="#6a4a2a" {OUT}/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#c8c0a8" {OUT}/>{inner}</g>')


# 1. 1917: two cousins by a stream and the tiny dancers
def _beck(ts, t):
    o = human(330, 2250, 1.5, t, "stand", coat="#a86a7a", pants="#5a3a4a", skirt="#c8a8b0", longhair=True, hair="#6a4020", look=(sn(t) * .6 + .5, -.3))
    o += human(1000, 2250, 1.35, t + 1, "wave" if ts > 1 else "stand", coat="#6a8ab0", pants="#3a4a6a", skirt="#9ab8d0", longhair=True, hair="#c8a050", flip=True, look=(-.6, -.3))
    for i, (fx, fy) in enumerate(((560, 1500), (700, 1700), (820, 1450), (470, 1750))):
        o += fairy(fx + 30 * sn(t * 1.3 + i), fy + 20 * sn(t * 1.7 + i), 1.1, t, "dance" if i % 2 else "hover", ph=i * 1.7, look=(sn(t + i), 0), dress=("#bfe8d8", "#f0c8e0", "#e8e0a8", "#c8d8f8")[i])
    return o


SCENES["beck"] = dict(bg=DUSK() + treeline(1450, "#2a4a34", 4, 220, 420, 110), mid=ground(1650, "#3a6a3c") + stream(1750), fg=ferns(2330) + grass(2370, "#1c3a22", 32, 18), glow="",
                      actor=dict(box=(0, 1050, 1350, 2400), fn=_beck), focus=[.5, .62], fog=False)


# 2. they borrow a camera
def _cam(ts, t):
    return (human(560, 2280, 1.8, t, "reach", coat="#a86a7a", pants="#5a3a4a", skirt="#c8a8b0", longhair=True, hair="#6a4020", look=(1, 0))
            + camera(980, 2000 + 6 * sn(t * 2), 1.5, -4 + 3 * sn(t)))


SCENES["camera"] = dict(bg=sky("#c8b090", "#e8d8b8") + f'<rect x="0" y="1000" width="1350" height="1400" fill="#7a5a44"/>' + "".join(f'<path d="M{x},1000 V2400" stroke="#5a4030" stroke-width="8"/>' for x in range(0, 1400, 110)),
                        mid=f'<rect x="-20" y="2150" width="1400" height="300" fill="#4a3424" {OUT}/>', fg="", glow="", actor=dict(box=(0, 1300, 1350, 2400), fn=_cam), focus=[.55, .72], fog=False)


# 3. the photograph: a girl with dancing fairies (in a frame)
def _photo(ts, t):
    o = ""
    for i, (fx, fy) in enumerate(((330, 1050), (520, 1280), (860, 1100), (1040, 1330), (700, 960))):
        o += fairy(fx + 20 * sn(t * 1.4 + i), fy + 18 * sn(t * 1.9 + i), 1.25, t, "dance", ph=i * 1.3, dress=("#d8d0b0", "#d0c8b0", "#e0d4b8", "#d4ccb0", "#dcd2b8")[i], glowc="#fff4d0")
    o += human(690, 1980, 1.0, t, "stand", coat="#8a8a8a", pants="#6a6a6a", skirt="#a0a0a0", longhair=True, hair="#505050", skin="#c8c0b0", look=(0, 0))
    return o


SCENES["photo"] = dict(bg=sky("#2a2a30", "#4a4a50") + frame(675, 1300, 1000, 1500, "", 1.0), mid="", fg="", glow="", actor=dict(box=(100, 500, 1250, 2100), fn=_photo), focus=[.5, .55], fog=False)


# 4. the whole country gasps
def _paperboy(ts, t):
    o = human(480, 2300, 1.7, t, "cheer", coat="#6a5a4a", pants="#2a2a34", hat=True, hair="#3a2a20", expr="shocked", look=(0, -.5))
    return o


def _headline():
    o = ""
    for i, (x, y, r) in enumerate(((220, 640, -7), (700, 520, 4), (1130, 700, 8), (460, 1000, 3), (950, 1060, -5))):
        o += (f'<g transform="translate({x},{y}) rotate({r})" {OUT}><rect x="-190" y="-130" width="380" height="260" fill="#e8e0c8"/><rect x="-150" y="-100" width="300" height="48" fill="#3a3430"/>'
              '<path d="M-150,-30 h140 M-150,0 h140 M-150,30 h140 M-150,60 h140 M10,-30 h140 M10,0 h140 M10,30 h140" stroke="#5a5448" stroke-width="8" fill="none"/>'
              '<circle cx="80" cy="70" r="34" fill="#a8a090" stroke-width="4"/></g>')
    return o


SCENES["news"] = dict(bg=sky("#6a5a48", "#9a8a68") + _headline(), mid=f'<rect x="-20" y="2050" width="1400" height="400" fill="#4a4034" {OUT}/>', fg="", glow="",
                      actor=dict(box=(100, 1250, 1100, 2400), fn=_paperboy), focus=[.45, .72], fog=False)


# 5. Arthur Conan Doyle is convinced
def _doyle(ts, t):
    o = human(560, 2300, 1.8, t, "point" if ts > 1.2 else "stand", coat="#5a4a3a", pants="#3a3a44", hair="#d8d0c0", mustache="#d8d0c0", look=(1, 0), expr="calm")
    return o


SCENES["doyle"] = dict(bg=f'<rect width="1350" height="2400" fill="#3a2a22"/>' + "".join(f'<rect x="{80 + i * 260}" y="300" width="200" height="1400" fill="#5a3a28" {OUT}/>' + "".join(f'<rect x="{96 + i * 260}" y="{330 + j * 130}" width="40" height="110" fill="{c}"/><rect x="{146 + i * 260}" y="{330 + j * 130}" width="30" height="110" fill="#8a6a30"/>' for j, c in enumerate(("#6a2a2a", "#2a4a6a", "#4a6a3a", "#6a5a2a", "#4a2a5a", "#2a5a5a", "#6a2a4a", "#3a3a6a", "#5a4a2a", "#2a3a5a"))) for i in range(5)),
                      mid=f'<rect x="-20" y="2100" width="1400" height="400" fill="#2a1c14" {OUT}/>', fg="", glow=glow(1050, 1200, 500, "#f3c555", .35), actor=dict(box=(100, 1300, 1100, 2400), fn=_doyle), focus=[.45, .72], fog=False)


# 6. decades later, the confession: cardboard cutouts on hatpins
def _old(ts, t):
    o = human(480, 2300, 1.8, t, "stand" if ts < .9 else "point", coat="#7a6a8a", pants="#4a3a5a", skirt="#9a8ab0", longhair=False, hair="#d8d4cc", look=(1, 0))
    for i, (fx, fy) in enumerate(((900, 1650), (1090, 1800), (760, 1900))):
        o += fairy(fx, fy + 10 * sn(t * 1.2 + i), 1.2, t, "flat", ph=i, glowc="#fff")
    return o


SCENES["old"] = dict(bg=sky("#5a5870", "#8a8498") + f'<rect x="0" y="1900" width="1350" height="500" fill="#4a4050"/>' + frame(260, 900, 260, 360, '<circle cx="0" cy="-30" r="50" fill="#a09888"/>', 1.0),
                     mid="", fg="", glow="", actor=dict(box=(100, 1350, 1350, 2400), fn=_old), focus=[.5, .72], fog=False)


# 7. but the last photo? do you believe?
def _end(ts, t):
    o = ""
    for i, (fx, fy) in enumerate(((560, 1500), (790, 1650))):
        o += fairy(fx + 30 * sn(t * 1.1 + i), fy + 22 * sn(t * 1.6 + i), 1.3, t, "dance", ph=i * 2, dress=("#bfe8d8", "#f0c8e0")[i])
    return o


SCENES["end"] = dict(bg=sky("#10162e", "#3a4a5a") + stars(14, 90, 1200) + moon(250, 400, 90), mid=treeline(1500, "#10241c", 4, 200, 420, 110) + ground(1650, "#1c3a28") + stream(1850, 260),
                     fg=ferns(2330, 1, "#173a26") + grass(2370, "#0e2216", 32, 18), glow="", actor=dict(box=(200, 1100, 1150, 2200), fn=_end), focus=[.55, .65])
