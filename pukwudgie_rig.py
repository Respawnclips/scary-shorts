"""The Pukwudgie (Wampanoag folklore, Massachusetts): top-style rig. IK legs with planted feet, IK arms, bow that really draws, ears / topknot / fringe that follow later.
Plus New England swamp landscape helpers. Reuses the helpers of silbon_rig.py."""
import math as _m, random
from toon import tint, uid, OUT, glow
from beasts import sh, ln, folds, limbd, shadow, flame, ND, INK
from silbon_rig import (ik, seg, claw, ease, mix, cl, sn, cs, blurred, ground, blades, meadow, _mixc, wind_grass, bigmoon, streaks, mist, breath, fire, moriche, deadtree)

SKIN, SKIN_D = "#8e9c97", "#3d4a47"
TUNIC, BELT, HAIR = "#6b4a2e", "#36261a", "#121318"
WALK_T, WALK_ST = .66, 64.0
STEP = WALK_ST / (.62 * WALK_T)                       # units per second at speed 1, scale 1: feet stay planted when x moves with this speed


def bow(bx, by, rot, nx, ny, sc=1.0):
    """Little yew bow with grip at (bx, by); string pulled to (nx, ny) in the same (body) space."""
    tip_t = (0, -118); tip_b = (0, 118)
    o = f'<g transform="translate({bx:.1f},{by:.1f}) rotate({rot:.1f}) scale({sc})">'
    o += sh("M-8,-126 Q40,-60 16,0 Q40,60 -8,126 L-2,128 Q58,60 30,0 Q58,-60 -2,-128Z", "#7a5632", w=4.5, sx=4, sy=2, extra=ln("M22,-70 v-8 M24,70 v8 M18,0 h10", "#3a2814", 3))
    o += ln("M-4,-12 Q10,0 -4,12", "#c9b080", 9) + ln("M-4,-12 Q10,0 -4,12", "#4a3a24", 3)
    o += '</g>'
    a = _m.radians(rot); T = lambda px, py: (bx + (px * cs(a) - py * sn(a)) * sc, by + (px * sn(a) + py * cs(a)) * sc)
    (t1x, t1y), (t2x, t2y) = T(-5, -126), T(-5, 126)
    o += ln(f"M{t1x:.1f},{t1y:.1f} L{nx:.1f},{ny:.1f} L{t2x:.1f},{t2y:.1f}", "#e6dcc0", 3.2)
    return o


def arrow(x, y, ang, L=150, tip="#8fd05a", t=0.0, drip=True):
    o = f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">' + ln(f"M0,0 L{L},0", INK, 7) + ln(f"M0,0 L{L},0", "#c9a872", 3.6)
    o += f'<path d="M{L - 4},-9 L{L + 34},0 L{L - 4},9 Q{L + 4},0 {L - 4},-9Z" fill="#33382e" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{L + 4},-5 L{L + 30},0 L{L + 4},5Z" fill="{tip}" opacity=".85" {ND}/>'
    o += f'<path d="M4,0 L-14,-12 L14,-10Z M4,0 L-14,12 L14,10Z M20,0 L4,-13 L30,-11Z M20,0 L4,13 L30,11Z" fill="#a83a2a" stroke="{INK}" stroke-width="2.5"/>' + '</g>'
    if drip: o += f'<circle cx="{x + cs(_m.radians(ang)) * (L + 20):.1f}" cy="{y + sn(_m.radians(ang)) * (L + 20) + 14 + ((t * 1.3) % 1) * 22:.1f}" r="4" fill="{tip}" opacity="{1 - (t * 1.3) % 1:.2f}" {ND}/>'
    return o


HEAD = "M-58,-36 Q-64,-104 0,-112 Q64,-104 58,-36 Q62,4 42,40 Q26,76 0,80 Q-26,76 -42,40 Q-62,4 -58,-36Z"


def ear(side, t, wig, lit=1.0):
    g = side; r = g * (2.5 * sn(t * .9 + g) + wig)
    d = "M44,-8 Q90,-24 104,-98 Q106,-118 116,-112 Q122,-40 88,14 Q66,30 44,30Z"
    inner = "M56,-4 Q86,-22 100,-84 Q100,-36 78,6 Q66,14 56,14Z"
    veins = ln("M62,0 Q84,-20 96,-72 M66,8 Q88,-8 102,-40 M70,14 Q88,4 100,-16", tint(SKIN_D, -.2), 2.5, .8)
    return f'<g transform="scale({g},1) rotate({-r:.1f},46,10)">' + sh(d, SKIN, w=5, sx=7, sy=3, extra=f'<path d="{inner}" fill="#5a4a50" opacity=".7"/>' + veins) + '</g>'


