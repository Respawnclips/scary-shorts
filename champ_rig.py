"""Champ, the lake monster of Lake Champlain (New York / Vermont): top-style rig.
The body is ONE fused shape (neck + head + humps share a single outline), the neck is a follow-the-leader spine that sways later at the top than at the base,
frill, barbels and spines follow a moment later, the eyes blink, the humps roll one after the other. Plus lake landscape helpers: lake(), lakefront(), rings(),
rowboat() with a rowing fisherman (IK arms and oar), lighthouse(), steamer(), dockpost(). Reuses the helpers of silbon_rig.py."""
import math as _m, random
from toon import tint, uid, OUT, glow
from beasts import sh, ln, folds, limbd, shadow, flame, ND, INK
from silbon_rig import (ik, seg, claw, ease, mix, cl, sn, cs, blurred, ground, blades, _mixc, bigmoon, streaks, mist)

SKIN, SKIN_D, BELLY, SPINE = "#55705f", "#1c2b28", "#b4bf9c", "#2a3b35"
EYE = "#dff07a"


def fuse(ds, col, w=6, sx=13, sy=7, dk=.5, lt=.3, extra="", ol=INK):
    """Several shapes drawn as ONE: a single outline around their union, one form shadow at the lower right, one light edge at the upper left."""
    i = uid(); P = "".join(f'<path d="{d}"/>' for d in ds); R = '<rect x="-4000" y="-4000" width="8000" height="8000"'
    o = f'<g fill="{ol}" stroke="{ol}" stroke-width="{2 * w}" stroke-linejoin="round">{P}</g>'
    o += (f'<clipPath id="c{i}">{P}</clipPath><mask id="m{i}">{R} fill="#fff"/><g transform="translate({-sx},{-sy})" fill="#000">{P}</g></mask>'
          f'<mask id="l{i}">{R} fill="#fff"/><g transform="translate({sx * .5:.1f},{sy * .5:.1f})" fill="#000">{P}</g></mask>')
    o += f'<g clip-path="url(#c{i})" {ND}>{R} fill="{col}"/>{extra}{R} fill="{tint(col, -.72)}" mask="url(#m{i})" opacity="{dk}"/>{R} fill="{tint(col, .55)}" mask="url(#l{i})" opacity="{lt}"/></g>'
    return o


def _spine(bx, by, L, n, a_of):
    """Centre line of the neck: n+1 points, heading a_of(u) (radians, 0 = right, -pi/2 = up)."""
    P = [(bx, by)]; x, y = bx, by; ds = L / n
    for i in range(n):
        a = a_of((i + .5) / n); x += cs(a) * ds; y += sn(a) * ds; P.append((x, y))
    return P


def _outline(P, w0, w1, wav=0.0):
    """Left and right edge of the neck around the centre line P; returns a closed path (base rounded, head end open)."""
    n = len(P) - 1; Lf, Rt = [], []
    for i, (x, y) in enumerate(P):
        a = _m.atan2(P[min(i + 1, n)][1] - P[max(i - 1, 0)][1], P[min(i + 1, n)][0] - P[max(i - 1, 0)][0]); u = i / n
        w = mix(w0, w1, u ** .75) * (1 + .09 * sn(u * 9 - wav))
        Lf.append((x + sn(a) * w, y - cs(a) * w)); Rt.append((x - sn(a) * w, y + cs(a) * w))
    d = f"M{Lf[0][0]:.1f},{Lf[0][1]:.1f} " + " ".join(f"L{p[0]:.1f},{p[1]:.1f}" for p in Lf[1:]) + " " + " ".join(f"L{p[0]:.1f},{p[1]:.1f}" for p in Rt[::-1]) + "Z"
    return d, Lf, Rt


HEAD = "M-36,-46 Q-28,-88 28,-90 Q86,-90 126,-56 Q168,-40 184,-12 Q190,16 160,26 Q120,32 84,38 Q40,62 -4,64 Q-46,54 -46,10Z"
JAW = "M30,24 Q100,40 160,24 Q172,44 142,56 Q90,70 34,64Z"


