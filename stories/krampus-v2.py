"""Scenes for krampus-v2 (Krampus, Alpine winter folklore; second, fully redrawn version of 035).
Animated: Krampus (new detailed rig), Saint Nicholas, a child, runners (human rig). SFX: cowbells and chains."""
import math, random
import numpy as np
from toon import *

SCENES = {}
sn = math.sin
ND = 'stroke="none"'
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) ** 2 * (3 - 2 * cl(v))


# ------------------------------------------------------------------ fur
def fur_shape(pts, amp=13, step=26, seed=1, skip=()):
    """Closed smooth outline through pts with fur tufts that hang down and outwards. Returns path data (static: build once)."""
    r = random.Random(seed); n = len(pts); P = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        L = math.hypot(p2[0] - p1[0], p2[1] - p1[1]); m = max(1, round(L / step))
        for j in range(m):
            u = j / m
            P.append(tuple(.5 * (2 * p1[k] + (p2[k] - p0[k]) * u + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * u * u + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * u ** 3) for k in (0, 1)))
    ar = sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P))); sg = 1 if ar > 0 else -1
    d = f'M{P[0][0]:.0f},{P[0][1]:.0f} '
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
        nx, ny = dy / L * sg, -dx / L * sg; q = amp * r.uniform(.6, 1.35)
        tx, ty = (a[0] + b[0]) / 2 + nx * q, (a[1] + b[1]) / 2 + ny * q + q * .7
        d += f'Q{a[0] + nx * q * .5:.0f},{a[1] + ny * q * .5:.0f} {tx:.0f},{ty:.0f} Q{(tx + b[0]) / 2:.0f},{(ty + b[1]) / 2 - 2:.0f} {b[0]:.0f},{b[1]:.0f} '
    return d + 'Z'


def tufts(box, n, seed, L=22):
    """Loose fur strokes inside a box, as path data."""
    r = random.Random(seed); x0, y0, x1, y1 = box; d = ''
    for _ in range(n):
        x, y, q = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.6, 1.3) * L
        d += f'M{x:.0f},{y:.0f} q{q * .12:.0f},{q * .6:.0f} {r.uniform(-.3, .3) * q:.0f},{q:.0f} '
    return d


F_THIGH = fur_shape([(-40, -30), (0, -46), (44, -26), (50, 40), (34, 112), (8, 130), (-20, 112), (-44, 40)], 12, 24, 2)
F_SHANK = fur_shape([(-22, -10), (22, -12), (22, 40), (14, 92), (0, 100), (-14, 92), (-20, 40)], 9, 20, 3)
F_UP = fur_shape([(-34, 0), (0, -34), (36, 0), (34, 70), (24, 128), (0, 142), (-24, 128), (-34, 70)], 12, 24, 4)
F_FORE = fur_shape([(-24, -10), (24, -10), (27, 50), (19, 104), (0, 112), (-19, 104), (-27, 50)], 10, 20, 5)
F_BODY = fur_shape([(-60, 20), (-78, -60), (-92, -150), (-104, -226), (-60, -272), (0, -286), (60, -272), (104, -226), (92, -150), (78, -60), (60, 20), (0, 38)], 17, 30, 6)
F_BELLY = fur_shape([(-34, -20), (-48, -110), (-40, -200), (0, -224), (40, -200), (48, -110), (34, -20), (0, -2)], 12, 26, 7)
F_MANE = fur_shape([(-74, -30), (-60, -84), (0, -104), (60, -84), (74, -30), (76, 30), (50, 78), (0, 100), (-50, 78), (-76, 30)], 18, 26, 8)
F_BEARD = fur_shape([(-30, 30), (0, 40), (30, 30), (26, 66), (10, 96), (0, 116), (-10, 96), (-26, 66)], 9, 18, 9)
T_BODY = tufts((-80, -240, 80, 0), 46, 1); T_LIMB = tufts((-26, 0, 26, 100), 12, 2, 18); T_MANE = tufts((-64, -70, 64, 70), 22, 3)


def horn(sg, c="#b9a27a"):
    d = tint(c, -.5)
    o = f'<g transform="scale({sg},1)"><path d="M14,-74 Q22,-150 84,-172 Q150,-184 160,-126 Q162,-92 132,-86 Q144,-112 124,-128 Q92,-142 68,-104 Q56,-84 52,-58 Q30,-52 14,-74Z" fill="{c}"/>'
    o += f'<path d="M40,-60 Q48,-116 92,-138 Q130,-150 144,-116 Q146,-96 132,-86 Q144,-112 124,-128 Q92,-142 68,-104 Q56,-84 52,-58Z" fill="{d}" {ND} opacity=".65"/>'
    o += f'<path d="M19,-98 Q36,-106 54,-88 M28,-124 Q48,-126 64,-106 M44,-146 Q62,-142 76,-120 M68,-163 Q82,-154 92,-134 M96,-173 Q104,-158 108,-134 M124,-172 Q124,-154 122,-134 M146,-158 Q138,-146 130,-126" fill="none" stroke="{d}" stroke-width="4.5"/>'
    return o + f'<path d="M24,-90 Q32,-140 80,-162" fill="none" stroke="{tint(c, .4)}" stroke-width="5" opacity=".7"/></g>'


