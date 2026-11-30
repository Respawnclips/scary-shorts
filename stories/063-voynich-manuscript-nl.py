"""Scenes for 063-voynich-manuscript-nl (undeciphered book). Animated: scholar, emperor, dealer Voynich, codebreakers (human rig), the manuscript pages and star wheel."""
import math
from toon import *

SCENES = {}
sn = math.sin
SCHOLAR = dict(coat="#4a3a5a", pants="#2a2a34", hair="#9a9aa0", skin="#e2c29a", longhair=True)
EMPEROR = dict(coat="#6a2a5a", pants="#3a2a3a", hair="#5a3a22", skin="#e2c29a", hat=True)
MERCHANT = dict(coat="#3a4a3a", pants="#2a2a30", hair="#2a2018", skin="#d8b08a")
VOYNICH = dict(coat="#2a3a4a", pants="#22252d", hair="#14141a", skin="#e2c29a", hat=True)
CODER = [dict(coat="#6a3a2a", pants="#2a2a34", hair="#14141a", skin="#d8b08a"), dict(coat="#2a5a5a", pants="#22252d", hair="#8a8a90", skin="#e2c29a", longhair=True), dict(coat="#5a5a2a", pants="#2a2a34", hair="#7a4a2a", skin="#e2c29a")]


def room(wall="#2a2030", floor="#241a1e"):
    return (f'<rect width="1350" height="2400" fill="{wall}"/>' + "".join(f'<path d="M{x},0 V1900" stroke="#0d0f15" stroke-width="4" opacity=".3"/>' for x in range(0, 1350, 150))
            + f'<rect y="1900" width="1350" height="520" fill="{floor}" stroke="#0d0f15" stroke-width="6"/>')


def shelf(x, y, w=420, h=900, seed=1):
    r = random.Random(seed); g = f'<g {OUT}><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4a3426"/>'
    for row in range(5):
        yy = y + 40 + row * (h - 60) / 5; bx = x + 20
        while bx < x + w - 50:
            bw = r.randint(26, 50); bh = r.randint(110, 150)
            g += f'<rect x="{bx}" y="{yy + 150 - bh}" width="{bw}" height="{bh}" fill="{r.choice(["#7a2a2a", "#2a4a6a", "#5a4a2a", "#3a5a3a", "#6a3a5a"])}"/>'
            bx += bw + 4
        g += f'<rect x="{x}" y="{yy + 150}" width="{w}" height="14" fill="#2a1c14"/>'
    return g + '</g>'


def desk(x, y, w=900):
    return (f'<g {OUT}><rect x="{x}" y="{y}" width="{w}" height="46" fill="#7a5a3a"/><rect x="{x + 40}" y="{y + 46}" width="46" height="260" fill="#5a4028"/>'
            f'<rect x="{x + w - 86}" y="{y + 46}" width="46" height="260" fill="#5a4028"/></g>')


def book_closed(x, y, s=1.0, glowc=None):
    g = glow(x, y - 40 * s, 360 * s, glowc, .5) if glowc else ''
    return g + (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-130" y="-60" width="260" height="60" fill="#d9c79a"/><rect x="-136" y="-84" width="272" height="30" rx="6" fill="#6a4a2a"/>'
                f'<circle cx="0" cy="-70" r="14" fill="#c8a050"/></g>')


def candle_(x, y, t, s=1.0):
    fl = sn(t * 11) * 4
    return (glow(x, y - 90 * s, 380 * s, "#ffb860", .4)
            + f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-18" y="-80" width="36" height="80" fill="#efe6c8"/>'
              f'<path d="M0,-84 Q-22,-120 0,-160 Q22,-120 0,-84Z" fill="#f3b640" transform="translate({fl:.1f},0)" stroke-width="4"/></g>')

