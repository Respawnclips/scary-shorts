"""Scenes for 087-poe-toaster (Baltimore). Animated: the midnight visitor (new toaster() rig), a raven (raven()), hidden watchers (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
W1 = dict(coat="#7a4a2e", pants="#22252d", hair="#3a2a1a", hat=True)
W2 = dict(coat="#2f5a72", pants="#22252d", hair="#6a4a2a", longhair=True)


def night(seed):
    return sky("#080d20", "#3a4468") + stars(seed, 45, 800)


def city(y, seed, col="#161c30"):
    return cairo_city(y, .8, seed, col, shapes=False)


def hall(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-330" y="-520" width="660" height="520" fill="#6a3a34"/><path d="M-350,-520 L0,-760 L350,-520Z" fill="#33262c"/>'
    g += '<rect x="-80" y="-960" width="160" height="300" fill="#6a3a34"/><path d="M-100,-960 L0,-1130 L100,-960Z" fill="#33262c"/>'
    for wx in (-250, -90, 80, 240):
        g += f'<path d="M{wx - 40},-190 V-370 Q{wx},-440 {wx + 40},-370 V-190Z" fill="#232a44"/>'
    return g + '</g>'


def poegrave(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-200" y="-44" width="400" height="60" fill="#6a7080"/>'
            '<path d="M-150,-44 V-420 Q-150,-500 -90,-500 Q-60,-580 0,-580 Q60,-580 90,-500 Q150,-500 150,-420 V-44Z" fill="#b8bcc8"/>'
            '<path d="M-118,-70 V-400 Q-118,-462 0,-470 Q118,-462 118,-400 V-70Z" fill="none" stroke="#7a8090" stroke-width="6"/>'
            '<circle cx="0" cy="-500" r="34" fill="#8a909e"/>'
            '<text x="0" y="-300" font-size="104" font-weight="bold" fill="#3a3e4c" stroke="none" text-anchor="middle" font-family="DejaVu Sans">POE</text>'
            '<path d="M-70,-250 h140 M-60,-200 h120 M-74,-150 h148" fill="none" stroke="#6a7080" stroke-width="9"/>'
            '<path d="M-92,-596 Q0,-630 92,-596" fill="none" stroke="#e8eef8" stroke-width="16" opacity=".0"/></g>')


def stones():
    return gravestone(150, 1840, 1.0) + gravestone(1180, 1880, 1.25) + gravestone(330, 1790, .7) + gravestone(1030, 1780, .7)


def railing(y, h=520, step=150, col="#14161f", x0=20, x1=1400):
    s = f'<g {OUT} fill="{col}">'
    for x in range(x0, x1, step):
        s += f'<rect x="{x - 11}" y="{y - h}" width="22" height="{h}"/><path d="M{x - 26},{y - h} L{x},{y - h - 66} L{x + 26},{y - h}Z"/>'
    return s + f'<rect x="-20" y="{y - h + 40}" width="1390" height="24"/><rect x="-20" y="{y - 90}" width="1390" height="24"/></g>'


def snowfall(t):
    return snow_particles(t, 60, 8701, 150, -60, op=.7)


# 0-1 arrive: the visitor walks in through the old burying ground
def _arrive(ts, t):
    stop = 600
    x = min(stop, 90 + ts * 170)
    return toaster(x, 2220, 1.55, t, "walk" if x < stop else "stand", look=(1, 0)) + raven(980, 1346, .9, t, True) + snowfall(t)


SCENES["arrive"] = dict(bg=night(8702) + moon(230, 320, 90) + city(1400, 8703) + hall(520, 1650, .95) + snow(1620, "#9aa8c4"),
                        mid=stones() + poegrave(980, 1930, .98), fg=railing(2440, 210, 170),
                        glow=glow(600, 2000, 460, "#ffd98a", .12), actor=dict(box=(0, 700, 1350, 2300), fn=_arrive))


# 2 look: close-up of hat, white scarf and silver cane
def _look(ts, t):
    face = toaster(610, 860, 3.1, t, "face", look=(sn(t * .9), .1))
    cane = (f'<g transform="translate(1050,{1640 + sn(t * 1.5) * 14:.0f}) rotate({14 + sn(t * 1.1) * 4:.1f})" {OUT}><rect x="-18" y="-40" width="36" height="600" rx="12" fill="#4a3426"/>'
            '<circle cx="0" cy="-66" r="52" fill="#dfe6f0"/><path d="M-30,-84 q14,-20 36,-16" fill="none" stroke="#fff" stroke-width="9"/>'
            '<rect x="-24" y="-24" width="48" height="40" fill="#b8c2d2"/><ellipse cx="0" cy="20" rx="62" ry="46" fill="#eef0f2"/></g>')
    body = '<path d="M215,1450 L1005,1450 L1110,2420 L110,2420Z" fill="#15161f" stroke="#0d0f15" stroke-width="16"/><path d="M590,1480 V2420" fill="none" stroke="#3a3d52" stroke-width="14"/>'
    return body + face + cane + snow_particles(t, 40, 8704, 130, -50, op=.6)


SCENES["look"] = dict(bg=night(8705) + moon(1080, 360, 150) + treeline(1900, "#141a2c", 8706, 400, 900), mid='', fg='',
                      glow=glow(1050, 1600, 260, "#dfe6ff", .25), actor=dict(box=(0, 150, 1350, 2400), fn=_look))


# 3-4 toast: he kneels, raises a glass, then lays three roses and leaves the bottle
def _toast(ts, t):
    placed = ts > 3.4
    out = toaster(330, 2210, 1.75, t, "place" if placed and ts < 5.0 else "kneel" if placed else "toast", look=(1, .3 if placed else -.2))
    if ts > 5.0:
        out += bottle(720, 2190, 1.5) + rose(870, 2150, 1.35, -70) + rose(900, 2200, 1.35, -95) + rose(860, 2250, 1.35, -112)
    else:
        out += bottle(720, 2190, 1.5)
    return out + snow_particles(t, 40, 8707, 130, -50, op=.6)


SCENES["toast"] = dict(bg=night(8708) + moon(220, 340, 80) + hall(360, 1560, .7) + snow(1640, "#97a4c0"),
                       mid=poegrave(960, 2000, 1.45) + gravestone(120, 1760, .8), fg='',
                       glow=glow(640, 2000, 420, "#ffcf80", .2), actor=dict(box=(0, 1100, 1350, 2400), fn=_toast))


# 5-6 watch: two watchers shiver behind a wall while the visitor kneels beyond the railing
def _watch(ts, t):
    far = toaster(940, 1650, .78, t, "walk" if ts > 4 else "kneel", flip=True, look=(1, 0))
    if ts > 4:
        far = toaster(940 + (ts - 4) * 110, 1650, .78, t, "walk", look=(1, 0))
    return (far + human(280, 2420, 2.2, t, "stand", expr="shocked", look=(1, -.6), **W1)
            + human(590, 2480, 2.0, t + 1.3, "scared" if ts < 1.5 else "stand", expr="shocked", look=(1, -.8), **W2)
            + snow_particles(t, 40, 8709, 130, -50, op=.6))


SCENES["watch"] = dict(bg=night(8710) + moon(1100, 300, 70) + city(1250, 8711) + snow(1480, "#8e9cba") + poegrave(1100, 1670, .5) + gravestone(760, 1620, .5) + gravestone(180, 1600, .6),
                       mid='', fg='<path d="M-20,2130 L860,2130 L900,2420 L-20,2420Z" fill="#4a3434" stroke="#0d0f15" stroke-width="8"/>'
                       '<path d="M-20,2230 H875 M-20,2330 H890 M200,2130 v100 M520,2130 v100 M340,2230 v100 M700,2230 v100 M180,2330 v90 M600,2330 v90" fill="none" stroke="#0d0f15" stroke-width="6"/>'
                       '<rect x="-20" y="2100" width="910" height="40" fill="#cfd9e6" stroke="#0d0f15" stroke-width="6"/>',
                       glow=glow(940, 1550, 280, "#ffd98a", .25), actor=dict(box=(0, 1150, 1350, 2400), fn=_watch))


# 7 note: a note lies on the grave; a new, younger visitor takes over
def _note(ts, t):
    k = cl(ts / 2.2)
    x = -80 + 460 * k
    paper = (f'<g transform="translate(690,{2100 + sn(t * 2) * 6:.0f}) rotate({-7 + sn(t * 1.4) * 3:.1f})" {OUT}><rect x="-130" y="-170" width="260" height="320" fill="#efe6c8"/>'
             '<path d="M-90,-120 h170 M-90,-76 h140 M-90,-32 h165 M-90,12 h120 M-90,56 h150 M-40,100 h120" fill="none" stroke="#3a2a18" stroke-width="8"/></g>')
    ghost_ = toaster(1130, 2060, 1.2, t + 2, "walk", alpha=max(0.0, .6 - ts * .17))
    return ghost_ + toaster(x, 2250, 1.5, t, "walk" if k < 1 else "stand", look=(1, .5)) + paper + snow_particles(t, 40, 8712, 130, -50, op=.6)


SCENES["note"] = dict(bg=night(8713) + moon(260, 330, 90) + treeline(1620, "#141a2c", 8714, 300, 620) + snow(1640, "#97a4c0"),
                      mid=poegrave(900, 1980, 1.1) + rose(740, 1900, 1.1, -80) + rose(1110, 1930, 1.1, 75), fg='',
                      glow=glow(690, 2100, 330, "#ffe9b0", .3), actor=dict(box=(0, 1200, 1350, 2400), fn=_note))


# 8-9 empty: years later, the watchers wait and nobody comes; only the raven
def _empty(ts, t):
    return (raven(640, 1410 - 4, 1.35, t) + human(280, 2300, 1.8, t, "stand", expr="sad", look=(1, -.3), **W1)
            + human(1075, 2320, 1.7, t + 1.7, "stand", flip=True, expr="sad" if ts < 3 else "shocked", look=(1, -.5), **W2)
            + snow_particles(t, 70, 8715, 170, -90, op=.8))


SCENES["empty"] = dict(bg=sky("#0c1020", "#566078") + clouds(8716, "#1a2034", 7, 700) + hall(320, 1650, .7) + hall(1150, 1620, .55) + snow(1660, "#a8b4cc"),
                       mid=poegrave(640, 2090, 1.18) + gravestone(220, 1790, .6) + gravestone(1050, 1800, .6)
                       + '<path d="M470,2130 q60,-26 130,-4 M700,2150 q70,6 120,-18" fill="none" stroke="#5a2a2e" stroke-width="12"/><circle cx="470" cy="2130" r="18" fill="#5a1e26" stroke="#0d0f15" stroke-width="5"/><circle cx="828" cy="2130" r="18" fill="#5a1e26" stroke="#0d0f15" stroke-width="5"/>',
                       fg='', glow=glow(640, 1330, 330, "#e0ecff", .45), actor=dict(box=(0, 1100, 1350, 2400), fn=_empty))
