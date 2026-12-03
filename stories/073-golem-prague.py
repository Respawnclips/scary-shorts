"""Scenes for 073-golem-prague. Animated: the golem (new golem() rig: stand / walk / rage / lie / still) and the rabbi (human rig with beard)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
RAB = dict(coat="#1e2030", pants="#1e2030", skirt="#1e2030", hair="#c8c8c4", beard="#d8d8d2", hat=True, skin="#e2c29a")


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def houses(y, seed, col="#3a3448", lit="#f3c555", x0=-40, x1=1400):
    r = random.Random(seed); s = ''; x = x0
    while x < x1:
        w = r.randint(190, 300); h = r.randint(420, 760)
        s += f'<path d="M{x},{y} V{y - h} L{x + w / 2},{y - h - r.randint(130, 230)} L{x + w},{y - h} V{y}Z" fill="{col}" {OUT}/>'
        s += f'<path d="M{x},{y - h} L{x + w},{y - h}" stroke="#0d0f15" stroke-width="6"/>'
        for yy in range(y - h + 60, y - 160, 170):
            for xx in (x + 36, x + w - 96):
                s += window(xx, yy, 56, 80, lit if r.random() < .4 else "#1a1c2a")
        x += w
    return s


def cobbles(y, col="#3c3a42", seed=3):
    r = random.Random(seed); s = f'<rect x="-20" y="{y}" width="1390" height="{2440 - y}" fill="{col}" {OUT}/>'
    for row, yy in enumerate(range(y + 30, 2400, 62)):
        for x in range(-40 + (row % 2) * 50, 1380, 104):
            s += f'<rect x="{x}" y="{yy}" width="{r.randint(76, 96)}" height="44" rx="20" fill="none" stroke="#1c1a22" stroke-width="5"/>'
    return s


def lamp(x, y):
    return f'<g {OUT} fill="#20242e"><rect x="{x - 10}" y="{y - 600}" width="20" height="600"/><path d="M{x - 44},{y - 600} h88 l-16,-100 h-56Z" fill="#ffd98a"/></g>'


# 1. the giant strides through the lanes
SCENES["street"] = dict(
    bg=sky("#0c1024", "#3c3a60") + stars(7301, 50, 700) + moon(1050, 320, 120) + houses(1750, 7302),
    mid=cobbles(1750), fg=lamp(130, 2420), glow=glow(130, 1760, 320, "#ffd98a", .35),
    actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: golem(300 + ts * 110, 2320, 1.38, t, "walk", look=(1, 0))),
)


# 2. the rabbi shapes him from river mud
def _shape(ts, t):
    mud = golem(860, 2060, 1.15, t, "lie", eyes=0.0, word=False)
    return (f'<g transform="translate(180,0)">{mud}</g>' + human(300, 2300, 1.6, t, "wash", look=(1, 1), **RAB)
            + "".join(f'<circle cx="{470 + sn(t * 5 + k * 2) * 50:.0f}" cy="{2010 + (t * 90 + k * 60) % 130:.0f}" r="{14 - k * 2}" fill="#9a6a4a" {OUT}/>' for k in range(4)))


SCENES["shape"] = dict(
    bg=sky("#0a1024", "#34406a") + stars(7311, 60, 800) + moon(330, 380, 130) + houses(1300, 7312, "#222438") + waves(1330, "#1d3552", 7313, 4, 20),
    mid=ground(1800, "#6a4a34", 7314), fg=grass(2370, "#26382a", 7315, 14), glow='',
    actor=dict(box=(0, 1300, 1350, 2400), fn=_shape),
)


# 3. close-up: the word goes in and the eyes open
def _wake(ts, t):
    e = ease((ts - 1.3) / .8)
    g = golem(675, 2560, 3.0, t, "stand", eyes=e, word=ts > 1.1)
    if ts <= 1.1:
        u = ease(ts / 1.1)
        px, py = 1200 - u * 480, 1320 - u * 345
        g += (f'<g transform="translate({px:.0f},{py:.0f})" {OUT}><path d="M40,30 L460,260 L420,360 L10,90Z" fill="#1e2030"/><circle cx="26" cy="52" r="52" fill="#e2c29a"/>'
              '<rect x="-80" y="-10" width="120" height="52" transform="rotate(14)" fill="#efe6c8"/><path d="M-60,6 h80" stroke="#8a6a2a" stroke-width="8"/></g>')
    return g


SCENES["wake"] = dict(
    bg='<rect width="1350" height="2400" fill="#14101c"/>' + glow(675, 1100, 900, "#6a4a2a", .55) + stars(7321, 30, 600),
    mid='', fg='', glow='', actor=dict(box=(0, 200, 1350, 2400), fn=_wake),
)

# 4. he stands guard in the narrow lane at night
SCENES["guard"] = dict(
    bg=sky("#080c1c", "#2c3258") + stars(7331, 40, 600) + moon(675, 330, 110) + houses(1800, 7332, "#2c2a40"),
    mid=cobbles(1800),
    fg=f'<g {OUT}><path d="M-20,-20 H150 L190,2420 H-20Z" fill="#1c1a28"/><path d="M1370,-20 H1200 L1160,2420 H1370Z" fill="#1c1a28"/></g>' + lamp(1110, 2420),
    glow=glow(1110, 1760, 340, "#ffd98a", .35),
    actor=dict(box=(150, 900, 1200, 2400), fn=lambda ts, t: golem(640, 2330, 1.38, t, "stand", look=(sn(t * .9), 0))),
)


# 5. Friday: the rabbi takes the word out and the giant rests
def room(seed):
    s = '<rect width="1350" height="2400" fill="#4a3a34"/>'
    for x in range(0, 1350, 225):
        s += f'<path d="M{x},0 V1850" stroke="#2c201c" stroke-width="6"/>'
    s += f'<path d="M130,1100 V760 Q300,560 470,760 V1100Z" fill="#1d2a48" {OUT}/><path d="M300,660 V1100 M130,880 H470" {OUT} fill="none"/><circle cx="380" cy="780" r="44" fill="#ebe6d0"/>'
    for x in (760, 880):
        s += f'<g {OUT}><rect x="{x}" y="940" width="36" height="170" fill="#e8e0c8"/><path d="M{x + 18},940 q-26,-36 0,-80 q26,44 0,80Z" fill="#ffc04a"/></g>'
    s += f'<rect x="700" y="1110" width="280" height="34" fill="#6a4a2a" {OUT}/>'
    return s + f'<rect x="-20" y="1850" width="1390" height="580" fill="#3a2a22" {OUT}/>'


def _rest(ts, t):
    out = ts > 1.4
    g = golem(850, 2240, 1.45, t, "still" if out else "stand", eyes=1 - ease((ts - 1.4) / .7), word=not out, look=(-1, 0))
    r = human(300, 2240, 1.75, t, "reach", look=(1, -1), **RAB)
    if out:
        r += f'<g transform="translate(735,1645)" {OUT}><rect x="-30" y="-12" width="60" height="26" fill="#efe6c8"/><path d="M-18,1 h36" stroke="#8a6a2a" stroke-width="5"/></g>'
    return g + r


SCENES["rest"] = dict(bg=room(7341), mid='', fg='', glow=glow(840, 900, 420, "#ffc04a", .4),
                      actor=dict(box=(0, 1000, 1350, 2400), fn=_rest))


# 6. the forgotten Friday: the golem goes wild
def _rage(ts, t):
    deb = "".join(f'<g transform="translate({(140 + k * 233 + t * 60 * (-1) ** k) % 1300:.0f},{900 + (t * (300 + k * 40) + k * 217) % 1200:.0f}) rotate({t * 200 + k * 50:.0f})" {OUT}>'
                  '<rect x="-34" y="-16" width="68" height="32" fill="#8a4a34"/></g>' for k in range(6))
    return golem(680 + sn(t * 2) * 60, 2320, 1.35, t, "rage", look=(sn(t * 3), 0)) + deb + human(260, 2350, 1.1, t, "run", flip=True, coat="#5a6a4a", look=(1, 0))


SCENES["rage"] = dict(
    bg=sky("#1a0c1c", "#6a3a4a") + clouds(7351, "#1c0e1c") + houses(1800, 7352, "#3a2a3c"),
    mid=cobbles(1800) + f'<g {OUT} fill="#6a4a2a"><path d="M900,2150 l260,-60 20,40 -260,70Z M1050,2200 l90,-150 40,20 -80,160Z"/><circle cx="1130" cy="2240" r="70" fill="#3a2a1e"/></g>',
    fg='', glow='', actor=dict(box=(0, 750, 1350, 2400), fn=_rage),
)


# 7. in the attic the clay giant lies still under cobwebs
def attic():
    s = '<rect width="1350" height="2400" fill="#1c1410"/>'
    s += f'<path d="M-20,1250 L675,380 L1370,1250 V1900 H-20Z" fill="#3a2c22" {OUT}/>'
    s += f'<g stroke="#241a12" stroke-width="46" fill="none"><path d="M-20,1250 L675,380 L1370,1250 M200,980 H1150 M675,380 V980"/></g>'
    s += f'<circle cx="675" cy="750" r="120" fill="#1d2a48" {OUT}/><path d="M675,630 V870 M555,750 H795" {OUT} fill="none"/>'
    s += f'<rect x="-20" y="1900" width="1390" height="520" fill="#4a3424" {OUT}/>' + "".join(f'<path d="M{x},1900 L{x * 1.4 - 270},2420" stroke="#241a12" stroke-width="6" fill="none"/>' for x in range(80, 1350, 190))
    for x, y, d in ((0, 1180, 1), (1350, 1180, -1)):
        s += f'<g stroke="#c8ccd8" stroke-width="3" fill="none" opacity=".6"><path d="M{x},{y} l{d * 330},40 M{x},{y} l{d * 270},230 M{x},{y} l{d * 80},330 M{x + d * 220},{y + 27} Q{x + d * 140},{y + 100} {x + d * 55},{y + 225}"/></g>'
    return s


SCENES["attic"] = dict(
    bg=attic() + f'<path d="M675,800 L360,2300 L1050,2300Z" fill="#9fc8ff" opacity=".12"/>',
    mid='', fg=f'<g {OUT} fill="#6a4a2a"><rect x="40" y="2150" width="240" height="190"/><rect x="1080" y="2200" width="230" height="170"/></g>', glow='',
    actor=dict(box=(0, 1400, 1350, 2400), fn=lambda ts, t: golem(1100, 1900, 1.45, t, "lie", eyes=.35 * max(0, sn((ts - 2.0) * 2.5)) if ts > 2.0 else 0.0, word=False)),
)