def head(t, look, bl, mouth, wag, lit=1.0):
    """Head in its own space: points to +x, origin where it meets the neck."""
    dk = tint(SKIN, -.72); o = ""
    # frill behind the head: thin spines with a membrane, follows the head a moment later
    fr = ""
    for i in range(7):
        a = _m.radians(200 + i * 19 + 7 * sn(t * 1.6 - i * .5 - wag)); L = 70 + 26 * sn(i * 1.7 + 1) + (i % 2) * 16
        fr += f'<path d="M-20,{-30 + i * 8} L{cs(a) * L:.0f},{-28 + sn(a) * L:.0f}" stroke="{SPINE}" stroke-width="7" stroke-linecap="round" fill="none"/>'
    o += fr + '<path d="M-20,-50 Q-80,-78 -96,-50 Q-104,-20 -90,0 Q-60,2 -20,0Z" fill="#6f9a8a" opacity=".5" ' + ND + '/>'
    # barbels under the chin
    for g in (0, 1):
        bx = 70 + g * 34; o += ln(f"M{bx},60 q{-12 + 6 * sn(t * 2 - wag - g)},{26} {-30 + 10 * sn(t * 2.2 - wag - g * 1.3)},{48 + g * 8}", SPINE, 5)
    op = mouth * 20; jaw = f'<g transform="rotate({op:.1f} 30 30)"><path d="{JAW}"/></g>'
    jawd = f"M30,24 Q100,{40 + op * 1.3:.0f} 160,24 Q172,{44 + op * 2:.0f} 142,{56 + op * 2.2:.0f} Q90,{70 + op * 1.8:.0f} 34,{64 + op:.0f}Z"
    if mouth > .05: o += f'<path d="M20,28 L182,14 L{150 + op * .5:.0f},{60 + op * 2.8:.0f} L30,{64 + op * 1.2:.0f}Z" fill="#12060a" {ND}/>'
    ex = (f'<path d="M-46,10 Q-20,40 20,34 Q70,36 120,28 L186,14 L186,40 Q90,66 -20,70Z" fill="{BELLY}" opacity=".55"/>'
          + "".join(f'<path d="M{x},-84 q8,14 0,30" stroke="{dk}" stroke-width="4" fill="none" opacity=".5"/>' for x in range(-14, 90, 22))
          + f'<path d="M-46,-50 Q0,-70 70,-86 L80,-90 L-50,-90Z" fill="#0b1312" opacity=".28"/>')
    o += fuse([HEAD, jawd], SKIN, w=5.5, sx=11, sy=5, dk=.5, extra=ex)
    # crown knobs
    for i, x in enumerate((-2, 22, 46)):
        o += sh(f"M{x - 9},-84 Q{x - 2},{-112 - i * 3} {x + 9},-84Z", tint(SKIN, -.25), w=4, sx=3, sy=2)
    # jaw line, teeth, nostril
    o += ln(f"M184,14 Q140,{30 + op * 1.6:.0f} 90,{36 + op * 1.2:.0f} Q60,{40 + op:.0f} 36,{30 + op * .4:.0f}", "#0b100f", 4.5)
    for i in range(9):
        x = 100 + i * 10; o += f'<path d="M{x - 2.4},{31 - i * .5 + op * .9:.1f} l2.4,{8 + (i % 2) * 2.5} l2.4,-8Z" fill="#e6dfc0" stroke="{INK}" stroke-width="1.3"/>'
    o += f'<path d="M156,-22 q10,-8 18,0 q-2,10 -10,9 q-8,-1 -8,-9Z" fill="#0b100f" {ND}/>' + ln("M152,-34 q14,-10 26,-2", dk, 3, .8)
    # eye: socket, lime eyeball with slit pupil, light dot, thick upper lid, heavy brow ridge
    ex_, ey_ = 64, -38; px, py = ex_ + look[0] * 5, ey_ + look[1] * 4
    o += f'<ellipse cx="{ex_}" cy="{ey_}" rx="26" ry="22" fill="#0e1715" opacity=".6" {ND}/>'
    if bl > .5:
        o += f'<g {ND}>' + glow(px, py, 44, EYE, .5 * lit) + '</g>' + f'<ellipse cx="{ex_}" cy="{ey_}" rx="19" ry="16" fill="{EYE}" stroke="{INK}" stroke-width="3.5"/>'
        o += f'<ellipse cx="{px + 1:.1f}" cy="{py:.1f}" rx="{4.2 + 1.2 * sn(t * .8):.1f}" ry="14" fill="#08100a" {ND}/><circle cx="{px - 5:.1f}" cy="{py - 6:.1f}" r="3.6" fill="#fff" {ND}/>'
        o += f'<path d="M{ex_ - 22},{ey_ - 4} Q{ex_},{ey_ - 30} {ex_ + 22},{ey_ - 4} Q{ex_},{ey_ - 13} {ex_ - 22},{ey_ - 4}Z" fill="{tint(SKIN, -.5)}" stroke="{INK}" stroke-width="3"/>'
    else: o += f'<path d="M{ex_ - 20},{ey_} Q{ex_},{ey_ + 10} {ex_ + 20},{ey_}" stroke="{INK}" stroke-width="5" fill="none"/>'
    o += f'<path d="M{ex_ - 30},{ey_ - 18} Q{ex_ + 4},{ey_ - 40} {ex_ + 34},{ey_ - 16}" stroke="{tint(SKIN, -.62)}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return o


def _dome(cx, w, h):
    return f"M{cx - w:.0f},60 Q{cx - w * .95:.0f},{-h:.0f} {cx:.0f},{-h:.0f} Q{cx + w * .95:.0f},{-h:.0f} {cx + w:.0f},60Z"


def _scales(ox, oy, w, h, seed, col=None):
    r = random.Random(seed); c = col or tint(SKIN, -.5)
    return "".join(f'<path d="M{ox + r.uniform(-w, w):.0f},{oy + r.uniform(-h, 0):.0f} q9,9 18,0" stroke="{c}" stroke-width="3" fill="none" opacity=".45"/>' for _ in range(int(w * h / 330)))