def khead(t, look=(0.0, 0.0), mouth=.4, tongue=1.0, blinkoff=0.0, skin="#6e3f34", fur="#33261f", eyec="#ffb52a", wood=False, open_eyes=True):
    """Front view of the head, chin about 60 below the origin. mouth 0-1, tongue 0-1. wood=True: the carved mask of a runner."""
    lx, ly = look; sd, dk, hi = tint(skin, -.35), tint(skin, -.65), tint(skin, .25); fl = tint(fur, .28)
    bl = .08 if not wood and ((t + blinkoff) % 4.1) < .13 else 1.0
    o = f'<path d="{F_MANE}" fill="{fur}"/><path d="{T_MANE}" fill="none" stroke="{fl}" stroke-width="4"/>' + horn(-1) + horn(1)
    for sg in (-1, 1):
        o += f'<g transform="translate({54 * sg},-30) scale({sg},1) rotate({sn(t * 2.3 + sg) * 4:.1f})"><path d="M-8,-14 Q34,-46 82,-34 Q62,4 -4,18Z" fill="{fur}" stroke-width="5"/><path d="M4,-6 Q34,-26 64,-26 Q44,0 4,8Z" fill="{sd}" stroke-width="3"/></g>'
    jy = 20 * mouth
    # lower jaw + beard, mouth, tongue
    o += f'<g transform="translate(0,{jy:.1f})"><path d="{F_BEARD}" fill="{fur}"/><path d="M-12,52 q4,20 2,34 M4,54 q0,24 -2,44 M16,50 q-2,16 -6,30" fill="none" stroke="{fl}" stroke-width="4"/><path d="M-44,8 Q-42,48 -18,60 Q0,68 18,60 Q42,48 44,8Z" fill="{skin}" stroke-width="5"/><path d="M12,14 Q30,30 14,61 Q38,50 42,10Z" fill="{sd}" {ND} opacity=".7"/></g>'
    o += f'<path d="M-39,14 Q0,34 39,14 Q38,{32 + jy * 1.2:.0f} 20,{42 + jy * 1.1:.0f} Q0,{48 + jy * 1.1:.0f} -20,{42 + jy * 1.1:.0f} Q-38,{32 + jy * 1.2:.0f} -39,14Z" fill="#240a0c" stroke-width="4"/>'
    for tx in (-24, -12, 0, 12, 24): o += f'<path d="M{tx - 6},{43 + jy * 1.05 - abs(tx) * .22:.0f} l5,-12 l6,12Z" fill="#d8c896" stroke-width="2"/>'
    if tongue > .02:
        q = sn(t * 3.1) * 9; q2 = sn(t * 3.1 - 1) * 20; L = tongue
        yb = 34 + jy * .6
        o += (f'<path d="M-15,{yb:.0f} Q{-18 + q * .4:.0f},{yb + 50 * L:.0f} {-13 + q:.0f},{yb + 84 * L:.0f} Q{-6 + q2:.0f},{yb + 122 * L:.0f} {8 + q2 * 1.4:.0f},{yb + 134 * L:.0f} Q{12 + q2:.0f},{yb + 106 * L:.0f} {14 + q:.0f},{yb + 80 * L:.0f} Q{18 + q * .4:.0f},{yb + 46 * L:.0f} 15,{yb:.0f} Q0,{yb - 9:.0f} -15,{yb:.0f}Z" fill="#c22c36" stroke-width="4.5"/>'
              f'<path d="M0,{yb + 4:.0f} Q{q * .4:.0f},{yb + 50 * L:.0f} {q:.0f},{yb + 84 * L:.0f}" fill="none" stroke="#7a1420" stroke-width="4"/><path d="M-8,{yb + 8:.0f} Q{-10 + q * .3:.0f},{yb + 36 * L:.0f} {-7 + q * .8:.0f},{yb + 66 * L:.0f}" fill="none" stroke="#f07a7a" stroke-width="4" opacity=".8"/>')
    # face
    o += (f'<path d="M-52,-34 Q-50,-82 0,-84 Q50,-82 52,-34 Q54,-10 46,10 Q42,26 30,24 Q14,16 0,20 Q-14,16 -30,24 Q-42,26 -46,10 Q-54,-10 -52,-34Z" fill="{skin}" stroke-width="5"/>'
          f'<path d="M22,-80 Q40,-30 22,18 Q36,28 44,12 Q54,-10 50,-36 Q46,-74 22,-80Z" fill="{sd}" {ND} opacity=".7"/>'
          f'<path d="M-34,-68 Q0,-80 34,-68 M-26,-58 Q0,-68 26,-58" fill="none" stroke="{sd}" stroke-width="4.5"/><path d="M-46,-14 Q-34,-4 -30,12 M46,-14 Q34,-4 30,12 M-40,-22 q-2,14 4,22" fill="none" stroke="{dk}" stroke-width="4"/>')
    for sg in (-1, 1):
        ex = 24 * sg; px, py = ex + lx * 5, -30 + ly * 3
        o += f'<path d="M{ex - 19 * sg},-26 Q{ex - 4 * sg},-50 {ex + 21 * sg},-40 Q{ex + 24 * sg},-16 {ex},-13 Q{ex - 16 * sg},-14 {ex - 19 * sg},-26Z" fill="#1a0c0a" {ND} opacity=".85"/>'
        if bl < .5 or not open_eyes: o += f'<path d="M{ex - 14},-28 Q{ex},-22 {ex + 14},-28" fill="none" stroke="{sd}" stroke-width="6"/>'
        else:
            o += (f'<circle cx="{ex}" cy="-30" r="24" fill="{eyec}" opacity=".2" {ND}/><path d="M{ex - 15 * sg},-25 Q{ex},-46 {ex + 16 * sg},-36 Q{ex + 8 * sg},-16 {ex - 15 * sg},-25Z" fill="#fff0b0" stroke-width="3"/>'
                  f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7.4" fill="{eyec}" {ND}/><ellipse cx="{px:.1f}" cy="{py:.1f}" rx="2.6" ry="6.6" fill="#120806" {ND}/><circle cx="{px - 3:.1f}" cy="{py - 3:.1f}" r="1.9" fill="#fff" {ND}/>')
        o += f'<path d="M{ex - 19 * sg},-26 Q{ex - 10 * sg},-44 {ex + 26 * sg},-54 L{ex + 24 * sg},-40 Q{ex},-40 {ex - 17 * sg},-20Z" fill="{fur if not wood else sd}" stroke-width="4"/>'       # brow
    o += (f'<path d="M-9,-30 Q-13,-8 -24,2 Q-24,14 -10,11 Q0,16 10,11 Q24,14 24,2 Q13,-8 9,-30Z" fill="{tint(skin, .1)}" stroke-width="4"/><path d="M-19,6 q6,-7 10,1 M19,6 q-6,-7 -10,1" fill="#160808" stroke-width="3"/><path d="M-9,-20 h18 M-12,-10 h24" fill="none" stroke="{sd}" stroke-width="3.5"/><path d="M-4,-26 Q-6,-10 -8,0" fill="none" stroke="{hi}" stroke-width="4" opacity=".8"/>'
          f'<path d="M-33,17 l5,24 l8,-21Z M33,17 l-5,24 l-8,-21Z" fill="#efe2b8" stroke-width="3"/><path d="M-15,19 l4,10 l5,-9Z M15,19 l-4,10 l-5,-9Z M-3,21 l3,8 l4,-8Z" fill="#d8c896" stroke-width="2"/>')
    if wood: o += f'<path d="M-44,-60 Q-20,-48 -8,-62 M-48,-4 Q-40,8 -42,18 M16,-74 Q30,-62 46,-62 M36,-10 Q44,0 40,14 M-12,-76 V-64 M4,-80 V-66" fill="none" stroke="{dk}" stroke-width="3"/><path d="M-52,-36 l-6,-2 M52,-36 l6,-2" stroke="#c9b48a" stroke-width="7"/>'
    return o


def bell(x, y, s=1.0, a=0.0, c="#b88a34"):
    return (f'<g transform="translate({x},{y}) rotate({a:.1f}) scale({s})"><path d="M-7,-6 h14" stroke-width="8"/><path d="M-13,0 Q-16,30 -24,44 H24 Q16,30 13,0 Q0,-8 -13,0Z" fill="{c}" stroke-width="5"/><path d="M4,-4 Q8,28 8,44 H23 Q15,30 12,0Z" fill="{tint(c, -.4)}" {ND} opacity=".7"/>'
            f'<path d="M-7,6 Q-9,26 -14,38" fill="none" stroke="{tint(c, .5)}" stroke-width="4"/><circle cx="0" cy="50" r="6" fill="#2a1c10" stroke-width="3"/></g>')


def chain(x0, y0, n, t, ph=0.0, amp=8, s=1.0):
    """Hanging iron links, each its own ring."""
    o = ''; x, y = x0, y0
    for i in range(n):
        a = sn(t * 2.4 + ph - i * .35) * amp * (.4 + i / n); L = 25 * s
        nx, ny = x - math.sin(math.radians(a)) * L, y + math.cos(math.radians(a)) * L
        o += f'<g transform="translate({(x + nx) / 2:.1f},{(y + ny) / 2:.1f}) rotate({a:.1f}) scale({s})">' + ('<ellipse rx="9" ry="17" fill="none" stroke="#0d0f15" stroke-width="13"/><ellipse rx="9" ry="17" fill="none" stroke="#8e96a6" stroke-width="6.5"/>' if i % 2 == 0 else '<path d="M0,-15 V15" stroke="#0d0f15" stroke-width="15"/><path d="M0,-14 V14" stroke="#aeb6c4" stroke-width="7"/>') + '</g>'
        x, y = nx, ny
    return o, (x, y)


def basket(kid=False, t=0.0):
    """Wicker back basket (behind his shoulders); kid=True: a child peeks out."""
    c = "#8a6236"; o = ''
    if kid:
        bob = abs(sn(t * 5)) * 7
        o += f'<g transform="translate(0,{-66 - bob:.1f}) rotate({sn(t * 4) * 6:.1f})">' + human(0, 372 * .8, .8, t, "stand", coat="#3d6a9a", hair="#5a3a20", expr="shocked", look=(sn(t * 3), 0)) + '</g>'
    o += f'<path d="M-104,-60 Q-100,120 -76,210 Q0,232 76,210 Q100,120 104,-60Z" fill="{c}"/><path d="M34,-60 Q40,100 26,222 Q60,220 75,210 Q98,120 102,-60Z" fill="{tint(c, -.4)}" {ND} opacity=".7"/>'
    for i in range(8):
        y = -34 + i * 32; w = 102 - i * 3.6
        o += f'<path d="M{-w:.0f},{y} ' + ''.join(f'q{w / 7:.0f},{-11 if (j + i) % 2 else 11} {w * 2 / 7:.0f},0 ' for j in range(7)) + f'" fill="none" stroke="{tint(c, -.55)}" stroke-width="5"/>'
    for j in range(-3, 4): o += f'<path d="M{j * 28},-56 L{j * 21},214" stroke="{tint(c, .25)}" stroke-width="4" opacity=".55"/>'
    o += '<path d="M-110,-62 Q0,-34 110,-62 L108,-42 Q0,-14 -108,-42Z" fill="#a87c48"/><path d="M-90,-52 l12,14 M-60,-46 l12,14 M-30,-42 l12,14 M0,-40 l12,14 M30,-42 l12,13 M60,-46 l12,12" fill="none" stroke-width="4"/>'
    if kid: o += '<g fill="#e2c29a" stroke-width="4"><path d="M-66,-62 q-4,-20 6,-22 q8,0 8,18 q2,-22 10,-20 q8,2 4,24 q4,-14 10,-10 q4,6 -4,20 l-26,4Z"/><path d="M66,-62 q4,-20 -6,-22 q-8,0 -8,18 q-2,-22 -10,-20 q-8,2 -4,24 q-4,-14 -10,-10 q-4,6 4,20 l26,4Z"/></g>'
    return o


def krampus2(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), mouth=.35, tongue=1.0, bask=True, kid=False, right="chain", left="birch", fur="#3a2a22", skin="#6e3f34", tilt=0.0, wood=False, alpha=1.0, k=1.0):
    """Rigged Krampus (~800 units tall with horns, feet at (x, y)): shaggy goat demon, front view, legs step sideways (+x).
    mode: stand | walk (stomping) | run (parade) | raise (right arm up with the birch) | reach (right arm forward, k 0-1). right/left: chain | birch | torch | None."""
    f = -1 if flip else 1; fd, fl = tint(fur, -.42), tint(fur, .24)
    mv = mode in ("walk", "run"); sp = {"walk": 3.4, "run": 7.5}.get(mode, 0); am = 24 if mode == "walk" else 34; ph = t * sp
    bob = -abs(sn(ph)) * (16 if mode == "walk" else 30) if mv else sn(t * 1.7) * 4
    lean = (6 if mode == "walk" else 10) if mv else sn(t * .9) * 1.6
    la, ra, lk, rk = 5, -5, 0, 0
    if mv: la, ra, lk, rk = -sn(ph) * am, sn(ph) * am, max(0, sn(ph + 1.3 + math.pi)) * 34, max(0, sn(ph + 1.3)) * 34

    def leg(a, kk):
        return (f'<g transform="rotate({a - 12:.1f})"><g transform="translate(4,108) rotate({34 + kk:.1f})"><g transform="translate(0,90) rotate({-26 - kk * .4 - a * .3:.1f})">'
                f'<path d="M-15,-14 Q-17,34 -13,58 H15 Q19,34 15,-14Z" fill="{fur}"/><path d="M-19,56 Q-30,86 -34,98 H-3 L1,66 L5,98 H38 Q34,80 19,56 Q0,48 -19,56Z" fill="#1c1614" stroke-width="5"/><path d="M-20,66 Q-26,82 -28,92 M12,64 Q22,80 26,92" fill="none" stroke="#5c4e48" stroke-width="4"/></g>'
                f'<path d="{F_SHANK}" fill="{fur}"/><path d="M4,-8 Q10,40 2,96 Q14,92 16,86 Q22,40 20,-8Z" fill="{fd}" {ND} opacity=".7"/></g>'
                f'<path d="{F_THIGH}" fill="{fur}"/><path d="M14,-34 Q26,40 10,124 Q28,112 33,108 Q48,40 42,-22Z" fill="{fd}" {ND} opacity=".7"/><path d="{T_LIMB}" fill="none" stroke="{fl}" stroke-width="4"/></g>')

    def hand(item, up):
        fg = ''.join(f'<path d="M{hx - 7},24 Q{hx - 8},44 {hx - 5},52 L{hx},70 L{hx + 6},52 Q{hx + 8},42 {hx + 7},24Z" fill="{skin}" stroke-width="4"/><path d="M{hx - 5},50 L{hx},72 L{hx + 6},50 Q{hx},45 {hx - 5},50Z" fill="#1a1412" stroke-width="2.5"/>' for hx in (-17, -3, 11))
        it = ''
        if item == "chain": it, e = chain(0, 40, 9, t, 0 if up else 1)
        if item == "birch":
            r = random.Random(4); it = '<g transform="translate(0,34) rotate(184)">'
            for i in range(15):
                a = (i - 7) * 4.4 + sn(t * 4 + i) * 1.6; L = r.randint(210, 270); xx, yy = math.sin(math.radians(a)) * L, -math.cos(math.radians(a)) * L
                it += f'<path d="M0,20 Q{xx * .3:.0f},{yy * .55:.0f} {xx:.0f},{yy:.0f} M{xx * .6:.0f},{yy * .68:.0f} l{(i % 3 - 1) * 14},-44" fill="none" stroke="#0d0f15" stroke-width="9"/><path d="M0,20 Q{xx * .3:.0f},{yy * .55:.0f} {xx:.0f},{yy:.0f} M{xx * .6:.0f},{yy * .68:.0f} l{(i % 3 - 1) * 14},-44" fill="none" stroke="{("#8a5a34", "#a8744a", "#6e4426")[i % 3]}" stroke-width="4.5"/>'
            it += '<path d="M-13,-60 h26 M-14,-48 h28 M-12,-36 h24" stroke="#a8302a" stroke-width="7"/></g>'
        if item == "torch":
            q = sn(t * 12) * 9
            it = (f'<g transform="translate(0,34) rotate(180)"><rect x="-8" y="-120" width="16" height="190" rx="5" fill="#6a4a2c"/><path d="M-16,-116 h32 l-4,34 h-24Z" fill="#3a2a20"/><path d="M-22,-114 Q-46,{-170 + q * .5:.0f} {q * .6:.0f},{-262 - q:.0f} Q44,{-176 - q * .4:.0f} 22,-114Z" fill="#e8741e" stroke-width="4"/><path d="M-12,-116 Q-24,-156 {q * .4:.0f},{-206 - q * .7:.0f} Q24,-158 12,-116Z" fill="#ffd65a" {ND}/></g>')
        return f'{it}<path d="M-20,-8 Q-28,18 -22,34 Q0,44 21,33 Q27,16 19,-8Z" fill="{skin}" stroke-width="5"/>{fg}<path d="M16,0 Q36,10 32,34 L24,50 L16,34Z" fill="{skin}" stroke-width="4"/>'

    def arm(a, e, item, up=False):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,126) rotate({e:.1f})"><g transform="translate(0,102)">{hand(item, up)}</g><path d="{F_FORE}" fill="{fur}"/><path d="M6,-10 Q14,50 3,108 Q16,104 18,98 Q26,50 22,-6Z" fill="{fd}" {ND} opacity=".7"/>'
                f'<path d="M-24,84 Q0,96 24,84 L23,104 Q0,116 -23,104Z" fill="#5c6472" stroke-width="5"/><circle cx="-10" cy="98" r="3" fill="#c8d0dc" {ND}/><circle cx="8" cy="98" r="3" fill="#c8d0dc" {ND}/></g>'
                f'<path d="{F_UP}" fill="{fur}"/><path d="M10,-24 Q24,60 8,138 Q22,130 24,122 Q36,60 30,-4Z" fill="{fd}" {ND} opacity=".7"/><path d="{T_LIMB}" fill="none" stroke="{fl}" stroke-width="4"/></g>')

    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({f * s:.4f},{s:.4f})" {OUT} opacity="{alpha:.2f}"><ellipse cx="0" cy="2" rx="150" ry="19" fill="#000" opacity=".36" {ND}/><g transform="translate(0,{bob:.1f})">'
    tw = sn(t * 2.2) * 12
    o += f'<g transform="translate(-40,-300) rotate({tw:.1f})"><path d="M0,0 Q-110,30 -120,-60 Q-120,-96 -96,-98" fill="none" stroke-width="22"/><path d="M0,0 Q-110,30 -120,-60 Q-120,-96 -96,-98" fill="none" stroke="{fur}" stroke-width="12"/><path d="M-104,-88 Q-112,-128 -76,-138 Q-60,-108 -84,-86Z" fill="{fd}" stroke-width="5"/></g>'
    if bask: o += f'<g transform="translate({-150 if kid else -34},{-590 if kid else -520}) rotate({lean - (20 if kid else 7) + sn(ph * 2) * 1.5:.1f}) scale({1.2 if kid else 1})">{basket(kid, t)}</g>'
    o += f'<g transform="translate(42,-292)">{leg(ra, rk)}</g><g transform="translate(-42,-292)">{leg(la, lk)}</g>'
    o += f'<g transform="translate(0,-300) rotate({lean:.1f})">'
    sw = sn(ph) * am * .7 if mv else sn(t * 1.3) * 3
    aL = (24 + sw, -26, left); aR = (-24 - sw, 22, right)
    if mode == "raise": aR = (-150 + sn(t * 3) * 9, -16, right)
    if mode == "reach": aR = (-30 - 56 * k + sn(t * 2) * 3, -10, right)
    if mode == "run": aR = (-128 + sn(ph) * 14, -36, right)
    if mode in ("stand", "walk") and left == "birch": aL = (34 + sw * .4, -196 + sn(t * 1.6) * 4, left)
    o += f'<path d="{F_BODY}" fill="{fur}"/><path d="M50,-274 Q78,-140 40,34 Q58,28 62,18 Q80,-60 92,-150 Q104,-210 100,-228 Q76,-262 50,-274Z" fill="{fd}" {ND} opacity=".7"/><path d="{F_BELLY}" fill="{tint(fur, .15)}" stroke-width="3" stroke="{fd}"/><path d="{T_BODY}" fill="none" stroke="{fl}" stroke-width="4.5"/>'
    j = sn(ph * 2) * 16 if mv else sn(t * 3) * 5
    o += '<path d="M-84,-246 Q-40,-120 74,-20 M84,-246 Q40,-120 -74,-20" fill="none" stroke-width="30"/><path d="M-84,-246 Q-40,-120 74,-20 M84,-246 Q40,-120 -74,-20" fill="none" stroke="#5a3420" stroke-width="20"/><path d="M-84,-246 Q-40,-120 74,-20 M84,-246 Q40,-120 -74,-20" fill="none" stroke="#c9964a" stroke-width="3" stroke-dasharray="3 14"/>'
    o += '<circle cx="0" cy="-104" r="20" fill="#8a94a4" stroke-width="5"/><circle cx="0" cy="-104" r="9" fill="#4a525e" stroke-width="3"/>'
    o += '<path d="M-74,-34 Q0,-10 74,-34 L72,-2 Q0,24 -72,-2Z" fill="#4e2c1a"/><path d="M-64,-26 Q0,-4 64,-26" fill="none" stroke="#c9964a" stroke-width="3" stroke-dasharray="3 12"/>'
    for i, bx in enumerate((-52, -18, 18, 52)): o += bell(bx, 4 + (10 if abs(bx) < 30 else 2), 1.0 + (.18 if abs(bx) < 30 else 0), j * (1 if i % 2 else -1) + sn(t * 5 + i) * 3)
    front = f'<g transform="translate(90,-226)">{arm(aR[0], aR[1], aR[2], True)}</g>'
    back = f'<g transform="translate(-90,-226)">{arm(*aL)}</g>'
    head = f'<g transform="translate({look[0] * 7:.1f},-296) rotate({sn(t * 1.0) * 4 + look[0] * 6 + tilt - lean * .6:.1f}) scale(1.22)">{khead(t, look, mouth, tongue, x % 3, skin, fur, wood=wood)}</g>'
    o += back + front + head
    return o + '</g></g></g>'