def face(t, look, bl, grin, mouth_open=0.0, glow_=1.0):
    dk = tint(SKIN, -.72); o = sh(HEAD, SKIN, w=5.5, sx=11, sy=5, dk=.5,
                                   extra=f'<path d="M-62,-30 Q-40,8 -20,30 Q-24,56 0,72 Q-40,62 -56,20Z" fill="{SKIN_D}" opacity=".35"/><path d="M-60,-120 H60 V-60 Q0,-40 -60,-60Z" fill="#07060c" opacity=".35"/>'
                                         + "".join(f'<circle cx="{random.Random(i).randint(-50, 50)}" cy="{random.Random(i + 9).randint(-60, 60)}" r="{random.Random(i + 3).randint(2, 5)}" fill="{SKIN_D}" opacity=".5"/>' for i in range(14)))
    # wrinkles on the forehead
    o += ln("M-34,-78 Q0,-88 34,-78 M-26,-66 Q0,-72 26,-66", SKIN_D, 3, .8)
    for g in (-1, 1):
        x = g * 25; px, py = x + look[0] * 5, -16 + look[1] * 4
        o += f'<path d="M{x - 20},-14 Q{x - 14},-38 {x + 2},-36 Q{x + 22},-34 {x + 20},-12 Q{x + 10},2 {x - 4},0 Q{x - 18},-2 {x - 20},-14Z" fill="#0b090c" stroke="{dk}" stroke-width="3.5"/>'
        if bl > .5:
            o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="22" fill="#ffb13a" opacity="{.16 * glow_:.2f}" {ND}/><circle cx="{px:.1f}" cy="{py:.1f}" r="14" fill="#ffb13a" opacity="{.34 * glow_:.2f}" {ND}/>'
            o += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="9.5" ry="11" fill="#ffc94a" {ND}/><ellipse cx="{px + g * .4:.1f}" cy="{py:.1f}" rx="3.2" ry="8.5" fill="#1a0c06" {ND}/><circle cx="{px - 3:.1f}" cy="{py - 4:.1f}" r="2.4" fill="#fff6d0" {ND}/>'
        else: o += f'<path d="M{x - 20},-14 Q{x - 14},-38 {x + 2},-36 Q{x + 22},-34 {x + 20},-12 Q{x},-2 {x - 20},-14Z" fill="{SKIN}" {ND}/>' + ln(f"M{x - 18},-13 q18,8 36,-1", dk, 4)
        o += f'<path d="M{x - 26},{-40 + g * 0} Q{x},{-52 + g * 4} {x + g * 24},{-34 - g * 6}" fill="none" stroke="#0a090c" stroke-width="8" stroke-linecap="round"/>'    # heavy brow
        o += ln(f"M{x - 16},4 q14,9 30,0", dk, 2.6, .8)
    o += sh("M-11,-16 Q-18,14 -9,40 Q2,56 22,50 Q14,38 13,24 Q13,4 8,-16Z", tint(SKIN, .04), w=4, sx=5, sy=2, extra='<path d="M10,36 q5,6 10,3" stroke="#120c10" stroke-width="3.5" fill="none"/>')
    o += ln("M-4,44 q-3,-3 -6,0", "#120c10", 3.5)
    h = 3 + 9 * grin + 16 * mouth_open
    o += f'<path d="M-26,58 Q0,{62 + h * .7:.0f} 27,57 Q22,{68 + h:.0f} 1,{70 + h:.0f} Q-20,{68 + h:.0f} -26,58Z" fill="#17070a" stroke="{INK}" stroke-width="3.5"/>'
    for i in range(7):
        x = -19 + i * 6.3; y = 59 + (1 - (x / 26) ** 2) * 1.5
        o += f'<path d="M{x - 2.4:.1f},{y:.1f} l2.4,{6 + (i % 2) * 3} l2.4,{-6 - (i % 2) * 3}Z" fill="#dcd2a6" stroke="{INK}" stroke-width="1.3"/>'
    o += ln("M-31,52 Q-28,58 -26,60 M32,51 Q29,57 27,59", dk, 3)
    return o


