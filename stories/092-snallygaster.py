"""Scenes for 092-snallygaster (Frederick County, Maryland; 1730s legend, 1909 newspaper reports).
Animated: the Snallygaster (new snallygaster() rig: perch / screech / fly / glide), farmers, a settler and the editors (human rig)."""
import math, random
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
FARMER = dict(coat="#5a6a3a", pants="#3a3428", hair="#6a4a2a", hat=True, beard="#6a4a2a")


def barn(x, y, s=1.0, wall="#8a2a24", star=True, door_open=0.0):
    o = (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-330,0 V-380 L-250,-560 L0,-660 L250,-560 L330,-380 V0Z" fill="{wall}"/>'
         f'<path d="M-350,-370 L-262,-570 L0,-680 L262,-570 L350,-370" fill="none" stroke="#3a2a22" stroke-width="30"/>'
         + "".join(f'<path d="M{bx},-372 V0" stroke="#0d0f15" stroke-width="3" opacity=".45"/>' for bx in range(-290, 330, 58))
         + f'<rect x="-150" y="-300" width="300" height="300" fill="#3a1a16"/>'
         f'<g transform="translate(-150,0) scale({1 - door_open * .8:.2f},1)"><rect x="0" y="-300" width="150" height="300" fill="#e8dcc0"/><path d="M0,-300 L150,0 M150,-300 L0,0" stroke="#0d0f15" stroke-width="10"/></g>'
         f'<g transform="translate(150,0) scale({-(1 - door_open * .8):.2f},1)"><rect x="0" y="-300" width="150" height="300" fill="#e8dcc0"/><path d="M0,-300 L150,0 M150,-300 L0,0" stroke="#0d0f15" stroke-width="10"/></g>'
         '<rect x="-70" y="-560" width="140" height="120" fill="#2a1612"/>')
    o += '</g>'
    if star:
        o += heptagram(x, y - 470 * s, 70 * s)
    return o


def hills(y, col="#1b2a24", col2="#24382b", seed=2):
    return (f'<path d="M-20,{y} Q200,{y - 340} 470,{y - 260} Q720,{y - 520} 1000,{y - 300} Q1200,{y - 380} 1370,{y - 220} V2420 H-20Z" fill="{col}" {OUT}/>'
            f'<path d="M-20,{y + 160} Q300,{y - 40} 640,{y + 80} Q980,{y - 60} 1370,{y + 100} V2420 H-20Z" fill="{col2}" {OUT}/>')


# 0-1 barn: a farmer walks to his barn and points at the seven-pointed star painted on it
def _barn(ts, t):
    x = max(840, 1240 - ts * 200)
    walking = x > 840
    return human(x, 2180, 1.35, t, "walk" if walking else "point", flip=True, look=(-1, -.6) if not walking else (-1, 0), **FARMER)


SCENES["barn"] = dict(bg=sky("#0c1228", "#3c4a6a") + stars(9201, 55, 900) + moon(1060, 380, 90) + hills(1500),
                      mid=barn(560, 1980, 1.25) + ground(1960, "#2e3a26", 9201) + fence(2060),
                      fg=grass(2330, "#1c2a1e", 9202) + bush(110, 2300, 1.4, "#1a2a1e"),
                      glow=glow(1060, 380, 300, "#ebe6d0", .25) + glow(560, 1390, 260, "#e8dcc0", .18),
                      actor=dict(box=(560, 1640, 1350, 2240), fn=_barn), focus=[.5, .55])


# 2 settlers: 1730s log cabin; a settler with a lantern hears wings, a shape glides across the moon
def _settlers(ts, t):
    sx = -250 + ts * 330
    sy = 640 + sn(ts * 1.4) * 60
    look = (-1, -1) if ts > 1.0 else (1, 0)
    return (snallygaster(sx, sy, .62, t, "glide")
            + human(890, 2150, 1.4, t, "scared" if ts > 1.6 else "stand", hold="lantern", look=look, coat="#6a4a30", pants="#3a2c22", hair="#2a2018", hat=True, expr="scared" if ts > 1.6 else "calm"))


