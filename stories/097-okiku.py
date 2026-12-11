"""Scenes for 097-okiku (Banshu Sarayashiki: Okiku and the plate-counting ghost of Himeji Castle, Japan; Okiku's Well still stands there).
Animated: Okiku (new okiku() rig: kneel and count plates while alive, then float / rise / count / scream as a ghost),
the stern retainer who blames her and the monk who shouts 'ten' (human rig)."""
import math
from toon import *
from toon import _plate

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
STONE, STONE2 = "#7a7a80", "#5e5e66"


def roof(cx, cy, w, col="#4a5262", h=70):
    return (f'<path d="M{cx - w / 2 - 60},{cy} Q{cx - w / 2 - 10},{cy - 10} {cx - w / 2 + 10},{cy - h} L{cx + w / 2 - 10},{cy - h} '
            f'Q{cx + w / 2 + 10},{cy - 10} {cx + w / 2 + 60},{cy} Q{cx},{cy - 26} {cx - w / 2 - 60},{cy}Z" fill="{col}"/>')


def himeji(x, y, s=1.0, wall="#eceae2", col="#4a5262"):
    """White multi-tiered castle keep on a stone base, base centre at (x, y), ~1000 tall at s=1."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    o += f'<path d="M-360,0 L-300,-260 H300 L360,0Z" fill="{STONE}"/>'
    o += "".join(f'<path d="M{-340 + k * 6},{-40 - k * 50} H{340 - k * 6}" stroke="{STONE2}" stroke-width="4"/>' for k in range(5))
    widths = [520, 440, 360, 280, 200]
    yy = -260
    for i, w in enumerate(widths):
        h = 130 if i < 4 else 120
        o += f'<rect x="{-w / 2}" y="{yy - h}" width="{w}" height="{h}" fill="{wall}"/>'
        for k in range(-(w // 120), w // 120 + 1, 2):
            o += f'<rect x="{k * 50 - 14}" y="{yy - h + 40}" width="28" height="40" fill="#2a2e3a"/>'
        o += roof(0, yy - h, w, col)
        if i in (1, 3):
            o += f'<path d="M-70,{yy - h - 60} L0,{yy - h - 150} L70,{yy - h - 60}Z" fill="{col}"/><path d="M-50,{yy - h - 70} L0,{yy - h - 128} L50,{yy - h - 70}Z" fill="{wall}"/>'
        yy -= h + 70
    o += f'<path d="M-20,{yy + 10} l-20,-50 l30,20Z M20,{yy + 10} l20,-50 l-30,20Z" fill="#c8a040"/>'
    return o + '</g>'


def well_back(x, y, s=1.0, frame=True):
    """Back half of a round stone well, rim centre at (x, y - 260*s)."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    if frame:
        o += ('<rect x="-250" y="-760" width="34" height="520" fill="#5a3a22"/><rect x="216" y="-760" width="34" height="520" fill="#5a3a22"/>'
              '<path d="M-320,-740 Q0,-800 320,-740 L300,-700 Q0,-750 -300,-700Z" fill="#3a3030"/><rect x="-216" y="-700" width="432" height="22" fill="#5a3a22"/>'
              '<circle cx="0" cy="-660" r="30" fill="#7a5a32"/>')
    o += '<ellipse cx="0" cy="-260" rx="230" ry="62" fill="#0a0c12"/>'
    return o + '</g>'


def well_front(x, y, s=1.0, grate=False):
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    o += f'<path d="M-230,-260 Q0,-196 230,-260 V0 Q0,62 -230,0Z" fill="{STONE}"/>'
    for r, yy in enumerate((-200, -140, -80, -20)):
        o += f'<path d="M-230,{yy} Q0,{yy + 62} 230,{yy}" fill="none" stroke="{STONE2}" stroke-width="5"/>'
        o += "".join(f'<path d="M{bx + (40 if r % 2 else 0)},{yy - 56 + 26 * (1 - (bx / 230) ** 2):.0f} v58" stroke="{STONE2}" stroke-width="5"/>' for bx in range(-200, 220, 90))
    o += '<path d="M-230,-260 Q0,-196 230,-260" fill="none" stroke="#9a9aa0" stroke-width="16"/>'
    if grate:
        o += '<ellipse cx="0" cy="-262" rx="236" ry="66" fill="none" stroke="#2a2e38" stroke-width="16"/>'
        for k in range(-200, 220, 50):
            hh = 62 * math.sqrt(max(0, 1 - (k / 236) ** 2))
            o += f'<path d="M{k},{-262 - hh:.0f} V{-262 + hh:.0f}" stroke="#2a2e38" stroke-width="9"/>'
        for k in range(-50, 60, 25):
            ww = 236 * math.sqrt(max(0, 1 - (k / 66) ** 2))
            o += f'<path d="M{-ww:.0f},{-262 + k} H{ww:.0f}" stroke="#2a2e38" stroke-width="9"/>'
    return o + '</g>'


def numeral(n, x, y, op=1.0, s=1.0):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-size="{130 * s:.0f}" font-family="DejaVu Serif" font-weight="bold" fill="#dff4ff" stroke="#0d0f15" '
            f'stroke-width="6" opacity="{op:.2f}" text-anchor="middle">{n}</text>')