def champ(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), k=1.0, alpha=1.0, rise=1.0, mouth=0.0, feet=True):
    """Champ, (x, y) = the water line under the middle of the body; faces right (flip=True mirrors). Body is drawn down to y + 60: draw water (lakefront) OVER it.
    mode: stand (neck up, swaying) | swim (neck low, humps rolling) | loom (k 0..1: neck rises and arches forward-down) | under (whole animal, side view, for the deep scene)."""
    f = -1 if flip else 1; br = sn(t * .8); bl = .1 if (t % 5.3) < .14 or 0 < (t % 5.3) - .3 < .09 else 1.0
    wag = 0.0; flip_ = []
    if mode == "under":
        return _under(x, y, s, t, f, look, alpha, mouth, bl)
    if mode == "swim":
        nL, a0, bx, by, n = 300, -.78, 250, 30, 16
        aof = lambda u: a0 + .95 * u ** .8 + .12 * sn(t * 1.1 - u * 3.0) * u
        hum = [(-330, 86, 52), (-110, 100, 72), (110, 86, 62), (250, 96, 40)]
        roll = lambda i: cl(.5 + .62 * sn(t * 1.5 - i * 1.5 + 1.0), .0, 1.0)
    else:
        if mode == "loom": nL, a0, bx, by, n = mix(520, 680, k), -1.6, 200, 10 + (1 - rise) * 200, 20; aof = lambda u: a0 + .35 * u + k * 2.0 * u ** 1.7 + .13 * sn(t * .9 - u * 3.2) * u * (1 - .6 * k)
        else: nL, a0, bx, by, n = 560, -1.66, 200, 10 + (1 - rise) * 420, 20; aof = lambda u: a0 + 1.0 * u ** 1.25 + .2 * sn(t * .8 - u * 3.2) * u + .04 * br
        hum = [(-330, 100, 64), (-80, 150, 104 + 3 * br), (210, 120, 84 + 2 * br)]; roll = lambda i: 1.0
    P = _spine(bx, by, nL, n, aof); nd, Lf, Rt = _outline(P, 66, 30, t * 1.4)
    ea = _m.atan2(P[-1][1] - P[-3][1], P[-1][0] - P[-3][0]); hr = _m.degrees(ea) * .25 + 6 + (_m.degrees(ea) + 90) * .35 + 4 * sn(t * 1.0 - 1.4) + (k * 50 if mode == "loom" else 0) - (10 if mode == "swim" else 0)
    body = [_dome(cx, w, h * (roll(i) * .8 + .2) if mode == "swim" else h) for i, (cx, w, h) in enumerate(hum)]
    tail = f"M-380,40 Q-470,{-20 + 10 * sn(t * 1.3)} -560,{-60 + 24 * sn(t * 1.3 - .6):.0f} Q-470,{-4 + 8 * sn(t * 1.3)} -372,-34Z"
    # scales, belly stripe, spines: follow the neck line
    ex = _scales(-80, 0, 330, 130, 5) + _scales(bx, by - 100, 40, 300, 7)
    for i in range(2, n - 1):
        (lx, ly), (rx, ry) = Lf[i], Rt[i]; ex += ln(f"M{lx:.0f},{ly:.0f} Q{(lx + rx) / 2 + 6:.0f},{(ly + ry) / 2 - 7:.0f} {rx:.0f},{ry:.0f}", tint(SKIN, -.55), 3, .5)
    belly = "M" + " L".join(f"{mix(p[0], q[0], .16):.0f},{mix(p[1], q[1], .16):.0f}" for p, q in zip(Rt, Lf)) + " L" + " L".join(f"{p[0]:.0f},{p[1]:.0f}" for p in Rt[::-1]) + "Z"
    ex += f'<path d="{belly}" fill="{BELLY}" opacity=".62"/>'
    o = f'<g opacity="{alpha:.2f}" transform="translate({x:.1f},{y:.1f}) scale({f * s},{s})" {OUT}>'
    if mode == "swim":
        o += fuse(body + [tail], SKIN, w=6, sx=16, sy=8, extra=_scales(-120, 0, 300, 90, 5) + "".join(f'<path d="{_dome(cx, w * .9, h * .9)}" fill="#0c1715" opacity=".0"/>' for cx, w, h in hum))
        # spines along the back of each hump, reacting to the roll
        for i, (cx, w, h) in enumerate(hum):
            hh = h * (roll(i) * .8 + .2)
            for j in range(-2, 3): o += f'<path d="M{cx + j * w * .32:.0f},{-hh * (1 - abs(j) * .13) + 8:.0f} l5,-22 l7,22Z" fill="{SPINE}" stroke="{INK}" stroke-width="2.4"/>'
        o += ln(f"M-470,{-8 + 8 * sn(t * 1.3)} q40,-30 70,-10", tint(SKIN, .3), 3, .6)
        o += fuse([nd], SKIN, w=6, sx=12, sy=6, extra=ex)
    else:
        o += fuse(body + [tail, nd], SKIN, w=6, sx=16, sy=8, extra=ex)
        for i, (cx, w, h) in enumerate(hum):
            for j in range(-3, 4): o += f'<path d="M{cx + j * w * .26:.0f},{-h * (1 - abs(j) * .1) + 10:.0f} l5,-22 l7,22Z" fill="{SPINE}" stroke="{INK}" stroke-width="2.4"/>'
    # neck spines (back edge), they flutter a little later than the neck itself
    for i in range(3, n, 2):
        a = _m.atan2(P[i + 1 - (i == n)][1] - P[i - 1][1], P[i + 1 - (i == n)][0] - P[i - 1][0]) if i < n else ea; lx, ly = Lf[i]; q = 20 - i * .5 + 3 * sn(t * 2.2 - i * .5)
        o += f'<path d="M{lx:.0f},{ly:.0f} l{sn(a) * q - cs(a) * 5:.0f},{-cs(a) * q - sn(a) * 5:.0f} l{cs(a) * 12:.0f},{sn(a) * 12:.0f}Z" fill="{SPINE}" stroke="{INK}" stroke-width="2.2"/>'
    hx, hy = P[-1]; o += f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({hr:.1f}) scale(1.22)">{head(t, look, bl, mouth, 0.0)}</g>'
    return o + '</g>'


def _under(x, y, s, t, f, look, alpha, mouth, bl):
    """Whole animal, side view, swimming slowly: body, four paddles that row one after the other, long tail that waves, neck bending forward."""
    o = f'<g opacity="{alpha:.2f}" transform="translate({x:.1f},{y:.1f}) scale({f * s},{s})" {OUT}>'
    w = lambda u: sn(t * 1.2 - u * 3.4)
    tail = [(-200 - i * 40, 20 + 22 * w(i / 9) * i / 9 * 3) for i in range(10)]
    td, _, _ = _outline([(a, b) for a, b in tail[::-1]], 3, 40)
    body = "M-230,30 Q-230,-70 -80,-84 Q90,-92 210,-50 Q250,-20 220,30 Q100,90 -90,80 Q-200,76 -230,30Z"
    P = _spine(190, -30, 330, 16, lambda u: -.35 + .5 * u + .2 * sn(t * .9 - u * 3) * u); nd, Lf, Rt = _outline(P, 50, 25, t)
    hx, hy = P[-1]; ea = _m.atan2(P[-1][1] - P[-3][1], P[-1][0] - P[-3][0])
    ex = _scales(-20, 40, 220, 100, 9) + f'<path d="M-230,34 Q0,100 230,30 Q100,56 -90,52Z" fill="{BELLY}" opacity=".55"/>'
    for g, (fx, fy, ph) in enumerate(((120, 50, 0), (-110, 54, 1.6))):                                         # paddles behind the body
        a = 62 + 26 * sn(t * 1.6 - ph); o += f'<g transform="translate({fx},{fy}) rotate({a:.1f})">{sh("M-18,0 Q-30,60 -10,130 Q8,150 26,130 Q40,60 18,0Z", tint(SKIN, -.22), w=5, sx=6, sy=3, extra=ln("M0,10 V110", tint(SKIN, -.6), 3, .6))}</g>'
    o += fuse([body, td, nd], SKIN, w=6, sx=16, sy=8, extra=ex)
    o += f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({_m.degrees(ea) * .5 + 6:.1f})">{head(t, look, bl, mouth, 0.0, .8)}</g>'
    for g, (fx, fy, ph) in enumerate(((150, 60, 2.6), (-60, 66, 4.0))):
        a = 70 + 26 * sn(t * 1.6 - ph); o += f'<g transform="translate({fx},{fy}) rotate({a:.1f})">{sh("M-20,0 Q-34,64 -12,138 Q8,158 28,138 Q44,64 20,0Z", SKIN, w=5, sx=6, sy=3, extra=ln("M0,10 V112", tint(SKIN, -.6), 3, .6))}</g>'
    return o + '</g>'