SCENES["settlers"] = dict(bg=sky("#08101e", "#2a3550") + stars(9203, 60, 1000) + moon(675, 620, 150) + pineline(1650, "#0e1a18", 9203),
                          mid=ground(1900, "#2a2a22", 9204) + cabin(330, 1960, 1.3),
                          fg=pine(1270, 2420, 900, "#0a1412", 9205) + grass(2340, "#1a241c", 9206),
                          glow=glow(675, 620, 420, "#ebe6d0", .3) + glow(990, 1880, 260, "#ffd27a", .45),
                          actor=dict(box=(-460, 200, 1300, 2230), fn=_settlers), focus=[.6, .7])


# 3 paper: 1909 print shop, the editor holds up the fresh newspaper with the monster on the front page
def _paper(ts, t):
    return human(700, 2180, 1.7, t, "point" if ts > .8 else "stand", hold="paper", look=(1, 0) if ts > .8 else (0, 0),
                 expr="grin" if ts > 1.8 else "calm", coat="#3a3a48", pants="#22242c", hair="#3a2a1e", mustache="#3a2a1e", shirt="#e8e4d8")


def _press(x, y):
    return (f'<g {OUT}><rect x="{x - 170}" y="{y - 380}" width="340" height="380" fill="#3a3d49"/><circle cx="{x}" cy="{y - 250}" r="110" fill="#59606e"/>'
            f'<circle cx="{x}" cy="{y - 250}" r="30" fill="#2a2d36"/><path d="M{x},{y - 250} L{x + 100},{y - 330}" stroke-width="14"/>'
            f'<rect x="{x - 200}" y="{y - 60}" width="400" height="60" fill="#2a2d36"/></g>')


_front = ('<g transform="translate(140,330)" stroke="#0d0f15" stroke-width="7"><rect width="560" height="760" fill="#ece4cc"/>'
          '<text x="280" y="80" font-size="46" font-weight="bold" fill="#1a1a1a" text-anchor="middle" stroke="none" font-family="DejaVu Serif">VALLEY REGISTER</text>'
          '<path d="M30,105 H530" stroke-width="5"/><text x="280" y="175" font-size="60" font-weight="bold" fill="#8a1a14" text-anchor="middle" stroke="none" font-family="DejaVu Serif">MONSTER</text>'
          '<text x="280" y="240" font-size="46" font-weight="bold" fill="#1a1a1a" text-anchor="middle" stroke="none" font-family="DejaVu Serif">SEEN IN VALLEY</text>'
          '<rect x="60" y="280" width="440" height="300" fill="#d8ceb0"/>'
          + "".join(f'<path d="M60,{620 + k * 30} H500" stroke="#6a6458" stroke-width="5"/>' for k in range(4)) + '</g>'
          + snallygaster(430, 900, .3, 2.0, "glide", body_c="#3a3a3a", wing_c="#5a5a5a", belly="#8a8a8a"))
SCENES["paper"] = dict(bg='<rect width="1350" height="2400" fill="#2e2620"/>' + "".join(f'<path d="M{x},0 V2400" stroke="#241d18" stroke-width="30"/>' for x in range(60, 1400, 180))
                       + _front + window(860, 420, 320, 420, "#3a4a6a") + '<rect x="-20" y="1700" width="1390" height="720" fill="#4a3a2c"/>',
                       mid=_press(280, 2250) + f'<rect x="-20" y="2200" width="1390" height="40" fill="#3a2c22" {OUT}/>',
                       fg=f'<path d="M900,2420 L960,2000 H1370 V2420Z" fill="#5a4030" {OUT}/>' + "".join(f'<rect x="{1000 + k * 40}" y="{1960 - k * 16}" width="300" height="40" fill="#ece4cc" {OUT}/>' for k in range(3)),
                       glow=glow(1020, 630, 380, "#9fb8e8", .25) + glow(700, 1700, 520, "#ffd27a", .22),
                       actor=dict(box=(380, 1250, 1020, 2240), fn=_paper), focus=[.45, .35], fog=False)


# 4-5 creature: perched on the rocks of South Mountain, it turns its single eye toward us
def _creature(ts, t):
    look = (1, 0) if ts < 2.2 else (-.3, .4)
    return snallygaster(360, 2200, 1.4, t, "perch", look=look)


