"""Scenes for 133-cock-lane-ghost (London, 1762). Animated: Scratching Fanny (new scratcher rig: floats, scratches the wall, looms),
neighbours and investigators (human rig), the man in the pillory."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))
HAT = dict(hat=True, hair="#3a2a20")


def row_house(x, y, s=1.0, wall="#4a3a3a", roof="#2a2224", lit=("#f3c555", "#2a2a30", "#f3c555"), floors=4):
    w, h = 400, 200 * floors
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{wall}"/>'
    o += f'<path d="M{-w / 2 - 20},{-h} L{-w / 2 + 60},{-h - 120} H{w / 2 - 60} L{w / 2 + 20},{-h}Z" fill="{roof}"/>'
    for f_ in range(floors):
        for c in range(3):
            o += window(-w / 2 + 40 + c * 120, -h + 40 + f_ * 200, 90, 120, lit[(f_ + c) % 3])
    o += f'<rect x="-50" y="-170" width="100" height="170" fill="#2a1c14"/>'
    return o + '</g>'


def street(y=1900):
    o = f'<rect x="-20" y="{y}" width="1400" height="{2420 - y}" fill="#3a3430" {OUT}/>'
    for i in range(14):
        for j in range(6):
            o += f'<rect x="{-20 + i * 110 + (j % 2) * 55}" y="{y + 20 + j * 80}" width="100" height="66" fill="#4a423c" opacity=".7" stroke="none"/>'
    return o


def panel_wall(col="#5a4030"):
    o = f'<rect width="1350" height="2400" fill="{col}"/>'
    for x in range(0, 1400, 150):
        o += f'<path d="M{x},0 V2400" stroke="#2a1c12" stroke-width="8"/>'
    o += '<path d="M0,1500 H1350 M0,420 H1350" stroke="#2a1c12" stroke-width="14"/>'
    return o


# 1. London whispers about the ghost on Cock Lane
def _lane(ts, t):
    o = f'<g opacity="{.55 + .25 * sn(t * 1.6):.2f}">' + scratcher(960, 1560, .55, t, "face", look=(-.5, .5)) + '</g>'
    for i, x in enumerate((220, 470, 720)):
        o += human(x, 2300 + (i % 2) * 20, 1.45, t + i, "point" if i == 1 else "stand", coat=("#5a3a3a", "#3a4a5a", "#4a5a3a")[i], pants="#2a2a34", look=(.6, -.7), expr="scared" if i == 1 else "calm", **HAT)
    return o


SCENES["lane"] = dict(bg=sky("#0c1022", "#3a3a52") + stars(4, 50, 800) + moon(240, 380, 90) + row_house(200, 1950, 1.2, "#4a3a3a") + row_house(1150, 1950, 1.25, "#5a4a46", lit=("#f3c555", "#f3c555", "#2a2a30")),
                      mid=street(1950), fg="", glow=glow(960, 1500, 400, "#bfe8ff", .22), actor=dict(box=(0, 1200, 1350, 2400), fn=_lane))


# 2. scratching and knocking in the walls at night
def _room(ts, t):
    o = scratcher(900, 2150, 1.35, t, "scratch", flip=True, look=(-1, 0), alpha=.82)
    o += human(300, 2330, 1.55, t, "scared", coat="#d8d0c0", pants="#d8d0c0", hair="#c8c0b0", expr="shocked", look=(1, -.1))
    o += human(560, 2340, 1.35, t + 1, "scared", coat="#c8b0b8", pants="#c8b0b8", skirt="#d8c0c8", longhair=True, hair="#5a3a20", expr="scared", look=(1, -.1))
    return o


SCENES["room"] = dict(bg=panel_wall() , mid=f'<rect x="-20" y="2250" width="1400" height="200" fill="#2a1c12" {OUT}/>' + bed(400, 2260, 1.0), fg="", glow=glow(300, 1500, 600, "#f3c555", .28) + glow(960, 1700, 420, "#bfe8ff", .15),
                      actor=dict(box=(0, 1000, 1350, 2400), fn=_room))


# 3. crowds fill the street
def _crowd(ts, t):
    o = ""
    spec = ((160, 2300, "#5a3a3a", "cheer"), (400, 2330, "#3a4a5a", "stand"), (640, 2290, "#4a5a3a", "point"), (880, 2330, "#6a4a2a", "cheer"), (1130, 2300, "#3a3a5a", "stand"))
    for i, (x, y, c, m) in enumerate(spec):
        o += human(x, y, 1.45, t + i * .6, m, coat=c, pants="#2a2a34", look=(sn(t + i) * .6, -.8), expr="shocked" if m != "stand" else "calm", **HAT)
    o += scratcher(675, 1620, .5, t, "face", look=(0, .6), alpha=.5)
    return o


SCENES["crowd"] = dict(bg=sky("#0c1022", "#3a3a52") + stars(6, 40, 600) + row_house(160, 1850, 1.1, "#4a3a3a") + row_house(1190, 1850, 1.15, "#5a4a46") + row_house(675, 1780, .9, "#4a424a", floors=3),
                       mid=street(1850) + signpost(900, 1960, "COCK LANE", 1.1), fg=torch(70, 2150, 1.1, 0) + torch(1280, 2150, 1.1, 1), glow=glow(675, 1900, 800, "#ffb060", .25),
                       actor=dict(box=(0, 1500, 1350, 2400), fn=_crowd))


# 4. Samuel Johnson joins the investigation
def _johnson(ts, t):
    o = human(500, 2330, 1.9, t, "point" if ts > 1 else "stand", coat="#5a3a2a", pants="#2a2a34", hair="#d8d0c0", look=(1, -.1), expr="calm")
    o += human(1000, 2340, 1.5, t + 1, "stand", coat="#2a3a4a", pants="#2a2a34", flip=True, hair="#3a2a20", look=(-1, 0), expr="calm", **{"hat": True})
    return o


SCENES["johnson"] = dict(bg=f'<rect width="1350" height="2400" fill="#2a1e18"/>' + "".join(f'<rect x="{80 + i * 260}" y="300" width="200" height="1300" fill="#4a3022" {OUT}/>' + "".join(f'<rect x="{96 + i * 260}" y="{330 + j * 120}" width="38" height="100" fill="{c}"/><rect x="{146 + i * 260}" y="{330 + j * 120}" width="28" height="100" fill="#8a6a30"/>' for j, c in enumerate(("#6a2a2a", "#2a4a6a", "#4a6a3a", "#6a5a2a", "#4a2a5a", "#2a5a5a", "#6a2a4a", "#3a3a6a", "#5a4a2a", "#2a3a5a"))) for i in range(5)),
                         mid=f'<rect x="-20" y="2130" width="1400" height="400" fill="#1c120c" {OUT}/>', fg="", glow=glow(1000, 1300, 600, "#f3c555", .3), actor=dict(box=(0, 1300, 1350, 2400), fn=_johnson))


# 5. the vault: waiting for a knock on the coffin
def _vault(ts, t):
    o = ""
    o += human(280, 2300, 1.7, t, "stand", coat="#5a3a2a", pants="#2a2a34", hair="#d8d0c0", hold="lantern", look=(sn(t * .7), -.1), expr="calm")
    o += human(1050, 2330, 1.5, t + 1, "stand", coat="#2a3a4a", pants="#2a2a34", flip=True, hair="#3a2a20", look=(-sn(t * .5), -.1), expr="scared", **{"hat": True})
    o += "".join(f'<circle cx="{(i * 211 + t * 14) % 1350:.0f}" cy="{1500 + (i * 137) % 700 - 20 * sn(t + i):.0f}" r="4" fill="#d8d0c0" opacity=".5" stroke="none"/>' for i in range(24))
    return o


def stonevault():
    o = '<rect width="1350" height="2400" fill="#1c1812"/><rect x="-20" y="-20" width="1390" height="1800" fill="#5a5448" stroke="#0d0f15" stroke-width="6"/>'
    for row in range(0, 1800, 150):
        for x in range(-100 + (row // 150 % 2) * 110, 1400, 220):
            o += f'<rect x="{x}" y="{row}" width="220" height="150" fill="none" stroke="#2a2620" stroke-width="6"/>'
    for x in (150, 675, 1200):
        o += f'<path d="M{x - 160},1780 V900 Q{x},640 {x + 160},900 V1780" fill="#2a261e" {OUT}/>'
    return o


SCENES["vault"] = dict(bg=stonevault(), mid=coffin(675, 2150, 1.05, 0.0) + f'<rect x="300" y="2150" width="750" height="40" fill="#3a3028" {OUT}/>', fg="", glow=glow(300, 1700, 550, "#f3c555", .28),
                       actor=dict(box=(0, 1300, 1350, 2400), fn=_vault))


# 6. the hidden wooden board
def _board(ts, t):
    k = ease(ts / 1.6)
    o = human(380, 2330, 1.8, t, "reach", coat="#6a4a6a", pants="#2a2a34", skirt="#8a6a8a", longhair=True, hair="#c8c0b0", look=(1, 0), expr="shocked")
    o += hidden_board(820 + 60 * k, 1800 + 60 * k, 1.5, ts)
    return o


SCENES["board"] = dict(bg=panel_wall("#4a3828") + f'<rect x="700" y="1560" width="400" height="340" fill="#1c120c" {OUT}/>', mid="", fg="", glow=glow(500, 1700, 700, "#f3c555", .3),
                       actor=dict(box=(0, 1100, 1350, 2400), fn=_board))


# 7. the man behind it all in the pillory, and the ghost that never quite leaves
def _pil(ts, t):
    o = scratcher(675, 1180, .8, t, "loom", look=(0, .6), alpha=.38)
    hx, hy = 675, 1710 + 8 * sn(t * 1.2)
    o += (f'<g {OUT}><circle cx="{hx}" cy="{hy}" r="78" fill="#e2c29a"/><path d="M{hx - 80},{hy - 20} Q{hx},{hy - 130} {hx + 80},{hy - 20} Q{hx},{hy - 60} {hx - 80},{hy - 20}Z" fill="#3a2a20"/>'
          f'<ellipse cx="{hx - 28}" cy="{hy + 4}" rx="9" ry="12" fill="#fff"/><ellipse cx="{hx + 28}" cy="{hy + 4}" rx="9" ry="12" fill="#fff"/>'
          f'<circle cx="{hx - 28 + 3 * sn(t)}" cy="{hy + 8}" r="4" fill="#0d0f15" stroke="none"/><circle cx="{hx + 28 + 3 * sn(t)}" cy="{hy + 8}" r="4" fill="#0d0f15" stroke="none"/>'
          f'<path d="M{hx - 24},{hy + 46} q24,-14 48,0" fill="none"/></g>')
    for sx in (-1, 1):
        o += f'<g {OUT}><circle cx="{hx + sx * 110}" cy="{1830 + 6 * sn(t * 1.2 + sx)}" r="30" fill="#e2c29a"/></g>'
    return o


SCENES["pillory"] = dict(bg=sky("#0a0e22", "#3a3a52") + stars(8, 80, 1000) + moon(1050, 420, 100) + row_house(160, 1950, 1.1, "#4a3a3a") + row_house(1200, 1950, 1.15, "#5a4a46"),
                         mid=street(1950) + pillory(675, 2250, 1.0), fg="", glow="", actor=dict(box=(300, 600, 1050, 2000), fn=_pil))