# ------------------------------------------------------------------ Saint Nicholas
def saint(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), give=0.0):
    """Saint Nicholas: red cope with gold trim over a white robe, mitre, white beard, crosier. Feet at (x, y), ~620 tall."""
    f = -1 if flip else 1; lx, ly = look; red, rd, gold, wh = "#a3262c", "#64141c", "#d9ae4e", "#e9e4d6"; sk, sd = "#e6c09c", "#b08a68"
    w = mode == "walk"; ph = t * 3.2; bob = -abs(sn(ph)) * 7 if w else sn(t * 1.5) * 3; h = sn(ph) * 12 if w else sn(t * 1.1) * 4; bl = .1 if t % 3.9 < .12 else 1
    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({f * s},{s})" {OUT}><ellipse cx="0" cy="3" rx="150" ry="17" fill="#000" opacity=".34" {ND}/>'
    for q, xx in ((0, -26), (math.pi, 26)): o += f'<path d="M{xx - 20 + (sn(ph + q) * 24 if w else 0):.0f},0 q4,-26 26,-24 q30,4 32,24Z" fill="#2a1a14"/>'
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += (f'<path d="M-46,-350 Q-70,-180 {-88 + h:.0f},-18 Q{h:.0f},8 {88 + h:.0f},-18 Q70,-180 46,-350Z" fill="{wh}"/><path d="M-20,-230 Q{-30 + h:.0f},-120 {-36 + h:.0f},-12 M8,-230 Q{8 + h:.0f},-120 {10 + h:.0f},-4 M30,-230 Q{44 + h:.0f},-120 {52 + h:.0f},-12" fill="none" stroke="#a8a290" stroke-width="4"/>'
          f'<path d="M{-82 + h:.0f},-44 Q{h:.0f},-20 {82 + h:.0f},-44" fill="none" stroke="{gold}" stroke-width="12"/><path d="M-14,-330 L{-18 + h * .7:.0f},-60 h36 L14,-330Z" fill="{gold}" stroke-width="4"/><path d="M0,-250 v50 M-14,-228 h28 M{h * .4:.0f},-150 v44 M{-14 + h * .4:.0f},-132 h28" stroke="{red}" stroke-width="8"/>')
    o += (f'<path d="M-30,-372 Q-100,-360 -104,-290 Q-124,-150 {-142 + h:.0f},-26 Q{-100 + h:.0f},-6 {-66 + h:.0f},-20 Q-40,-180 -22,-350Z" fill="{red}"/><path d="M30,-372 Q100,-360 104,-290 Q124,-150 {142 + h:.0f},-26 Q{100 + h:.0f},-6 {66 + h:.0f},-20 Q40,-180 22,-350Z" fill="{red}"/>'
          f'<path d="M70,-350 Q92,-180 {104 + h:.0f},-12 Q{130 + h:.0f},-16 {140 + h:.0f},-27 Q122,-150 101,-290 Q98,-338 70,-350Z" fill="{rd}" {ND} opacity=".8"/><path d="M-80,-310 Q-98,-180 {-112 + h:.0f},-50" fill="none" stroke="{tint(red, .3)}" stroke-width="7" opacity=".7"/><path d="M-58,-300 Q-72,-160 {-90 + h:.0f},-24 M62,-290 Q74,-160 {88 + h:.0f},-24" fill="none" stroke="{rd}" stroke-width="5"/>'
          f'<path d="M-25,-356 Q-44,-180 {-66 + h:.0f},-20 M25,-356 Q44,-180 {66 + h:.0f},-20" fill="none" stroke="#0d0f15" stroke-width="19"/><path d="M-25,-356 Q-44,-180 {-66 + h:.0f},-20 M25,-356 Q44,-180 {66 + h:.0f},-20" fill="none" stroke="{gold}" stroke-width="10"/>')
    glove = '<path d="M-14,-6 Q-22,16 -16,30 Q0,42 18,28 Q22,10 13,-6Z" fill="#f2eee2" stroke-width="4.5"/><path d="M-6,20 v12 M4,21 v12" fill="none" stroke="#9a9484" stroke-width="3"/>'
    def arm(px, a, e, item=''):
        return (f'<g transform="translate({px},-332) rotate({a:.1f})"><g transform="translate(0,92) rotate({e:.1f})">{item}<g transform="translate(0,82)">{glove}</g><path d="M-22,-8 Q-28,50 -34,82 Q0,98 34,82 Q28,50 22,-8 Q0,-22 -22,-8Z" fill="{red}"/><path d="M6,-10 Q14,50 10,90 Q28,88 33,81 Q27,50 21,-6Z" fill="{rd}" {ND} opacity=".75"/><path d="M-33,74 Q0,90 33,74" fill="none" stroke="{gold}" stroke-width="9"/></g>'
                f'<path d="M-26,4 Q-24,-24 0,-24 Q24,-24 26,4 Q28,60 21,96 Q0,114 -21,96 Q-28,60 -26,4Z" fill="{red}"/><path d="M8,-18 Q16,50 5,106 Q18,102 20,94 Q27,60 24,2Z" fill="{rd}" {ND} opacity=".75"/></g>')
    ang = -(-38 - 62)
    staff = f'<g transform="translate(0,98) rotate({ang})">' + ''.join(f'<path d="M0,250 V-130 Q0,-210 56,-210 Q104,-206 98,-160 Q88,-126 56,-142" fill="none" stroke="{c}" stroke-width="{q}"/>' for c, q in (("#0d0f15", 24), (gold, 13))) + f'<circle cx="0" cy="-116" r="17" fill="{gold}"/><path d="M-4,240 V-100" stroke="{tint(gold, .5)}" stroke-width="3"/></g>'
    gift = ''
    if give: gift = '<g transform="translate(0,120) rotate(84)"><rect x="-44" y="-62" width="88" height="72" rx="5" fill="#2f6a4a"/><path d="M0,-62 V10 M-44,-28 H44" stroke="#e8c04a" stroke-width="10"/><path d="M0,-62 q-34,-30 -38,-6 q4,12 38,6 q34,-30 38,-6 q-4,12 -38,6Z" fill="#e8c04a" stroke-width="4"/></g>'
    o += arm(-78, 12 + sn(t * 1.3) * 2, -14) if not give else ''
    o += arm(78, -38, -62, staff) if not give else arm(-78, 14, -20)
    o += f'<path d="M-36,-372 Q0,-340 36,-372 L30,-342 Q0,-322 -30,-342Z" fill="{gold}"/>'
    o += (f'<g transform="translate({lx * 4:.1f},-396) rotate({sn(t * .9) * 3 + lx * 5:.1f}) scale(1.12)"><path d="M-46,-44 Q-60,10 -48,52 Q0,20 48,52 Q60,10 46,-44Z" fill="#dcd8cc"/><path d="M-40,-46 Q-42,-82 0,-82 Q42,-82 40,-46 Q42,-8 24,12 Q0,26 -24,12 Q-42,-8 -40,-46Z" fill="{sk}" stroke-width="5"/><path d="M20,-78 Q34,-30 14,16 Q40,-4 38,-46 Q38,-70 20,-78Z" fill="{sd}" {ND} opacity=".6"/><ellipse cx="-24" cy="-16" rx="10" ry="6" fill="#d0564a" opacity=".35" {ND}/><ellipse cx="25" cy="-16" rx="9" ry="6" fill="#d0564a" opacity=".35" {ND}/>')
    for ex in (-16, 16):
        o += (f'<ellipse cx="{ex}" cy="-32" rx="11" ry="9" fill="#f8f4ea" stroke-width="2.5"/><circle cx="{ex + lx * 4.5:.1f}" cy="{-32 + ly * 3:.1f}" r="5.6" fill="#3f6a86" {ND}/><circle cx="{ex + lx * 4.5:.1f}" cy="{-32 + ly * 3:.1f}" r="3" fill="#0a0a0e" {ND}/><circle cx="{ex + lx * 4.5 - 2:.1f}" cy="{-34.5 + ly * 3:.1f}" r="1.7" fill="#fff" {ND}/><path d="M{ex - 12},-34 Q{ex},-46 {ex + 12},-34" fill="none" stroke-width="4.5"/>' if bl == 1 else f'<path d="M{ex - 11},-31 Q{ex},-25 {ex + 11},-31" fill="none" stroke-width="4"/>')
        o += f'<path d="M{ex - 14},-49 Q{ex},-60 {ex + 14},-49 Q{ex},-51 {ex - 14},-49Z" fill="#f4f1e6" stroke-width="3"/>'
    o += (f'<path d="M-3,-28 Q-12,-12 -6,-9 Q0,-5 7,-10" fill="{tint(sk, .1)}" stroke-width="3.5"/><path d="M-43,-30 Q-50,40 -30,84 Q-12,120 2,128 Q20,116 32,84 Q50,40 43,-30 Q36,-4 18,-4 Q0,-12 -18,-4 Q-36,-4 -43,-30Z" fill="#f4f1e6" stroke-width="5"/><path d="M16,0 Q34,50 4,126 Q22,112 31,84 Q48,40 42,-26 Q36,-6 16,0Z" fill="#b8b4a8" {ND} opacity=".6"/>'
          '<path d="M-26,20 Q-26,60 -14,92 M-8,26 Q-10,70 0,108 M12,24 Q14,60 10,90" fill="none" stroke="#b8b4a8" stroke-width="4"/><path d="M0,-4 Q-16,-14 -32,6 Q-16,8 0,2 Q16,8 32,6 Q16,-14 0,-4Z" fill="#fffdf4" stroke-width="4"/>'
          f'<path d="M-44,-58 Q-56,-120 0,-190 Q56,-120 44,-58 Q0,-74 -44,-58Z" fill="{red}"/><path d="M14,-172 Q40,-116 30,-64 L43,-60 Q52,-116 14,-172Z" fill="{rd}" {ND} opacity=".8"/><path d="M-45,-62 Q0,-80 45,-62 L45,-80 Q0,-98 -45,-80Z" fill="{gold}" stroke-width="4"/><path d="M0,-160 V-94 M-22,-128 H22" stroke="{gold}" stroke-width="13"/><path d="M-38,-104 Q-32,-134 -8,-164" fill="none" stroke="{tint(red, .35)}" stroke-width="5"/></g>')
    if give: o += arm(78, -30 - 40 * give, -18, gift)
    return o + '</g></g>'