def arch_(x):
    return (f'<g {OUT}><path d="M{x - 160},1900 V1000 Q{x},800 {x + 160},1000 V1900Z" fill="#1a1612"/><path d="M{x - 200},1900 V1000 Q{x},700 {x + 200},1000 V1900" fill="none" stroke="#7a6a58" stroke-width="40"/></g>')

def trunk_(x, y, t):
    return (glow(x, y - 70, 300, "#9affd0", .4 + .1 * sn(t * 2))
            + f'<g transform="translate({x},{y})" {OUT}><rect x="-150" y="-140" width="300" height="140" fill="#5a3a22"/><path d="M-150,-140 Q0,-220 150,-140Z" fill="#6a4a2c"/>'
              f'<path d="M-150,-70 H150 M-50,-140 V0 M50,-140 V0" stroke="#2a1c14" stroke-width="8"/><rect x="-20" y="-100" width="40" height="46" fill="#c8a050"/></g>')


# 1. a scholar discovers the book on his desk (closed, glowing a little)
SCENES["library"] = dict(
    bg=room() + shelf(40, 500, 440, 1300, 6301) + shelf(870, 500, 440, 1300, 6302),
    mid=window(560, 560, 230, 330, "#1a2444") + desk(300, 1750, 780),
    fg='', glow=glow(675, 1650, 700, "#ffb860", .22),
    actor=dict(box=(0, 700, 1350, 2400), fn=lambda ts, t: (
        book_closed(690, 1750, 1.2, "#9affd0") + human(420, 2330, 1.3, t, "reach", expr="shocked", look=(1, .6), **SCHOLAR)
        + candle_(930, 1750, t))),
)




# 2. close-up of the open pages: strange plants
SCENES["plants"] = dict(
    bg='<rect width="1350" height="2400" fill="#2a2018"/>' + glow(675, 1200, 900, "#ffd890", .25),
    mid=f'<g {OUT}><rect x="60" y="500" width="1230" height="1500" rx="20" fill="#4a3220"/></g>',
    fg='', glow='',
    actor=dict(box=(0, 400, 1350, 2100), fn=lambda ts, t: (
        voynich_page(360, 1250, 520, 1380, 6311 + int(ts * 1.2), None, -2 + sn(t * 1.3) * 1.2).replace('width="520"', 'width="520"')
        + voynich_page(990, 1250, 520, 1380, 6317 + int(ts * 1.2), None, 2 + sn(t * 1.1) * 1.2))),
)

# 3. star charts and circles: a star wheel slowly turns
SCENES["stars"] = dict(
    bg=sky("#0a1030", "#2a3a60") + stars(6321, 70, 1800),
    mid='',
    fg='', glow=glow(675, 1200, 800, "#9aa8ff", .2),
    actor=dict(box=(0, 500, 1350, 1900), fn=lambda ts, t: (
        star_wheel(675, 1200, 500, t) + star_wheel(260, 1750, 170, -t * 1.4) + star_wheel(1100, 700, 150, t * 1.6))),
)

# 4. an emperor in Prague pays a fortune (castle, gold)
def castle(x, y, s=1.0, lit="#f3c555"):
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-420" y="-340" width="840" height="340" fill="#6a6470"/>'
    for tx in (-420, 330):
        g += f'<rect x="{tx - 40}" y="-620" width="130" height="620" fill="#5a5460"/><path d="M{tx - 60},-620 L{tx + 25},-780 L{tx + 110},-620Z" fill="#3a2a3a"/>'
    g += f'<rect x="-120" y="-520" width="240" height="520" fill="#5a5460"/><path d="M-150,-520 L0,-720 L150,-520Z" fill="#3a2a3a"/>'
    for wx in (-300, -200, 200, 300):
        g += f'<rect x="{wx - 24}" y="-250" width="48" height="80" rx="20" fill="{lit}"/>'
    return g + f'<path d="M-60,0 V-120 Q0,-170 60,-120 V0Z" fill="#2a1c14"/></g>'