def pukwudgie(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0, speed=1.0, k=1.0, grin=.35, feet=True, arrow_=True, wave=0.0):
    """~440 units tall incl. ears, feet at (x, y), faces right. mode: stand | walk | aim (k = how far the bow is drawn, 1 = full) | beckon | laugh | peek."""
    f = -1 if flip else 1; br = sn(t * 1.6); wd = sn(t * 1.1) * .6 + sn(t * 2.7 + 1) * .4
    bl = .1 if (t % 3.9) < .13 or 0 < (t % 3.9) - .3 < .1 else 1.0
    L1, L2 = 76, 74; hipx, hipy = 0.0, -140 + br * 1.6; lean = 3 + sn(t * .8); hr = sn(t * .6) * 3 + look[0] * 5; swing = 0.0; crouch = 0.0
    F = [(-22, 0, 0), (26, 0, 0)]; mo = 0.0
    if mode == "walk":
        T = WALK_T / speed; F = []
        for i in (0, 1):
            u = (t / T + i * .5) % 1.0
            if u < .62: q = u / .62; F.append((WALK_ST * (.5 - q), 0, -18 * cl((q - .8) / .2) if q > .8 else 9 * cl(1 - q / .12)))
            else: q = (u - .62) / .38; e = ease(q); F.append((WALK_ST * (-.5 + e), -34 * sn(_m.pi * q) ** 1.2, mix(-26, 14, e)))
        c = 2 * _m.pi * t / T; hipy = -132 - 5 * cs(2 * c - 1.1); lean = 9 + 2 * sn(2 * c); swing = cs(c + .35); hr = -4 + 2 * sn(2 * c - 1.2) + look[0] * 4
    elif mode == "aim": lean = mix(3, 10, k) + br * .6; hipy = -132 - 0; F = [(-46, 0, 4), (40, 0, -4)]; hr = mix(0, -6, k)
    elif mode == "laugh": lean = -4 + sn(t * 9) * 3; hipy = -138 + sn(t * 9) * 3; hr = -8 + sn(t * 9) * 4; mo = .8 + .2 * sn(t * 9)
    elif mode == "peek": lean = 12; hr = 6
    a = _m.radians(lean); R = lambda px, py: (hipx + px * cs(a) - py * sn(a), hipy + px * sn(a) + py * cs(a))
    shl, shr, neck = R(-36, -132 - br * 2), R(36, -132 - br * 2), R(2, -148 - br * 2)
    HL, HR = R(-62 + sn(t * 1.1) * 4, 2), R(66 + sn(t * 1.1 + .6) * 4, 10); cul = cur = .5; rl, rr = 8, -8
    bx, by, brot = HR[0] + 8, HR[1] - 34, 5; N = (bx - 6, by + 40 * 0); nock = None; held_arrow = False
    if mode == "walk": HL, HR = R(-22 - 64 * swing, 6 - 14 * abs(swing)), R(26 + 64 * swing, 10 - 14 * abs(swing)); rl, rr = 10 * swing + 6, -10 * swing - 6; bx, by, brot = HR[0] + 8, HR[1] - 34, 5 - 7 * swing
    if mode == "aim":
        B = (shr[0] + 168, shr[1] + 6); D = (mix(B[0] - 6, B[0] - 98, ease(k)), B[1] + 2); HR = B; HL = D; rr = -88; rl = -90; cul = cur = .95
        bx, by, brot = B[0], B[1], 0; N = D; nock = D; held_arrow = arrow_
    if mode == "beckon":
        HR = (shr[0] + 120 + 0, shr[1] - 40 + sn(t * 4.2) * 12); rr = -40 + sn(t * 4.2) * 14; cur = .2 + .7 * (.5 + .5 * sn(t * 4.2 + 1.6)); bx, by, brot = HL[0] - 6, HL[1] - 30, 4
        HL = R(-62, 2)
    if mode == "laugh": HL, HR = R(-40, -40 + sn(t * 9) * 5), R(50, -30 + sn(t * 9 + 1) * 5); bx, by, brot = HL[0] - 6, HL[1] - 30, 10
    if mode == "peek": HL, HR = R(-6, -120), R(40, -132); cul = cur = .8; rl = rr = -10; bx, by, brot = -900, -900, 0
    if mode not in ("aim",): N = (bx - 6 + sn(t * 1.3) * 1, by - 2)

    def leg(i):
        fx, fy, fr = F[i]; px = hipx + (-11, 11)[i]; kx, ky, ax, ay = ik(px, hipy + 8, fx, fy - 18, L1, L2, -1)
        foot = (f'<g transform="translate({ax:.1f},{ay:.1f}) rotate({fr:.1f})">' + sh("M-10,-12 Q-16,14 -10,18 L34,18 Q48,16 44,8 Q30,2 12,-12Z", tint(SKIN, -.15), w=4.5, sx=4, extra=ln("M28,6 l5,12 M35,8 l4,10 M41,9 l2,9", SKIN_D, 2.6)) + '</g>')
        mx, my = mix(kx, ax, .5), mix(ky, ay, .5)
        return foot + seg(kx, ky, ax, ay, 9, 7, tint(SKIN, -.1)) + seg(kx, ky, mx, my, 15, 14, "#5a4a36") + seg(px, hipy + 8, kx, ky, 18, 14, "#5a4a36") + f'<path d="M{ax - 11:.1f},{ay - 22:.1f} l-4,14 l6,-6 l4,12 l5,-10 l5,10 l3,-14Z" fill="#7a5a36" {ND}/>'

    def arm(S, H, r, c, th, bend):
        ex, ey, wx, wy = ik(*S, *H, 84, 84, bend); mx, my = mix(S[0], ex, .8), mix(S[1], ey, .8)
        return seg(ex, ey, wx, wy, 8.5, 6.5, SKIN, ln("M-2,14 V70", SKIN_D, 2.4)) + claw(wx, wy, r, SKIN, c, th, t, .52) + seg(S[0], S[1], ex, ey, 10, 8.5, SKIN) + seg(S[0], S[1], mx, my, 15, 14, tint(TUNIC, -.1))

    o = f'<g opacity="{alpha:.2f}" transform="translate({x:.1f},{y:.1f}) scale({f * s},{s})" {OUT}>' + (shadow(66, 11, 7) if feet else "")
    # ---- quiver + arrows on the back
    qa = lean * .5 + sn(t * 1.6 - .6) * 1.5; qx, qy = R(-34, -120)
    o += (f'<g transform="translate({qx:.1f},{qy:.1f}) rotate({qa - 24:.1f})">' + "".join(ln(f"M{i * 7 - 8},-70 l{i * 3 - 4},-56", "#c9a872", 3.2) + f'<path d="M{i * 7 - 8},-68 l{-4 + i * 3 - 6},-14 l14,4Z" fill="#a83a2a" {ND}/>' for i in range(4)) +
          sh("M-16,-76 Q-20,-10 -12,70 Q0,78 14,68 Q20,0 16,-76Z", "#5a3c24", "bark", (-20, -76, 20, 76), 3, 4.5, sx=4, sy=2, extra=ln("M-12,-50 H14 M-12,0 H15 M-10,44 H13", "#2a1c10", 3)) + '</g>')
    o += leg(0) + leg(1)
    back = arm(shl, HL, rl, cul, -1, 1)
    if mode != "aim": o += back
    # ---- tunic
    g = -swing * 8 if mode == "walk" else wd * 5
    H = []; n = 11
    for i in range(n + 1):
        u = i / n; X = mix(-50, 52, u) + g * (.5 + .5 * sn(i * .9 + t * 2.2)); Y = 26 + 10 * sn(u * _m.pi) + (14 if i % 2 else 0) + 3 * sn(t * 2.6 + i); H.append(R(X, Y))
    A = [R(-18, -150), R(-40, -128), R(-50, -20)]; B = [R(52, -20), R(40, -128), R(18, -150)]
    P = lambda p: f"{p[0]:.0f},{p[1]:.0f}"
    d = f"M{P(A[0])} Q{P(R(-34, -148))} {P(A[1])} Q{P(R(-54, -80))} {P(A[2])} L" + " L".join(P(p) for p in H) + f" L{P(B[0])} Q{P(R(56, -80))} {P(B[1])} Q{P(R(34, -148))} {P(B[2])} Q{P(R(0, -140))} {P(A[0])}Z"
    tr = f'<g transform="translate({hipx:.1f},{hipy:.1f}) rotate({lean:.1f})">'
    beads = "".join(f'<circle cx="{xx}" cy="{-74 + (xx * 3 % 7)}" r="4" fill="{("#c8483a", "#e8d8a0", "#3a7a8a")[j % 3]}" {ND}/>' for j, xx in enumerate(range(-36, 40, 12)))
    o += sh(d, TUNIC, "bark", (-60, -150, 60, 40), 7, 6, sx=12, sy=5, extra=tr + f'<path d="M-56,-40 Q0,-22 56,-42 L56,-30 Q0,-10 -56,-28Z" fill="{BELT}"/>' + '<circle cx="2" cy="-30" r="8" fill="#c9a24a" stroke="#2a1c10" stroke-width="2.5"/>' + beads
            + folds(((-14, -130, -40 + g, 20, 8), (10, -126, 26 + g, 20, 9)), TUNIC) + ln("M-44,24 v22 M-34,28 v24 M-24,30 v22 M-14,32 v22 M-4,32 v24 M6,32 v22 M16,32 v24 M26,30 v22 M36,28 v22 M46,26 v20", "#3a2818", 3) + '</g>')
    # mantle of feathers on the shoulders
    fea = "".join(f'<path d="M{xx},-140 q{6 * q},28 {2 * q},52 q-{10 * q},-18 -{8 * q},-52Z" fill="{("#3a3a40", "#4a4a52", "#2a2a30")[j % 3]}" stroke="{INK}" stroke-width="2.5"/>' for j, (xx, q) in enumerate(((-40, -1), (-28, -1), (-16, -1), (16, 1), (28, 1), (40, 1))))
    o += f'<g transform="translate({hipx:.1f},{hipy:.1f}) rotate({lean:.1f})">{fea}</g>'
    # ---- neck, head
    o += f'<g transform="translate({neck[0]:.1f},{neck[1]:.1f}) rotate({lean * .3:.1f})">' + sh("M-11,8 Q-10,-14 -9,-26 L11,-26 Q10,-12 13,8Z", SKIN, w=4.5, sx=5) + f'<g transform="translate(2,-86) rotate({hr:.1f})">'
    hd = sn(t * 1.6 - .6) * 4 + wd * 5
    o += ear(-1, t, wd * 2) + ear(1, t, -wd * 2 + (3 if mode == "beckon" else 0))
    o += "".join(f'<path d="M{xx},{-100 + i * 2} Q{xx + q * 16 + hd * .4:.0f},{-150 - i * 8} {xx + q * (4 + i * 12) + hd * (1 + i * .3):.0f},{-180 - i * 10} Q{xx + q * 8},{-126} {xx + q * 5},{-100}Z" fill="{HAIR}" stroke="{INK}" stroke-width="2.5"/>' for i, (xx, q) in enumerate(((-12, -1), (-2, 1), (8, 1), (-20, -1), (14, 1))))
    o += f'<path d="M-2,-106 Q{6 + hd * .6:.0f},-170 {20 + hd * 1.3:.0f},-214 Q{28 + hd:.0f},-160 {10 + hd * .4:.0f},-104Z" fill="#b23a2a" stroke="{INK}" stroke-width="3"/>' + ln(f"M2,-108 Q{12 + hd:.0f},-160 {22 + hd * 1.3:.0f},-208", "#e8a070", 2.4)    # feather
    o += face(t, look, bl, grin, mo)
    o += "</g></g>"
    front = arm(shr, HR, rr, cur, 1, -1 if mode in ("aim", "beckon", "peek") else 1)
    if mode == "aim":
        o += front
        o += arrow(N[0] - 8, N[1], 0, 150, t=t) if held_arrow else ""
        o += bow(bx, by, brot, N[0], N[1]) + back
    else:
        if mode != "peek": o += bow(bx, by, brot, *_nk(bx, by, brot), .85)
        o += front
    return o + "</g>"


