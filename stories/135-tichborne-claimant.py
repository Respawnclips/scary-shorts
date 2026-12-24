"""Scenes for 135-tichborne-claimant (England and Australia, 1854-1874: the Tichborne Claimant).
Animated: young Roger waving from the quay, Lady Tichborne (human rig, writes adverts, hugs), the heavy claimant (human rig, widened), crowds and the prisoner."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def wide(svg, x, k=1.4):
    return f'<g transform="translate({x},0) scale({k},1) translate({-x},0)">{svg}</g>'


def parlor(night=True):
    wall = "#4a2f3a"
    o = f'<rect width="1350" height="2400" fill="{wall}"/>'
    o += "".join(f'<rect x="{x}" y="0" width="70" height="1850" fill="#5a3a46" stroke="#0d0f15" stroke-width="5"/>' for x in (40, 640, 1240))
    o += f'<rect y="1850" width="1350" height="550" fill="#3a2a22" {OUT}/><path d="M0,1850 H1350" stroke="#0d0f15" stroke-width="8"/>'
    o += window(820, 560, 340, 560, "#243a5a" if night else "#9ab8d8")
    o += f'<path d="M780,540 Q850,700 790,1140 M1200,540 Q1130,700 1190,1140" fill="#7a2a3a" stroke="#0d0f15" stroke-width="6"/>'
    o += f'<rect x="150" y="900" width="320" height="420" fill="#2a1c20" {OUT}/><path d="M200,950 h220 v320 h-220z" fill="#f3a845" opacity=".55"/>'
    return o


def desk(x, y):
    return f'<g {OUT}><rect x="{x}" y="{y}" width="520" height="40" fill="#6a4a30"/><rect x="{x + 30}" y="{y + 40}" width="40" height="280" fill="#5a3a24"/><rect x="{x + 450}" y="{y + 40}" width="40" height="280" fill="#5a3a24"/></g>'


# 1. Roger waves goodbye on the quay; the ship sails away into a storm
def _quay(ts, t):
    o = human(230, 2150, 1.7, t, "wave", coat="#2c4a78", pants="#2a2a34", hat=True, hair="#3a2a1c", look=(1, -.1), expr="grin")
    o += ship(900 + ts * 55, 1930, .7, hull="#4a3a2e", lean=2 + ts * 1.5 + 2 * sn(t * 1.2))
    return o


SCENES["quay"] = dict(bg=sky("#1a2a4a", "#a8806a") + clouds(4, "#10162a", 7, 800, .75) + glow(1000, 1300, 500, "#ffcf90", .25), mid=waves(1960, "#26405c", seed=3, rows=7, hi=28),
                      fg=f'<rect x="-20" y="2200" width="720" height="260" fill="#6a4a30" {OUT}/><path d="M0,2300 H700 M120,2200 v260 M300,2200 v260 M480,2200 v260" stroke="#0d0f15" stroke-width="5" fill="none"/>', glow="",
                      actor=dict(box=(0, 1000, 1350, 2300), fn=_quay))


# 2. Lady Tichborne writes adverts; pages fly away
def _lady(ts, t):
    mode = "reach" if ts > 1.6 else "stand"
    o = human(420, 2330, 1.75, t, mode, coat="#3a2a4a", pants="#3a2a4a", skirt="#3a2a4a", hair="#bdb8c0", longhair=True, hat=True, look=(1, .2), expr="calm")
    for i in range(6):
        u = cl((ts - 1.8) / 2.6 - i * .09)
        if u <= 0:
            continue
        o += f'<g transform="translate({560 + u * 700:.0f},{1700 - u * 600 + 40 * sn(i + ts * 3):.0f}) rotate({u * 90 + 12 * sn(ts * 4 + i):.0f})" opacity="{1 - u * .6:.2f}"><rect x="-60" y="-80" width="120" height="160" fill="#efe6cc" {OUT}/><path d="M-40,-50 h80 M-40,-22 h80 M-40,6 h60 M-40,34 h70" stroke="#3a3a3a" stroke-width="5"/></g>'
    return o


SCENES["lady"] = dict(bg=parlor(), mid=desk(600, 1980), fg="", glow=glow(310, 1160, 420, "#f3a845", .25), actor=dict(box=(0, 900, 1350, 2400), fn=_lady))


# 3. a butcher in Wagga Wagga, Australia, answers
def gum(x, y, h, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-26,0 Q-18,{-h * .5} -40,{-h} L40,{-h} Q18,{-h * .5} 28,0Z" fill="#c8b8a0"/>'
            f'<ellipse cx="-70" cy="{-h - 60}" rx="150" ry="60" fill="#5a7a4a"/><ellipse cx="80" cy="{-h - 90}" rx="170" ry="64" fill="#6a8a54"/></g>')


def _claim(ts, t):
    return wide(human(560, 2300, 1.7, t, "wave", coat="#e8e0d0", pants="#4a4036", shirt="#e8e0d0", skin="#d8a880", hair="#3a2a1c", mustache="#3a2a1c", look=(-1, .2), expr="grin", flip=True), 560, 1.5)


SCENES["wagga"] = dict(bg=sky("#d8884a", "#f6d49a") + glow(1050, 640, 400, "#fff0b0", .55) + f'<circle cx="1050" cy="640" r="120" fill="#fff4c0" {OUT}/>' + gum(180, 1750, 420, 1.1) + gum(1180, 1800, 360, 1.0),
                      mid=ground(1850, "#a8784a") + f'<g {OUT}><rect x="720" y="1500" width="620" height="520" fill="#8a6a44"/><path d="M700,1500 L1030,1380 L1360,1500Z" fill="#5a4a3a"/><rect x="800" y="1560" width="460" height="90" fill="#efe6cc"/></g>'
                      + '<text x="1030" y="1628" font-family="DejaVu Sans" font-weight="bold" font-size="64" text-anchor="middle" fill="#7a1a1a">BUTCHER</text>',
                      fg="", glow="", actor=dict(box=(100, 1400, 1100, 2400), fn=_claim))


# 4. Lady Tichborne hugs him
def _hug(ts, t):
    k = ease(ts / 1.5)
    o = human(500 + 70 * k, 2330, 1.75, t, "reach", coat="#3a2a4a", pants="#3a2a4a", skirt="#3a2a4a", hair="#bdb8c0", longhair=True, hat=True, look=(1, 0), expr="shocked")
    o += wide(human(900 - 70 * k, 2320, 1.7, t + .8, "reach", coat="#e8e0d0", pants="#4a4036", shirt="#e8e0d0", skin="#d8a880", hair="#3a2a1c", mustache="#3a2a1c", flip=True, look=(-1, 0), expr="calm"), 900 - 70 * k, 1.5)
    return o


SCENES["hug"] = dict(bg=parlor(False), mid=desk(60, 1990), fg="", glow=glow(700, 1700, 700, "#ffd890", .22), actor=dict(box=(100, 800, 1350, 2400), fn=_hug))


# 5. the court: years of trial
def _court(ts, t):
    o = wide(human(860, 2330, 1.7, t, "scared", coat="#e8e0d0", pants="#4a4036", shirt="#e8e0d0", skin="#d8a880", hair="#3a2a1c", mustache="#3a2a1c", look=(-1, -.4), expr="scared"), 860, 1.5)
    return o


def _jury():
    o = ""
    for i in range(6):
        o += person(150 + i * 190, 1650, .75, coat=["#4a3a44", "#3a4a54", "#54463a"][i % 3])
    return o


SCENES["court"] = dict(bg='<rect width="1350" height="2400" fill="#2a2430"/>' + bench_court(1500) + person(670, 1330, 1.3, coat="#8a1c1c", hat=False) + _jury(), mid=f'<rect x="-20" y="1700" width="1400" height="60" fill="#4a3322" {OUT}/>',
                       fg=f'<rect x="560" y="2150" width="700" height="300" fill="#5a3f2c" {OUT}/><rect x="540" y="2130" width="740" height="40" fill="#4a3322" {OUT}/>', glow="",
                       actor=dict(box=(300, 1300, 1350, 2400), fn=_court))


# 6. prison
def _cell(ts, t):
    return wide(human(640, 2300, 1.7, t, "stand", coat="#8a8a8a", pants="#7a7a7a", shirt="#8a8a8a", skin="#d8a880", hair="#3a2a1c", mustache="#3a2a1c", look=(sn(t * .5), .5), expr="calm"), 640, 1.5)


SCENES["cell"] = dict(bg='<rect width="1350" height="2400" fill="#3a3a40"/>' + "".join(f'<path d="M0,{150 + i * 190} H1350" stroke="#0d0f15" stroke-width="6" opacity=".5"/>' for i in range(12)) + window(480, 560, 360, 440, "#31405a"),
                     mid='<rect y="2200" width="1350" height="200" fill="#2a2a30" stroke="#0d0f15" stroke-width="6"/>', fg="".join(f'<rect x="{x}" y="500" width="30" height="1900" fill="#1a1a22" {OUT}/>' for x in range(60, 1350, 230)) + '<rect y="1100" width="1350" height="36" fill="#1a1a22" stroke="#0d0f15" stroke-width="5"/>', glow=glow(660, 780, 450, "#c8d8f0", .2), actor=dict(box=(100, 1300, 1350, 2400), fn=_cell))


# 7. crowds still cheer him
def _cheer(ts, t):
    o = ""
    for i, x in enumerate((130, 330, 1020, 1230)):
        o += human(x, 2350 + (i % 2) * 20, 1.25, t + i * .5, "cheer", coat=["#6a3a3a", "#3a4a6a", "#4a6a3a", "#6a5a3a"][i], pants="#2a2a34", hat=i % 2 == 0, hair="#2a2018", flip=i < 2, expr="grin")
    o += wide(human(675, 1950, 1.7, t, "wave", coat="#e8e0d0", pants="#4a4036", shirt="#e8e0d0", skin="#d8a880", hair="#3a2a1c", mustache="#3a2a1c", look=(0, -.1), expr="grin"), 675, 1.5)
    return o


SCENES["cheer"] = dict(bg=sky("#2a3050", "#c8906a") + hotel(300, 1700, 1.2, rows=5, cols=4) + hotel(1100, 1760, 1.1, rows=5, cols=4, seed=5), mid=ground(2000, "#3a3228") + f'<rect x="380" y="1960" width="590" height="400" fill="#6a4a30" {OUT}/>',
                       fg="", glow=glow(675, 1500, 700, "#ffd890", .18), actor=dict(box=(0, 1000, 1350, 2400), fn=_cheer))
