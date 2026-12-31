"""Second-generation creature rigs: shaded shapes, fur, scales, cloth folds and detailed faces.
Imported at the end of toon.py, so these versions replace the older rigs of the same name (same signature, same poses, feet at (x, y))."""
import math as _m, random
from functools import lru_cache
from toon import tint, uid, OUT, glow

__all__ = ["nun", "tailypo", "okiku", "tarasque", "cadejo", "tentacle", "kraken_head", "squid", "mari", "longneck", "lizardman", "ghoula", "yulecat", "thunderbird", "vetala", "sealskin", "seal", "hidebehind", "domovoi", "blackbeard", "yeti", "fireball", "soucouyant", "horseman", "fairy", "kasha", "scratcher", "piasa", "sombreron", "tokoloshe", "jackalope", "hoopsnake", "wildman", "dokkaebi", "llorona", "bearlake", "leshy", "piltdown", "howler", "churel", "busco", "moonbat", "mamiwata"]

ND = 'stroke="none"'
sn, cs = _m.sin, _m.cos
cl = lambda v: max(0.0, min(1.0, v))
INK = "#0d0f15"


# ------------------------------------------------------------------ building blocks
@lru_cache(None)
def fur(pts, amp=12, step=24, seed=1, droop=.7):
    """Closed smooth outline through pts (tuple of (x, y)) with fur tufts. Returns path data; amp=0: smooth."""
    r = random.Random(seed); n = len(pts); P = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        m = max(1, round(_m.hypot(p2[0] - p1[0], p2[1] - p1[1]) / step))
        for j in range(m):
            u = j / m
            P.append(tuple(.5 * (2 * p1[k] + (p2[k] - p0[k]) * u + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * u * u + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * u ** 3) for k in (0, 1)))
    if not amp: return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in P) + "Z"
    sg = 1 if sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P))) > 0 else -1
    d = f'M{P[0][0]:.0f},{P[0][1]:.0f} '
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]; dx, dy = b[0] - a[0], b[1] - a[1]; L = _m.hypot(dx, dy) or 1
        nx, ny = dy / L * sg, -dx / L * sg; q = amp * r.uniform(.6, 1.35); tx, ty = (a[0] + b[0]) / 2 + nx * q, (a[1] + b[1]) / 2 + ny * q + q * droop
        d += f'Q{a[0] + nx * q * .5:.0f},{a[1] + ny * q * .5:.0f} {tx:.0f},{ty:.0f} Q{(tx + b[0]) / 2:.0f},{(ty + b[1]) / 2 - 2:.0f} {b[0]:.0f},{b[1]:.0f} '
    return d + 'Z'


def _tex(kind, box, seed, col):
    r = random.Random(seed); x0, y0, x1, y1 = box; A = (x1 - x0) * (y1 - y0); lo, hi = tint(col, -.42), tint(col, .24)
    if kind in ("fur", "furx"):                                                # furx: hair combed backwards (animals facing right)
        d = ["", ""]
        for i in range(int(min(90, A / 620))):
            x, y, q = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(14, 28)
            d[i % 2] += f'M{x:.0f},{y:.0f} ' + (f'q{-q * .6:.0f},{q * .05:.0f} {-q:.0f},{q * .42:.0f} ' if kind == "furx" else f'q{q * .12:.0f},{q * .6:.0f} {r.uniform(-.3, .3) * q:.0f},{q:.0f} ')
        return f'<path d="{d[0]}" fill="none" stroke="{hi}" stroke-width="3.5"/><path d="{d[1]}" fill="none" stroke="{lo}" stroke-width="3.5"/>'
    if kind == "scale":
        d = ""; q = 22; j = 0; y = y0
        while y < y1:
            x = x0 + (j % 2) * q / 2
            while x < x1: d += f'M{x:.0f},{y:.0f} q{q / 2},{q * .62:.0f} {q},0 '; x += q
            y += q * .62; j += 1
        return f'<path d="{d}" fill="none" stroke="{lo}" stroke-width="2.6" opacity=".75"/>'
    if kind == "spot":
        return "".join(f'<ellipse cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" rx="{(q := r.uniform(4, 13)):.0f}" ry="{q * .7:.0f}" fill="{(lo, hi)[i % 3 == 0]}" opacity=".5"/>' for i in range(int(min(60, A / 1500))))
    if kind == "bark":
        return f'<path d="{"".join(f"M{(x := r.uniform(x0, x1)):.0f},{(y := r.uniform(y0, y1)):.0f} q{r.uniform(-7, 7):.0f},{(q := r.uniform(24, 60)) / 2:.0f} {r.uniform(-4, 4):.0f},{q:.0f} " for _ in range(int(min(60, A / 700))))}" fill="none" stroke="{lo}" stroke-width="4"/>'
    return ""


@lru_cache(3000)
def sh(d, col, tex="", box=None, seed=1, w=6, dk=.5, lt=.3, sx=13, sy=9, extra="", ol=INK):
    """Shaded shape: outline, form shadow at the lower right, light edge at the upper left, optional texture and extra marks, all kept inside the shape."""
    i = "b%x" % (hash((d, col, tex, seed, sx)) & 0xffffffffffff); big = "M-4000,-4000H4000V4000H-4000Z "
    o = f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{col}" stroke="{ol}" stroke-width="{w}"/><g clip-path="url(#{i})" {ND}>'
    if tex: o += _tex(tex, box, seed, col)
    o += extra
    if dk: o += f'<path transform="translate({-sx},{-sy})" fill-rule="evenodd" d="{big}{d}" fill="{tint(col, -.72)}" opacity="{dk}"/>'
    if lt: o += f'<path transform="translate({sx * .5:.1f},{sy * .5:.1f})" fill-rule="evenodd" d="{big}{d}" fill="{tint(col, .55)}" opacity="{lt}"/>'
    return o + f'</g><path d="{d}" fill="none" stroke="{ol}" stroke-width="{w}"/>'


def ln(d, col=INK, w=4, op=1): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'


@lru_cache(None)
def limbd(L, w0, w1, b=1.08):
    return f'M{-w0},0 Q{-w0},{-w0 * .9:.1f} 0,{-w0 * .9:.1f} Q{w0},{-w0 * .9:.1f} {w0},0 Q{w0 * b:.1f},{L * .5:.1f} {w1},{L} Q0,{L + w1 * .9:.1f} {-w1},{L} Q{-w0 * b:.1f},{L * .5:.1f} {-w0},0Z'


@lru_cache(None)
def flimb(L, w0, w1, amp=9, seed=1):
    return fur(((-w0, 0), (0, -w0 * .8), (w0, 0), (w0 * .95, L * .5), (w1, L), (0, L + w1 * .6), (-w1, L), (-w0 * .95, L * .5)), amp, 21, seed)


def limb(L, w0, w1, col, tex="", amp=0, seed=1, extra=""):
    return sh(flimb(L, w0, w1, amp, seed) if amp else limbd(L, w0, w1), col, tex, (-w0, -w0, w0, L), seed, 5.5, sx=max(6, w0 * .42), sy=4, extra=extra)


def eye(x, y, r, col="#ffd23a", look=(0, 0), bl=1.0, slit=True, ang=0, glw=.22, lid=None, white=False, ry=.8):
    """Creature eye with socket shadow, coloured iris, pupil and heavy lid. ang > 0: angry slant (mirror for the left eye by x sign)."""
    sg = 1 if x >= 0 else -1; lx, ly = look; h = r * ry
    o = f'<g transform="translate({x:.1f},{y:.1f}) rotate({-ang * sg})"><ellipse rx="{r * 1.35:.1f}" ry="{h * 1.4:.1f}" fill="#120a10" opacity=".55" {ND}/>'
    if bl < .5: return o + f'<path d="M{-r},0 Q0,{h * .6:.1f} {r},0" fill="none" stroke-width="{max(3, r * .22):.1f}"/></g>'
    if glw: o += f'<circle r="{r * 1.75:.1f}" fill="{col}" opacity="{glw * .35:.2f}" {ND}/><circle r="{r * 1.35:.1f}" fill="{col}" opacity="{glw * .5:.2f}" {ND}/>'
    o += f'<path d="M{-r},{h * .1:.1f} Q{-r * .5:.1f},{-h * 1.15:.1f} {r * .15:.1f},{-h:.1f} Q{r * .9:.1f},{-h * .8:.1f} {r},{-h * .05:.1f} Q{r * .5:.1f},{h * 1.1:.1f} {-r * .1:.1f},{h:.1f} Q{-r * .8:.1f},{h * .8:.1f} {-r},{h * .1:.1f}Z" fill="{"#f3eee0" if white else tint(col, .45)}" stroke-width="{max(2.5, r * .14):.1f}"/>'
    px, py = lx * r * .34, ly * h * .3
    ir = r * (.52 if white else .74)
    o += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{ir:.1f}" ry="{min(ir, h * .92):.1f}" fill="{col}" {ND}/><ellipse cx="{px:.1f}" cy="{py + ir * .25:.1f}" rx="{ir * .7:.1f}" ry="{ir * .5:.1f}" fill="{tint(col, .35)}" opacity=".7" {ND}/>'
    o += (f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r * .15:.1f}" ry="{h * .8:.1f}" fill="#0a0608" {ND}/>' if slit else f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{ir * .52:.1f}" fill="#0a0608" {ND}/>')
    o += f'<circle cx="{px - r * .28:.1f}" cy="{py - h * .36:.1f}" r="{r * .16:.1f}" fill="#fff" {ND}/>'
    o += f'<path d="M{-r * 1.1:.1f},{h * .1:.1f} Q{-r * .5:.1f},{-h * 1.25:.1f} {r * .15:.1f},{-h * 1.08:.1f} Q{r * .9:.1f},{-h * .9:.1f} {r * 1.12:.1f},{-h * .05:.1f}" fill="none" stroke="{lid or INK}" stroke-width="{max(3.5, r * .24):.1f}"/>'
    return o + '</g>'


def teeth(pts, h, col="#efe6c8", w=2.5):
    """Fangs hanging from (x, y, scale) points; negative h: pointing up."""
    return "".join(f'<path d="M{x - 6 * k:.1f},{y:.1f} Q{x - 3 * k:.1f},{y + h * k * .5:.1f} {x:.1f},{y + h * k:.1f} Q{x + 4 * k:.1f},{y + h * k * .5:.1f} {x + 6 * k:.1f},{y:.1f}Z" fill="{col}" stroke-width="{w}"/>' for x, y, k in pts)


def hand(skin, th=1, claw=None, s=1.0, spread=0):
    """Open hand hanging down from the wrist at (0, 0), ~50 long. claw: nail colour. th: thumb side."""
    sd = tint(skin, -.55); o = f'<g transform="scale({s * th},{s})">'
    o += f'<path d="M-9,4 Q-26,12 -25,27 Q-22,33 -15,25Z" fill="{skin}" stroke-width="4"/>'
    for i, (x, L) in enumerate(((-9, 25), (-3, 30), (4, 28), (10, 22))):
        a = (i - 1.5) * (-3 - spread)
        o += f'<g transform="translate({x},24) rotate({a:.1f})"><path d="M-4.5,-6 L-4,{L * .6:.0f} Q-3,{L} 0,{L} Q3,{L} 4,{L * .6:.0f} L4.5,-6Z" fill="{skin}" stroke-width="3.5"/>' + (f'<path d="M-4,{L - 7} Q-3,{L + 5} 1,{L + 15} Q5,{L + 5} 4,{L - 7} Q0,{L - 11} -4,{L - 7}Z" fill="{claw}" stroke-width="2.5"/>' if claw else "") + ln(f"M-2,{L * .45:.0f} h4", sd, 2) + '</g>'
    return o + f'<path d="M-11,-4 Q-15,14 -13,27 Q0,34 14,26 Q15,12 11,-4 Q0,-9 -11,-4Z" fill="{skin}" stroke-width="4"/><path d="M-10,26 Q0,31 11,25" fill="none" stroke="{skin}" stroke-width="7"/>' + ln("M-5,12 v10 M3,12 v10", sd, 2.2) + '</g>'


def paw(col, w=26, claw="#e8dfc6", s=1.0):
    """Animal paw at the ankle (0, 0), toes to the right (+x)."""
    d = f"M{-w * .6:.0f},-12 Q{-w * .9:.0f},10 {-w * .5:.0f},17 L{w * 1.05:.0f},17 Q{w * 1.5:.0f},14 {w * 1.25:.0f},1 Q{w:.0f},-10 {w * .5:.0f},-14Z"
    o = f'<g transform="scale({s})">'
    if claw: o += "".join(f'<path d="M{x:.0f},8 q11,1 14,11 q-11,1 -18,-3Z" fill="{claw}" stroke-width="2.5"/>' for x in (w * .3, w * .75, w * 1.15))
    return o + sh(d, col, w=5, sx=5, sy=6) + ln(f"M{w * .35:.0f},2 q5,6 2,14 M{w * .82:.0f},1 q5,6 2,14", tint(col, -.7), 3) + '</g>'


def fleg(px, py, a, k, col, L1=86, L2=80, w=26, seed=1, claw="#e8dfc6", tex="furx", amp=8, foot=None):
    """Two-part furry leg from the hip (px, py)."""
    return (f'<g transform="translate({px:.1f},{py:.1f}) rotate({a:.1f})"><g transform="translate(0,{L1 - 4}) rotate({-k:.1f})"><g transform="translate(0,{L2:.0f}) rotate({(k - a) * .6:.1f})">{foot or paw(col, w * .9, claw)}</g>{limb(round(L2), round(w * .62), round(w * .5), col, tex, amp * .6, seed + 1)}</g>'
            f'{limb(round(L1), w, round(w * .66), col, tex, amp, seed)}</g>')


def shadow(rx, ry=16, y=6): return f'<ellipse cx="0" cy="{y}" rx="{rx}" ry="{ry}" fill="#000" opacity=".34" {ND}/>'


def folds(pairs, col, w=5, op=.7):
    """Cloth folds: tapered dark wedges with a light edge. pairs: (x0, y0, x1, y1, width)."""
    o = ""
    for x0, y0, x1, y1, q in pairs:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        o += f'<path d="M{x0:.0f},{y0:.0f} Q{mx - q:.0f},{my:.0f} {x1 - q:.0f},{y1:.0f} L{x1 + q:.0f},{y1:.0f} Q{mx + q * .3:.0f},{my:.0f} {x0:.0f},{y0:.0f}Z" fill="{tint(col, -.6)}" opacity="{op}" {ND}/><path d="M{x0 - 4:.0f},{y0 + 8:.0f} Q{mx - q - 5:.0f},{my:.0f} {x1 - q - 6:.0f},{y1:.0f}" fill="none" stroke="{tint(col, .35)}" stroke-width="{w}" opacity=".5"/>'
    return o


FACE = "M-43,-20 Q-46,-58 0,-60 Q46,-58 43,-20 Q44,8 32,30 Q16,56 0,58 Q-16,56 -32,30 Q-44,8 -43,-20Z"


def gface(skin, t, look=(0, 0), bl=1.0, eyes="sunk", eyec="#bfe8ff", mouth="line", mo=0.0, brow="#2a1c1a", lips=None, hollow=True, mean=0, blush=False):
    """Human-like face, x +-44, y -60..58. eyes: sunk (ghost) | live | shut. mouth: line | sad | smile | open | fangs (mo 0-1)."""
    sd = tint(skin, -.35); dk = tint(skin, -.68)
    ex = ""
    if hollow: ex = f'<path d="M-46,2 Q-24,10 -22,36 Q-34,34 -46,14Z M46,2 Q24,10 22,36 Q34,34 46,14Z" fill="{dk}" opacity=".5"/><path d="M-34,-44 Q0,-54 34,-44" fill="none" stroke="{sd}" stroke-width="4"/>'
    if blush: ex += f'<ellipse cx="-26" cy="14" rx="12" ry="8" fill="#d0504a" opacity=".35"/><ellipse cx="26" cy="14" rx="12" ry="8" fill="#d0504a" opacity=".35"/>'
    o = sh(FACE, skin, w=5.5, sx=11, sy=6, dk=.38, extra=ex)
    for x in (-18, 18):
        if eyes == "shut": o += ln(f"M{x - 12},-8 Q{x},0 {x + 12},-8 M{x - 9},-3 l-3,4 M{x},-1 v5 M{x + 9},-3 l3,4", INK, 3.5); continue
        if eyes == "sunk":
            o += f'<ellipse cx="{x}" cy="-9" rx="16" ry="{15 if bl > .5 else 5}" fill="{dk}" opacity=".75" {ND}/><ellipse cx="{x}" cy="-9" rx="12" ry="{11 * bl:.1f}" fill="#0e0f18" stroke-width="2.5"/>'
            if bl > .5: o += f'<circle cx="{x + look[0] * 4:.1f}" cy="{-9 + look[1] * 3:.1f}" r="8" fill="{eyec}" opacity=".3" {ND}/><circle cx="{x + look[0] * 4:.1f}" cy="{-9 + look[1] * 3:.1f}" r="4.4" fill="{eyec}" {ND}/>'
            o += ln(f"M{x - 10},8 q10,6 20,0", dk, 2.6)
        else: o += eye(x, -9, 12, eyec, look, bl, False, mean, 0 if eyes == "live" else .3, white=eyes == "live", ry=.75)
        g = 1 if x > 0 else -1
        o += ln(f"M{x + 14 * g},{-26 - mean * .25} Q{x},{-33 - mean * .1} {x - 11 * g},{-25 + mean * .45}", brow, 5)
    o += ln("M-3,-6 Q-9,12 -6,15 Q0,20 7,15 M-7,14 q-3,-1 -2,-4", dk, 3.2)
    if mouth == "open" or mouth == "fangs":
        h = 6 + 20 * mo; w = 11 + 5 * mo
        o += f'<path d="M{-w:.0f},28 Q0,{20 - mo * 3:.0f} {w:.0f},28 Q{w * .9:.0f},{30 + h:.0f} 0,{32 + h:.0f} Q{-w * .9:.0f},{30 + h:.0f} {-w:.0f},28Z" fill="#1c080c" stroke="{lips or INK}" stroke-width="4.5"/>'
        if mouth == "fangs": o += teeth(((-w * .55, 26, 1), (-2, 25, .7), (w * .55, 26, 1)), 13) + teeth(((-5, 30 + h, .7), (5, 30 + h, .7)), -9)
        elif mo > .4: o += f'<path d="M{-w * .6:.0f},25 h{w * 1.2:.0f} v5 h{-w * 1.2:.0f}Z" fill="#e6e0cc" {ND}/>'
    elif lips: o += f'<path d="{"M-19,26 Q-6,30 0,32 Q6,30 19,26 Q10,46 0,46 Q-10,46 -19,26Z" if mouth == "smile" else "M-13,33 Q-6,27 0,30 Q6,27 13,33 Q0,41 -13,33Z"}" fill="{lips}" stroke-width="2.5"/>' + ln("M-21,25 Q0,43 21,25" if mouth == "smile" else "M-13,34 Q0,33 13,34", dk, 3)
    else: o += ln({"line": "M-12,34 Q0,31 12,34", "sad": "M-12,38 Q0,28 12,38", "smile": "M-14,31 Q0,42 14,31"}[mouth], INK, 4) + ln("M-6,43 q6,3 12,0", sd, 3)
    return o


def hem(w, yb, t, n=5, amp=18, notch=30, ph=0.0, sp=2.0):
    """Tattered waving hem from (-w, yb) to (w, yb), as path data starting after the first point."""
    o = ""
    for i in range(n * 2 + 1):
        u = i / (n * 2); q = sn(t * sp + ph + i * .8) * amp
        o += f' L{-w + 2 * w * u + q:.0f},{yb + (notch * .45 if i % 2 == 0 else -notch * .55) + (i * 7 % 5) * 3:.0f}'
    return o


# ------------------------------------------------------------------ ghost nun
def nun(x, y, s=1.0, t=0.0, mode="glide", look=(0, 0), alpha=0.85, habit="#2a2a36", wimple="#e6e8ee", face="#d6e2ea", eyes="#bfe8ff"):
    """Ghost nun, hem hovering at (x, y), ~500 tall, front view. mode: glide | bow | look | reach."""
    hov = -24 - sn(t * 1.3) * 12; bl = 0.12 if (t % 4.2) < .13 else 1.0; sway = sn(t * 1.1) * 4
    hy, hr, shut = -404, sn(t * .7) * 3, False; clasp = mode in ("glide", "bow"); ra, rb = -10 - sn(t * 1.2) * 4, 6; la, lb = 10 + sn(t * 1.3) * 4, -6
    if mode == "bow": hy, hr, shut = -384 + sn(t * 1.2) * 3, sn(t * .5) * 2, True
    elif mode == "look": hr = sn(t * .9) * 10 + look[0] * 6
    elif mode == "reach": ra, rb = -96 + sn(t * 2.4) * 6, 6; hr = 6
    elif mode == "glide": hy = -396; hr = sn(t * .7) * 4
    veil = "#15151f"

    def arm(a, e, th):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,112) rotate({e:.1f})"><g transform="translate(0,96)">{hand(face, th, None, 1.0, 3)}</g>'
                + sh("M-24,-6 Q-34,44 -44,100 Q-20,116 0,110 Q24,116 42,98 Q32,44 22,-6 Q0,-20 -24,-6Z", habit, sx=12, extra=folds(((-4, 0, -14, 110, 6), (12, 10, 20, 110, 5)), habit)) + '</g>'
                + sh("M-24,0 Q-22,-22 0,-22 Q22,-22 24,0 Q36,60 26,118 Q0,130 -26,118 Q-36,60 -24,0Z", habit, sx=10) + '</g>')
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><g opacity="{alpha:.2f}" transform="translate(0,{hov:.1f}) rotate({sway:.1f} 0 -300)">'
    w = sn(t * 1.7) * 12
    o += sh(f"M-58,{hy - 40:.0f} Q-116,{hy + 90:.0f} {-128 + w:.0f},-150 L{-96 + w:.0f},-176 L{-70 + w:.0f},-140 L70,-140 L{100 + w:.0f},-172 L{128 + w:.0f},-146 Q116,{hy + 90:.0f} 58,{hy - 40:.0f}Z", veil, sx=16)
    d = "M-60,-336 Q-122,-170 -150,0" + hem(150, 0, t, 6, 12, 40) + " Q122,-170 60,-336 Q0,-356 -60,-336Z"
    o += sh(d, habit, sx=22, sy=6, extra=folds(((-20, -300, -96, 20, 12), (4, -240, -34, 20, 11), (26, -290, 34, 20, 13), (44, -270, 98, 20, 11)), habit) + ln("M-140,-26 Q0,6 140,-26", tint(habit, -.6), 6, .6))
    if not clasp: o += f'<g transform="translate(-50,-312)">{arm(la, lb, -1)}</g>'
    o += sh("M-62,-250 Q-72,-326 -42,-352 Q0,-366 42,-352 Q72,-326 62,-250 Q0,-232 -62,-250Z", habit, sx=14, extra=ln("M-30,-300 Q-20,-270 -30,-246 M34,-296 Q24,-270 32,-246", tint(habit, -.6), 4))
    # rope belt, scapular collar, rosary
    o += ln("M-60,-246 Q0,-226 60,-246", INK, 15) + ln("M-60,-246 Q0,-226 60,-246", "#a89a7a", 8) + ln("M-52,-246 l6,8 M-34,-240 l6,8 M-16,-236 l6,8 M4,-236 l6,7 M24,-239 l6,7 M44,-243 l5,7", "#5c5038", 3)
    o += sh("M-52,-352 Q-66,-306 -34,-288 Q0,-272 34,-288 Q66,-306 52,-352 Q0,-376 -52,-352Z", wimple, sx=9, extra=ln("M-30,-340 Q-34,-310 -20,-292 M0,-330 V-284 M30,-340 Q34,-310 20,-292", "#8a92a4", 3.5))
    q = sn(t * 1.9) * 6
    o += "".join(f'<circle cx="{-34 + i * 6.8 + q * (i / 10) * (1 - i / 10) * 2:.1f}" cy="{-296 + _m.sin(i / 10 * _m.pi) * 62:.1f}" r="4.4" fill="#5a3a26" stroke-width="2"/>' for i in range(11))
    o += f'<g transform="translate({q * .5:.1f},-232) rotate({q:.1f})">' + ln("M0,0 V46 M-15,15 H15", INK, 14) + ln("M0,0 V46 M-15,15 H15", "#b89a54", 7) + '</g>'
    o += f'<g transform="translate(0,{hy}) rotate({hr:.1f})">'
    o += sh("M-64,-20 Q-70,-100 0,-106 Q70,-100 64,-20 Q74,30 62,64 Q0,40 -62,64 Q-74,30 -64,-20Z", veil, sx=14, extra=ln("M-46,-84 Q-60,-20 -56,50 M48,-80 Q60,-20 56,48", tint(veil, .3), 4, .7))
    o += sh("M-54,-8 Q-56,-76 0,-80 Q56,-76 54,-8 Q56,44 34,66 Q0,82 -34,66 Q-56,44 -54,-8Z", wimple, w=5, sx=8, extra=ln("M-46,30 Q-40,56 -24,68 M46,30 Q40,56 24,68", "#8a92a4", 3.5))
    o += f'<g transform="translate(0,2) scale(.86)">{gface(face, t, look, bl, "shut" if shut else "sunk", eyes, "sad", brow=tint(face, -.6))}</g>'
    o += '</g>'
    if clasp:                                                                 # sleeves meet in front, praying hands
        lift = 26 if mode == "bow" else 0; b = sn(t * 1.6) * 3
        o += f'<g transform="translate(0,{-lift + b:.1f})">'
        o += f'<g transform="translate(0,-262)"><path d="M-16,40 Q-20,0 -4,-38 Q2,-44 4,-34 L2,40Z M16,40 Q20,0 6,-38 Q0,-44 -2,-34 L-2,40Z" fill="{face}" stroke-width="4"/>' + ln("M-9,-4 L-5,-26 M10,-4 L7,-26 M0,-30 V34", tint(face, -.55), 2.6) + '</g>'
        for g in (-1, 1): o += f'<g transform="scale({g},1)">' + sh("M44,-334 Q78,-326 82,-280 Q80,-228 44,-206 Q24,-196 10,-204 Q4,-222 12,-240 Q40,-262 40,-296Z", habit, sx=9, extra=folds(((58, -300, 34, -206, 6),), habit)) + '</g>'
        o += '</g>'
    else: o += f'<g transform="translate(50,-312)">{arm(ra, rb, 1)}</g>'
    return o + '</g></g>'


# ------------------------------------------------------------------ Tailypo (also the base for other prowling beasts)
@lru_cache(None)
def _tl_static(furc, fur2):
    head = fur(((-72, 6), (-70, -36), (-36, -62), (0, -66), (36, -62), (70, -36), (72, 6), (52, 40), (26, 58), (0, 62), (-26, 58), (-52, 40)), 11, 20, 3)
    muz = fur(((-34, 24), (-20, 10), (0, 6), (20, 10), (34, 24), (28, 42), (0, 48), (-28, 42)), 5, 14, 5)
    return sh(head, furc, "fur", (-74, -66, 74, 60), 4, extra=f'<path d="M-24,-66 Q-14,-40 -20,-26 M0,-68 V-34 M24,-66 Q14,-40 20,-26" fill="none" stroke="{fur2}" stroke-width="9"/><path d="M-60,-24 Q-30,-46 -8,-20 Q0,-10 8,-20 Q30,-46 60,-24 Q58,14 30,16 L0,0 L-30,16 Q-58,14 -60,-24Z" fill="{tint(furc, -.5)}" opacity=".8"/>'), sh(muz, fur2, "fur", (-34, 6, 34, 46), 6, 5)


def _tailyhead(t, look, mouth, blink, furc, fur2, eyec, rot=0.0):
    tw = sn(t * 3.1) * 5; face, muz = _tl_static(furc, fur2); o = f'<g transform="rotate({rot:.1f})">'
    for g in (-1, 1):
        o += f'<g transform="translate({40 * g},-34) scale({g},1) rotate({tw * (1 if g > 0 else .6):.1f})">' + sh(fur(((-22, 6), (4, -40), (62, -112), (58, -40), (34, 16)), 7, 20, 7), furc, "fur", (-20, -100, 60, 10), 8) + f'<path d="M0,-4 Q18,-48 54,-92 Q50,-38 26,2Z" fill="#7c4a4e" stroke-width="3"/><path d="M8,-6 Q22,-40 44,-68 M16,-2 Q28,-26 44,-44" fill="none" stroke="#b07c78" stroke-width="3"/></g>'
    op = 6 + 34 * mouth
    o += f'<path d="M-30,34 Q-34,{44 + op:.0f} 0,{52 + op:.0f} Q34,{44 + op:.0f} 30,34Z" fill="{fur2}" stroke-width="5"/><path d="M-24,34 Q-26,{38 + op:.0f} 0,{44 + op:.0f} Q26,{38 + op:.0f} 24,34Z" fill="#24080c" stroke-width="4"/>'
    if mouth > .15: o += f'<path d="M-12,{40 + op:.0f} Q0,{20 + op * .8:.0f} 12,{40 + op:.0f}Z" fill="#b84a50" {ND}/>' + teeth(((-15, 40 + op, .8), (-6, 43 + op, .6), (6, 43 + op, .6), (15, 40 + op, .8)), -11)
    o += face + muz
    for ex in (-31, 31): o += eye(ex, -12, 24, eyec, look, blink, False, 14, .3, ry=.95)
    o += '<path d="M-13,14 Q0,8 13,14 Q10,26 0,28 Q-10,26 -13,14Z" fill="#1a0f14" stroke-width="3"/><path d="M-6,15 q5,-2 8,0" fill="none" stroke="#7a6a74" stroke-width="3"/>' + ln("M0,28 V36 M0,36 Q-12,46 -26,36 M0,36 Q12,46 26,36", INK, 4)
    o += teeth(((-18, 38, 1.1), (18, 38, 1.1), (-7, 40, .7), (7, 40, .7)), 15)
    return o + ln("M-28,28 Q-60,14 -92,20 M-30,34 Q-60,30 -94,40 M-28,40 Q-56,46 -82,60 M28,28 Q60,14 92,20 M30,34 Q60,30 94,40 M28,40 Q56,46 82,60", "#d8d0bc", 2.6) + '</g>'


def tailypo(x, y, s=1.0, t=0.0, mode="prowl", flip=False, look=(1, 0), tail=1.0, mouth=0.0, fur_="#3e3a40", fur2="#6a606c", eyec="#ffd84a", **kw):
    """Tailypo: lean dark varmint, pointed ears, huge yellow eyes, long ringed tail. Feet at (x, y), faces RIGHT.
    mode: prowl | run | crouch | scratch | rear | stand. tail 1 = full, 0 = cut stump. mouth 0..1."""
    furc = kw.get("fur", fur_); f = -1 if flip else 1; bl = 0.12 if (t % 3.9) < .12 else 1.0; L = 0.12 + 0.88 * tail; back = tint(furc, -.3)

    def tail_path(bx, by, ang, wig):
        if tail < 0.05:
            return f'<g transform="translate({bx},{by}) rotate({ang:.1f})">' + sh(fur(((4, -18), (-30, -15), (-40, 0), (-30, 15), (4, 18)), 6, 14, 2), furc, sx=4) + '<ellipse cx="-39" cy="0" rx="8" ry="13" fill="#a83a3a" stroke-width="4"/><ellipse cx="-40" cy="0" rx="3.5" ry="6" fill="#eadfc6" stroke-width="2"/></g>'
        P = [(-(i / 14) * 390 * L, -(i / 14) ** 2 * 270 * L + sn(t * 2.6 - i / 14 * 3) * wig * i / 14) for i in range(15)]; U = []; D = []
        for i, (px, py) in enumerate(P):
            a, b = P[max(0, i - 1)], P[min(14, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; q = _m.hypot(dx, dy) or 1; r = 17 + 13 * sn(i / 14 * 2.7) if i < 14 else 3
            j = 5 if i % 2 else 0; U.append((px - dy / q * (r + j), py + dx / q * (r + j))); D.append((px + dy / q * (r + j), py - dx / q * (r + j)))
        d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in U + D[::-1]) + "Z"
        rings = "".join(f'<path d="M{U[i][0]:.0f},{U[i][1]:.0f} L{D[i][0]:.0f},{D[i][1]:.0f}" stroke="{fur2}" stroke-width="{15 * L:.0f}" stroke-linecap="butt"/>' for i in range(2, 14, 2))
        return f'<g transform="translate({bx},{by}) rotate({ang:.1f})"><path d="{d}" fill="{furc}" stroke-linejoin="round" stroke-width="12"/><path d="{d}" fill="{furc}" {ND}/>{rings}' + ln("M" + " L".join(f"{a:.0f},{b - 9:.0f}" for a, b in P[1:13]), tint(furc, .3), 5, .6) + '</g>'

    def handarm(a, e, c, th): return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,96) rotate({-e:.1f})"><g transform="translate(0,84)">{hand(tint(c, -.25), th, "#ece4cc", 1.15, 6)}</g>{limb(88, 17, 12, c, "fur", 7, 12)}</g>{limb(100, 22, 15, c, "fur", 9, 11)}</g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode in ("scratch", "rear", "stand"):
        bob = sn(t * 1.8) * 4
        if mode == "scratch":
            u = (t * 3.2) % 1.0; a_r, e_r = -120 + 40 * u, -30 + 30 * u; a_l, e_l = -100 + 30 * ((u + .5) % 1.0), -30; lean = 12; hr = 10 + sn(t * 6) * 3
        elif mode == "rear": a_r, e_r = -140 + sn(t * 2.4) * 10, -30 + sn(t * 3.1) * 12; a_l, e_l = 140 - sn(t * 2.4) * 10, 30 - sn(t * 3.1) * 12; lean = -4 + sn(t * 2) * 3; hr = sn(t * 1.4) * 6
        else: a_r, e_r, a_l, e_l = -20 + sn(t * 1.5) * 4, -30, 20, 30; lean = 2; hr = sn(t * .9) * 8 + look[0] * 5
        o += shadow(130) + f'<g transform="translate(0,{bob:.1f})">' + tail_path(-30, -170, 20, 30)
        o += fleg(-40, -190, 10, -24, back, 98, 84, 32, 21, tex="fur", amp=10) + fleg(40, -190, -10, 20, furc, 98, 84, 32, 23, tex="fur", amp=10)
        o += f'<g transform="translate(0,-180) rotate({lean:.1f})"><g transform="translate(-50,-230)">{handarm(a_l, e_l, back, -1)}</g>'
        o += sh(fur(((-58, 14), (-72, -60), (-66, -150), (-62, -224), (0, -262), (62, -224), (66, -150), (72, -60), (58, 14), (0, 30)), 13, 26, 9), furc, "fur", (-80, -250, 80, 20), 10, sx=20, extra=f'<path d="{fur(((-32, 0), (-40, -90), (-34, -190), (0, -216), (34, -190), (40, -90), (32, 0), (0, 14)), 9, 22, 4)}" fill="{fur2}"/>' + ln("M-26,-150 Q0,-138 26,-150 M-29,-122 Q0,-108 29,-122 M-30,-94 Q0,-80 30,-94", tint(fur2, -.5), 5))
        o += f'<g transform="translate(0,-292)">{_tailyhead(t, look, mouth, bl, furc, fur2, eyec, hr)}</g><g transform="translate(50,-230)">{handarm(a_r, e_r, furc, 1)}</g>'
        return o + '</g></g></g>'
    ph = t * (5.0 if mode == "prowl" else 11.0 if mode == "run" else 0); low = 60 if mode == "crouch" else 20 if mode == "prowl" else 0
    amp = 26 if mode == "prowl" else 50 if mode == "run" else 0; kn = 34 if mode == "prowl" else 60 if mode == "run" else 0
    bob = -abs(sn(ph)) * (6 if mode == "prowl" else 20) if amp else sn(t * 1.6) * 3; hy = -170 + low; L1, L2 = 82 - low * .5, 70 - low * .4
    o += shadow(230) + f'<g transform="translate(0,{bob:.1f})">' + tail_path(-160, hy - 30, -8 if mode != "run" else -20, 40 if mode == "crouch" else 26)
    o += fleg(-110, hy, sn(ph + .6) * amp, max(0, sn(ph + 2)) * kn, back, L1, L2, 30, 31) + fleg(120, hy, -sn(ph + .6) * amp, max(0, sn(ph + 3.5)) * kn, back, L1, L2, 27, 33)
    st = "".join(f"M{a},{b} Q{a + 14},{b + 26} {a + 4},{b + 56} " for a, b in ((-130, -98), (-86, -104), (-40, -106), (8, -110), (56, -114), (104, -112)))
    o += f'<g transform="translate(0,{hy})">' + sh(fur(((-184, -24), (-168, -78), (-100, -100), (-20, -96), (60, -110), (150, -108), (206, -70), (206, -10), (150, 30), (60, 26), (-30, 14), (-110, 32), (-170, 16)), 12, 26, 12), furc, "furx", (-190, -110, 210, 30), 13, sx=8, sy=24, extra=ln(st, fur2, 11)) + '</g>'
    o += fleg(-90, hy, -sn(ph) * amp, max(0, sn(ph + 1.4)) * kn, furc, L1, L2, 34, 35) + fleg(150, hy, sn(ph) * amp, max(0, sn(ph + 2.8)) * kn, furc, L1, L2, 29, 37)
    o += f'<g transform="translate(0,{hy})">' + sh(fur(((130, -70), (180, -118), (240, -116), (262, -60), (240, -10), (180, 16), (140, 0)), 13, 22, 14), furc, "furx", (130, -110, 260, 10), 15, sx=6, sy=16) + '</g>'
    return o + f'<g transform="translate(262,{hy - 84 + sn(t * 1.3) * 3:.1f})">{_tailyhead(t, look, mouth, bl, furc, fur2, eyec, 6 + sn(t * 1.2) * 3)}</g></g></g>'


# ------------------------------------------------------------------ Okiku
def okiku(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(0.0, 0.0), alpha=0.9, ghost=True, plate=True, scream=0.0, kimono=None, obi=None):
    """Okiku, plate-counting ghost. Hem at (x, y), ~560 tall standing, ~360 kneeling. mode: kneel | float | count | scream | rise. ghost=False: living colours."""
    from toon import _plate
    K = kimono or ("#c3d3e0" if ghost else "#34466e"); OB = obi or ("#7d94ae" if ghost else "#b8443a"); SK = "#dfeaf0" if ghost else "#ecd0b0"; HR = "#0b0c13"; hh = "#3a4058"
    bl = 0.12 if (t % 4.1) < .13 else 1.0; kneel = mode == "kneel"; hov = (-30 - sn(t * 1.3) * 14) if ghost and not kneel else 0; sway = sn(t) * 3 if ghost else 0; bt = -230 if kneel else -400
    hr, hyo, lean = sn(t * .8) * 4 + look[0] * 5, 0, 0; a1, e1, a2, e2 = 20, -50, -20, 50; hide = 0.0; sc = max(scream, .2)
    if kneel: k = sn(((t * .9) % 1.0) * _m.pi); a2, e2 = -30 - 50 * k, 60 - 40 * k; a1, e1 = 30, -70; hr = -8 + 6 * k; lean = 4
    elif mode in ("float", "rise"):
        a1, e1 = 8 + sn(t * 1.2) * 4, -8; a2, e2 = -8 - sn(t * 1.2 + 1) * 4, 8; hyo = 18; hr = 14 + sn(t * .6) * 3; hide = .65
        if mode == "rise": hyo, hr, hide = 6, 4 + sn(t * .6) * 3, .2
    elif mode == "count": a2, e2 = -70 + sn(t * 1.9) * 8, 70; a1, e1 = 50, -80; hr = sn(t * 3.6) * 6
    elif mode == "scream": a1, e1 = 120 + sn(t * 18) * 4, 20; a2, e2 = -120 - sn(t * 19) * 4, -20; hr = sn(t * 22) * 3 * sc; lean = sn(t * 30) * 2 * sc; hyo = -6

    def flower(px, py, r=12, rot=0): return f'<g transform="translate({px},{py}) rotate({rot})" {ND} opacity=".75">' + "".join(f'<circle cx="{cs(i * 1.257) * r * .6:.1f}" cy="{sn(i * 1.257) * r * .6:.1f}" r="{r * .5}" fill="{tint(OB, .3)}"/>' for i in range(5)) + f'<circle r="{r * .28}" fill="{tint(OB, -.4)}"/></g>'

    def arm(a, e, item, th):
        w = sn(t * 1.8 + a) * 5 if ghost else 0
        g = (f'<g transform="rotate({a:.1f})"><g transform="translate(0,118) rotate({e:.1f})"><g transform="translate(0,88)">{hand(SK, th, None, 1.1, 2 if item else 5)}</g>'
             + sh(f"M-28,-8 Q-40,46 -58,{132 + w:.0f} Q-30,{146 + w:.0f} -8,112 Q14,104 34,92 Q32,40 26,-8 Q0,-22 -28,-8Z", K, sx=12, extra=folds(((-6, 0, -36, 130, 7), (8, 6, 14, 100, 5)), K) + flower(-28, 92) + ln(f"M-60,{122 + w:.0f} Q-30,{136 + w:.0f} -8,102 Q14,94 40,82", OB, 9)))
        if item: g += _plate(0, 134, .8, -(a + e + lean))
        return g + '</g>' + sh("M-28,0 Q-26,-24 0,-24 Q26,-24 28,0 Q40,60 30,122 Q0,136 -30,122 Q-42,60 -28,0Z", K, sx=11) + '</g>'
    f = -1 if flip else 1; sw = sn(t * 1.6) * 10 if ghost else 0; hb = bt - 130
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>' + ("" if ghost else shadow(170)) + f'<g opacity="{alpha:.2f}" transform="translate(0,{hov:.1f}) rotate({sway:.1f} 0 -300)">'
    if ghost:
        o += sh(f"M-56,{hb} Q{-106 + sw:.0f},{hb + 150} {-96 + sw:.0f},{bt + 150} L{-84 + sw:.0f},{bt + 120} L{-70 + sw:.0f},{bt + 176} L{-54 + sw:.0f},{bt + 130} L{54 + sw:.0f},{bt + 130} L{66 + sw:.0f},{bt + 172} L{82 + sw:.0f},{bt + 122} L{94 + sw:.0f},{bt + 146} Q{106 + sw:.0f},{hb + 150} 56,{hb}Z", HR, sx=0, sy=0, dk=0, lt=0, extra=ln(f"M-64,{hb + 60} Q{-88 + sw:.0f},{hb + 180} {-80 + sw:.0f},{bt + 110} M66,{hb + 60} Q{88 + sw:.0f},{hb + 180} {78 + sw:.0f},{bt + 110}", hh, 5))
    if kneel:
        o += sh("M-150,-4 Q-174,-90 -76,-226 L76,-226 Q174,-90 150,-4 Q80,20 0,14 Q-80,20 -150,-4Z", K, sx=20, sy=14, extra=folds(((-30, -220, -100, 10, 12), (20, -200, 10, 14, 10), (50, -210, 112, 6, 11)), K) + flower(-96, -50, 18, 10) + flower(70, -40, 20, 40) + flower(-20, -90, 14) + flower(110, -110, 13) + ln("M-150,-16 Q0,10 150,-16", OB, 10))
    else:
        d = f"M-68,{bt + 10} Q-104,-190 -118,0" + (hem(120, 0, t, 5, 14, 40, 0, 2.1) if ghost else " Q0,14 118,0") + f" Q104,-190 68,{bt + 10}Z"
        o += sh(d, K, sx=20, extra=folds(((-26, bt + 30, -70, 20, 11), (10, bt + 60, 26, 20, 13), (44, bt + 40, 84, 20, 10)), K) + flower(-70, -70, 20) + flower(50, -110, 18, 30) + flower(-20, -160, 14) + flower(80, -40, 16) + flower(-46, -240, 12) + (f'<path d="M-130,-30 H130 V60 H-130Z" fill="{tint(K, -.45)}" opacity=".45"/>' if ghost else ln("M-120,-14 Q0,2 120,-14", OB, 12)))
    o += f'<g transform="translate(0,{bt}) rotate({lean:.1f})"><g transform="translate(-58,-150)">{arm(a1, e1, False, -1)}</g>'
    o += sh("M-14,-204 V-150 H14 V-204Z", tint(SK, -.2), w=5, sx=8)
    o += sh("M-64,22 Q-76,-80 -62,-150 Q-40,-176 0,-178 Q40,-176 62,-150 Q76,-80 64,22Z", K, sx=15, extra=f'<path d="M-24,-180 L0,-112 L24,-180Z" fill="{SK}"/>' + folds(((-40, -140, -50, -50, 6), (44, -140, 40, -50, 6)), K))
    o += ln("M-32,-176 L6,-92 L16,-64 M32,-176 L-6,-92", INK, 19) + ln("M32,-176 L-6,-92", "#e8e2d6", 11) + ln("M-32,-176 L6,-92 L16,-64", "#f4eee2", 11)
    o += sh("M-70,-66 Q0,-54 70,-66 L68,6 Q0,18 -68,6Z", OB, w=5, sx=12, extra=ln("M-70,-44 Q0,-32 70,-44 M-70,-16 Q0,-4 70,-16", tint(OB, -.45), 4) + flower(-38, -26, 13) + flower(38, -24, 13)) + ln("M-68,-30 Q0,-18 68,-30", "#d8b45a" if not ghost else "#e8f0f6", 8)
    o += f'<g transform="translate(0,{-232 + hyo}) rotate({hr:.1f})">'
    if mode == "scream": o += gface(SK, t, look, 1, "sunk", "#d8f4ff", "open", .4 + .6 * sc, HR, mean=20)
    elif ghost: o += gface(SK, t, look, bl, "sunk", "#bfe8ff", "sad", brow=HR)
    else: o += gface(SK, t, look, bl, "live", "#4a2e1e", "line", brow=HR, lips="#b84a48", hollow=False, blush=True)
    o += sh("M-52,6 Q-60,-78 0,-80 Q60,-78 52,6 Q46,-14 40,-34 Q30,-28 22,-42 Q10,-32 0,-44 Q-10,-32 -22,-42 Q-30,-28 -40,-34 Q-46,-14 -52,6Z", HR, w=5, dk=0, lt=0, extra=ln("M-36,-64 Q-14,-76 8,-74 M-44,-44 Q-40,-56 -30,-62 M22,-72 Q40,-64 45,-44", hh, 5))
    if not ghost: o += sh("M-36,-74 Q-42,-112 0,-114 Q42,-112 36,-74 Q0,-86 -36,-74Z", HR, w=5, dk=0, lt=0, extra=ln("M-22,-100 Q0,-110 20,-100", hh, 5)) + ln("M6,-92 L56,-116", INK, 11) + ln("M6,-92 L56,-116", "#d0a840", 6) + '<circle cx="58" cy="-117" r="9" fill="#c8403a" stroke-width="4"/>'
    if hide > 0:
        for g in (-1, 1): o += f'<path d="M{48 * g},-28 Q{38 * g + sw * .4:.0f},30 {30 * g + sw * .5:.0f},{70 + 44 * hide:.0f} L{20 * g + sw * .5:.0f},{50 + 34 * hide:.0f} L{10 * g + sw * .5:.0f},{62 + 34 * hide:.0f} Q{8 * g},10 {20 * g},-42Z" fill="{HR}" stroke-width="4"/>' + ln(f"M{38 * g},-20 Q{30 * g + sw * .4:.0f},30 {24 * g + sw * .5:.0f},{56 + 30 * hide:.0f}", hh, 3.5)
    o += f'</g><g transform="translate(58,-150)">{arm(a2, e2, plate and mode in ("count", "kneel"), 1)}</g></g>'
    if kneel and plate:
        for i in range(6): o += _plate(160, -10 - i * 14, .9)
    return o + '</g></g>'


# ------------------------------------------------------------------ Tarasque
def _mane(r0, r1, n, col, col2, t, seed=1, sx=1.0, sy=1.0):
    """Two rings of waving flame-shaped locks around the origin."""
    o = ""; r = random.Random(seed)
    for ring, (c, k) in enumerate(((col2, 1.0), (col, .78))):
        for i in range(n):
            a = (i + ring * .5) * _m.tau / n; q = r.uniform(.85, 1.15) * r1 * k; w = _m.tau / n * .72; b = sn(t * 2.4 + i * 1.3) * .07 + .16
            x0, y0, x1, y1 = cs(a - w) * r0 * sx, sn(a - w) * r0 * sy, cs(a + w) * r0 * sx, sn(a + w) * r0 * sy; tx, ty = cs(a + b) * q * sx, sn(a + b) * q * sy + 8
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            o += f'<path d="M{x0:.0f},{y0:.0f} Q{cs(a - w * .8) * q * .8 * sx:.0f},{sn(a - w * .8) * q * .8 * sy:.0f} {tx:.0f},{ty:.0f} Q{cs(a + w) * q * .7 * sx:.0f},{sn(a + w) * q * .7 * sy:.0f} {x1:.0f},{y1:.0f}Z" fill="{c}" stroke-width="4.5"/><path d="M{mx:.0f},{my:.0f} Q{(mx + tx) / 2 * 1.02:.0f},{(my + ty) / 2:.0f} {mx + (tx - mx) * .82:.0f},{my + (ty - my) * .82:.0f}" fill="none" stroke="{tint(c, .35 if i % 2 else -.4)}" stroke-width="3.5"/>'
    return o


def tarasque(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0)):
    """Tarasque, feet at (x, y), ~650 wide, ~470 tall, faces LEFT. mode: stand | walk | roar | tame."""
    BODY, DARK, BELLY, SH, HORN = "#5f7a4a", "#3e5535", "#b8b070", "#7a5a38", "#e8dcb8"; MA, MA2, TAN, TAN2 = "#d8862a", "#9a4f18", "#c8a064", "#e4cb94"
    walk = mode == "walk"; ph = t * 3.6; sp = .5 if mode == "tame" else 1.0; br = sn(t * 2) * 4; bob = -abs(sn(ph)) * 10 if walk else 0; shk = sn(t * 40) * 4 if mode == "roar" else 0
    mo = (0.85 + sn(t * 18) * .15) if mode == "roar" else (0.05 if mode == "tame" else max(0, sn(t * 1.7)) * .3); tail = sn(t * 2.4 * sp) * 10
    hr = (-14 + sn(t * 9) * 3) if mode == "roar" else (14 + sn(t * 1.1) * 3 if mode == "tame" else sn(t * 1.1) * 5); bl = 0.12 if (t % 3.3) < 0.12 else 1.0

    def leg(px, off, c, sd):
        a = sn(ph + off) * 22 if walk else sn(t * 1.5 + off) * 2
        o = f'<g transform="translate({px},-140) rotate({a:.1f})">' + "".join(f'<path d="M{q},118 q-16,2 -22,20 q18,2 28,-8Z" fill="{HORN}" stroke-width="4"/>' for q in (-54, -32, -8))
        return o + sh("M-38,-10 Q-36,-42 0,-42 Q38,-42 38,-10 Q46,50 30,100 Q36,122 30,134 L-52,134 Q-66,122 -50,108 Q-32,100 -32,84 Q-46,40 -38,-10Z", c, "scale", (-60, -42, 46, 134), sd, sx=12, extra=ln("M-30,88 Q0,100 30,86 M-28,70 Q0,82 32,68", tint(c, -.55), 4)) + ln("M-44,116 q6,8 4,18 M-20,114 q6,8 4,20", tint(c, -.7), 4) + '</g>'
    o = f'<g transform="translate({x + shk:.1f},{y}) scale({-s if flip else s},{s})" {OUT}>' + shadow(300, 18) + leg(-110, 3.1, DARK, 1) + leg(10, 0.4, DARK, 2) + leg(150, 2.0, DARK, 3) + f'<g transform="translate(0,{bob:.1f})">'
    # scorpion tail: segments + stinger
    P = [(230, -230), (282, -224), (330, -244), (366, -284), (380, -334), (370, -384), (342, -426), (302, -450)]
    o += f'<g transform="rotate({tail:.1f} 230 -230)"><path d="M300,-436 Q256,-470 214,-436 Q206,-424 198,-398 Q232,-416 262,-408 Q290,-408 312,-424Z" fill="{HORN}"/><path d="M232,-436 Q258,-452 290,-436" fill="none" stroke="#fffbe8" stroke-width="5"/><path d="M200,-400 q-6,16 -2,24" stroke="#8adf5a" stroke-width="6" fill="none"/>'
    for i in range(len(P) - 1, -1, -1): o += f'<circle cx="{P[i][0]}" cy="{P[i][1]}" r="{36 - i * 1.9:.0f}" fill="{BODY}"/><circle cx="{P[i][0] - 6}" cy="{P[i][1] - 7}" r="{22 - i * 1.5:.0f}" fill="{tint(BODY, .18)}" {ND}/><path d="M{P[i][0] + 18},{P[i][1] - 22} l18,-14 l-6,22Z" fill="{HORN}" stroke-width="3.5"/>'
    o += '</g>'
    o += sh("M-206,-226 Q-120,-320 40,-326 Q230,-316 268,-226 Q256,-122 60,-106 Q-150,-106 -206,-226Z", BODY, "scale", (-206, -326, 268, -106), 4, sx=10, sy=26, extra=f'<path d="M-190,-176 Q40,-116 256,-176 L240,-100 L-180,-100Z" fill="{BELLY}" stroke="{tint(BELLY, -.5)}" stroke-width="5"/>' + "".join(ln(f"M{q},-172 Q{q + 8},-140 {q},-108", tint(BELLY, -.45), 5) for q in range(-150, 250, 44)))
    # shell with plates
    o += f'<g transform="translate(0,{-br:.1f})">'
    for px, py, h, a in ((-118, -350, 62, -34), (-62, -400, 82, -20), (10, -432, 96, -7), (86, -436, 96, 6), (158, -410, 84, 18), (216, -360, 66, 34)):
        o += f'<g transform="translate({px},{py}) rotate({a})">' + sh(f"M-28,20 Q-16,{-h * .5:.0f} 6,{-h} Q16,{-h * .4:.0f} 30,20Z", HORN, w=5, sx=9, extra=ln(f"M-20,0 Q4,10 26,0 M-14,{-h * .3:.0f} Q4,{-h * .3 + 8:.0f} 20,{-h * .3:.0f}", "#a8946a", 4)) + '</g>'
    pl = "".join(f'<path d="M{a - 38},{b} L{a - 24},{b - 34} L{a + 24},{b - 38} L{a + 40},{b - 4} L{a + 22},{b + 30} L{a - 24},{b + 32}Z" fill="{tint(SH, k)}" stroke="{tint(SH, -.6)}" stroke-width="7"/>' + ln(f"M{a - 22},{b - 2} L{a - 13},{b - 20} L{a + 14},{b - 23}", tint(SH, .45), 5, .7) for a, b, k in ((-94, -288, .02), (-4, -300, .1), (90, -300, .04), (182, -290, -.05), (-50, -362, .14), (46, -374, .2), (142, -364, .08), (0, -424, .2), (94, -424, .16), (236, -272, -.1), (212, -350, 0)))
    o += sh("M-158,-246 Q-120,-440 60,-446 Q244,-434 268,-246 Q60,-206 -158,-246Z", SH, "spot", (-150, -440, 260, -230), 6, sx=22, sy=16, extra=pl) + sh("M-166,-262 Q60,-214 276,-262 L270,-228 Q60,-184 -160,-228Z", tint(SH, -.2), w=5, sx=4, sy=8) + '</g>'
    o += leg(-60, 1.6, BODY, 7) + leg(60, 4.7, BODY, 8) + leg(200, 3.1, BODY, 9)
    # lion head
    lo = 14 + mo * 44
    o += f'<g transform="translate(-206,{-256 + br:.0f}) rotate({hr:.1f})">' + _mane(74, 156, 15, MA, MA2, t * sp, 3) + _mane(60, 108, 13, tint(MA, .18), MA, t * sp + 2, 5)
    for ex, ey, a in ((-8, -76, -16), (52, -62, 28)): o += f'<g transform="translate({ex},{ey}) rotate({a})">' + sh("M-22,8 Q-26,-34 2,-36 Q28,-32 22,10Z", TAN, w=5, sx=6) + '<path d="M-10,2 Q-10,-20 3,-22 Q14,-18 11,4Z" fill="#6a3a28" stroke-width="3"/></g>'
    # lower jaw, mouth, skull with muzzle in profile
    o += f'<path d="M-124,30 Q-110,{36 + lo:.0f} -40,{52 + lo * .6:.0f} L-6,26Z" fill="#2a090c"/>' + (f'<path d="M-112,{34 + lo * .7:.0f} Q-84,{22 + lo * .5:.0f} -30,{46 + lo * .4:.0f} L-60,{52 + lo * .6:.0f}Z" fill="#c04a50" stroke-width="3"/>' if mo > .3 else "")
    o += f'<g transform="translate(-14,30) rotate({-mo * 20:.1f})">' + teeth(((-108, 14, 1.3), (-90, 14, .8), (-74, 15, .8), (-58, 16, .8)), -20) + sh("M12,2 Q-50,14 -112,10 Q-128,30 -104,42 Q-50,58 4,42 Q26,26 12,2Z", tint(TAN, -.12), w=5.5, sx=4, sy=8, extra=ln("M-80,30 q10,14 4,26 M-60,32 q8,14 2,26", tint(TAN, -.5), 4)) + '</g>'
    o += sh("M58,8 Q58,-66 -12,-72 Q-58,-70 -74,-34 Q-104,-20 -142,-14 Q-168,-6 -164,16 Q-160,36 -128,38 Q-90,40 -58,34 Q-30,48 16,50 Q56,44 58,8Z", TAN, "fur", (-70, -70, 56, 40), 11, sx=6, sy=12, extra=f'<path d="M-176,4 Q-130,-18 -96,-4 Q-66,14 -62,46 L-170,46Z" fill="{TAN2}"/>' + ln("M-92,-24 Q-78,-14 -80,2 M-104,-20 Q-92,-12 -92,0", tint(TAN, -.5), 4) + "".join(f'<circle cx="{a}" cy="{b}" r="3.2" fill="#5a3a20"/>' for a, b in ((-122, 14), (-108, 20), (-112, 8), (-96, 14))))
    o += sh("M-172,-4 Q-168,-24 -142,-20 Q-128,-14 -134,0 Q-148,12 -164,8Z", "#2a1a1c", w=4, sx=4, sy=4) + teeth(((-138, 34, 1.5), (-120, 36, .8), (-104, 37, .8), (-88, 36, 1.0)), 24 if mo > .2 else 15) + ln("M-120,18 Q-160,20 -196,8 M-118,24 Q-160,34 -194,34 M-114,28 Q-150,48 -180,58", "#f2e8d0", 2.6)
    tm = mode == "tame"
    o += f'<g transform="translate(-40,-26) scale(-1,1)">{eye(0, 0, 21, "#ffc42a", (-look[0] + .4, look[1]), bl, True, -6 if tm else 20, .3)}</g>' + sh("M-78,-34 Q-50,-66 -8,-58 Q0,-52 -8,-44 Q-44,-48 -70,-24Z" if tm else "M-80,-22 Q-56,-54 -6,-62 Q4,-54 -4,-46 Q-44,-40 -68,-10Z", MA2, w=4.5, sx=3, sy=4)
    return o + '</g></g></g>'


# ------------------------------------------------------------------ Cadejo
def cadejo(x, y, s=1.0, t=0.0, mode="stand", flip=False, col="#e9ecf2", shade="#b9c2d4", eyec="#7fd8ff", chain=False, line="#0d0f15"):
    """Spirit dog with goat hooves at (x, y), ~440 tall, faces LEFT. mode: stand | walk | growl | leap | sit | slink."""
    ph = t * 5.4; bob = sn(t * 2.0) * 4; legs = [0] * 4; knee = [0] * 4; hr = sn(t * 1.1) * 4; jaw = 4 + 3 * sn(t * 2.6); tilt = 0; cr = 0
    if mode in ("walk", "slink"):
        legs = [sn(ph) * 24, sn(ph + _m.pi) * 24, sn(ph + _m.pi) * 24, sn(ph) * 24]; knee = [max(0, sn(ph + q)) * 30 for q in (1.3, 4.4, 4.4, 1.3)]; bob = -abs(sn(ph)) * 10
        if mode == "slink": cr = 40; hr = 24
    elif mode == "growl": cr = 28; hr = 16 + sn(t * 23) * 2; jaw = 26 + sn(t * 17) * 8; bob = sn(t * 31) * 2.5
    elif mode == "leap": legs = [62, 48, -52, -64]; knee = [-20, -10, 24, 30]; tilt = -12 + sn(t * 4) * 4; hr = -6; jaw = 30
    elif mode == "sit": tilt = 24; legs = [-24, -24, -84, -84]; knee = [0, 0, 80, 80]; hr = -18 + sn(t * .9) * 6
    bl = 0.12 if (t % 3.1) < 0.12 else 1.0; f = -1 if flip else 1; mean = mode in ("growl", "leap", "slink"); lite = int(col[1:3], 16) > 128
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" stroke="{line}" stroke-width="6">' + shadow(190) + f'<g transform="translate(0,{bob:.1f}) rotate({tilt:.1f} 110 -170)">'
    HF = sh("M-15,-12 L14,-12 Q18,6 22,22 L-28,22 Q-24,4 -15,-12Z", "#7a6448", w=5, sx=5, ol=line, extra=ln("M-20,6 Q-4,12 16,6", "#4a3a28", 3)) + ln("M-5,0 V22", line, 4)

    def leg(px, a, k, c, sd):
        L2 = round(70 - cr * .5)
        return (f'<g transform="translate({px},{-170 + cr * .6:.1f}) rotate({a:.1f})"><g transform="translate(0,78) rotate({k:.1f})"><g transform="translate(0,{L2 + 4})">{HF}</g>{sh(flimb(L2, 17, 14, 7, sd), c, "fur", (-17, 0, 17, L2), sd, 5, sx=8, ol=line)}</g>{sh(flimb(84, 31, 19, 11, sd + 1), c, "fur", (-30, -20, 30, 84), sd, 5.5, sx=10, ol=line)}</g>')
    o += leg(-70, legs[1], knee[1], shade, 41) + leg(160, legs[3], knee[3], shade, 43)
    wag = sn(t * (7 if mode != "growl" else 2)) * 14
    o += f'<g transform="translate(176,{-226 + cr}) rotate({wag:.1f})">' + sh(fur(((-16, -14), (36, -40), (78, -96), (112, -130), (124, -70), (104, -8), (56, 30), (-8, 26)), 15, 24, 45, .2), col, "fur", (0, -100, 116, 20), 45, 5.5, sx=10, ol=line) + '</g>'
    o += f'<g transform="translate(0,{cr})">' + sh(fur(((-146, -210), (-128, -268), (-60, -278), (20, -272), (100, -272), (170, -262), (200, -206), (176, -154), (110, -146), (40, -140), (-40, -126), (-110, -138)), 17, 26, 47), col, "fur", (-150, -276, 196, -130), 47, 6, sx=10, sy=24, ol=line, extra=ln("M-60,-178 q40,22 90,0 M-50,-208 q34,20 80,4 M96,-200 q30,30 60,26", shade, 7)) + '</g>'
    o += leg(-104, legs[0], knee[0], col, 49) + leg(126, legs[2], knee[2], col, 51)
    o += f'<g transform="translate(-112,{-244 + cr}) rotate({hr:.1f})">' + sh(fur(((-50, 66), (-70, 10), (-60, -56), (0, -84), (54, -56), (68, 0), (40, 60), (0, 92)), 19, 24, 53), col, "fur", (-60, -70, 60, 80), 53, 6, sx=12, ol=line) + '<g transform="translate(-44,-58)">'
    tw = sn(t * 2.7) * 4 + (-22 if mean else 0)
    for ex, ey, a in ((36, -38, 24), (-2, -44, 4)): o += f'<g transform="translate({ex},{ey}) rotate({a - tw:.1f})">' + sh(fur(((-22, 8), (-14, -36), (4, -88), (20, -36), (24, 12)), 6, 20, 55), col, w=5.5, sx=8, ol=line) + f'<path d="M-9,2 Q-6,-34 4,-64 Q12,-30 13,4Z" fill="{"#c89a9a" if lite else "#5a2226"}" stroke="{line}" stroke-width="3"/></g>'
    rj = -jaw * .8
    o += f'<path d="M-122,22 L-16,20 L-14,48 Q-60,{40 + jaw:.0f} -112,{32 + jaw * 1.4:.0f}Z" fill="#2a080c" stroke="{line}"/>'
    o += f'<g transform="rotate({rj:.1f} -20 30)">' + (f'<path d="M-100,30 Q-66,12 -24,30Z" fill="#b84048" stroke="{line}" stroke-width="3"/>' if jaw > 12 else "") + teeth(((-112, 34, 1.2), (-96, 34, .7), (-82, 34, .7), (-68, 34, .8)), -18 if jaw > 12 else -6) + sh("M-10,26 L-116,30 Q-132,42 -112,52 Q-60,62 -6,62Z", shade, w=5, sx=4, sy=6, ol=line) + '</g>'
    o += sh(fur(((-24, -44), (14, -58), (56, -40), (80, 0), (64, 44), (22, 58), (-12, 40)), 13, 20, 57), col, "fur", (-10, -50, 74, 46), 57, 5.5, sx=8, ol=line)
    o += sh("M-10,-50 Q-46,-46 -66,-26 L-128,-20 Q-152,-10 -146,8 Q-140,24 -118,24 Q-60,26 -8,38 Q30,30 30,-4 Q26,-44 -10,-50Z", col, w=5.5, sx=4, sy=10, ol=line, extra=ln("M-74,-20 Q-90,-6 -112,-8 M-66,-8 Q-88,6 -112,2 M20,-34 Q0,-40 -14,-34", shade, 5) + "".join(f'<circle cx="{a}" cy="{b}" r="2.8" fill="{tint(shade, -.5)}"/>' for a, b in ((-104, 10), (-92, 14), (-94, 6))))
    o += sh("M-154,-6 Q-150,-24 -130,-22 Q-116,-16 -122,-4 Q-136,8 -150,6Z", "#1a1a22", w=4, sx=3, sy=4, ol=line) + ln("M-146,-12 q6,-5 12,-3", "#8a90a4", 3)
    if jaw > 12: o += teeth(((-128, 21, 1.4), (-110, 23, .8), (-95, 24, .8), (-80, 25, 1.0), (-64, 26, .8)), 20)
    else: o += teeth(((-124, 21, 1.0),), 13)
    o += f'<g transform="translate(-42,-16) scale(-1,1)" stroke="{line}">{eye(0, 0, 19, eyec, (.5, 0), bl, False, 24 if mean else 6, .5, lid=line, ry=.72)}</g>'
    o += f'<path d="M-66,{-30 if mean else -40} Q-44,-54 -12,{-52 if mean else -44} L-14,-40 Q-42,-42 -62,{-20 if mean else -32}Z" fill="{shade}" stroke="{line}" stroke-width="4"/></g></g>'
    if chain:
        sw = sn(t * 3.2) * 10; o += f'<path d="M-146,{-212 + cr} Q-110,{-176 + cr} -56,{-200 + cr}" fill="none" stroke="{line}" stroke-width="26"/><path d="M-146,{-212 + cr} Q-110,{-176 + cr} -56,{-200 + cr}" fill="none" stroke="#6a7284" stroke-width="15"/>'; py = -190 + cr
        for i in range(13):
            qx = -112 + i * 31 + (sw if 2 < i < 10 else 0); qy = min(-8 - bob, py + i * (26 - cr * .2)); rx, ry = (22, 11) if i % 2 else (12, 19)
            o += f'<g fill="none"><ellipse cx="{qx:.0f}" cy="{qy:.0f}" rx="{rx}" ry="{ry}" stroke="{line}" stroke-width="15"/><ellipse cx="{qx:.0f}" cy="{qy:.0f}" rx="{rx}" ry="{ry}" stroke="#8e98aa" stroke-width="8"/><path d="M{qx - rx:.0f},{qy - 2:.0f} q2,{-ry * .8:.0f} {rx:.0f},{-ry + 2:.0f}" stroke="#d4dce8" stroke-width="3"/></g>'
    return o + '</g></g>'


# ------------------------------------------------------------------ Kraken
def tentacle(x, y, length=600, ang=-90, t=0.0, ph=0.0, w=90, col="#8a3f4a", sucker="#e0a8a0", curl=1.0, side=1):
    """Waving tapering arm from base (x, y); ang: direction in degrees (-90 = up). Shaded, with rings, spots and cupped suckers."""
    a = _m.radians(ang); px, py = x, y; n = 26; L = []; R = []; M = []; H = []; D = []; dots = rings = ""
    for i in range(n + 1):
        u = i / n; aa = a + sn(t * 2.0 + ph - u * 4.2) * 0.55 * u + side * curl * 2.6 * u ** 3; wd = w * (1 - u * .92) / 2; nx, ny = -sn(aa), cs(aa)
        l, r = (px + nx * wd, py + ny * wd), (px - nx * wd, py - ny * wd); L.append(l); R.append(r); S, B = (l, r) if side > 0 else (r, l)     # sucker side / back
        q = lambda k: (px + (S[0] - px) * k, py + (S[1] - py) * k)
        M.append(q(.12)); H.append(q(-.62)); D.append(q(-.05))
        if 0 < i < n - 1:
            c = q(.68); rr = wd * .33; dg = _m.degrees(aa)
            dots += f'<g transform="translate({c[0]:.0f},{c[1]:.0f}) rotate({dg:.0f})"><ellipse rx="{rr:.1f}" ry="{rr * .78:.1f}" fill="{sucker}" stroke-width="{max(1.8, wd * .06):.1f}"/><ellipse cx="{rr * .1:.1f}" rx="{rr * .5:.1f}" ry="{rr * .36:.1f}" fill="{tint(sucker, -.62)}" {ND}/></g>'
            if i % 2: e, g = q(-.3), q(-.96); rings += f'M{e[0]:.0f},{e[1]:.0f} L{g[0]:.0f},{g[1]:.0f} '
        px += cs(aa) * length / n; py += sn(aa) * length / n
    P = lambda k: "M" + " L".join(f"{p:.0f},{q:.0f}" for p, q in k); sd = L if side > 0 else R
    return (f'<g {OUT} stroke-linejoin="round" stroke-linecap="round"><path d="{P(L + R[::-1])}Z" fill="{col}"/><path d="{P(M + sd[::-1])}Z" fill="{tint(sucker, -.3)}" {ND}/><path d="{rings}" fill="none" stroke="{tint(col, -.45)}" stroke-width="{max(2, w * .05):.1f}"/>'
            f'<path d="{P(D[:-3])}" fill="none" stroke="{tint(col, -.5)}" stroke-width="{w * .07:.1f}" opacity=".6"/><path d="{P(H[1:-4])}" fill="none" stroke="{tint(col, .4)}" stroke-width="{w * .08:.1f}" opacity=".6"/>{dots}<path d="{P(L + R[::-1])}Z" fill="none"/></g>')


def kraken_head(x, y, s=1.0, t=0.0, eye_=1.0, look=(0.0, 0.0), col="#8a3f4a", shade="#6a2c3a", eyec="#ffd23a", **kw):
    """Huge domed head, base centre at (x, y), ~620 wide and 560 tall. eye: 0 closed .. 1 wide open."""
    op = kw.get("eye", eye_); br = 1 + sn(t * 1.5) * .02; bl = 0.08 if (t % 4.1) < 0.14 else 1.0; lx, ly = look; hi = tint(col, .28)
    o = f'<g transform="translate({x},{y}) scale({s},{s * br:.3f})" {OUT}>'
    wr = "".join(f"M{-150 + i * 16},{-300 - i * 34} Q0,{-350 - i * 40} {150 - i * 12},{-296 - i * 36} " for i in range(6))
    ex = ln(wr, shade, 11, .8) + "".join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r * .7:.0f}" fill="{shade}"/><ellipse cx="{a - r * .15:.0f}" cy="{b - r * .15:.0f}" rx="{r * .6:.0f}" ry="{r * .38:.0f}" fill="{hi}" opacity=".35"/>' for a, b, r in ((-150, -440, 40), (96, -480, 30), (196, -350, 46), (-246, -290, 30), (-40, -510, 22), (250, -230, 24), (150, -420, 16), (-90, -390, 16), (-262, -180, 18), (20, -420, 18)))
    ex += ln("M-60,-40 Q0,-10 60,-40 M-90,-4 Q0,30 90,-4 M0,-150 Q-14,-100 0,-60", shade, 9) + "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{hi}" opacity=".5"/>' for a, b, r in ((-20, -250, 8), (26, -230, 6), (4, -200, 9), (-30, -180, 5), (34, -180, 7)))
    o += sh("M-296,34 Q-346,-60 -318,-190 Q-300,-300 -236,-382 Q-120,-576 40,-566 Q246,-548 304,-324 Q352,-120 296,34 Q0,70 -296,34Z", col, "spot", (-300, -540, 300, 20), 5, 9, sx=34, sy=20, extra=ex)
    for e, g in ((-130, -1), (130, 1)):
        h = 64 * op * bl; o += f'<g transform="translate({e},-160)"><ellipse rx="112" ry="{66 + 30 * op:.0f}" fill="{shade}" {ND}/><ellipse cx="{-6 * g}" cy="6" rx="94" ry="{48 + 30 * op:.0f}" fill="{tint(shade, -.45)}" {ND}/>'
        if h > 6:
            o += f'<circle r="124" fill="{eyec}" opacity="{.14 * op:.2f}" {ND}/><ellipse rx="80" ry="{h:.0f}" fill="{tint(eyec, -.25)}" stroke-width="8"/><ellipse cx="{lx * 20:.0f}" cy="{ly * 10:.0f}" rx="58" ry="{h * .86:.0f}" fill="{eyec}" {ND}/><ellipse cx="{lx * 24:.0f}" cy="{ly * 12 + h * .2:.0f}" rx="42" ry="{h * .5:.0f}" fill="#fff2a0" opacity=".6" {ND}/>'
            o += "".join(f'<path d="M{lx * 26 + cs(i * .524) * 22:.0f},{ly * 12 + sn(i * .524) * h * .34:.0f} L{lx * 20 + cs(i * .524) * 54:.0f},{ly * 10 + sn(i * .524) * h * .78:.0f}" stroke="#a8641a" stroke-width="4" opacity=".6"/>' for i in range(12))
            o += f'<path d="M{lx * 28:.0f},{ly * 12 - h * .84:.0f} Q{lx * 28 + 24:.0f},{ly * 12:.0f} {lx * 28:.0f},{ly * 12 + h * .84:.0f} Q{lx * 28 - 24:.0f},{ly * 12:.0f} {lx * 28:.0f},{ly * 12 - h * .84:.0f}Z" fill="#14080a" stroke-width="5"/><ellipse cx="{lx * 24 - 26:.0f}" cy="{-h * .42:.0f}" rx="13" ry="{h * .16:.0f}" fill="#fff" {ND}/>'
        else: o += '<path d="M-80,0 Q0,36 80,0" fill="none" stroke-width="12"/>'
        yb = -56 - 30 * op
        o += sh(f"M{-104 * g},{yb + 60:.0f} Q{-60 * g},{yb + 2:.0f} {100 * g},{yb - 34:.0f} Q{124 * g},{yb - 10:.0f} {112 * g},{yb + 22:.0f} Q{0},{yb + 26:.0f} {-88 * g},{yb + 84:.0f}Z", col, w=7, sx=4, sy=14, extra=ln(f"M{-70 * g},{yb + 44:.0f} Q0,{yb + 10:.0f} {96 * g},{yb - 8:.0f}", shade, 7))
        o += ln(f"M-70,{h + 18:.0f} Q0,{h + 40:.0f} 70,{h + 18:.0f}", tint(shade, -.4), 7) + '</g>'
    return o + '</g>'


def squid(x, y, s=1.0, t=0.0, col="#a84a52", shade="#7a2e3c"):
    """Giant squid swimming to the LEFT, centre at (x, y), ~900 long."""
    o = f'<g transform="translate({x},{y}) scale({s})">'
    for i, dy in enumerate((-46, -24, 0, 24, 46)): o += tentacle(-60, dy, 330 + (i == 2) * 110, 180 + dy * .35, t * 1.4, i * 1.3, 38, col, "#e0a8a0", .25, 1 if i < 2 else -1)
    fl = sn(t * 3) * 14
    o += f'<g {OUT}><path d="M270,-50 Q350,-150 {460 + fl:.0f},-168 Q424,-80 450,0 Q424,80 {460 - fl:.0f},168 Q350,150 270,50Z" fill="{shade}"/>' + ln(f"M330,-70 L{430 + fl * .8:.0f},-136 M350,-40 L430,-80 M330,70 L{430 - fl * .8:.0f},136 M350,40 L430,80", tint(shade, .3), 5)
    sp = "".join(f'<circle cx="{(i * 71) % 420 - 40}" cy="{(i * 47) % 150 - 80}" r="{5 + i % 4 * 3}" fill="{(shade, tint(col, .35))[i % 3 == 0]}" opacity=".7"/>' for i in range(34))
    o += sh("M-96,-66 Q-20,-96 60,-98 Q220,-112 340,-54 Q440,-20 452,0 Q440,20 340,54 Q220,112 60,98 Q-20,96 -96,66 Q-110,0 -96,-66Z", col, w=7, sx=2, sy=34, extra=sp + ln("M44,-100 Q74,0 44,100", shade, 10) + ln("M100,-74 Q220,-92 330,-38", tint(col, .5), 8, .6))
    lx = sn(t) * 6
    return o + f'<ellipse cx="-26" cy="-4" rx="58" ry="54" fill="{shade}" stroke-width="5"/><circle cx="-28" cy="-6" r="46" fill="#f0e4c4"/><circle cx="{-36 + lx:.0f}" cy="-6" r="33" fill="#d89a2a" stroke-width="4"/><circle cx="{-39 + lx:.0f}" cy="-6" r="21" fill="#14080a" {ND}/><circle cx="{-48 + lx:.0f}" cy="-19" r="9" fill="#fff" {ND}/><path d="M-78,-26 Q-40,-66 20,-40" fill="none" stroke-width="10"/></g></g>'


# ------------------------------------------------------------------ Mari Lwyd
def mari(x, y, s=1.0, t=0.0, mode="stand", flip=False, jaw=None, tilt=0.0, look=(1.0, 0.0), ph=0.0):
    """Welsh Mari Lwyd: horse skull on a pole over a white sheet, boots showing. Faces RIGHT; feet at (x, y), ~700 tall. mode: stand | walk | charge."""
    w = t * (5.0 if mode == "walk" else 9.0 if mode == "charge" else 1.6) + ph; mv = mode != "stand"
    bob = -abs(sn(w)) * (16 if mode == "walk" else 34 if mode == "charge" else 0) + (0 if mv else sn(w) * 5); sway = sn(w * .5) * (4 if mv else 2.5) + (10 if mode == "charge" else 0)
    if jaw is None: jaw = max(0.0, sn(t * 7.5 + ph)) * (1.0 if (t % 2.2) < 1.3 else .15)
    f = -1 if flip else 1; B, BD = "#e6dcc0", "#8d7f60"; CL = "#e4e0d4"
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>' + shadow(150)
    for i, bx in enumerate((-46, 46)):
        lift = max(0, sn(w + i * _m.pi)) * (34 if mv else 0)
        o += f'<g transform="translate({bx},{-lift:.0f})">' + f'<g transform="translate(0,-130)">{limb(110, 26, 22, "#2f3444")}</g>' + sh("M-24,-60 Q0,-52 24,-60 L26,-28 Q56,-20 56,-4 L56,4 L-28,4 Q-32,-24 -24,-60Z", "#2a2018", w=5, sx=8, extra=ln("M-14,-44 h30 M-14,-34 h32", "#8a7458", 3.5)) + ln("M-28,4 H56", INK, 9) + '</g>'
    o += f'<g transform="translate(0,{bob:.1f}) rotate({sway:.1f} 0 -100)">'; fl = sn(w * 1.3) * 14
    d = "M-34,-524 Q-100,-430 -112,-300 Q-144,-180 -160,-84" + hem(156, -84, t, 7, 9, 34, ph, 2.2) + " Q134,-240 100,-330 Q86,-440 50,-524 Q0,-548 -34,-524Z"
    o += sh(d, CL, w=6, sx=24, sy=4, extra=folds(((-26, -510, -110, -60, 15), (-4, -500, -44, -60, 13), (16, -510, 22, -60, 16), (34, -500, 84, -60, 13), (46, -470, 136, -60, 10)), CL) + '<rect x="-96" y="-250" width="58" height="62" fill="#c4b48e" stroke="#7a6a4a" stroke-width="4" transform="rotate(-8 -70 -220)"/>' + ln("M-100,-240 l10,4 M-98,-222 l10,4 M-42,-256 l8,6 M-38,-236 l9,4", "#5a4a30", 4) + ln("M-150,-120 Q0,-90 146,-120", "#a89a7c", 4, .7))
    o += "".join(f'<g transform="translate({a},{b}) rotate({sn(w + a) * 14:.0f})"><path d="M-6,-4 h12" stroke-width="7"/><path d="M-10,0 Q-12,20 -18,30 H18 Q12,20 10,0Z" fill="#c8983a" stroke-width="4"/><circle cy="34" r="5" fill="#3a2810" stroke-width="2"/></g>' for a, b in ((-64, -400), (-20, -380), (28, -384), (68, -410)))
    o += f'<g transform="translate(0,-525) rotate({tilt + sn(w * .8) * 7:.1f})">'
    for i, c in enumerate(("#c8303a", "#2f8a5a", "#e8c04a", "#3a6ac4", "#c8303a", "#e8c04a")):
        dx = -54 + i * 14; a = sn(w * 1.6 + i * .9) * 26 - 16; L = 160 + i % 3 * 34; ex = dx - 74 + a
        q = f"M{dx - 9},-70 Q{dx - 66 + a * .4:.0f},30 {ex - 11:.0f},{L} L{ex:.0f},{L - 14} L{ex + 12:.0f},{L + 3} Q{dx - 44 + a * .4:.0f},30 {dx + 9},-70Z"
        o += f'<path d="{q}" fill="{c}" stroke-width="5"/>' + ln(f"M{dx + 3},-60 Q{dx - 50 + a * .4:.0f},30 {ex + 5:.0f},{L - 14}", tint(c, -.4), 4) + ln(f"M{dx - 4},-60 Q{dx - 60 + a * .4:.0f},30 {ex - 6:.0f},{L - 18}", tint(c, .35), 3)
    T = lambda xs, y0, k, h: "".join(f'<path d="M{a - 9},{y0 + (a - 100) * k:.0f} L{a - 7},{y0 + (a - 100) * k + h:.0f} Q{a},{y0 + (a - 100) * k + h * 1.25:.0f} {a + 7},{y0 + (a - 100) * k + h:.0f} L{a + 9},{y0 + (a - 100) * k:.0f}Z" fill="#f0e6c4" stroke-width="3"/>' + ln(f"M{a},{y0 + (a - 100) * k + h * .3:.0f} v{h * .5:.0f}", "#a8946a", 2) for a in xs)
    # jaw
    o += f'<g transform="rotate({jaw * 26:.1f} -6 -10)">' + T((76, 94, 112, 130), 38, .02, -20) + T((186, 200, 214), 44, .05, -22) + sh("M-24,-20 Q6,24 64,30 L190,40 Q226,40 222,58 Q212,74 180,68 Q110,82 56,68 Q-8,48 -40,4Z", "#d2c6a6", w=5.5, sx=4, sy=11, extra=ln("M20,36 Q60,52 110,52 M130,58 h40", BD, 4)) + '</g>'
    # skull
    o += T((74, 92, 110, 128), 8, .16, 22) + T((190, 204, 218), 14, .12, 22)
    cr = ln("M-34,-76 l14,16 l-8,14 l12,10 M60,-88 l-6,18 l12,8 M150,-46 l-8,12 l10,8", "#6a5c40", 3)
    o += sh("M-62,-18 Q-70,-92 4,-104 Q58,-104 98,-72 Q150,-58 208,-34 Q246,-18 236,10 Q226,28 194,26 Q150,8 140,14 Q100,20 74,10 Q40,24 -8,12 Q-54,8 -62,-18Z", B, "spot", (-60, -100, 230, 20), 8, 6, sx=6, sy=16, extra=ln("M80,-2 Q130,-14 176,4 M96,-60 Q150,-42 196,-26 M-40,0 Q-10,-20 40,-4 Q70,2 84,-6", BD, 5) + f'<path d="M104,-36 Q150,-38 190,-16 Q150,-14 104,-18Z" fill="{BD}" opacity=".6"/>' + cr)
    o += '<path d="M200,-26 Q228,-22 226,0 Q206,4 196,-10Z" fill="#2a2018" stroke-width="4"/>'
    lx, ly = look; op = (t % 4.1) > .14
    o += '<path d="M-10,-46 Q-8,-84 28,-84 Q62,-78 58,-44 Q50,-14 20,-16 Q-10,-18 -10,-46Z" fill="#120e14" stroke-width="5"/>' + ln("M-12,-62 Q4,-94 40,-90", BD, 5)
    if op: o += f'<circle cx="{25 + lx * 6:.0f}" cy="{-48 + ly * 5:.0f}" r="30" fill="#4ee08a" opacity=".25" {ND}/><circle cx="{25 + lx * 6:.0f}" cy="{-48 + ly * 5:.0f}" r="19" fill="#3aa868" stroke-width="4"/><circle cx="{25 + lx * 6:.0f}" cy="{-47 + ly * 5:.0f}" r="13" fill="#7af0a8" {ND}/><circle cx="{26 + lx * 9:.0f}" cy="{-48 + ly * 7:.0f}" r="6" fill="#0a1a10" {ND}/><circle cx="{18 + lx * 6:.0f}" cy="{-56 + ly * 5:.0f}" r="5" fill="#f0fff4" {ND}/>'
    for ex, a in ((-38, -20), (2, 8)): o += f'<g transform="translate({ex},-92) rotate({a + sn(t * 3 + ex) * 8:.1f})">' + sh("M-20,8 Q-26,-46 2,-90 Q26,-46 20,8Z", "#2a2630", w=5, sx=8) + '<path d="M-8,0 Q-10,-36 3,-62 Q13,-32 10,2Z" fill="#5a3a44" stroke-width="3"/></g>'
    for i in range(5): o += f'<path transform="translate({-56 + i * 22},{-88 - (4 - abs(i - 2) ** 2) * 2}) rotate({i * 70})" d="M0,0 Q12,-26 34,-20 Q26,0 0,0Z" fill="#2f6a44" stroke-width="3.5"/>'
    for i, c in enumerate(("#c8303a", "#ece4d0", "#e8c04a", "#c8303a")):
        o += f'<g transform="translate({-54 + i * 25},{-86 - (6 if 0 < i < 3 else 0)})">' + "".join(f'<circle cx="{cs(k * 1.257) * 9:.1f}" cy="{sn(k * 1.257) * 9:.1f}" r="8" fill="{c}" stroke-width="3"/>' for k in range(5)) + f'<circle r="6" fill="{tint(c, -.4) if i != 1 else "#e8a83a"}" stroke-width="2.5"/></g>'
    return o + '</g></g></g>'


# ------------------------------------------------------------------ Rokurokubi
def longneck(x, y, hx, hy, s=1.0, t=0.0, face="sleep", look=(0.0, 0.0), flip=False, amp=50, skin="#f0d4b8", tongue=0.0):
    """Rokurokubi neck + head: the neck starts at (x, y) and snakes to the head centre (hx, hy). face: sleep | awake | smile | yawn | surprise."""
    L = _m.hypot(hx - x, hy - y) + 1e-3; nx, ny = -(hy - y) / L, (hx - x) / L; k = min(1.0, L / (380 * s)) * amp * s; sd = tint(skin, -.3); H = "#14121a"
    q1, q2 = k * (1.6 + sn(t * 2.1)), k * (1.6 + sn(t * 1.7 + 2)); c1 = (x + (hx - x) * .25 + nx * q1, y + (hy - y) * .45 + ny * q1); c2 = (x + (hx - x) * .75 - nx * q2, y + (hy - y) * .6 - ny * q2)
    n = max(6, int(L / (26 * s))); P = []
    for i in range(n + 1):
        u = i / n; a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3; P.append((x * a + c1[0] * b + c2[0] * c + hx * d, y * a + c1[1] * b + c2[1] * c + hy * d))
    A = []; B = []; C = []; rg = ""
    for i, (px, py) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(n, i + 1)]; q = _m.hypot(b[0] - a[0], b[1] - a[1]) or 1; ux, uy = -(b[1] - a[1]) / q, (b[0] - a[0]) / q
        if ux < 0: ux, uy = -ux, -uy
        r = 23 * s * (1 + .3 * (1 - i / n) ** 6); A.append((px - ux * r, py - uy * r)); B.append((px + ux * r, py + uy * r)); C.append((px + ux * r * .35, py + uy * r * .35))
        if 0 < i < n - 1: rg += f"M{px - ux * r * .72:.0f},{py - uy * r * .72:.0f} Q{px + (b[0] - a[0]) / q * 7 * s:.0f},{py + (b[1] - a[1]) / q * 7 * s:.0f} {px + ux * r * .8:.0f},{py + uy * r * .8:.0f} "
    Q = lambda z: "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in z); d = Q(A + B[::-1]) + "Z"
    o = f'<g stroke-linejoin="round"><path d="{d}" fill="{skin}" stroke="{INK}" stroke-width="{6 * s:.1f}"/><path d="{Q(C + B[::-1])}Z" fill="{sd}" opacity=".6"/>' + ln(rg, tint(skin, -.42), 3.2 * s, .7) + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{6 * s:.1f}"/></g>'
    f = -1 if flip else 1; bl = .1 if (t % 3.3) < .13 else 1; hs = sn(t * 1.6) * 8
    o += f'<g transform="translate({hx:.0f},{hy:.0f}) scale({f * s},{s}) rotate({sn(t * 1.3) * 7:.1f})" {OUT}>'
    o += sh(f"M-74,-20 Q-88,-98 0,-104 Q88,-98 74,-20 Q88,40 {78 + hs:.0f},112 Q{66 + hs:.0f},84 {58 + hs * .6:.0f},122 Q50,70 44,20 L-44,20 Q-50,70 {-58 + hs * .6:.0f},122 Q{-66 + hs:.0f},84 {-78 + hs:.0f},112 Q-88,40 -74,-20Z", H, dk=0, lt=0, extra=ln("M-70,-10 Q-76,40 -68,90 M70,-10 Q76,40 68,90", "#3c3850", 5))
    o += sh("M-46,-92 Q-54,-142 0,-146 Q54,-142 46,-92 Q0,-106 -46,-92Z", H, dk=0, lt=0, extra=ln("M-30,-126 Q0,-140 28,-128 M-34,-110 Q0,-122 34,-110", "#3c3850", 5))
    o += ln("M-58,-138 L56,-92", INK, 14) + ln("M-58,-138 L56,-92", "#e0b040", 8) + "".join(f'<circle cx="{-60 + cs(i * 1.257) * 9:.0f}" cy="{-138 + sn(i * 1.257) * 9:.0f}" r="7" fill="#c8303a" stroke-width="3"/>' for i in range(5)) + '<circle cx="-60" cy="-138" r="5" fill="#f0d070" stroke-width="2"/>'
    shut = face in ("sleep", "yawn"); mo = {"yawn": .8, "surprise": .4}.get(face, 0) or (.5 if tongue > 0 else 0)
    o += f'<g transform="translate(0,2) scale(1.24)">' + gface(skin, t, look, bl, "shut" if shut else "live", "#6a2a22", "open" if mo else "smile" if face == "smile" else "line", mo, H, "#a8283a", hollow=False, mean=10 if face == "smile" else 0, blush=True) + '</g>'
    if tongue > 0:
        q = 52 + 70 * tongue + sn(t * 9) * 10 * tongue; w = sn(t * 7) * 8
        o += f'<path d="M-12,44 Q{-20 + w:.0f},{q:.0f} 4,{q + 12:.0f} Q{24 + w * .5:.0f},{q:.0f} 13,44Z" fill="#d8485a" stroke-width="4"/>' + ln(f"M1,48 Q{w * .5:.0f},{q - 14:.0f} 4,{q:.0f}", "#8a2030", 3)
    o += sh("M-66,-6 Q-74,-92 0,-94 Q74,-92 66,-6 Q58,-36 46,-46 Q24,-38 14,-56 Q0,-44 -14,-56 Q-24,-38 -46,-46 Q-58,-36 -66,-6Z", H, w=5, dk=0, lt=0, extra=ln("M-48,-66 Q-20,-86 14,-84 M30,-78 Q50,-66 56,-44", "#3c3850", 5))
    return o + '</g>'


# ------------------------------------------------------------------ Lizard Man
def lizardman(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), skin="#4f8a44", skin2="#35602f", eyec="#ff2a1a"):
    """Swamp lizard man, feet at (x, y), ~600 tall, front view, red eyes, tail. mode: stand | run | cling | head (head and shoulders centred at x, y)."""
    f = -1 if flip else 1; bl = 0.12 if (t % 4.1) < 0.12 else 1.0; lx, ly = look; BE, NA = "#b4bc72", "#e8dfc0"

    def claw(a, e=0):
        o = ""
        for q, L in ((-34, 54), (-2, 62), (30, 54)):
            o += f'<g transform="rotate({-q})"><path d="M-7,{L - 6} Q-5,{L + 16} 2,{L + 27} Q8,{L + 14} 7,{L - 6}Z" fill="{NA}" stroke-width="3.5"/><path d="M-13,4 Q-13,{L * .6:.0f} -9,{L} Q0,{L + 8} 9,{L} Q13,{L * .6:.0f} 13,4Z" fill="{skin}" stroke-width="5"/>' + ln(f"M-7,{L * .45:.0f} h13 M-7,{L * .7:.0f} h13", skin2, 3) + '</g>'
        return o + sh("M-20,-10 Q-26,14 -20,30 Q0,40 20,30 Q26,14 20,-10Z", skin, w=5, sx=6)

    def arm(a, e): return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,114) rotate({e:.1f})"><g transform="translate(0,108)">{claw(0)}</g>{sh(limbd(110, 23, 15, 1.12), skin, "scale", (-26, -20, 26, 116), 3, 5.5, sx=9)}<path d="M-22,20 l-20,-4 l16,20Z M-20,48 l-18,-2 l15,18Z" fill="{skin2}" stroke-width="4"/></g>{sh(limbd(118, 31, 21, 1.14), skin, "scale", (-36, -30, 36, 126), 4, 5.5, sx=12)}</g>')

    def leg(a, k): return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,108) rotate({k:.1f})"><g transform="translate(0,100)">' + "".join(f'<path d="M{q * 1.02:.0f},26 l-7,20 l18,-4Z" fill="{NA}" stroke-width="3.5"/>' for q in (-46, 0, 46))
                           + sh("M-22,-14 Q-28,6 -58,24 Q-56,36 -36,34 L-14,28 L-10,38 Q0,44 10,38 L14,28 L36,34 Q56,36 58,24 Q28,6 22,-14Z", skin, w=5, sx=6, extra=ln("M-20,6 Q-36,18 -48,24 M0,8 V32 M20,6 Q36,18 48,24", skin2, 4)) + f'</g>{sh(limbd(100, 25, 17, 1.15), skin2, "scale", (-30, -24, 30, 110), 5, 5.5, sx=9)}</g>{sh(limbd(114, 42, 25, 1.12), skin2, "scale", (-48, -40, 48, 126), 6, 5.5, sx=15)}</g>')

    def head():
        jw = 14 + abs(sn(t * (7 if mode == "run" else 1.7))) * (30 if mode in ("run", "cling") else 10)
        h = f'<g transform="rotate({sn(t * 1.3) * 5 + lx * 7:.1f})">'
        for i, (a, b, q, r) in enumerate(((-58, -136, 34, -34), (-32, -156, 46, -16), (0, -164, 56, 0), (32, -156, 46, 16), (58, -136, 34, 34))): h += f'<path transform="translate({a},{b}) rotate({r})" d="M-17,14 Q-8,{-q * .5:.0f} 2,{-q} Q10,{-q * .4:.0f} 17,14Z" fill="{"#a84a2a" if i % 2 else skin2}" stroke-width="5"/>'
        # lower jaw + mouth
        h += sh(f"M-74,-52 Q-70,{jw:.0f} -30,{jw + 16:.0f} Q0,{jw + 24:.0f} 30,{jw + 16:.0f} Q70,{jw:.0f} 74,-52Z", BE, w=6, sx=8, extra=ln(f"M-40,{jw + 2:.0f} Q0,{jw + 14:.0f} 40,{jw + 2:.0f}", "#7a8048", 4))
        h += f'<path d="M-62,-46 Q0,-58 62,-46 Q56,{jw - 8:.0f} 0,{jw + 2:.0f} Q-56,{jw - 8:.0f} -62,-46Z" fill="#2a080c"/><path d="M-24,{jw - 8:.0f} Q-10,{jw * .4 - 26:.0f} 0,{jw * .4 - 18:.0f} Q10,{jw * .4 - 26:.0f} 24,{jw - 8:.0f}Z" fill="#b8404a" stroke-width="3"/>'
        h += teeth(((-44, jw - 14, .9), (-26, jw - 6, .9), (26, jw - 6, .9), (44, jw - 14, .9)), -17, NA)
        h += sh("M-88,-58 Q-108,-104 -78,-140 Q-44,-166 0,-166 Q44,-166 78,-140 Q108,-104 88,-58 Q66,-34 40,-42 Q20,-52 0,-50 Q-20,-52 -40,-42 Q-66,-34 -88,-58Z", skin, "scale", (-96, -166, 96, -40), 7, sx=12, sy=12, extra=f'<path d="M-30,-88 Q0,-104 30,-88 Q40,-60 34,-44 Q0,-60 -34,-44 Q-40,-60 -30,-88Z" fill="{tint(skin, .14)}"/>' + ln("M-26,-150 Q0,-136 26,-150 M-20,-134 Q0,-122 20,-134", skin2, 6))
        h += teeth(((-60, -46, 1.2), (-44, -44, .9), (-28, -48, .9), (-10, -51, .8), (10, -51, .8), (28, -48, .9), (44, -44, .9), (60, -46, 1.2)), 19, NA) + '<path d="M-20,-78 q8,-6 12,4 q-6,8 -12,-4Z M20,-78 q-8,-6 -12,4 q6,8 12,-4Z" fill="#14200e" stroke-width="3"/>'
        for e in (-44, 44): h += eye(e, -104, 25, eyec, look, bl, True, 16, .5)
        for g in (-1, 1): h += sh(f"M{-10 * g},-106 Q{-30 * g},-132 {-80 * g},-140 Q{-90 * g},-126 {-76 * g},-122 Q{-40 * g},-118 {-16 * g},-92Z", skin2, w=5, sx=3, sy=5)
        return h + '</g>'
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "head": return o + sh("M-156,184 Q-140,40 -96,8 Q-60,-14 0,-14 Q60,-14 96,8 Q140,40 156,184Z", skin2, "scale", (-150, -14, 150, 184), 8, sx=18, extra=f'<path d="M-52,10 Q0,-6 52,10 L62,190 H-62Z" fill="{BE}"/>' + ln("M-54,50 Q0,66 54,50 M-58,92 Q0,108 58,92 M-60,134 Q0,150 60,134", "#7a8048", 5)) + f'<g transform="translate(0,{sn(t * 2) * 5:.1f})">{head()}</g></g>'
    bob = sn(t * 2.0) * 4; al, el, ar, er = 14 + sn(t * 1.5) * 4, -10, -14 - sn(t * 1.5) * 4, 10; la = ra = lk = rk = 0.0
    if mode == "run":
        ph = t * 9.5; la, ra = sn(ph) * 34, -sn(ph) * 34; lk, rk = max(0, sn(ph + 1.3)) * 55, max(0, sn(ph + 1.3 + _m.pi)) * 55; bob = -abs(sn(ph)) * 30; al, el, ar, er = 70 + sn(ph) * 40, 45, -70 + sn(ph) * 40, -45
    elif mode == "cling": bob = sn(t * 17) * 5; al, el, ar, er = 68 + sn(t * 9) * 7, -62, -68 - sn(t * 9 + 1) * 7, 62; la, ra, lk, rk = 48, -48, -60, 60
    tw = sn(t * (4 if mode == "run" else 1.6)) * 50
    o += shadow(150) + f'<g transform="translate(0,{bob:.1f})"><path d="M10,-262 Q{190 + tw:.0f},-190 {224 + tw:.0f},-76 Q{250 + tw:.0f},-10 {338 + tw:.0f},-40 Q{276 + tw:.0f},52 {196 + tw:.0f},-16 Q{140 + tw * .5:.0f},-110 -10,-180Z" fill="{skin2}"/>' + ln(f"M40,-214 Q{160 + tw * .7:.0f},-150 {204 + tw:.0f},-50 Q{236 + tw:.0f},10 {290 + tw:.0f},-14", BE, 9, .6)
    for i in range(6): u = i / 5; a, b = 80 + u * 170 + tw * (.3 + u * .7), -246 + u * u * 190 + u * 20; o += f'<path d="M{a - 14:.0f},{b - 4:.0f} l22,-24 l8,34Z" fill="#a84a2a" stroke-width="4"/>'
    o += f'<g transform="translate(-42,-236)">{leg(la, lk)}</g><g transform="translate(42,-236)">{leg(ra, rk)}</g><g transform="translate(0,-230)">'
    pl = "".join(ln(f"M{-50 + i * 3},{-176 + i * 30} Q0,{-160 + i * 30} {50 - i * 3},{-176 + i * 30}", "#767c44", 5) for i in range(7))
    o += sh("M-62,14 Q-66,-60 -96,-130 Q-122,-190 -98,-218 Q-50,-246 0,-240 Q50,-246 98,-218 Q122,-190 96,-130 Q66,-60 62,14 Q0,40 -62,14Z", skin, "scale", (-110, -240, 110, 24), 9, sx=20, extra=f'<path d="M-46,-196 Q0,-220 46,-196 Q58,-90 34,10 Q0,26 -34,10 Q-58,-90 -46,-196Z" fill="{BE}" stroke="{skin2}" stroke-width="5"/>' + pl + ln("M0,-196 V-110", "#8e9454", 4))
    o += f'<g transform="translate(-90,-190)">{arm(al, el)}</g><g transform="translate(90,-190)">{arm(ar, er)}</g><g transform="translate(0,-226)">{head()}</g>'
    return o + '</g></g></g>'


# ------------------------------------------------------------------ desert ghoul
def ghoula(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), true=0.0, lift=0.0, robe="#7a2448", veil="#2a1840"):
    """Desert ghoul as a veiled woman, donkey hooves at (x, y), ~480 tall. mode: stand | beckon | flee. lift raises the hem; true shows the real face."""
    f = -1 if flip else 1; lx, ly = look; bl = .12 if (t % 3.9) < .12 else 1.0; bob = sn(t * 1.8) * 4; lean = sn(t * 1.1) * 2; al, el, ar, er = 16 + sn(t * 1.4) * 4, -14, -16 - sn(t * 1.4) * 4, 14; G = "#e0b448"; mon = true > .5
    if mode == "beckon": ar, er = -105 + sn(t * 2.2) * 6, -55 + sn(t * 5) * 34
    elif mode == "flee": al, el, ar, er = 140 + sn(t * 24) * 6, 30, -140 - sn(t * 23) * 6, -30; lean = -12 + sn(t * 30) * 2; bob = sn(t * 33) * 3
    skin = "#7f8c76" if mon else "#d8a878"; hm = -10 - 210 * cl(lift); sw = sn(t * 1.7) * 14

    def arm(a, e, th):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,90) rotate({e:.1f})"><g transform="translate(0,70)">{hand(skin, th, "#2a2420" if mon else None, 1.05, 6 if mon else 2)}</g>' + ln("M-13,72 Q0,78 13,72", INK, 9) + ln("M-13,72 Q0,78 13,72", G, 5)
                + sh("M-24,-6 Q-34,30 -42,74 Q-20,88 0,80 Q24,88 40,72 Q32,30 22,-6 Q0,-20 -24,-6Z", robe, w=5.5, sx=11, extra=folds(((-6, 0, -16, 84, 6), (10, 4, 16, 84, 5)), robe) + ln("M-44,64 Q-20,78 0,70 Q24,78 42,62", G, 7)) + '</g>'
                + sh("M-23,0 Q-22,-22 0,-22 Q22,-22 23,0 Q32,50 24,96 Q0,108 -24,96 Q-32,50 -23,0Z", robe, w=5.5, sx=10) + '</g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>' + shadow(130)
    for g in (-1, 1):
        o += f'<g transform="translate({g * 38},0) rotate({sn(t * 2.0 + g) * 3:.1f},0,-200)">' + sh(fur(((-24, -230), (24, -230), (22, -160), (16, -116), (30, -86), (20, -44), (-10, -44), (2, -86), (-16, -118), (-26, -170)), 7, 20, 61), "#6a5648", "fur", (-24, -230, 28, -50), 61, 5.5, sx=9) + sh("M-14,-48 L22,-48 Q32,-20 40,2 L-30,2 Q-20,-24 -14,-48Z", "#221c20", w=5, sx=7, extra=ln("M-22,-14 Q4,-6 34,-14 M-18,-30 Q4,-22 28,-30", "#5a5058", 3.5)) + ln("M-14,-48 Q4,-38 22,-48", "#c8b8a0", 8) + '</g>'
    o += f'<g transform="translate(0,{bob:.1f}) rotate({lean:.1f},0,-200)">'
    d = f"M-52,-334 Q-60,-220 {-116 + sw:.0f},{hm:.0f} Q{-56 + sw:.0f},{hm + 28:.0f} {sw:.0f},{hm + 4:.0f} Q{56 + sw:.0f},{hm - 20:.0f} {116 + sw:.0f},{hm:.0f} Q60,-220 52,-334 Q0,-350 -52,-334Z"
    em = "".join(f'<path d="M{-90 + i * 36 + sw * .9:.0f},{hm - 34 + (i % 2) * 4:.0f} l9,-12 l9,12 l-9,12Z" fill="{G}"/>' for i in range(6))
    o += sh(d, robe, sx=18, extra=folds(((-24, -300, -74 + sw, hm + 20, 10), (0, -240, -14 + sw, hm + 20, 11), (22, -300, 44 + sw, hm + 20, 11), (40, -260, 88 + sw, hm + 10, 8)), robe) + em + ln(f"M{-114 + sw:.0f},{hm - 10:.0f} Q{-56 + sw:.0f},{hm + 18:.0f} {sw:.0f},{hm - 6:.0f} Q{56 + sw:.0f},{hm - 30:.0f} {114 + sw:.0f},{hm - 10:.0f}", G, 9))
    o += ln("M-55,-252 Q0,-234 55,-252", INK, 24) + ln("M-55,-252 Q0,-234 55,-252", G, 15) + ln("M-50,-251 Q0,-235 50,-251", "#8a5a1a", 4) + "".join(f'<circle cx="{a}" cy="{-228 + abs(a) * -.12:.0f}" r="6.5" fill="{G}" stroke-width="3"/>' for a in (-40, -24, -8, 8, 24, 40))
    o += f'<g transform="translate(-48,-322)">{arm(al, el, -1)}</g><g transform="translate(0,-336) rotate({sn(t * .9) * 4 + lx * 6:.1f})">'
    o += sh(f"M-70,-30 Q-80,-144 0,-150 Q80,-144 70,-30 Q{98 + sw:.0f},50 {92 + sw * .6:.0f},124 Q66,96 46,116 Q40,60 40,20 L-40,20 Q-40,60 -46,116 Q-66,96 {-92 + sw * .6:.0f},124 Q{-98 + sw:.0f},50 -70,-30Z", veil, sx=12, extra=folds(((-60, -90, -70, 110, 7), (62, -90, 72, 110, 7)), veil) + ln("M-52,-110 Q-70,-40 -52,100 M52,-110 Q70,-40 52,100", G, 4, .8))
    o += f'<g transform="translate(0,-50) scale(1.06)">'
    if mon: o += gface(skin, t, look, bl, "glow", "#ffd23a", "fangs", .55 + .2 * sn(t * 3), "#1a1410", mean=26)
    else: o += gface(skin, t, look, bl, "live", "#6a3e18", "smile", brow="#17101a", lips="#9a2a34", hollow=False, mean=6)
    o += '</g>' + sh("M-54,-52 Q-52,-122 0,-122 Q52,-122 54,-52 Q40,-86 0,-88 Q-40,-86 -54,-52Z", "#17101a", w=5, dk=0, lt=0, extra=ln("M-38,-86 Q-20,-108 0,-110", "#4a3a54", 4))
    o += ln("M-50,-80 Q0,-108 50,-80", G, 4) + "".join(f'<circle cx="{a}" cy="{-91 + a * a * .009:.0f}" r="5" fill="{G}" stroke-width="2.5"/>' for a in (-36, -20, 20, 36)) + '<path d="M0,-106 l9,12 l-9,16 l-9,-16Z" fill="#c8303a" stroke-width="3"/>'
    return o + f'</g><g transform="translate(48,-322)">{arm(ar, er, 1)}</g></g></g>'


# ------------------------------------------------------------------ giant cats (Yule Cat, Kasha, Ozark Howler)
F_CAT = ((-134, 10), (-132, -60), (-96, -108), (-40, -128), (0, -124), (40, -128), (96, -108), (132, -60), (134, 10), (118, 56), (70, 92), (0, 108), (-70, 92), (-118, 56))


def _cathead2(t, look, meow, bl, c, c2, eyec, ear="#8a5a6a", horns=None, stripes=None, mean=8, slit=True, teeth_=False):
    """Front view of a huge cat head, ~280 wide, centred at the origin."""
    lx, ly = look; o = f'<g transform="rotate({sn(t * 1.2) * 5 + lx * 6:.1f})">'; tw = 10 if (t % 2.7) < .2 else 0
    if horns:
        for g in (-1, 1): o += f'<g transform="scale({g},1)">' + sh("M44,-104 Q70,-150 126,-168 Q184,-190 176,-262 Q230,-190 190,-134 Q160,-92 104,-70Z", horns, w=6, sx=6, sy=8, extra=ln("M70,-128 Q92,-112 100,-84 M96,-150 Q122,-132 130,-98 M126,-166 Q152,-146 162,-114 M152,-186 Q176,-168 190,-142 M170,-212 Q190,-198 204,-176", tint(horns, -.5), 5)) + '</g>'
    for g in (-1, 1):
        o += f'<g transform="translate({84 * g},-84) scale({g},1) rotate({tw})">' + sh(fur(((-46, 14), (-20, -50), (36, -112), (58, -40), (54, 46)), 9, 24, 71), c, "fur", (-40, -100, 56, 40), 71) + f'<path d="M-18,0 Q-2,-50 32,-86 Q42,-36 36,24Z" fill="{ear}" stroke-width="4"/>' + ln("M-10,6 Q8,-30 22,-54 M4,14 Q18,-14 30,-36 M20,20 Q26,0 32,-12", c2, 5) + '</g>'
    st = f'<path d="M-104,-60 Q-60,-86 -14,-34 Q0,-14 14,-34 Q60,-86 104,-60 Q104,10 60,20 Q20,20 0,0 Q-20,20 -60,20 Q-104,10 -104,-60Z" fill="{tint(c, -.4)}" opacity=".7"/>'
    if stripes: st += ln("M-34,-124 Q-24,-96 -30,-70 M0,-126 V-76 M34,-124 Q24,-96 30,-70 M-134,-20 Q-112,-14 -100,-22 M-134,14 Q-112,16 -98,6 M134,-20 Q112,-14 100,-22 M134,14 Q112,16 98,6", stripes, 12)
    jy = 8 + 70 * meow
    face = sh(fur(F_CAT, 17, 28, 72), c, "fur", (-130, -120, 130, 100), 72, 6.5, sx=18, sy=10, extra=st)
    o += face
    if meow > .05: o += f'<path d="M-52,44 Q-58,{70 + jy:.0f} 0,{84 + jy:.0f} Q58,{70 + jy:.0f} 52,44Z" fill="{c2}"/><path d="M-42,46 Q-46,{58 + jy:.0f} 0,{70 + jy:.0f} Q46,{58 + jy:.0f} 42,46Z" fill="#2c080e" stroke-width="5"/><path d="M-22,{62 + jy:.0f} Q0,{36 + jy * .8:.0f} 22,{62 + jy:.0f}Z" fill="#c2505c" {ND}/>' + teeth(((-26, 62 + jy * .93, 1.1), (26, 62 + jy * .93, 1.1), (-9, 67 + jy, .7), (9, 67 + jy, .7)), -20)
    o += sh(fur(((-66, 44), (-44, 18), (0, 14), (44, 18), (66, 44), (44, 70), (0, 62), (-44, 70)), 8, 20, 73), c2, "fur", (-60, 16, 60, 66), 73, 5, sx=6, sy=8, extra="".join(f'<circle cx="{a}" cy="{b}" r="3.6" fill="{tint(c2, -.6)}"/>' for a, b in ((-46, 40), (-34, 48), (-32, 36), (46, 40), (34, 48), (32, 36))))
    if meow > .05 or teeth_: o += teeth(((-26, 60, 1.6), (26, 60, 1.6), (-10, 60, .7), (10, 60, .7)), 25)
    for e in (-56, 56): o += eye(e, -26, 38, eyec, look, bl, slit, mean, .35, ry=.86)
    o += '<path d="M-24,16 Q0,6 24,16 Q18,34 0,40 Q-18,34 -24,16Z" fill="#b8687a" stroke-width="4.5"/>' + ln("M-12,18 q8,-3 14,-1", "#f0b4c0", 4) + ln("M0,40 V52" + ("" if meow > .05 else " M0,52 Q-18,70 -40,56 M0,52 Q18,70 40,56"), INK, 6)
    for g in (-1, 1):
        for k, dy in enumerate((-16, 4, 24)): o += f'<path d="M{g * 52},{41 + dy * .4:.0f} Q{g * 140},{26 + dy:.0f} {g * 218},{34 + dy * 2 + sn(t * 3 + k) * 6:.0f}" fill="none" stroke="#e8e4f0" stroke-width="3.6"/>'
    return o + '</g>'


def _bigpaw(c, s=1.0):
    return f'<g transform="scale({s})">' + "".join(f'<path d="M{a},16 q9,-1 15,13 q-13,4 -21,-3Z" fill="#e8dfc6" stroke-width="3"/>' for a in (4, 26, 48)) + sh(fur(((-30, -18), (0, -26), (32, -16), (58, 6), (54, 24), (10, 28), (-32, 24), (-38, 4)), 5, 18, 75), c, w=5.5, sx=8, sy=8) + ln("M8,8 q6,8 2,18 M30,6 q6,8 2,20", tint(c, -.7), 4.5) + '</g>'


def _catbody(x, y, s, t, mode, f, head, c, c2, dark, tailf=None, mane=None, stripes=None, hd=(220, -390, .95)):
    """Side body of a giant cat (walk | pounce) or the seated cat, with the given head."""
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "head": return o + f'<g transform="translate(0,{sn(t * 1.6) * 8:.1f})">{head}</g></g>'
    tl = sn(t * 2.2) * 40
    if mode == "sit":
        o += shadow(250, 22) + ("" if tailf else sh(f"M-80,-44 Q-280,-20 {-292 + tl:.0f},-190 Q{-306 + tl:.0f},-294 {-240 + tl:.0f},-312 Q{-196 + tl:.0f},-300 {-224 + tl:.0f},-250 Q{-236 + tl:.0f},-170 -190,-128 Q-140,-96 -60,-114Z", c, sx=10, extra="" if not stripes else ln(f"M{-300 + tl:.0f},-230 h70 M{-292 + tl:.0f},-180 h70 M-250,-110 l50,-30", stripes, 13)))
        o += sh(fur(((-160, 4), (-182, -80), (-140, -210), (-50, -300), (50, -320), (140, -270), (164, -150), (150, 4), (0, 14)), 20, 32, 77), c, "fur", (-170, -310, 160, 0), 77, 7, sx=26, extra=(ln("M-120,-220 Q-90,-190 -96,-150 M-150,-150 Q-116,-130 -120,-90 M-166,-84 Q-130,-70 -130,-36", stripes, 13) if stripes else "") + ln("M-70,0 Q-150,-20 -110,-130 Q-90,-170 -40,-180", tint(c, -.6), 6))
        o += sh(fur(((-30, -280), (50, -300), (126, -270), (110, -190), (50, -120), (-12, -190)), 20, 26, 78), c2, "fur", (-20, -290, 116, -140), 78, 5, sx=10)
        for px in (4, 100): o += f'<g transform="translate({px},0)">' + f'<g transform="translate(0,-164)">{sh(flimb(150, 38, 30, 10, 79), c, "fur", (-38, 0, 38, 150), 79, 6, sx=14)}</g>' + f'<g transform="translate(-4,-20)">{_bigpaw(c, 1.05)}</g></g>'
        return o + f'<g transform="translate(46,{-356 - sn(t * 1.8) * 4:.0f})">{head}</g></g>'
    pc = mode == "pounce"; ph = t * (8.0 if pc else 3.6); bob = -abs(sn(ph)) * (34 if pc else 9)

    def leg(px, off, q, sd):
        a = sn(ph + off) * (10 if pc else 16) + ((-52 if px > 0 else 46) if pc else 0); k = max(0, sn(ph + off + 1.6)) * 26
        return (f'<g transform="translate({px},-226) rotate({a:.1f})"><g transform="translate(0,110) rotate({k:.1f})"><g transform="translate(-2,90) rotate({-(a + k) * .5:.1f})">{_bigpaw(q)}</g>{sh(flimb(90, 32, 27, 9, sd), q, "furx", (-32, -10, 32, 90), sd, 6, sx=11)}</g>{sh(flimb(118, 52, 33, 13, sd + 1), q, "furx", (-50, -36, 50, 118), sd + 1, 6, sx=16, extra=ln("M-50,20 Q-20,30 10,16 M-46,60 Q-20,70 6,58", stripes, 12) if stripes else "")}</g>')
    o += shadow(270, 22) + f'<g transform="translate(0,{bob:.1f}) rotate({-8 if pc else 0})">'
    o += tailf(tl) if tailf else sh(f"M-170,-294 Q-340,-300 {-362 + tl:.0f},-440 Q{-370 + tl:.0f},-548 {-300 + tl:.0f},-552 Q{-262 + tl:.0f},-536 {-292 + tl:.0f},-490 Q{-312 + tl:.0f},-440 {-280 + tl * .6:.0f},-392 Q-240,-350 -160,-356Z", c, sx=10, extra=ln(f"M{-366 + tl:.0f},-480 h76 M{-362 + tl:.0f},-430 h76 M-320,-370 l44,-30 M-260,-330 l24,-40", stripes, 14) if stripes else "")
    o += leg(-150, _m.pi, dark, 81) + leg(110, _m.pi * 1.5, dark, 83)
    st = "".join(f"M{a},{b} Q{a + 22},{b + 50} {a + 4},{b + 100} " for a, b in ((-180, -380), (-120, -404), (-56, -410), (8, -414), (74, -416))) if stripes else ""
    o += sh(fur(((-232, -270), (-214, -350), (-130, -396), (-20, -392), (80, -410), (176, -384), (226, -300), (196, -214), (100, -186), (0, -196), (-110, -178), (-196, -200)), 19, 32, 85), c, "furx", (-230, -400, 220, -190), 85, 7, sx=10, sy=36, extra=ln(st, stripes, 15) if stripes else "")
    if mane: o += mane
    o += leg(-120, 0, c, 87) + leg(150, _m.pi * .5, c, 89)
    o += sh(fur(((110, -390), (190, -440), (270, -420), (290, -330), (240, -240), (160, -220), (110, -280)), 20, 28, 91), c, "furx", (110, -430, 280, -230), 91, 6, sx=8, sy=20)
    return o + f'<g transform="translate({hd[0]},{hd[1] + sn(ph) * 6:.0f}) scale({hd[2]})">{head}</g></g></g>'


def yulecat(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), meow=0.0, eyec="#ffd23a", **kw):
    """The giant black Yule Cat, side body with front-facing head, faces RIGHT, paws at (x, y), ~560 tall. mode: walk | sit | pounce | head."""
    c, c2 = kw.get("fur", "#2a2836"), kw.get("fur2", "#4c495e")
    return _catbody(x, y, s, t, mode, -1 if flip else 1, _cathead2(t, look, meow, .1 if (t % 3.6) < .13 else 1.0, c, c2, eyec), c, c2, "#1c1a26")


# ------------------------------------------------------------------ thunderbird
def thunderbird(x, y, s=1.0, t=0.0, mode="fly", flip=False, look=(1.0, 0.0), roar=0.0, hide="#6f6a4e", belly="#c4b27e", wingc="#8a5a44"):
    """Winged reptile, body centred on (x, y), ~1000 wide, faces RIGHT. mode: fly | rest (wings drooping, panting) | spread (wings flat, still)."""
    if mode == "fly": fl = sn(t * 4.2); bob = -fl * 26
    elif mode == "rest": fl = -.72 + sn(t * 2.6) * .07; bob = sn(t * 2.6) * 6
    else: fl = .12; bob = 0
    bl = .12 if (t % 3.1) < .13 else 1.0; f = -1 if flip else 1; dk = tint(hide, -.5); BN = "#e8e0c8"

    def wing(c, q, k):
        tx, ty = q * 520, -250 * k - 40; ex, ey = q * 230, -210 * k - 90; A = (q * 400, ty + 190); B = (q * 260, ey + 230); C = (q * 120, 40)
        d = (f"M{q * 30:.0f},-40 Q{ex * .6:.0f},{ey - 40:.0f} {ex:.0f},{ey:.0f} L{tx:.0f},{ty:.0f} Q{q * 430:.0f},{ty + 90:.0f} {A[0]:.0f},{A[1]:.0f} Q{q * 320:.0f},{ty + 130:.0f} {B[0]:.0f},{B[1]:.0f} Q{q * 180:.0f},{ey + 170:.0f} {C[0]:.0f},{C[1]} L{q * 20:.0f},40Z")
        w1 = tint(c, .22); w2 = tint(c, -.35)
        pan = (f'<path d="M{ex:.0f},{ey:.0f} L{tx:.0f},{ty:.0f} Q{q * 430:.0f},{ty + 90:.0f} {A[0]:.0f},{A[1]:.0f}Z" fill="{w1}" opacity=".5"/><path d="M{ex:.0f},{ey:.0f} L{B[0]:.0f},{B[1]:.0f} Q{q * 180:.0f},{ey + 170:.0f} {C[0]:.0f},{C[1]}Z" fill="{w2}" opacity=".45"/>'
               + "".join(ln(f"M{ex + (a[0] - ex) * u + q * 10:.0f},{ey + (a[1] - ey) * u:.0f} Q{ex + (b[0] - ex) * u * .9:.0f},{ey + (b[1] - ey) * u * .8:.0f} {ex + (b[0] - ex) * u:.0f},{ey + (b[1] - ey) * u:.0f}", w2, 4, .6) for a, b in (((tx, ty), A), (A, B), (B, C)) for u in (.35, .6, .82)))
        r = sh(d, c, w=7, sx=8 * q, sy=16, dk=.4, extra=pan)
        for a, b in (((ex, ey), A), ((ex, ey), B)):
            m = f"M{a[0]:.0f},{a[1]:.0f} Q{(a[0] + b[0]) / 2 + q * 16:.0f},{(a[1] + b[1]) / 2 - 8:.0f} {b[0]:.0f},{b[1]:.0f}"; r += ln(m, INK, 14) + ln(m, dk, 7)
        m = f"M{q * 30:.0f},-30 Q{ex * .6:.0f},{ey - 26:.0f} {ex:.0f},{ey:.0f} L{tx:.0f},{ty:.0f}"
        r += f'<path d="{m}" fill="none" stroke="{INK}" stroke-width="34"/><path d="{m}" fill="none" stroke="{hide}" stroke-width="22"/>' + ln(f"M{q * 40:.0f},-36 Q{ex * .6:.0f},{ey - 32:.0f} {ex:.0f},{ey - 5:.0f} L{tx * .97:.0f},{ty + (ey - ty) * .06 - 5:.0f}", tint(hide, .35), 5)
        return r + "".join(f'<path d="M{ex + q * a:.0f},{ey - 8:.0f} q{q * (2 + a * .3):.0f},-34 {q * (18 + a * .5):.0f},-46 q{q * 4:.0f},26 {q * -2:.0f},46Z" fill="{BN}" stroke-width="4"/>' for a in (-16, 4))
    o = f'<g transform="translate({x},{y + bob * s:.0f}) scale({f * s},{s})" {OUT}>' + wing(tint(wingc, -.35), -.9, fl * .9); tw = sn(t * 2.3) * 34
    o += sh(f"M-90,-40 Q-260,{-10 + tw:.0f} -360,{40 - tw:.0f} Q-430,{70 - tw:.0f} -470,{34 + tw:.0f} L-520,{-20 + tw:.0f} L-560,{50 + tw:.0f} L-490,{84 + tw:.0f} Q-430,{120 - tw:.0f} -340,{96 - tw:.0f} Q-230,{60 + tw:.0f} -90,70Z", hide, sy=14, sx=4, extra=ln("".join(f"M{-150 - i * 46},{10 + i * 8} q-8,22 2,44 " for i in range(6)), dk, 5))
    for lx in (-64, 44):
        o += f'<g transform="translate({lx},50) rotate({(sn(t * 3 + lx) * 8 + 14) if mode == "fly" else 0:.0f})">' + "".join(f'<path d="M{a},92 q{a * .5 - 4:.0f},14 {a * .8 - 2:.0f},36 q14,-10 14,-34Z" fill="{BN}" stroke-width="3.5"/>' for a in (-34, -8, 18)) + sh("M-22,-10 Q-26,40 -20,64 Q-44,84 -40,104 L-14,98 L0,108 L14,96 L36,102 Q38,80 8,62 Q22,30 24,-10Z", hide, "scale", (-40, 0, 40, 100), 5, 5.5, sx=9) + '</g>'
    for i in range(6): o += f'<path d="M{-128 + i * 44},{-44 - (22 if 0 < i < 5 else 0)} q4,-34 26,-46 q10,24 12,48Z" fill="{dk}" stroke-width="5"/>'
    o += sh("M-150,0 Q-140,-80 0,-84 Q110,-84 146,-10 Q150,70 40,96 Q-120,104 -150,0Z", hide, "scale", (-150, -84, 146, 96), 6, sx=14, sy=16, extra=f'<path d="M-140,40 Q0,96 146,20 L140,110 H-140Z" fill="{belly}"/>' + ln("M-90,62 q6,22 0,40 M-50,72 q6,20 0,36 M-8,76 q6,20 0,36 M34,72 q6,20 0,36 M76,60 q6,22 0,40", tint(belly, -.4), 5))
    jaw = max(roar, .15 + .12 * sn(t * 2.6)) if mode != "spread" else .2; lx, ly = look
    o += sh("M80,-40 Q170,-66 196,-146 L286,-106 Q244,20 104,64Z", hide, "scale", (80, -140, 280, 60), 7, sx=10, extra=f'<path d="M100,60 Q214,20 262,-92 L300,-90 Q260,60 110,90Z" fill="{belly}"/>')
    o += f'<g transform="translate(232,-120) rotate({sn(t * 1.7) * 5 + (8 if mode == "rest" else 0):.1f})"><path d="M6,2 L150,8 L{150 - jaw * 24:.0f},{20 + jaw * 74:.0f} L10,40Z" fill="#3a0c12"/><g transform="rotate({jaw * 30:.1f})"><path d="M20,18 Q80,{4 - jaw * 14:.0f} 140,20 Q80,34 20,30Z" fill="#c2505c" stroke-width="4"/>' + teeth(((60, 22, 1), (90, 24, .9), (118, 24, .9), (146, 24, .8), (172, 22, .8)), -20)
    o += sh("M-14,14 Q100,26 206,16 Q228,34 196,46 L30,66 Q-24,58 -14,14Z", belly, w=5.5, sx=4, sy=9, extra=ln("M30,46 Q90,46 150,38", tint(belly, -.4), 4)) + '</g>'
    for i, (a, b, L) in enumerate(((-34, -30, 74), (-22, -48, 104), (0, -58, 84))): o += f'<path d="M{a},{b + 16} Q{a - L * .5:.0f},{b - 6} {a - L},{b - 34 + sn(t * 3 + i) * 6:.0f} Q{a - L * .4:.0f},{b - 34} {a + 24},{b - 8}Z" fill="{("#a8482e", dk, "#a8482e")[i]}" stroke-width="5"/>'
    o += teeth(((66, 12, 1.1), (90, 14, .9), (112, 14, .9), (134, 14, .9), (156, 14, .8), (178, 14, .8), (202, 14, 1.3)), 24)
    o += sh("M-46,-4 Q-38,-74 30,-66 Q74,-60 96,-32 Q160,-34 220,-24 Q256,-8 232,16 Q150,8 96,20 Q30,36 -24,30Z", hide, "scale", (-46, -66, 240, 20), 8, sx=6, sy=12, extra=ln("M100,-20 Q150,-18 196,-10", dk, 5)) + '<path d="M208,-14 q10,-8 16,2 q-8,8 -16,-2Z" fill="#1a1010" stroke-width="3"/>'
    o += eye(32, -30, 25, "#ffd23a", look, bl, True, -14, .4) + sh("M-8,-58 Q30,-76 66,-46 Q50,-40 36,-48 Q12,-54 -4,-42Z", dk, w=5, sx=3, sy=4) + '</g>'
    return o + wing(wingc, .95 if mode != "spread" else 1.0, fl) + '</g>'


# ------------------------------------------------------------------ vetala
def vetala(x, y, s=1.0, t=0.0, mode="hang", flip=False, look=(1.0, 0.0), talk=0.0, alpha=.96):
    """Indian corpse spirit. hang: (x, y) is the branch it hooks its knees over (head ~330 below). sit: (x, y) is its seat. fly: (x, y) is its middle, streaking right."""
    skin, cloth, HR = "#7ecabb", "#d86a2a", "#dfe6e0"; dk = tint(skin, -.55); bl = .12 if (t % 2.9) < .13 else 1.0; mo = talk * (.35 + .65 * abs(sn(t * 8))); f = -1 if flip else 1

    def lm(px, py, a, e, l1=92, l2=86, hd=True, th=1):
        return (f'<g transform="translate({px},{py}) rotate({a:.1f})"><g transform="translate(0,{l1}) rotate({e:.1f})"><g transform="translate(0,{l2})">' + (hand(skin, th, "#2a3a34", 1.0, 7) if hd else sh("M-11,-8 Q-14,10 -6,14 L36,16 Q40,4 14,-6 L10,-10Z", skin, w=4.5, sx=5) + ln("M22,8 v7 M30,9 v6", dk, 2.5)) + '</g>'
                + sh(limbd(l2, 14, 10, 1.1), skin, w=5, sx=6, extra=ln(f"M-3,{l2 * .3:.0f} V{l2 * .8:.0f}", dk, 3, .6)) + '</g>' + sh(limbd(l1, 18, 12, 1.1), skin, w=5, sx=7) + f'<circle cy="{l1}" r="9" fill="{tint(skin, .15)}" {ND}/></g>')

    def head(up):
        w = sn(t * 2.2) * 18; L = "M-20,-90 Q-60,-20 -62,70 M20,-90 Q60,-20 62,70 M-40,-90 Q-90,-20 -84,60 M40,-90 Q90,-20 84,60"
        if up: h = sh(f"M-60,-80 Q-116,10 {-98 + w:.0f},124 L{-70 + w * .7:.0f},66 L{-52 + w:.0f},142 L{-24 + w * .5:.0f},60 L{-2 + w:.0f},136 L{24 + w * .5:.0f},60 L{50 + w:.0f},142 L{70 + w * .7:.0f},66 L{100 + w:.0f},122 Q116,0 60,-80Z", HR, w=5.5, extra=ln(L, tint(HR, -.35), 4))
        else: h = sh(f"M-62,-40 Q-92,-150 {-76 + w:.0f},-250 L{-46 + w * .6:.0f},-170 L{-26 + w:.0f},-276 L{0 + w * .5:.0f},-170 L{26 + w:.0f},-268 L{44 + w * .6:.0f},-166 L{78 + w:.0f},-236 Q94,-130 62,-40Z", HR, w=5.5, extra=ln(f"M-40,-70 Q-60,-150 {-56 + w:.0f},-210 M-10,-80 Q-20,-160 {-22 + w:.0f},-230 M20,-80 Q28,-160 {24 + w:.0f},-226 M44,-70 Q66,-140 {62 + w:.0f},-200", tint(HR, -.35), 4))
        for g in (-1, 1): h += f'<g transform="scale({g},1)">' + sh("M50,-46 Q84,-84 122,-88 Q108,-32 56,-6Z", skin, w=5, sx=4, extra='<path d="M58,-36 Q84,-64 108,-74 Q94,-38 62,-18Z" fill="#4a8a80"/>') + '<circle cx="66" cy="0" r="8" fill="none" stroke="#e0b040" stroke-width="5"/></g>'
        h += sh("M-62,-46 Q-64,-106 0,-108 Q64,-106 62,-46 Q62,-14 42,14 Q22,52 0,54 Q-22,52 -42,14 Q-62,-14 -62,-46Z", skin, sx=14, extra=f'<path d="M-64,-8 Q-34,2 -32,34 L-60,30Z M64,-8 Q34,2 32,34 L60,30Z" fill="{dk}" opacity=".55"/>' + ln("M-24,-84 Q0,-92 24,-84 M-20,-74 Q0,-80 20,-74", dk, 3.5, .7) + '<path d="M-5,-96 Q0,-66 5,-96Z" fill="#c8301a"/>')
        for ex in (-27, 27): h += eye(ex, -40, 22, "#e8482a", look, bl, True, 18, .55, ry=.85) + ln(f"M{ex - 14},-16 q14,8 28,0", dk, 3)
        h += ln("M-54,-68 Q-34,-80 -10,-58 M54,-68 Q34,-80 10,-58", HR, 9) + '<path d="M-7,-18 L-10,-2 Q0,6 10,-2 L7,-18" fill="none" stroke-width="4"/>'
        d = f"M-36,10 Q0,{22 + mo * 2:.0f} 36,10 Q26,{34 + mo * 24:.0f} 0,{36 + mo * 28:.0f} Q-26,{34 + mo * 24:.0f} -36,10Z"
        return h + f'<path d="{d}" fill="#2a0a10" stroke-width="5"/>' + teeth(((-24, 13, 1.1), (-12, 16, .7), (0, 17, .7), (12, 16, .7), (24, 13, 1.1)), 13) + (teeth(((-12, 33 + mo * 24, .8), (12, 33 + mo * 24, .8)), -10) if mo > .2 else "") + sh("M-34,-88 Q-40,-124 0,-126 Q40,-124 34,-88 Q0,-104 -34,-88Z", HR, w=4.5)

    def torso():
        ribs = "".join(f"M-5,{-130 + i * 19} Q-28,{-136 + i * 19} -38,{-118 + i * 19} M5,{-130 + i * 19} Q28,{-136 + i * 19} 38,{-118 + i * 19} " for i in range(4))
        return (sh("M-44,0 Q-40,-50 -50,-100 Q-62,-150 -40,-164 Q0,-180 40,-164 Q62,-150 50,-100 Q40,-50 44,0Z", skin, sx=14, extra=ln(ribs, dk, 5) + ln("M0,-140 V-60", dk, 4) + f'<ellipse cx="0" cy="-30" rx="24" ry="14" fill="{dk}" opacity=".45"/>')
                + "".join(f'<g transform="translate({a},{-150 + 24 - a * a * .013:.0f})"><circle r="9" fill="#efe6cc" stroke-width="3"/><circle cx="-3" cy="-1" r="2" fill="{INK}" {ND}/><circle cx="3" cy="-1" r="2" fill="{INK}" {ND}/></g>' for a in (-36, -18, 0, 18, 36))
                + sh("M-50,-20 H50 L66,62 L44,44 L30,84 L12,48 L-8,92 L-26,46 L-46,78 L-62,40Z", cloth, w=5.5, extra=folds(((-26, -14, -34, 80, 7), (6, -14, 6, 90, 7), (32, -14, 44, 70, 6)), cloth) + ln("M-52,-10 H54", "#f0c050", 8)))
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} opacity="{alpha}">'
    if mode == "hang":
        o += f'<g transform="rotate({sn(t * 1.6) * 8:.1f})">'
        for g in (-1, 1):
            m = f"M{g * 28},100 C{g * 28},-24 {g * 68},-58 {g * 74},30"; o += f'<path d="{m}" fill="none" stroke="{INK}" stroke-width="38"/><path d="{m}" fill="none" stroke="{skin}" stroke-width="27"/>' + ln(f"M{g * 34},90 C{g * 34},-16 {g * 68},-46 {g * 76},10", dk, 6, .6) + f'<g transform="translate({g * 74},32) scale({g},1)">' + sh("M-13,-8 Q-16,24 -8,44 Q10,54 16,40 Q18,10 13,-8Z", skin, w=5, sx=5) + '</g>'
        o += f'<g transform="translate(0,84) rotate(180)">{torso()}</g>' + lm(-46, 222, 14 + sn(t * 2.1) * 12, 10) + lm(46, 222, -14 - sn(t * 1.8) * 12, -10, th=-1) + f'<g transform="translate(0,270)">{head(False)}</g></g>'
    elif mode == "sit":
        o += f'<g transform="translate(0,{sn(t * 2.3) * 5:.1f})">' + lm(-30, -8, 30 + sn(t * 3) * 6, -40, 80, 74, False) + lm(30, -8, -34 - sn(t * 3 + 1) * 6, 40, 80, 74, False) + f'<g transform="rotate({8 + sn(t * 1.4) * 4:.1f})">{torso()}'
        o += lm(-48, -142, 40 + sn(t * 2) * 8, -86, 78, 72) + f'<g transform="translate(0,-196) rotate({sn(t * 1.9) * 9:.1f})">{head(True)}</g>' + lm(48, -142, -70 - sn(t * 2.6) * 18, -40 - sn(t * 3.1) * 14, 78, 72, th=-1) + '</g></g>'
    else:
        w = sn(t * 7); o += f'<g transform="translate(0,{w * 14:.0f})">' + "".join(ln(f"M{-110 - i * 20},{-50 + i * 34} q-90,{w * 20:.0f} -{200 - i * 20},0", "#bff4e8", 10, .5) for i in range(4))
        o += sh(f"M-40,-34 Q-150,{w * 40:.0f} -290,{-30 - w * 30:.0f} L-240,{6 - w * 20:.0f} L-280,{44 + w * 20:.0f} Q-150,{60 + w * 30:.0f} -40,44Z", cloth, extra=folds(((-50, -10, -250, -20 - w * 20, 8), (-50, 16, -240, 34, 8)), cloth))
        o += f'<g transform="translate(-40,0) rotate(78)">{torso()}{lm(-44, -140, 150 + w * 12, 12)}{lm(44, -140, -152 - w * 12, -12, th=-1)}</g><g transform="translate(166,-20) rotate({6 + w * 6:.1f})">{head(True)}</g></g>'
    return o + '</g>'


# ------------------------------------------------------------------ seal and seal skin
def sealskin(x, y, s=1.0, col="#4f525c", rot=0.0):
    """A limp, empty seal skin lying on the ground at (x, y)."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT}>' + sh("M-180,0 Q-250,-40 -262,0 Q-240,4 -262,30 Q-210,38 -180,10Z", col, w=6) + sh("M-190,0 Q-160,-70 -60,-60 Q-20,-96 40,-84 Q100,-84 130,-52 Q180,-110 230,-74 Q210,-48 176,-36 Q216,-20 200,10 Q150,40 60,30 Q-20,50 -90,36 Q-160,50 -190,0Z", col, "spot", (-190, -90, 210, 30), 9, 7, sx=10, sy=16, extra=folds(((-150, -30, -60, 30, 10), (-70, -56, 10, 30, 10), (30, -80, 80, 24, 11), (110, -50, 140, 20, 9)), col))
            + '<ellipse cx="150" cy="-22" rx="13" ry="7" fill="#0b0b10" stroke-width="3" transform="rotate(20 150 -22)"/><ellipse cx="182" cy="-12" rx="10" ry="6" fill="#0b0b10" stroke-width="3"/>' + ln("M196,2 q26,2 44,14 M190,10 q20,10 34,24", "#efe8dc", 3) + '</g>')


def seal(x, y, s=1.0, t=0.0, mode="swim", flip=False, look=(1.0, 0.0), up=1.0, col="#6c6f78", belly="#b4b4a8"):
    """Seal. swim: (x, y) is the water surface, up (0-1) raises the head. rock: (x, y) is a rock top. Faces right."""
    f = -1 if flip else 1; bl = .1 if (t % 3.3) < .14 else 1.0; lx, ly = look; wh = sn(t * 9) * 4; dk = tint(col, -.6)

    def head():
        h = sh("M-102,-10 Q-110,-112 0,-120 Q100,-118 108,-20 Q112,70 0,90 Q-106,74 -102,-10Z", col, "spot", (-100, -118, 40, 60), 11, 7, sx=16, sy=14)
        for ex, r in ((-10, 25), (60, 24)):
            h += f'<ellipse cx="{ex}" cy="-32" rx="{r * 1.3:.0f}" ry="{r * 1.35:.0f}" fill="{tint(col, .25)}" opacity=".6" {ND}/><ellipse cx="{ex}" cy="-32" rx="{r}" ry="{r * 1.08 * bl:.1f}" fill="#0b0a12" stroke-width="4"/>'
            if bl > .5: h += f'<ellipse cx="{ex + lx * 3:.0f}" cy="{-22 + ly * 3:.0f}" rx="{r * .62:.0f}" ry="{r * .4:.0f}" fill="#4a3a5a" {ND}/><circle cx="{ex + lx * 6 - 7:.0f}" cy="{-43 + ly * 5:.0f}" r="7.5" fill="#fff" {ND}/><circle cx="{ex + lx * 6 + 7:.0f}" cy="{-29 + ly * 5:.0f}" r="3.5" fill="#fff" {ND}/>'
        h += ln("M-34,-70 q20,-14 42,-4 M46,-72 q20,-12 38,4", dk, 5)
        h += sh("M34,14 Q-24,4 -26,40 Q-20,76 30,68 Q48,74 66,64 Q112,66 108,30 Q100,2 62,14Z", belly, w=5.5, sx=8, sy=9, extra="".join(f'<circle cx="{a}" cy="{b}" r="4" fill="{tint(belly, -.55)}"/>' for a, b in ((-6, 32), (6, 44), (12, 28), (88, 28), (80, 42), (96, 40))))
        h += '<path d="M24,-2 Q50,-14 76,-2 Q74,16 50,24 Q26,16 24,-2Z" fill="#15151b" stroke-width="4"/>' + ln("M36,0 q10,-5 18,-2", "#8a8a98", 4) + ln(f"M50,24 V42 Q34,60 12,50 M50,42 Q66,{60 + sn(t * 1.3) * 2:.0f} 84,48", INK, 5)
        for k in (-1, 0, 1): h += f'<path d="M-8,{36 + k * 9} q-60,{k * 16 + wh:.0f} -104,{k * 28 + wh * 2:.0f} M92,{34 + k * 9} q50,{k * 16 + wh:.0f} 92,{k * 28 + wh * 2:.0f}" fill="none" stroke="#efe8dc" stroke-width="3.6"/>'
        return h
    flip_ = lambda L=130: sh(f"M-6,-14 Q-34,{L * .5:.0f} -10,{L * .92:.0f} L0,{L * .84:.0f} L10,{L} L20,{L * .84:.0f} L34,{L * .9:.0f} Q56,{L * .4:.0f} 32,-10Z", tint(col, -.12), w=6, sx=9, extra=ln(f"M4,{L * .3:.0f} L4,{L * .8:.0f} M20,{L * .3:.0f} L20,{L * .8:.0f}", dk, 4))
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "swim":
        hy = -60 - 150 * up + sn(t * 1.6) * 9
        o += sh(f"M-330,60 Q-250,-44 -130,-34 Q-96,{hy + 40:.0f} -40,{hy + 40:.0f} L50,{hy + 70:.0f} Q80,60 70,200 L-330,200Z", col, "spot", (-320, -40, 60, 200), 12, 7, sx=16, extra=f'<path d="M40,{hy + 60:.0f} Q0,40 20,210 H120 V{hy + 60:.0f}Z" fill="{belly}" opacity=".8"/>') + f'<g transform="translate(0,{hy:.0f}) rotate({sn(t * .9) * 6 + lx * 5:.1f})">{head()}</g><g transform="translate(-60,{hy + 140:.0f}) rotate({-40 + sn(t * 3.2) * 28:.0f})">{flip_()}</g>'
    else:
        o += f'<g transform="translate(0,{sn(t * 1.8) * 2:.1f})"><g transform="translate(-312,-34) rotate({sn(t * 2.4) * 16:.1f})">' + sh("M10,-20 Q-70,-66 -134,-34 Q-100,-10 -110,0 Q-104,14 -134,40 Q-60,50 10,30Z", col, w=6, sx=5, extra=ln("M-20,-10 L-110,-26 M-20,14 L-108,28", dk, 4)) + '</g>'
        o += sh("M-336,-14 Q-300,-170 -120,-152 Q0,-166 40,-240 L150,-180 Q150,-30 90,0 Q-100,14 -300,2 Q-340,4 -336,-14Z", col, "spot", (-330, -170, 100, 0), 13, 7, sx=14, sy=22, extra=f'<path d="M150,-200 Q90,-60 -200,-22 V20 H170Z" fill="{belly}" opacity=".85"/>') + f'<g transform="translate(100,-190) rotate({sn(t * .8) * 8 + lx * 6:.1f})">{head()}</g><g transform="translate(-20,-60) rotate({20 + sn(t * 2.6) * 24:.0f})">{flip_(108)}</g></g>'
    return o + '</g>'


# ------------------------------------------------------------------ hidebehind
def hidebehind(x, y, s=1.0, t=0.0, mode="stalk", flip=False, look=(1.0, 0.0), col="#58564a", glow_col="#e8f2c8"):
    """Lanky bark-skinned woodland creature (~520 tall), very long arms, pale glowing eyes, no mouth. Feet at (x, y). mode: stalk | peek | freeze | run. Faces right."""
    f = -1 if flip else 1; ph = t * (3.6 if mode == "stalk" else 8.0 if mode == "run" else 0); bob = lean = la = ra = lk = rk = hx = hy = 0.0; hr = sn(t * .8) * 3
    a1, e1, a2, e2 = 8 + sn(t * 1.3) * 3, -10, -8 - sn(t * 1.3) * 3, -10; st = mode == "stalk"
    if mode in ("stalk", "run"):
        am = 24 if st else 40; la, ra = sn(ph) * am, -sn(ph) * am; lk, rk = max(0, sn(ph + 1.3)) * 40, max(0, sn(ph + 1.3 + _m.pi)) * 40; bob = -abs(sn(ph)) * (9 if st else 16); lean = 16 if st else 28; a1, a2 = -sn(ph) * am * 1.2 + 10, sn(ph) * am * 1.2 - 10; e1 = e2 = -16 if st else -60; hx = 22; hr = 10
    elif mode == "peek": sw = sn(t * 1.1); lean = sw * 8; hx = 26 + 26 * sw; hy = 4; hr = 14 * sw; a1, e1 = -18 + sn(t * 1.7) * 5, -30
    else: hr = 0
    bl = .15 if (t % 4.1) < .14 else 1.0; dk, MO = tint(col, -.5), "#5d7d4a"
    moss = lambda a, b, r: f'<path transform="translate({a},{b}) scale({r})" d="M-10,-4 Q-6,-12 2,-9 Q12,-10 11,-1 Q10,8 6,5 L4,14 L0,6 L-5,12 L-6,5 Q-13,4 -10,-4Z" fill="{MO}" stroke-width="3"/>'

    def arm(a, e, sd):
        fg = "".join(f'<g transform="translate({q * .4:.0f},8) rotate({-q})"><path d="M-6,-4 Q-9,24 -4,34 Q-8,50 0,72 Q5,50 4,34 Q9,20 6,-4Z" fill="{col}" stroke-width="4"/>' + ln("M-4,32 h7", dk, 3) + '</g>' for q in (-24, -6, 13, 30))
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,150) rotate({e:.1f})"><g transform="translate(0,156)">{fg}</g>{sh(limbd(158, 14, 11, 1.2), col, "bark", (-14, 0, 14, 158), sd, 5.5, sx=6)}<path d="M-13,60 L-34,40 L-12,78Z" fill="{col}" stroke-width="4"/></g>{sh(limbd(152, 19, 12, 1.05), col, "bark", (-18, 0, 18, 152), sd + 1, 5.5, sx=8)}{moss(-6, 44, 1.2)}</g>')

    def leg(a, k, sd):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,135) rotate({k:.1f})">{sh("M-13,-20 L13,-20 Q16,96 24,108 Q50,118 66,136 L36,130 L44,142 L14,132 L8,142 L-2,132 L-26,140 Q-12,112 -13,-20Z", col, "bark", (-14, 0, 20, 124), sd, 5.5, sx=7)}</g>{sh(limbd(138, 21, 14, 1.05), col, "bark", (-20, 0, 20, 138), sd + 1, 5.5, sx=9)}</g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>' + shadow(90, 13) + f'<g transform="translate(0,{bob:.1f})"><g transform="translate(-14,-262)">{leg(la, lk, 21)}</g><g transform="translate(14,-262)">{leg(ra, rk, 23)}</g><g transform="translate(0,-262) rotate({lean:.1f})"><g transform="translate(-10,-168)">{arm(a1, e1, 25)}</g>'
    o += sh("M-30,12 Q-26,-60 -40,-120 Q-46,-176 -16,-190 L22,-190 Q50,-176 42,-120 Q28,-60 32,12 Q0,24 -30,12Z", col, "bark", (-40, -190, 40, 10), 27, sx=14, extra=f'<path d="M-14,-96 Q0,-122 14,-96 Q18,-70 0,-58 Q-18,-70 -14,-96Z" fill="{dk}"/><path d="M-7,-92 Q0,-106 7,-92 Q9,-76 0,-70 Q-9,-76 -7,-92Z" fill="#15140f"/>') + moss(-20, -148, 1.8) + moss(16, -20, 1.6)
    o += f'<g transform="translate(0,-176)">' + f'<g transform="translate(2,-34)">{sh(limbd(40, 13, 12), col)}</g>' + f'<g transform="translate({hx:.1f},{-34 + hy:.1f}) rotate({hr:.1f})">'
    tw = "M-20,-80 Q-24,-110 -44,-146 M-28,-112 L-58,-122 M-16,-86 Q-12,-116 -2,-138 M14,-84 Q24,-120 34,-156 M24,-116 L52,-134 M20,-84 Q34,-104 50,-108"
    o += f'<path d="{tw}" fill="none" stroke-width="16"/><path d="{tw}" fill="none" stroke="{col}" stroke-width="8"/>'
    o += sh("M-40,-6 Q-46,-60 -26,-92 L-12,-84 L4,-100 L16,-84 L34,-90 Q50,-56 42,-4 Q30,20 20,44 L8,30 L-2,52 L-12,30 L-24,40 Q-32,16 -40,-6Z", col, "bark", (-42, -92, 44, 40), 29, sx=13, extra=ln("M-20,2 Q2,-10 24,2 M-14,16 Q2,8 18,16", dk, 4))
    for ex in (-13, 21):
        o += f'<ellipse cx="{ex}" cy="-42" rx="17" ry="22" fill="#0c0e08" stroke="{dk}" stroke-width="5"/>'
        if bl > .5: gx, gy = ex + look[0] * 4, -42 + look[1] * 4; o += f'<circle cx="{gx:.0f}" cy="{gy:.0f}" r="26" fill="{glow_col}" opacity=".16" {ND}/><ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="10.5" ry="13" fill="{glow_col}" {ND}/><ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="5" ry="7" fill="#fffff0" {ND}/>'
        else: o += ln(f"M{ex - 9},-42 h18", glow_col, 4)
    o += ln("M-34,-66 L-6,-58 M42,-66 L14,-58", dk, 7) + moss(-28, -78, 1.5) + moss(32, -70, 1.2)
    return o + f'</g></g><g transform="translate(12,-168)">{arm(a2, e2, 31)}</g></g></g></g>'


# ------------------------------------------------------------------ domovoi
def domovoi(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1.0, 0.0), shirt="#a8442c", beard="#c9c8c0", skin="#d9a98a"):
    """Small shaggy Slavic house spirit (~260 tall), huge beard, bast shoes. Feet at (x, y). mode: stand | walk | wave | eat | angry. Faces right."""
    f = -1 if flip else 1; ph = t * 4.5; bob = sn(t * 1.8) * 2; lean = la = ra = lk = rk = mo = 0.0; al, el, ar, er = 14 + sn(t * 1.5) * 3, -12, -14 - sn(t * 1.5) * 3, 12; hr = sn(t * .9) * 4 + look[0] * 4; it = None
    if mode == "walk": la, ra = sn(ph) * 24, -sn(ph) * 24; lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 1.3 + _m.pi)) * 30; bob = -abs(sn(ph)) * 6; lean = 6; al, ar = -sn(ph) * 20, sn(ph) * 20
    elif mode == "wave": ar, er = -150 + sn(t * 4) * 8, -25 + sn(t * 9) * 22
    elif mode == "eat": k = .5 + .5 * sn(t * 2.2); ar, er = -40 - 80 * k, -60 - 40 * k; al, el = -20, -30; mo = abs(sn(t * 7)) * .8 if k > .6 else 0; it = "bread"
    elif mode == "angry": bob = -abs(sn(t * 7)) * 16; ar, er = -130 + sn(t * 12) * 18, -50; al, el = 50 + sn(t * 11) * 14, 30; la, ra = sn(t * 7) * 10, -sn(t * 7) * 10; mo = .7; hr = sn(t * 10) * 6; lean = 4
    bl = .12 if (t % 3.3) < .12 else 1.0; BD = tint(beard, -.4); EM = "#f0dca0"

    def arm(a, e, bread, th):
        g = ""
        if bread: g = f'<g transform="translate(0,24) rotate({-(a + e + lean):.1f})">' + sh("M-24,-6 Q-22,-34 14,-34 Q50,-34 50,-6 Q48,14 14,14 Q-22,14 -24,-6Z", "#c98a45", w=5, sx=6, extra=ln("M-6,-26 q8,10 2,22 M12,-30 q8,12 2,26 M30,-28 q8,10 2,24", "#f0c884", 5)) + '</g>'
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,60) rotate({e:.1f})"><g transform="translate(0,50)">{g}{hand(skin, th, None, .72, 3)}</g>' + sh("M-15,-6 L-19,46 Q0,56 19,46 L14,-6 Q0,-16 -15,-6Z", shirt, w=5, sx=6, extra=ln("M-20,38 Q0,48 20,38", EM, 8) + ln("M-14,41 l5,-5 l5,8 l5,-7 l5,6 l6,-6", "#8a2a1a", 2.5)) + '</g>' + sh(limbd(62, 18, 14, 1.1), shirt, w=5, sx=7) + '</g>')

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,50) rotate({k:.1f})">' + sh("M-13,-8 L13,-8 L14,42 L-13,42Z", "#e0d6b8", w=5, sx=5, extra=ln("M-14,2 L14,16 M14,2 L-14,16 M-14,20 L14,34 M14,20 L-14,34", "#7a5a34", 4)) + sh("M-18,38 Q-22,58 -4,58 L30,58 Q46,52 36,42 Q24,34 12,38Z", "#a8803e", w=5, sx=5, extra=ln("M-8,40 l10,16 M6,40 l10,16 M20,42 l8,12 M4,40 l-12,16 M18,40 l-10,16 M30,44 l-8,12", "#6a4a1c", 2.6)) + f'</g>{sh(limbd(52, 17, 14, 1.1), "#4a4252", w=5, sx=7)}</g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>' + shadow(62, 10) + f'<g transform="translate(0,{bob:.1f})"><g transform="translate(-16,-108)">{leg(la, lk)}</g><g transform="translate(16,-108)">{leg(ra, rk)}</g><g transform="translate(0,-100) rotate({lean:.1f})"><g transform="translate(-36,-96)">{arm(al, el, False, -1)}</g>'
    o += sh("M-48,16 Q-58,-60 -32,-112 L32,-112 Q58,-60 48,16 Q0,28 -48,16Z", shirt, w=5.5, sx=12, extra=folds(((-34, -80, -30, 20, 6), (34, -80, 26, 20, 6)), shirt) + ln("M-50,10 Q0,22 50,10", EM, 9) + ln("M-52,-14 Q0,-4 52,-14", "#5a3a20", 9))
    o += f'<g transform="translate(0,-112) rotate({hr:.1f})">'
    bw = sn(t * 2) * 5
    o += sh(fur(((-50, -20), (-56, -60), (-34, -92), (0, -102), (34, -92), (56, -60), (50, -20), (30, 0), (-30, 0)), 11, 20, 41), beard, w=5.5, extra=ln("M-46,-40 q-4,-20 6,-36 M46,-40 q4,-20 -6,-36 M-16,-94 q-10,8 -16,20 M14,-94 q12,6 18,20", BD, 4))
    for g in (-1, 1): o += f'<path d="M{g * 42},-38 Q{g * 62},-50 {g * 60},-30 Q{g * 56},-14 {g * 42},-20Z" fill="{skin}" stroke-width="4.5"/>'
    o += sh("M-42,-26 Q-44,-70 0,-72 Q44,-70 42,-26 Q36,14 0,16 Q-36,14 -42,-26Z", skin, w=5, sx=9, extra='<ellipse cx="-27" cy="-14" rx="12" ry="8" fill="#d0504a" opacity=".45"/><ellipse cx="27" cy="-14" rx="12" ry="8" fill="#d0504a" opacity=".45"/>' + ln("M-20,-60 Q0,-66 20,-60", tint(skin, -.4), 3))
    for ex in (-18, 18): o += eye(ex, -34, 12.5, "#4a7a9a", look, bl, False, 14 if mode == "angry" else -4, 0, white=True, ry=.85)
    o += sh(fur(((-46, -22), (-30, -10), (0, -6), (30, -10), (46, -22), (56, 20), (44, 74), (14 + int(bw), 120), (-8 + int(bw), 124), (-42, 76), (-56, 20)), 9, 20, 43), beard, w=5.5, sx=12, extra=ln("M-34,14 q0,40 14,70 M-14,30 q2,44 10,76 M14,30 q2,40 -4,76 M34,14 q2,36 -12,66 M-46,20 q2,24 10,40 M46,20 q-2,24 -10,40", BD, 4.5) + ln("M-24,24 q2,34 12,60 M24,24 q2,30 -8,56", tint(beard, .5), 4))
    o += f'<path d="M-15,6 Q0,1 15,6 Q12,{12 + 16 * mo:.0f} 0,{13 + 17 * mo:.0f} Q-12,{12 + 16 * mo:.0f} -15,6Z" fill="#4a1418" stroke-width="3.5"/>'
    for g in (-1, 1): o += f'<path d="M0,-6 Q{g * 20},-14 {g * 40},4 Q{g * 48},14 {g * 56},6 Q{g * 48},28 {g * 28},20 Q{g * 10},14 0,2Z" fill="{tint(beard, .2)}" stroke-width="4"/><path d="M{g * 4},-44 Q{g * 16},{-60 if mode != "angry" else -52} {g * 40},{-54 if mode != "angry" else -66} Q{g * 36},-44 {g * 24},-46 Q{g * 12},-44 {g * 5},{-38 if mode != "angry" else -34}Z" fill="{beard}" stroke-width="4"/>'
    o += sh("M-9,-30 Q-18,-12 -10,-5 Q0,1 11,-5 Q18,-12 9,-30Z", tint(skin, -.1), w=4, sx=5, extra='<ellipse cx="0" cy="-10" rx="12" ry="7" fill="#d0504a" opacity=".45"/>') + '</g>'
    return o + f'</g><g transform="translate(36,-196)">{arm(ar, er, it, 1)}</g></g></g>'


# ------------------------------------------------------------------ fire helpers
def halo(x, y, r, c, op=.35): return f'<g {ND}>{glow(x, y, r * 1.1, c, min(1, op * 1.1))}</g>'


def flame(x, y, s, t, ph=0.0, cols=("#d8401a", "#f58a22", "#ffd04a", "#fff2b0"), rot=0.0):
    """Layered licking flame standing on (x, y), about 130 tall at s=1."""
    o = f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({s:.2f})">'
    for i, c in enumerate(cols):
        q = 1 - i * .23; a, b, e = (sn(t * (9 + i) + ph + k * 2.1 + i) * 11 for k in range(3))
        o += f'<path d="M{-40 * q:.0f},0 Q{-58 * q:.0f},{-44 * q:.0f} {-34 * q + a:.0f},{-88 * q:.0f} Q{-26 * q:.0f},{-60 * q:.0f} {-12 * q:.0f},{-62 * q:.0f} Q{-20 * q + b:.0f},{-104 * q:.0f} {8 * q + b * 1.4:.0f},{-142 * q:.0f} Q{6 * q:.0f},{-96 * q:.0f} {22 * q:.0f},{-70 * q:.0f} Q{34 * q:.0f},{-82 * q:.0f} {40 * q + e:.0f},{-104 * q:.0f} Q{60 * q:.0f},{-44 * q:.0f} {40 * q:.0f},0 Q0,{18 * q:.0f} {-40 * q:.0f},0Z" fill="{c}" stroke="{INK}" stroke-width="{5 if i == 0 else 0}"/>'
    return o + '</g>'


# ------------------------------------------------------------------ Blackbeard
def blackbeard(x, y, s=1.0, t=0.0, mode="stand", flip=False, head=True, ghost=False, look=(1.0, 0.0), orb=False, alpha=1.0):
    """Blackbeard, ~450 tall, feet at (x, y). mode: stand | fight | swim (lies flat, (x, y) is the hip) | search | call. head=False: headless (orb: pale light instead). ghost: pale blue. Faces right."""
    f = -1 if flip else 1; coat, pants, skin, HT, GO, BR, SHI = ("#3c5080", "#26324f", "#a9c8d8", "#22304e", "#9fc0d8", "#1c2840", "#c4d8e6") if ghost else ("#7c2228", "#262a38", "#d6a888", "#1c1d24", "#d8a83a", "#17161d", "#e8e0cc")
    ph = t * (3 if mode == "search" else 5); bob = lean = la = ra = lk = rk = lau = 0.0; al, el, ar, er = 12 + sn(t * 1.4) * 3, -12, -12 - sn(t * 1.4) * 3, 12; hr = sn(t * .9) * 3 + look[0] * 3; it = False
    if mode == "stand": bob = sn(t * 1.6) * 3; lau = max(0.0, sn(t * 2.2)) ** 2; hr = -10 * lau; lean = -4 * lau; ar, er = -30 - 20 * lau, -50; it = True
    elif mode == "fight": k = sn(t * 4.2); lean = 8 + 6 * k; bob = -abs(k) * 6; ar, er = -70 + 110 * k, -20 + 20 * k; it = True; al, el = 40 - 20 * k, -30; la, ra = 24, -18
    elif mode == "search": la, ra = sn(ph) * 20, -sn(ph) * 20; lk, rk = max(0, sn(ph + 1.3)) * 28, max(0, sn(ph + 1.3 + _m.pi)) * 28; bob = -abs(sn(ph)) * 6; lean = 6; al, el = -84 + sn(t * 2) * 6, -10; ar, er = -92 + sn(t * 2 + 1) * 6, -8
    elif mode == "call": bob = sn(t * 1.6) * 2; ar, er = -150 + sn(t * 3) * 8, -20 + sn(t * 6) * 14
    bl = .12 if (t % 3.5) < .12 else 1.0

    def arm(a, e, sw, th=1):
        g = ""
        if sw: g = '<g transform="translate(0,20) rotate(-90)">' + sh("M-9,4 Q-14,90 8,184 Q14,120 9,4Z", "#ccd6e4", w=5, sx=5, extra=ln("M-2,14 Q-6,90 5,160", "#fff", 3)) + f'<path d="M-30,-4 Q0,-16 30,-4 Q34,8 24,10 H-24 Q-34,8 -30,-4Z" fill="{GO}" stroke-width="4.5"/><rect x="-6" y="-34" width="12" height="30" rx="4" fill="#5a3a24" stroke-width="4"/><path d="M-22,2 Q-34,-30 0,-36" fill="none" stroke="{INK}" stroke-width="10"/><path d="M-22,2 Q-34,-30 0,-36" fill="none" stroke="{GO}" stroke-width="5"/></g>'
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,66) rotate({e:.1f})"><g transform="translate(0,54)">{g}{hand(skin, th, None, .8)}</g><path d="M-15,44 L-17,58 L-6,54 L2,60 L10,54 L18,58 L15,44Z" fill="{SHI}" stroke-width="3.5"/>' + sh("M-16,-6 L-21,48 Q0,58 21,48 L15,-6 Q0,-16 -16,-6Z", coat, w=5.5, sx=7, extra=f'<path d="M-24,28 Q0,38 24,28 V60 H-24Z" fill="{tint(coat, -.3)}"/>' + ln("M-22,28 Q0,38 22,28", GO, 5)) + "".join(f'<circle cx="{q}" cy="42" r="3" fill="{GO}" stroke-width="1.5"/>' for q in (-9, 2, 12)) + f'</g>{sh(limbd(70, 20, 15, 1.1), coat, w=5.5, sx=8)}</g>')

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,72) rotate({k:.1f})">' + sh("M-18,-4 L18,-4 L16,54 Q40,58 46,74 Q46,84 38,84 L-18,84 Q-22,40 -18,-4Z", "#2a211e" if not ghost else BR, w=5.5, sx=8, extra=ln("M-14,76 H44", "#6a5648", 4)) + sh("M-24,-14 L24,-14 L21,12 Q0,20 -21,12Z", "#4a3830" if not ghost else HT, w=5, sx=7) + f'<rect x="8" y="52" width="16" height="12" rx="2" fill="{GO}" stroke-width="3" transform="rotate(12 16 58)"/></g>{sh(limbd(76, 20, 16, 1.05), pants, w=5.5, sx=9)}</g>')

    def hd():
        o = f'<g transform="rotate({hr:.1f})">' + sh("M-40,-20 Q-58,10 -46,48 L-36,36 L-30,54 L30,54 L36,36 L46,48 Q58,10 40,-20Z", BR, w=5)
        o += f'<g transform="translate(0,-26) scale(.86)">' + gface(skin, t, look, bl, "live", "#6a3a1a" if not ghost else "#e8fbff", "line", 0, BR, hollow=False, mean=20, blush=not ghost) + '</g>'
        w = sn(t * 2.4) * 4
        o += sh(fur(((-38, -18), (-24, -4), (0, -8), (24, -4), (38, -18), (52, 28), (36, 74), (10 + int(w), 104), (-12 + int(w), 104), (-38, 74), (-52, 28)), 8, 19, 51), BR, w=5.5, sx=9, lt=.45, extra=ln("M-32,20 q0,34 12,58 M-12,34 q2,34 8,60 M14,34 q2,32 -2,58 M32,20 q2,30 -10,56", tint(BR, .28), 4))
        o += f'<path d="M-20,8 Q0,2 20,8 Q18,{14 + 20 * lau:.0f} 0,{16 + 24 * lau:.0f} Q-18,{14 + 20 * lau:.0f} -20,8Z" fill="#4a0e12" stroke-width="4"/><path d="M-14,7 Q0,3 14,7 L12,13 Q0,10 -12,13Z" fill="#efe6c8" stroke-width="2"/><path d="M4,10 h7 v-6 h-7Z" fill="{GO}" {ND}/>'
        for g in (-1, 1):
            o += f'<path d="M0,-4 Q{g * 20},-12 {g * 34},4 Q{g * 42},14 {g * 52},4 Q{g * 48},24 {g * 28},18 Q{g * 10},12 0,4Z" fill="{tint(BR, .1)}" stroke-width="4"/>'
            o += ln(f"M{g * 34},16 Q{g * 40},40 {g * 34},58", INK, 11) + ln(f"M{g * 34},16 Q{g * 40},40 {g * 34},58", tint(BR, .2), 5) + f'<path d="M{g * 34 - 7},36 h14 M{g * 33 - 7},52 h14" stroke="#c8303a" stroke-width="5"/>'
            fx, fy = g * 56, -24; o += ln(f"M{g * 42},-44 Q{g * 54},-40 {fx},{fy}", INK, 8) + ln(f"M{g * 42},-44 Q{g * 54},-40 {fx},{fy}", "#b8a070", 4) + halo(fx, fy, 26 + sn(t * 13 + g) * 3, "#ff9a2a" if not ghost else "#bfe8ff", .7) + f'<circle cx="{fx}" cy="{fy}" r="6" fill="{"#ffd25a" if not ghost else "#eaffff"}" {ND}/>'
            for i in range(4): u = ((t * .5 + i * .25 + (g > 0) * .1) % 1); o += f'<circle cx="{fx + sn(t * 2 + i * 2) * 8 + g * u * 14:.0f}" cy="{fy - 8 - u * 90:.0f}" r="{4 + u * 13:.0f}" fill="#a4a8b4" opacity="{.42 * (1 - u):.2f}" {ND}/>'
        o += sh("M-46,-62 Q-44,-116 0,-120 Q44,-116 46,-62Z", HT, w=5.5, sx=10) + sh("M-84,-74 Q-60,-112 -34,-92 Q0,-74 34,-92 Q60,-112 84,-74 Q60,-46 0,-60 Q-60,-46 -84,-74Z", HT, w=5.5, sx=5, sy=7, extra=ln("M-78,-76 Q-58,-104 -34,-85 Q0,-67 34,-85 Q58,-104 78,-76", GO, 5))
        o += f'<g transform="translate(0,-90) scale(.8)"><path d="M-22,12 L22,-4 M22,12 L-22,-4" stroke="{INK}" stroke-width="11"/><path d="M-22,12 L22,-4 M22,12 L-22,-4" stroke="{SHI}" stroke-width="5"/><path d="M-13,-8 Q-13,-24 0,-24 Q13,-24 13,-8 Q12,0 7,2 V9 H-7 V2 Q-12,0 -13,-8Z" fill="{SHI}" stroke-width="3.5"/><circle cx="-5" cy="-9" r="3.6" fill="{INK}" {ND}/><circle cx="5" cy="-9" r="3.6" fill="{INK}" {ND}/></g>'
        return o + '</g>'
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "swim":
        o += f'<g transform="translate(0,{sn(t * 2) * 6:.1f})">'
        for g, p in ((-1, 0.0), (1, 3.14)): o += f'<g transform="translate(-110,{g * 16}) rotate({90 + sn(t * 8 + p) * 9:.1f})">{leg(0, 0)}</g>'
        arms = [f'<g transform="translate(70,{-26 if i else 22}) rotate({_m.degrees(t * 5.2 + p) - 90:.1f})">{arm(0, -14, False)}</g>' for i, p in enumerate((0.0, 3.14))]
        o += arms[0] + sh("M-150,-50 L-124,-20 L-152,6 L-126,30 L-146,56 Q0,60 96,46 Q114,0 96,-46 Q0,-60 -150,-50Z", coat, sx=10, sy=16, extra=ln("M-130,0 H100", GO, 6)) + f'<rect x="-34" y="-54" width="20" height="106" fill="#4a3020" stroke-width="5"/><rect x="-40" y="-16" width="32" height="30" rx="3" fill="none" stroke="{GO}" stroke-width="7"/>'
        o += arms[1] + f'<path d="M92,-28 Q116,-22 118,0 Q116,22 92,28Z" fill="{SHI}" stroke-width="5"/>'
        if head: o += f'<g transform="translate(150,-6) rotate(80) scale(.85)">{hd()}</g>'
        elif orb: o += halo(150, -30, 110, "#cfe8ff", .8)
        return o + '</g></g>'
    o += shadow(74, 11) + f'<g transform="translate(0,{bob:.1f})"><g transform="translate(-19,-158)">{leg(la, lk)}</g><g transform="translate(19,-158)">{leg(ra, rk)}</g><g transform="translate(0,-150) rotate({lean:.1f})"><g transform="translate(-42,-122)">{arm(al, el, False, -1)}</g>'
    q = sn(t * 2.2) * 5
    o += sh(f"M-44,-134 Q-60,-60 {-66 + q:.0f},52 Q{-40 + q:.0f},62 -14,50 L0,10 L14,50 Q{40 + q:.0f},62 {66 + q:.0f},52 Q60,-60 44,-134 Q0,-146 -44,-134Z", coat, sx=13, extra=folds(((-46, -10, -52 + q, 56, 6), (46, -10, 46 + q, 56, 6)), coat) + f'<path d="M-24,-140 L-16,-60 L0,20 L16,-60 L24,-140Z" fill="{SHI}"/>' + ln("M-24,-140 L-15,-60 L-2,14 L-14,54 M24,-140 L15,-60 L2,14 L14,54", GO, 6))
    o += f'<path d="M-52,-34 Q0,-20 52,-34 L54,-14 Q0,0 -54,-14Z" fill="#4a3020" stroke-width="5"/><rect x="-15" y="-32" width="30" height="24" rx="3" fill="none" stroke="{INK}" stroke-width="11"/><rect x="-15" y="-32" width="30" height="24" rx="3" fill="none" stroke="{GO}" stroke-width="6"/>' + ln("M-36,-128 L46,-24", INK, 21) + ln("M-36,-128 L46,-24", "#4a3020", 13)
    for i in range(3): o += f'<g transform="translate({-22 + i * 24},{-106 + i * 29}) rotate(38)"><path d="M-7,-14 Q-10,4 -7,17 H7 Q10,4 7,-14Z" fill="#8a6a44" stroke-width="3.5"/><path d="M-8,-14 h16" stroke="{GO}" stroke-width="5"/></g>'
    o += f'<g transform="translate(0,-134)"><path d="M-32,2 Q-28,-18 0,-18 Q28,-18 32,2 Q0,18 -32,2Z" fill="{SHI}" stroke-width="5"/>'
    if head: o += f'<g transform="translate(0,-60)">{hd()}</g>'
    else: o += f'<ellipse cx="0" cy="-10" rx="21" ry="8" fill="#0a0810" stroke-width="4"/>' + ((lambda v: halo(0, v, 120 + sn(t * 5) * 8, "#cfe8ff", .8) + f'<circle cy="{v:.0f}" r="22" fill="#eaf6ff" opacity=".9" {ND}/>')(-80 + sn(t * 2) * 8) if orb else "")
    return o + f'</g><g transform="translate(42,-122)">{arm(ar, er, it)}</g></g></g></g>'


# ------------------------------------------------------------------ apes (Yeti)
def yeti(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), col="#d3d9e4", alpha=1.0):
    """Big shaggy snow ape, feet at (x, y), ~620 tall. mode: walk | stand | whistle | roar | reach. Faces right."""
    f = -1 if flip else 1; ph = t * 3.6; bob = sn(t * 1.7) * 5; lean = sn(t * 1.1) * 2; la = ra = lk = rk = mo = 0.0; a1, e1, a2, e2 = 16 + sn(t * 1.4) * 4, -18, -16 - sn(t * 1.4) * 4, 18; hr = sn(t * .8) * 5; FA = "#5d5a70"
    if mode == "walk": la, ra = sn(ph) * 25, -sn(ph) * 25; lk, rk = max(0, sn(ph + 1.3)) * 40, max(0, sn(ph + 1.3 + _m.pi)) * 40; bob = -abs(sn(ph)) * 18; lean = 10; a1, a2 = -sn(ph) * 32 + 8, sn(ph) * 32 - 8; e2 = -18
    elif mode == "whistle": hr = -10 + sn(t * 1.2) * 4; mo = .35 + .1 * sn(t * 6)
    elif mode == "roar": hr = -8 + sn(t * 25) * 3; mo = .9 + .1 * sn(t * 14); lean = -4; a1, e1 = 128 + sn(t * 8) * 10, 30; a2, e2 = -128 - sn(t * 8) * 10, -30
    elif mode == "reach": lean = 8; a2, e2 = -92 + sn(t * 2) * 6, -10; a1, e1 = -62 + sn(t * 2.4) * 6, -22
    bl = .12 if (t % 3.9) < .14 else 1.0

    def arm(a, e, sd, th):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,152) rotate({e:.1f})"><g transform="translate(0,138)">{hand(FA, th, "#2a2632", 1.75, 4)}</g>{sh(flimb(142, 44, 36, 17, sd), col, "fur", (-42, -20, 42, 142), sd, 6, sx=16)}</g>{sh(flimb(160, 56, 42, 17, sd + 1), col, "fur", (-54, -40, 54, 160), sd + 1, 6, sx=20)}</g>')

    def leg(a, k, sd):
        toes = "".join(f'<ellipse cx="{52 + i * 12}" cy="{26 - (3 - i) * 1.5:.0f}" rx="11" ry="12" fill="{FA}" stroke-width="4"/>' for i in range(4))
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,110) rotate({k:.1f})"><g transform="translate(0,88)">{toes}{sh("M-42,-16 Q-54,34 -24,38 L64,38 Q82,30 70,12 Q46,-14 20,-20Z", FA, w=5.5, sx=8)}</g>{sh(flimb(92, 46, 40, 16, sd), col, "fur", (-46, -20, 46, 100), sd, 6, sx=16)}</g>{sh(flimb(112, 62, 46, 16, sd + 1), col, "fur", (-60, -40, 60, 112), sd + 1, 6, sx=20)}</g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" opacity="{alpha}" {OUT}>' + shadow(170, 20) + f'<g transform="translate(0,{bob:.1f})"><g transform="translate(-60,-232)">{leg(la, lk, 101)}</g><g transform="translate(60,-232)">{leg(ra, rk, 103)}</g><g transform="translate(0,-232) rotate({lean:.1f})"><g transform="translate(-112,-206)">{arm(a1, e1, 105, -1)}</g>'
    o += sh(fur(((-104, 34), (-134, -70), (-150, -190), (-104, -276), (0, -300), (104, -276), (150, -190), (134, -70), (104, 34), (0, 62)), 20, 32, 107), col, "fur", (-140, -280, 140, 50), 107, 7, sx=30, sy=14, extra=f'<path d="{fur(((-66, -140), (0, -182), (66, -140), (78, -60), (40, 0), (-40, 0), (-78, -60)), 10, 26, 108)}" fill="{tint(col, -.22)}"/>' + ln("M-60,-122 Q-30,-100 -4,-122 M60,-122 Q30,-100 4,-122 M0,-110 V-20 M-34,-66 Q0,-56 34,-66 M-30,-36 Q0,-26 30,-36", tint(col, -.5), 5))
    o += f'<g transform="translate(0,-268) rotate({hr:.1f})">'
    o += sh(fur(((-98, -20), (-110, -90), (-70, -160), (0, -200), (70, -160), (110, -90), (98, -20), (60, 50), (0, 84), (-60, 50)), 19, 28, 109), col, "fur", (-100, -180, 100, 70), 109, 6.5, sx=18)
    fc = "M-62,-84 Q-44,-124 -4,-104 Q0,-100 4,-104 Q44,-124 62,-84 Q74,-40 56,-6 Q50,34 0,40 Q-50,34 -56,-6 Q-74,-40 -62,-84Z"
    o += sh(fc, FA, w=5.5, sx=10, sy=8, extra=ln("M-52,-22 Q-44,6 -50,20 M52,-22 Q44,6 50,20 M-30,-26 Q-42,-10 -36,8 M30,-26 Q42,-10 36,8", tint(FA, -.5), 4))
    for g in (-1, 1): o += eye(g * 28, -56, 17, "#6ab8e8", look, bl, False, 10, .2, ry=.85)
    o += sh("M-66,-78 Q-40,-104 0,-80 Q40,-104 66,-78 Q62,-62 40,-68 Q18,-72 8,-58 Q0,-54 -8,-58 Q-18,-72 -40,-68 Q-62,-62 -66,-78Z", tint(FA, .08), w=5, sx=3, sy=6) + '<path d="M-20,-28 Q-14,-44 0,-42 Q14,-44 20,-28 Q12,-18 0,-22 Q-12,-18 -20,-28Z" fill="#2c2936" stroke-width="4"/><path d="M-11,-28 q4,-4 7,0 M11,-28 q-4,-4 -7,0" fill="none" stroke="#0a0810" stroke-width="4"/>'
    if mode == "whistle": o += f'<ellipse cx="0" cy="6" rx="{15 + mo * 10:.0f}" ry="{13 + mo * 14:.0f}" fill="{tint(FA, -.25)}" stroke-width="4"/><ellipse cx="0" cy="6" rx="{7 + mo * 9:.0f}" ry="{6 + mo * 12:.0f}" fill="#1c0c10" stroke-width="3"/>'
    elif mo > 0: o += f'<path d="M-40,-10 Q0,-20 40,-10 Q46,{14 + mo * 34:.0f} 0,{18 + mo * 40:.0f} Q-46,{14 + mo * 34:.0f} -40,-10Z" fill="#2a0a12" stroke-width="5.5"/><path d="M-22,{12 + mo * 36:.0f} Q0,{mo * 20:.0f} 22,{12 + mo * 36:.0f}Z" fill="#c2505c" {ND}/>' + teeth(((-28, -11, 1.4), (-14, -14, .7), (0, -15, .7), (14, -14, .7), (28, -11, 1.4)), 22) + teeth(((-24, 13 + mo * 34, 1.1), (24, 13 + mo * 34, 1.1)), -20)
    else: o += ln("M-28,6 Q0,-2 28,6 M-12,18 Q0,22 12,18", INK, 5) + teeth(((-20, 5, .9), (20, 5, .9)), -13)
    return o + f'</g><g transform="translate(112,-206)">{arm(a2, e2, 111, 1)}</g></g></g></g>'


# ------------------------------------------------------------------ fire spirits
def fireball(x, y, s=1.0, t=0.0, vx=1.0, vy=0.0, face=True, look=(0.0, 0.0)):
    """Flying ball of fire with a flickering tail pointing away from the direction (vx, vy)."""
    an = _m.degrees(_m.atan2(vy, vx)); o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>' + halo(0, 0, 300, "#ff8a2a", .6) + f'<g transform="rotate({an:.1f})">'
    for k, (c, L, w) in enumerate((("#a8281a", 370, 100), ("#e0561c", 310, 88), ("#f58a22", 240, 76), ("#fbc23c", 170, 62), ("#fff0a8", 90, 46))):
        a, b, e = sn(t * 13 + k) * 22, sn(t * 17 + k * 2) * 20, sn(t * 11 + k) * 16
        o += f'<path d="M0,{-w} Q{-L * .3:.0f},{-w * 1.15 + a:.0f} {-L * .72:.0f},{-w * .9 + e:.0f} Q{-L * .5:.0f},{-w * .55:.0f} {-L * .52:.0f},{-w * .3:.0f} Q{-L * .8:.0f},{-w * .2 + a:.0f} {-L:.0f},{b:.0f} Q{-L * .7:.0f},{w * .2:.0f} {-L * .5:.0f},{w * .25:.0f} Q{-L * .6:.0f},{w * .6:.0f} {-L * .82:.0f},{w * .85 + b:.0f} Q{-L * .3:.0f},{w * 1.1 + a:.0f} 0,{w} A{w},{w} 0 0 0 0,{-w}Z" fill="{c}" stroke-width="{6 if k == 0 else 0}"/>'
    for i in range(6): u = (t * 1.3 + i * .167) % 1; o += f'<circle cx="{-120 - u * 330:.0f}" cy="{sn(i * 2.4 + t) * 70:.0f}" r="{9 * (1 - u) + 2:.0f}" fill="#ffc84a" opacity="{1 - u:.2f}" {ND}/>'
    o += '</g>'
    if face:
        lx, ly = look; dk = "#4a0e08"
        for g in (-1, 1): o += f'<path d="M{g * 40},-34 Q{g * 20},-26 {g * 8},-8 Q{g * 14},12 {g * 30},8 Q{g * 46},-4 {g * 40},-34Z" fill="{dk}" {ND}/><circle cx="{g * 24 + lx * 5:.0f}" cy="{-5 + ly * 4:.0f}" r="7" fill="#fff6c8" {ND}/><circle cx="{g * 24 + lx * 6:.0f}" cy="{-5 + ly * 5:.0f}" r="3" fill="{dk}" {ND}/>'
        m = 48 + sn(t * 8) * 8; o += f'<path d="M-36,22 Q-18,30 0,28 Q18,30 36,22 Q24,{m:.0f} 0,{m + 4:.0f} Q-24,{m:.0f} -36,22Z" fill="{dk}" {ND}/>' + "".join(f'<path d="M{a - 5},27 L{a},{37} L{a + 5},27Z" fill="#fff0a8" {ND}/>' for a in (-20, -7, 7, 20))
    return o + '</g>'


def soucouyant(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0):
    """Woman of flame, feet at (x, y), ~480 tall. mode: stand | rise | count (kneels, picks up grains) | shock."""
    f = -1 if flip else 1; skin, robe = "#e8803a", "#b0301e"; bob = sn(t * 2) * 6; lean = sn(t * 1.2) * 3; al, el, ar, er = 26 + sn(t * 1.8) * 8, 14, -26 - sn(t * 1.8) * 8, -14; hr = sn(t) * 6 + look[0] * 6; drop = 0
    if mode == "rise": al, el, ar, er = 134 + sn(t * 3) * 8, 26, -134 - sn(t * 3) * 8, -26; bob = -20 + sn(t * 3) * 12
    elif mode == "count": drop = 90; lean = 26 + sn(t * 2.4) * 3; hr = 16 + sn(t * 4.8) * 3; al, el = -6, -20; ar, er = -62 + sn(t * 4.8) * 16, -16 - sn(t * 4.8 + 1) * 24
    elif mode == "shock": q = sn(t * 34) * 3; lean = -8 + q; al, el, ar, er = 148, 30 + q * 2, -148, -30 - q * 2
    bl = .12 if (t % 3.4) < .12 else 1.0; crk = lambda d: ln(d, "#8a1c10", 5) + ln(d, "#ffd860", 2.5)

    def arm(a, e, th, p):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,90) rotate({e:.1f})"><g transform="translate(0,86)">{hand(skin, th, "#4a100a", 1.05, 7)}</g>{sh(limbd(90, 15, 11, 1.1), skin, w=5, sx=6, extra=crk("M-6,20 l8,14 l-6,16 l7,14"))}' + flame(-15, 30, .34, t, p, rot=-40) + f'</g>{sh(limbd(94, 19, 14, 1.1), skin, w=5, sx=7, extra=crk("M4,30 l-8,16 l8,18"))}</g>')

    def fl(d0, n, y0, y1, w0, w1, p):                                                 # one flame-shaped skirt layer
        L = [(-w0, y0)]; d = f"M{-w0},{y0} Q{-w1 * .8:.0f},{(y0 + y1) / 2:.0f} {-w1 + sn(t * 5 + p) * 10:.0f},{y1} "
        for i in range(n): a = -w1 + 2 * w1 * (i + .5) / n; b = -w1 + 2 * w1 * (i + 1) / n; d += f"Q{a - w1 / n * .3:.0f},{y1 - 10} {a + sn(t * 7 + i + p) * 8:.0f},{y1 - 44 - sn(t * 8 + i * 2 + p) * 12:.0f} Q{a + w1 / n * .4:.0f},{y1 - 10} {b + sn(t * 6 + i * 1.7 + p) * 9:.0f},{y1 + sn(t * 9 + i + p) * 8:.0f} "
        return f'<path d="{d}Q{w1 * .8:.0f},{(y0 + y1) / 2:.0f} {w0},{y0}Z" fill="{d0}" stroke-width="{6 if p == 0 else 0}"/>'
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" opacity="{alpha}" {OUT}>' + halo(0, -250, 400, "#ff8a2a", .4) + f'<g transform="translate(0,{bob + drop:.1f})">'
    if mode == "count": o += sh("M-60,-200 Q-120,-150 -122,-104 Q-60,-86 0,-88 Q70,-84 122,-100 Q110,-160 50,-200Z", robe, sx=12, extra=folds(((-30, -190, -70, -90, 8), (20, -190, 40, -90, 9)), robe) + '<path d="M-100,-92 Q-60,-130 -20,-92 Q20,-136 60,-92 Q84,-120 110,-96 V-70 H-110Z" fill="#f58a22"/>')
    else: o += fl(robe, 5, -206, 0, 52, 112, 0) + fl("#e0561c", 5, -186, -14, 36, 84, 1) + fl("#f8a02e", 4, -160, -34, 24, 58, 2) + fl("#ffd860", 3, -130, -56, 14, 34, 3)
    o += f'<g transform="translate(0,-200) rotate({lean:.1f})"><g transform="translate(-44,-126)">{arm(al, el, -1, 0)}</g>'
    o += sh("M-52,10 Q-46,-50 -52,-90 Q-58,-140 -36,-148 Q0,-164 36,-148 Q58,-140 52,-90 Q46,-50 52,10 Q0,22 -52,10Z", robe, sx=13, extra=f'<path d="M-24,-160 Q-20,-116 0,-108 Q20,-116 24,-160Z" fill="{skin}"/>' + ln("M-26,-156 Q-20,-114 0,-106 Q20,-114 26,-156", "#ffd04a", 6) + '<path d="M-56,20 Q-44,-40 -30,-20 Q-16,-70 0,-26 Q16,-70 30,-20 Q44,-40 56,20Z" fill="#f58a22" opacity=".85"/><path d="M-36,24 Q-28,-14 -16,0 Q0,-40 16,0 Q28,-14 36,24Z" fill="#ffd860" opacity=".9"/>')
    o += f'<g transform="translate(0,-166) rotate({hr:.1f})">' + "".join(flame(a, b, k, t, i * 1.7, rot=r) for i, (a, b, k, r) in enumerate(((-46, 4, .8, -62), (46, 4, .8, 62), (-34, -40, .95, -34), (34, -40, .95, 34), (0, -56, 1.1, 0))))
    o += f'<g transform="translate(0,-36) scale(1.06)">' + gface(skin, t, look, bl, "glow", "#ffe04a", "open" if mode == "shock" else "fangs", 1.0 if mode == "shock" else .25 + .35 * abs(sn(t * 4.8)) if mode == "count" else .35 + .15 * sn(t * 2), "#6a140c", hollow=False, mean=-10 if mode == "shock" else 22) + crk("M-36,2 l10,8 l-3,12 M30,-46 l-6,10 l8,8 M22,20 l10,-6") + '</g>'
    o += '<path d="M-48,-40 Q-52,-104 0,-106 Q52,-104 48,-40 Q42,-70 24,-78 Q16,-62 4,-80 Q-8,-60 -22,-78 Q-42,-70 -48,-40Z" fill="#f58a22" stroke-width="5"/><path d="M-36,-72 Q-24,-96 0,-96 Q26,-96 38,-70 Q24,-86 14,-78 Q4,-92 -8,-78 Q-22,-88 -36,-72Z" fill="#ffd860" ' + ND + '/></g>'
    return o + f'<g transform="translate(44,-126)">{arm(ar, er, 1, 2)}</g></g></g></g>'


# ------------------------------------------------------------------ headless rider
def horseman(x, y, s=1.0, t=0.0, mode="gallop", flip=False, pumpkin=True, horse="#2a2f42", cloak="#1c2030", ember="#ff9a2e", held="pumpkin"):
    """Headless rider on a black horse, hooves at (x, y), ~760 tall, faces LEFT (flip=True: right). mode: gallop | trot | rear | stand | throw. held: pumpkin | head."""
    G = mode == "gallop"; ph = t * (9.0 if G else 5.5 if mode == "trot" else 8.0); bob = rot = 0.0; fa, ba, fk, bk = [0, 0], [0, 0], [0, 0], [0, 0]; arm = -60 + sn(t * 1.5) * 4; hd = sn(t * 1.3) * 3; tail = 14 + sn(t * 1.7) * 6; wave = 1.0
    if mode in ("gallop", "trot", "throw"):
        a, k = (38, 62) if G else (24, 62) if mode == "trot" else (30, 55)
        fa = [sn(ph) * a, sn(ph + 1) * a]; ba = [-sn(ph + 2.4) * a, -sn(ph + 3.4) * a]; fk = [max(0, sn(ph + 1.5)) * k, max(0, sn(ph + 2.5)) * k]; bk = [max(0, sn(ph + 3.9)) * k, max(0, sn(ph + 4.9)) * k]
        bob = -abs(sn(ph)) * (22 if G else 9 if mode == "trot" else 18); rot = 0 if mode == "throw" else sn(ph + .4) * (3 if G else 1.5); hd = hd if mode == "throw" else sn(ph) * 5 + 6; tail = 38 + sn(ph) * 10; wave = 2.2 if G else 1.4 if mode == "trot" else 2.0; arm = -100 + sn(ph) * 5
        if mode == "throw": c = (t * .9) % 1.0; arm = -40 - 140 * (sn(c * _m.pi) ** .6) if c < .6 else -50
    elif mode == "rear": c = .5 + .5 * sn(t * 1.6); rot = 22 * c; fa = [-70 * c, -50 * c]; fk = [-60 * c, -40 * c]; hd = -12 * c; tail = 30; wave = 1.6; arm = -150 + sn(t * 3) * 6; bob = -4 * c
    else: bob = sn(t * 1.8) * 3; q = max(0, sn(t * 2.4)); fa[1] = q * -22; fk[1] = q * 40; hd = -6 + sn(t * 1.1) * 6; tail = 18 + sn(t * 2) * 14
    f = -1 if flip else 1; far = tint(horse, -.45); MN, CT, GO = "#0f1018", tint(cloak, .16), "#c8983a"; w = sn(t * (9 if G or mode == "throw" else 3)) * 10 * wave
    lt = tint(horse, .3)

    def leg(px, a, k, c, hind):
        up = "M-46,-60 Q-52,30 -20,130 L20,130 Q40,40 46,-50Z" if hind else "M-36,-40 Q-34,50 -19,130 L19,130 Q32,50 36,-40Z"
        return (f'<g transform="translate({px},-250) rotate({a:.1f})"><g transform="translate(0,126) rotate({k:.1f})">' + sh("M-23,82 L23,82 Q30,110 28,128 L-36,128 Q-32,104 -23,82Z", "#3a3a48", w=5, sx=7, extra=ln("M-32,120 H28", "#8a8a98", 5)) + sh("M-19,-10 L18,-10 Q13,40 15,74 L22,92 Q0,100 -24,92 L-15,74 Q-13,40 -19,-10Z", c, w=5.5, sx=7) + sh(fur(((-20, 66), (18, 66), (28, 96), (8, 106), (-14, 104), (-30, 98)), 7, 16, 121), MN, w=4.5) + f'</g>{sh(up, c, w=6, sx=12, extra=ln("M-8,90 q8,10 16,0", tint(c, -.5), 4))}</g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><ellipse cx="20" cy="4" rx="260" ry="20" fill="#000" opacity=".34" {ND}/><g transform="translate(0,{bob:.1f}) rotate({rot:.1f},150,-60)">' + leg(-104, fa[1], fk[1], far, 0) + leg(156, ba[1], bk[1], far, 1)
    o += f'<g transform="translate(212,-346) rotate({tail - 24:.1f})">' + sh(f"M-16,-20 Q70,-50 {120 + w:.0f},30 Q{140 + w:.0f},120 {100 + w:.0f},210 Q{96 + w:.0f},150 {78 + w:.0f},130 Q{76 + w * .6:.0f},180 {46 + w:.0f},220 Q60,110 -4,40Z", MN, lt=.5, extra=ln(f"M10,-16 Q80,-10 {104 + w:.0f},90 M4,4 Q60,30 {70 + w:.0f},120", "#3a3e54", 5)) + '</g>'
    # rider
    r = f'<g transform="translate(40,-400) rotate({-14 + hd * .5:.1f})">'
    r += sh("M-52,20 Q-46,-40 -58,-110 Q-70,-180 -44,-212 Q8,-236 62,-210 Q84,-170 70,-100 Q56,-40 60,20Z", CT, sx=18, extra=folds(((-20, -170, -30, 10, 8), (44, -170, 40, 10, 8)), CT) + ln("M4,-210 Q-8,-100 0,20", tint(CT, -.6), 5) + ln("M-60,-28 Q0,-14 66,-28", "#0c0d14", 18) + f'<rect x="-22" y="-36" width="28" height="24" fill="none" stroke="{GO}" stroke-width="6"/>') + "".join(f'<circle cx="{-16 + (i % 2) * 34}" cy="{-170 + i // 2 * 44}" r="6.5" fill="{GO}" stroke-width="3"/>' for i in range(6))
    r += sh("M-44,-196 Q-60,-240 -34,-262 Q8,-246 56,-262 Q80,-238 62,-194 Q8,-176 -44,-196Z", cloak, w=5.5, sx=10, extra=ln("M-38,-252 Q8,-236 60,-252", GO, 5)) + '<path d="M-28,-250 Q8,-262 50,-250 Q44,-234 8,-234 Q-22,-234 -28,-250Z" fill="#5a1018" stroke-width="5"/><ellipse cx="10" cy="-247" rx="18" ry="6" fill="#8a2028" ' + ND + '/><ellipse cx="10" cy="-248" rx="8" ry="4" fill="#e8dcc0" stroke-width="2.5"/>'
    for i in range(4): u = (t * .7 + i * .25) % 1; r += f'<circle cx="{10 + sn(t * 2 + i * 2) * 12 + u * 30:.0f}" cy="{-256 - u * 90:.0f}" r="{6 + u * 16:.0f}" fill="#9fb0d0" opacity="{.35 * (1 - u):.2f}" {ND}/>'
    r += f'<g transform="translate(-40,-186) rotate({arm:.1f})"><g transform="translate(0,96) rotate({-30 - arm * .1:.1f})"><g transform="translate(0,84)">{hand("#5a4a42", 1, None, 1.0)}</g>'
    if pumpkin and held == "head":
        r += f'<g transform="translate(0,112) rotate({sn(t * 1.7) * 6 - arm * .9 + 30:.1f})">' + halo(0, 0, 130, "#9fe8a8", .5) + sh("M-46,-30 Q-86,-20 -70,40 L-54,26 L-50,60 H50 L54,26 L70,40 Q86,-20 46,-30Z", "#1a1a24", w=5) + '<g transform="scale(1.25) translate(0,4)">' + gface("#b8c8a4", t, (sn(t * 3.1), sn(t * 2.3)), 1, "glow", "#fff4b8", "fangs", .5 + .2 * sn(t * 5), "#1a1a24", mean=18) + '</g>' + sh("M-58,-20 Q-70,-84 0,-88 Q70,-84 58,-20 Q44,-52 20,-56 Q8,-40 -6,-58 Q-40,-54 -58,-20Z", "#1a1a24", w=5) + '</g>'
    elif pumpkin:
        fl = 1 + .08 * sn(t * 23) + .05 * sn(t * 37); r += f'<g transform="translate(0,116) rotate({-arm * .9 + 30:.0f})">' + halo(0, 0, 150 * fl, ember, .7) + sh("M0,-50 Q-20,-62 -40,-50 Q-74,-40 -70,4 Q-66,50 -34,54 Q0,64 34,54 Q66,50 70,4 Q74,-40 40,-50 Q20,-62 0,-50Z", "#e0701c", sx=12, extra=ln("M-26,-54 Q-46,0 -24,54 M26,-54 Q46,0 24,54 M0,-52 V58", "#9a420e", 5)) + '<path d="M-10,-50 Q-6,-76 14,-86 L24,-76 Q10,-66 10,-50Z" fill="#4a6a2a" stroke-width="4.5"/>'
        for q, c in ((1, "#ffb02a"), (.72, "#fff0a0")): r += f'<g transform="translate(0,2) scale({q})" fill="{c}" stroke-width="{4 if q == 1 else 0}"><path d="M-46,-26 L-12,-10 Q-22,6 -34,2 Q-46,-6 -46,-26Z M46,-26 L12,-10 Q22,6 34,2 Q46,-6 46,-26Z M0,-2 l8,14 h-16Z"/><path d="M-48,18 L-34,22 L-26,16 L-14,26 L0,18 L14,26 L26,16 L34,22 L48,18 Q36,48 14,44 L8,36 L-2,46 L-14,38 L-22,42 Q-40,38 -48,18Z"/></g>'
        r += '</g>'
    r += f'{sh("M-19,-6 L-25,80 Q0,92 25,80 L19,-6 Q0,-18 -19,-6Z", CT, w=5.5, sx=9, extra=ln("M-27,70 Q0,82 27,70", GO, 7))}</g>{sh(limbd(100, 26, 19, 1.1), CT, w=5.5, sx=10)}</g></g>'
    o += r
    # horse body
    o += sh("M-190,-330 Q-190,-430 -70,-424 Q40,-396 140,-430 Q246,-432 244,-320 Q236,-236 150,-240 Q20,-216 -90,-236 Q-184,-250 -190,-330Z", horse, sx=14, sy=30, extra=ln("M-110,-260 Q-60,-330 -90,-390 M150,-260 Q110,-320 150,-390 M-20,-250 q10,-20 0,-40 M20,-250 q10,-20 0,-40 M60,-252 q10,-20 0,-40", tint(horse, -.5), 5) + ln("M-150,-404 Q-60,-416 0,-396", lt, 7, .6))
    o += f'<g transform="translate(-220,-580) rotate({hd:.1f})">' + "".join(f'<g transform="translate({a},-34) rotate({r_})">' + sh("M-18,6 Q-22,-50 10,-84 Q26,-40 18,6Z", horse, w=5, sx=6) + '</g>' for a, r_ in ((34, 14), (4, 0))) + '</g>'
    o += sh("M-176,-300 Q-226,-440 -270,-540 L-176,-612 Q-96,-540 -20,-400 Q-60,-330 -110,-280Z", horse, sx=14, extra=ln("M-200,-500 Q-150,-420 -140,-330 M-160,-540 Q-110,-460 -90,-370", tint(horse, -.45), 5))
    o += f'<g transform="translate(-220,-580) rotate({hd:.1f})">'
    o += sh("M44,-40 Q80,-6 40,26 Q0,46 -60,58 Q-120,100 -160,118 Q-204,112 -200,78 Q-190,56 -160,44 Q-90,-6 -50,-44 Q0,-72 44,-40Z", horse, sx=8, sy=14, extra=ln("M10,24 Q-20,10 -14,-26 M-146,50 Q-110,40 -80,16", tint(horse, -.5), 5) + ln("M-60,-24 Q-110,14 -150,46", lt, 6, .7))
    br = f"M-120,20 L-96,84 M-46,-46 Q-30,10 -36,50 M-36,46 L-100,76"; o += ln(br, INK, 13) + ln(br, "#7a4a2a", 7) + f'<circle cx="-99" cy="78" r="8" fill="{GO}" stroke-width="3.5"/>'
    o += '<path d="M-188,72 q10,-12 20,-2 q-4,14 -16,12Z" fill="#0a0810" stroke-width="3"/>' + ln("M-186,104 Q-160,98 -140,86", INK, 5) + halo(-18, -14, 44, "#ff5a1a", .8) + '<path d="M-42,-10 Q-26,-34 6,-22 Q4,2 -18,4 Q-34,4 -42,-10Z" fill="#ff7a2a" stroke-width="4.5"/><ellipse cx="-18" cy="-11" rx="9" ry="9" fill="#ffe07a" ' + ND + '/><ellipse cx="-19" cy="-11" rx="3" ry="8" fill="#3a0a04" ' + ND + '/>' + ln("M-48,-22 Q-24,-46 10,-32", INK, 9)
    if G or mode in ("rear", "throw"):
        for i in range(3): u = (t * 1.4 + i * .33) % 1; o += f'<circle cx="{-196 - u * 50:.0f}" cy="{84 - u * 16 + i * 4:.0f}" r="{6 + u * 18:.0f}" fill="#d0d8e8" opacity="{.4 * (1 - u):.2f}" {ND}/>'
    o += '</g>'
    m = [(-206, -622), (-160, -596), (-116, -540), (-78, -480), (-44, -420)]; d = "M-250,-590 "
    for i, (a, b) in enumerate(m): d += f"Q{a + 20:.0f},{b - 40:.0f} {a + 62 + w * 1.4 + i * 4:.0f},{b - 16 + sn(t * 6 + i) * 10 * wave * .5:.0f} Q{a + 40:.0f},{b + 14:.0f} {a + 30:.0f},{b + 34:.0f} "
    o += sh(d + "Q-60,-390 -66,-376 Q-130,-500 -250,-590Z", MN, lt=.5, extra=ln("M-200,-590 q30,-6 54,2 M-150,-556 q30,-4 52,8 M-108,-500 q26,-2 46,10", "#3a3e54", 5))
    o += leg(-104, fa[0], fk[0], horse, 0) + leg(156, ba[0], bk[0], horse, 1)
    # saddle, rider's leg, reins, cloak
    o += sh("M-20,-424 Q50,-396 130,-430 L142,-330 Q60,-306 -26,-326Z", "#5a1e24", w=5.5, extra=ln("M-20,-336 Q60,-316 136,-340", GO, 6)) + sh("M4,-440 Q60,-404 112,-452 L126,-414 Q60,-380 -6,-410Z", "#5a3a26", w=5.5)
    o += '<g transform="translate(30,-404) rotate(24)">' + sh("M-30,-24 Q26,-34 32,4 Q30,60 20,104 L-18,104 Q-34,40 -30,-24Z", "#2c2f3e", w=5.5, sx=11) + '</g><g transform="translate(-14,-306) rotate(-6)">' + sh("M-22,-14 L24,-14 L20,70 Q18,92 4,94 L-48,94 Q-58,80 -40,72 L-20,62Z", "#16161e", w=5.5, sx=9, lt=.5) + f'<path d="M-24,-14 h50 v14 h-50Z" fill="#4a3426" stroke-width="4"/><path d="M-26,64 L-34,102 H6 L-4,64" fill="none" stroke="{GO}" stroke-width="6"/></g>'
    o += '<path d="M44,-550 Q-10,-500 -58,-486" fill="none" stroke-width="46"/><path d="M44,-550 Q-10,-500 -58,-486" fill="none" stroke="' + CT + '" stroke-width="34"/>' + ln("M-66,-486 Q-180,-450 -300,-510", INK, 11) + ln("M-66,-486 Q-180,-450 -300,-510", "#7a4a2a", 6) + f'<circle cx="-66" cy="-485" r="17" fill="#5a4a42" stroke-width="5"/>'
    o += '<g transform="translate(40,-400)">' + sh(f"M52,-216 Q96,-190 110,-130 Q200,-90 {250 + w * 2:.0f},{0 + w:.0f} L{212 + w:.0f},{14 + w:.0f} L{236 + w * 1.6:.0f},{80 + w:.0f} L{186 + w:.0f},{70 + w:.0f} L{180 + w:.0f},{134 + w:.0f} L{140 + w:.0f},{96 + w * .5:.0f} L{110 + w * .7:.0f},140 Q60,60 44,-20 Q70,-120 36,-206Z", cloak, sx=14, extra=folds(((70, -170, 220 + w, 60 + w, 12), (64, -110, 160 + w, 110 + w, 12), (56, -40, 110, 120, 9)), cloak)) + '</g>'
    return o + '</g></g>'


# ------------------------------------------------------------------ fairy
def fairy(x, y, s=1.0, t=0.0, mode="hover", flip=False, look=(0.0, 0.0), dress="#bfe8d8", wing="#e8f4ff", glowc="#c8ffe0", alpha=1.0, ph=0.0, paper=False):
    """Tiny winged fairy, centre (x, y), ~230 tall. mode: hover | dance | flat (stiff cardboard cutout on a hatpin)."""
    f = -1 if flip else 1; fl = sn(t * 34 + ph) * 28; bob = sn(t * 2.4 + ph) * 12; sway = sn(t * 1.6 + ph) * 8; a1, a2 = 50 - sn(t * 3 + ph) * 20, -50 + sn(t * 3 + ph) * 20; lg = sn(t * 2.4 + ph) * 12; skin = "#f0d0b4"; HR = "#c89838"; FL = mode == "flat"
    if mode == "dance": sway = sn(t * 3.2 + ph) * 18; a1, a2 = 110 - sn(t * 6 + ph) * 20, -110 + sn(t * 6 + ph) * 20; bob = sn(t * 3.2 + ph) * 22
    if FL: fl = bob = lg = 0; sway = sn(t * 1.2 + ph) * 3; dress, wing, skin, HR = "#d8c9a4", "#e8dcc0", "#e6d6b4", "#a8946a"
    o = f'<g transform="translate({x},{y + bob * s:.1f}) scale({f * s},{s}) rotate({sway:.1f})" opacity="{alpha}" {OUT}>' + ("" if FL else halo(0, 0, 190, glowc, .6))
    if FL: o += '<path d="M0,40 V170" stroke-width="8"/><path d="M0,40 V170" stroke="#cfd4da" stroke-width="4"/>'
    for g in (-1, 1):
        o += f'<g transform="translate({g * 8},-28) scale({g},1) rotate({28 + fl:.1f})" opacity=".92">'
        o += sh("M0,0 Q28,-60 20,-120 Q34,-176 74,-180 Q104,-150 78,-90 Q54,-30 0,0Z", wing, w=5, sx=5, dk=.25, extra=ln("M4,-6 Q40,-70 60,-166 M20,-40 Q52,-60 84,-120 M26,-60 Q30,-110 36,-160", tint(wing, -.35), 3) + f'<circle cx="62" cy="-148" r="10" fill="{dress}" opacity=".8"/>') + '<g transform="rotate(24)">' + sh("M0,4 Q50,-30 88,-22 Q104,0 78,24 Q40,34 0,4Z", wing, w=4.5, sx=4, dk=.25, extra=ln("M6,4 Q46,-4 86,-8 M16,8 Q46,16 76,14", tint(wing, -.35), 3)) + '</g></g>'
    for g in (-1, 1): o += f'<g transform="translate({g * 13},46) rotate({-g * 8 + lg * g * .7:.0f})">' + sh("M-8,-6 Q-9,40 -5,60 L-4,78 Q2,86 8,76 L6,60 Q10,36 8,-6Z", skin, w=4, sx=4) + '</g>'
    ar = lambda a, g: f'<g transform="translate({g * 24},-32) rotate({a:.1f})">' + sh("M-7,-4 Q-9,34 -5,58 Q-6,72 2,74 Q9,70 6,58 Q9,30 7,-4Z", skin, w=4, sx=4) + '</g>'
    o += ar(a1, -1)
    o += "".join(sh(f"M{b - 14},16 Q{b * 1.7 - 20:.0f},50 {b * 1.7:.0f},{84 - abs(b) * .2:.0f} Q{b * 1.7 + 20:.0f},50 {b + 14},16Z", dress, w=4.5, sx=5, extra=ln(f"M{b},20 L{b * 1.7:.0f},76", tint(dress, -.4), 3)) for b in (-32, 32, -16, 16, 0))
    o += sh("M-24,-44 Q0,-54 24,-44 Q28,-14 20,4 Q30,16 40,28 Q0,40 -40,28 Q-30,16 -20,4 Q-28,-14 -24,-44Z", dress, w=4.5, sx=7) + ln("M-20,4 Q0,12 20,4", HR, 5) + ar(a2, 1)
    o += '<g transform="translate(0,-76)">' + sh("M-34,-10 Q-46,-54 0,-52 Q46,-54 34,-10 Q52,18 38,44 Q34,24 26,20 L-26,20 Q-34,24 -38,44 Q-52,18 -34,-10Z", HR, w=4.5, extra=ln("M-36,0 q-6,16 -2,30 M36,0 q6,16 2,30", tint(HR, -.4), 3)) + '<g transform="scale(.66)">' + gface(skin, t, look, .1 if (t + ph) % 3.1 < .12 and not FL else 1, "live", "#4a8a6a", "smile", 0, tint(HR, -.4), "#c85a6a", hollow=False, mean=-8, blush=True) + '</g>'
    o += sh("M-32,-8 Q-36,-46 0,-46 Q36,-46 32,-8 Q24,-28 8,-32 Q-14,-26 -32,-8Z", HR, w=4, sx=4) + "".join(f'<circle cx="{a}" cy="{-40 + a * a * .018:.0f}" r="6" fill="{c}" stroke-width="2.5"/>' for a, c in ((-24, "#f0a0b0"), (-9, "#fff0c8"), (8, "#f0a0b0"), (23, "#fff0c8"))) + '</g>'
    return o + '</g>'


# ------------------------------------------------------------------ Kasha
def kasha(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), eyec="#ffc83a", **kw):
    """Two-tailed fire cat, side body with front-facing head, faces RIGHT, paws at (x, y), ~430 tall. mode: walk | sit | hiss | face (head only)."""
    c, c2 = kw.get("fur", "#3a3040"), kw.get("fur2", "#6a5868"); hi = mode == "hiss"; mo = (.6 + .4 * sn(t * 7)) if hi else 0.0; dark = tint(c, -.4); ST = "#c8501e"; k = .76
    H = _cathead2(t, look, mo, .1 if (t % 3.3) < .12 else 1.0, c, c2, eyec, "#a85a5a", None, ST, 18 if hi else 8)

    def tails(bx, by):
        o = ""
        for i, (p, dx) in enumerate(((0.0, 0), (1.8, 50))):
            sw = sn(t * (4.5 if hi else 2.2) + p) * (34 if hi else 22); ex, ey = bx - 130 - dx + sw, by - 300 - i * 40; d = f"M{bx},{by} Q{bx - 190 - dx},{by - 40} {ex:.0f},{ey:.0f}"
            o += halo(ex, ey - 50, 150, "#ff8a2a", .6) + f'<path d="{d}" fill="none" stroke-width="46"/><path d="{d}" fill="none" stroke="{c}" stroke-width="34"/><path d="{d}" fill="none" stroke="{ST}" stroke-width="34" stroke-dasharray="14 44" stroke-dashoffset="-30" stroke-linecap="butt"/>' + ln(d, tint(c, .3), 6, .5) + flame(ex, ey + 14, 1.15 + (.35 if hi else 0), t, p)
        return o
    if mode == "face": return _catbody(x, y, s * k, t, "head", -1 if flip else 1, H, c, c2, dark)
    f = -1 if flip else 1
    if mode == "sit": return f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>{tails(-70, -60)}</g>' + _catbody(x, y, s * k, t, "sit", f, H, c, c2, dark, lambda tl: "", stripes=ST)
    man = None
    if hi: man = sh("M-220,-330 L-226,-420 L-180,-380 L-160,-470 L-112,-400 L-80,-490 L-34,-410 L6,-500 L44,-412 L92,-490 L120,-400 L180,-460 L190,-360 Q0,-420 -220,-330Z", c, w=6, extra=ln("M-190,-380 l-20,-24 M-130,-404 l-22,-40 M-50,-414 l-24,-46 M30,-420 l-20,-50 M110,-414 l-14,-46", ST, 7))
    return _catbody(x, y, s * k, t * (1.6 if hi else 1), "walk", f, H, c, c2, dark, lambda tl: f'<g transform="scale({1 / k:.3f})">{tails(-160, -230)}</g>', man, ST)


# ------------------------------------------------------------------ Cock Lane ghost
def scratcher(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(0.0, 0.0), alpha=.85, shroud="#cfd6e4", glowc="#bfe8ff"):
    """Spirit in a long shroud and a frilled nightcap, ~520 tall, hem at (x, y), floats. mode: float | scratch (at a wall to the right) | loom | face (head only)."""
    f = -1 if flip else 1; hov = -26 - sn(t * 1.4) * 14; lean = sn(t) * 3; bl = .15 if (t % 3.5) < .14 else 1.0; SK = "#c3cbd2"; SD = tint(shroud, -.45)
    if mode == "scratch": a1, e1 = -78 + sn(t * 15) * 9, 22 + sn(t * 15 + 1) * 16; a2, e2 = 14 + sn(t * 1.5) * 6, -12; lean = 5
    elif mode == "loom": a1, e1, a2, e2 = -86 + sn(t * 2.4) * 8, 6, 86 - sn(t * 2.1) * 8, -6; lean = -6 + sn(t * 2.5) * 3
    else: a1, e1 = -16 - sn(t * 1.3) * 7, 14 + sn(t * 1.7) * 8; a2, e2 = 16 + sn(t * 1.2 + 1) * 7, -14 - sn(t * 1.6) * 8

    def arm(a, e, th):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,106) rotate({e:.1f})"><g transform="translate(0,82)">{hand(SK, th, "#3a3f4c", 1.25, 8)}</g>'
                + sh(f"M-16,-8 Q-26,40 -34,76 L-20,92 L-10,78 L2,98 L12,78 L24,90 L34,72 Q26,40 16,-8 Q0,-18 -16,-8Z", shroud, w=5, sx=8, extra=folds(((-4, 0, -12, 84, 5), (8, 4, 14, 84, 5)), shroud)) + f'</g>{sh(limbd(110, 23, 17, 1.15), shroud, w=5, sx=9)}</g>')

    def head():
        fr = "".join(f'<circle cx="{cs(q) * 64:.0f}" cy="{-26 + sn(q) * 68:.0f}" r="13" fill="{shroud}" stroke-width="4"/>' for q in (_m.pi * (1.0 + i / 10) for i in range(-1, 12)))
        h = f'<g transform="rotate({sn(t * .7) * 4 + lx_ * 4:.1f})">' + ln("M-44,30 Q-60,70 -48,116 M44,30 Q60,70 50,112 M-36,34 Q-46,70 -34,100", "#8a909c", 6) + fr
        h += '<g transform="translate(0,-8) scale(1.24,1.2)">' + gface(SK, t, look, bl, "sunk", glowc, "open", .45 + .3 * sn(t * 2), "#8a909c") + '</g>'
        h += sh("M-60,-28 Q-84,-128 0,-138 Q84,-128 60,-28 Q48,-72 0,-74 Q-48,-72 -60,-28Z", shroud, w=5.5, sx=10, extra=folds(((-20, -130, -44, -50, 7), (14, -130, 34, -58, 7)), shroud) + ln("M-60,-44 Q-46,-88 0,-90 Q46,-88 60,-44", "#6a86b0", 6))
        return h + f'<path d="M-6,82 Q-44,64 -40,90 Q-34,106 -4,88 Q30,108 40,90 Q42,64 6,82Z" fill="{shroud}" stroke-width="4"/><path d="M-4,88 L-16,124 L-4,118 M6,88 L18,120 L24,112" fill="none" stroke="{INK}" stroke-width="9"/><path d="M-4,88 L-16,124 M6,88 L18,120" stroke="{shroud}" stroke-width="4"/></g>'
    lx_ = look[0]; o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face": return o + f'<g opacity="{alpha}">{halo(0, 0, 220, glowc)}{head()}</g></g>'
    w = sn(t * 2.2) * 22; o += f'<g opacity="{alpha}" transform="translate(0,{hov:.1f})">' + halo(0, -300, 380, glowc, .3)
    o += sh(f"M-60,-336 Q-124,-160 {-150 + w:.0f},-6" + hem(150 + int(w), -6, t, 7, 16, 40) + " Q124,-160 60,-336Z", shroud, sx=20, extra=folds(((-34, -320, -104 + w, 10, 12), (-12, -310, -44 + w, 10, 12), (12, -310, 22 + w, 10, 13), (36, -320, 96 + w, 10, 12)), shroud)) + '<g opacity=".8">' + "".join(ln(f"M{a},{b} q14,10 26,2 m-22,-2 v10 m10,-7 v10 m9,-10 v8", SD, 3.5) for a, b in ((-70, -120), (30, -190))) + '</g>'
    o += f'<g transform="translate(0,-330) rotate({lean:.1f})"><g transform="translate(-54,-120)">{arm(a2, e2, -1)}</g>' + sh("M-58,14 Q-60,-60 -66,-110 Q-60,-150 0,-156 Q60,-150 66,-110 Q60,-60 58,14 Q0,28 -58,14Z", shroud, sx=16, extra=folds(((-34, -130, -28, 20, 8), (30, -130, 24, 20, 8)), shroud) + ln("M0,-110 V10", SD, 4) + "".join(f'<circle cx="0" cy="{-90 + i * 30}" r="4.5" fill="#f4f6fa" stroke="{INK}" stroke-width="2.5"/>' for i in range(3)))
    return o + f'<g transform="translate(0,-196)">{head()}</g><g transform="translate(54,-120)">{arm(a1, e1, 1)}</g></g></g></g>'


# ------------------------------------------------------------------ Piasa
def piasa(x, y, s=1.0, t=0.0, mode="fly", flip=False, look=(0.0, 0.0), col="#2f6b5a", col2="#a83a2c", eyec="#ff3a2a"):
    """Winged horned river monster, scaly, long tail, faces RIGHT. mode: fly (body centre at (x, y)) | perch (claws at (x, y), ~520 tall) | roar | face (head only)."""
    f = -1 if flip else 1; lx, ly = look; bl = .1 if (t % 3.1) < .12 else 1.0; roar = mode == "roar"; mo = (.6 + .4 * sn(t * 6)) if roar else 0.0; HN = "#d8cba4"; YL = "#d8a84a"; dk = tint(col, -.45)

    def head(sc):
        h = f'<g transform="scale({sc}) rotate({sn(t * 1.2) * 4 + lx * 4:.1f})">'
        for g in (-1, 1): h += f'<g transform="scale({g},1)">' + sh("M30,-84 Q74,-116 88,-150 Q104,-190 86,-236 Q142,-190 130,-130 Q116,-80 62,-56Z", HN, w=6, sx=6, sy=8, extra=ln("M52,-100 Q72,-88 80,-66 M80,-128 Q102,-114 110,-92 M94,-156 Q118,-146 130,-124 M98,-186 Q118,-182 130,-164", tint(HN, -.5), 5) ) + ln("M54,-98 Q74,-116 86,-90 M96,-160 Q112,-160 122,-146", tint(HN, -.6), 0) + sh("M70,-50 Q104,-74 130,-66 Q122,-34 78,-18Z", col, w=5, extra=f'<path d="M80,-46 Q104,-60 118,-58 Q108,-38 84,-28Z" fill="{col2}"/>') + '</g>'
        # mane / beard
        h += sh(fur(((-88, -30), (-60, -100), (0, -122), (60, -100), (88, -30), (90, 40), (44, 96), (0, 128), (-44, 96), (-90, 40)), 22, 30, 131), col2, "fur", (-90, -110, 90, 120), 131, 6, sx=14)
        h += "".join(f'<path transform="translate({a},{b}) rotate({r})" d="M-14,16 Q-10,-18 2,-46 Q14,-14 14,16Z" fill="{c}" stroke-width="5"/>' for a, b, r, c in ((-30, -98, -18, YL), (30, -98, 18, YL), (0, -106, 0, col2)))
        h += sh("M-74,-24 Q-82,-92 -30,-100 Q0,-92 30,-100 Q82,-92 74,-24 Q72,10 50,30 L44,58 Q0,76 -44,58 L-50,30 Q-72,10 -74,-24Z", col, "scale", (-80, -100, 80, 70), 132, 6, sx=14, extra=f'<path d="M-12,-104 L-16,-30 Q-34,10 -26,60 H26 Q34,10 16,-30 L12,-104Z" fill="{YL}" opacity=".85"/>' + ln("M-50,-88 q8,20 -4,34 M50,-88 q-8,20 4,34 M-10,-70 h20 M-12,-52 h24", dk, 5))
        for ex in (-40, 40): h += eye(ex, -34, 24, eyec, look, bl, True, 20, .5)
        for g in (-1, 1): h += sh(f"M{g * 6},-40 Q{g * 24},-66 {g * 70},-72 Q{g * 78},-60 {g * 62},-54 Q{g * 32},-50 {g * 12},-24Z", dk, w=5, sx=3, sy=4)
        h += sh("M-28,10 Q-30,-10 0,-10 Q30,-10 28,10 Q16,24 0,22 Q-16,24 -28,10Z", tint(col, .12), w=5, sx=5, sy=6) + '<path d="M-16,6 q6,-8 10,2 q-4,8 -10,-2Z M16,6 q-6,-8 -10,2 q4,8 10,-2Z" fill="#0a0808" stroke-width="3"/>'
        if mo > .05: h += f'<path d="M-46,28 Q0,18 46,28 Q48,{52 + 48 * mo:.0f} 0,{58 + 54 * mo:.0f} Q-48,{52 + 48 * mo:.0f} -46,28Z" fill="#3a0a10" stroke-width="5.5"/><path d="M-22,{54 + 50 * mo:.0f} Q0,{40 + 20 * mo:.0f} 22,{54 + 50 * mo:.0f}Z" fill="#c8505a" {ND}/>' + teeth(((-34, 28, 1.6), (-18, 25, .8), (-6, 24, .7), (6, 24, .7), (18, 25, .8), (34, 28, 1.6)), 22) + teeth(((-28, 50 + 46 * mo, 1.2), (28, 50 + 46 * mo, 1.2)), -20)
        else: h += ln("M-48,30 Q-20,46 0,38 Q20,46 48,30", INK, 6) + teeth(((-32, 37, 1.3), (-14, 41, .7), (14, 41, .7), (32, 37, 1.3)), 17)
        for g in (-1, 1):
            for k, q in enumerate((-8, 14)): m = f"M{g * 52},{22 + q * .5:.0f} Q{g * 120},{10 + q * 2:.0f} {g * 170},{40 + q * 2 + sn(t * 3 + k) * 8:.0f}"; h += ln(m, INK, 10) + ln(m, YL, 5)
        return h + '</g>'
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face": return o + f'<g transform="translate(0,{sn(t * 1.5) * 6:.1f})">{head(1.3)}</g></g>'
    fly = mode == "fly"; q = sn(t * 1.6)
    kf = (.15 + .85 * sn(t * 5 - .5)) if fly else (.55 + .5 * q if roar else .32 + .08 * sn(t * 1.3)); kn = (.15 + .85 * sn(t * 5)) if fly else (.6 + .55 * sn(t * 1.6 + .4) if roar else .38 + .08 * sn(t * 1.3 + .5))
    bob = sn(t * 5 + 1.2) * 14 if fly else sn(t * 1.8) * 3; tilt = sn(t * 5 + 1.2) * 4 if fly else 0

    def wing(k, dim):
        c, c2, c3 = (tint(col, -.35), tint(col2, -.35), tint(YL, -.4)) if dim else (col, col2, YL); w = ""
        tips = [(-52, -318), (-112, -330), (-172, -316), (-226, -282), (-264, -232), (-278, -172), (-258, -112), (-206, -66)]
        for i, (a, b) in enumerate(tips):                                          # long feathers, painted like the rock mural
            b *= k; bx, by = -12 - i * 14, (-150 + i * 18) * k; L = _m.hypot(a - bx, b - by) + 1e-3; nx, ny = -(b - by) / L * 21, (a - bx) / L * 21
            w += sh(f"M{bx + nx:.0f},{by + ny:.0f} Q{(a + bx) / 2 + nx * 1.5:.0f},{(b + by) / 2 + ny * 1.5:.0f} {a:.0f},{b:.0f} Q{(a + bx) / 2 - nx * 1.5:.0f},{(b + by) / 2 - ny * 1.5:.0f} {bx - nx:.0f},{by - ny:.0f}Z", (c2, c3, c)[i % 3], w=5, sx=5, extra=ln(f"M{bx:.0f},{by:.0f} L{a * .9 + bx * .1:.0f},{b * .9 + by * .1:.0f}", tint(c2, -.5), 4))
        for i in range(6): a, b = -40 - i * 26, (-190 + i * 22) * k; w += f'<ellipse cx="{a}" cy="{b:.0f}" rx="24" ry="{max(9, 34 * abs(k)):.0f}" fill="{(c, c2)[i % 2]}" stroke-width="5" transform="rotate(-28 {a} {b:.0f})"/>'
        w += sh(f"M24,24 Q30,{-100 * k:.0f} -20,{-214 * k:.0f} Q-60,{-226 * k:.0f} -66,{-190 * k:.0f} Q-70,{-80 * k:.0f} -60,20 Q-20,44 24,24Z", c, "scale", (-70, -210, 30, 40), 133, 6, sx=10)
        return f'<g transform="translate(-10,-62)">{w}</g>'
    o += (shadow(150, 16) if not fly else "") + f'<g transform="translate(0,{(0 if fly else -200) + bob:.1f}) rotate({tilt:.1f})">'
    sw = sn(t * (5 if fly else 1.6) - 1) * 40; ex, ey = -410 + sw * .3, 40 + sw
    o += sh(f"M-110,-10 Q-270,{44 + sw * .6:.0f} {ex:.0f},{ey - 12:.0f} L{ex:.0f},{ey + 12:.0f} Q-270,{112 + sw * .6:.0f} -110,86Z", col, sx=4, sy=12, extra="".join(f'<path d="M{-160 - i * 50},{-20 + i * 6 + sw * .3:.0f} l24,0 l-8,150 l-24,0Z" fill="{(col2, YL)[i % 2]}" opacity=".9"/>' for i in range(5)))
    o += sh(f"M{ex + 14:.0f},{ey - 12:.0f} Q{ex - 20:.0f},{ey - 60:.0f} {ex - 104:.0f},{ey - 66:.0f} Q{ex - 66:.0f},{ey - 22:.0f} {ex - 112:.0f},{ey:.0f} Q{ex - 66:.0f},{ey + 22:.0f} {ex - 104:.0f},{ey + 66:.0f} Q{ex - 20:.0f},{ey + 60:.0f} {ex + 14:.0f},{ey + 12:.0f}Z", col2, w=5.5, sx=4, extra=ln(f"M{ex:.0f},{ey:.0f} L{ex - 80:.0f},{ey:.0f} M{ex:.0f},{ey - 8:.0f} L{ex - 76:.0f},{ey - 50:.0f} M{ex:.0f},{ey + 8:.0f} L{ex - 76:.0f},{ey + 50:.0f}", YL, 5)) + wing(kf, True)
    tal = "".join(f'<g transform="rotate({a})">' + '<path d="M-6,36 Q-4,56 4,66 Q12,54 8,34Z" fill="' + HN + '" stroke-width="3.5"/>' + f'<path d="M-9,0 L-8,38 Q0,46 9,38 L10,0Z" fill="{YL}" stroke-width="4.5"/>' + ln("M-6,16 h13 M-6,28 h13", tint(YL, -.5), 3) + '</g>' for a in ((60, 20, -18, -56) if fly else (74, 30, -30, -74)))
    for i, px in enumerate((-46, 52)):
        o += f'<g transform="translate({px},56) rotate({(40 + i * 8 + sn(t * 5) * 6) if fly else 0:.0f}) scale({.75 if fly else 1})">' + f'<g transform="translate(0,122)">{tal}</g>' + sh("M-13,70 L-11,126 H11 L13,70Z", YL, w=5, sx=5, extra=ln("M-12,88 h24 M-12,104 h24", tint(YL, -.5), 3)) + sh(fur(((-34, -30), (30, -30), (30, 40), (14, 88), (-16, 88), (-32, 40)), 8, 20, 134), col, "scale", (-34, -30, 34, 80), 134, 5.5, sx=10) + '</g>'
    o += sh("M-176,10 Q-140,-90 0,-98 Q110,-98 156,-40 Q176,30 122,84 Q0,122 -122,84 Q-190,64 -176,10Z", col, "scale", (-176, -98, 160, 110), 135, 7, sx=14, sy=20, extra=f'<path d="M-120,64 Q0,110 150,20 L150,140 H-140Z" fill="{YL}"/>' + ln("M-70,84 q6,16 2,34 M-30,90 q6,16 2,34 M12,90 q6,16 2,34 M54,82 q8,14 4,34 M92,64 q8,16 6,34", col2, 7))
    o += sh("M80,-50 Q150,-100 150,-180 L236,-166 Q236,-50 150,40Z", col, "scale", (80, -180, 236, 30), 136, 6.5, sx=12, extra=f'<path d="M150,50 Q226,-50 218,-170 L250,-166 Q250,-40 170,50Z" fill="{YL}"/>') + "".join(f'<path d="M{a},{b} q-34,-14 -44,-44 q30,2 56,22Z" fill="{col2}" stroke-width="5"/>' for a, b in ((104, -56), (134, -94), (150, -140)))
    return o + f'<g transform="translate(205,{-215 + sn(t * 1.1) * 4:.1f})">{head(.86)}</g>{wing(kn, False)}</g></g>'


# ------------------------------------------------------------------ El Sombreron
def sombreron(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), suit="#20202c", trim="#c8ccd8", skin="#d8b48a"):
    """Tiny man in black with a huge hat, silver buttons and a guitar, ~330 tall incl. hat, feet at (x, y), faces RIGHT. mode: walk | play | braid | flee."""
    f = -1 if flip else 1; lx, ly = look; W = mode == "walk"; F = mode == "flee"; ph = t * (5.2 if W else 10); bob = lean = la = ra = lk = rk = 0.0; suit = "#20202c" if suit == "#15151c" else suit
    if W or F: am = 26 if W else 44; la, ra = sn(ph) * am, -sn(ph) * am; lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 1.3 + _m.pi)) * 30; bob = -abs(sn(ph)) * (6 if W else 12); lean = 3 if W else 13
    elif mode == "play": bob = sn(t * 2.4) * 3; lean = sn(t * 1.6) * 4
    elif mode == "braid": bob = sn(t * 2) * 2; lean = 6 + sn(t * 1.4) * 2
    bl = .1 if (t % 3.4) < .12 else 1.0; BT = lambda a, b, r=4.5: f'<circle cx="{a}" cy="{b}" r="{r}" fill="{trim}" stroke-width="2.5"/><circle cx="{a - 1.2}" cy="{b - 1.4}" r="{r * .35:.1f}" fill="#fff" {ND}/>'

    def leg(g, a, k):
        return (f'<g transform="translate({g * 13},-104) rotate({a:.1f})"><g transform="translate(0,52) rotate({k:.1f})">' + sh("M-13,30 L11,30 L12,40 Q34,42 36,53 L-13,53Z", "#0c0c12", w=4.5, sx=5, lt=.7) + '<path d="M-14,48 h-9 M-23,42 l0,12 M-28,48 h10" stroke="' + trim + '" stroke-width="3"/>' + sh("M-11,-6 L-16,38 Q0,46 17,38 L11,-6Z", suit, w=4.5, sx=5) + BT(6, 6, 3) + BT(8, 18, 3) + BT(9, 30, 3) + '</g>' + sh(limbd(54, 14, 11, 1.05), suit, w=4.5, sx=6) + BT(8, 14, 3) + BT(8, 28, 3) + BT(8, 42, 3) + '</g>')

    def guitar(gx, gy, r, k=1.0):
        g = f'<g transform="translate({gx},{gy}) rotate({r:.1f}) scale({k})"><path d="M-9,-66 L-8,-138 H4 L5,-66Z" fill="#4a2c18" stroke-width="4"/><path d="M-13,-160 L9,-160 L6,-136 L-10,-136Z" fill="#6a3a1c" stroke-width="4"/>' + "".join(f'<circle cx="{q}" cy="{b}" r="3.5" fill="{trim}" stroke-width="2"/>' for q in (-15, 11) for b in (-154, -145))
        g += sh("M-14,-72 Q-38,-72 -36,-50 Q-34,-40 -40,-32 Q-52,-14 -44,4 Q-30,18 -2,18 Q26,18 40,4 Q48,-14 36,-32 Q30,-40 32,-50 Q34,-72 10,-72Z", "#a85a28", w=5, sx=7, extra='<path d="M-14,-66 Q-30,-66 -28,-50 Q-27,-38 -34,-28 Q-42,-12 -36,0 Q-24,10 -2,10" fill="none" stroke="#e0a050" stroke-width="3"/>')
        return g + '<circle cx="-2" cy="-30" r="12" fill="#1a0e08" stroke="#e0c070" stroke-width="4"/><path d="M-14,0 h24" stroke-width="7"/>' + "".join(ln(f"M{-7 + i * 3.4:.1f},-134 V0", "#e8e4d4", 1.3) for i in range(4)) + ln("M-8,-84 h12 M-8,-98 h12 M-8,-112 h12 M-8,-124 h12", trim, 2) + '</g>'

    def arm(px, a, e, th=1):
        return (f'<g transform="translate({px},-112) rotate({a:.1f})"><g transform="translate(0,42) rotate({e:.1f})"><g transform="translate(0,38)">{hand(skin, th, None, .62, 3)}</g><path d="M-11,32 h22 v8 h-22Z" fill="#ece8dc" stroke-width="3"/>{sh("M-10,-5 L-13,34 Q0,40 13,34 L10,-5 Q0,-12 -10,-5Z", suit, w=4.5, sx=5)}{BT(-6, 28, 2.6)}{BT(2, 30, 2.6)}</g>{sh(limbd(44, 14, 10, 1.1), suit, w=4.5, sx=6)}<path d="M-14,-4 Q-12,-15 0,-16 Q12,-15 14,-4" fill="none" stroke="{trim}" stroke-width="4"/></g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>{shadow(48, 8)}<g transform="translate(0,{bob:.1f})">{leg(-1, la, lk)}{leg(1, ra, rk)}<g transform="translate(0,-100) rotate({lean:.1f})">'
    if W or F: o += guitar(-14, -82, -34 + sn(ph) * 6)
    A = {"play": (-118 + sn(t * 1.4) * 4, -10), "braid": (-150 + sn(t * 6) * 18, -28 + sn(t * 7) * 24), "flee": (ra * 1.2, -50)}.get(mode, (ra * .9, -14)); B = {"play": (-14 + sn(t * 11) * 9, 62 + sn(t * 11 + 1) * 12), "braid": (-135 + sn(t * 6 + 1.5) * 18, -34 + sn(t * 7 + 1) * 24), "flee": (-165 + sn(t * 12) * 6, -70)}.get(mode, (la * .9, -14))
    if mode != "play": o += arm(-26, *A, -1)
    o += sh("M-28,8 Q-24,-50 -32,-96 Q-32,-122 0,-126 Q34,-122 34,-96 Q26,-50 29,8 Q0,16 -28,8Z", suit, w=5, sx=8, extra='<path d="M-10,-128 L1,-30 L12,-128Z" fill="#ece8dc"/>') + f'<path d="M-29,-4 Q0,4 30,-4 L30,8 Q0,16 -29,8Z" fill="#a8242e" stroke-width="4"/><path d="M-13,-122 Q-20,-60 -8,0 M15,-122 Q22,-60 10,0" fill="none" stroke="{trim}" stroke-width="4"/>' + "".join(BT(-16, -90 + i * 22) + BT(18, -90 + i * 22) for i in range(4)) + '<path d="M1,-112 Q-20,-124 -20,-108 Q-18,-98 1,-108 Q22,-98 24,-108 Q22,-124 1,-112Z" fill="#a8242e" stroke-width="3.5"/>'
    if mode == "play": o += arm(-26, -60 + sn(t * 1.4) * 4, -62, -1).replace("translate(-26,-112)", "translate(24,-112)", 1) + guitar(8, -46, 76 + sn(t * 1.6) * 3, 1.05)
    hr = sn(t * 1.2) * 3 + lx * 4 + (sn(t * 2.4) * 5 - 4 if mode == "play" else 0)
    o += f'<g transform="translate(1,-136) rotate({hr:.1f})"><path d="M-30,-14 Q-38,14 -28,22 L-20,8Z M30,-14 Q38,14 28,22 L20,8Z" fill="#17131a" stroke-width="4"/><g transform="translate(0,-9) scale(.68)">' + gface(skin, t, look, bl, "live", "#5a1a14", "open" if F else "line", .7, "#17131a", hollow=False, mean=-8 if F else 16) + '</g>'
    if not F: o += '<path d="M-13,12 Q1,25 15,12 Q1,17 -13,12Z" fill="#efe6c8" stroke-width="3"/>'
    o += '<path d="M0,4 Q-9,1 -15,8 Q-22,12 -25,4 Q-23,17 -13,14 Q-5,13 0,8 Q5,13 13,14 Q23,17 25,4 Q22,12 15,8 Q9,1 0,4Z" fill="#17131a" stroke-width="2.5"/><path d="M-4,28 L0,44 L5,28Z" fill="#17131a" stroke-width="2.5"/><path d="M-44,-34 Q0,-14 44,-34 L38,-20 Q0,-2 -38,-20Z" fill="#000" opacity=".4" ' + ND + '/>'
    HT = "#17171f"; o += f'<g transform="translate(0,-60) rotate({sn(t * 3) * 2 if F else 0:.1f})">' + sh("M-34,4 Q-36,-46 -18,-90 Q-8,-102 0,-92 Q8,-102 18,-90 Q36,-46 34,4Z", HT, w=5, sx=8, lt=.6, extra=ln("M0,-90 V-20", "#05050a", 5) + ln("M-20,-70 q8,10 0,20 q-8,10 0,20 M20,-70 q-8,10 0,20 q8,10 0,20", trim, 3))
    o += sh("M-152,-12 Q-158,-26 -140,-24 Q-80,2 0,2 Q80,2 140,-24 Q158,-26 152,-12 Q130,26 0,28 Q-130,26 -152,-12Z", HT, w=5, sx=4, sy=10, lt=.6, extra=ln("M-140,-12 Q-90,16 0,18 Q90,16 140,-12", trim, 3.5) + "".join(f'<circle cx="{a}" cy="{12 - a * a * .0012:.0f}" r="3.4" fill="{trim}"/>' for a in range(-110, 111, 22))) + f'<path d="M-35,-8 Q0,6 35,-8 L35,4 Q0,18 -35,4Z" fill="{trim}" stroke-width="4"/>' + "".join(f'<path d="M{a},{3 - abs(a) * .1:.0f} l5,-5 l5,5 l-5,5Z" fill="#a8242e" stroke-width="1.5"/>' for a in (-26, -5, 16)) + '</g></g>'
    return o + arm(26, *B) + '</g></g></g>'


# ------------------------------------------------------------------ Tokoloshe
def tokoloshe(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), alpha=1.0, k=0.0, eyec="#ffe04a", **kw):
    """Hairy dwarf spirit with long arms and big ears, ~290 tall, feet at (x, y), faces RIGHT. mode: walk | creep | run | stand | swallow (k 0..1) | whisper | jump | peek."""
    c, c2 = kw.get("fur", "#4e4338"), kw.get("fur2", "#a08a6e"); f = -1 if flip else 1; lx, ly = look; ph = t * {"walk": 6.5, "creep": 4.2, "run": 11.0}.get(mode, 0); bob = lean = la = ra = lk = rk = 0.0; al, el = 12 + sn(t * 1.5) * 3, -10.0; ar, er = -12 - sn(t * 1.5) * 3, 10.0; mo = .15; e = 0
    if mode in ("walk", "creep", "run"):
        i = ("walk", "creep", "run").index(mode); am = (30, 22, 46)[i]; la, ra = sn(ph) * am, -sn(ph) * am; lk, rk = max(0, sn(ph + 1.3)) * 36, max(0, sn(ph + 1.3 + _m.pi)) * 36; bob = -abs(sn(ph)) * (8, 4, 14)[i]; lean = (8, 24, 18)[i]
        if i == 1: al, el, ar, er = -52 + sn(ph) * 10, -34, -64 - sn(ph) * 10, -30
        else: al, ar = ra * .9, la * .9; er = -10
    elif mode == "swallow": e = cl(k * 2) * (1 - cl((k - .72) * 5)); ar, er = -70 * e - 6, -130 * e - 10; mo = .12 + (.9 if .28 < k < .66 else 0); lean = 4 + (10 if .7 < k < .85 else 0)
    elif mode == "whisper": lean = 16 + sn(t * 1.4) * 3; ar, er, al, el = -78, -125, -34, -20; mo = .3 + abs(sn(t * 9)) * .5; bob = sn(t * 2) * 3
    elif mode == "jump": bob = -abs(sn(t * 4.6)) * 80; al = ar = -150 + sn(t * 9) * 16; el = er = -18; la, ra = sn(t * 9) * 22, -sn(t * 9) * 22; lk = rk = 30; mo = .6
    elif mode == "peek": al = ar = -40; el = er = -125; bob = sn(t * 1.8) * 3
    else: bob = sn(t * 1.8) * 2.5
    bl = .1 if (t % 3.1) < .12 else 1.0; SK = tint(c2, -.15)

    def leg(g, a, q, sd):
        ft = "".join(f'<ellipse cx="{24 + i * 8}" cy="{8 - (2 - i)}" rx="7.5" ry="8" fill="{SK}" stroke-width="3.5"/>' for i in range(3)) + f'<path d="M-14,-10 Q-20,14 -8,15 L26,15 Q32,6 24,0 Q14,-10 6,-12Z" fill="{SK}" stroke-width="4.5"/>'
        return f'<g transform="translate({g * 20},-88) rotate({a:.1f})"><g transform="translate(0,42) rotate({q:.1f})"><g transform="translate(0,34)">{ft}</g>{sh(flimb(34, 18, 15, 8, sd), c, "fur", (-18, -10, 18, 36), sd, 5, sx=7)}</g>{sh(flimb(44, 23, 17, 8, sd + 1), c, "fur", (-22, -14, 22, 44), sd + 1, 5, sx=8)}</g>'

    def arm(g, a, q, sd, th):
        pb = '<ellipse cx="4" cy="38" rx="11" ry="9" fill="#b8b4a8" stroke-width="3.5"/>' if mode == "swallow" and g > 0 and k < .55 else ""
        return f'<g transform="translate({g * 38},-174) rotate({a:.1f})"><g transform="translate(0,64) rotate({q:.1f})"><g transform="translate(0,60)">{pb}{hand(SK, th, "#2a2018", .95, 7)}</g>{sh(flimb(62, 16, 13, 8, sd), c, "fur", (-16, -8, 16, 62), sd, 5, sx=6)}</g>{sh(flimb(68, 20, 15, 8, sd + 1), c, "fur", (-20, -12, 20, 68), sd + 1, 5, sx=8)}</g>'
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>{shadow(66, 10)}<g transform="translate(0,{bob:.1f})"><g transform="translate(0,-86) rotate({lean:.1f}) translate(0,86)">{arm(-1, al, el, 141, -1)}</g>{leg(-1, la, lk, 143)}{leg(1, ra, rk, 145)}<g transform="translate(0,-86) rotate({lean:.1f}) translate(0,86)">'
    o += sh(fur(((-38, -76), (-56, -124), (-42, -184), (0, -208), (42, -184), (56, -124), (38, -76), (0, -62)), 11, 22, 147), c, "fur", (-50, -200, 50, -66), 147, 5.5, sx=13, extra=f'<path d="{fur(((-22, -170), (22, -170), (30, -120), (0, -78), (-30, -120)), 6, 18, 148)}" fill="{c2}"/>') + ln("M-30,-186 Q0,-160 30,-186", INK, 6) + "".join(f'<g transform="translate({a},{-174 + 12 - a * a * .012:.0f})"><path d="M-4,-5 L0,15 L5,-5Z" fill="#efe6c8" stroke-width="2.5"/></g>' for a in (-22, -11, 0, 11, 22))
    tw = 7 if (t % 2.3) < .2 else 0; o += f'<g transform="translate(4,-222) rotate({sn(t * 1.1) * 3 + lx * 5:.1f})">'
    for g in (-1, 1): o += f'<g transform="scale({g},1) rotate({tw})">' + sh("M34,-20 Q70,-68 124,-66 Q116,-26 88,-20 Q74,6 40,10Z", SK, w=5, sx=5, extra='<path d="M46,-12 Q74,-46 110,-54 Q98,-28 80,-26 Q66,-4 46,0Z" fill="#9a5a5a"/>') + '<path d="M100,-24 a8,8 0 1 0 6,10" fill="none" stroke="#e0b040" stroke-width="4"/></g>'
    o += sh(fur(((-52, -8), (-48, -42), (-20, -58), (0, -74), (20, -58), (48, -42), (52, -8), (40, 34), (0, 54), (-40, 34)), 11, 20, 149), c, "fur", (-50, -60, 50, 50), 149, 5.5, sx=11)
    o += sh("M-42,-18 Q-38,-38 -20,-32 Q0,-24 20,-32 Q38,-38 42,-18 Q46,14 32,30 Q0,48 -32,30 Q-46,14 -42,-18Z", c2, w=4.5, sx=8, extra=ln("M-38,8 Q-28,14 -28,28 M38,8 Q28,14 28,28 M-10,-22 h20", tint(c2, -.5), 3.5))
    for ex in (-20, 20): o += eye(ex, -10, 16, eyec, look, bl, True, 10, .4, ry=.95)
    o += sh("M-42,-22 Q-22,-38 0,-22 Q22,-38 42,-22 Q36,-12 20,-18 Q6,-22 0,-10 Q-6,-22 -20,-18 Q-36,-12 -42,-22Z", tint(c2, -.12), w=4, sx=2, sy=4) + f'<path d="M-15,10 Q-12,-4 0,-3 Q12,-4 15,10 Q8,15 0,12 Q-8,15 -15,10Z" fill="{tint(c2, -.2)}" stroke-width="4"/><path d="M-8,8 h4 M4,8 h4" stroke-width="5"/>'
    return o + f'<path d="M-27,21 Q0,14 27,21 Q26,{26 + 22 * mo:.0f} 0,{28 + 26 * mo:.0f} Q-26,{26 + 22 * mo:.0f} -27,21Z" fill="#2a0a10" stroke-width="4"/>' + teeth(((-19, 21, 1), (-7, 19, .7), (7, 19, .7), (19, 21, 1)), 11) + teeth(((-13, 27 + 21 * mo, .7), (13, 27 + 21 * mo, .7)), -8) + f'</g>{arm(1, ar, er, 151, 1)}</g></g></g>'


# ------------------------------------------------------------------ jackalope
def jackalope(x, y, s=1.0, t=0.0, mode="sit", flip=False, look=(0.0, 0.0), alpha=1.0, sing=0.0, antler="#d2bc94", eyec="#c8801e", **kw):
    """Antlered jackrabbit, feet at (x, y), faces RIGHT, ~330 tall with antlers. mode: sit | hop | sing | stare. sing=1 also opens the mouth in other modes."""
    c, c2 = kw.get("fur", "#a08060"), kw.get("fur2", "#e6d6b8"); f = -1 if flip else 1; lx, ly = look; up = {"sit": -26, "sing": -64, "stare": -12, "hop": -14}[mode]; hop = lg = 0.0
    if mode == "hop": q = t * 5.2; hop = -abs(sn(q)) * 110; up = -14 + sn(q) * 24; lg = max(0, sn(q))
    up += sn(t * 1.7) * 2; mo = (.25 + abs(sn(t * 7.5)) * .75) * (1.0 if mode == "sing" else sing); bl = .1 if (t % 3.3) < .12 else 1.0; er = sn(t * 2.3) * 7 + (sn(t * 17) * 4 if (t % 2.7) < .35 else 0); ht = (-26 if mode == "sing" else 0) + ly * 6 + sn(t * .9) * 3; dk = tint(c, -.5)
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}><ellipse cx="20" cy="4" rx="{128 + hop * .4:.0f}" ry="11" fill="#000" opacity=".32" {ND}/><g transform="translate(0,{hop:.1f})">'
    fl = -10 - lg * 60
    pw = lambda q: f'<g transform="translate(112,14) rotate({fl + q - up * .55:.1f})">' + sh("M-13,-14 Q-10,30 -8,46 L-10,60 L24,62 Q30,50 12,44 Q10,20 15,-14Z", c, "fur", (-12, 0, 12, 50), 160, 5, sx=6, extra=ln("M8,54 v8 M16,54 v7", dk, 3)) + '</g>'
    o += sh(fur(((-116, -62), (-104, -90), (-82, -88), (-70, -62), (-84, -42), (-106, -42)), 9, 15, 161), "#f4efe2", w=5, sx=7)
    o += f'<g transform="translate(-24,-60) rotate({up:.1f})">{pw(14)}'
    o += sh(fur(((-60, -30), (0, -58), (80, -56), (140, -40), (164, 0), (120, 40), (40, 48), (-50, 40)), 9, 22, 162), c, "furx", (-60, -56, 160, 44), 162, 6, sx=8, sy=14, extra=f'<path d="{fur(((60, 18), (110, 0), (170, -30), (180, 20), (120, 60), (20, 60)), 7, 20, 163)}" fill="{c2}"/>') + '</g>'
    o += f'<g transform="rotate({-lg * 14:.1f} -30 -30)">' + sh("M-30,-30 Q30,-34 84,-28 Q112,-24 108,-8 Q104,0 88,0 H-30 Q-50,-14 -30,-30Z", c, "furx", (-20, -30, 60, 0), 164, 5.5, sx=5, sy=8, extra=ln("M88,-22 v18 M98,-20 v16", dk, 3.5)) + '</g>' + sh(fur(((-104, -50), (-88, -96), (-40, -118), (12, -96), (32, -50), (10, -14), (-60, -6), (-96, -20)), 10, 24, 165), c, "furx", (-100, -110, 30, -10), 165, 6, sx=12, extra=ln("M-6,-86 Q26,-50 -10,-18", dk, 5))
    o += f'<g transform="translate(-24,-60) rotate({up:.1f})">{pw(0)}<g transform="translate(150,-18) rotate({-up * .55 + ht:.1f})">'
    o += sh(fur(((-52, 10), (-20, 20), (20, 34), (0, 62), (-40, 70), (-66, 44)), 10, 18, 166), c2, "fur", (-60, 10, 20, 66), 166, 5, sx=8)
    ear = lambda px, r: f'<g transform="translate({px},-32) rotate({r:.1f})">' + sh("M-17,6 Q-30,-80 0,-146 Q32,-90 17,6Z", c, "fur", (-18, -130, 20, 0), 167, 5.5, sx=7, extra='<path d="M-8,0 Q-16,-76 2,-124 Q20,-80 9,0Z" fill="#c88a86"/><path d="M-20,-112 L0,-152 L22,-112Z" fill="#2a2018"/>') + '</g>'

    def ant(px, r, k):
        d = "M0,6 Q-10,-40 6,-76 Q14,-100 6,-128 M-3,-32 Q-24,-46 -30,-72 M5,-72 Q28,-78 40,-104 M9,-96 Q-8,-108 -14,-130"
        return f'<g transform="translate({px},-36) rotate({r}) scale({k})" fill="none"><path d="{d}" stroke-width="20"/><path d="{d}" stroke="{antler}" stroke-width="11"/><path d="M-3,0 Q-13,-40 3,-76" stroke="{tint(antler, .45)}" stroke-width="3"/><path d="M-7,0 q8,4 14,0 M-6,-12 q6,4 12,0" stroke="{tint(antler, -.5)}" stroke-width="3"/></g>'
    o += ear(-26, -34 - er) + ant(-6, -14, .9)
    o += sh(fur(((-54, -4), (-40, -40), (0, -50), (34, -36), (62, -6), (66, 18), (40, 36), (0, 42), (-40, 34)), 8, 19, 168), c, "furx", (-50, -44, 60, 36), 168, 6, sx=8, sy=9, extra=f'<path d="M10,16 Q30,2 70,6 V50 H0Z" fill="{c2}"/><ellipse cx="14" cy="-10" rx="27" ry="25" fill="{c2}"/>')
    if mo > .05: o += f'<path d="M34,24 Q54,20 66,18 Q64,{28 + 24 * mo:.0f} 46,{32 + 24 * mo:.0f} Q32,{30 + 16 * mo:.0f} 34,24Z" fill="#3a1016" stroke-width="4"/><path d="M52,20 h12 v{8 + 6 * mo:.0f} h-12Z M58,20 v{7 + 6 * mo:.0f}" fill="#f8f4e4" stroke-width="2.5"/>'
    else: o += ln("M64,18 Q56,30 40,26", INK, 4.5) + '<path d="M55,24 h9 v8 h-9Z" fill="#f8f4e4" stroke-width="2.5"/>'
    o += '<path d="M54,2 Q66,-4 74,4 Q72,16 62,16 Q54,12 54,2Z" fill="#d88a90" stroke-width="4"/>' + eye(16, -11, 20, eyec, look, bl, False, -14, .1, ry=.95) + "".join(f'<path d="M50,{14 + i * 5} q40,{-8 + i * 8} 72,{-14 + i * 14 + sn(t * 5 + i) * 4:.0f}" fill="none" stroke="#fff" stroke-width="2.6"/>' for i in range(3))
    return o + ant(12, 12, 1.0) + ear(-12, -16 + er) + '</g></g></g></g>'


# ------------------------------------------------------------------ hoop snake
def _body2(pts, w, c, c2, taper=True):
    n = len(pts); L, R, M, B = [], [], [], []; bands = ""
    for i, (px, py) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]; q = _m.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / q, (b[0] - a[0]) / q; r = w / 2 * (min(1, .35 + i / n * 2.4) if taper else 1)
        L.append((px + nx * r, py + ny * r)); R.append((px - nx * r, py - ny * r)); M.append((px + nx * r * .3, py + ny * r * .3)); B.append((px + nx * r * .6, py + ny * r * .6))
        if i % 4 == 2 and i < n - 2: g = 1.05; bands += f"M{px + nx * r * g:.0f},{py + ny * r * g:.0f} L{px - nx * r * g:.0f},{py - ny * r * g:.0f} "
    P = lambda z: "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in z); d = P(L + R[::-1]) + "Z"
    return f'<path d="{d}" fill="{c}" stroke-width="12"/><path d="{d}" fill="{c}" {ND}/><path d="{bands}" fill="none" stroke="{tint(c, -.6)}" stroke-width="17" stroke-linecap="butt"/><path d="{bands}" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="butt"/>' + f'<path d="{P(L)}" fill="none" stroke="{tint(c2, .1)}" stroke-width="{w * .16:.0f}" opacity=".85"/>' + ln(P(R), tint(c, -.7), w * .16, .4) + f'<path d="{d}" fill="none" stroke-width="5"/>'


def _head2(x, y, ang, mo, look, bl, c, c2, t):
    """Snake head pointing along ang, side view."""
    k = -1 if 90 < (ang % 360) < 270 else 1; tg = (t * 1.7) % 1 < .45; o = f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale(1.15,{1.15 * k})">'
    if tg or mo > .3: q = sn(t * 22) * 6; o += f'<path d="M58,6 Q84,{8 + q:.0f} 98,{2 + q:.0f} L118,{-8 + q:.0f} M98,{2 + q:.0f} L118,{12 + q:.0f}" fill="none" stroke="#d8283a" stroke-width="5"/>'
    o += f'<g transform="rotate({mo * 34:.0f} -10 6)">' + sh("M-24,2 Q20,8 66,8 Q74,18 60,24 Q10,34 -26,22Z", c2, w=5, sx=3, sy=5) + '</g>'
    if mo > .2: o += f'<path d="M-4,4 L62,4 L{56 - mo * 8:.0f},{10 + mo * 34:.0f} L4,18Z" fill="#4a0c14" stroke-width="3"/>'
    o += teeth(((50, 6, 1.1), (36, 8, .8)), 15 if mo > .12 else 6)
    o += sh("M-34,-2 Q-32,-32 2,-34 Q34,-32 62,-14 Q80,-4 72,8 Q30,16 -10,12 Q-30,24 -34,-2Z", c, "scale", (-34, -34, 70, 14), 170, 5.5, sx=4, sy=8, extra=ln("M-20,-20 Q10,-28 40,-16", tint(c, -.6), 7) + ln("M-10,10 Q30,12 70,4", c2, 6)) + '<ellipse cx="64" cy="-5" rx="3.5" ry="2.6" fill="#0a0808" stroke-width="1"/>'
    return o + eye(18, -13, 13, "#ffc22a", (look[0], look[1] * k), bl, True, -12, .3, ry=.95) + '</g>'


def hoopsnake(x, y, s=1.0, t=0.0, mode="coil", flip=False, look=(0.0, 0.0), k=1.0, col="#6c7a3a", col2="#d6cc84", alpha=1.0):
    """Striped hoop snake, ground at (x, y), faces RIGHT. mode: coil | loop (k 0..1: curls into a ring) | roll (closed ring spinning) | strike (stinger stuck at (0, -150), head on the left)."""
    f = -1 if flip else 1; bl = .1 if (t % 3.3) < .12 else 1.0; R = 150; o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    sting = lambda px, py, a: f'<g transform="translate({px:.1f},{py:.1f}) rotate({a:.1f})">' + sh("M-6,-11 Q30,-14 74,2 Q30,14 -6,11Z", "#c8ced8", w=4.5, sx=2, sy=5) + f'<path d="M0,-13 v26 M10,-13 v26" stroke="{tint(col, -.5)}" stroke-width="5"/></g>'
    if mode == "coil":
        o += '<ellipse cx="-120" cy="6" rx="230" ry="13" fill="#000" opacity=".3" ' + ND + '/>'; p = [(-300 + i / 24 * 300, -20 + 12 * sn(i / 24 * 15 + t * 2.2)) for i in range(25)]; b = [(46 * sn(v * 7 - t * 2) * (.35 + v * .65) + v * 30, -20 - v * 300 + 8 * sn(t * 1.4)) for v in (i / 40 for i in range(1, 41))]; hx, hy = b[-1]
        o += sting(-300, p[0][1], 180) + _body2(p + b, 44, col, col2) + _head2(hx + 6, hy - 6, -24 + sn(t * 1.1) * 12 + look[0] * 6, .15 + .1 * abs(sn(t * 3)), look, bl, col, col2, t)
    elif mode in ("loop", "roll"):
        ro = mode == "roll"; kk = 1.0 if ro else max(.05, min(1.0, k)); E = 2 * _m.pi * kk; n = 64
        p = [((R + (sn(i * .7 + t * 6) * 4 if ro else sn(i * .5 + t * 3) * 6)) * sn(E * i / n), -R - 10 + (R + (sn(i * .7 + t * 6) * 4 if ro else sn(i * .5 + t * 3) * 6)) * cs(E * i / n)) for i in range(n + 1)]
        o += shadow(120, 11) + f'<g transform="translate(0,{-abs(sn(t * 9)) * 10 if ro else 0:.1f})">'
        if ro: o += "".join(f'<ellipse cx="{-R - 60 - i * 70}" cy="{-24 - i * 18}" rx="{40 + i * 14}" ry="{16 + i * 6}" fill="#9a8a6a" opacity="{.45 - i * .1:.2f}" {ND}/>' for i in range(4)) + "".join(ln(f"M{-R - 30 - i * 26},{-90 - i * 60} q-40,4 -90,0", "#e8e0c8", 5, .5) for i in range(4))
        an = _m.degrees(_m.atan2(-sn(E), cs(E))); ex, ey = p[-1]
        o += f'<g transform="rotate({(t * 560) % 360 if ro else 0:.1f} 0 {-R - 10})">' + sting(p[0][0] - 4, p[0][1] + 2, 180) + _body2(p, 42, col, col2) + _head2(ex, ey, an, .08 if kk >= 1 else .5 + .3 * abs(sn(t * 5)), look, bl, col, col2, t) + '</g></g>'
    else:
        p = [(-u * 460, -150 + 46 * sn(u * 9 - t * 8) * u + 30 * u * u) for u in (i / 36 for i in range(37))]; hx, hy = p[-1]
        o += sting(8, -150, 0) + _body2(p, 42, col, col2) + _head2(hx - 6, hy, 180 + sn(t * 6) * 10, .5 + .4 * abs(sn(t * 5)), look, bl, col, col2, t)
    return o + '</g>'


# ------------------------------------------------------------------ wild man of Orford
def wildman(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), k=0.0, skin="#c8a07c", hair="#5e5a46", alpha=1.0, fish=False):
    """Hairy sea-man with matted hair and beard, ~330 tall, feet at (x, y), faces RIGHT. mode: stand | thrash | eat | run | dive (k 0..1) | laugh."""
    f = -1 if flip else 1; ph = t * 11 if mode == "run" else 0; bob = lean = la = ra = lk = rk = rot = lift = 0.0; al, el = 16 + sn(t * 1.5) * 3, -12.0; ar, er = -14 - sn(t * 1.5) * 3, 12.0; mo = .12; hr = sn(t * 1.1) * 4 + look[0] * 6
    if mode == "stand": bob = sn(t * 1.8) * 3; lean = 10 + sn(t * 1.2) * 2; al, ar = 18 + sn(t * 1.3) * 5, -4 - sn(t * 1.1) * 5
    elif mode == "thrash": bob = sn(t * 13) * 7; lean = sn(t * 10) * 9; al, ar = 120 + sn(t * 11) * 40, -135 + sn(t * 9 + 1) * 45; el, er = 40 + sn(t * 12) * 30, -50 + sn(t * 8) * 30; la, ra = sn(t * 12) * 22, -sn(t * 12) * 22; lk, rk = 24, 24 + sn(t * 9) * 10; mo = .5 + abs(sn(t * 8)) * .5; hr = sn(t * 9) * 12
    elif mode == "eat": e = .5 + .5 * sn(t * 3.4); lean = 12; bob = sn(t * 3.4) * 2; ar, er = -40 + 6 * e, -112 - 66 * e; al, el = 18, -16; mo = .1 + .6 * e; hr = -4 + sn(t * 3.4) * 4; fish = True
    elif mode == "run": la, ra = sn(ph) * 46, -sn(ph) * 46; lk, rk = max(0, sn(ph + 1.3)) * 56, max(0, sn(ph + 1.3 + _m.pi)) * 56; bob = -abs(sn(ph)) * 16; lean = 22; al, ar = -sn(ph) * 40 + 6, sn(ph) * 40 - 6; el = er = -60; mo = .4
    elif mode == "dive": k = cl(k); rot = 20 + k * 75; lift = -sn(k * _m.pi) * 170; al = ar = -168; el = er = -6; la, ra = 10, 6; lk = rk = 18; mo = .6
    elif mode == "laugh": bob = sn(t * 14) * 4; lean = -10; ar, er = -150 + sn(t * 4) * 12, -25 + sn(t * 9) * 22; al, el = 24, -20; mo = .6 + abs(sn(t * 8)) * .4; hr = -14 + sn(t * 3) * 3
    bl = .1 if (t % 3.2) < .12 else 1.0; hs = lambda b, sd, n=16: "".join(ln(f"M{(r_ := random.Random(sd * 99 + i)).uniform(b[0], b[2]):.0f},{r_.uniform(b[1], b[3]):.0f} q{r_.uniform(-6, 6):.0f},8 {r_.uniform(-4, 4):.0f},17", hair, 3.6) for i in range(n)); WD = "#5a7a3a"

    def leg(g, a, q, sd):
        ft = "".join(f'<ellipse cx="{30 + i * 6}" cy="{10 - (2 - i)}" rx="6" ry="7" fill="{skin}" stroke-width="3"/>' for i in range(3)) + sh("M-15,-14 Q-22,14 -10,17 L30,17 Q36,8 26,2 Q14,-8 10,-14Z", skin, w=5, sx=5)
        return f'<g transform="translate({g * 19},-96) rotate({a:.1f})"><g transform="translate(0,48) rotate({q:.1f})"><g transform="translate(0,33)">{ft}</g>{sh(limbd(38, 15, 12, 1.2), skin, w=5, sx=6, extra=hs((-13, -4, 10, 26), sd, 14))}</g>{sh(limbd(50, 21, 15, 1.1), skin, w=5, sx=8, extra=hs((-18, -4, 14, 40), sd + 1, 16))}</g>'

    def arm(g, a, q, fz, sd):
        r = f'<g transform="translate({g * 42},-192) rotate({a:.1f})"><g transform="translate(0,64) rotate({q:.1f})"><g transform="translate(0,58)">'
        if fz: r += '<g transform="translate(-14,30) rotate(195)">' + sh("M-52,0 Q-20,-30 38,-8 L70,-30 Q62,-2 72,24 L38,8 Q-20,28 -52,0Z", "#9ab4c4", "scale", (-30, -26, 60, 24), 171, 5, sx=3, sy=8) + '<path d="M-8,-18 Q8,-36 22,-14Z" fill="#7a94a8" stroke-width="4"/><circle cx="-34" cy="-4" r="6" fill="#f4f0dc" stroke-width="3"/><circle cx="-34" cy="-4" r="2.4" fill="#0a0808" ' + ND + '/>' + ln("M-20,-12 q6,10 0,20", "#4a6474", 4) + '<path d="M10,-22 q8,6 14,0 q2,10 12,6 l-4,-14Z" fill="#a83a3a" stroke-width="3"/></g>'
        return r + hand(skin, g, "#6a5a40", 1.0, 3) + f'</g>{sh(limbd(62, 15, 11, 1.15), skin, w=5, sx=6, extra=hs((-13, 0, 10, 46), sd, 14))}</g>{sh(limbd(68, 19, 14, 1.12), skin, w=5, sx=7, extra=hs((-16, 0, 12, 50), sd + 1, 12))}</g>'
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>' + ("" if mode in ("dive", "laugh") else shadow(66, 10)) + f'<g transform="translate(0,{lift - 90 + bob:.1f}) rotate({rot:.1f}) translate(0,90)"><g transform="translate(0,-92) rotate({lean:.1f}) translate(0,92)">{arm(-1, al, el, False, 3)}</g>{leg(-1, la, lk, 5)}{leg(1, ra, rk, 7)}<g transform="translate(0,-92) rotate({lean:.1f}) translate(0,92)">'
    o += sh("M-36,-76 Q-40,-120 -48,-156 Q-58,-200 -34,-216 Q0,-228 34,-216 Q58,-200 48,-156 Q40,-120 36,-76 Q0,-62 -36,-76Z", skin, w=5.5, sx=13, extra=ln("M-34,-176 Q-16,-160 -3,-174 M34,-176 Q16,-160 3,-174 M-22,-128 h44 M-20,-112 h40 M0,-160 V-104", tint(skin, -.4), 4) + hs((-34, -200, 30, -100), 9, 34))
    w = sn(t * 2.4) * 5
    o += sh(f"M-46,-104 Q0,-88 46,-104 L52,-62 L38,-74 L{30 + w:.0f},-44 L14,-68 L{2 + w:.0f},-38 L-12,-68 L{-28 + w:.0f},-44 L-38,-72 L-52,-60Z", WD, w=5, sx=8, extra=ln("M-30,-94 q4,18 -4,34 M-6,-90 q4,20 2,40 M20,-92 q4,20 4,34", tint(WD, -.5), 4) + "".join(f'<circle cx="{a}" cy="{b}" r="4.5" fill="{tint(WD, .4)}" stroke-width="2"/>' for a, b in ((-18, -78), (8, -74), (32, -84))))
    o += f'<g transform="translate(4,-246) rotate({hr:.1f})">'
    o += sh(fur(((-48, -30), (-34, -62), (0, -74), (38, -60), (54, -24), (62, 40), (50, 92), (20, 70), (-24, 70), (-54, 96), (-66, 36)), 13, 22, 172), hair, "fur", (-64, -60, 60, 90), 172, 5.5, sx=11)
    o += f'<g transform="translate(2,-2) scale(1.02,.94)">' + gface(skin, t, look, bl, "live", "#4a6a5a", "line", 0, tint(hair, -.3), hollow=False, mean=-6 if mode in ("thrash", "laugh") else 8, blush=True) + '</g>'
    o += sh(fur(((-42, -2), (-22, 16), (2, 12), (26, 16), (46, -2), (50, 36), (30, 76), (4, 104), (-24, 78), (-46, 38)), 10, 19, 173), hair, "fur", (-40, 10, 44, 96), 173, 5, sx=9, extra=ln(f"M-20,40 q10,20 4,44 M20,36 q-2,24 -10,40", WD, 6))
    o += f'<path d="M-16,30 Q3,24 22,30 Q22,{36 + 24 * mo:.0f} 3,{38 + 28 * mo:.0f} Q-16,{36 + 24 * mo:.0f} -16,30Z" fill="#2a0a10" stroke-width="4"/>' + (f'<path d="M-9,29 h8 v7 h-8Z M4,28 h8 v8 h-8Z" fill="#d8cc94" stroke-width="2"/>' if mo > .2 else "")
    o += sh(fur(((-50, -14), (-46, -48), (-16, -70), (20, -68), (48, -44), (52, -12), (36, -34), (12, -36), (-8, -30), (-30, -34)), 9, 19, 174), hair, "fur", (-46, -66, 48, -20), 174, 5, sx=6) + ln("M-30,-58 q-14,20 -22,50 M36,-54 q14,24 18,60", WD, 7) + '<path d="M22,-62 l5,-12 l6,10 l12,-4 l-6,11 l10,8 l-13,2 l-2,12 l-8,-9 l-11,5 l4,-12 l-10,-7Z" fill="#e0784a" stroke-width="3.5"/>'
    return o + f'</g>{arm(1, ar, er, fish, 11)}</g></g></g>'


# ------------------------------------------------------------------ dokkaebi
def dokkaebi(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0, skin="#4f7f8c", skin2="#7fb0b8", hair="#1c1a26", club=True):
    """Korean goblin: horns, wild hair, tiger loincloth, studded club, ~470 tall, feet at (x, y), faces RIGHT. mode: stand | walk | wrestle | laugh | club."""
    f = -1 if flip else 1; ph = t * 5 if mode == "walk" else 0; bob = lean = la = ra = lk = rk = 0.0; al, el, ar, er = 14, -14.0, -150.0, -50.0; mo = .25; hr = sn(t * 1.1) * 3 + look[0] * 5; gl = False
    if mode == "stand": bob = sn(t * 1.7) * 3; ar, er = -116 + sn(t * 1.4) * 4, -72; al = 16 + sn(t * 1.3) * 4
    elif mode == "walk": la, ra = sn(ph) * 28, -sn(ph) * 28; lk, rk = max(0, sn(ph + 1.3)) * 34, max(0, sn(ph + 1.3 + _m.pi)) * 34; bob = -abs(sn(ph)) * 9; lean = 5; al = sn(ph) * 24; ar, er = -116 + sn(ph) * 3, -70
    elif mode == "wrestle": bob = 10 + sn(t * 5) * 5; lean = 12 + sn(t * 4.2) * 5; la, ra = -16, 20; lk, rk = 24, 28; al, el = -88 + sn(t * 4.2) * 10, -30; ar, er = -78 - sn(t * 4.2 + 1) * 12, -40; mo = .5 + .3 * abs(sn(t * 6)); club = False
    elif mode == "laugh": bob = sn(t * 15) * 5; lean = -14; al, el = 18, -20; ar, er = -128 + sn(t * 3) * 6, -30; hr = -16 + sn(t * 3) * 3; mo = .7 + .3 * abs(sn(t * 8))
    elif mode == "club": sw = sn(((t * .9) % 1) * _m.pi * 2); bob = sn(t * 2) * 3; lean = -6 + 6 * sw; al, el = 14, -18; ar, er = -136 + 18 * sw, -16 - 16 * sw; gl = True; mo = .45 + .2 * abs(sn(t * 5))
    bl = .1 if (t % 3.5) < .12 else 1.0; dk = tint(skin, -.55); NA = "#e8dcb8"

    def leg(g, a, q, sd):
        ft = "".join(f'<path d="M{34 + i * 9},{8 + i * 3} q12,2 16,10 q-12,3 -20,0Z" fill="{NA}" stroke-width="3"/>' for i in range(2)) + sh("M-19,-14 Q-28,14 -16,20 L40,20 Q50,10 38,2 Q20,-8 14,-16Z", skin, w=5.5, sx=6, extra=ln("M26,4 q5,6 2,14 M36,4 q5,6 3,13", dk, 3.5))
        return f'<g transform="translate({g * 26},-110) rotate({a:.1f})"><g transform="translate(0,54) rotate({q:.1f})"><g transform="translate(0,36)">{ft}</g>{sh(limbd(42, 20, 15, 1.2), skin, "spot", (-18, 0, 18, 42), sd, 5.5, sx=8)}</g>{sh(limbd(58, 29, 20, 1.1), skin, "spot", (-26, 0, 26, 56), sd + 1, 5.5, sx=11)}</g>'

    def clb():
        g = f'<g transform="translate(0,24) rotate({180 if mode in ("club", "laugh") else 0})">' + (halo(0, -150, 170 + sn(t * 9) * 10, "#ffd23a", .75) if gl else "")
        g += sh("M-12,40 L-14,-56 Q-52,-84 -48,-180 Q-40,-226 0,-226 Q40,-226 48,-180 Q52,-84 14,-56 L12,40 Q0,48 -12,40Z", "#8a5a2c", "bark", (-46, -220, 46, 30), 175, 6, sx=14, extra=ln("M-12,14 L12,4 M-12,28 L12,18 M-12,0 L12,-10", "#c8303a", 6))
        for a, b in ((-24, -168), (20, -184), (-4, -136), (28, -142), (-32, -122), (-4, -204), (12, -100), (-14, -92)): g += f'<path d="M{a - 11},{b + 6} Q{a - 10},{b - 8} {a},{b - 11} Q{a + 10},{b - 8} {a + 11},{b + 6} Q{a},{b + 13} {a - 11},{b + 6}Z" fill="{"#ffe07a" if gl else "#c8a04a"}" stroke-width="3.5"/><circle cx="{a - 3}" cy="{b - 3}" r="2.6" fill="#fff" {ND}/>'
        if gl: g += "".join(f'<path transform="translate({cs(i * 1.05 + t) * 90:.0f},{-150 + sn(i * 1.05 + t) * 96:.0f}) scale({.6 + .5 * abs(sn(t * 6 + i)):.2f})" d="M0,-13 L3,-3 L13,0 L3,3 L0,13 L-3,3 L-13,0 L-3,-3Z" fill="#fff0a8" {ND}/>' for i in range(6))
        return g + '</g>'

    def arm(g, a, q, c, sd):
        return f'<g transform="translate({g * 54},-232) rotate({a:.1f})"><g transform="translate(0,68) rotate({q:.1f})"><g transform="translate(0,62)">{clb() if c and club else ""}{hand(skin, g, NA, 1.15, 2)}</g>{sh(limbd(66, 21, 15, 1.15), skin, "spot", (-20, 0, 20, 64), sd, 5.5, sx=8)}{ln("M-16,50 Q0,58 16,50", INK, 15)}{ln("M-16,50 Q0,58 16,50", "#c8303a", 9)}</g>{sh(limbd(72, 28, 20, 1.15), skin, "spot", (-26, -10, 26, 70), sd + 1, 5.5, sx=10)}</g>'
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>{shadow(92, 13)}<g transform="translate(0,{bob:.1f})"><g transform="translate(0,-106) rotate({lean:.1f}) translate(0,106)">{arm(-1, al, el, False, 176)}</g>{leg(-1, la, lk, 178)}{leg(1, ra, rk, 180)}<g transform="translate(0,-106) rotate({lean:.1f}) translate(0,106)">'
    br = sn(t * 1.7) * 3
    o += sh(f"M-50,-96 Q{-74 - br:.0f},-150 -66,-206 Q-74,-256 -40,-268 Q0,-278 40,-268 Q74,-256 66,-206 Q{74 + br:.0f},-150 50,-96 Q0,-80 -50,-96Z", skin, "spot", (-60, -250, 60, -100), 182, 6, sx=18, extra=f'<ellipse cx="0" cy="-152" rx="46" ry="42" fill="{skin2}"/>' + ln("M-48,-222 Q-24,-200 -4,-220 M48,-222 Q24,-200 4,-220 M0,-216 V-196", dk, 5) + ln("M-5,-140 q5,-8 10,0", dk, 5) + ln("M-10,-128 v10 M8,-126 v9", dk, 3))
    o += sh("M-62,-106 Q0,-84 62,-106 L72,-46 L54,-58 L42,-32 L24,-54 L6,-26 L-12,-54 L-30,-32 L-46,-58 L-72,-46Z", "#e0a82c", w=5.5, sx=10, extra="".join(f'<path d="M{a},-104 q8,16 -2,28 q-8,10 0,22 l10,-4 q-4,-10 4,-18 q8,-14 0,-28Z" fill="#1c1410"/>' for a in (-52, -28, -4, 20, 44))) + ln("M-62,-104 Q0,-82 62,-104", INK, 14) + ln("M-62,-104 Q0,-82 62,-104", "#c8303a", 8)
    o += f'<g transform="translate(6,-296) rotate({hr:.1f})">'
    o += sh(fur(((-62, 6), (-78, -40), (-50, -90), (0, -108), (50, -90), (78, -40), (62, 6), (30, 30), (-30, 30)), 24, 30, 183), hair, "fur", (-70, -90, 70, 10), 183, 6, sx=8)
    for g in (-1, 1): o += f'<g transform="scale({g},1)">' + sh("M56,-20 Q86,-44 112,-38 Q100,-6 60,6Z", skin, w=5, sx=4) + '<circle cx="84" cy="-2" r="9" fill="none" stroke="#e0b040" stroke-width="5"/></g>'
    o += sh("M-60,-18 Q-60,-66 0,-68 Q60,-66 60,-18 Q66,20 48,42 Q24,62 0,62 Q-24,62 -48,42 Q-66,20 -60,-18Z", skin, "spot", (-56, -60, 56, 56), 184, 6, sx=14, extra=f'<path d="M-50,20 Q0,-8 50,20 V70 H-50Z" fill="{skin2}"/>')
    for g in (-1, 1): o += f'<g transform="scale({g},1)">' + sh("M16,-60 Q14,-92 30,-116 Q44,-134 40,-152 Q66,-122 58,-86 Q54,-64 44,-52 Q28,-50 16,-60Z", NA, w=5.5, sx=6, extra=ln("M18,-74 Q36,-70 54,-76 M24,-96 Q42,-90 58,-98 M36,-116 Q48,-112 58,-116", tint(NA, -.5), 4.5)) + '</g>' + eye(g * 25, -14, 18, "#ffd23a", look, bl, False, 10, .3)
    o += sh("M-52,-26 Q-34,-50 -4,-26 Q0,-22 4,-26 Q34,-50 52,-26 Q48,-16 30,-28 Q12,-30 6,-14 L-6,-14 Q-12,-30 -30,-28 Q-48,-16 -52,-26Z", hair, w=4, dk=0, lt=0)
    o += sh("M-10,-8 Q-28,8 -18,18 Q0,26 18,18 Q28,8 10,-8 Q0,-14 -10,-8Z", tint(skin, -.12), w=5, sx=5, sy=5) + ln("M-9,15 q3,-4 6,0 M3,15 q3,-4 6,0", INK, 4)
    o += f'<path d="M-42,24 Q0,34 42,24 Q40,{40 + 30 * mo:.0f} 0,{44 + 38 * mo:.0f} Q-40,{40 + 30 * mo:.0f} -42,24Z" fill="#2a0a10" stroke-width="5"/><path d="M-20,{41 + 32 * mo:.0f} Q0,{34 + 14 * mo:.0f} 20,{41 + 32 * mo:.0f}Z" fill="#c2505c" {ND}/>' + teeth(((-14, 28, .8), (0, 29, .8), (14, 28, .8)), 11) + teeth(((-29, 38 + 28 * mo, 1.5), (29, 38 + 28 * mo, 1.5)), -26)
    return o + f'</g>{arm(1, ar, er, True, 185)}</g></g></g>'


# ------------------------------------------------------------------ La Llorona
def llorona(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(0.0, 0.0), alpha=.92, gown="#e6edf6", hair="#0b0b12", eyec="#9fe8ff"):
    """Weeping woman ghost, ~480 tall, hem at (x, y), hovering. mode: float | wail (hands at the face) | reach | walk."""
    f = -1 if flip else 1; bob = sn(t * 1.5) * 10 - 24; al, el = 24 + sn(t * 1.3) * 5, -18.0; hr = sn(t * 1.1) * 4 + look[0] * 5; lean = 0.0; mo = .25; SK = "#c4d2dc"; HR = "#1a1a28"
    if mode == "wail": al, el = 62 + sn(t * 3) * 4, 160 + sn(t * 4) * 4; hr = -9 + sn(t * 2.4) * 3; mo = .65 + .35 * abs(sn(t * 3.2)); bob += sn(t * 7) * 3
    elif mode == "reach": u = sn(t * 1.6); al, el = 78 + 22 * u, -4 - 14 * u; hr = sn(t * 1.2) * 3; mo = .5 + .3 * abs(sn(t * 3))
    elif mode == "walk": al, el = 14 + sn(t * 2.4) * 10, -22; lean = 4 + sn(t * 1.6) * 2; hr = sn(t * 1.8) * 9 + look[0] * 6; bob += sn(t * 2.4) * 4
    bl = .1 if (t % 4.1) < .12 else 1.0; w = sn(t * 1.7) * 18; GD = tint(gown, -.4)

    def arm(a, e, g):
        return (f'<g transform="translate({g * 50},-328) rotate({a:.1f})"><g transform="translate(0,102) rotate({e:.1f})"><g transform="translate(0,84)">{hand(SK, -g, "#3a4452", 1.2, 6)}</g>'
                + sh(f"M-20,-10 Q-34,50 {-46 + w * .3:.0f},92 L-30,80 L{-20 + w * .3:.0f},112 L-6,82 L{8 + w * .3:.0f},114 L20,80 L{44 + w * .3:.0f},94 Q34,50 20,-10 Q0,-22 -20,-10Z", gown, w=5.5, sx=10, extra=folds(((-6, 0, -18, 100, 7), (8, 0, 18, 100, 7)), gown) + ln("M-44,74 Q0,92 42,74", GD, 4)) + f'</g>{sh(limbd(106, 25, 20, 1.15), gown, w=5.5, sx=10)}</g>')
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>' + halo(0, -240, 330, "#bfe8ff", .32)
    strands = "".join(f"M{a},-430 Q{a * 1.9:.0f},-290 {a * 1.7 + w:.0f},-110 " for a in (-52, -36, 36, 52))
    o += sh(f"M-60,-440 Q-124,-300 {-116 + w:.0f},-110 L{-92 + w:.0f},-150 L{-76 + w:.0f},-74 L{-48 + w:.0f},-140 L-20,-90 L0,-150 L22,-90 L{50 + w:.0f},-140 L{78 + w:.0f},-70 L{94 + w:.0f},-148 L{118 + w:.0f},-108 Q126,-300 60,-440Z", HR, w=6, dk=0, lt=.35, extra=ln(strands, "#44445e", 5))
    veil = sh(f"M-20,-470 Q-110,-440 -128,-300 Q{-150 + w:.0f},-180 {-168 + w * 1.4:.0f},-60 L{-140 + w:.0f},-84 L{-128 + w * 1.4:.0f},-30 L{-104 + w:.0f},-90 Q-90,-300 -40,-440Z", "#cfdcea", w=4.5, sx=8, dk=.25, extra=ln(f"M-60,-420 Q-120,-280 {-130 + w:.0f},-90", "#8a9ab0", 3.5))
    o += f'<g opacity=".6">{veil}<g transform="scale(-1,1)">{veil}</g></g>'
    o += sh(f"M-52,-352 Q-62,-280 -46,-226 Q-90,-110 {-150 + w * .4:.0f},8" + hem(150 + int(w * .4), 8, t, 7, 18, 46) + " Q90,-110 46,-226 Q62,-280 52,-352 Q0,-368 -52,-352Z", gown, sx=20, extra=folds(((-26, -220, -100 + w * .4, 20, 12), (-10, -216, -44 + w * .4, 20, 13), (12, -216, 24 + w * .4, 20, 13), (28, -220, 96 + w * .4, 20, 12), (-24, -330, -14, -236, 7), (24, -330, 14, -236, 7)), gown) + '<path d="M-26,-364 Q0,-316 26,-364Z" fill="' + SK + '"/>' + ln("M-28,-360 Q0,-308 28,-360", GD, 5) + ln(f"M-110,-60 Q0,-20 112,-60", "#7a9a8a", 0) + f'<path d="M-170,20 Q-60,-50 0,-20 Q60,-50 170,20 V70 H-170Z" fill="#6a8a94" opacity=".4"/>')
    o += ln("M-47,-226 Q0,-212 47,-226", INK, 16) + ln("M-47,-226 Q0,-212 47,-226", "#a8bcd0", 9) + arm(al, el, -1) + arm(-al, -el, 1)
    o += f'<g transform="translate(0,-350) rotate({lean:.1f})">' + sh("M-14,-10 L-16,12 Q0,22 16,12 L14,-10Z", SK, w=5, sx=8) + f'<g transform="translate(0,-48) rotate({hr:.1f})">' + sh("M-62,20 Q-76,-78 0,-84 Q76,-78 62,20 Q58,66 46,90 L40,20 L-40,20 L-46,90 Q-58,66 -62,20Z", HR, w=5.5, dk=0, lt=.35)
    o += '<g transform="scale(1.1)">' + gface(SK, t, look, bl, "sunk", eyec, "open", mo, "#2a2a3a", "#5a6478", mean=-22) + '</g>'
    for i, ex in enumerate((-20, 20)):
        o += ln(f"M{ex},8 Q{ex - 4 + i * 8},26 {ex + (-5 if i == 0 else 5)},52", "#9fe8ff", 6, .55); q = (t * 1.1 + i * .5) % 1; o += f'<path transform="translate({ex + (-4 if i == 0 else 4) * q:.0f},{8 + q * 74:.0f})" d="M0,-10 Q7,0 5,5 Q0,11 -5,5 Q-7,0 0,-10Z" fill="#c8f4ff" stroke-width="2.5" opacity="{1 - q * .7:.2f}"/>'
    o += sh("M-58,34 Q-64,-76 0,-80 Q64,-76 58,34 Q50,60 52,96 Q38,60 42,20 Q48,-30 26,-50 Q10,-56 2,-66 Q-12,-54 -26,-50 Q-48,-30 -42,20 Q-38,60 -52,96 Q-50,60 -58,34Z", HR, w=5, dk=0, lt=.35, extra=ln("M-4,-74 Q-46,-60 -50,10 M8,-74 Q46,-60 50,10", "#44445e", 5))
    return o + '</g></g></g>'


# ------------------------------------------------------------------ Bear Lake Monster
def bearlake(x, y, s=1.0, t=0.0, mode="swim", flip=False, look=(0.0, 0.0), alpha=1.0, k=None, col="#5c6e4a", col2="#b4bc88", eyec="#ffe27a"):
    """Lake serpent, (x, y) = waterline where the neck rises, head on the right, humps trailing left. mode: swim | rise | dive; k overrides the neck height 0..1."""
    f = -1 if flip else 1; ri = {"swim": .55, "rise": 1.0, "dive": .12}.get(mode, .55) if k is None else k; mo = (.3 + .7 * abs(sn(t * 2.6))) if mode == "rise" else (.12 + .1 * sn(t * 3)); H = 120 + 380 * ri; hx, hy = 70 + sn(t * .9) * 30 + 70 * ri, -H + sn(t * 1.7) * 12; bl = .1 if (t % 3.3) < .12 else 1.0; dk = tint(col, -.5); FN = "#8a4a34"
    fin = lambda a, b, h, r=0: f'<path transform="translate({a:.0f},{b:.0f}) rotate({r:.0f})" d="M-24,8 Q-20,{-h * .6:.0f} -34,{-h:.0f} Q0,{-h * .9:.0f} 24,8Z" fill="{FN}" stroke-width="5"/>'
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'; tl = sn(t * 2.1 - 4.2) * 30
    o += sh(f"M-960,8 Q-1150,{-44 + tl:.0f} -1310,{-100 + tl * 2:.0f} L-1420,{-170 + tl * 2:.0f} Q-1376,{-110 + tl * 2:.0f} -1440,{-60 + tl * 2:.0f} L-1330,{-72 + tl * 2:.0f} Q-1200,{-4 + tl:.0f} -950,8Z", col, sx=6)
    for i in range(3):
        cx = -300 - i * 300; h = (150 - i * 30) * (.62 + .38 * sn(t * 2.1 - i * 1.4)) * 1.9; w = 170 - i * 20
        for j in (-.42, 0, .42): o += fin(cx + w * j, -h * (1 - j * j * 1.1) + 4, 46 - i * 6, j * 40)
        o += sh(f"M{cx - w},6 Q{cx - w * .72:.0f},{-h:.0f} {cx},{-h:.0f} Q{cx + w * .72:.0f},{-h:.0f} {cx + w},6Z", col, "scale", (cx - w, -300, cx + w, 0), 190 + i, 7, sx=10, sy=20, extra=f'<path d="M{cx - w},10 Q{cx},{-h * .45:.0f} {cx + w},10Z" fill="{col2}" opacity=".7"/>') + ln(f"M{cx - w - 26},8 q26,-12 52,0 M{cx + w - 26},8 q26,-12 52,0", "#dff0fa", 6, .8)
    # neck as tapered body
    c1 = (-90 + sn(t * 1.2) * 40, -H * .45); c2 = (hx - 120 + sn(t * 1.5 + 1) * 30, -H * .8); P = []
    for i in range(23): u = i / 22; a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3; P.append((-30 * a + c1[0] * b + c2[0] * c + hx * d, 20 * a + c1[1] * b + c2[1] * c + (hy + 20) * d))
    A, B, C = [], [], []; fn = ""
    for i, (px, py) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(22, i + 1)]; q = _m.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = (b[1] - a[1]) / q, -(b[0] - a[0]) / q; r = 74 - 38 * min(1, i / 16); A.append((px + nx * r, py + ny * r)); B.append((px - nx * r, py - ny * r)); C.append((px - nx * r * .3, py - ny * r * .3))
        if 3 <= i <= 19 and i % 4 == 3: fn += fin(px + nx * r * .9, py + ny * r * .9, 52, _m.degrees(_m.atan2(ny, nx)) + 90)
    Q = lambda z: " L".join(f"{a:.0f},{b:.0f}" for a, b in z)
    o += fn + sh("M" + Q(A + B[::-1]) + "Z", col, "scale", (-170, -540, 260, 20), 194, 7, sx=9, sy=4, extra=f'<path d="M{Q(C + B[::-1])}Z" fill="{col2}"/>' + ln("".join(f"M{C[i][0]:.0f},{C[i][1]:.0f} L{B[i][0]:.0f},{B[i][1]:.0f} " for i in range(1, 22, 2)), tint(col2, -.4), 4))
    o += f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({sn(t * 1.3) * 5 - 6 * ri + look[0] * 6:.1f}) scale(1.12)">'
    for a, b, r in ((-6, -46, 8), (-40, -36, -18)): o += f'<g transform="translate({a},{b}) rotate({r + sn(t * 2 + a) * 5:.0f})">' + sh("M-18,10 Q-26,-40 -8,-78 Q20,-46 18,8Z", col, w=5, sx=5, extra='<path d="M-9,4 Q-14,-32 -6,-58 Q8,-34 8,4Z" fill="#c88a78"/>') + '</g>'
    if mo > .2: o += f'<path d="M-4,16 L94,16 L{88 - mo * 18:.0f},{24 + mo * 48:.0f} L4,40Z" fill="#4a0c14" stroke-width="3"/>'
    o += f'<g transform="translate(-8,18) rotate({mo * 32:.1f})">' + (f'<path d="M20,8 Q60,-6 92,10 Q60,20 20,16Z" fill="#c8505c" stroke-width="3"/>' if mo > .25 else "") + teeth(((36, 12, 1), (58, 12, .9), (80, 10, .9)), -15) + sh("M-14,-4 Q40,18 104,4 Q112,20 94,30 Q30,46 -16,30Z", col2, w=5.5, sx=3, sy=7) + '</g>'
    o += teeth(((52, 14, 1), (72, 14, .9), (90, 14, 1.2)), 18 if mo > .2 else 8)
    o += sh("M-56,-14 Q-52,-56 0,-56 Q42,-54 66,-30 Q106,-36 122,-10 Q126,12 106,18 Q50,16 0,24 Q-50,28 -56,-14Z", col, "scale", (-50, -50, 60, 20), 195, 6, sx=7, sy=10, extra=ln("M56,-26 Q30,-8 34,10", dk, 4)) + '<path d="M100,-16 q10,-6 14,4 q-8,8 -14,-4Z" fill="#0a0808" stroke-width="3"/>'
    o += eye(18, -26, 19, eyec, look, bl, True, -10, .35) + sh("M-10,-48 Q20,-62 46,-38 Q30,-36 16,-42 Q2,-46 -8,-38Z", dk, w=4.5, sx=3, sy=3) + sh(f"M-44,-20 Q-84,-30 -106,{-8 + sn(t * 3) * 6:.0f} L-84,0 L-102,{20 + sn(t * 3) * 6:.0f} L-72,20 L-78,42 Q-46,30 -36,10Z", FN, w=5, sx=5, extra=ln("M-42,-8 L-90,-6 M-40,2 L-84,16 M-38,10 L-72,34", tint(FN, .35), 4)) + '</g>'
    for r in range(3): u = (t * .6 + r / 3) % 1; o += f'<ellipse cx="-20" cy="6" rx="{90 + u * 220:.0f}" ry="{14 + u * 34:.0f}" fill="none" stroke="#dff0fa" stroke-width="6" opacity="{(1 - u) * .7:.2f}"/>'
    return o + '</g>'


# ------------------------------------------------------------------ Leshy
def leshy(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0, k=1.0, bark="#4c4630", moss="#6f8a45", beard="#8fb060", eyec="#b4ff7a", peek=1.0):
    """Forest master of bark and moss with antler branches, ~600 tall incl. antlers at k=1, feet at (x, y), shoes on the wrong feet, casts no shadow. mode: stand | walk | loom | beckon | laugh. k scales the figure."""
    f = -1 if flip else 1; la = ra = 0.0; al, el = 14 + sn(t * 1.3) * 4, -14.0; ar, er = -14 - sn(t * 1.3) * 4, 14.0; bob = sn(t * 1.5) * 4; hr = sn(t) * 4 + look[0] * 6; mo = .15; lean = sn(t * .8) * 2; bark = "#4c4630" if bark == "#3d4a2c" else bark
    if mode == "walk": ph = t * 3.6; la, ra = sn(ph) * 22, -sn(ph) * 22; al, ar = -sn(ph) * 24 + 8, sn(ph) * 24 - 8; bob = abs(sn(ph)) * 8; lean = 4
    elif mode == "loom": al, el = 118 + sn(t * 1.4) * 10, -22 + sn(t * 2) * 8; ar, er = -118 - sn(t * 1.4 + 1) * 10, 22 - sn(t * 2) * 8; mo = .6 + .3 * abs(sn(t * 2.2)); hr = sn(t * .8) * 5; bob += sn(t * 5) * 3
    elif mode == "beckon": al, el = 100 + sn(t * 1.1) * 4, 30 + 55 * sn(t * 4.2); mo = .4 + .2 * abs(sn(t * 1.6))
    elif mode == "laugh": al, el = 40 + sn(t * 9) * 10, -30; ar, er = -40 - sn(t * 9 + 1) * 10, 30; mo = .7 + .3 * abs(sn(t * 9)); bob += sn(t * 9) * 5; hr = sn(t * 9) * 5
    bl = .1 if (t % 3.7) < .12 else 1.0; BD = tint(bark, -.5); LF = lambda a, b, r, c, q=1: f'<path transform="translate({a},{b}) rotate({r}) scale({q})" d="M0,0 Q14,-20 36,-14 Q28,10 0,0Z M0,0 L26,-8" fill="{c}" stroke-width="3.5"/>'

    def leg(g, a):
        return (f'<g transform="translate({g * 36},{-190 + bob:.1f}) rotate({a:.1f})">' + sh("M-28,-20 L28,-20 Q20,60 24,150 L-24,150 Q-20,60 -28,-20Z", bark, "bark", (-26, -10, 26, 150), 200 + g, 6, sx=11, extra=f'<path d="M-30,60 Q0,46 30,70 L30,92 Q0,70 -30,84Z" fill="{moss}"/>')
                + f'<g transform="scale({-g},1)">' + sh("M-24,146 Q-34,186 -16,188 L70,188 Q92,186 84,166 Q66,150 26,142Z", "#8a3a2a", w=5.5, sx=8, extra=ln("M-22,178 H80", "#4a1a12", 5) + ln("M22,150 l10,12 M34,152 l10,12 M44,156 l8,12", "#e0c070", 4)) + '</g></g>')

    def arm(a, e, g):
        fg = "".join(f'<g transform="translate({q * .5:.0f},4) rotate({-q})"><path d="M-7,-6 Q-10,24 -4,38 Q-8,52 0,76 Q6,52 5,38 Q10,20 7,-6Z" fill="{bark}" stroke-width="4"/>' + ln("M-4,36 h8", BD, 3) + '</g>' for q in (-28, -9, 10, 30))
        return (f'<g transform="translate({g * 88},-376) rotate({a:.1f})"><g transform="translate(0,96) rotate({e:.1f})"><g transform="translate(0,90)">{fg}</g>' + sh(limbd(94, 23, 17, 1.2), bark, "bark", (-22, 0, 22, 94), 203 + g, 6, sx=9) + LF(16, 40, -20, moss) + LF(-14, 60, 170, beard, .8) + f'</g>{sh(limbd(100, 34, 24, 1.1), bark, "bark", (-32, -10, 32, 100), 206 + g, 6, sx=12)}' + sh(fur(((-38, -8), (0, -38), (38, -8), (34, 26), (0, 36), (-34, 26)), 10, 18, 209), moss, w=5, sx=8) + '</g>')
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s * k},{s * k})" {OUT}>{leg(-1, la)}{leg(1, ra)}<g transform="translate({lean:.1f},{bob:.1f})">'
    w = int(sn(t * 2) * 3)
    o += sh(fur(((-84, -400), (0, -428), (84, -400), (112, -300), (110, -200), (90 + w, -140), (0, -126), (-90 + w, -140), (-110, -200), (-112, -300)), 20, 30, 210), bark, "bark", (-110, -410, 110, -130), 210, 7, sx=22, extra=f'<path d="{fur(((-104, -250), (-40, -230), (40, -236), (104, -250), (120, -120), (-120, -120)), 14, 24, 211)}" fill="{moss}" opacity=".9"/>') + ln("M-108,-256 Q0,-226 108,-256", INK, 26) + ln("M-108,-256 Q0,-226 108,-256", "#8a2f2f", 16) + ln("M-100,-258 Q0,-230 100,-258", "#c8a050", 3)
    o += "".join(f'<g transform="translate({a},{b})"><path d="M-4,0 L-5,16 H5 L4,0Z" fill="#efe6cc" stroke-width="3"/><path d="M-16,2 Q-14,-16 0,-17 Q14,-16 16,2 Q0,8 -16,2Z" fill="#c8402a" stroke-width="4"/><circle cx="-5" cy="-7" r="2.6" fill="#fff" {ND}/><circle cx="6" cy="-5" r="2.2" fill="#fff" {ND}/></g>' for a, b in ((-74, -336), (70, -300), (54, -190))) + arm(al, el, -1) + arm(ar, er, 1)
    o += f'<g transform="translate(0,-470) rotate({hr:.1f})">'
    for g in (-1, 1):
        d = "M24,-50 Q34,-100 66,-128 Q92,-152 84,-196 M44,-102 Q36,-136 48,-166 M72,-136 Q104,-140 122,-170 M86,-172 Q74,-190 62,-198"; o += f'<g transform="scale({g},1)"><path d="{d}" fill="none" stroke-width="22"/><path d="{d}" fill="none" stroke="#6a5232" stroke-width="12"/><path d="M28,-60 Q40,-100 66,-122" fill="none" stroke="#a88a5a" stroke-width="3.5"/>{LF(48, -160, -30, beard)}{LF(112, -166, -60, moss, .9)}{LF(82, -190, -50, beard)}{LF(66, -120, 20, moss, .9)}' + sh("M50,-26 Q80,-50 114,-58 Q104,-14 58,6Z", "#8aa070", w=5, sx=4, extra='<path d="M60,-18 Q82,-38 102,-46 Q94,-18 64,-4Z" fill="#5a7048"/>') + '</g>'
    o += sh(fur(((-62, 0), (-66, -40), (-34, -80), (0, -88), (34, -80), (66, -40), (62, 0), (30, 20), (-30, 20)), 13, 22, 212), moss, w=5.5, sx=10)
    o += sh("M-54,-24 Q-56,-66 0,-68 Q56,-66 54,-24 Q58,20 36,46 Q18,64 0,64 Q-18,64 -36,46 Q-58,20 -54,-24Z", "#9aa878", "bark", (-50, -60, 50, 50), 213, 5.5, sx=13)
    for g, c in ((-1, eyec), (1, "#8fd8ff")): o += eye(g * 24, -10, 17, c, look, bl, False, 10, .5) + f'<path d="M{g * 38},14 q{-g * 8},8 {-g * 24},4" fill="none" stroke="#4a5a34" stroke-width="4"/>'
    o += sh("M-52,-24 Q-40,-46 -8,-26 Q0,-22 8,-26 Q40,-46 52,-24 Q56,-8 34,-18 Q12,-24 6,-8 L-6,-8 Q-12,-24 -34,-18 Q-56,-8 -52,-24Z", beard, w=4.5, sx=3, sy=4) + sh("M-7,-12 Q-24,14 -14,24 Q0,32 14,24 Q24,14 7,-12Z", "#7a8a58", w=5, sx=5, extra=ln("M-6,6 h12 M-8,14 h14", "#4a5a34", 3))
    o += sh(fur(((-58, 14), (-32, 34), (0, 28), (32, 34), (58, 14), (76, 80), (54, 150), (14 + w * 2, 206), (-14 + w * 2, 206), (-54, 150), (-76, 80)), 14, 24, 214), beard, "fur", (-70, 40, 70, 190), 214, 6, sx=14, extra=ln("M-30,70 q10,40 6,80 M0,80 q6,40 0,90 M32,70 q-6,44 -12,76", tint(beard, -.45), 5)) + LF(-30, 96, 30, "#c8782a", .9) + LF(26, 124, 150, "#c89a2a", .8)
    o += f'<path d="M-32,38 Q0,30 32,38 Q30,{46 + 26 * mo:.0f} 0,{48 + 32 * mo:.0f} Q-30,{46 + 26 * mo:.0f} -32,38Z" fill="#1a0c10" stroke-width="4.5"/>' + teeth(((-20, 37, .9), (-7, 35, .8), (7, 35, .8), (20, 37, .9)), 10 + 5 * mo, "#e8dfa8") + (teeth(((-13, 46 + 27 * mo, .8), (13, 46 + 27 * mo, .8)), -10, "#e8dfa8") if mo > .3 else "")
    for g in (-1, 1): o += f'<path d="M0,28 Q{g * 20},20 {g * 38},34 Q{g * 50},44 {g * 62},32 Q{g * 56},56 {g * 32},48 Q{g * 12},44 0,36Z" fill="{tint(beard, .15)}" stroke-width="4"/>'
    return o + '</g></g></g>'


# ------------------------------------------------------------------ Piltdown skull
def piltdown(x, y, s=1.0, t=0.0, mode="show", flip=False, look=(0.0, 0.0), alpha=1.0, bone="#c0a26c", bone2="#7a5c30", **kw):
    """Skull and jaw, ~300 wide, centre of the skull at (x, y). mode: show | slip (jaw drifts and rattles, worried) | grin (orange ape jaw chatters)."""
    fu = kw.get("fur", "#c8641e"); f = -1 if flip else 1; lx, ly = look; jy = 6 + 4 * sn(t * 2); jx = jr = 0.0; ape = mode == "grin"
    if mode == "slip": u = .5 + .5 * sn(t * 1.6); jy, jx, jr = 18 + 26 * u, 40 * sn(t * .8), sn(t * 9) * 5 * u
    elif ape: jy = 14 + 22 * abs(sn(t * 5)); jr = sn(t * 5) * 2
    bl = .15 if (t % 3.2) < .12 else 1.0; IV = "#e8dcb0"; tn = tint(IV, -.35)
    tooth = lambda a, y0, y1, w, c: f'<path d="M{a - w},{y0} L{a - w * .8:.0f},{y1} Q{a},{y1 + (6 if y1 > y0 else -6)} {a + w * .8:.0f},{y1} L{a + w},{y0}Z" fill="{c}" stroke-width="3.5"/>'
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y + sn(t * 1.3) * 10:.1f}) scale({f * s},{s}) rotate({sn(t * .9) * 4 + lx * 4:.1f})" {OUT}><path d="M-80,84 Q0,70 86,84 L80,150 Q0,170 -74,150Z" fill="#1a0f0c" {ND}/><g transform="translate({jx:.1f},{jy:.1f}) rotate({jr:.1f},0,110)">'
    J = "M-118,24 Q-104,14 -94,28 L-84,104 Q-50,118 0,120 Q50,118 90,104 L102,28 Q112,14 126,24 Q132,110 104,160 Q70,196 4,198 Q-62,196 -96,160 Q-124,110 -118,24Z"
    if ape: o += sh(fur(((-122, 40), (-90, 100), (0, 124), (96, 100), (130, 40), (134, 120), (100, 186), (4, 216), (-92, 186), (-126, 120)), 18, 28, 220), fu, "fur", (-120, 60, 130, 210), 220, 6.5, sx=16) + sh("M-78,112 Q0,136 86,112 Q90,150 60,166 Q0,184 -52,166 Q-82,150 -78,112Z", tint(fu, .3), w=5, sx=8) + "".join(tooth(a, 128 - abs(a) * .05, 94 - (26 if abs(a - 4) > 50 else 0), 10, IV) for a in (-62, -36, -12, 14, 40, 68))
    else: o += sh(J, tint(bone, -.12), "spot", (-120, 30, 126, 196), 221, 6.5, sx=14, extra=ln("M-60,168 q20,-10 36,4 M40,172 q14,-14 34,-8 M-100,70 l10,16 l-6,18", bone2, 4)) + "".join(tooth(a, 124 - abs(a - 4) * .1, 96, 10, IV) for a in (-64, -42, -20, 3, 26, 48, 70))
    o += '</g>'
    C = "M-140,16 Q-160,-90 -92,-134 Q-20,-172 60,-146 Q150,-120 150,-10 Q148,28 128,44 L122,70 Q98,72 88,64 L78,92 Q40,104 2,104 Q-40,104 -72,92 L-82,64 Q-94,74 -116,68 L-120,46 Q-138,40 -140,16Z"
    pc = "".join(f'<path d="{d}" fill="{c}" stroke="{bone2}" stroke-width="5"/>' for d, c in (("M-150,-40 Q-80,-70 -60,-150 L-170,-170Z", tint(bone, -.25)), ("M30,-160 Q50,-100 100,-90 Q130,-70 160,-76 V-170Z", tint(bone, .16)), ("M-60,-150 Q-30,-100 30,-104 L36,-170Z", tint(bone, .06))))
    o += sh(C, bone, "spot", (-140, -140, 150, 90), 222, 7, sx=20, sy=14, extra=pc + ln("M-20,-104 l10,26 l-14,16 M96,-88 l-14,22 l10,16 M-104,-70 l20,20", bone2, 4.5) + f'<path d="M-104,66 Q-86,20 -60,56 L-74,96Z M112,66 Q96,20 70,56 L82,96Z" fill="{bone2}" opacity=".6"/>')
    if ape: o += "".join(f'<path d="M{a},{b} q{c},-30 {c * 2},-34 q0,18 {-c * .4:.0f},36Z" fill="{fu}" stroke-width="4.5"/>' for a, b, c in ((-118, -96, -14), (-74, -134, -8), (40, -148, 10), (96, -124, 14)))
    for g in (-1, 1):
        ex = g * 50 + 5; o += f'<path d="M{ex - 36 * g:.0f},-6 Q{ex - 28 * g:.0f},-34 {ex + 8 * g:.0f},-32 Q{ex + 42 * g:.0f},-26 {ex + 36 * g:.0f},12 Q{ex + 26 * g:.0f},42 {ex - 8 * g:.0f},38 Q{ex - 38 * g:.0f},30 {ex - 36 * g:.0f},-6Z" fill="#120c0a" stroke="{bone2}" stroke-width="8"/><path d="M{ex - 36 * g:.0f},-6 Q{ex - 28 * g:.0f},-34 {ex + 8 * g:.0f},-32 Q{ex + 42 * g:.0f},-26 {ex + 36 * g:.0f},12 Q{ex + 26 * g:.0f},42 {ex - 8 * g:.0f},38 Q{ex - 38 * g:.0f},30 {ex - 36 * g:.0f},-6Z" fill="none" stroke-width="4"/>'
        if bl > .5: o += halo(ex + lx * 8, 4 + ly * 6, 40, "#ffd86a", .8) + f'<circle cx="{ex + lx * 8:.1f}" cy="{4 + ly * 6:.1f}" r="11" fill="#ffe9a8" {ND}/><circle cx="{ex + lx * 11:.1f}" cy="{4 + ly * 8:.1f}" r="4.5" fill="#5a2a0a" {ND}/>'
        else: o += ln(f"M{ex - 12},4 h24", "#ffe9a8", 5)
        o += sh(f"M{5 + g * 14},{-26 if ape else -36 if mode == 'slip' else -28} Q{5 + g * 50},{-62 if ape else -56} {5 + g * 100},{-34 if ape else -20 if mode == 'slip' else -34} Q{5 + g * 96},{-16} {5 + g * 62},-34 Q{5 + g * 40},-40 {5 + g * 18},-14Z", tint(bone, -.08), w=5, sx=4, sy=5)
    o += '<path d="M5,24 Q-18,50 -14,64 Q-4,68 3,58 L5,50 L8,58 Q16,68 24,64 Q28,50 5,24Z" fill="#120c0a" stroke-width="5"/>'
    return o + "".join(tooth(a, 96 - abs(a - 4) * .08, 122 - abs(a - 4) * .06, 10, IV if i % 3 else tn) for i, a in enumerate((-60, -38, -16, 6, 28, 50, 70))) + '</g>'


# ------------------------------------------------------------------ Ozark Howler
def howler(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), alpha=1.0, eyec="#ff3b2a", **kw):
    """Shaggy bear-bodied beast with bull horns and red eyes, faces RIGHT, paws at (x, y), ~430 tall. mode: walk | prowl | howl | face (head only)."""
    c, c2 = kw.get("fur", "#3a3128"), kw.get("fur2", "#6b5a46"); f = -1 if flip else 1; hw, pr = mode == "howl", mode == "prowl"; mo = (.55 + .45 * sn(t * 2.3)) if hw else (.3 + .1 * sn(t * 2) if mode == "face" else .06); dark = tint(c, -.4)
    bl = .1 if (t % 3.9) < .12 else 1.0; lx = look[0]; HN = "#d9d0b8"

    def head(rot):
        h = f'<g transform="rotate({rot + sn(t * 1.1) * 3 + lx * 4:.1f}) scale(.92)">'
        for g in (-1, 1): h += f'<g transform="scale({g},1)">' + sh("M46,-96 Q108,-84 134,-122 Q160,-164 140,-244 Q208,-170 180,-106 Q152,-46 70,-50Z", HN, w=6, sx=7, sy=9, extra=ln("M72,-94 Q86,-76 84,-54 M104,-100 Q122,-84 124,-60 M132,-120 Q152,-106 160,-82 M148,-152 Q168,-142 184,-122 M152,-184 Q170,-178 184,-164", tint(HN, -.5), 5)) + sh(fur(((60, -56), (104, -84), (142, -70), (120, -30), (72, -18)), 9, 20, 230), c, "fur", (60, -80, 140, -20), 230, 5.5, sx=6, extra=f'<path d="M78,-50 Q104,-68 126,-62 Q112,-38 82,-32Z" fill="#7a4a42"/>') + '</g>'
        h += sh(fur(((-108, 6), (-116, -50), (-80, -104), (0, -126), (80, -104), (116, -50), (108, 6), (112, 70), (60, 126), (0, 150), (-60, 126), (-112, 70)), 24, 32, 231), c, "fur", (-110, -120, 110, 130), 231, 7, sx=20, extra='<path d="M-98,-50 Q-50,-84 0,-30 Q50,-84 98,-50 Q92,10 40,14 L0,6 L-40,14 Q-92,10 -98,-50Z" fill="' + tint(c, -.45) + '" opacity=".75"/>')
        jy = 58 * mo
        if mo > .12: h += sh(f"M-50,50 Q-58,{80 + jy:.0f} -30,{100 + jy:.0f} Q0,{112 + jy:.0f} 30,{100 + jy:.0f} Q58,{80 + jy:.0f} 50,50Z", c2, w=5.5, sx=8) + f'<path d="M-40,52 Q-46,{78 + jy:.0f} 0,{90 + jy:.0f} Q46,{78 + jy:.0f} 40,52Z" fill="#3a0a10" stroke-width="4.5"/><path d="M-22,{84 + jy:.0f} Q0,{64 + jy * .8:.0f} 22,{84 + jy:.0f}Z" fill="#c2505c" {ND}/>' + teeth(((-28, 80 + jy, 1.4), (28, 80 + jy, 1.4), (-10, 86 + jy, .8), (10, 86 + jy, .8)), -24)
        h += sh("M-34,2 Q0,-14 34,2 Q64,22 62,50 Q50,74 22,66 Q0,60 -22,66 Q-50,74 -62,50 Q-64,22 -34,2Z", c2, "fur", (-56, 0, 56, 60), 232, 5.5, sx=9, sy=9) + '<path d="M-26,16 Q0,4 26,16 Q24,34 8,38 L0,46 L-8,38 Q-24,34 -26,16Z" fill="#17120f" stroke-width="4.5"/>' + ln("M-14,17 q12,-5 22,-1", "#8a8078", 4) + ln("M0,44 V60", INK, 5)
        h += teeth(((-34, 66, 1.7), (34, 66, 1.7), (-16, 64, .9), (16, 64, .9)), 24)
        for ex in (-46, 46): h += eye(ex, -24, 29, eyec, look, bl, True, 20, .8)
        for g in (-1, 1): h += sh(f"M{g * 8},-26 Q{g * 30},-56 {g * 88},-62 Q{g * 96},-46 {g * 76},-42 Q{g * 40},-42 {g * 14},-8Z", dark, w=5, sx=3, sy=4)
        return h + '</g>'
    if mode == "face": return f'<g opacity="{alpha}">' + _catbody(x, y, s, t, "head", f, head(0), c, c2, dark) + '</g>'
    k = .72; man = sh(fur(((-230, -300), (-170, -420), (-60, -430), (40, -470), (150, -480), (250, -420), (240, -300), (100, -360), (-80, -360)), 34, 36, 233), c, "furx", (-220, -460, 240, -320), 233, 6.5, sx=10, sy=14)
    tail = lambda tl: sh(fur(((-200, -300), (-256 + int(tl * .4), -290), (-290 + int(tl * .6), -210), (-262 + int(tl * .6), -140), (-236, -210), (-190, -240)), 16, 26, 234), c, "fur", (-280, -290, -190, -150), 234, 6, sx=8)
    rot = -44 if hw else 8 if pr else 0
    body = _catbody(0, 0, k, t * (.68 if pr else 1), "pounce" if False else "walk", 1, head(rot), c, c2, dark, tail, man, None, (270, -430 + (80 if pr else 0) - (30 if hw else 0), 1.08))
    return f'<g opacity="{alpha}" transform="translate({x},{y}) scale({f * s},{s})">' + (f'<g transform="translate(0,{sn(t * 1.6) * 2:.1f})">{body}</g>' if hw else body) + '</g>'


# ------------------------------------------------------------------ Churel
def churel(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), true=0.0, alpha=1.0, sari="#7a2448", hair="#0b0b12", skin="#e0c4a8"):
    """Woman in a sari whose FEET POINT BACKWARDS, ~460 tall, feet at (x, y). mode: stand | walk | beckon | reach. true 0..1: her real face (red eyes, fangs, hair flaring)."""
    f = -1 if flip else 1; W = mode == "walk"; ph = t * 3.6; bob = -abs(sn(ph)) * 7 if W else sn(t * 1.6) * 4; bl = .1 if (t % 3.4) < .12 else 1.0; m = true > .5; SK = tuple(int(skin[i:i + 2], 16) for i in (1, 3, 5)); SK = "#" + "".join(f"{int(a + (b - a) * cl(true)):02x}" for a, b in zip(SK, (138, 150, 140))); HR = "#1a1822"; G = "#d8ac48"; w = sn(t * 1.3) * 10; sp = 1 + .55 * true
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" opacity="{alpha}" {OUT}>{shadow(100, 12)}'
    for off, g in ((0, 1), (_m.pi, -1)):
        lf = max(0, sn(ph + off)) * 18 if W else 0; fx = sn(ph + off) * 34 if W else g * 24
        o += f'<g transform="translate({fx:.1f},{-lf:.1f})">' + "".join(f'<ellipse cx="{-74 + i * 7}" cy="{-1 - i * 2.4:.0f}" rx="8" ry="6.5" fill="{SK}" stroke-width="3"/>' + (f'<path d="M{-80 + i * 7},{-3 - i * 2.4:.0f} l-13,5 l12,4Z" fill="#3a2a24" stroke-width="2"/>' if m else "") for i in (3, 2, 1, 0)) + sh("M10,-46 L-14,-44 Q-20,-24 -66,-14 Q-80,-4 -70,6 L12,6 Q26,2 22,-14Z", SK, w=5, sx=5) + ln("M-14,-32 Q0,-26 18,-32", INK, 9) + ln("M-14,-32 Q0,-26 18,-32", G, 5) + '</g>'
    o += f'<g transform="translate(0,{bob:.1f})">'; q = [int(v * sp) for v in (118, 104)]
    fl = lambda i: sn(t * (2 + 3 * true) + i) * (8 + 20 * true)
    o += sh(f"M-58,-420 Q{-124 * sp:.0f},-260 {-q[0] + fl(0):.0f},-64 L{-q[0] * .74:.0f},-110 L{-q[0] * .6 + fl(1):.0f},-40 L-34,-104 L{-10 + fl(2):.0f},-46 L14,-104 L{q[0] * .5 + fl(3):.0f},-40 L{q[0] * .74:.0f},-112 L{q[0] + fl(4):.0f},-60 Q{124 * sp:.0f},-260 58,-420Z", HR, dk=0, lt=.35, extra=ln(f"M-40,-400 Q{-100 * sp:.0f},-250 {-q[1] + fl(0):.0f},-90 M40,-400 Q{100 * sp:.0f},-250 {q[1] + fl(4):.0f},-90 M-24,-300 L{-56 + fl(1):.0f},-70 M24,-300 L{50 + fl(3):.0f},-70", "#46425a", 5))

    def arm(px, a, e, th):
        bg = "".join(ln(f"M-11,{66 - i * 8} Q0,{71 - i * 8} 11,{66 - i * 8}", INK, 7) + ln(f"M-11,{66 - i * 8} Q0,{71 - i * 8} 11,{66 - i * 8}", (G, "#c8303a")[i % 2], 4) for i in range(3))
        return f'<g transform="translate({px},-296) rotate({a:.1f})"><g transform="translate(0,88) rotate({e:.1f})"><g transform="translate(0,78)">{hand(SK, th, "#3a1a1a" if m else "#b8303a", 1.0, 7 if m else 2)}</g>{sh(limbd(82, 14, 10, 1.1), SK, w=5, sx=6)}{bg}</g>{sh(limbd(92, 18, 13, 1.1), SK, w=5, sx=7)}{sh("M-21,-6 Q-20,-24 0,-24 Q20,-24 21,-6 L19,38 Q0,46 -19,38Z", tint(sari, -.3), w=5, sx=7, extra=ln("M-20,32 Q0,40 20,32", G, 6))}</g>'
    ar, er = {"beckon": (-125 + sn(t * 1.2) * 4, -20 + sn(t * 5) * 34), "reach": (-95, -8)}.get(mode, (-12 + sn(t * 1.4) * 3, 8))
    o += arm(-52, 12 + sn(t * 1.3) * 3, -10, -1)
    o += sh("M-50,-306 Q-58,-262 -40,-222 L40,-222 Q58,-262 50,-306 Q0,-322 -50,-306Z", SK, w=5.5, sx=12) + sh("M-54,-306 Q-58,-276 -50,-258 Q0,-246 50,-258 Q58,-276 54,-306 Q30,-316 22,-312 Q0,-284 -22,-312 Q-30,-316 -54,-306Z", tint(sari, -.3), w=5, sx=10, extra=ln("M-52,-264 Q0,-252 52,-264", G, 5))
    o += sh(f"M-44,-234 Q0,-222 44,-234 Q74,-140 {92 + w:.0f},-26 Q{50 + w:.0f},-10 {w:.0f},-22 Q{-50 + w:.0f},-8 {-92 + w:.0f},-24 Q-74,-140 -44,-234Z", sari, sx=17, extra=folds(((-26, -220, -62 + w, -14, 10), (-4, -216, -24 + w, -14, 10), (12, -216, 8 + w, -14, 9), (26, -220, 40 + w, -14, 10), (38, -224, 74 + w, -14, 8)), sari) + "".join(f'<path d="M{a + w * .7:.0f},{b} l6,-8 l6,8 l-6,8Z" fill="{G}"/>' for a, b in ((-52, -90), (-20, -110), (14, -92), (46, -112), (-36, -150), (26, -156), (-4, -176))) + ln(f"M{-96 + w:.0f},-40 Q{-50 + w:.0f},-24 {w:.0f},-38 Q{50 + w:.0f},-26 {96 + w:.0f},-42", G, 13) + ln(f"M{-96 + w:.0f},-40 Q{-50 + w:.0f},-24 {w:.0f},-38 Q{50 + w:.0f},-26 {96 + w:.0f},-42", "#8a5a1a", 3))
    o += sh(f"M-56,-310 L-24,-316 Q20,-270 52,-206 L46,-168 Q-10,-240 -58,-262Z", tint(sari, .1), w=5, sx=8, extra=ln("M-22,-312 Q22,-266 52,-200", G, 8) + folds(((-46, -300, 40, -186, 6),), sari)) + sh(f"M-60,-308 Q-76,-300 -80,-250 Q-92,-160 {-108 + w:.0f},-80 L{-78 + w:.0f},-88 L{-58 + w:.0f},-74 Q-60,-180 -44,-304Z", tint(sari, .1), w=5, sx=7, extra=ln(f"M-74,-280 Q-86,-170 {-96 + w:.0f},-92", G, 5) + ln(f"M{-112 + w:.0f},-96 L{-54 + w:.0f},-92", G, 8))
    o += f'<g transform="translate(0,-352) rotate({sn(t * .9) * 4 + look[0] * 5:.1f})">' + sh("M-14,34 L-16,56 Q0,66 16,56 L14,34Z", SK, w=5, sx=8) + "".join(f'<circle cx="{a}" cy="{66 - a * a * .012:.0f}" r="5.5" fill="{G}" stroke-width="3"/>' for a in (-26, -13, 0, 13, 26))
    o += sh("M-60,6 Q-72,-92 0,-98 Q72,-92 60,6 Q54,40 40,46 L-40,46 Q-54,40 -60,6Z", HR, w=5.5, dk=0, lt=.35) + '<g transform="translate(0,-10) scale(1.1)">' + (gface(SK, t, look, bl, "glow", "#ff3a2a", "fangs", .6 + .25 * sn(t * 3), "#1a1018", "#5a1018", mean=26) if m else gface(SK, t, look, bl, "live", "#4a2a18", "smile", 0, "#1a1420", "#a8303e", hollow=False, mean=2, blush=True)) + '</g>'
    o += sh("M-54,16 Q-62,-84 0,-88 Q62,-84 54,16 Q48,-34 30,-52 Q10,-62 0,-76 Q-10,-62 -30,-52 Q-48,-34 -54,16Z", HR, w=5, dk=0, lt=.35, extra=ln("M-4,-82 Q-44,-66 -48,-20 M6,-82 Q44,-66 48,-20", "#46425a", 5)) + ln("M0,-84 V-62", G, 4) + f'<circle cx="0" cy="-58" r="7" fill="#c8303a" stroke-width="3"/><circle cx="0" cy="-36" r="4" fill="#c8303a" {ND}/>' + "".join(f'<g transform="translate({g * 50},14)"><circle r="6" fill="{G}" stroke-width="3"/><path d="M-9,8 Q0,2 9,8 L6,20 H-6Z" fill="{G}" stroke-width="3"/></g>' for g in (-1, 1))
    return o + f'</g>{arm(52, ar, er, 1)}</g></g>'


# ------------------------------------------------------------------ Beast of Busco
def busco(x, y, s=1.0, t=0.0, mode="swim", flip=False, look=(0.0, 0.0), alpha=1.0, rise=1.0, shell="#4c5a3a", shell2="#6e7c50", skin="#6a7450", eyec="#ffe27a", mouth=0.0):
    """Giant snapping turtle, side view, faces right, ~700 wide, feet / waterline at (x, y). mode: swim (rise 0..1 above the water) | walk | face (huge head, centred)."""
    f = -1 if flip else 1; bl = .1 if (t % 4.1) < .14 else 1.0; mo = max(mouth, .1 + .08 * sn(t * 1.3)); dk = tint(skin, -.5); BK = "#c8b070"

    def head(rot, k=1.0):
        h = f'<g transform="rotate({rot + sn(t) * 2:.1f}) scale({k})">'
        if mo > .16: h += f'<path d="M0,4 L112,-6 L{106 - mo * 20:.0f},{14 + mo * 60:.0f} L0,40Z" fill="#4a0e14" stroke-width="3"/>'
        h += f'<g transform="translate(-40,14) rotate({mo * 34:.1f})">' + (f'<path d="M40,2 Q90,-10 126,0 Q90,14 40,10Z" fill="#c8606a" stroke-width="3"/>' if mo > .3 else "") + sh("M-30,-6 Q60,14 150,-6 Q158,2 146,14 Q80,40 -34,30Z", tint(skin, .2), "spot", (-30, 0, 90, 34), 240, 5.5, sx=3, sy=8, extra=f'<path d="M96,-20 H170 V40 H112Z" fill="{BK}"/>') + '</g>'
        h += sh("M-86,-20 Q-88,-74 -20,-90 Q40,-104 86,-72 Q120,-52 130,-24 Q138,-4 126,20 Q118,8 104,2 Q40,14 -30,20 Q-80,26 -86,-20Z", skin, "scale", (-86, -96, 80, 20), 241, 6, sx=9, sy=14, extra=f'<path d="M92,-90 Q74,-30 92,20 H150 V-90Z" fill="{BK}"/>' + ln("M92,-66 Q80,-30 90,4", dk, 4) + ln("M-60,-54 q20,12 16,34 M-36,-70 q16,14 14,30", dk, 5)) + '<path d="M106,-44 q8,-4 12,4 q-6,6 -12,-4Z" fill="#17120c" stroke-width="3"/>'
        h += eye(46, -48, 21, eyec, look, bl, True, -14, .4, ry=.9) + sh("M12,-74 Q44,-96 80,-66 Q64,-60 48,-66 Q28,-72 16,-60Z", dk, w=5, sx=3, sy=4)
        return h + "".join(f'<path d="M{a},{b} l-6,22 l-10,-16Z" fill="{skin}" stroke-width="4"/>' for a, b in ((-20, 24), (-42, 24), (-2, 20))) + '</g>'

    def neck(x0, y0, x1, y1):
        return sh(f"M{x0},{y0 - 74} Q{(x0 + x1) / 2:.0f},{y0 - 84} {x1},{y1 - 44} L{x1 + 10},{y1 + 36} Q{(x0 + x1) / 2:.0f},{y0 + 54} {x0},{y0 + 62}Z", skin, "scale", (x0, y0 - 90, x1, y0 + 70), 242, 6, sx=6, sy=16, extra=ln("".join(f"M{x0 + 26 + i * 26},{y0 - 78} q-10,60 4,130 " for i in range(5)), dk, 5))

    def carapace():
        P = "M-352,-84 Q-362,-300 -150,-384 Q0,-424 150,-374 Q330,-300 344,-104 Q346,-60 290,-62 L-300,-62 Q-350,-62 -352,-84Z"
        sc = [((-240, -196), 74, 78, -30), ((-104, -262), 84, 82, -10), ((60, -264), 86, 80, 8), ((214, -196), 74, 76, 26)]
        ex = f'<path d="M-370,-60 L-370,-130 Q0,-96 370,-140 L370,-60Z" fill="{tint(shell, -.25)}"/>'
        for (a, b), rx, ry, r in sc:
            hx = lambda q: "M" + " L".join(f"{cs(i * 1.0472) * rx * q:.0f},{sn(i * 1.0472) * ry * q:.0f}" for i in range(6)) + "Z"
            ex += f'<g transform="translate({a},{b}) rotate({r})"><path d="{hx(1)}" fill="{shell2}" stroke="{tint(shell, -.6)}" stroke-width="8"/><path d="{hx(.74)}" fill="none" stroke="{tint(shell2, -.35)}" stroke-width="5"/><path d="{hx(.46)}" fill="{tint(shell2, .22)}" stroke="{tint(shell2, -.35)}" stroke-width="5"/><path d="M-10,-{ry * .3:.0f} L10,-{ry * .3:.0f}" stroke="{tint(shell2, .5)}" stroke-width="5"/></g>'
        ex += ln("".join(f"M{-300 + i * 86},-124 L{-316 + i * 90},-60 " for i in range(8)), tint(shell, -.6), 7)
        for a, b, q in ((-300, -160, 1), (-10, -384, 1.4), (140, -340, 1), (-190, -340, 1.1), (290, -170, .9)): ex += f'<path transform="translate({a},{b}) scale({q})" d="M-36,0 Q-30,-22 -4,-20 Q24,-26 34,-4 Q34,14 20,10 L14,30 L4,12 L-8,34 L-16,12 L-28,22Z" fill="#6f9a4a" stroke="{tint(shell, -.6)}" stroke-width="4"/>'
        return "".join(f'<path transform="translate({a},{b}) rotate({r})" d="M-34,16 Q-20,-28 -26,-44 Q16,-30 34,16Z" fill="{shell}" stroke-width="6"/>' for a, b, r in ((-268, -326, -40), (-140, -390, -18), (4, -404, 2), (146, -374, 18), (262, -302, 38))) + sh(P, shell, "spot", (-340, -390, 340, -70), 243, 8, sx=16, sy=22, extra=ex)
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" opacity="{alpha}" {OUT}>'
    if mode == "face": return o + f'<g transform="translate(-20,{sn(t * 1.4) * 5 + 60:.1f}) scale(2.3)">' + neck(-190, -20, -40, -30) + head(0) + '</g></g>'
    if mode == "walk":
        ph = t * 2.2

        def leg(px, off, c): return f'<g transform="translate({px},-84) rotate({sn(ph + off) * 18:.1f})">' + "".join(f'<path d="M{a},70 q18,2 24,18 q-20,2 -30,-4Z" fill="{BK}" stroke-width="4"/>' for a in (-20, 12, 42)) + sh("M-50,-40 Q-64,40 -52,84 L52,86 Q66,70 46,54 Q56,0 50,-40Z", c, "scale", (-56, -30, 56, 84), 244, 6.5, sx=14, extra=ln("M-46,30 q20,12 44,6 M-46,50 q24,12 60,6", tint(c, -.5), 5)) + '</g>'
        o += '<ellipse cx="0" cy="6" rx="380" ry="24" fill="#000" opacity=".34" ' + ND + '/>' + leg(-190, 0, tint(skin, -.35)) + leg(150, _m.pi, tint(skin, -.35)) + f'<g transform="translate(0,{-abs(sn(ph)) * 5:.1f})">'
        o += "".join(f'<path d="M{-350 - i * 34},{-114 + i * 14} l-6,-34 l28,24Z" fill="{shell}" stroke-width="5"/>' for i in range(4)) + sh(f"M-310,-130 Q-420,-130 -500,{-36 + sn(t * 2) * 10:.0f} Q-400,-60 -300,-64Z", skin, "scale", (-500, -130, -300, -50), 245, 6, sx=5, sy=12) + leg(-120, _m.pi, skin) + leg(230, 0, skin)
        hy = -176 + sn(ph * .5) * 6; return o + neck(270, -150, 384, hy + 6) + carapace() + f'<g transform="translate(410,{hy:.0f}) scale(.92)">{head(-4 + sn(ph) * 5)}</g></g></g>'
    r = max(0.0, rise); i = uid(); o += f'<clipPath id="{i}"><rect x="-900" y="-900" width="1800" height="918"/></clipPath><g clip-path="url(#{i})"><g transform="translate(0,{sn(t * 1.3) * 5 + (1 - r) * 330 + 60:.1f})">'
    if r > .3: o += neck(270, -170, 384, -236) + carapace() + f'<g transform="translate(410,-242) scale(.92)">{head(-10 + sn(t * .8) * 6)}</g>'
    else: o += carapace()
    o += '</g></g>'
    for j in range(2): u = (t * .4 + j * .5) % 1; o += f'<ellipse cx="0" cy="16" rx="{350 + u * 120:.0f}" ry="{16 + u * 16:.0f}" fill="none" stroke="#dff0fa" stroke-width="6" opacity="{(1 - u) * .6:.2f}"/>'
    return o + ln("M-430,16 q60,-16 120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0", "#dff0fa", 6, .5 + .3 * sn(t * 2)) + '</g>'


# ------------------------------------------------------------------ Moon bat-man (Great Moon Hoax 1835)
def moonbat(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0, ph=0.0, fur_="#b0683a", wing="#6a4458", eyec="#ffd84a"):
    """Small winged moon creature of the 1835 hoax, ~340 tall, feet at (x, y). mode: stand (wings folded, breathing) | wave | fly (hovers, wings beat) | walk | glide (wings spread, still)."""
    f = -1 if flip else 1; F = mode == "fly"; ph_ = t * (6.5 if F else 1.5) + ph; flap = sn(ph_); bl = .1 if (t % 3.7) < .12 else 1.0
    bob = (-120 + sn(t * 2) * 12) if F else (-abs(sn(t * 4)) * 6 if mode == "walk" else sn(t * 1.6) * 3)
    dk = tint(fur_, -.5); WD = tint(wing, -.45)
    ws, wr = (1.0, -34 + flap * 34) if F else (1.0, -18 + sn(t * .8) * 3) if mode == "glide" else (.26, 8 + sn(t * 1.2) * 3)

    def wg(g):
        w = f"M0,0 Q110,-180 330,-270 Q300,-160 286,-70 Q250,-130 226,-22 Q190,-84 150,40 Q108,-18 66,70 Q30,40 0,30Z"
        ribs = ln("M0,0 L286,-70 M0,0 L226,-22 M0,0 L150,40 M0,0 L66,70", WD, 5)
        return f'<g transform="translate({g * 40},-176) scale({g * ws},1) rotate({wr:.1f})">' + sh(w, wing, w=6, sx=10, sy=8, dk=.4, extra=ribs) + ln("M0,0 Q110,-180 330,-270", tint(fur_, -.2), 12) + '</g>'

    def leg(g, off):
        a = sn(t * 8 + off) * 22 if mode == "walk" else (8 * g + sn(t * 3 + off) * 6 if F else 4 * g)
        return f'<g transform="translate({g * 26},-60) rotate({a:.1f})">' + limb(58, 20, 15, fur_, "fur", 0, 3) + f'<g transform="translate(0,64)">{sh("M-20,-8 Q-24,12 -6,14 L26,14 Q30,0 14,-8Z", dk, w=5, sx=4, sy=3)}</g></g>'

    def arm(g, a, e):
        return (f'<g transform="translate({g * 54},-164) rotate({a:.1f})">' + f'<g transform="translate(0,78) rotate({e:.1f})"><g transform="translate(0,66)">{hand(fur_, -g, "#2a1a14", .9, 4)}</g>{limb(68, 15, 12, fur_, "fur", 0, 5)}</g>' + limb(82, 19, 15, fur_, "fur", 0, 4) + '</g>')
    sw_ = sn(t * 8) * 22
    aL, eL, aR, eR = {"wave": (12, -8, -150 + sn(t * 6) * 16, -24 - sn(t * 6) * 20), "fly": (24, -20, -24, 20), "walk": (sw_, -8, -sw_, -8), "glide": (50, -10, -50, 10)}.get(mode, (14 + sn(t * 1.3) * 3, -10, -14 - sn(t * 1.3) * 3, 10))
    o = f'<g transform="translate({x},{y + bob * .0:.1f}) scale({f * s},{s})" opacity="{alpha}" {OUT}>'
    if not F: o += shadow(86, 12)
    o += f'<g transform="translate(0,{bob:.1f})">' + wg(-1) + wg(1) + leg(-1, 0) + leg(1, 3.1)
    o += sh("M-52,-182 Q-70,-110 -50,-52 Q0,-36 50,-52 Q70,-110 52,-182 Q0,-198 -52,-182Z", fur_, "fur", (-70, -190, 70, -40), 7, w=6, sx=11, extra=f'<ellipse cx="0" cy="-104" rx="32" ry="56" fill="{tint(fur_, .35)}" opacity=".7" {ND}/>' + ln("M-30,-128 q8,6 16,0 M2,-128 q8,6 16,0 M-18,-90 q8,6 16,0", dk, 3.5))
    o += arm(-1, aL, eL) + arm(1, aR, eR)
    o += f'<g transform="translate(0,-216) rotate({sn(t * .9) * 3 + look[0] * 4:.1f})">'
    for g in (-1, 1): o += f'<g transform="scale({g},1)">' + sh("M30,-44 L74,-150 Q86,-120 60,-40Z", fur_, w=5.5, sx=6, sy=5, extra=f'<path d="M42,-52 L68,-122 L56,-50Z" fill="#d89090" {ND}/>') + '</g>'
    o += sh("M-60,-14 Q-68,-74 0,-80 Q68,-74 60,-14 Q60,36 0,46 Q-60,36 -60,-14Z", fur_, "fur", (-64, -80, 64, 46), 8, w=6, sx=11, sy=7)
    o += sh("M-38,2 Q-36,-26 0,-28 Q36,-26 38,2 Q34,36 0,40 Q-34,36 -38,2Z", "#e4b080", w=4, sx=6, sy=4, dk=.3, extra=ln("M-12,12 Q0,20 12,12", INK, 4) + '<ellipse cx="0" cy="2" rx="7" ry="5" fill="#5a2a2a" stroke="none"/>' + ln("M-20,24 Q0,34 20,24", INK, 4))
    for g in (-1, 1):
        o += eye(g * 24, -30, 17, eyec, look, bl, False, 8, .35, white=True, ry=.9) + ln(f"M{g * 44},-52 Q{g * 24},-62 {g * 6},-52", dk, 7)
    return o + '</g></g></g>'


# ------------------------------------------------------------------ Mami Wata (West African water spirit)
def mamiwata(x, y, s=1.0, t=0.0, mode="rise", flip=False, look=(0.0, 0.0), alpha=1.0, rise=1.0, skin="#7a4a30", cloth="#1f8a8a", mirror=True, snake=True):
    """Water spirit, upper body ~470 tall rising from the waterline at (x, y) (everything below y is hidden). mode: rise (sways, mirror in hand) | beckon | comb (comb through hair) | emerge (look straight ahead, arms down). rise 0..1."""
    f = -1 if flip else 1; bl = .1 if (t % 3.9) < .12 else 1.0; r = cl(rise); G = "#e0b040"; HR = "#14101a"; w = sn(t * 1.2) * 12; sw = sn(t * 1.0) * 6; SD = tint(skin, -.4)
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" opacity="{alpha}" {OUT}>'
    i = uid(); o += f'<clipPath id="{i}"><rect x="-900" y="-1200" width="1800" height="1200"/></clipPath><g clip-path="url(#{i})"><g transform="translate({sw:.1f},{(1 - r) * 520 + 170 + sn(t * 1.3) * 5:.1f})">'
    o += sh(f"M-70,-420 Q-150,-250 {-140 + w:.0f},-30 L{-60 + w * .6:.0f},-30 Q-60,-200 -40,-360Z", HR, w=6, dk=0, lt=.3, extra=ln(f"M-70,-400 Q-120,-250 {-110 + w:.0f},-40 M-90,-380 Q-140,-230 {-130 + w:.0f},-60", "#4a3a5a", 4))
    o += sh(f"M70,-420 Q150,-250 {140 + w:.0f},-30 L{60 + w * .6:.0f},-30 Q60,-200 40,-360Z", HR, w=6, dk=0, lt=.3, extra=ln(f"M70,-400 Q120,-250 {110 + w:.0f},-40", "#4a3a5a", 4))

    def arm(g, a, e, hold=None):
        h = hand(skin, -g, "#2a1a14", 1.0, 3)
        if hold == "mirror": h += f'<g transform="translate(0,50) rotate({-g * 8})"><path d="M-5,-4 L-5,50 L5,50 L5,-4Z" fill="{G}" stroke-width="4"/><ellipse cx="0" cy="-48" rx="50" ry="62" fill="{G}" stroke-width="6"/><ellipse cx="0" cy="-48" rx="38" ry="50" fill="#cfeefa" stroke-width="3"/><path d="M-22,-70 q10,-18 28,-20" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/></g>'
        if hold == "comb": h += f'<g transform="translate(0,14) rotate(-90)"><path d="M-30,-12 H30 V6 H-30Z" fill="{G}" stroke-width="4"/>' + "".join(f'<path d="M{k},6 v28" stroke="{INK}" stroke-width="4"/>' for k in range(-26, 30, 9)) + '</g>'
        return (f'<g transform="translate({g * 66},-336) rotate({a:.1f})"><g transform="translate(0,104) rotate({e:.1f})"><g transform="translate(0,88)">{h}</g>' + sh(limbd(92, 17, 12, 1.1), skin, w=5.5, sx=7) + ln("M-18,68 Q0,76 18,68", G, 9) + '</g>' + sh(limbd(108, 22, 17, 1.1), skin, w=5.5, sx=8) + '</g>')
    sit = {"rise": ((14 + sn(t * 1.3) * 3, -10), (-122 + sn(t * 1.1) * 4, -50 + sn(t * 1.7) * 6), "mirror"), "beckon": ((12, -8), (-150 + sn(t * 1.2) * 5, -10 + sn(t * 5) * 30), None),
           "comb": ((14, -8), (-150, 80 + sn(t * 2.2) * 24), "comb"), "emerge": ((12, -6), (-12, -6), None)}[mode]
    (la, le), (ra, re), hold = sit
    o += arm(-1, la, le, None)
    o += sh("M-56,-352 Q-66,-250 -50,-130 Q-48,-60 -40,-20 L40,-20 Q48,-60 50,-130 Q66,-250 56,-352 Q0,-372 -56,-352Z", skin, w=6, sx=12, dk=.4, extra=ln("M-42,-140 Q0,-126 42,-140 M-40,-100 Q0,-88 40,-100", SD, 3) + f'<ellipse cx="-14" cy="-250" rx="16" ry="38" fill="{tint(skin, .3)}" opacity=".35" {ND}/>')
    o += sh("M-58,-342 Q-64,-290 -56,-246 Q0,-230 56,-246 Q64,-290 58,-342 Q0,-356 -58,-342Z", cloth, w=5.5, sx=10, extra=ln("M-56,-292 Q0,-276 56,-292", G, 6) + "".join(f'<path d="M{a},-330 l8,12 l-8,12 l-8,-12Z" fill="{G}" {ND}/>' for a in (-34, -12, 12, 34)))
    o += "".join(f'<circle cx="{a}" cy="{-366 + 36 * (1 - (a / 50) ** 2) * 1.0:.0f}" r="6.5" fill="{G}" stroke-width="3"/>' for a in (-46, -32, -16, 0, 16, 32, 46)) + sh("M-16,-376 L-18,-398 Q0,-410 18,-398 L16,-376Z", skin, w=5, sx=7)
    if snake:
        sp = [(-84 + k * 26, -330 + 24 * sn(t * 2.2 + k * .9) + (k * 9 if k > 3 else 0)) for k in range(8)]
        d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in sp)
        o += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#4a8a3a" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#d8c04a" stroke-width="5" stroke-dasharray="6 16" stroke-linecap="round"/>'
        hx, hy = sp[-1]; o += f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({-30 + sn(t * 2.2) * 14:.0f})"><path d="M-6,-16 Q26,-22 38,0 Q26,18 -6,16Z" fill="#4a8a3a" stroke-width="5"/><circle cx="18" cy="-5" r="5" fill="#ffd84a" stroke-width="2"/><path d="M38,0 l22,-4 l-6,8 l8,6 l-24,-6" fill="#d8303a" stroke-width="2.5" opacity="{.5 + .5 * (sn(t * 7) > 0)}"/></g>'
    o += arm(1, ra, re, hold)
    o += f'<g transform="translate(0,-440) rotate({sn(t * .9) * 4 + look[0] * 5:.1f})">' + sh("M-64,10 Q-76,-96 0,-102 Q76,-96 64,10 Q60,40 40,46 L-40,46 Q-60,40 -64,10Z", HR, w=6, dk=0, lt=.3)
    o += '<g transform="translate(0,-12) scale(1.12)">' + gface(skin, t, look, bl, "live", "#2a1810", "smile", 0, "#0a0a10", "#a8404a", hollow=False, mean=-4) + '</g>'
    o += sh("M-62,-30 Q-70,-100 0,-108 Q70,-100 62,-30 Q40,-70 0,-62 Q-40,-70 -62,-30Z", HR, w=5, dk=0, lt=.3)
    o += sh("M-66,-62 Q0,-128 66,-62 L62,-34 Q0,-92 -62,-34Z", cloth, w=5.5, sx=8, extra=ln("M-56,-52 Q0,-102 56,-52", G, 5)) + f'<circle cx="0" cy="-92" r="9" fill="{G}" stroke-width="4"/>'
    return o + '</g></g></g></g>'