def _nk(bx, by, rot):
    a = _m.radians(rot); return bx + (-4) * cs(a), by + (-4) * sn(a)


# ------------------------------------------------------------------ New England landscape
def maple(x, y, h, col, leaf, seed=1, sd=0, lit=None):
    """Big hardwood: thick bark trunk, forking limbs, clumps of autumn leaves."""
    r = random.Random(seed); o = ""
    w = h * .045
    o += f'<path d="M{x - w * 1.3:.0f},{y} Q{x - w * .6:.0f},{y - h * .3:.0f} {x - w * .7:.0f},{y - h * .55:.0f} L{x + w * .7:.0f},{y - h * .55:.0f} Q{x + w * .6:.0f},{y - h * .3:.0f} {x + w * 1.3:.0f},{y}Z" fill="{col}"/>'
    blobs = ""
    def br(px, py, a, L, ww, n):
        nonlocal o, blobs
        X, Y = px + cs(a) * L, py + sn(a) * L; nx, ny = -sn(a), cs(a)
        o += f'<path d="M{px + nx * ww:.1f},{py + ny * ww:.1f} L{X + nx * ww * .6:.1f},{Y + ny * ww * .6:.1f} L{X - nx * ww * .6:.1f},{Y - ny * ww * .6:.1f} L{px - nx * ww:.1f},{py - ny * ww:.1f}Z" fill="{col}"/>'
        if n:
            for _ in range(2 + (n > 2)): br(X, Y, a + r.uniform(-.8, .8), L * r.uniform(.62, .8), ww * .62, n - 1)
        else:
            for _ in range(4): blobs += f'<ellipse cx="{X + r.uniform(-60, 60):.0f}" cy="{Y + r.uniform(-40, 40):.0f}" rx="{r.uniform(50, 110):.0f}" ry="{r.uniform(36, 70):.0f}" fill="{r.choice((leaf, tint(leaf, -.3), tint(leaf, .15)))}" opacity=".93"/>'
    for a in (-1.95, -1.57, -1.2): br(x, y - h * .5, a + r.uniform(-.1, .1), h * .26, w * .6, 3)
    o += blobs
    return blurred(o, sd) if sd else o