def flakes(t, n=46, seed=3, sp=200, dr=-70):
    r = random.Random(seed); o = ''
    for _ in range(n):
        x0, y0, v, q = r.uniform(0, 1350), r.uniform(0, 2400), r.uniform(.5, 1.4), r.choice([3, 4, 6, 8])
        o += f'<circle cx="{(x0 + dr * v * t + sn(t + x0) * 16) % 1350:.0f}" cy="{(y0 + sp * v * t) % 2400:.0f}" r="{q}" fill="#f2f7ff" opacity=".55" {ND}/>'
    return o


# ------------------------------------------------------------------ places in the Alps
def alps(y, seed=3, cols=("#2c3c60", "#1f2c48")):
    r = random.Random(seed); o = ''
    for i, c in enumerate(cols):
        pk = []; x = -120
        while x < 1450: pk.append((x, y - r.randint(330, 700) * (1 - i * .4))); x += r.randint(190, 330)
        d = f'M-140,{y + 40} '; cap = ''; sh = ''
        for (px, py), (qx, qy) in zip(pk, pk[1:]):
            vx, vy = (px + qx) / 2, max(py, qy) + 170 * (1 - i * .3); d += f'L{px:.0f},{py:.0f} L{px + 26:.0f},{py + 60:.0f} L{px + 40:.0f},{py + 66:.0f} L{vx:.0f},{vy:.0f} L{qx - 34:.0f},{qy + 80:.0f} '
            sh += f'M{px:.0f},{py:.0f} L{px + 26:.0f},{py + 60:.0f} L{px + 40:.0f},{py + 66:.0f} L{vx:.0f},{vy:.0f} L{vx:.0f},{y + 40} L{px - 14:.0f},{y + 40} L{px + 14:.0f},{py + 130:.0f}Z '
            cap += f'M{px:.0f},{py:.0f} L{px + 26:.0f},{py + 60:.0f} L{px + 40:.0f},{py + 66:.0f} L{px + 74:.0f},{py + 130:.0f} l-24,-14 l-18,34 l-20,-36 l-22,28 l-14,-30 l-28,26 L{px - 34:.0f},{py + 80:.0f}Z '
        o += f'<path d="{d} L1500,{y + 40}Z" fill="{c}" stroke="{tint(c, -.5)}" stroke-width="4"/><path d="{sh}" fill="{tint(c, -.35)}" opacity=".6"/><path d="{cap}" fill="#cdd9ec" opacity="{.85 - i * .15}"/>'
    return texture(o, .01, .02, .3, seed)


