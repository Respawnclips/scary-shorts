"""El Silbon, third-generation rig: feet and hands are placed with two-bone IK (planted feet, no sliding), cloth, hair and sack follow with a delay.
Plus the llanos landscape helpers used by story 124."""
import math as _m, random
from functools import lru_cache
from toon import tint, uid, OUT, glow
from beasts import sh, ln, folds, limbd, shadow, flame, ND, INK

sn, cs = _m.sin, _m.cos
cl = lambda v, a=0.0, b=1.0: max(a, min(b, v))
def ease(v): v = cl(v); return v * v * (3 - 2 * v)
def mix(a, b, k): return a + (b - a) * k


def ik(ax, ay, bx, by, l1, l2, bend=1):
    """Joint position + reachable end for a two-bone limb from a to b."""
    dx, dy = bx - ax, by - ay; d = _m.hypot(dx, dy) or 1e-6; m = l1 + l2 - 1
    if d > m: bx, by = ax + dx / d * m, ay + dy / d * m; dx, dy, d = bx - ax, by - ay, m
    a = _m.acos(cl((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)); g = _m.atan2(dy, dx) + bend * a
    return ax + cs(g) * l1, ay + sn(g) * l1, bx, by


def seg(x0, y0, x1, y1, w0, w1, col, extra=""):
    """Shaded limb between two points."""
    L = round(_m.hypot(x1 - x0, y1 - y0) / 4) * 4; a = _m.degrees(_m.atan2(y1 - y0, x1 - x0)) - 90
    return f'<g transform="translate({x0:.1f},{y0:.1f}) rotate({a:.1f})">{sh(limbd(L, w0, w1, 1.1), col, w=5, sx=max(5, w0 * .45), sy=3, extra=extra)}</g>'


def claw(x, y, rot, skin, curl=0.0, th=1, t=0.0, s=1.0):
    """Long bony hand, fingers with three joints that curl one after the other."""
    o = f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s * th},{s})">'; dk = tint(skin, -.55)
    for i, (px, L, a0) in enumerate(((-13, 20, 34), (-8, 27, 13), (-1, 30, 3), (6, 28, -7), (12, 23, -17))):
        c = (curl + .06 * sn(t * 2.1 - i * .7)) * 34; X, Y, a = px, (12 if i == 0 else 27), a0
        P = [(X, Y)]
        for q in (1, .85, .8):
            r = _m.radians(a + 90); X += cs(r) * L * q; Y += sn(r) * L * q; P.append((X, Y)); a += c
        d = "M" + " L".join(f"{u:.1f},{v:.1f}" for u, v in P[:3]); e = f"M{P[2][0]:.1f},{P[2][1]:.1f} L{P[3][0]:.1f},{P[3][1]:.1f}"
        o += ln(d, INK, 15) + ln(e, INK, 11) + ln(d, skin, 8) + ln(e, "#2c2a26", 5) + "".join(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="5" fill="{tint(skin, .12)}" {ND}/>' for u, v in P[1:3])
    return o + f'<path d="M-10,-8 Q-19,14 -15,30 Q0,38 15,29 Q17,12 10,-8Z" fill="{skin}" stroke-width="5"/>' + ln("M-8,8 L-9,26 M-1,6 L-1,28 M6,8 L8,26", dk, 3) + '</g>'


def bone(x, y, rot, L=90, col="#e4dcc2", w=1.0):
    h = L / 2
    d = f"M-6,{-h + 10} Q-22,{-h + 8} -18,{-h - 8} Q-8,{-h - 18} 0,{-h - 5} Q8,{-h - 18} 18,{-h - 8} Q22,{-h + 8} 6,{-h + 10} L6,{h - 10} Q22,{h - 8} 18,{h + 8} Q8,{h + 18} 0,{h + 5} Q-8,{h + 18} -18,{h + 8} Q-22,{h - 8} -6,{h - 10}Z"
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({w})">{sh(d, col, w=4.5, sx=5, sy=2, extra=ln(f"M-1,{-h + 22} V{-4} M2,8 v{h - 28}", "#a89a78", 2.5))}</g>'


def skull(x, y, rot=0, s=1.0):
    o = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + sh("M-38,-6 Q-44,-52 0,-56 Q44,-52 38,-6 Q38,10 26,14 L24,36 Q0,44 -24,36 L-26,14 Q-38,10 -38,-6Z", "#ddd4b8", w=5, sx=9)
    return o + '<path d="M-28,-8 Q-26,-26 -12,-22 Q-2,-14 -8,2 Q-22,8 -28,-8Z M28,-8 Q26,-26 12,-22 Q2,-14 8,2 Q22,8 28,-8Z M0,6 L-6,18 H6Z" fill="#120d10" stroke="none"/>' + ln("M-14,26 V38 M-5,26 V40 M5,26 V40 M14,26 V38 M-22,26 H22", "#3a3026", 3) + '</g>'


FACE = "M-42,-34 Q-50,-96 0,-102 Q50,-96 44,-34 Q46,-8 30,10 Q30,46 14,66 Q4,76 -8,66 Q-26,46 -29,10 Q-46,-8 -42,-34Z"


def face(skin, t, look, bl, whistle, grin, lit=1.0):
    dk = tint(skin, -.72); md = tint(skin, -.42)
    ex = (f'<path d="M-46,-6 Q-22,0 -20,30 Q-20,46 -12,62 Q-34,44 -34,14Z M46,-6 Q24,0 22,30 Q22,46 14,62 Q34,44 36,14Z" fill="{dk}" opacity=".72"/>'
          f'<path d="M-60,-120 H60 V-44 Q0,-24 -60,-44Z" fill="#07060c" opacity=".62"/>')
    o = sh(FACE, skin, w=5.5, sx=12, sy=5, dk=.45, extra=ex)
    for g in (-1, 1):
        x = g * 19
        o += f'<path d="M{x - 17},-30 Q{x - 12},-50 {x + 3},-48 Q{x + 19},-46 {x + 17},-26 Q{x + 8},-12 {x - 6},-14 Q{x - 18},-18 {x - 17},-30Z" fill="#0a070c" stroke="{dk}" stroke-width="4"/>'
        px, py = x + look[0] * 6, -31 + look[1] * 5; r = 5.4 * (1 + .1 * sn(t * 7 + g))
        if bl > .5: o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="17" fill="#d8ff7a" opacity=".20" {ND}/><circle cx="{px:.1f}" cy="{py:.1f}" r="10" fill="#d8ff7a" opacity=".42" {ND}/><circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="#f6ffce" {ND}/>'
        o += ln(f"M{x - 15},-10 q13,9 28,0 M{x - 9},-2 q9,5 18,0", dk, 2.6)
    o += f'<path d="M-3,-26 Q-13,2 -11,10 Q0,18 12,9 Q12,2 5,-24" fill="{tint(skin, .1)}" stroke="{dk}" stroke-width="3.5"/><path d="M-8,10 q4,-4 6,1 M9,9 q-4,-3 -6,2" fill="none" stroke="#120d10" stroke-width="4"/>'
    if whistle > .3:
        q = 1 + .16 * sn(t * 5.3)
        o += f'<ellipse cx="2" cy="37" rx="{14 * q:.1f}" ry="{15 * q:.1f}" fill="{md}" stroke-width="3.5"/><ellipse cx="2" cy="37" rx="{6.5 * q:.1f}" ry="{8.5 * q:.1f}" fill="#0d0508" {ND}/>' + ln("M-15,28 l-7,-5 M-17,37 h-8 M-14,46 l-6,5 M19,28 l7,-5 M21,37 h8 M18,46 l6,5", dk, 3)
    else:
        h = 6 + 10 * grin
        o += f'<path d="M-25,28 Q0,{34 + h:.0f} 27,27 Q22,{40 + h:.0f} 2,{44 + h:.0f} Q-18,{41 + h:.0f} -25,28Z" fill="#150709" stroke-width="4"/>'
        for i in range(8):
            x = -19 + i * 5.6; y = 31 + (1 - ((x - 1) / 24) ** 2) * (h * .5 + 1.5)
            o += f'<path d="M{x - 2.4:.1f},{y:.1f} l2.4,{9 + (i % 3) * 2} l2.4,{-9 - (i % 3) * 2}Z" fill="#cfc394" stroke-width="1.6"/>'
        o += ln("M-32,20 Q-28,26 -25,29 M33,19 Q29,25 27,28", dk, 3.5)
    return o


def hat(t):
    st = "#8a7446"; w = sn(t * 1.7) * 3
    weave = "".join(ln(f"M{x},-20 q{x * .1:.0f},24 {x * .22:.0f},44", "#5c4a28", 2.4, .7) for x in range(-150, 151, 15)) + ln("M-150,-6 Q0,28 150,-6 M-158,4 Q0,40 158,4", "#c0a468", 2.6, .55)
    o = sh(f"M-52,-10 Q-58,-62 -34,-92 Q-14,-106 -4,-92 Q10,-108 34,-94 Q58,-64 54,-10Z", st, w=5.5, sx=13, extra=ln("M-40,-70 Q0,-56 42,-72 M-48,-46 Q0,-30 50,-48 M-30,-90 Q-24,-50 -30,-10 M30,-90 Q26,-50 32,-10 M-2,-92 V-10", "#5c4a28", 2.6, .8))
    o += '<path d="M-54,-30 Q0,-10 55,-30 L56,-8 Q0,12 -55,-8Z" fill="#4a1c1c" stroke-width="4"/>'
    d = f"M-160,{4 + w:.0f} Q-172,-12 -146,-16 Q-90,-2 -52,-14 Q0,4 54,-14 Q92,-2 146,-18 Q174,-12 162,{2 - w:.0f} L146,6 L150,18 L124,12 L120,26 L96,18 Q40,34 0,34 Q-50,34 -92,20 L-104,30 L-112,16 L-136,20 L-138,8Z"
    return o + sh(d, st, w=5.5, sx=5, sy=11, extra=weave)


def silbon3(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0, speed=1.0, k=1.0, grin=.4, hands=None, feet=True, legs=True):
    """El Silbon, ~830 units tall incl. hat, feet at (x, y), faces right. mode: stand | whistle | walk | count | reach | loom.
    Walking: call with x moving 135 * speed * s units per second, then the feet stay planted. k (0-1) blends reach / loom in."""
    f = -1 if flip else 1; skin, cloth, band, pants = "#aab6a6", "#5b5348", "#7a2f2a", "#2e2d38"
    br = sn(t * 1.25); wd = sn(t * .9) * .6 + sn(t * 2.3 + 1) * .4                                    # breath, wind
    bl = .1 if (t % 4.7) < .13 or 0 < (t % 4.7) - .26 < .1 else 1.0
    L1, L2 = 178, 176; hipx, hipy = 0.0, -371 + br * 2; lean = 3 + sn(t * .8) * 1.2; hr = sn(t * .62) * 3 + look[0] * 5; hx = 0; swing = 0.0
    F = [(-26, 0, 0), (30, 0, 0)]
    if mode == "walk":
        T = 1.5 / speed; st = 126; F = []
        for i in (0, 1):                                                                              # 62% of the time planted, then an eased swing
            u = (t / T + i * .5) % 1.0
            if u < .62: q = u / .62; F.append((st * (.5 - q), 0, -20 * cl((q - .8) / .2)  if q > .8 else 10 * cl(1 - q / .12)))
            else: q = (u - .62) / .38; e = ease(q); F.append((st * (-.5 + e), -58 * sn(_m.pi * q) ** 1.2, mix(-28, 16, e)))
        c = 2 * _m.pi * t / T; hipy = -352 - 9 * cs(2 * c - 1.1); lean = 11 + 2.2 * sn(2 * c); swing = cs(c + .35); hr = -5 + 2.5 * sn(2 * c - 1.2) + look[0] * 4
    elif mode == "count": lean = 19 + br * 1.2; hipy = -330; F = [(-44, 0, 0), (48, 0, 0)]; hr = 10 + sn(t * .9) * 4
    elif mode in ("reach", "loom"): lean = mix(3, 13, k) + br; hr = mix(0, 9, k) + sn(t * .7) * 3
    elif mode == "whistle": lean = 3 + sn(t * 1.05) * 2.2; hr = -5 + sn(t * 1.05 - .5) * 5 + look[0] * 5
    a = _m.radians(lean); R = lambda px, py: (hipx + px * cs(a) - py * sn(a), hipy + px * sn(a) + py * cs(a))   # torso space -> body space
    shl, shr, neck = R(-52, -238 - br * 3), R(50, -236 - br * 3), R(4, -262 - br * 3)
    # ---- where do the hands go?
    HL, HR, rl, rr, cul, cur = R(-92 + sn(t * .9) * 5, 22), R(84 + sn(t * .9 + .6) * 5, 26), 6, -6, .35, .35; held = ""
    if mode == "walk": HL, HR = R(-30 - 100 * swing, 34 - 26 * abs(swing)), R(34 + 100 * swing, 38 - 26 * abs(swing)); rl, rr = 14 * swing + 8, -14 * swing - 12
    if mode == "count":
        u = (t % 3.4) / 3.4; e = ease(u / .3) - ease((u - .72) / .28); HR = (mix(196, 170, e), mix(-120, -470, e)); rr = mix(-30, -150, e); cur = .9
        HL = (128 + sn(t * 1.1) * 5, -200); rl = -70; cul = .2 + .5 * (.5 + .5 * sn(t * 2.6)); held = (HR, -52 + 30 * e + sn(t * 1.6) * 5)
    if mode == "reach": HR = tuple(mix(p, q, k) for p, q in zip(HR, (shr[0] + 262, shr[1] + 40 + sn(t * 1.4) * 9))); rr = mix(-6, -88, k); cur = .25 + .45 * (.5 + .5 * sn(t * 2.2))
    if mode == "loom":
        HL = tuple(mix(p, q, k) for p, q in zip(HL, (shl[0] - 96, shl[1] + 92 + sn(t * 1.5) * 9))); HR = tuple(mix(p, q, k) for p, q in zip(HR, (shr[0] + 200, shr[1] + 70 + sn(t * 1.5 + 1) * 9))); rl, rr = mix(6, 24, k), mix(-6, -62, k); cul = cur = .2 + .5 * (.5 + .5 * sn(t * 2.2))
    if hands: HL, HR = hands
    if mode in ("stand", "whistle"): HL = R(-18, -176 + br * 3); rl = -120; cul = 1.1                    # this hand holds the rope of the sack

    def leg(i):
        fx, fy, fr = F[i]; px = hipx + (-13, 13)[i]; kx, ky, ax, ay = ik(px, hipy, fx, fy - 26, L1, L2, -1)
        foot = f'<g transform="translate({ax:.1f},{ay:.1f}) rotate({fr:.1f})">' + sh("M-13,-12 Q-22,18 -14,26 L44,26 Q62,24 56,14 Q36,4 13,-12Z", tint(skin, -.18), w=5, sx=5, extra=ln("M34,12 l4,14 M43,14 l3,12 M51,16 l2,10", tint(skin, -.65), 3)) + '</g>'
        mx, my = mix(kx, ax, .55), mix(ky, ay, .55)
        return foot + seg(kx, ky, ax, ay, 11, 9, tint(skin, -.12)) + seg(kx, ky, mx, my, 21, 22, pants) + seg(px, hipy, kx, ky, 27, 20, pants)

    def arm(S, H, r, c, th, bend):
        ex, ey, wx, wy = ik(*S, *H, 142, 146, bend); mx, my = mix(S[0], ex, .82), mix(S[1], ey, .82); q = sn(t * 2.4 + th) * 5
        return seg(ex, ey, wx, wy, 13, 9, skin, ln("M-3,20 V120", tint(skin, -.5), 3)) + claw(wx, wy, r, skin, c, th, t) + seg(S[0], S[1], ex, ey, 14, 12, skin) + seg(S[0], S[1], mx, my, 25, 24 + q * .3, tint(cloth, -.12))
    o = f'<g opacity="{alpha:.2f}" transform="translate({x:.1f},{y:.1f}) scale({f * s},{s})" {OUT}>' + (shadow(120, 18, 10) if feet else "")
    # ---- sack on the back: swings after the body
    sw = 5 * sn(2 * _m.pi * t / 1.5 * speed * 2 - 1.6) if mode == "walk" else 2 * sn(t * 1.05 - .8); bx, by = R(-46, -226)
    sack = f'<g transform="translate({bx:.1f},{by:.1f}) rotate({sw + lean * .5:.1f})">' + bone(-74, -34, -34 + sw * .8, 120) + bone(-26, -52, 6 - sw * .6, 130) + bone(-108, -4, -66, 96) + skull(-58, -30, -14 + sw, .8)
    sack += sh("M-6,-20 Q-70,-34 -118,6 Q-176,92 -150,190 Q-120,262 -48,258 Q24,244 30,150 Q30,50 -6,-20Z", "#7b6540", w=6.5, sx=24, sy=12,
               extra="".join(ln(f"M{-170 + i * 14},-30 q{-12 + i},150 {6 + i},300", "#4e3d22", 2.2, .5) for i in range(15)) + "".join(ln(f"M-180,{i * 15 - 10} q100,26 220,0", "#a88d5c", 2, .4) for i in range(18)) + folds(((-20, -10, -80, 130, 9), (0, 0, -20, 170, 10), (-70, -14, -130, 110, 8)), "#7b6540")
               + '<path d="M-116,120 l62,-10 l10,56 l-64,12Z" fill="#5e4a2c" stroke="#2a2014" stroke-width="4"/>' + ln("M-120,132 l12,-4 M-112,174 l12,-6 M-58,120 l12,2 M-52,150 l12,2 M-90,108 l2,12 M-76,180 l0,-12", "#d8c08a", 3.5)) + ln("M-122,10 Q-60,-30 2,-16", INK, 17) + ln("M-122,10 Q-60,-30 2,-16", "#b09a66", 9) + '</g>'
    o += sack
    if legs: o += leg(0) + leg(1)
    back = arm(shl, HL, rl, cul, -1, 1)
    if mode not in ("stand", "whistle"): o += back
    # ---- poncho: hem follows wind and step
    g = -swing * 16 if mode == "walk" else wd * 9
    H = []; n = 14
    for i in range(n + 1):
        u = i / n; X = mix(-104, 108, u) + g * (.6 + .5 * sn(i * .9 + t * 2.2)); Y = 46 + 26 * sn(u * _m.pi) + (24 if i % 2 else -10) + (i * 7 % 5) * 5 + 5 * sn(t * 2.6 + i * 1.1); H.append(R(X, Y))
    A = [R(-22, -276), R(-66, -244), R(-98, -120)]; B = [R(102, -120), R(70, -244), R(28, -276)]
    P = lambda p: f"{p[0]:.0f},{p[1]:.0f}"
    d = f"M{P(A[0])} Q{P(R(-52, -268))} {P(A[1])} Q{P(R(-92, -190))} {P(A[2])} L" + " L".join(P(p) for p in H) + f" L{P(B[0])} Q{P(R(96, -190))} {P(B[1])} Q{P(R(56, -268))} {P(B[2])} Q{P(R(2, -262))} {P(A[0])}Z"
    tr = f'<g transform="translate({hipx:.1f},{hipy:.1f}) rotate({lean:.1f})">'
    stripes = f'<path d="M-130,-46 Q0,-6 130,-48 L132,-26 Q0,18 -132,-24Z" fill="{band}"/><path d="M-130,-8 Q0,34 132,-10 L132,0 Q0,46 -132,2Z" fill="#a08a58"/>' + ln("M-120,-36 l14,18 l14,-14 l14,18 l14,-14 l14,18 l14,-14 l14,18 l14,-14 l14,18 l14,-14 l14,18 l14,-14 l14,16 l14,-14 l14,14 l14,-16", "#c8a85c", 4)
    o += sh(d, cloth, w=6, sx=20, sy=8, extra=tr + stripes + folds(((-20, -262, -78 + g, 70, 11), (4, -256, -22 + g, 80, 12), (26, -262, 42 + g, 80, 12), (44, -250, 88 + g, 70, 9)), cloth) + ln("M-60,-150 l22,26 M-52,-128 l-6,-14 M60,-96 l-20,22", "#2a2520", 5) + '</g>')
    # ---- rope over the shoulder
    if mode in ("stand", "whistle"):
        p, q = R(-60, -244), R(-14, -160); o += ln(f"M{P(p)} Q{P(R(-34, -214))} {P(q)}", INK, 15) + ln(f"M{P(p)} Q{P(R(-34, -214))} {P(q)}", "#b09a66", 8) + back
    else: p, q = R(-60, -246), R(64, -86); o += ln(f"M{P(p)} Q{P(R(6, -190))} {P(q)}", INK, 14) + ln(f"M{P(p)} Q{P(R(6, -190))} {P(q)}", "#b09a66", 7)
    # ---- neck, hair, head
    o += f'<g transform="translate({neck[0]:.1f},{neck[1]:.1f}) rotate({lean * .35:.1f})">' + sh("M-15,16 Q-13,-20 -14,-46 L16,-46 Q14,-20 19,16Z", skin, w=5, sx=8, extra=ln("M-5,-44 L-2,12 M8,-44 L4,12", tint(skin, -.55), 4)) + f'<g transform="translate(3,-86) rotate({hr:.1f})">'
    hd = sn(t * 1.25 - .6) * 5 + wd * 6
    for g2 in (-1, 1):
        o += "".join(f'<path d="M{g2 * (30 + i * 5)},-70 Q{g2 * (48 + i * 6) - hd * .4:.0f},{0 + i * 6} {g2 * (38 + i * 9) - hd * (1 + i * .3):.0f},{70 + (i * 37) % 50} Q{g2 * (36 + i * 4)},{10} {g2 * (24 + i * 5)},-60Z" fill="#17161c" stroke-width="2.5"/>' for i in range(4))
    o += face(skin, t, look, bl, 1.0 if mode in ("whistle", "loom", "count") else 0.0, grin)
    o += "".join(f'<path d="M{b},-72 Q{b + 8 * g3},-30 {b + 6 * g3 - hd * .5:.0f},{c} Q{b + 1 * g3},-30 {b - 6 * g3},-70Z" fill="#17161c" stroke-width="2"/>' for b, c, g3 in ((-36, 22, -1), (-28, -2, -1), (36, 18, 1), (29, -6, 1)))
    o += f'<g transform="translate(1,-86) rotate({-2 + sn(t * 1.25 - .3) * 1.2:.1f})">{hat(t)}</g></g></g>'
    front = arm(shr, HR, rr, cur, 1, -1 if mode in ("count", "reach", "loom") else 1)
    if held: (hx_, hy_), r_ = held; o += bone(hx_ + 26, hy_ - 20, r_, 150)
    return o + front + '</g>'


def breath(x, y, t, d=1, n=3, L=520, col="#d9f7b0", s=1.0, op=.7):
    """The whistle, seen as thin streams of cold air."""
    o = ""
    for j in range(n):
        g = uid(); P = []; a = op * (.65 + .35 * sn(t * 2.2 + j * 2.1)); c = .28 + .2 * sn(t * 1.3 + j)
        for i in range(41):
            u = i / 40; P.append(f"{x + d * u * L:.1f},{y - u * (90 + 60 * j) * s + sn(u * 7 - t * 3.4 + j * 1.9) * 46 * u * s + (j - 1) * 16 * u:.1f}")
        o += (f'<defs><linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="{x}" y1="0" x2="{x + d * L}" y2="0"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset=".08" stop-color="{col}" stop-opacity="{a:.2f}"/>'
              f'<stop offset="{c:.2f}" stop-color="{col}" stop-opacity="{a * .8:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>'
              f'<path d="M{" L".join(P)}" fill="none" stroke="url(#{g})" stroke-width="{16 * s:.1f}" opacity=".25"/><path d="M{" L".join(P)}" fill="none" stroke="url(#{g})" stroke-width="{5.5 * s:.1f}"/>')
    return o


# ------------------------------------------------------------------ landscape
def blurred(body, sd):
    i = uid(); return f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{sd}"/></filter><g filter="url(#{i})">{body}</g>'


def ground(y, top, bot):
    i = uid(); return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect x="-20" y="{y}" width="1400" height="{2440 - y}" fill="url(#{i})"/>'


def blades(y, h, n, seed, x0=-30, x1=1380, lean=.25, w=.055):
    """One path with n curved grass blades standing on y."""
    r = random.Random(seed); d = ""
    for _ in range(n):
        x, q = r.uniform(x0, x1), h * r.uniform(.45, 1.15); b = q * (lean + r.uniform(-.28, .28)); e = max(2, q * w)
        d += f"M{x - e:.0f},{y + 8} Q{x + b * .25:.0f},{y - q * .6:.0f} {x + b:.0f},{y - q:.0f} Q{x + b * .3 + e:.0f},{y - q * .5:.0f} {x + e:.0f},{y + 8}Z "
    return d


def meadow(y, far, near, lit, seed=1, rows=9, yend=2400, h0=16, h1=190):
    """Sea of tall grass: rows that get bigger, darker and sharper towards the viewer, with moonlit tips."""
    o = ground(y, far, near); Ys = [y + (yend - y) * (i / (rows - 1)) ** 1.7 + 4 for i in range(rows)] + [yend + 60]
    for i in range(rows):
        u = i / (rows - 1); Y = Ys[i]; gap = min(Ys[i + 1] - Y + 14, 150); h = h0 + (h1 - h0) * u ** 1.4; c = _mixc(far, near, u ** .7); b = round(Y + gap); d = tint(c, -.16)
        o += f'<rect x="-20" y="{Y:.0f}" width="1400" height="{2460 - Y:.0f}" fill="{d}"/><path d="{blades(b, h + gap, int(330 - 190 * u), seed * 31 + i, w=.05)}" fill="{d}"/>'
        o += f'<path d="{blades(b, h + gap, int(120 - 60 * u), seed * 57 + i, w=.036)}" fill="{_mixc(c, lit, .26 - .12 * u)}"/><path d="{blades(b, (h + gap) * .9, int(120 - 60 * u), seed * 77 + i, w=.05)}" fill="{tint(c, -.38)}"/>'
    return o


def _mixc(a, b, k):
    A, B = ([int(c[j:j + 2], 16) for j in (1, 3, 5)] for c in (a, b)); return "#" + "".join(f"{int(p + (q - p) * k):02x}" for p, q in zip(A, B))


def wind_grass(t, y=2420, h=300, n=34, col="#070b0c", seed=5, x0=-60, x1=1410):
    """Front row that really moves: gusts travel from left to right."""
    r = random.Random(seed); d = ""
    for _ in range(n):
        x, q = r.uniform(x0, x1), h * r.uniform(.5, 1.1); b = q * (.16 + r.uniform(-.2, .2)) + (sn(t * 1.5 - x * .006) * .10 + sn(t * 3.7 - x * .013) * .035) * q; e = q * .034
        d += f"M{x - e:.0f},{y} Q{x + b * .2:.0f},{y - q * .6:.0f} {x + b:.0f},{y - q:.0f} Q{x + b * .28 + e:.0f},{y - q * .5:.0f} {x + e:.0f},{y}Z "
    return f'<path d="{d}" fill="{col}"/>'


def bigmoon(x, y, r, col="#f3e9c8", op=.5):
    i, j, k = uid(), uid(), uid()
    c = random.Random(int(r)); spots = "".join(f'<ellipse cx="{x + r * c.uniform(-.7, .7):.0f}" cy="{y + r * c.uniform(-.7, .7):.0f}" rx="{(q := r * c.uniform(.06, .3)):.0f}" ry="{q * .8:.0f}" fill="#9c9478" opacity="{c.uniform(.12, .3):.2f}"/>' for _ in range(16))
    return (glow(x, y, r * 3.4, col, op) + glow(x, y, r * 1.6, col, op) + f'<defs><radialGradient id="{i}" cx=".4" cy=".36"><stop offset="0" stop-color="#fffbe8"/><stop offset=".7" stop-color="{col}"/><stop offset="1" stop-color="{tint(col, -.2)}"/></radialGradient><clipPath id="{j}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>'
            f'<filter id="{k}"><feGaussianBlur stdDeviation="{r * .035:.1f}"/></filter></defs><circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/><g clip-path="url(#{j})"><g filter="url(#{k})">{spots}</g></g>')


def streaks(y0, y1, col, n=9, seed=2, op=.5):
    """Thin long night clouds."""
    r = random.Random(seed)
    return blurred("".join(f'<ellipse cx="{r.randint(0, 1350)}" cy="{r.randint(y0, y1)}" rx="{r.randint(220, 620)}" ry="{r.randint(8, 30)}" fill="{col}" opacity="{r.uniform(.3, 1) * op:.2f}"/>' for _ in range(n)), 9)


def mist(y, col="#8fa0c0", op=.4, h=70):
    return blurred("".join(f'<ellipse cx="{x}" cy="{y + d}" rx="{q}" ry="{h}" fill="{col}" opacity="{op}"/>' for x, d, q in ((150, 0, 520), (720, 24, 600), (1250, -8, 480))), 34)


def moriche(x, y, h, col, seed=1, sd=0):
    """Llanos palm: thin trunk, round crown of split fans."""
    r = random.Random(seed); w = h * .022; b = h * r.uniform(-.05, .07); cx, cy = x + b, y - h; q = h * .34
    o = f'<path d="M{x - w:.0f},{y} Q{x + b * .3 - w:.0f},{y - h * .5:.0f} {cx - w * .7:.0f},{cy:.0f} L{cx + w * .7:.0f},{cy:.0f} Q{x + b * .3 + w:.0f},{y - h * .5:.0f} {x + w * 1.3:.0f},{y}Z" fill="{col}"/>'
    for i in range(17):
        a = _m.radians(-215 + i * 15.6 + r.uniform(-5, 5)); L = q * r.uniform(.8, 1.08); fx, fy = cx + cs(a) * L * .55, cy + sn(a) * L * .55; d = ""
        for j in range(-4, 5):
            e = a + j * .2; d += f"M{fx:.0f},{fy:.0f} L{fx + cs(e) * L * .55:.0f},{fy + sn(e) * L * .55 + L * .1:.0f} L{fx + cs(e + .12) * L * .3:.0f},{fy + sn(e + .12) * L * .3:.0f}Z "
        o += f'<path d="M{cx:.0f},{cy:.0f} L{fx:.0f},{fy:.0f}" stroke="{col}" stroke-width="{max(2, w * .5):.1f}" fill="none"/><path d="{d}" fill="{col}"/>'
    return blurred(o, sd) if sd else o


def deadtree(x, y, h, col, seed=3):
    r = random.Random(seed); o = ""
    def br(x, y, a, L, w, n):
        nonlocal o
        X, Y = x + cs(a) * L, y + sn(a) * L; mx, my = (x + X) / 2 + r.uniform(-.12, .12) * L, (y + Y) / 2
        nx, ny = -sn(a), cs(a); o += f'<path d="M{x + nx * w:.1f},{y + ny * w:.1f} Q{mx + nx * w * .7:.1f},{my + ny * w * .7:.1f} {X:.1f},{Y:.1f} Q{mx - nx * w * .7:.1f},{my - ny * w * .7:.1f} {x - nx * w:.1f},{y - ny * w:.1f}Z" fill="{col}"/>'
        if n:
            for _ in range(3): u = r.uniform(.45, .92); br(x + (X - x) * u, y + (Y - y) * u, a + r.choice((-1, 1)) * r.uniform(.35, .95), L * r.uniform(.45, .68), w * .5, n - 1)
    br(x, y, -_m.pi / 2 + .06, h, h * .05, 4)
    return o


def fire(x, y, s, t):
    sp = "".join(f'<circle cx="{x + sn(i * 2.3 + t * 1.7) * 60 * s + (i % 5 - 2) * 18:.0f}" cy="{y - ((t * .42 + i * .137) % 1) * 620 * s:.0f}" r="{3 + i % 3}" fill="#ffc45a" opacity="{1 - ((t * .42 + i * .137) % 1):.2f}" {ND}/>' for i in range(14))
    logs = f'<g transform="translate({x},{y}) scale({s})" {OUT}>' + "".join(f'<g transform="rotate({a}) translate({q},0)">{sh("M-110,-20 Q-122,0 -110,20 L110,17 Q120,0 110,-17Z", "#4a3020", "bark", (-110, -20, 110, 20), 5 + q, 5)}</g>' for a, q in ((12, 10), (-14, -8), (2, 0))) + '</g>'
    return glow(x, y - 90 * s, 520 * s, "#ff8a30", .34 + .05 * sn(t * 9)) + flame(x - 40 * s, y - 6, 1.25 * s, t, 1.0) + flame(x + 44 * s, y - 6, 1.1 * s, t, 2.2) + logs + flame(x, y + 2, 1.7 * s, t, .3) + sp