def birch(x, y, h, col="#cfd2c8", seed=1):
    r = random.Random(seed); w = h * .028
    o = f'<path d="M{x - w:.0f},{y} L{x - w * .7:.0f},{y - h} L{x + w * .7:.0f},{y - h} L{x + w:.0f},{y}Z" fill="{col}"/>'
    for i in range(int(h / 55)): yy = y - r.uniform(20, h - 20); o += f'<path d="M{x - w * .9:.0f},{yy:.0f} h{w * r.uniform(.8, 1.7):.0f} v5 h-{w * r.uniform(.8, 1.7):.0f}Z" fill="#1c1e22"/>'
    return o


def pines(y, col, seed=2, hmin=300, hmax=620, step=110, x0=-40, x1=1400, sd=0):
    r = random.Random(seed); o = ""
    x = x0
    while x < x1:
        h = r.uniform(hmin, hmax); w = h * .2; yy = y; d = f"M{x - 5:.0f},{y} L{x - 3:.0f},{y - h:.0f} L{x + 3:.0f},{y - h:.0f} L{x + 5:.0f},{y}Z "
        for i in range(8):
            q = i / 8; ww = w * (1 - q * .8) * r.uniform(.8, 1.1); yb = y - h * .22 - h * .78 * q
            d += f"M{x - ww:.0f},{yb + 24:.0f} Q{x:.0f},{yb - 40:.0f} {x + ww:.0f},{yb + 24:.0f} Q{x:.0f},{yb + 6:.0f} {x - ww:.0f},{yb + 24:.0f}Z "
        o += f'<path d="{d}" fill="{col}"/>'; x += step * r.uniform(.6, 1.3)
    return blurred(o, sd) if sd else o