def champ_front(x, y, s=1.0, t=0.0, look=(0.0, 0.0), k=1.0, alpha=1.0, mouth=0.0):
    """Champ's head seen from the front, looking at the viewer: (x, y) = where the neck leaves the water. k 0..1 = how far it has risen."""
    sw = sn(t * .7) * 12; rise = 470 * ease(k); hx, hy = sw * .7, -rise; bl = .1 if (t % 5.1) < .14 or 0 < (t % 5.1) - .3 < .09 else 1.0; m = 1.32
    X = lambda v: hx + v * m; Y = lambda v: hy + v * m
    neck = f"M-110,90 Q-96,{-rise * .5:.0f} {X(-50):.0f},{Y(30):.0f} L{X(50):.0f},{Y(30):.0f} Q{84 + sw * 1.3:.0f},{-rise * .5:.0f} 116,90Z"
    skull = f"M{X(-96):.0f},{Y(-20):.0f} Q{X(-104):.0f},{Y(-112):.0f} {X(0):.0f},{Y(-120):.0f} Q{X(104):.0f},{Y(-112):.0f} {X(96):.0f},{Y(-20):.0f} Q{X(90):.0f},{Y(44):.0f} {X(52):.0f},{Y(66):.0f} Q{X(0):.0f},{Y(84):.0f} {X(-52):.0f},{Y(66):.0f} Q{X(-90):.0f},{Y(44):.0f} {X(-96):.0f},{Y(-20):.0f}Z"
    snout = f"M{X(-50):.0f},{Y(2):.0f} Q{X(0):.0f},{Y(-16):.0f} {X(50):.0f},{Y(2):.0f} Q{X(60):.0f},{Y(52):.0f} {X(30):.0f},{Y(78):.0f} Q{X(0):.0f},{Y(90):.0f} {X(-30):.0f},{Y(78):.0f} Q{X(-60):.0f},{Y(52):.0f} {X(-50):.0f},{Y(2):.0f}Z"
    dk = tint(SKIN, -.72)
    o = f'<g opacity="{alpha:.2f}" transform="translate({x:.1f},{y:.1f}) scale({s})" {OUT}>'
    o += f'<path d="M{X(-90):.0f},{Y(-10):.0f} Q{X(-210):.0f},{Y(-110):.0f} {X(-120):.0f},{Y(-160):.0f} Q{X(0):.0f},{Y(-230):.0f} {X(120):.0f},{Y(-160):.0f} Q{X(210):.0f},{Y(-110):.0f} {X(90):.0f},{Y(-10):.0f}Z" fill="#6f9a8a" opacity=".2" {ND}/>'
    for i in range(11):                                                                                       # frill fan behind the head
        a = _m.radians(-200 + i * 22 + 5 * sn(t * 1.5 - i * .5)); L = (150 + 34 * sn(i * 1.9) + (i % 2) * 22) * m
        o += f'<path d="M{hx:.0f},{Y(-20):.0f} L{hx + cs(a) * L:.0f},{Y(-20) + sn(a) * L * .8:.0f}" stroke="{SPINE}" stroke-width="10" stroke-linecap="round" fill="none"/>'
    ex = (f'<path d="M-110,90 Q-60,{-rise * .5:.0f} {X(-30):.0f},{Y(40):.0f} L{X(30):.0f},{Y(40):.0f} Q60,{-rise * .5:.0f} 116,90Z" fill="{BELLY}" opacity=".5"/>'
          + _scales(0, 70, 100, rise + 80, 4) + f'<path d="M{X(-100):.0f},{Y(-30):.0f} Q{X(-60):.0f},{Y(40):.0f} {X(-40):.0f},{Y(80):.0f} L{X(-120):.0f},{Y(90):.0f}Z" fill="{dk}" opacity=".35"/>'
          + f'<path d="M{X(-104):.0f},{Y(-60):.0f} Q{X(0):.0f},{Y(-90):.0f} {X(104):.0f},{Y(-60):.0f} L{X(104):.0f},{Y(-130):.0f} L{X(-104):.0f},{Y(-130):.0f}Z" fill="#0b1312" opacity=".3"/>')
    o += fuse([neck, skull, snout], SKIN, w=7, sx=15, sy=8, extra=ex)
    for i, xx in enumerate((-56, 0, 56)): o += sh(f"M{X(xx) - 15:.0f},{Y(-110) + abs(xx) * .5:.0f} Q{X(xx):.0f},{Y(-158) - (i % 2) * 16:.0f} {X(xx) + 15:.0f},{Y(-110) + abs(xx) * .5:.0f}Z", tint(SKIN, -.25), w=4.5, sx=3, sy=2)
    o += f'<path d="M{X(-40):.0f},{Y(54):.0f} Q{X(0):.0f},{Y(44) + mouth * 24:.0f} {X(40):.0f},{Y(54):.0f}" fill="none" stroke="#0b100f" stroke-width="5.5"/>'
    for i in range(7): o += f'<path d="M{X(-30 + i * 10) - 3:.0f},{Y(49):.0f} l3,{11 + (i % 2) * 4} l3,-11Z" fill="#e6dfc0" stroke="{INK}" stroke-width="1.6"/>'
    for g in (-1, 1):
        o += f'<path d="M{X(g * 20):.0f},{Y(26):.0f} q{g * 13:.0f},-9 {g * 19:.0f},5 q{-g * 5:.0f},12 {-g * 17:.0f},8Z" fill="#0b100f" {ND}/>'
        ex_, ey_ = X(g * 60), Y(-42); px, py = ex_ + look[0] * 7 - g * 3, ey_ + look[1] * 6
        o += f'<ellipse cx="{ex_:.0f}" cy="{ey_:.0f}" rx="40" ry="36" fill="#0e1715" opacity=".55" {ND}/>'
        if bl > .5:
            o += f'<g {ND}>{glow(px, py, 76, EYE, .5)}</g><ellipse cx="{ex_:.0f}" cy="{ey_:.0f}" rx="29" ry="26" fill="{EYE}" stroke="{INK}" stroke-width="4.5"/><ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{6.5 + sn(t) * 1.2:.1f}" ry="22" fill="#08100a" {ND}/><circle cx="{px - 8:.1f}" cy="{py - 10:.1f}" r="5" fill="#fff" {ND}/>'
            o += f'<path d="M{ex_ - 34:.0f},{ey_ - 6:.0f} Q{ex_:.0f},{ey_ - 46:.0f} {ex_ + 34:.0f},{ey_ - 6:.0f} Q{ex_:.0f},{ey_ - 22:.0f} {ex_ - 34:.0f},{ey_ - 6:.0f}Z" fill="{tint(SKIN, -.5)}" stroke="{INK}" stroke-width="4"/>'
        else: o += f'<path d="M{ex_ - 28:.0f},{ey_:.0f} Q{ex_:.0f},{ey_ + 13:.0f} {ex_ + 28:.0f},{ey_:.0f}" stroke="{INK}" stroke-width="6.5" fill="none"/>'
        o += f'<path d="M{ex_ - 42:.0f},{ey_ - 24:.0f} Q{ex_:.0f},{ey_ - 58:.0f} {ex_ + 42:.0f},{ey_ - 22:.0f}" stroke="{tint(SKIN, -.62)}" stroke-width="13" fill="none" stroke-linecap="round"/>'
    return o + '</g>'