def snowy_pine(x, y, h, seed=1, c="#16282c"):
    r = random.Random(seed); o = f'<rect x="{x - h * .025:.0f}" y="{y - h * .16:.0f}" width="{h * .05:.0f}" height="{h * .16:.0f}" fill="#2a1e18" stroke="#0a0e14" stroke-width="4"/>'
    for i in range(6):
        w = h * (.27 - i * .038); yb = y - h * .1 - i * h * .135; yt = yb - h * .25; n = 6
        d = f'M{x},{yt:.0f} Q{x + w * .4:.0f},{yb - h * .1:.0f} {x + w:.0f},{yb:.0f} ' + ''.join(f'l{-w * 2 / n * .5:.0f},{-h * .018 * r.uniform(.6, 1.4):.0f} l{-w * 2 / n * .5:.0f},{h * .018 * r.uniform(.6, 1.4):.0f} ' for _ in range(n)) + f'Q{x - w * .4:.0f},{yb - h * .1:.0f} {x},{yt:.0f}Z'
        o += f'<path d="{d}" fill="{c}" stroke="#0a0e14" stroke-width="4"/><path d="M{x},{yt:.0f} Q{x - w * .36:.0f},{yb - h * .1:.0f} {x - w * .9:.0f},{yb - h * .008:.0f} Q{x - w * .4:.0f},{yb - h * .05:.0f} {x - w * .2:.0f},{yb - h * .09:.0f} Q{x + w * .1:.0f},{yb - h * .05:.0f} {x + w * .5:.0f},{yb - h * .05:.0f} Q{x + w * .2:.0f},{yb - h * .13:.0f} {x},{yt:.0f}Z" fill="#c8d6ea" opacity=".9"/>'
    return o