SCENES["creature"] = dict(bg=sky("#0a0f24", "#46405e") + stars(9207, 40, 800) + moon(1040, 420, 120) + clouds(9207, "#141a30", 4, 700, .7),
                          mid=pineline(1900, "#0e1a18", 9208, 200, 420) + '<path d="M-20,2200 L120,2080 L380,2120 L600,2170 L800,2140 L1000,2100 L1370,2200 V2420 H-20Z" fill="#3a3a44" stroke="#0d0f15" stroke-width="7"/>'
                              + '<path d="M200,2140 l60,80 M900,2140 l50,90" stroke="#0d0f15" stroke-width="6"/>',
                          fg=bare_tree(1330, 2420, 900, "#0c1214", 9209),
                          glow=glow(1040, 420, 380, "#ebe6d0", .3) + glow(900, 1450, 300, "#ff9060", .12),
                          actor=dict(box=(-60, 1300, 1060, 2280), fn=_creature), focus=[.6, .68])


# 6-7 scream: on the barn roof it screeches like a locomotive whistle; the farmer runs and the doors slam shut
def _scream(ts, t):
    fx = 1240 - ts * 260
    run = human(max(300, fx), 2240, 1.15, t, "run" if fx > 300 else "scared", flip=True, look=(1, -1), expr="shocked", **FARMER)
    return snallygaster(620, 1335, 1.0, t, "screech", flip=True, look=(-1, .3)) + run


SCENES["scream"] = dict(bg=sky("#060a18", "#2a2440") + clouds(9210, "#0c1022", 6, 1000, .9) + hills(1700, "#141e1a", "#1a261e"),
                        mid=barn(675, 1980, 1.0, "#6a201c") + ground(1960, "#24301e", 9211),
                        fg=fence(2150) + grass(2350, "#18221a", 9212),
                        glow=glow(380, 1000, 320, "#ff7a4a", .2),
                        actor=dict(box=(80, 640, 1350, 2290), fn=_scream), focus=[.4, .45], rain=True)


# 8 editors: years later, two editors laugh over the old front page
def _editors(ts, t):
    laugh = ts > 1.0
    return (human(320, 2180, 1.5, t, "cheer" if laugh and (ts % 3) < 1.2 else "stand", look=(1, 0), expr="grin" if laugh else "calm",
                  coat="#4a3a2e", pants="#22242c", hair="#2a2018", mustache="#2a2018", shirt="#e8e4d8")
            + human(1030, 2180, 1.5, t + .4, "point", hold="paper", flip=True, look=(-1, 0), expr="grin", coat="#2e3a4a", pants="#1c1e26", hair="#8a6a3a", shirt="#e8e4d8"))


SCENES["editors"] = dict(bg='<rect width="1350" height="2400" fill="#3a3024"/>' + window(470, 500, 420, 520, "#f3c555")
                         + '<rect x="-20" y="1450" width="1390" height="970" fill="#5a4632"/>' + "".join(f'<path d="M-20,{y} H1370" stroke="#4a3828" stroke-width="10"/>' for y in range(1500, 2400, 90)),
                         mid=f'<rect x="120" y="1880" width="1110" height="70" fill="#6a4a30" {OUT}/><rect x="170" y="1950" width="60" height="300" fill="#4a3020" {OUT}/><rect x="1120" y="1950" width="60" height="300" fill="#4a3020" {OUT}/>'
                             + f'<rect x="560" y="1820" width="200" height="60" fill="#ece4cc" {OUT}/><circle cx="1100" cy="1830" r="40" fill="#f3c555" {OUT}/>',
                         fg="", glow=glow(680, 760, 520, "#ffd27a", .35),
                         actor=dict(box=(150, 1250, 1250, 2240), fn=_editors), focus=[.5, .62], fog=False)


# 9 ending: the barn star at night... and one red eye rises behind the roof
def _ending(ts, t):
    rise = cl((ts - .6) / 1.6)
    return snallygaster(250, 1760 - rise * 400, 1.25, t, "perch", look=(.2, .5))


SCENES["ending"] = dict(bg=sky("#060a18", "#24304a") + stars(9213, 60, 1200) + moon(250, 380, 80),
                        mid="",
                        fg=barn(675, 2700, 2.2, "#7a2420") + grass(2380, "#141e16", 9214),
                        glow=glow(675, 1660, 420, "#e8dcc0", .2),
                        actor=dict(box=(-200, 680, 1100, 1800), fn=_ending), focus=[.5, .55])