# ------------------------------------------------------------------ lake landscape
def ridge(y, col, seed, amp=90, n=9, base=None, sd=0):
    """Far mountain line (Adirondacks / Green Mountains): soft rolling silhouette."""
    r = random.Random(seed); pts = [(-40, y)]; x = -40
    while x < 1400: x += r.randint(90, 220); pts.append((x, y - r.uniform(.2, 1) * amp * (1 + .5 * sn(x * .004 + seed))))
    d = f"M-40,{base or y + 400} L" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts) + f" L1400,{base or y + 400}Z"
    o = f'<path d="{d}" fill="{col}"/>'
    return blurred(o, sd) if sd else o


def lake(y, far, near, lit, seed=1, rows=26, moon=None, moon_col="#fff3d0", yend=2400):
    """Calm lake from the horizon y to the bottom: gradient, long thin ripple strokes that get bigger and darker toward the viewer, a glitter column under the moon."""
    o = ground(y, far, near); r = random.Random(seed)
    for i in range(rows):
        u = (i / rows) ** 1.7; Y = y + (yend - y) * u + 6; q = .25 + u * 1.7
        for _ in range(int(7 - 3 * u) + 2):
            cx = r.uniform(-40, 1390); rx = r.uniform(70, 260) * q; o += f'<ellipse cx="{cx:.0f}" cy="{Y + r.uniform(-8, 8):.0f}" rx="{rx:.0f}" ry="{2 + 3.4 * q:.1f}" fill="{lit if r.random() < .5 else tint(near, -.4)}" opacity="{r.uniform(.08, .28):.2f}"/>'
    if moon:
        for i in range(34):
            u = (i / 34) ** 1.8; Y = y + (yend - y) * u + 4; q = .3 + u * 1.7
            o += f'<ellipse cx="{moon + r.uniform(-1, 1) * (40 + 180 * u):.0f}" cy="{Y:.0f}" rx="{r.uniform(26, 90) * q:.0f}" ry="{1.8 + 3 * q:.1f}" fill="{moon_col}" opacity="{r.uniform(.25, .7):.2f}"/>'
    return o


def lakefront(y, t, top="#1d3138", bot="#060b0e", lit="#bfe0e8", hb=300, seed=3, x0=-40, x1=1400):
    """Water surface drawn OVER a creature / boat standing in the lake: hides everything just below y (fades out after hb so the lake behind stays visible), wavy top edge, lit crest, moving ripples."""
    i = uid(); r = random.Random(seed); P = []; n = int((x1 - x0) / 50) + 1
    for j in range(n + 1):
        xx = x0 + j * 50; P.append((xx, y + 6 * sn(j * .9 + t * 1.3) + 3 * sn(j * 2.1 - t * 2.2)))
    top_d = "M" + " L".join(f"{a:.0f},{b:.1f}" for a, b in P)
    o = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".55" stop-color="{tint(top, -.15)}"/><stop offset="1" stop-color="{bot}" stop-opacity="0"/></linearGradient></defs>'
         f'<path d="{top_d} L{x1 + 10},{y + hb} L{x0 - 10},{y + hb}Z" fill="url(#{i})" {ND}/>' + ln(top_d, lit, 4, .5) + ln(top_d, "#ffffff", 1.6, .3))
    for j in range(7):
        u = ((t * .05 + j * .143) % 1); yy = y + 20 + u ** 1.3 * hb * .8; o += f'<ellipse cx="{r.randint(x0, x1) + 40 * sn(t * .4 + j):.0f}" cy="{yy:.0f}" rx="{(60 + u * 220) * (x1 - x0) / 1440:.0f}" ry="{2 + u * 7:.1f}" fill="{lit}" opacity="{(.4 - u * .3) * .8:.2f}" {ND}/>'
    return o


def rings(x, y, t, n=4, s=1.0, col="#dff0f4", period=3.2):
    """Ripple rings spreading from where something breaks the surface."""
    o = ""
    for j in range(n):
        u = ((t / period) + j / n) % 1; rx = (60 + u * 420) * s
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{rx * .085:.0f}" fill="none" stroke="{col}" stroke-width="{4 * (1 - u) + 1:.1f}" opacity="{(1 - u) * .55:.2f}"/>'
    return o