def snowfield(y, col="#a9bbd6", seed=5):
    r = random.Random(seed); i = uid()
    o = f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{tint(col, .35)}"/><stop offset=".4" stop-color="{col}"/><stop offset="1" stop-color="{tint(col, -.5)}"/></linearGradient></defs>'
    o += texture(f'<path d="M-20,{y} Q300,{y - 46} 640,{y - 8} T1370,{y - 20} L1370,2420 L-20,2420Z" fill="url(#{i})" {OUT}/>', .004, .02, .22, seed, "#1c2c50")
    for _ in range(12):
        a, b = r.randint(0, 1100), r.randint(y + 60, 2380); w = r.randint(120, 320)
        o += f'<path d="M{a},{b} q{w * .5:.0f},{-r.randint(16, 36)} {w},0" fill="none" stroke="{tint(col, -.3)}" stroke-width="6" opacity=".6"/><path d="M{a + 10},{b - 8} q{w * .4:.0f},{-r.randint(14, 28)} {w * .8:.0f},0" fill="none" stroke="#eef4ff" stroke-width="5" opacity=".5"/>'
    return o


def tyrol(x, y, s=1.0, lit="#ffc65a", wall="#d8cdb4", wood="#6e4628", seed=1):
    """Alpine farmhouse: plaster below, dark wood above, carved balcony, painted shutters, snow and icicles on a wide roof."""
    r = random.Random(seed); wd = tint(wood, -.4); o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-240" y="-210" width="480" height="210" fill="{wall}"/><path d="M90,-210 H240 V0 H130Z" fill="{tint(wall, -.35)}" {ND} opacity=".6"/>'
    o += f'<path d="M-250,-200 V-400 L0,-560 L250,-400 V-200Z" fill="{wood}"/><path d="M80,-510 L250,-400 V-200 H120Z" fill="{wd}" {ND} opacity=".6"/>' + ''.join(f'<path d="M{xx},-206 V{-404 - (250 - abs(xx)) * .6:.0f}" stroke="{wd}" stroke-width="4"/>' for xx in range(-220, 240, 36))
    def win(wx, wy, w=74, h=86):
        return (f'<rect x="{wx}" y="{wy}" width="{w}" height="{h}" fill="{lit}"/><path d="M{wx + w / 2},{wy} v{h} M{wx},{wy + h * .42} h{w}" stroke-width="5"/><path d="M{wx - 34},{wy - 4} h30 v{h + 8} h-30Z M{wx + w + 4},{wy - 4} h30 v{h + 8} h-30Z" fill="#3f6a4a" stroke-width="4"/><path d="M{wx - 26},{wy + 16} h14 M{wx - 26},{wy + 36} h14 M{wx + w + 12},{wy + 16} h14 M{wx + w + 12},{wy + 36} h14" stroke="#1f3a28" stroke-width="4"/>'
                f'<path d="M{wx - 8},{wy + h} h{w + 16} v10 h{-w - 16}Z" fill="#e8f0fa" stroke-width="3"/>')
    o += win(-186, -166) + win(112, -166) + win(-140, -376) + win(66, -376) + win(-37, -480, 74, 60)
    o += f'<path d="M-46,0 V-130 Q0,-172 46,-130 V0Z" fill="#4a2c1a"/><path d="M0,-150 V0 M-34,-110 h22 v44 h-22Z M12,-110 h22 v44 h-22Z" fill="none" stroke-width="4"/><circle cx="12" cy="-50" r="5" fill="#d9ae4e" stroke-width="2"/>'
    o += f'<rect x="-262" y="-272" width="524" height="62" fill="{tint(wood, .12)}"/>' + ''.join(f'<path d="M{xx},-262 q10,10 0,20 q-10,10 0,22" fill="none" stroke="{wd}" stroke-width="6"/>' for xx in range(-246, 260, 28)) + '<path d="M-268,-278 h536 v12 h-536Z" fill="#e8f0fa" stroke-width="4"/>'
    o += '<path d="M-330,-372 L0,-596 L330,-372 L318,-346 L0,-552 L-318,-346Z" fill="#4a3020"/><path d="M-342,-380 Q-180,-520 0,-640 Q180,-520 342,-380 Q330,-362 306,-382 Q170,-480 0,-592 Q-170,-480 -306,-382 Q-330,-362 -342,-380Z" fill="#e4edf9"/><path d="M10,-630 Q180,-516 336,-380 Q326,-368 306,-384 Q170,-480 10,-586Z" fill="#9fb2d2" ' + ND + ' opacity=".7"/>'
    for i in range(18):
        u = (i + .5) / 18; xx = -318 + 636 * u; yy = -346 - (318 - abs(xx)) * .648; o += f'<path d="M{xx - 6:.0f},{yy:.0f} l6,{r.randint(16, 44)} l6,{-10 if xx < 0 else -22}Z" fill="#dcebfa" stroke-width="2.5"/>'
    return o + '<rect x="110" y="-600" width="56" height="96" fill="#7a5a4a"/><path d="M100,-604 q38,-26 76,0 v12 h-76Z" fill="#e4edf9"/></g>'


def room(wall="#4a3020", floor="#5a3a24", y=2020):
    i = uid(); o = f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{tint(wall, -.55)}"/><stop offset="1" stop-color="{wall}"/></linearGradient></defs>'
    r = random.Random(3); b = f'<rect width="1350" height="2400" fill="url(#{i})"/>'
    for x in range(0, 1400, 135):
        b += f'<path d="M{x},0 V{y}" stroke="{tint(wall, -.65)}" stroke-width="9"/>'
        for _ in range(4): kx, ky = x + r.randint(30, 100), r.randint(300, y - 80); b += f'<ellipse cx="{kx}" cy="{ky}" rx="9" ry="15" fill="{tint(wall, -.5)}"/><path d="M{kx - 18},{ky - 80} Q{kx - 26},{ky} {kx - 14},{ky + 90} M{kx + 18},{ky - 70} Q{kx + 26},{ky} {kx + 16},{ky + 80}" fill="none" stroke="{tint(wall, -.4)}" stroke-width="4"/>'
    b += f'<rect x="-20" y="{y}" width="1400" height="420" fill="{floor}" {OUT}/>' + ''.join(f'<path d="M{675 + (x - 675) * .7:.0f},{y} L{675 + (x - 675) * 1.5:.0f},2420" stroke="{tint(floor, -.5)}" stroke-width="6"/>' for x in range(-300, 1700, 130))
    return texture(o + b, .02, .004, .3, 6) + f'<path d="M-20,{y - 30} H1370 V{y} H-20Z" fill="{tint(wall, -.3)}" {OUT}/>' + ''.join(f'<path d="M{x},-20 h90 V260 h-90Z" fill="{tint(wall, -.45)}" {OUT}/>' for x in (120, 630, 1140)) + f'<path d="M-20,230 H1370 V310 H-20Z" fill="{tint(wall, -.35)}" {OUT}/>'


