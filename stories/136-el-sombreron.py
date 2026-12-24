"""Scenes for 136-el-sombreron (Guatemala, night folklore of the tiny guitar-playing man in the huge black hat).
Animated: El Sombreron (new rig: walks, plays guitar, braids a horse's mane, flees), a grandmother with a lantern (human rig), the horse."""
import math
from toon import *
from toon import _horse

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def colonial(x, y, w, h, wall="#8a6a4a", lit=True, roof="#5a2a22"):
    o = f'<g {OUT}><rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{wall}"/><rect x="{x - 20}" y="{y - h - 50}" width="{w + 40}" height="60" fill="{roof}"/>'
    n = max(1, int(w // 200))
    for i in range(n):
        wx = x + 40 + i * (w - 80) / n
        o += f'<rect x="{wx:.0f}" y="{y - h + 120}" width="110" height="190" rx="50" fill="{"#f3c555" if lit and i % 2 == 0 else "#2a2230"}"/>'
    return o + '</g>'


def cobbles(y, col="#4a4440"):
    o = ground(y, col) 
    for r in range(8):
        for c in range(9):
            o += f'<ellipse cx="{c * 170 + (r % 2) * 85}" cy="{y + 60 + r * 80}" rx="60" ry="24" fill="none" stroke="#0d0f15" stroke-width="4" opacity=".4"/>'
    return o


NIGHT = lambda: sky("#080c24", "#3a3a60") + stars(12, 70, 900)

# 1. the tiny man strolls the street
def _walk(ts, t):
    return sombreron(120 + ts * 120, 2250, 2.2, t, "walk")


SCENES["street"] = dict(bg=NIGHT() + moon(1050, 420, 120, "#f0ecd8") + volcano(380, 1500, 1100, 800, "#2a3454", "#aab4c8") + colonial(-40, 1760, 560, 520) + colonial(700, 1740, 700, 480, "#7a5a44"),
                        mid=cobbles(1760), fg="", glow=glow(260, 1500, 300, "#f3c555", .2), actor=dict(box=(0, 1400, 1350, 2400), fn=_walk))


# 2. the guitar: music and howling dogs
def _guitar(ts, t):
    o = sombreron(560, 2200, 3.3, t, "play", look=(sn(t * .6) * .6, -.2))
    o += notes(780, 1900, t, n=7, col="#f3d98a", spread=400, rise=900, s=1.5, drift=1.0)
    return o


SCENES["guitar"] = dict(bg=NIGHT() + moon(300, 520, 190, "#f0ecd8") + hound(1250, 1550, .42, flip=True) + hound(180, 1650, .34) + colonial(-40, 1900, 1500, 560, "#3a2e3a", False),
                        mid=cobbles(1900, "#2a2628"), fg="", glow=glow(300, 520, 520, "#f0ecd8", .14), actor=dict(box=(0, 900, 1350, 2400), fn=_guitar))


# 3. braiding the manes in the barn
def _braid(ts, t):
    o = f'<g {OUT}><rect x="840" y="2040" width="260" height="260" fill="#6a4a30"/><path d="M840,2120 H1100" stroke="#0d0f15" stroke-width="5"/></g>'
    o += _horse(400, 2300, 1.9, t, 0, trot=0.0)
    o += sombreron(960, 2040, 2.1, t, "braid", flip=True, look=(-1, -.1))
    return o


SCENES["braid"] = dict(bg='<rect width="1350" height="2400" fill="#3a2a22"/>' + "".join(f'<rect x="{x}" y="0" width="150" height="2300" fill="#4a3628" stroke="#0d0f15" stroke-width="5"/>' for x in range(0, 1350, 150))
                       + f'<rect y="2300" width="1350" height="100" fill="#2a1e18" {OUT}/>', mid="", fg="", glow=glow(300, 800, 700, "#f3a845", .25), actor=dict(box=(250, 1250, 1350, 2400), fn=_braid))


# 4. serenade under a window; coins and flowers appear at the door
def _serenade(ts, t):
    o = sombreron(330, 2330, 2.4, t, "play", look=(.4, -1))
    o += notes(560, 1960, t, n=6, col="#f3d98a", spread=420, rise=700, s=1.4)
    k = ease((ts - 2.0) / 1.0)
    if k > 0:
        for i in range(8):
            cx, cy = 780 + i * 60, 2380 - (i % 3) * 26
            o += f'<circle cx="{cx}" cy="{cy}" r="{16 * k:.0f}" fill="#dfe6f0" {OUT}/>'
            if i % 3 == 0:
                o += f'<circle cx="{cx + 20}" cy="{cy - 26}" r="{14 * k:.0f}" fill="#e85a7a" {OUT}/>'
        o += f'<circle cx="{900 + 200 * sn(t * 3)}" cy="2200" r="0" fill="none"/>'
        for i in range(4):
            o += f'<path d="M{800 + i * 130},{2250 + 20 * sn(t * 4 + i)} l8,-22 l8,22 l22,6 l-22,8 l-8,22 l-8,-22 l-22,-8Z" fill="#fff" opacity="{.6 + .4 * sn(t * 5 + i):.2f}" stroke="none"/>'
    return o


SCENES["serenade"] = dict(bg=NIGHT() + moon(1100, 380, 100, "#f0ecd8"),
                          mid=colonial(-40, 2420, 1500, 1500, "#8a6a4a", False) + window(700, 820, 300, 420, "#f3c555") + person(850, 1240, .75, coat="#8a3a5a", hat=False)
                              + f'<rect x="660" y="1240" width="380" height="36" fill="#3a2a22" {OUT}/>' + f'<rect x="760" y="1880" width="400" height="540" rx="180" fill="#4a3226" {OUT}/>',
                          fg="", glow=glow(850, 1040, 380, "#f3c555", .3), actor=dict(box=(0, 1500, 1350, 2400), fn=_serenade))


# 5. grandmother's cross keeps him away
def _cross(ts, t):
    o = human(980, 2330, 1.6, t, "point", coat="#4a3a5a", pants="#4a3a5a", skirt="#4a3a5a", hair="#cfcbd4", longhair=True, look=(-1, 0), expr="calm", flip=True)
    o += sombreron(780 - ts * 190, 2330, 2.1, t, "flee", flip=True, look=(-1, 0))
    return o


SCENES["cross"] = dict(bg=NIGHT(), mid=colonial(600, 2420, 900, 1300, "#8a6a4a", False) + f'<rect x="800" y="1500" width="260" height="920" rx="120" fill="#4a3226" {OUT}/>'
                       + f'<g {OUT}><rect x="900" y="1620" width="60" height="300" fill="#e8d8b0"/><rect x="830" y="1700" width="200" height="60" fill="#e8d8b0"/></g>',
                       fg="", glow=glow(930, 1750, 380, "#fff0b0", .3), actor=dict(box=(0, 1500, 1350, 2400), fn=_cross))


# 6. the view from your window
def _end(ts, t):
    o = sombreron(675, 1960, 2.2, t, "play", look=(0, -1))
    o += notes(820, 1700, t, n=5, col="#f3d98a", spread=300, rise=700, s=1.3)
    return o


SCENES["end"] = dict(bg=NIGHT() + moon(950, 480, 140, "#f0ecd8") + colonial(-40, 1800, 520, 460, "#2a2230", False) + colonial(900, 1800, 520, 440, "#2a2230", False),
                     mid=cobbles(1800, "#2a2628") + f'<path d="M600,1820 q75,24 150,0" fill="none" stroke="#0d0f15" stroke-width="5"/>',
                     fg=f'<path d="M0,0 H1350 V2400 H0Z M170,300 V2100 H1180 V300Z" fill="#241a1e" fill-rule="evenodd" stroke="#0d0f15" stroke-width="8"/><path d="M675,300 V2100 M170,1150 H1180" stroke="#0d0f15" stroke-width="14"/>'
                        f'<path d="M0,0 Q220,900 60,2400 H0Z M1350,0 Q1130,900 1290,2400 H1350Z" fill="#6a2a3a" {OUT}/>',
                     glow=glow(675, 1500, 600, "#f3d98a", .12), actor=dict(box=(170, 900, 1180, 2100), fn=_end))