def swamp(y, top, bot, sky_col, seed=3, t=0.0):
    """Dark water with reflected sky bands and floating leaves."""
    r = random.Random(seed); o = ground(y, top, bot)
    o += "".join(f'<ellipse cx="{r.randint(0, 1350)}" cy="{y + 20 + i * (2440 - y) / 14:.0f}" rx="{r.randint(200, 620)}" ry="{4 + i * 1.4:.0f}" fill="{sky_col}" opacity="{r.uniform(.15, .45):.2f}"/>' for i in range(14))
    o += "".join(f'<ellipse cx="{r.randint(0, 1350)}" cy="{r.randint(y + 40, 2380)}" rx="{(q := r.randint(10, 26))}" ry="{q * .35:.0f}" fill="{r.choice(("#a8482a", "#c8802a", "#7a3a22"))}" opacity=".7"/>' for _ in range(34))
    return o


def cattails(t, y=2430, h=360, n=16, col="#07090a", seed=4, x0=-40, x1=1390, head="#2a1c14"):
    r = random.Random(seed); o = ""
    for _ in range(n):
        x, q = r.uniform(x0, x1), h * r.uniform(.55, 1.1); b = q * (.04 + r.uniform(-.1, .1)) + (sn(t * 1.3 - x * .006) * .07) * q; e = q * .01 + 2
        o += f'<path d="M{x - e:.0f},{y} Q{x + b * .3:.0f},{y - q * .6:.0f} {x + b:.0f},{y - q:.0f} L{x + b + e * 1.4:.0f},{y - q:.0f} Q{x + b * .3 + e:.0f},{y - q * .6:.0f} {x + e:.0f},{y}Z" fill="{col}"/>'
        o += f'<ellipse cx="{x + b * .97:.0f}" cy="{y - q * .88:.0f}" rx="{q * .022:.0f}" ry="{q * .07:.0f}" fill="{head}"/>'
        for j in range(2):
            bb = q * (.6 + j * .12) * (.3 + r.uniform(-.2, .3)) + sn(t * 1.6 - x * .006 + j) * .08 * q
            o += f'<path d="M{x:.0f},{y} Q{x + bb * .4:.0f},{y - q * .55:.0f} {x + bb:.0f},{y - q * (.8 - j * .12):.0f} Q{x + bb * .4 + 5:.0f},{y - q * .5:.0f} {x + 5:.0f},{y}Z" fill="{col}"/>'
    return o