def tatami(y=1900):
    o = f'<rect x="-10" y="{y}" width="1370" height="{2410 - y}" fill="#b8a46a" {OUT}/>'
    for k in range(-3, 6):
        o += f'<path d="M{675 + k * 300},{y} L{675 + k * 520},2400" stroke="#4a3a20" stroke-width="10"/>'
    return o + f'<path d="M-10,{y + 200} H1370" stroke="#4a3a20" stroke-width="10"/>'


def shoji(y=1900):
    o = '<rect width="1350" height="2400" fill="#3a2a1e"/>'
    o += f'<rect x="60" y="500" width="1230" height="{y - 500}" fill="#e8dcbc" {OUT}/>'
    o += "".join(f'<path d="M{x},500 V{y}" stroke="#4a3424" stroke-width="12"/>' for x in range(60, 1300, 154))
    o += "".join(f'<path d="M60,{yy} H1290" stroke="#4a3424" stroke-width="10"/>' for yy in range(620, y, 170))
    o += f'<rect x="-10" y="420" width="1370" height="80" fill="#2a1c12" {OUT}/>'
    return o


# 0 castle: Himeji's white keep under the moon; in front, the old well, and a faint figure that drifts above it as pale numbers rise
def _castle(ts, t):
    o = ""
    a = .35 + .2 * sn(t * 1.4)
    o += okiku(675, 1930, .8, t, "float", alpha=a)
    for i in range(3):
        u = (ts * .35 + i / 3) % 1
        o += numeral(i + 1, 675 + sn(t + i * 2) * 200, 1450 - u * 300, (1 - u) * .8, .9)
    return o


SCENES["castle"] = dict(bg=sky("#060a1c", "#2c3a5a") + stars(9701, 50, 800) + moon(1120, 330, 80) + himeji(675, 1500, 1.05)
                        + pineline(1560, "#0c1614", 9702, 150, 360) + well_back(675, 2250, .95),
                        mid=ground(1560, "#1c2420", 9703, pebbles=False),
                        fg=well_front(675, 2250, .95) + grass(2390, "#121a16", 9704),
                        glow=glow(1120, 330, 260, "#ebe6d0", .25) + glow(675, 1750, 350, "#bfe8ff", .25),
                        actor=dict(box=(300, 1050, 1050, 2050), fn=_castle), focus=[.5, .72])


# 1-2 plates: Okiku kneels on the tatami counting the ten plates; then a stern retainer strides in and points at her
BLAME = 5.0


def _plates(ts, t):
    if ts < BLAME:
        o = okiku(560, 2230, 1.6, t, "kneel", ghost=False, look=(1, 1))
    else:
        o = okiku(560, 2230, 1.6, BLAME + .45, "kneel", ghost=False, look=(1, 0))
        k = cl((ts - BLAME) / 1.0)
        o += human(1450 - 380 * k, 2300, 1.5, t, "walk" if k < 1 else "point", flip=True, look=(-1, 0), expr="shocked",
                   coat="#2a2a3a", pants="#2a2a3a", hair="#0d0d12", mustache="#0d0d12", skirt="#3a3a4a")
    return o


SCENES["plates"] = dict(bg=shoji(1900) + glow(1050, 1200, 300, "#ffd88a", .35),
                        mid=tatami(1900) + f'<rect x="1000" y="1500" width="100" height="160" fill="#f0e2b8" {OUT}/><rect x="1040" y="1660" width="20" height="240" fill="#2a1c12" {OUT}/>',
                        fg="", glow=glow(1050, 1580, 260, "#ffd88a", .4),
                        actor=dict(box=(0, 1300, 1350, 2400), fn=_plates), focus=[.45, .72], fog=False)


# 3 well: a single plate tumbles into the black mouth of the well; the rope swings; rings of pale light spread below
def _well(ts, t):
    o = ""
    k = cl((ts - .4) / 1.3)
    if k < 1:
        o += _plate(675 + sn(k * 3) * 40, 900 + k * k * 1020, 1.4 * (1 - .4 * k), k * 520)
    for i in range(3):
        u = ((ts - 1.7) * .6 - i * .33)
        if u > 0:
            u %= 1
            o += f'<ellipse cx="675" cy="1980" rx="{40 + u * 200:.0f}" ry="{10 + u * 50:.0f}" fill="none" stroke="#bfe8ff" stroke-width="6" opacity="{(1 - u) * .8:.2f}"/>'
    sw = sn(t * 1.6) * 8
    o += (f'<g transform="translate(675,620) rotate({sw:.1f})"><path d="M0,0 V900" stroke="#0d0f15" stroke-width="14"/><path d="M0,0 V900" stroke="#b89a6a" stroke-width="7"/>'
          f'<path d="M-50,900 H50 L40,990 H-40Z" fill="#6a4a2c" stroke="#0d0f15" stroke-width="6"/></g>')
    return o


