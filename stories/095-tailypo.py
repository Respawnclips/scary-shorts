"""Scenes for 095-tailypo (Appalachian folktale, USA).
Animated: the Tailypo (new tailypo() rig: prowl / run / crouch / scratch / rear / stand, tail on or cut off, whispering mouth),
the old man (human rig: stand / chop with hatchet / wash = stirring the pot / scared), his three hounds (small dog rig below)."""
import math
from toon import *
from toon import _plate

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
OLD = dict(coat="#5a4a36", pants="#2e3440", hair="#d8d4cc", beard="#d8d4cc", skin="#e2c29a")
LOG, LOG2 = "#6a4a30", "#4a3220"


def dog(x, y, s=1.0, t=0.0, mode="lie", flip=False, col="#8a5a30", ear="#4a2c18"):
    """Floppy-eared hunting hound, side view facing right. mode: lie (head up, tail wagging) | run (bounding)."""
    f = -1 if flip else 1
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "run":
        ph = t * 12
        bob = -abs(sn(ph)) * 26
        o += f'<g transform="translate(0,{bob:.1f}) rotate({sn(ph) * 4:.1f})">'
        for hx, a in ((-80, sn(ph) * 40), (-60, sn(ph + .6) * 40), (80, -sn(ph) * 40), (100, -sn(ph + .6) * 40)):
            o += f'<g transform="translate({hx},-90) rotate({a:.1f})"><path d="M-12,0 L12,0 L8,90 L-8,90Z" fill="{col}"/><ellipse cx="6" cy="92" rx="16" ry="8" fill="{col}"/></g>'
        o += f'<path d="M-120,-110 Q-200,{-150 + sn(ph) * 20:.0f} -230,{-120 + sn(ph) * 20:.0f}" fill="none" stroke="#0d0f15" stroke-width="22" stroke-linecap="round"/>'
        o += f'<path d="M-120,-110 Q-200,{-150 + sn(ph) * 20:.0f} -230,{-120 + sn(ph) * 20:.0f}" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
        o += f'<ellipse cx="0" cy="-110" rx="140" ry="50" fill="{col}"/>'
        o += f'<g transform="translate(150,-150)"><ellipse cx="0" cy="0" rx="48" ry="38" fill="{col}"/><path d="M30,-6 Q90,0 84,30 Q50,40 20,26Z" fill="{col}"/>'
        o += f'<circle cx="86" cy="18" r="9" fill="#14161b"/><circle cx="10" cy="-8" r="7" fill="#14161b"/><path d="M-30,-20 Q-50,40 -14,56 Q-6,20 -6,-20Z" fill="{ear}"/></g>'
        return o + '</g></g>'
    wag = sn(t * 9) * 22
    lift = sn(t * 1.3) * 6
    o += f'<path d="M-130,-40 Q-200,{-90 + wag:.0f} -230,{-110 + wag:.0f}" fill="none" stroke="#0d0f15" stroke-width="22" stroke-linecap="round"/>'
    o += f'<path d="M-130,-40 Q-200,{-90 + wag:.0f} -230,{-110 + wag:.0f}" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
    o += f'<path d="M-150,0 Q-160,-90 -40,-90 Q90,-96 120,-40 Q130,0 100,0Z" fill="{col}"/>'
    o += f'<path d="M60,-6 h120 v-6 Q150,-24 60,-24Z" fill="{col}"/>'
    o += f'<g transform="translate(120,{-110 + lift:.1f})"><ellipse cx="0" cy="0" rx="48" ry="40" fill="{col}"/><path d="M30,-4 Q96,4 88,34 Q52,44 20,28Z" fill="{col}"/>'
    blink = 1 if (t % 3.1) > .12 else .1
    o += f'<circle cx="90" cy="20" r="9" fill="#14161b"/><ellipse cx="12" cy="-8" rx="7" ry="{7 * blink:.1f}" fill="#14161b"/><path d="M-26,-22 Q-50,44 -12,58 Q-4,20 -4,-22Z" fill="{ear}"/></g>'
    return o + '</g>'