def reeds(t, y=2430, h=340, n=30, col="#05080a", seed=4, x0=-60, x1=1410, head="#2a1c14"):
    """Moving front row of lake reeds with a few cattail heads."""
    r = random.Random(seed); d = ""; hd = ""
    for i in range(n):
        x, q = r.uniform(x0, x1), h * r.uniform(.55, 1.1); b = q * (.1 + r.uniform(-.2, .2)) + (sn(t * 1.4 - x * .006) * .09 + sn(t * 3.3 - x * .013) * .03) * q; e = q * .03
        d += f"M{x - e:.0f},{y} Q{x + b * .2:.0f},{y - q * .6:.0f} {x + b:.0f},{y - q:.0f} Q{x + b * .28 + e:.0f},{y - q * .5:.0f} {x + e:.0f},{y}Z "
        if i % 5 == 0: hd += f'<ellipse cx="{x + b * .93:.0f}" cy="{y - q * .93:.0f}" rx="{q * .03 + 4:.0f}" ry="{q * .1:.0f}" fill="{head}" transform="rotate({b / q * 40:.0f} {x + b * .93:.0f} {y - q * .93:.0f})"/>'
    return f'<path d="{d}" fill="{col}"/>{hd}'


def lantern_light(x, y, t, s=1.0, col="#ffb050"):
    return glow(x, y, 330 * s, col, .30 + .04 * sn(t * 9)) + glow(x, y, 110 * s, "#ffe0a0", .5)


def rowboat(x, y, s=1.0, t=0.0, flip=False, rowing=1.0, lantern=True, look=(0.0, 0.0), alarm=0.0, oars=True):
    """Clinker rowboat with a rowing fisherman (IK arms on a real oar). (x, y) = water line under the middle. Faces right; alarm 0..1: he stops rowing and stares (look) with a shaking lantern.
    The oar pivots on the oarlock, hands move on an ellipse, the blade dips and lifts; the boat bobs and rocks slightly."""
    f = -1 if flip else 1; bob = 4 * sn(t * 1.1); rock = 1.6 * sn(t * .9 + 1)
    T = 3.0; u = (t / T) % 1.0; ph = 2 * _m.pi * u; rw = rowing * (1 - alarm)
    skin, coat, cap = "#d8b08a", "#7a3a2c", "#2c3440"; sk = tint(skin, -.55)
    o = f'<g transform="translate({x:.1f},{y + bob:.1f}) rotate({rock:.2f}) scale({f * s},{s})" {OUT}>'
    o += f'<ellipse cx="0" cy="24" rx="330" ry="18" fill="#000" opacity=".35" {ND}/>'
    hull = "M-300,-92 Q-250,-64 -180,-26 Q-60,30 80,30 Q200,24 290,-100 Q170,-64 0,-62 Q-150,-62 -300,-92Z"
    planks = "".join(ln(f"M{-290 + i * 6:.0f},{-86 + i * 22:.0f} Q0,{-58 + i * 22:.0f} {280 - i * 14:.0f},{-94 + i * 22:.0f}", "#1a0f0a", 3, .7) for i in range(1, 3))
    # fisherman (back half): legs, body, arms, head
    hx = 10 + (0 if rw < .01 else -10 * sn(ph - 1.2) * rw)
    sx_, sy_ = 0 + 0, -176                                                                                    # shoulder
    lean = 12 * sn(ph - .6) * rw - 6 * alarm; hipx, hipy = 0, -98
    tx, ty = sx_ + sn(_m.radians(lean)) * 0, sy_
    ol_x, ol_y = 60, -118                                                                                     # oarlock on the gunwale near side
    if rw > .01 or True:
        hx_ = 70 - 70 * cs(ph) * rw; hy_ = -132 - 16 * sn(ph) * rw * 1.0
        if rw < .01: hx_, hy_ = 64, -134
    # oar line: handle H = (ol - d), blade B = ol + d*ratio
    Hh = (hx_, hy_ - 24 * max(0, sn(ph)) * rw); dx, dy = ol_x - Hh[0], ol_y - Hh[1]; B = (ol_x + dx * 3.4, ol_y + dy * 3.4 + 40)
    def arm(S, H, bend, col, w=12):
        ex, ey, wx, wy = ik(*S, *H, 74, 72, bend); return seg(S[0], S[1], ex, ey, w + 3, w + 1, coat) + seg(ex, ey, wx, wy, w, w - 3, coat) + f'<circle cx="{wx:.1f}" cy="{wy:.1f}" r="10" fill="{skin}" stroke-width="4"/>'
    # body
    o += sh("M-46,-90 Q-60,-70 -44,-56 L50,-58 Q68,-76 46,-100Z", "#28303a", w=5, sx=4, sy=3)                       # legs seated
    o += sh(f"M-36,-100 Q-48,-180 -12,-214 Q30,-222 50,-180 Q60,-130 44,-98Z", coat, w=6, sx=10, sy=5, extra=folds(((-12, -200, -30, -110, 8), (18, -200, 36, -116, 8)), coat) + ln("M4,-204 V-100", tint(coat, -.6), 3) + "".join(f'<circle cx="4" cy="{-180 + i * 22}" r="3.6" fill="#d8c08a" {ND}/>' for i in range(4)))
    o += sh("M-8,-218 L-6,-238 L26,-238 L24,-216Z", skin, w=4.5, sx=4, sy=2)
    hdx = 6 + look[0] * 4 + 3 * sn(t * .8); o += f'<g transform="translate({hdx + 6:.1f},-270) rotate({-4 + 6 * sn(ph - .8) * rw + look[0] * 6:.1f})">'
    o += sh("M-30,-14 Q-36,-64 4,-68 Q44,-66 40,-16 Q40,22 14,34 Q-22,34 -30,-14Z", skin, w=5, sx=7, sy=3, extra=f'<path d="M-32,-14 Q-8,0 -4,30 L-30,30Z" fill="{sk}" opacity=".3"/>')
    o += sh("M-4,22 Q4,56 30,48 Q40,34 34,18Z", "#5a4030", w=4, sx=3, sy=2)                                        # beard
    px, py = 24 + look[0] * 3, -20 + look[1] * 2; bl = .1 if (t % 4.4) < .12 else 1
    o += f'<ellipse cx="22" cy="-20" rx="10" ry="{9 * bl:.1f}" fill="#f4ecd8" stroke="{INK}" stroke-width="2.5"/><circle cx="{px:.1f}" cy="{py:.1f}" r="{4.2 + 1.6 * alarm:.1f}" fill="#1a1410" {ND}/>' + ln("M12,-34 q10,-8 22,-2", "#2a1a10", 4)
    o += sh("M32,-14 Q46,-6 36,2Z", tint(skin, -.1), w=3, sx=1, sy=1) + ln(f"M20,8 q8,{4 - 6 * alarm:.0f} 14,0", sk, 3)
    o += sh("M-36,-48 Q-30,-84 6,-86 Q44,-86 46,-50 L66,-46 Q70,-36 46,-40 Q-4,-34 -34,-36Z", cap, w=5, sx=6, sy=3, extra=ln("M-30,-52 Q6,-62 44,-54", tint(cap, -.5), 3))  # flat cap
    o += '</g>'
    # arms: far arm (behind), near arm
    S_far = (tx - 6, sy_ - 24); S_near = (tx + 16, sy_ - 20); ext = 0.0
    o += arm(S_far, (Hh[0] - 6, Hh[1] + 10), 1, coat, 11)
    # oar
    if oars:
        oar = f"M{Hh[0]:.0f},{Hh[1]:.0f} L{B[0]:.0f},{B[1]:.0f}"
        o += ln(oar, INK, 14) + ln(oar, "#b08a58", 8) + ln(oar, "#d8b880", 2.6, .7)
        a = _m.degrees(_m.atan2(B[1] - ol_y, B[0] - ol_x)); o += f'<g transform="translate({B[0]:.0f},{B[1]:.0f}) rotate({a:.0f})">' + sh("M-20,-12 L50,-14 Q60,0 50,14 L-20,12Z", "#9a7448", w=4.5, sx=3, sy=2) + '</g>'
    o += sh(hull, "#6a4326", "bark", (-300, -100, 290, 30), 7, 6, sx=16, sy=8, extra=planks + ln("M-280,-90 Q0,-58 270,-96", "#c09a64", 5, .7)) + ln("M-300,-92 Q0,-60 290,-100", "#221510", 6)
    o += f'<path d="M-62,-94 Q0,-76 62,-94 L60,-80 Q0,-62 -60,-80Z" fill="#3a2414" {ND}/>'
    o += f'<circle cx="{ol_x}" cy="{ol_y + 14}" r="8" fill="#2a2a2a" stroke-width="3"/>'
    o += arm(S_near, (Hh[0] + 2, Hh[1] + 2), 1, tint(coat, .06), 12)
    if lantern:
        lx, ly = 268, -120; sw = sn(t * 1.7) * (3 + 14 * alarm)
        o += ln(f"M{lx},{ly - 70} L{lx},{ly - 22}", INK, 4) + f'<g transform="translate({lx + sw * .3:.1f},{ly + 4}) rotate({sw:.1f})">' + sh("M-16,-18 L16,-18 L20,26 L-20,26Z", "#2a2a2e", w=4, sx=3, sy=2) + f'<rect x="-11" y="-12" width="22" height="32" fill="#ffd070" {ND}/><path d="M-20,-22 Q0,-42 20,-22Z" fill="#1a1a1e"/></g>'
        o += f'<rect x="{lx - 4}" y="{ly - 100}" width="8" height="90" fill="#4a3220" stroke-width="3"/>'
    return o + '</g>'