def gold_chest(x, y, s=1.0, t=0.0):
    return (glow(x, y - 100 * s, 300 * s, "#ffd860", .5 + .1 * sn(t * 3))
            + f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-140" y="-120" width="280" height="120" fill="#6a4a2a"/><path d="M-140,-120 Q0,-210 140,-120Z" fill="#7a5a3a"/>'
              f'<rect x="-14" y="-130" width="28" height="40" fill="#d8b43a"/>'
              + "".join(f'<circle cx="{-90 + k * 36}" cy="-122" r="14" fill="#f0c840" stroke-width="3"/>' for k in range(6)) + '</g>')


SCENES["prague"] = dict(
    bg=sky("#2a2040", "#c8905a") + glow(300, 1500, 700, "#ffb070", .3),
    mid=castle(675, 1900, 1.2) + ground(1900, "#4a4038", 6331),
    fg='', glow='',
    actor=dict(box=(0, 1200, 1350, 2400), fn=lambda ts, t: (
        gold_chest(300, 2330, 1.0, t)
        + human(680, 2330, 1.3, t, "reach", expr="grin", look=(1, 0), **EMPEROR)
        + human(1040, 2320, 1.2, t, "bow" if ts > 2 else "stand", expr="calm", flip=True, look=(-1, 0), **MERCHANT))),
)

# 5. 1912: Wilfrid Voynich finds the book in a villa (lantern, old chest)
SCENES["villa"] = dict(
    bg=room("#3a3028", "#2a2018"),
    mid=window(150, 500, 280, 380, "#1a2848") + arch_(1000) + '',
    fg='', glow=glow(700, 1900, 800, "#ffb860", .18),
    actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: (
        trunk_(950, 2290, t) + human(min(520, 300 + ts * 90), 2330, 1.3, t, "walk" if ts < 2.5 else "reach", expr="shocked" if ts > 2.5 else "calm", look=(1, .4), hold="lantern" if ts < 2.5 else None, **VOYNICH))),
)






# 6. codebreakers bent over papers, baffled
SCENES["codebreakers"] = dict(
    bg=room("#26303a", "#1c2229") + shelf(880, 500, 440, 1200, 6361),
    mid=window(150, 560, 250, 340, "#1a2848") + desk(200, 1850, 900),
    fg='', glow=glow(650, 1700, 800, "#c8e0ff", .15),
    actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: (
        human(330, 2400, 1.1, t, "scared", expr="shocked", look=(1, 0), **CODER[0])
        + human(700, 2400, 1.15, t, "stand", expr="scared", look=(0, 1), **CODER[1])
        + human(1030, 2400, 1.1, t, "reach", expr="shocked", look=(-1, 0), flip=True, **CODER[2])
        + "".join(f'<rect x="{300 + k * 150}" y="{1790 + sn(t * 2 + k) * 6:.0f}" width="110" height="50" fill="#efe6c8" stroke="#0d0f15" stroke-width="4"/>' for k in range(5)))),
)

# 7. end: the manuscript page glows, scholar stares, question mark floats
SCENES["end"] = dict(
    bg='<rect width="1350" height="2400" fill="#0a0c14"/>' + stars(6371, 40, 1200),
    mid='', fg='', glow=glow(675, 1200, 900, "#9affd0", .22),
    actor=dict(box=(0, 400, 1350, 2400), fn=lambda ts, t: (
        voynich_page(675, 1250, 760, 1000, 6372, "#9affd0", sn(t * 1.2) * 2)
        + f'<text x="{675 + sn(t * 1.5) * 20:.0f}" y="{700 + sn(t * 2) * 12:.0f}" font-size="260" font-weight="bold" fill="#9affd0" stroke="#0d0f15" stroke-width="10" text-anchor="middle" font-family="DejaVu Sans" opacity=".9">?</text>'
        + human(1130, 2400, .7, t, "stand", expr="calm", look=(-1, -.4), flip=True, **SCHOLAR))),
)