SCENES["well"] = dict(bg=sky("#04060e", "#1a2236") + stars(9705, 30, 600) + well_back(675, 2300, 1.5),
                      mid="", fg=well_front(675, 2300, 1.5) + grass(2390, "#0e1612", 9706),
                      glow=glow(675, 1980, 300, "#bfe8ff", .25),
                      actor=dict(box=(300, 560, 1050, 2100), fn=_well), focus=[.5, .7])


# 4-5 rise: a pale Okiku rises out of the well, hair over her face; then she holds up a plate and counts, numbers glowing above her
COUNT = 4.3


def _rise(ts, t):
    k = cl(ts / 2.6)
    if ts < COUNT:
        o = okiku(675, 2950 - 650 * k, 1.25, t, "rise" if ts > 2.6 else "float", alpha=.85)
    else:
        o = okiku(675, 2300, 1.25, t, "count", alpha=.85)
        n = min(9, int((ts - COUNT) / .42) + 1)
        for i in range(n):
            ang = -2.4 + i * .6
            o += numeral(i + 1, 675 + math.cos(ang) * 480, 860 + math.sin(ang) * 300 - 60, 1.0 if i == n - 1 else .6, 1.6 if i == n - 1 else 1.1)
    return o


SCENES["rise"] = dict(bg=sky("#050814", "#23304c") + stars(9707, 40, 700) + himeji(1150, 1500, .55) + well_back(675, 2380, 1.3, frame=False),
                      mid=ground(1520, "#161e1a", 9708, pebbles=False),
                      fg=well_front(675, 2380, 1.3),
                      glow=glow(675, 1500, 450, "#bfe8ff", .3),
                      actor=dict(box=(80, 400, 1270, 2400), fn=_rise), focus=[.5, .6])


# 6 scream: close-up; Okiku throws her head back and screams, the castle shakes behind her
def _scream(ts, t):
    sh = sn(t * 40) * 10
    return himeji(1080 + sh, 1700, .5) + okiku(675, 2250, 2.2, t, "scream", scream=.5 + .5 * abs(sn(t * 3)), alpha=.95)


SCENES["scream"] = dict(bg=sky("#08061a", "#3a2a5a") + clouds(9709, "#120e26", 6, 900, .8),
                        mid=pineline(1800, "#0c1214", 9710, 200, 400),
                        fg="", glow=glow(675, 800, 600, "#bfe8ff", .3),
                        actor=dict(box=(0, 200, 1350, 2400), fn=_scream), focus=[.5, .35], fog=False)


# 7 priest: a monk stands before the well and shouts "TEN!"; Okiku's ghost lifts her head and softly fades
def _priest(ts, t):
    o = okiku(380, 1940, .95, t, "rise" if ts > 1.6 else "float", alpha=.85 * (1 - .55 * cl((ts - 2.2) / 2)))
    o += human(980, 2320, 1.5, t, "point" if ts > .8 else "stand", flip=True, look=(-1, 0), expr="shocked" if ts > .8 else "calm",
               coat="#6a6a72", pants="#6a6a72", skirt="#6a6a72", hair="#e2c29a", skin="#e2c29a")
    if ts > .8:
        p = cl((ts - .8) / .4)
        o += (f'<text x="900" y="1560" font-size="{170 * p:.0f}" font-family="DejaVu Sans" font-weight="bold" fill="#ffe08a" stroke="#0d0f15" '
              f'stroke-width="8" text-anchor="middle" transform="rotate(-6 900 1520)">10!</text>')
    return o


SCENES["priest"] = dict(bg=sky("#0a1020", "#4a5a7a") + moon(1100, 320, 70) + himeji(380, 1500, .55) + well_back(380, 2250, .85),
                        mid=ground(1520, "#1c2420", 9711, pebbles=False),
                        fg=well_front(380, 2250, .85) + grass(2390, "#121a16", 9712),
                        glow=glow(380, 1700, 350, "#bfe8ff", .25) + glow(1100, 320, 230, "#ebe6d0", .25),
                        actor=dict(box=(60, 1200, 1350, 2400), fn=_priest), focus=[.4, .72])


# 8-9 today: dusk, the castle far behind; the old well sealed under an iron grate, and something pale looks up from below
def _today(ts, t):
    k = cl((ts - 3.0) / 3.0)
    return okiku(675, 2560 - 160 * k, 1.1, t, "rise", alpha=.25 + .35 * k, look=(0, 1))


SCENES["today"] = dict(bg=sky("#2a2a4a", "#c89a7a") + himeji(675, 1450, .7) + treeline(1500, "#2a3430", 9713, 120, 260) + well_back(675, 2300, 1.25, frame=False),
                       mid=ground(1500, "#3a4434", 9714) + f'<rect x="1080" y="1950" width="160" height="110" fill="#6a5a44" {OUT}/><rect x="1150" y="2060" width="20" height="160" fill="#4a3a2a" {OUT}/>',
                       fg=well_front(675, 2300, 1.25, grate=True) + grass(2390, "#1e2a1c", 9715),
                       glow=glow(675, 1990, 300, "#bfe8ff", .2),
                       actor=dict(box=(300, 1500, 1050, 2400), fn=_today), focus=[.5, .72])