def log_wall(col=LOG, dark=LOG2):
    o = f'<rect width="1350" height="2400" fill="{col}"/>'
    for yy in range(40, 2400, 96):
        o += f'<rect x="-10" y="{yy}" width="1370" height="70" rx="34" fill="{col}" stroke="#2a1c12" stroke-width="6"/>'
        o += f'<path d="M-10,{yy + 80} H1370" stroke="{dark}" stroke-width="22"/>'
    return o


def fireplace(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    o += '<rect x="-260" y="-1500" width="520" height="1500" fill="#6a6a72"/>'
    for r in range(0, 1500, 90):
        off = 60 if (r // 90) % 2 else 0
        o += "".join(f'<rect x="{-260 + off + k * 120}" y="{-90 - r}" width="120" height="90" fill="#7a7a82" stroke-width="4"/>' for k in range(-1, 5) if -260 + off + k * 120 < 260)
    o += '<rect x="-290" y="-470" width="580" height="50" fill="#4a3a30"/><path d="M-180,0 V-360 Q0,-430 180,-360 V0Z" fill="#14100e"/>'
    return o + '</g>'


def fire(x, y, t, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})">'
    o += '<path d="M-110,0 l220,-30 M-110,-30 l220,30" stroke="#3a2418" stroke-width="30" fill="none"/>'
    for i, (col, k) in enumerate((("#e8402a", 1.0), ("#ff9a3a", .72), ("#ffe07a", .42))):
        h = 230 * k * (0.85 + 0.15 * sn(t * 7 + i))
        o += (f'<path d="M{-100 * k:.0f},-10 Q{-110 * k:.0f},{-h * .6:.0f} {sn(t * 5 + i) * 20:.0f},{-h:.0f} '
              f'Q{30 * k:.0f},{-h * .5:.0f} {50 * k:.0f},{-h * .7:.0f} Q{110 * k:.0f},{-h * .4:.0f} {100 * k:.0f},-10Z" fill="{col}" stroke="{"#0d0f15" if k == 1 else "none"}" stroke-width="5"/>')
    return o + '</g>'


def floor(y=2100, col="#4a3424"):
    o = f'<rect x="-10" y="{y}" width="1370" height="{2410 - y}" fill="{col}" {OUT}/>'
    o += "".join(f'<path d="M-10,{yy} H1370" stroke="#2a1c12" stroke-width="5"/>' for yy in range(y + 70, 2400, 80))
    return o


def chimney(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-150,0 L-130,-900 L130,-900 L150,0Z" fill="#6a6a72"/>'
    for r in range(0, 900, 80):
        off = 50 if (r // 80) % 2 else 0
        o += "".join(f'<rect x="{-140 + off + k * 100}" y="{-80 - r}" width="100" height="80" fill="#7a7a82" stroke-width="4"/>' for k in range(0, 3) if -140 + off + k * 100 < 120)
    o += '<rect x="-160" y="-940" width="320" height="50" fill="#5a5a62"/><path d="M-90,0 V-240 Q0,-290 90,-240 V0Z" fill="#14100e"/>'
    return o + '</g>'


def bedframe(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-420" y="-260" width="40" height="260" fill="#5a3a22"/>'
            f'<rect x="380" y="-160" width="40" height="160" fill="#5a3a22"/><rect x="-400" y="-190" width="800" height="70" fill="#7a5232"/>'
            f'<rect x="-400" y="-120" width="800" height="120" fill="#0b0a0c" stroke="none"/></g>')


# 0 cabin: the lonely log cabin in the woods; the Tailypo, up on its hind legs, rakes its claws down the wall
CAB_X, CAB_Y = 760, 2150


def _cabin(ts, t):
    o = ""
    k = cl(ts / 3.5)
    for i in range(4):                                       # fresh scratch marks appear on the logs
        kk = cl(k * 4 - i)
        if kk > 0:
            x0 = 410 + i * 26
            o += f'<path d="M{x0},1830 l{-8 * kk:.0f},{150 * kk:.0f}" stroke="#e8d8b4" stroke-width="9" stroke-linecap="round"/>'
    return o + tailypo(255, 2190, .95, t, "scratch", look=(1, -.2))


SCENES["cabin"] = dict(bg=sky("#070b1a", "#26324c") + stars(9501, 55, 1000) + moon(1080, 380, 90) + pineline(1900, "#0e1a18", 9502, 400, 760),
                       mid=ground(CAB_Y, "#1c241c", 9503, pebbles=False) + cabin(CAB_X, CAB_Y, 1.55, lit="#f3c555") + pine(1290, 2250, 900, "#0c1614", 9504),
                       fg=grass(2390, "#121c16", 9505) + bush(90, 2380, 1.4, "#14201a"),
                       glow=glow(1080, 380, 280, "#ebe6d0", .25) + glow(CAB_X - 195, CAB_Y - 225, 220, "#ffd27a", .35),
                       actor=dict(box=(0, 1500, 640, 2260), fn=_cabin), focus=[.35, .72])


# 1-2 inside: the old man warms himself by the fire with his three hounds; then the Tailypo squeezes in through a crack and creeps closer
def _inside(ts, t):
    o = fire(330, 2060, t, 1.0)
    o += dog(560, 2250, .7, t, "lie", col="#8a5a30") + dog(200, 2270, .62, t + 1.3, "lie", col="#5a4a3a", ear="#2a2018")
    o += dog(900, 2280, .66, t + .6, "lie", flip=True, col="#a87a48")
    k = cl((ts - 3.6) / 3.0)
    look_r = ts > 3.4
    o = human(700, 2160, 1.45, t, "stand", look=(1, 0) if look_r else (-1, 0), expr="shocked" if ts > 5.2 else "calm", **OLD) + o
    if ts > 3.0:
        x = 1330 - 330 * k
        o += tailypo(x, 2200, .75, t, "prowl" if k < 1 else "crouch", flip=True, look=(-1, 0), mouth=.2)
    return o


SCENES["inside"] = dict(bg=log_wall() + fireplace(330, 2100, 1.0) + f'<path d="M1180,1400 L1215,1800 L1190,2100 L1230,2100 L1245,1800 L1210,1400Z" fill="#0b0a0c" {OUT}/>',
                        mid=floor(2100),
                        fg=f'<rect x="1150" y="1300" width="40" height="1100" fill="{LOG2}" {OUT}/>',
                        glow=glow(330, 1950, 520, "#ff9a3a", .4),
                        actor=dict(box=(40, 1400, 1350, 2400), fn=_inside), focus=[.6, .78], fog=False)


# 3 chop: the hatchet comes down; the tail drops to the floor and the Tailypo bolts away without it
CUT = 1.72


def _chop(ts, t):
    if ts < CUT:
        man = human(320, 2240, 1.6, ts, "chop", hold="hatchet", expr="grin", look=(1, .5), **OLD)
        beast = tailypo(820, 2250, .85, t, "crouch", look=(-1, 0), mouth=.5)
        return beast + man
    k = ts - CUT
    man = human(320, 2240, 1.6, t, "stand", hold="hatchet", expr="shocked", look=(1, 0), **OLD)
    x = 820 + k * 420
    beast = tailypo(x, 2250 - abs(sn(k * 8)) * 20, .85, t, "run", tail=0, mouth=.9) if x < 1600 else ""
    tail_piece = (f'<g transform="translate(590,2268) rotate({sn(t * 14) * 8 * max(0, 1 - k):.1f})"><path d="M0,0 C-60,-10 -140,40 -240,-20" fill="none" stroke="#0d0f15" stroke-width="40" stroke-linecap="round"/>'
                  f'<path d="M0,0 C-60,-10 -140,40 -240,-20" fill="none" stroke="#3e3a40" stroke-width="28" stroke-linecap="round"/>'
                  + "".join(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#5e5660"/>' for cx, cy in ((-60, 4), (-120, 12), (-180, 0))) + '</g>')
    return tail_piece + beast + man


SCENES["chop"] = dict(bg=log_wall("#5e422c", "#3e2a1c") + '<rect x="900" y="900" width="280" height="300" fill="#0d1424" stroke="#2a1c12" stroke-width="30"/>'
                      + '<path d="M1040,900 V1200 M900,1050 H1180" stroke="#2a1c12" stroke-width="16"/>',
                      mid=floor(2160, "#4a3424"),
                      fg="", glow=glow(200, 1800, 600, "#ff9a3a", .3),
                      actor=dict(box=(0, 950, 1350, 2400), fn=_chop), focus=[.45, .72], fog=False)


# 4 supper: the old man stirs his pot over the fire, the striped tail poking out; two yellow eyes watch through the window
def _supper(ts, t):
    o = fire(380, 2080, t, .9)
    o += (f'<g {OUT}><path d="M240,1890 H520 L500,2030 Q380,2070 260,2030Z" fill="#3a3a44"/><ellipse cx="380" cy="1890" rx="140" ry="26" fill="#6a5a3a"/>'
          f'<path d="M380,1890 Q{420 + sn(t * 2) * 10:.0f},1760 {480 + sn(t * 2.3) * 16:.0f},1700" fill="none" stroke="#0d0f15" stroke-width="34" stroke-linecap="round"/>'
          f'<path d="M380,1890 Q{420 + sn(t * 2) * 10:.0f},1760 {480 + sn(t * 2.3) * 16:.0f},1700" fill="none" stroke="#3e3a40" stroke-width="22" stroke-linecap="round"/>'
          f'<path d="M240,1880 Q200,1700 380,1600 M520,1880 Q560,1700 380,1600" fill="none" stroke-width="8"/></g>')
    for i in range(4):
        u = (t * .5 + i / 4) % 1
        o += f'<circle cx="{380 + sn(t + i) * 40:.0f}" cy="{1850 - u * 400:.0f}" r="{20 + u * 40:.0f}" fill="#d8d4cc" opacity="{(1 - u) * .45:.2f}" stroke="none"/>'
    o += human(700, 2250, 1.5, t, "wash", flip=True, expr="grin", look=(-1, .5), **OLD)
    blink = .1 if (t % 2.7) < .15 else 1
    o += (f'<ellipse cx="1010" cy="1050" rx="24" ry="{24 * blink:.1f}" fill="#ffd84a" stroke="#0d0f15" stroke-width="4"/>'
          f'<ellipse cx="1080" cy="1050" rx="24" ry="{24 * blink:.1f}" fill="#ffd84a" stroke="#0d0f15" stroke-width="4"/>'
          + (f'<circle cx="{1010 - 6 + sn(t) * 4:.0f}" cy="1052" r="10" fill="#0d0f15"/><circle cx="{1080 - 6 + sn(t) * 4:.0f}" cy="1052" r="10" fill="#0d0f15"/>' if blink > .5 else ""))
    return o


SCENES["supper"] = dict(bg=log_wall() + fireplace(380, 2120, .95) + '<rect x="900" y="900" width="300" height="320" fill="#0b1020" stroke="#2a1c12" stroke-width="30"/>',
                        mid=floor(2120) + f'<rect x="980" y="1980" width="300" height="30" fill="#7a5232" {OUT}/><rect x="1000" y="2010" width="24" height="240" fill="#5a3a22" {OUT}/><rect x="1236" y="2010" width="24" height="240" fill="#5a3a22" {OUT}/>'
                        + _plate(1130, 1975, 1.0, 0, "#d8d0c0", "#8a5a30"),
                        fg='<path d="M1050,900 V1220 M900,1060 H1200" stroke="#2a1c12" stroke-width="16"/>',
                        glow=glow(380, 1950, 520, "#ff9a3a", .4) + glow(1045, 1050, 160, "#ffd84a", .25),
                        actor=dict(box=(130, 1000, 1350, 2400), fn=_supper), focus=[.4, .72], fog=False)


# 5-6 door: the Tailypo stands at the cabin door whispering for its tail; then the hounds burst out and chase it into the dark hollow
OUT_T = 5.4


def _door(ts, t):
    if ts < OUT_T:
        return tailypo(560, 2230, 1.0, t, "rear", tail=0, look=(1, 0), mouth=.25 + .55 * abs(sn(t * 5)))
    k = ts - OUT_T
    o = tailypo(560 - k * 520, 2230, 1.0, t, "run", flip=True, tail=0)
    for i, col in enumerate(("#8a5a30", "#5a4a3a", "#a87a48")):
        dx = 900 - (k - .35 - i * .3) * 560
        if k > .35 + i * .3:
            o += dog(dx, 2260 + i * 40, .75, t + i, "run", flip=True, col=col)
    return o


SCENES["door"] = dict(bg=sky("#060914", "#1e2840") + stars(9506, 40, 900) + pineline(1700, "#0c1614", 9507, 300, 600),
                      mid=ground(2150, "#182018", 9508, pebbles=False)
                      + f'<rect x="760" y="900" width="700" height="1300" fill="{LOG}" {OUT}/>' + "".join(f'<path d="M760,{yy} H1460" stroke="#2a1c12" stroke-width="6"/>' for yy in range(950, 2200, 70))
                      + f'<path d="M880,2200 V1400 H1180 V2200Z" fill="#2a1a10" {OUT}/><path d="M900,2200 V1420 H1160 V2200Z" fill="#ffcf6a" opacity=".9"/>'
                      + f'<path d="M700,880 L1460,700 V900Z" fill="#3a2a22" {OUT}/>',
                      fg=grass(2390, "#101a14", 9509) + pine(60, 2420, 1300, "#08100e", 9510),
                      glow=glow(1030, 1800, 450, "#ffcf6a", .35),
                      actor=dict(box=(0, 1300, 1350, 2400), fn=_door), focus=[.55, .75])


# 7 bed: the old man sits up in bed, shaking; eyes blink under the bed, then the Tailypo rises beside him
def _bed(ts, t):
    o = human(560, 2010, 1.35, t, "scared", expr="shocked", look=(1, .4), **OLD)
    o += (f'<path d="M260,1850 Q560,1790 930,1850 L960,2030 H240Z" fill="#7a3a3a" {OUT}/>'
          '<path d="M300,1890 H920 M290,1950 H940" stroke="#a85a4a" stroke-width="10"/>')
    blink = .1 if (t % 2.3) < .15 else 1
    for ex in (520, 590):
        o += f'<ellipse cx="{ex}" cy="2180" rx="20" ry="{20 * blink:.1f}" fill="#ffd84a" stroke="#0d0f15" stroke-width="4"/>'
    k = cl((ts - 1.2) / 1.2)
    if k > 0:
        o = tailypo(1080, 2280 + (1 - k) * 500, .95, t, "rear", flip=True, tail=0, mouth=.9, look=(-1, 0)) + o
    return o


SCENES["bed"] = dict(bg=log_wall("#3a2a20", "#24180f") + '<rect x="160" y="700" width="260" height="300" fill="#0b1020" stroke="#1a120c" stroke-width="30"/>' + moon(290, 820, 40),
                     mid=floor(2240, "#2e2018") + bedframe(600, 2240, 1.0),
                     fg="",
                     glow=glow(290, 820, 260, "#bfd0ff", .2) + glow(560, 2180, 160, "#ffd84a", .2),
                     actor=dict(box=(180, 1050, 1350, 2400), fn=_bed), focus=[.55, .7], fog=False)


# 8-9 chimney: morning mist, only the stone chimney stands; on top sits the Tailypo, its long tail back again, whispering
def _chim(ts, t):
    return tailypo(690, 1058, .8, t, "stand", tail=1.0, mouth=.15 + .3 * abs(sn(t * 3)), look=(sn(t * .7), .2))


SCENES["chimney"] = dict(bg=sky("#1a2234", "#8a8a9a") + clouds(9511, "#2a3244", 4, 800, .5) + pineline(1800, "#1a2422", 9512, 300, 700),
                         mid=ground(2150, "#2a3226", 9513) + chimney(675, 2200, 1.22)
                         + "".join(f'<rect x="{x}" y="2150" width="{w}" height="30" rx="10" fill="#2a1c12" stroke="#0d0f15" stroke-width="6" transform="rotate({r} {x} 2150)"/>' for x, w, r in ((240, 260, 8), (930, 300, -6), (380, 180, -12))),
                         fg=grass(2390, "#1a2218", 9514),
                         glow=glow(675, 1300, 500, "#d8dcea", .2),
                         actor=dict(box=(380, 540, 1100, 1110), fn=_chim), focus=[.5, .42])