def lighthouse(x, y, h, t, col="#d8d2c0", cap="#7a2a26", beam=True, lit="#fff0b0", sd=0):
    """Stone lighthouse on a rocky point with a sweeping beam."""
    w = h * .12; o = ""
    tw = f"M{x - w * 1.5:.0f},{y} L{x - w * .95:.0f},{y - h} L{x + w * .95:.0f},{y - h} L{x + w * 1.5:.0f},{y}Z"
    o += sh(tw, col, w=5, sx=10, sy=4, extra="".join(ln(f"M{x - w * 1.5:.0f},{y - h * q:.0f} H{x + w * 1.5:.0f}", tint(col, -.4), 3, .5) for q in (.2, .4, .6, .8)) + f'<rect x="{x - w * .35:.0f}" y="{y - h * .55:.0f}" width="{w * .7:.0f}" height="{w * 1.1:.0f}" rx="{w * .3:.0f}" fill="#1c2430"/>')
    o += sh(f"M{x - w * 1.25:.0f},{y - h:.0f} H{x + w * 1.25:.0f} V{y - h - w * .3:.0f} H{x - w * 1.25:.0f}Z", "#3a3e46", w=4, sx=3, sy=2)
    o += f'<rect x="{x - w * .8:.0f}" y="{y - h - w * 1.5:.0f}" width="{w * 1.6:.0f}" height="{w * 1.2:.0f}" fill="#ffe9a0" stroke="{INK}" stroke-width="4"/>' + sh(f"M{x - w * 1.1:.0f},{y - h - w * 1.5:.0f} Q{x:.0f},{y - h - w * 3:.0f} {x + w * 1.1:.0f},{y - h - w * 1.5:.0f}Z", cap, w=4, sx=3, sy=2)
    if beam:
        a = sn(t * .5) * .5 + .05; L = 1500; d = f"M{x:.0f},{y - h - w * .9:.0f} L{x + cs(a) * L:.0f},{y - h - w * .9 + sn(a) * L - 120:.0f} L{x + cs(a) * L:.0f},{y - h - w * .9 + sn(a) * L + 150:.0f}Z"
        i = uid(); o += f'<defs><linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x}" y1="0" x2="{x + L}" y2="0"><stop offset="0" stop-color="{lit}" stop-opacity=".55"/><stop offset="1" stop-color="{lit}" stop-opacity="0"/></linearGradient></defs><path d="{d}" fill="url(#{i})" {ND}/>'
        o += glow(x, y - h - w * .9, w * 5, lit, .6)
    return blurred(o, sd) if sd else o