def stonewall(y, col="#2a2c30", lit="#5a5e66", x0=-40, x1=1400, seed=3, h=70):
    r = random.Random(seed); o = ""; x = x0
    while x < x1:
        w = r.uniform(50, 120); hh = r.uniform(h * .6, h); o += f'<path d="M{x:.0f},{y} Q{x - 6:.0f},{y - hh * .8:.0f} {x + w * .2:.0f},{y - hh:.0f} Q{x + w * .7:.0f},{y - hh * 1.1:.0f} {x + w:.0f},{y - hh * .8:.0f} L{x + w:.0f},{y}Z" fill="{col}" stroke="{INK}" stroke-width="3"/>'
        o += f'<path d="M{x + w * .2:.0f},{y - hh + 3:.0f} Q{x + w * .6:.0f},{y - hh * 1.08:.0f} {x + w * .9:.0f},{y - hh * .8:.0f}" fill="none" stroke="{lit}" stroke-width="4" opacity=".55"/>'
        x += w * .92
    return o


def wisp(x, y, t, s=1.0, col="#9ff0c0", ph=0.0):
    """Floating swamp light with a trail of sparks."""
    p = .85 + .15 * sn(t * 6 + ph); o = glow(x, y, 200 * s * p, col, .30) + glow(x, y, 90 * s * p, col, .55) + glow(x, y, 34 * s, "#ffffff", .9)
    o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{12 * s:.1f}" fill="#f4fff0" {ND}/>'
    for i in range(8):
        u = (t * .8 + i * .125 + ph) % 1; o += f'<circle cx="{x - u * 90 * s + sn(i * 3 + t * 2) * 10:.1f}" cy="{y + u * 60 * s:.1f}" r="{(1 - u) * 6 * s + 1:.1f}" fill="{col}" opacity="{(1 - u) * .7:.2f}" {ND}/>'
    return o


def eyes_in_dark(x, y, t, s=1.0, gap=44, col="#ffc94a"):
    """A pair of glowing eyes that blink."""
    o = ""
    if (t % 4.3) < .12: return o
    for g in (-1, 1): o += glow(x + g * gap / 2 * s, y, 40 * s, col, .5) + f'<ellipse cx="{x + g * gap / 2 * s:.1f}" cy="{y:.1f}" rx="{8 * s:.1f}" ry="{10 * s:.1f}" fill="{col}" {ND}/><ellipse cx="{x + g * gap / 2 * s:.1f}" cy="{y:.1f}" rx="{2.6 * s:.1f}" ry="{8 * s:.1f}" fill="#160a04" {ND}/>'
    return o


def sparks_vanish(x, y, s, k, t):
    """Puff of glowing dust while the Pukwudgie vanishes (k 0..1)."""
    o = ""
    for i in range(34):
        r = random.Random(i); a = r.uniform(0, 6.28); u = cl(k * 1.2 - r.uniform(0, .3)); d = u * r.uniform(80, 240) * s
        o += f'<circle cx="{x + cs(a) * d:.1f}" cy="{y - 200 * s + sn(a) * d * .8 - u * 90 * s:.1f}" r="{r.uniform(3, 9) * s * (1 - u * .6):.1f}" fill="{r.choice(("#9ff0c0", "#ffd870", "#e8ffe0"))}" opacity="{(1 - u) * .9:.2f}" {ND}/>'
    return o
