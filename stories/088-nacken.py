"""Scenes for 088-nacken (Swedish water spirit). Animated: Näcken and a fiddler (new fiddler() rig), a wanderer (human rig), floating notes, dancing chairs."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
WAND = dict(coat="#a8452f", pants="#2a3448", hair="#d9b45a")
PUPIL = dict(pose="sit", skin="#e2c29a", hair="#7a3e1e", shirt="#a8452f", pants="#2a3448", weeds=False, longhair=False)


def night(seed):
    return sky("#07122a", "#2f5a6a") + stars(seed, 40, 800)


def forest(y, seed):
    return pineline(y - 120, "#14303a", seed, 280, 520, 100) + pineline(y, "#0c1f26", seed + 1, 220, 430, 130)


def rock(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-230,190 Q-240,40 -130,6 Q-20,-24 110,10 Q220,60 240,190Z" fill="#4e5a66"/>'
            '<path d="M-150,30 Q-30,-6 100,26 M-190,110 q60,-20 120,0" fill="none" stroke="#6a7886" stroke-width="12"/>'
            '<path d="M-120,10 q-20,50 10,80 M60,10 q30,40 10,90" fill="none" stroke="#4a7a3a" stroke-width="14"/></g>')


def stream(y, seed=8801):
    return waves(y, "#17485c", seed, 12, 26)


def front_water(y, seed=8802):
    return waves(y, "#10364a", seed, 4, 24)


def ripple(x, y, t, r=150):
    o = ""
    for i in range(3):
        u = (t * .6 + i / 3) % 1
        o += f'<ellipse cx="{x}" cy="{y}" rx="{r * (.4 + u):.0f}" ry="{r * .22 * (.4 + u):.0f}" fill="none" stroke="#bfeee8" stroke-width="7" opacity="{.8 * (1 - u):.2f}"/>'
    return o


def clipped(svg, y, key):
    return f'<defs><clipPath id="{key}"><rect x="-200" y="-200" width="1800" height="{y + 200:.0f}"/></clipPath></defs><g clip-path="url(#{key})">{svg}</g>'


# 0-1 listen: a walker on the forest path hears the violin and turns
def _listen(ts, t):
    x = min(400, 40 + ts * 190)
    heard = ts > 2.0
    return (human(x, 2160, 1.8, t, "walk" if x < 400 else "stand", expr="shocked" if heard else "calm", look=(1, -.3 if heard else 0), **WAND)
            + notes(1210, 1830, t, 7, spread=-620, rise=420, s=1.3))


SCENES["listen"] = dict(bg=night(8803) + moon(250, 330, 100) + forest(1720, 8804) + ground(1740, "#213428", 8805) + road(1750, "#5a5040", 420, 50, 330),
                        mid='<path d="M1370,1830 Q1040,1850 940,2060 Q860,2240 780,2420 L1370,2420Z" fill="#17485c" stroke="#0d0f15" stroke-width="7"/>'
                            '<path d="M1040,2030 q60,-20 130,0 M960,2200 q80,-20 160,0 M1130,2300 q60,-18 130,0" fill="none" stroke="#7ac0c8" stroke-width="8"/>',
                        fg=pine(1330, 2420, 900, "#08161a", 3) + grass(2390, "#142a20", 8806, 14),
                        glow=glow(1200, 1850, 380, "#7ff0d8", .3), actor=dict(box=(0, 1200, 1350, 2400), fn=_listen))


# 2 rock: the Näcken plays on his wet rock under the moon
def _rock(ts, t):
    return (fiddler(590, 1840, 1.85, t, look=(sn(t * .6) * .6, .2)) + notes(880, 1480, t, 7, spread=300, rise=520, s=1.4)
            + ripple(760, 2270, t, 150))


SCENES["rock"] = dict(bg=night(8807) + moon(640, 620, 260) + forest(1680, 8808), mid=stream(1900) + rock(600, 1890, 1.75),
                      fg=front_water(2370), glow=glow(660, 1300, 560, "#aef0e0", .16), actor=dict(box=(200, 850, 1350, 2400), fn=_rock))


# 3-4 lure: the walker steps into the stream, deeper with every step
def _lure(ts, t):
    k = cl(ts / 4.5)
    x = 190 + k * 430
    depth = cl((k - .25) / .75) * 210
    water_y = 2120
    walker = clipped(human(x, 2110 + depth, 1.75, t * .6, "walk", expr="calm", look=(1, -.2), **WAND), water_y if depth > 5 else 2400, "w88")
    far = fiddler(1050, 1560, .85, t, flip=True, look=(1, .2))
    return far + notes(940, 1330, t, 7, spread=-560, rise=260, s=1.1) + walker + ripple(x + 20, water_y, t, 160)


SCENES["lure"] = dict(bg=night(8809) + moon(260, 320, 90) + forest(1600, 8810), mid=stream(1640) + rock(1060, 1580, .8)
                      + '<path d="M-20,2000 Q220,2010 300,2110 Q340,2200 200,2420 L-20,2420Z" fill="#213428" stroke="#0d0f15" stroke-width="7"/>',
                      fg=pine(30, 2420, 760, "#08161a", 5), glow=glow(1000, 1380, 360, "#7ff0d8", .28), actor=dict(box=(0, 1050, 1350, 2400), fn=_lure))


# 5-6 steel: a knife is thrown into the stream; at his name the Näcken sinks away
def _steel(ts, t):
    k = cl(ts / 1.1)
    sink = cl((ts - 2.4) / 1.8)
    nk = clipped(fiddler(960, 1640 + sink * 640, 1.25, t, flip=True, play=ts < 1.1, look=(1, .5), mouth=.8 if ts > 1.1 else 0), 1900 if sink > 0 else 2400, "n88")
    out = nk
    if k < 1:
        kx, ky = 470 + 300 * k, 1580 - sn(k * math.pi) * 260 + k * 420
        out += (f'<g transform="translate({kx:.0f},{ky:.0f}) rotate({k * 720:.0f})" {OUT}><path d="M-10,0 L-8,-110 L0,-134 L8,-110 L10,0Z" fill="#e4ebf5"/>'
                '<rect x="-30" y="0" width="60" height="12" fill="#c9a24a"/><rect x="-9" y="12" width="18" height="50" fill="#5a3a22"/></g>')
    else:
        u = ts - 1.1
        if u < .9:
            out += "".join(f'<circle cx="{770 + dx * u * 220:.0f}" cy="{2000 - 420 * u + 520 * u * u + abs(dx) * 30:.0f}" r="{18 - u * 12:.0f}" fill="#cfeff4" {OUT}/>' for dx in (-1.0, -.6, -.2, .25, .65, 1.0))
        out += ripple(770, 2010, t, 170)
    if sink > 0:
        out += ripple(900, 1890, t + .3, 210)
    shout = ts > 2.0
    out += human(360, 2230, 1.8, t, "reach" if ts < 1.6 else "point", expr="shocked" if shout else "scared", look=(1, 0), **WAND)
    return out


SCENES["steel"] = dict(bg=night(8811) + moon(1100, 300, 80) + forest(1650, 8812), mid=stream(1700) + rock(960, 1720, 1.05)
                       + '<path d="M-20,2080 Q380,2050 520,2200 Q580,2300 560,2420 L-20,2420Z" fill="#213428" stroke="#0d0f15" stroke-width="7"/>',
                       fg=grass(2395, "#142a20", 8813, 12), glow=glow(950, 1500, 380, "#7ff0d8", .2), actor=dict(box=(0, 900, 1350, 2400), fn=_steel))


# 7 lesson: a young fiddler sits on the bank and copies the master
def _lesson(ts, t):
    return (fiddler(250, 1900, 1.35, t - .35, look=(1, 0), **PUPIL) + fiddler(1060, 1740, 1.45, t, flip=True, look=(1, .3))
            + notes(520, 1560, t, 5, "#ffd98a", 150, 420, 1.2) + notes(860, 1400, t, 5, "#9ff0e0", -200, 440, 1.2, seed=3))


SCENES["lesson"] = dict(bg=night(8814) + moon(675, 380, 120) + forest(1640, 8815),
                        mid=stream(1900) + rock(1060, 1790, 1.15) + '<path d="M-20,1900 Q300,1890 520,2060 Q600,2250 520,2420 L-20,2420Z" fill="#213428" stroke="#0d0f15" stroke-width="7"/>'
                            + rock(220, 1950, .9) + lantern(480, 2150, 1.3),
                        fg=front_water(2330, 8816), glow=glow(480, 2100, 360, "#ffd98a", .35), actor=dict(box=(0, 900, 1350, 2400), fn=_lesson))


# 8 dance: back home the fiddle is so good that chairs, table and mug dance
def _chair(x, y, t, ph, s=1.0, flip=False):
    hop = abs(sn(t * 5.2 + ph)) * 120
    rot = sn(t * 5.2 + ph) * 16
    return (f'<g transform="translate({x},{y - hop:.0f}) rotate({rot:.1f}) scale({-s if flip else s},{s})" {OUT} fill="#a86a38">'
            '<rect x="-80" y="-300" width="30" height="300"/><rect x="-60" y="-280" width="30" height="130"/><rect x="-70" y="-290" width="90" height="26"/>'
            '<rect x="-80" y="-150" width="180" height="34"/><rect x="66" y="-122" width="28" height="122"/></g>')


def _dance(ts, t):
    th = abs(sn(t * 5.2 + .8)) * 80
    table = (f'<g transform="translate(700,{2060 - th:.0f}) rotate({sn(t * 5.2 + .8) * 7:.1f})" {OUT}><path d="M-170,0 L-200,190 M170,0 L200,190" fill="none" stroke="#6a4020" stroke-width="30"/>'
             f'<rect x="-230" y="-30" width="460" height="46" fill="#8a542c"/><g transform="translate({sn(t * 7) * 40:.0f},{-30 - abs(sn(t * 9)) * 70:.0f}) rotate({sn(t * 9) * 30:.0f})">'
             '<rect x="-40" y="-100" width="80" height="100" fill="#c9ccd6"/><path d="M40,-80 q44,0 40,30 q0,26 -40,22" fill="none" stroke-width="12"/></g></g>')
    return (fiddler(260, 2230, 1.7, t, pose="stand", skin="#e2c29a", hair="#7a3e1e", shirt="#a8452f", pants="#2a3448", weeds=False, longhair=False, tempo=1.5, look=(1, 0))
            + table + _chair(1130, 2180, t, 0, 1.35, True) + _chair(960, 1700, t, 2.1, .85) + notes(520, 1650, t * 1.6, 7, "#ffd98a", 420, 560, 1.3))


def _room():
    s = '<rect width="1350" height="2400" fill="#4a2e24"/>' + "".join(f'<path d="M0,{y} H1350" fill="none" stroke="#2a180f" stroke-width="8"/>' for y in range(150, 1900, 170))
    s += f'<g {OUT}><rect x="760" y="560" width="400" height="420" fill="#0c1c34"/><path d="M960,560 v420 M760,770 h400" fill="none" stroke-width="16"/></g><circle cx="1060" cy="660" r="46" fill="#ebe6d0"/>'
    s += '<rect x="0" y="1900" width="1350" height="500" fill="#6a4a30" stroke="#0d0f15" stroke-width="8"/>' + "".join(f'<path d="M{x},1900 L{(x - 675) * 1.5 + 675:.0f},2400" fill="none" stroke="#3a2414" stroke-width="7"/>' for x in range(0, 1400, 190))
    s += f'<g {OUT}><rect x="80" y="620" width="300" height="34" fill="#3a2414"/><rect x="120" y="500" width="60" height="120" fill="#5a7a8a"/><circle cx="280" cy="570" r="52" fill="#a85a3a"/></g>'
    return s


SCENES["dance"] = dict(bg=_room(), mid='', fg='', glow=glow(675, 1500, 800, "#ffb45a", .25), actor=dict(box=(0, 1100, 1350, 2400), fn=_dance))


# 9 face: the Näcken looks right at you and smiles
def _face(ts, t):
    z = 4.3 + min(ts, 4) * .22
    body = f'<path d="M545,{760 + 44 * z:.0f} Q250,{760 + 70 * z:.0f} 180,1900 L1170,1900 Q1100,{760 + 70 * z:.0f} 805,{760 + 44 * z:.0f}Z" fill="#d5ddd6" stroke="#0d0f15" stroke-width="16"/>'
    return body + fiddler(675, 760, z, t, pose="face", look=(0, .1 + .1 * sn(t)), eyec="#8ff0ff") + notes(1000, 1900, t, 6, spread=200, rise=640, s=1.8)


SCENES["face"] = dict(bg='<rect width="1350" height="2400" fill="#061822"/>' + glow(675, 800, 1100, "#1f6a6a", .6),
                      mid='', fg=waves(1640, "#0e3040", 8820, 6, 34), glow=glow(675, 760, 600, "#8ff0e0", .12),
                      actor=dict(box=(0, 0, 1350, 2400), fn=_face))
