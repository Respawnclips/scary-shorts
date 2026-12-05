"""Scenes for 078-crown-jewels. Animated: the shadow thief, Arthur Vicars, the king and the suspects (human rig, keys)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
VIC = dict(coat="#2c3448", pants="#1e2028", hair="#6a4a30", beard="#6a4a30")
THIEF = dict(coat="#12101a", pants="#0e0c14", skin="#3a3040", hair="#0e0c14", mask="#0c0a10", hat=True)
KING = dict(coat="#8a2a30", pants="#22252d", hair="#9a9a96", beard="#a8a8a4")


def room(col="#3a3048", stripe="#453a56"):
    return (f'<rect width="1350" height="2400" fill="{col}"/>' + "".join(f'<path d="M{x},0 V1800" stroke="{stripe}" stroke-width="46"/>' for x in range(60, 1400, 170))
            + f'<rect x="-20" y="1800" width="1390" height="620" fill="#4a3020" {OUT}/>'
            + "".join(f'<path d="M{x},1800 L{x * 1.6 - 400:.0f},2400" stroke="#2a1a10" stroke-width="5"/>' for x in range(0, 1400, 150)))


def jewels(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    for i in range(8):
        a = i * math.pi / 4
        g += f'<path d="M0,0 L{math.cos(a - .25) * 40:.0f},{sn(a - .25) * 40:.0f} L{math.cos(a) * (90 if i % 2 == 0 else 62):.0f},{sn(a) * (90 if i % 2 == 0 else 62):.0f} L{math.cos(a + .25) * 40:.0f},{sn(a + .25) * 40:.0f}Z" fill="#e8eef8" stroke-width="4"/>'
    return g + '<circle r="38" fill="#2c6ac4"/><circle r="17" fill="#c8303a"/></g>'


def safe(x, y, open_=False, full=False):
    g = f'<g {OUT}><rect x="{x}" y="{y}" width="420" height="500" rx="16" fill="#4a5a52"/>'
    if open_:
        g += (f'<rect x="{x + 40}" y="{y + 40}" width="340" height="420" fill="#14161c"/><path d="M{x + 40},{y + 250} h340" fill="none" stroke="#3a4a44" stroke-width="12"/>'
              f'<path d="M{x + 420},{y} L{x + 600},{y + 50} V{y + 450} L{x + 420},{y + 500}Z" fill="#5a6c62"/><circle cx="{x + 500}" cy="{y + 250}" r="30" fill="#caa96a"/>')
    else:
        g += (f'<rect x="{x + 34}" y="{y + 34}" width="352" height="432" fill="#566a60"/><circle cx="{x + 210}" cy="{y + 210}" r="70" fill="#caa96a"/>'
              f'<path d="M{x + 210},{y + 150} v120 M{x + 150},{y + 210} h120" fill="none"/><rect x="{x + 180}" y="{y + 340}" width="60" height="26" fill="#caa96a"/>')
    g += f'<rect x="{x + 20}" y="{y + 500}" width="60" height="30" fill="#222"/><rect x="{x + 340}" y="{y + 500}" width="60" height="30" fill="#222"/></g>'
    return g + (jewels(x + 210, y + 180, 1.2) if full else '')


def _heist(ts, t):
    x = 400 + min(ts, 6) * 90
    return human(x, 2180, 1.75, t, "walk", hold="jewels", look=(sn(t * 2), 0), **THIEF)


SCENES["heist"] = dict(
    bg=room("#201a30", "#2a2240") + safe(80, 1280, True)
    + f'<g {OUT}><rect x="850" y="600" width="320" height="460" fill="#1d2a4a"/><circle cx="1070" cy="720" r="54" fill="#ebe6d0"/><path d="M1010,600 V1060 M850,830 H1170" fill="none" stroke-width="16"/></g>',
    mid='', fg='', glow=glow(1000, 850, 500, "#8aa8e8", .25), actor=dict(box=(150, 1250, 1250, 2400), fn=_heist),
)


def castle():
    s = ''
    for x, top, w in ((40, 900, 300), (360, 1150, 620), (1000, 800, 310)):
        s += f'<rect x="{x}" y="{top}" width="{w}" height="{1850 - top}" fill="#6a5a60" {OUT}/>'
        s += "".join(f'<rect x="{x + k}" y="{top - 70}" width="62" height="72" fill="#6a5a60" {OUT}/>' for k in range(0, w - 50, 105))
        for wy in range(top + 90, 1650, 220):
            s += "".join(window(x + k, wy, 70, 110, "#f3c555" if (k + wy) % 3 == 0 else "#171a26") for k in range(50, w - 90, 140))
    return s + f'<path d="M590,1850 V1620 Q670,1500 750,1620 V1850Z" fill="#14101a" {OUT}/>'


def flagfn(ts, t):
    w = sn(t * 4) * 20
    return (f'<g {OUT}><path d="M1155,730 V480" stroke="#caa96a" stroke-width="12"/><path d="M1160,485 q60,{w:.0f} 150,0 v90 q-90,{-w:.0f} -150,0Z" fill="#2c6a4a"/></g>'
            + human(120 + ts * 110, 2200, 1.3, t, "walk", hold="lantern", look=(1, 0), coat="#22304a", hat=True))


SCENES["castle"] = dict(
    bg=sky("#121a34", "#6a7090") + stars(7801, 40, 600) + moon(280, 400, 100) + castle(),
    mid=ground(1850, "#4a4648", 7802), fg='', glow='', actor=dict(box=(0, 450, 1350, 2400), fn=flagfn),
)

SCENES["vicars"] = dict(
    bg=room() + safe(740, 1270, False),
    mid='', fg='', glow=glow(300, 1500, 450, "#ffd98a", .25),
    actor=dict(box=(0, 1200, 900, 2400), fn=lambda ts, t: human(420, 2180, 1.85, t, "reach", hold="keys", expr="grin" if ts > 2 else "calm", look=(1, 0), **VIC)),
)

SCENES["empty"] = dict(
    bg=room() + safe(130, 1250, True),
    mid=f'<g {OUT}><path d="M250,1500 q80,-30 190,20" fill="none" stroke="#5a8ac4" stroke-width="22"/></g>',
    fg='', glow=glow(340, 1500, 380, "#ffd98a", .3),
    actor=dict(box=(500, 1200, 1350, 2400), fn=lambda ts, t: human(930, 2180, 1.85, t, "scared" if ts > .6 else "stand", flip=True, expr="shocked", look=(1, 0), **VIC)),
)


def coach(ts, t):
    x = 1000 - ts * 70
    g = f'<g {OUT}><rect x="{x - 230}" y="1700" width="440" height="270" rx="50" fill="#5a1e28"/><rect x="{x - 130}" y="1750" width="150" height="130" fill="#f3d570"/><path d="M{x - 10},1640 l30,60 h-60Z" fill="#e8c04a"/>'
    for wx, r in ((x - 160, 120), (x + 160, 150)):
        g += f'<g transform="translate({wx},{2150 - r}) rotate({-t * 90 % 360:.0f})"><circle r="{r}" fill="#2a2026"/><circle r="{r - 28}" fill="#7a5a34"/><path d="M{-r + 28},0 H{r - 28} M0,{-r + 28} V{r - 28} M{-r * .55:.0f},{-r * .55:.0f} L{r * .55:.0f},{r * .55:.0f} M{r * .55:.0f},{-r * .55:.0f} L{-r * .55:.0f},{r * .55:.0f}" fill="none"/></g>'
    return g + '</g>'


def crown(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-50,0 L-60,-70 L-28,-38 L0,-84 L28,-38 L60,-70 L50,0Z" fill="#f0c43a"/><circle cx="0" cy="-20" r="9" fill="#c8303a"/></g>'


def _king(ts, t):
    return (coach(ts, t) + human(300, 2230, 1.75, t, "wave", look=(0, 0), **KING)
            + crown(300 + sn(t * .9) * 8, 2230 - 1.75 * 430 + 6 + sn(t * 1.6) * 3, 1.7))


SCENES["king"] = dict(
    bg=sky("#1c2c54", "#c8806a") + castle() + "".join(f'<path d="M{x},980 q110,90 220,0" fill="none" stroke="#0d0f15" stroke-width="5"/>'
    + "".join(f'<path d="M{x + k},{1010 + 20 * (k in (80, 125))} l22,60 l22,-60Z" fill="{c}" {OUT}/>' for k, c in ((30, "#2c6a4a"), (80, "#e8e2d0"), (135, "#c8702a"))) for x in range(0, 1300, 220)),
    mid=ground(1900, "#5a4a44", 7803), fg='', glow='', actor=dict(box=(0, 1250, 1350, 2400), fn=_king),
)


def _fired(ts, t):
    return human(500 + ts * 75, 2200, 1.65, t, "walk", hold="case", expr="sad", look=(0, 1), **VIC)


SCENES["fired"] = dict(
    bg=sky("#1a2030", "#5a6478") + clouds(7804, "#222a3c") + castle(),
    mid=ground(1850, "#454850", 7805), fg='', glow='', actor=dict(box=(250, 1350, 1250, 2400), fn=_fired),
)
SCENES["fired"]["rain"] = True


def _suspects(ts, t):
    s = ''
    for i, x in enumerate((240, 675, 1110)):
        s += human(x, 2150 + (i == 1) * 60, 1.4 + (i == 1) * .2, t + i, "stand", look=(sn(t * 1.7 + i * 2), 0), **THIEF)
    k = sn(t * 2) * 30
    s += (f'<g transform="translate(675,{880 + k:.0f}) rotate({sn(t * 1.3) * 14:.1f})" {OUT}><circle cy="-120" r="90" fill="none" stroke="#e8c04a" stroke-width="40"/>'
          '<path d="M-22,-40 H22 V230 H100 V180 H70 V140 H100 V90 H22" fill="#e8c04a"/><path d="M-22,-40 V270 H22 V90" fill="#e8c04a"/></g>')
    return s


SCENES["suspects"] = dict(
    bg=room("#2a1c34", "#33223e") + "".join(f'<text x="{x}" y="{y}" font-size="210" font-weight="bold" fill="#f3c555" {OUT} text-anchor="middle">?</text>' for x, y in ((250, 950), (1100, 950))),
    mid='', fg='', glow=glow(675, 880, 450, "#ffd98a", .3), actor=dict(box=(0, 350, 1350, 2400), fn=_suspects),
)