def stove(x, y, s=1.0):
    """Tiled stove with a fire behind the little door."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-180,0 V-60 H180 V0Z" fill="#5a4a40"/><rect x="-160" y="-440" width="320" height="380" fill="#3f7a62"/>'
    for i in range(4):
        for j in range(4):
            tx, ty = -152 + j * 77, -432 + i * 92; o += f'<rect x="{tx}" y="{ty}" width="72" height="86" rx="8" fill="{("#4a8a70", "#3f7a62", "#569a7e")[(i * 2 + j) % 3]}" stroke-width="4"/><path d="M{tx + 36},{ty + 20} q18,22 0,46 q-18,-24 0,-46Z" fill="#8ac0a4" stroke-width="2.5" opacity=".7"/>'
    return o + '<path d="M-180,-440 H180 V-476 H-180Z" fill="#569a7e"/><path d="M-62,-90 V-200 Q0,-250 62,-200 V-90Z" fill="#2a1a14"/><path d="M-46,-96 V-190 Q0,-226 46,-190 V-96Z" fill="#ff9a30"/><path d="M-34,-96 Q-40,-150 -10,-186 Q-6,-150 10,-160 Q36,-130 32,-96Z" fill="#ffdc6a" stroke="none"/><path d="M-20,-96 V-205 M0,-96 V-212 M20,-96 V-205" stroke-width="7"/></g>'


CHILD = dict(coat="#b8483a", pants="#3a4058", hair="#8a5a2a")
NIGHT = lambda sd, a="#0b1230", b="#46608c": sky(a, b) + stars(sd, 80, 1000)

# 1. hook: Saint Nicholas in front, something horned right behind him
def _hook(ts, t):
    k = ease((ts - .7) / 2.0)
    return krampus2(890 - 40 * k, 2190 - 60 * (1 - k), 1.34 + .1 * k, t, "raise" if ts > 1.0 else "stand", False, (-.8, .5), mouth=.3 + .6 * k, right="birch", left="chain") + saint(310, 2360, 1.62, t, "stand", False, (.2 if ts < 2.6 else 1, 0)) + flakes(t, 46, 5)


SCENES["hook"] = dict(bg=NIGHT(31) + moon(1080, 520, 120, "#eef0e0") + alps(1640, 3), mid=snowfield(1760) + tyrol(190, 1880, .95, seed=2) + snowy_pine(1220, 1900, 760, 4) + snowy_pine(1040, 1800, 420, 6),
                      fg=fog(1850, 320, "#c0d0ee", .22), glow=glow(180, 1760, 760, "#ffb95a", .4), actor=dict(box=(0, 800, 1350, 2400), fn=_hook))

# 2. his face, horns, tongue
SCENES["face"] = dict(bg=NIGHT(32, "#12060c", "#5a2024") + alps(1700, 8, ("#3a1c28", "#26121c")), mid=snowy_pine(120, 2200, 1100, 2, "#1a1418") + snowy_pine(1260, 2160, 1000, 5, "#1a1418"),
                      fg=fog(1900, 500, "#e0a090", .2), glow=glow(220, 1500, 900, "#ff6a30", .34),
                      actor=dict(box=(0, 300, 1350, 2400), fn=lambda ts, t: krampus2(690, 2760 - 40 * ease(ts / 4), 2.15, t, "stand", False, (sn(t * 1.1) * .7, .1), mouth=.45 + .3 * sn(t * 2.2)) + flakes(t, 40, 6)))
SCENES["face"]["fog"] = False

# 3. through the village on the night of 5 December
SCENES["village"] = dict(bg=NIGHT(33) + moon(260, 600, 110, "#eef0e0") + alps(1560, 14), mid=snowfield(1700, seed=8) + tyrol(1050, 1790, .72, seed=6) + tyrol(560, 1740, .5, wall="#c8b8a0", seed=4) + tyrol(150, 1900, 1.0, wall="#cfc0b0", wood="#5a3a28", seed=3) + snowy_pine(1290, 2010, 700, 3),
                         fg=fog(1850, 320, "#c0d0ee", .25), glow=glow(150, 1780, 700, "#ffb95a", .36),
                         actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: krampus2(430 + 70 * ts, 2310, 1.42, t, "walk", False, (.7, .1), mouth=.35 + .2 * sn(t * 3)) + flakes(t, 56, 7)))

# 4. bells, then chains: his shape passes the window
WIN = (430, 1000, 560, 640)
_x, _y, _w, _h = WIN
CURTAINS = f'<path d="M{_x - 70},{_y - 56} h150 Q{_x + 70},{_y + 260} {_x - 40},{_y + 420} L{_x - 90},{_y + 420}Z M{_x + _w + 70},{_y - 56} h-150 Q{_x + _w - 70},{_y + 260} {_x + _w + 40},{_y + 420} L{_x + _w + 90},{_y + 420}Z" fill="#a83a34" {OUT}/><path d="M{_x - 40},{_y - 40} Q{_x - 30},{_y + 200} {_x - 66},{_y + 400} M{_x + 20},{_y - 40} Q{_x + 20},{_y + 180} {_x - 30},{_y + 330} M{_x + _w + 40},{_y - 40} Q{_x + _w + 30},{_y + 200} {_x + _w + 66},{_y + 400}" fill="none" stroke="#5a1a1a" stroke-width="7"/>'


def _window(ts, t):
    x0, y0, w, h = WIN; k = ease(ts / 3.6)
    o = f'<defs><clipPath id="wclip"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#wclip)">'
    o += krampus2(x0 - 130 + 420 * k, 2120, 1.35, t, "walk" if k < .98 else "stand", False, (.9 if k < .8 else -.5, .5), mouth=.2, tongue=.7) + flakes(t, 60, 8)
    o += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#0a1636" opacity=".42" {ND}/></g>'
    o += f'<path d="M{x0 + w / 2},{y0} v{h * .27:.0f} M{x0},{y0 + h * .27:.0f} h{w}" stroke="#0d0f15" stroke-width="30"/><path d="M{x0 + w / 2},{y0} v{h * .27:.0f} M{x0},{y0 + h * .27:.0f} h{w}" stroke="#7a5030" stroke-width="18"/>'
    return o + CURTAINS + human(300, 2330, 1.3, t, "stand" if ts < 1.4 else "scared", look=(1, -.8), expr="calm" if ts < .8 else "shocked", **CHILD)


SCENES["window"] = dict(bg=room(), mid=f'<path d="M{_x - 34},{_y - 34} h{_w + 68} v{_h + 68} h{-_w - 68}Z" fill="#7a5030" {OUT}/><rect x="{_x}" y="{_y}" width="{_w}" height="{_h}" fill="#4a68a0" {OUT}/><path d="M{_x - 80},{_y - 60} h{_w + 160}" stroke="#0d0f15" stroke-width="22"/><path d="M{_x - 80},{_y - 60} h{_w + 160}" stroke="#a87c48" stroke-width="12"/>' + stove(1190, 2060, 1.0),
                        fg="", glow=glow(1190, 1900, 760, "#ff9a3a", .36), actor=dict(box=(0, 1000, 1350, 2400), fn=_window))
SCENES["window"]["fog"] = False

# 5. a gift for the good child
def _gift(ts, t):
    k = ease((ts - .4) / 1.4)
    return human(1040, 2340, 1.28, t, "stand" if ts < 1.4 else "reach", flip=True, look=(1, -.6), expr="grin", **CHILD) + saint(400, 2330, 1.62, t, "stand", False, (.8, .5), give=.35 + .4 * k)


SCENES["gift"] = dict(bg=room("#5a3a26", "#6a4428"), mid=stove(1140, 2040, 1.15) + '<g ' + OUT + '><path d="M90,900 h380 v26 h-380Z" fill="#8a5a34"/><path d="M130,900 v-90 h60 v90Z M210,900 q-10,-70 34,-70 q44,0 34,70Z M320,900 v-60 h100 v60Z" fill="#c8a45a"/></g>' + "".join(f'<path d="M{x},1200 l22,60 l64,4 l-50,40 l18,62 l-54,-36 l-54,36 l18,-62 l-50,-40 l64,-4Z" fill="#d9ae4e" {OUT}/>' for x in (640, 860)),
                      fg="", glow=glow(1140, 1860, 900, "#ffae4e", .4), actor=dict(box=(0, 1050, 1350, 2400), fn=_gift))
SCENES["gift"]["fog"] = False

# 6. the basket for the naughty one
SCENES["basket"] = dict(bg=NIGHT(36, "#080a20", "#3a4a78") + moon(960, 700, 170, "#eef0e0") + alps(1700, 22), mid=snowfield(1830, seed=12) + "".join(snowy_pine(x, 1880 + d, h, x) for x, d, h in ((90, 40, 900), (330, 0, 560), (1010, 10, 620), (1260, 60, 980))),
                        fg=fog(1950, 320, "#c0d0ee", .22), glow=glow(960, 900, 800, "#d8e4ff", .2),
                        actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: krampus2(790 - 34 * ts, 2310, 1.42, t, "walk", True, (.6, .2), kid=True, mouth=.6, right="chain") + flakes(t, 50, 9)))

# 7. politicians and the ban of 1934: a poster on the wall, he looks back from the drawing
def _ban(ts, t):
    o = '<g transform="translate(700,1560) rotate(-2)" ' + OUT + '><rect x="-300" y="-420" width="600" height="800" fill="#e2d3a8"/><rect x="-268" y="-388" width="536" height="736" fill="none" stroke="#5a4428" stroke-width="7"/><text x="0" y="-296" font-size="84" font-weight="bold" fill="#3a2414" stroke="none" text-anchor="middle">KRAMPUS</text>'
    o += f'<g transform="translate(0,10) scale(1.45)">{khead(t, (sn(t * .8) * .8, 0), .35, .75)}</g>'
    q = ease((ts - .7) / .25); z = 2.2 - 1.2 * q
    if q > .02: o += f'<g transform="translate(0,120) rotate(-13) scale({z:.2f})" opacity="{q:.2f}"><rect x="-262" y="-66" width="524" height="140" rx="12" fill="none" stroke="#b3201e" stroke-width="16"/><text x="0" y="32" font-size="88" font-weight="bold" fill="#b3201e" stroke="none" text-anchor="middle">VERBOTEN</text></g>'
    return o + '</g>' + human(200, 2420, 1.7, t, "point", look=(.8, -.4), expr="sad", coat="#3a3f4a", shirt="#e8e4da", hat=True, mustache="#3a2a20", hair="#3a2a20")


SCENES["ban"] = dict(bg=texture('<rect width="1350" height="2400" fill="#6a5a50"/>', .01, .02, .4, 4) + "".join(f'<path d="M{-60 + (k % 2) * 90 + j * 180},{y} h170 v72 h-170Z" fill="{("#7c5f50", "#6e5246", "#86685a")[(j * 7 + k * 3) % 3]}" stroke="#2c2220" stroke-width="6"/>' for k, y in enumerate(range(0, 2160, 82)) for j in range(9)),
                     mid=snowfield(2170, "#8f9fb8", 15) + gaslamp(1220, 2230, 2.1), fg=fog(2000, 300, "#c0c8d8", .2), glow=glow(1220, 1300, 1000, "#ffd080", .34), actor=dict(box=(0, 1000, 1350, 2400), fn=_ban))

# 8. the run of today
def _parade(ts, t):
    o = ''
    for x, y, s, d, fu, sk, rt in ((1010, 2080, .95, 1.7, "#5a4a3c", "#7a5a3a", "torch"), (330, 2110, 1.0, .6, "#6a6a70", "#5a3a34", "torch"), (690, 2310, 1.38, 0, "#3a2a22", "#7e3a2a", "torch")):
        o += krampus2(x - 60 + ts * 46, y, s, t + d, "run", False, (.3, 0), mouth=.6, tongue=.8, bask=False, right=rt, left="chain" if s < 1.2 else "birch", fur=fu, skin=sk, wood=True)
    return o + flakes(t, 50, 10)


SCENES["parade"] = dict(bg=NIGHT(38, "#120c24", "#6a3c48") + alps(1500, 27, ("#3a3050", "#2a2038")), mid=snowfield(1680, "#b0a8b8", 18) + tyrol(1130, 1830, 1.0, seed=8) + tyrol(170, 1830, 1.0, wall="#cfc0b0", wood="#5a3a28", seed=9) + tyrol(660, 1700, .5, seed=7),
                        fg=fog(1950, 320, "#ffb080", .22), glow=glow(300, 1500, 800, "#ff8a3a", .4), actor=dict(box=(0, 900, 1350, 2400), fn=_parade))

# 9. masks in the carver's workshop. The middle one looks back.
def _masks(ts, t):
    o = ''
    for x, y, s, sk, fu in ((290, 1120, 1.15, "#8a6a42", "#6a5a4a"), (1060, 1120, 1.15, "#6a3a2e", "#2c2422"), (270, 2010, 1.1, "#5a5046", "#4a3a30"), (1080, 2010, 1.1, "#94754a", "#5a4632")):
        o += f'<g transform="translate({x},{y}) scale({s})" {OUT}>{khead(0.5, (0, 0), .3, .5, 0, sk, fu, "#4a4030", wood=True)}</g>'
    alive = ts > 2.35
    lk = (0, 0) if ts < 2.6 else (sn((ts - 2.6) * 2.6) * .9, .2)
    return o + f'<g transform="translate(675,1560) rotate({sn(t * 1.5) * 3 if alive else 0:.1f}) scale(2.15)" {OUT}>{khead(t if alive else .5, lk, .3 + (.35 * ease((ts - 2.35) / .4)), .6 + .4 * ease((ts - 2.35) / .4), 0, "#7e3a2a", "#3a2a22", "#ffb52a" if alive else "#5a4a34", wood=True, open_eyes=alive)}</g>'


SCENES["masks"] = dict(bg=room("#5a4030", "#4a3222", 2290), mid="".join(f'<path d="M-20,{y} H1370 v34 H-20Z" fill="#7a5432" {OUT}/>' for y in (1330, 2210)),
                       fg="", glow=glow(120, 1250, 1000, "#ffb050", .34), actor=dict(box=(0, 700, 1350, 2400), fn=_masks))
SCENES["masks"]["fog"] = False

# 10. the door
def _door(ts, t):
    k = ease((ts - .5) / 2.2); w = 90 + 430 * k; x0 = 420
    o = f'<defs><clipPath id="dclip"><rect x="{x0}" y="820" width="{w:.0f}" height="1400"/></clipPath></defs><g clip-path="url(#dclip)">'
    o += krampus2(x0 + 250, 2420, 1.72, t, "stand", False, (sn(t) * .3, .2), mouth=.3 + .5 * k + .1 * sn(t * 3)) + flakes(t, 50, 11) + '</g>'
    dx = x0 + w; q = 560 - w
    o += f'<g {OUT}><path d="M{dx:.0f},820 L{dx + q * .9 + 30:.0f},{820 - 60 * k:.0f} V{2220 + 90 * k:.0f} L{dx:.0f},2220Z" fill="#6e4426"/><path d="M{dx + q * .3:.0f},{826 - 20 * k:.0f} V{2220 + 30 * k:.0f} M{dx + q * .6:.0f},{824 - 40 * k:.0f} V{2220 + 60 * k:.0f}" stroke="#3a2212" stroke-width="6"/><path d="M{dx:.0f},1060 l{q * .8:.0f},{-34 * k:.0f} v44 l{-q * .8:.0f},{34 * k:.0f}Z M{dx:.0f},1880 l{q * .8:.0f},{40 * k:.0f} v44 l{-q * .8:.0f},{-34 * k:.0f}Z" fill="#3c4450" stroke-width="5"/><circle cx="{dx + 40:.0f}" cy="1540" r="22" fill="#c9964a"/></g>'
    # claws around the edge of the door
    for i in range(4): o += f'<g transform="translate({dx - 4:.0f},{1730 + i * 40}) rotate({sn(t * 4 + i) * 4:.1f})" {OUT}><path d="M-34,-15 Q10,-22 36,-10 L62,4 L34,14 Q6,20 -34,15Z" fill="#6e3f34" stroke-width="5"/><path d="M34,-10 L66,5 L34,13Z" fill="#1a1412" stroke-width="3"/></g>'
    return o


SCENES["door"] = dict(bg=room("#3e2a1e", "#4a3020", 2230), mid=f'<path d="M370,770 h660 v1460 h-660Z" fill="#7a5030" {OUT}/><rect x="420" y="820" width="560" height="1400" fill="#22345e" {OUT}/>' + f'<g {OUT}><path d="M120,2230 v-300 h170 v300Z" fill="#7a5030"/></g>' + lantern(205, 1840, 2.0),
                      fg="", glow=glow(205, 1880, 800, "#ffb050", .4), actor=dict(box=(300, 700, 1350, 2400), fn=_door))
SCENES["door"]["fog"] = False


# ------------------------------------------------------------------ sound: cowbells and chains
def SFX(n, sr, starts, times):
    out = np.zeros(n); rng = np.random.default_rng(12)
    def put(a, at, g):
        i = int(max(0, at) * sr); q = out[i:i + len(a)]; q += a[:len(q)] * g
    def cow(hz):
        t = np.arange(int(.9 * sr)) / sr
        return sum(a * np.sin(2 * np.pi * hz * m * t) * np.exp(-t / d) for m, a, d in ((1, 1, .22), (1.51, .8, .16), (2.32, .5, .10), (3.1, .4, .06), (4.7, .3, .03))) * (1 - np.exp(-t / .001)) / 2.4
    B = [cow(h) for h in (540, 610, 470, 700)]
    def clink():
        t = np.arange(int(.22 * sr)) / sr
        return sum(np.sin(2 * np.pi * f * t + rng.random() * 6) * np.exp(-t / rng.uniform(.015, .05)) for f in rng.uniform(1900, 6800, 7)) / 5
    def bells(a, d, g, rate=5.5):
        x = a
        while x < a + d: put(B[rng.integers(4)], x, g * rng.uniform(.5, 1)); x += rng.uniform(.6, 1.4) / rate
    def chains(a, d, g):
        x = a
        while x < a + d: put(clink(), x, g * rng.uniform(.4, 1)); x += rng.choice([.03, .05, .09, .22])
    ln = lambda i: times[i][0]
    bells(.0, 1.6, .10); bells(ln(2), 2.2, .07); mid = (times[3][0] + times[3][1]) / 2
    bells(ln(3) + .1, 1.3, .17); chains(mid + .2, 1.7, .17); chains(ln(5) + .3, 2.6, .10); bells(ln(7), times[7][1] - ln(7), .13, 9); bells(ln(9) + .6, 1.4, .10)
    e = times[-1][1]; bells(e + .15, .7, .2); chains(e + .7, 1.3, .22)
    for d in (.0, .32, .64):                                                                    # knocks on the door
        t = np.arange(int(.3 * sr)) / sr; put((np.sin(2 * np.pi * 95 * t) + .5 * np.sin(2 * np.pi * 210 * t) + .25 * rng.standard_normal(len(t)) * np.exp(-t / .01)) * np.exp(-t / .05), e + 1.7 + d, .55)
    return out.astype(np.float32)