def steamer(x, y, s=1.0, t=0.0, flip=False, col="#f2eee4", deck="#7a2a22"):
    """Side-wheel lake steamer of the 1870s: two decks with lit windows, tall smokestacks with drifting smoke, a paddle wheel that turns, a flag."""
    f = -1 if flip else 1; o = f'<g transform="translate({x:.1f},{y + 3 * sn(t * 1.2):.1f}) scale({f * s},{s})" {OUT}>'
    o += f'<ellipse cx="0" cy="20" rx="430" ry="22" fill="#000" opacity=".4" {ND}/>'
    o += sh("M-400,-70 Q-380,24 -300,30 L300,30 Q390,24 420,-80 L400,-86 L-380,-86Z", "#1c1f28", w=6, sx=12, sy=5, extra=f'<path d="M-392,-72 L410,-76 L408,-64 L-388,-60Z" fill="{deck}" {ND}/>')
    o += sh("M-330,-86 H330 V-180 H-330Z", col, w=6, sx=9, sy=4, extra="".join(f'<rect x="{-312 + i * 52}" y="-160" width="32" height="46" rx="4" fill="#ffd070" stroke="{INK}" stroke-width="3"/>' for i in range(12)) + ln("M-330,-130 H330", "#8a8676", 3))
    o += sh("M-240,-180 H240 V-250 H-240Z", tint(col, -.05), w=6, sx=9, sy=4, extra="".join(f'<rect x="{-224 + i * 48}" y="-236" width="28" height="36" rx="4" fill="#ffd070" stroke="{INK}" stroke-width="3"/>' for i in range(9)))
    o += sh("M-270,-250 H270 V-266 H-270Z", "#3a2a24", w=5, sx=4, sy=2) + sh("M-60,-266 H60 V-322 H-60Z", col, w=5, sx=6, sy=3, extra='<rect x="-44" y="-308" width="88" height="30" fill="#ffd070" stroke="#0d0f15" stroke-width="3"/>')
    for q, cx in enumerate((-150, 150)):
        o += sh(f"M{cx - 26},-266 L{cx - 20},-470 L{cx + 20},-470 L{cx + 26},-266Z", "#20242c", w=5, sx=6, sy=3, extra=f'<rect x="{cx - 28}" y="-470" width="56" height="34" fill="{deck}" {ND}/>')
        for j in range(12):
            u = ((t * .35 + j / 12 + q * .3) % 1); o += f'<circle cx="{cx - u * 330 + 24 * sn(j * 2 + t):.0f}" cy="{-480 - u * 140:.0f}" r="{22 + u * 52:.0f}" fill="#9ca4ae" opacity="{(1 - u) * .42:.2f}" {ND}/>'
    for sx_ in (-250, 250):                                                                                   # paddle wheel box
        o += f'<path d="M{sx_ - 90},-90 A90 90 0 0 1 {sx_ + 90},-90Z" fill="{deck}" stroke-width="5"/>' + "".join(ln(f"M{sx_},-40 L{sx_ + cs(_m.radians(ang + t * 90)) * 84:.0f},{-40 + sn(_m.radians(ang + t * 90)) * 84:.0f}", "#c8c0a8", 4, .8) for ang in range(0, 360, 40))
    o += ln("M0,-322 V-400", INK, 5) + f'<path d="M0,-400 q{30 + 12 * sn(t * 3):.0f},-12 {60 + 16 * sn(t * 3 - .5):.0f},2 q{-26 + 6 * sn(t * 3 - 1):.0f},12 {-60 - 6 * sn(t * 3 - .5):.0f},26Z" fill="#c23a2a" stroke-width="3"/>'
    return o + '</g>'


def dockpost(x, y, s=1.0, t=0.0, poster=True):
    """Weathered dock post with a torn reward notice nailed to it. The paper flutters in the night wind."""
    w = 90 * s; o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s})" {OUT}>'
    o += sh("M-80,0 Q-70,-700 -62,-1300 L64,-1300 Q76,-700 90,0Z", "#3a2a1e", "bark", (-90, -1300, 90, 0), 5, 7, sx=18, sy=4, extra="".join(ln(f"M{-50 + i * 24},{-1300} q{(i % 3) * 5 - 5},500 {(i % 2) * 8 - 2},1300", "#1a100a", 3, .6) for i in range(5)))
    o += sh("M-76,-1280 Q0,-1320 72,-1280 L70,-1250 Q0,-1280 -74,-1250Z", "#5a4430", w=4, sx=3, sy=2)
    if poster:
        fl = sn(t * 2.1) * 3; q = f'<g transform="translate(0,-820) rotate({-3 + fl:.1f})">' + sh(f"M-230,-230 L226,-236 Q240,-120 226,{150 + fl * 4:.0f} L-224,{156 - fl * 3:.0f} Q-236,-40 -230,-230Z", "#d8cba2", w=5, sx=6, sy=3, extra=f'<path d="M-230,-230 L226,-236 L220,-190 L-226,-180Z" fill="#a8946a" opacity=".3"/>')
        q += f'<text x="0" y="-150" text-anchor="middle" font-family="Georgia, serif" font-weight="900" font-size="74" fill="#3a1a14" stroke="none" letter-spacing="6">REWARD</text>' + ln("M-180,-120 H176", "#3a1a14", 4) + f'<text x="0" y="-30" text-anchor="middle" font-family="Georgia, serif" font-weight="900" font-size="108" fill="#5a1810" stroke="none">$50,000</text>'
        q += ln("M-170,34 H170 M-150,64 H150 M-120,94 H120", "#3a1a14", 7, .6) + '<circle cx="0" cy="-220" r="9" fill="#2a2a2a" stroke-width="3"/>'
        o += q + '</g>'
    return o + '</g>'
