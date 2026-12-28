"""Drawing kit for the dark-documentary look: thick wobbly ink, flat shading, grey skin, one glowing accent colour.
All functions return SVG strings on the 1350x2400 scene canvas (see make_docu.py)."""
import math, random

INK = "#0d0c10"; SKIN = "#8d8c8b"; SKIN_S = "#626267"; SKIN_L = "#b3b1ab"
MUD = "#5a4330"; CLOTH = "#a49a78"; NIGHT = "#141b22"; PAPER = "#d8d0b6"; AMBER = "#ffb02e"
SW = 8
CW, CH = 1350, 2400
_n = [0]


def uid():
    _n[0] += 1
    return f"u{_n[0]}"


def wrap(body, wob=True):
    """Wrap a layer so every line gets a slight hand-drawn wobble."""
    d = ('<defs><filter id="wob" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency="0.017" '
         'numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7"/></filter></defs>')
    return d + (f'<g filter="url(#wob)">{body}</g>' if wob else body)


def path(d, fill="none", stroke=INK, sw=SW, op=1.0, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}" {extra}/>'


def ell(cx, cy, rx, ry, fill, stroke=INK, sw=SW, rot=0, op=1.0, extra=""):
    tf = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw if stroke != "none" else 0}" opacity="{op}"{tf} {extra}/>'


def rect(x, y, w, h, fill, stroke=INK, sw=SW, rx=0, op=1.0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw if stroke != "none" else 0}" opacity="{op}" {extra}/>'


def poly(pts, fill, stroke=INK, sw=SW, op=1.0):
    return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw if stroke != "none" else 0}" opacity="{op}"/>'


def line(x1, y1, x2, y2, stroke=INK, sw=SW, op=1.0):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'


def g(body, tf="", extra=""):
    return f'<g transform="{tf}" {extra}>{body}</g>'


def clipped(shape_for_clip, inner):
    i = uid()
    return f'<clipPath id="{i}">{shape_for_clip}</clipPath><g clip-path="url(#{i})">{inner}</g>'


def text(x, y, s, size=60, fill=INK, anchor="middle", family="EB Garamond, Georgia, serif", weight=800, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-family="{family}" '
            f'font-weight="{weight}" {extra}>{s}</text>')


def speckle(seed, n, x0, y0, x1, y1, color=INK, a=0.22, rmin=2, rmax=8):
    r = random.Random(seed); out = []
    for _ in range(n):
        x, y, rr = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(rmin, rmax)
        out.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * r.uniform(1, 2.6):.1f}" ry="{rr:.1f}" fill="{color}" opacity="{a * r.uniform(.5, 1):.2f}" transform="rotate({r.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>')
    return "".join(out)


def radial(cx, cy, r, color=AMBER, a=0.9, mid=0.35):
    i = uid()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{color}" stop-opacity="{a}"/>'
            f'<stop offset="{mid}" stop-color="{color}" stop-opacity="{a * 0.45}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{i})"/>')


def vlight(x0, y0, x1, y1, w0, w1, color="#aebdcc", a=0.22):
    """A soft slanted beam of light (window light)."""
    i = uid()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{color}" stop-opacity="{a}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient></defs>'
            f'<polygon points="{x0 - w0},{y0} {x0 + w0},{y0} {x1 + w1},{y1} {x1 - w1},{y1}" fill="url(#{i})"/>')


# ------------------------------------------------------------------ people
WHO = {
    "child": dict(hair="#2b221d", cloth="#6f7457", cloth2="#545842", kind="braids", gaunt=0.4),
    "mom": dict(hair="#3a2e26", cloth="#7a6048", cloth2="#5e4a38", kind="scarf", scarf="#5d6350", gaunt=1.0),
    "grown": dict(hair="#2e2622", cloth="#5f6670", cloth2="#484e57", kind="bob", gaunt=0.0),
    "daughter": dict(hair="#3b2d24", cloth="#7a869b", cloth2="#5f6a7d", kind="pigtails", gaunt=0.0),
}


def torso(who, x, y, s=3.0, flip=False):
    """Shoulders + neck, static (the breathing is done by the head's sway)."""
    c = WHO[who]
    body = (path("M-158,300 Q-166,150 -56,128 L56,128 Q166,150 158,300 L158,420 L-158,420 Z", c["cloth"]) +
            path("M-56,128 Q0,196 56,128", SKIN_S, extra='stroke-width="7"') +
            clipped(path("M-158,300 Q-166,150 -56,128 L56,128 Q166,150 158,300 L158,420 L-158,420 Z", "#000", sw=0),
                    ell(150, 290, 150, 220, INK, "none", op=0.28)))
    body_clip = path("M-158,300 Q-166,150 -56,128 L56,128 Q166,150 158,300 L158,420 L-158,420 Z", "#000", sw=0)
    rib = "".join(line(-150 + k * 12, 140, -150 + k * 12, 420, INK, 2, 0.16) for k in range(26))
    folds = path("M-120,190 Q-90,230 -110,300 M120,190 Q92,232 112,300 M-60,330 Q-20,350 -40,410 M70,320 Q40,350 60,414", "none", INK, 4, 0.28)
    body += clipped(body_clip, (rib if who in ("child", "grown", "daughter") else "") + folds)
    if who == "mom":
        body += rect(-52, 214, 104, 72, "#8f8873", INK, 5) + path("M-120,260 L-112,300 L-92,296 L-96,254 Z", "#5d4a3a", INK, 4, 0.9)
    if who == "child":
        body += "".join(ell(0, 215 + i * 52, 6, 6, INK, "none") for i in range(4)) + path("M0,196 L0,420", "none", sw=5)
    elif who == "mom":
        body += path("M-96,206 Q0,168 96,206 L120,420 L-120,420 Z", "#a8a08a") + ell(0, 232, 5, 5, INK, "none") + path("M-62,172 L-62,206 M62,172 L62,206", "none", sw=6)
    elif who == "grown":
        body += path("M-70,134 L0,236 L70,134", "none", sw=7) + "".join(ell(0, 262 + i * 48, 6, 6, INK, "none") for i in range(3))
    else:
        body += path("M-76,132 Q0,232 76,132 L48,128 L0,176 L-48,128 Z", "#d6d0be")
    neck = path("M-36,60 L-36,142 Q0,176 36,142 L36,60 Z", SKIN_S)
    tf = f"translate({x} {y}) scale({-s if flip else s} {s})"
    return g(neck + body, tf)


def _brow(side, kind):
    sx = side
    pts = {"calm": (-60, -52, -18, -56), "up": (-60, -62, -18, -70), "scared": (-62, -48, -16, -74),
           "sad": (-60, -46, -16, -64), "ask": (-60, -50, -16, -66)}[kind]
    x1, y1, x2, y2 = pts
    if sx > 0: x1, x2 = -x1, -x2
    if kind == "ask" and sx > 0: y2 -= 8
    return path(f"M{x1},{y1} Q{(x1 + x2) / 2},{min(y1, y2) - 10} {x2},{y2}", "none", sw=11)


def head(who, expr="calm", t=0.0, look=(0.0, 0.0), x=0, y=0, s=3.0, tremble=False, phase=0.0, flip=False, tilt=0.0):
    """Animated head with hair: breathing sway, blinks, eye drift, expressions. Centre of the face is (x, y)."""
    c = WHO[who]; gaunt = c["gaunt"]
    sway = math.sin(2 * math.pi * (t + phase) / 2.5)
    rot = sway * 1.0 + tilt + (math.sin(t * 47) * 0.9 if tremble else 0)
    ph = (t + phase) % 3.3
    blink = (ph / 0.06 if ph < 0.06 else 1 - (ph - 0.06) / 0.07 if ph < 0.13 else 0.0)
    lid = {"calm": 0.16, "smile": 0.02, "scared": 0.0, "sad": 0.3, "weak": 0.34, "ask": 0.0, "whisper": 0.25}[expr]
    lx = look[0] + 0.22 * math.sin(t * 0.9 + phase); ly = look[1] + 0.12 * math.sin(t * 0.6 + 1 + phase)
    pup = 5 if expr == "scared" else 8.5
    out = []
    # hair behind the head
    if c["kind"] == "braids":
        for sd in (-1, 1):
            for k in range(5):
                out.append(ell(sd * (96 + k * 3), 56 + k * 34, 21, 22, c["hair"], sw=6))
            out.append(ell(sd * 101, 208, 11, 11, "#6b5a46", sw=5))
    elif c["kind"] == "pigtails":
        for sd in (-1, 1):
            out.append(path(f"M{sd * 78},-60 Q{sd * 190},-40 {sd * 182},64 Q{sd * 176},120 {sd * 150},130 Q{sd * 120},90 {sd * 104},-10 Z", c["hair"], sw=6))
            out.append(ell(sd * 100, -52, 12, 14, "#7d4a4a", sw=5))
    elif c["kind"] == "bob":
        out.append(path("M-112,-30 Q-124,-130 0,-132 Q124,-130 112,-30 L118,82 Q70,96 56,40 L-56,40 Q-70,96 -118,82 Z", c["hair"], sw=7))
    # ears
    out.append(ell(-93, 10, 15, 24, SKIN_S, sw=6)); out.append(ell(93, 10, 15, 24, SKIN_S, sw=6))
    # face
    face = ell(0, 0, 92, 106, SKIN, sw=8)
    out.append(face)
    out.append(clipped(ell(0, 0, 92, 106, "#000", sw=0), ell(30, 18, 92, 106, SKIN_S, "none", op=0.42) + ell(-36, -56, 30, 15, SKIN_L, "none", rot=-22, op=0.7)))
    if gaunt > 0.2:                                                          # hollow cheeks
        out.append(clipped(ell(0, 0, 92, 106, "#000", sw=0), "".join(ell(sd * 64, 40, 20, 40 * (0.6 + gaunt * 0.5), SKIN_S, "none", op=0.55, rot=sd * 12) for sd in (-1, 1))))
    # skin details: freckles for the young, cheek lines for the gaunt
    if who in ("child", "daughter"):
        out.append("".join(ell(sd * (30 + 14 * (k % 3)) + (k % 2) * 6, 38 + (k // 3) * 11, 2.6, 2.6, "#5a4c46", "none", op=0.55) for sd in (-1, 1) for k in range(6)))
    if gaunt > 0.3:
        out.append(path("M-52,36 Q-46,66 -30,84 M52,36 Q46,66 30,84", "none", SKIN_S, 5, 0.7 * gaunt) + path("M-60,-34 Q-40,-42 -20,-34 M20,-34 Q40,-42 60,-34", "none", SKIN_S, 4, 0.45))
    # eyes
    for sd in (-1, 1):
        ex = sd * 38
        out.append(ell(ex, 6, 34, 28, "#47464f", "none", op=0.6))                      # tired rings
        out.append(ell(ex, -4, 26, 29, "#e9e4d4", sw=5))
        ix, iy = ex + lx * 9, -4 + ly * 9
        eye_clip = ell(ex, -4, 26, 29, "#000", sw=0)
        out.append(clipped(eye_clip, ell(ix, iy, 14, 14, "#5a5048", INK, 3) + ell(ix, iy, pup, pup, INK, "none") + ell(ix + 4, iy - 5, 3.4, 3.4, "#fff", "none") +
                            rect(ex - 40, -40, 80, 2 + 66 * max(lid, blink), SKIN, "none") +
                            (rect(ex - 40, -40 + 66 * max(lid, blink), 80, 5, INK, "none") if max(lid, blink) > 0.02 else "")))
        out.append(ell(ex, -4, 26, 29, "none", sw=5))
        out.append(path(f"M{ex - 24},12 Q{ex},28 {ex + 24},12", "none", SKIN_S, 4, 0.55))
        if who in ("mom", "grown", "daughter", "child"):
            out.append(path(f"M{ex + sd * 24},-24 l{sd * 11},-7 M{ex + sd * 14},-30 l{sd * 8},-11 M{ex + sd * 3},-32 l{sd * 3},-12", "none", INK, 4))
        out.append(_brow(sd, {"calm": "calm", "smile": "up", "scared": "scared", "sad": "sad", "weak": "sad", "ask": "ask", "whisper": "calm"}[expr]))
    out.append(path("M2,10 Q-12,40 6,46", "none", SKIN_S, 6))
    out.append(path("M-4,46 Q6,50 14,44", "none", INK, 5, 0.8))
    # mouth
    if expr == "smile":
        out.append(path("M-36,60 Q0,94 36,58", "none", INK, 7) + path("M-40,56 q-6,-6 -10,-14 M40,54 q6,-6 10,-14", "none", SKIN_S, 5, 0.8))
    elif expr == "scared":
        out.append(ell(0, 76, 14, 20, INK, "none") + ell(0, 84, 8, 8, "#5a2e30", "none"))
    elif expr in ("sad",):
        out.append(path("M-24,78 Q0,58 24,78", "none", INK, 7))
    elif expr == "weak":
        out.append(path("M-30,70 Q0,88 30,66", "none", INK, 7))
    elif expr == "ask":
        out.append(ell(0, 74, 12, 12, INK, "none"))
    elif expr == "whisper":
        out.append(path("M-20,72 Q0,78 20,72", "none", INK, 7))
    else:
        out.append(path("M-24,71 Q-12,64 0,68 Q12,64 24,70 Q0,80 -24,71 Z", "#6b4e4e", INK, 5, 0.95) + path("M-22,71 Q0,76 22,70", "none", INK, 5))
    # hair in front
    if c["kind"] in ("braids", "pigtails"):
        out.append(path("M-98,-12 Q-108,-116 0,-118 Q108,-116 98,-12 Q82,-54 40,-62 Q-10,-84 -60,-52 Q-86,-40 -98,-12 Z", c["hair"], sw=7))
        out.append(path("M-60,-52 Q-20,-70 40,-62", "none", SKIN_L, 4, 0.25))
    elif c["kind"] == "scarf":
        out.append(path("M-106,50 Q-120,-110 0,-124 Q120,-110 106,50 L90,12 Q60,-52 0,-56 Q-60,-52 -90,12 Z", c["scarf"], sw=7))
        out.append("".join(ell(px, py, 5, 5, "#aeb0a0", "none", op=0.7) for px, py in ((-70, -60), (-30, -88), (20, -92), (62, -70), (-92, -14), (90, -16), (0, -66), (-46, -48), (46, -50))))
        out.append(path("M-106,50 Q-112,130 -86,160 Q-80,110 -90,12 Z", c["scarf"], sw=6) + path("M106,50 Q112,130 86,160 Q80,110 90,12 Z", c["scarf"], sw=6))
    elif c["kind"] == "bob":
        out.append(path("M-102,-4 Q-110,-122 0,-122 Q110,-122 102,-4 Q96,-52 40,-70 Q-30,-52 -102,-4 Z", c["hair"], sw=7))
        out.append(path("M-102,-4 Q-90,40 -98,84 L-84,70 Q-80,20 -88,-14 Z M102,-4 Q90,40 98,84 L84,70 Q80,20 88,-14 Z", c["hair"], sw=5))
    if c["kind"] in ("braids", "pigtails", "bob"):
        out.append("".join(path(f"M{-80 + k * 22},-100 Q{-70 + k * 22},-70 {-60 + k * 20},-56", "none", SKIN_L, 3, 0.22) for k in range(8)))
    if c["kind"] == "braids" and expr != "calm_hat":
        out.append(path("M-30,-98 Q0,-84 30,-98", "none", SKIN_L, 4, 0.3))
    tf = f"translate({x} {y + sway * 4}) rotate({rot}) scale({-s if flip else s} {s})"
    return g("".join(out), tf)


# ------------------------------------------------------------------ hands (seen from above) and props
def _hand_parts(pose):
    if pose == "closed":
        return [("e", 0, -12, 78, 68)], [(-44, -52, -46, -86, 36), (-14, -62, -14, -98, 38), (16, -60, 16, -94, 37), (46, -50, 48, -80, 34)], (-62, -10, -70, -60, 36)
    if pose == "cup":
        return [("e", 0, 0, 72, 62)], [(-45, -40, -56, -112, 33), (-15, -48, -18, -128, 34), (15, -48, 20, -124, 34), (45, -40, 58, -104, 31)], (-58, 4, -92, -42, 36)
    if pose == "weak":
        return [("e", 0, 0, 66, 60)], [(-42, -38, -58, -104, 31), (-14, -46, -20, -116, 32), (14, -46, 22, -112, 32), (42, -38, 60, -96, 29)], (-54, 4, -88, -30, 33)
    return [("e", 0, 0, 72, 62)], [(-46, -40, -58, -128, 33), (-15, -50, -18, -146, 34), (16, -50, 20, -140, 34), (46, -40, 60, -118, 31)], (-60, 6, -100, -52, 36)


def hand(x, y, rot=0, pose="open", s=1.0, sleeve="#6f7457", flip=False, curl=0.0):
    """A hand seen from above, fingers pointing up in local space. curl 0..1 closes the fingers over the palm."""
    palm, fingers, thumb = _hand_parts(pose)
    out = []
    out.append(path("M-78,66 L-92,300 L92,300 L78,66 Q0,96 -78,66 Z", sleeve, sw=8))
    out.append(path("M-86,170 Q0,194 86,170", "none", INK, 5, 0.6))
    ink, fill = [], []
    for _, cx, cy, rx, ry in palm:
        ink.append(ell(cx, cy, rx, ry, INK, "none", extra=f'transform="scale(1.0)" stroke="{INK}" stroke-width="0"'))
    pl = []
    for fx1, fy1, fx2, fy2, w in fingers:
        fx2c = fx1 + (fx2 - fx1) * (1 - 0.62 * curl); fy2c = fy1 + (fy2 - fy1) * (1 - 0.85 * curl)
        pl.append((fx1, fy1, fx2c, fy2c, w))
    tx1, ty1, tx2, ty2, tw = thumb
    tx2c = tx1 + (tx2 - tx1) * (1 - 0.55 * curl); ty2c = ty1 + (ty2 - ty1) * (1 - 0.3 * curl)
    # outline pass
    out.append("".join(line(a, b, c_, d, INK, w + 14) for a, b, c_, d, w in pl) + line(tx1, ty1, tx2c, ty2c, INK, tw + 14) +
               "".join(ell(cx, cy, rx + 7, ry + 7, INK, "none") for _, cx, cy, rx, ry in palm))
    out.append("".join(line(a, b, c_, d, SKIN, w) for a, b, c_, d, w in pl) + line(tx1, ty1, tx2c, ty2c, SKIN, tw) +
               "".join(ell(cx, cy, rx, ry, SKIN, "none") for _, cx, cy, rx, ry in palm))
    out.append(clipped("".join(ell(cx, cy, rx, ry, "#000", "none") for _, cx, cy, rx, ry in palm), ell(28, 22, 78, 62, SKIN_S, "none", op=0.5)))
    if pose != "closed":
        out.append(path("M-30,-6 Q0,14 34,-4", "none", SKIN_S, 5, 0.7) + path("M-26,26 Q4,38 30,24", "none", SKIN_S, 5, 0.6))
    out.append("".join(line(a, b + 4, a + (c_ - a) * 0.15, b + (d - b) * 0.15, SKIN_S, w * 0.35, 0.6) for a, b, c_, d, w in pl))
    tf = f"translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})"
    return g("".join(out), tf)


def bulb(x, y, s=1.0, rot=0, dry=False, glow_ring=True):
    body = "#d9a95a" if not dry else "#9a8658"
    d = "M0,-118 C10,-80 74,-44 74,22 C74,84 34,114 0,114 C-34,114 -74,84 -74,22 C-74,-44 -10,-80 0,-118 Z"
    parts = [path(d, body, sw=8)]
    parts.append(clipped(path(d, "#000", sw=0), ell(34, 28, 74, 110, "#8a5a1e", "none", op=0.34) + ell(-30, -20, 22, 52, "#fff0c0", "none", rot=18, op=0.45)))
    for k in (-1, 0, 1):
        parts.append(path(f"M{k * 22},-56 Q{k * 62},10 {k * 40},96", "none", "#6e4a1a", 4, 0.55))
    if dry:
        parts.append("".join(path(f"M{a},{b} l{c_},{e}", "none", "#4a3c20", 3, 0.6) for a, b, c_, e in ((-30, -20, 14, 22), (22, 0, -12, 26), (-10, 50, 20, 16))))
    parts.append(path("M0,-118 Q-8,-146 10,-160", "none", INK, 7))
    parts.append("".join(path(f"M{k * 14},112 q{k * 7},22 {k * 3},40", "none", INK, 4) for k in (-2, -1, 0, 1, 2)))
    return g("".join(parts), f"translate({x} {y}) rotate({rot}) scale({s})")


def bulb_glow(x, y, r=330, a=0.85):
    return radial(x, y, r, AMBER, a, 0.3) + radial(x, y, r * 0.45, "#ffe3a0", a * 0.7, 0.3)


def bowl(x, y, s=1.0, fill_level=1.0, soup="#8b7a50", top=True):
    """A bowl seen from above."""
    p = [ell(0, 0, 150, 150, "#a9a79b", sw=9), ell(0, 0, 118, 118, "#7e7d74", sw=6)]
    if fill_level > 0.05:
        p.append(ell(0, 4, 104 * math.sqrt(fill_level), 104 * math.sqrt(fill_level), soup, "none"))
        p.append(ell(-20, -18, 36 * fill_level, 18 * fill_level, "#b8a878", "none", op=0.5))
    p.append(clipped(ell(0, 0, 150, 150, "#000", sw=0), ell(46, 40, 150, 150, INK, "none", op=0.22)))
    return g("".join(p), f"translate({x} {y}) scale({s})")


def spoon(x, y, rot=0, s=1.0):
    return g(path("M0,-70 Q34,-70 34,-20 Q34,26 0,26 Q-34,26 -34,-20 Q-34,-70 0,-70 Z", "#b9b8ae", sw=7) + path("M0,26 L0,210", "none", "#b9b8ae", 20) + line(0, 26, 0, 210, INK, 4, 0.0),
             f"translate({x} {y}) rotate({rot}) scale({s})")


# ------------------------------------------------------------------ rooms and places
def wall_plaster(seed, y0=0, y1=1600, base="#3b4047", patch="#4a5058"):
    r = random.Random(seed); out = [rect(-20, y0, CW + 40, y1 - y0, base, "none", 0)]
    for _ in range(9):
        x, y, w, h = r.uniform(0, 1200), r.uniform(y0, y1 - 200), r.uniform(120, 380), r.uniform(100, 320)
        pts = [(x + w * (0.5 + 0.5 * math.cos(a)) * r.uniform(.7, 1.1), y + h * (0.5 + 0.5 * math.sin(a)) * r.uniform(.7, 1.1)) for a in [k * 0.9 for k in range(7)]]
        out.append(poly(pts, patch, INK, 4, 0.55))
    for _ in range(5):
        x, y = r.uniform(80, 1250), r.uniform(y0, y1 - 300)
        out.append(path(f"M{x:.0f},{y:.0f} l{r.uniform(-30, 30):.0f},{r.uniform(50, 110):.0f} l{r.uniform(-40, 40):.0f},{r.uniform(40, 120):.0f} l{r.uniform(-30, 30):.0f},{r.uniform(30, 80):.0f}", "none", INK, 4, 0.55))
    out.append(speckle(seed + 3, 70, 0, y0, CW, y1, INK, 0.2, 2, 7))
    return "".join(out)


def planks(y0, base="#2d2822"):
    out = [rect(-20, y0, CW + 40, CH - y0 + 20, base, "none", 0)]
    for i in range(0, 9):
        out.append(line(-20, y0 + i * 90, CW + 20, y0 + i * 90 + i * 14, INK, 5, 0.7))
    out.append(speckle(11, 50, 0, y0, CW, CH, INK, 0.25, 3, 9))
    return "".join(out)


def window(x, y, w, h, frost=1.0, light="#9db0c2", shutter=False, panes=(2, 3), view=None):
    """A window with frosted panes. `view`: svg drawn inside the glass (e.g. a street or sky)."""
    p = [rect(x - 22, y - 22, w + 44, h + 44, "#4b3d31", sw=9)]
    glass = rect(x, y, w, h, light, "none")
    if view: glass = rect(x, y, w, h, "#3b4650", "none") + view
    p.append(glass)
    if frost > 0:
        r = random.Random(7)
        for _ in range(int(40 * frost)):
            cx, cy = r.uniform(x, x + w), r.uniform(y, y + h)
            p.append(path(f"M{cx:.0f},{cy:.0f} l{r.uniform(-50, 50):.0f},{r.uniform(-60, 20):.0f} l{r.uniform(-30, 30):.0f},{r.uniform(-50, 10):.0f}", "none", "#e6eef5", 3, 0.5 * frost))
    cols, rows = panes
    for i in range(1, cols): p.append(line(x + w * i / cols, y, x + w * i / cols, y + h, INK, 10))
    for j in range(1, rows): p.append(line(x, y + h * j / rows, x + w, y + h * j / rows, INK, 10))
    p.append(rect(x, y, w, h, "none", INK, 10))
    p.append(rect(x - 40, y + h + 20, w + 80, 34, "#5a4a3c", sw=8))
    return "".join(p)


def table(y, color="#5a4330"):
    return (rect(-30, y, CW + 60, 170, color, sw=9) + rect(-30, y + 170, CW + 60, 700, "#3d2e22", sw=9) +
            line(-30, y + 36, CW + 30, y + 36, "#7a5b40", 5, 0.8) + speckle(21, 40, 0, y, CW, y + 160, INK, 0.3, 3, 8))


def gable_row(y_base, x0, x1, seed=1, colors=("#47474d", "#3d3c42", "#524b45", "#444851"), lit=0.15, h_range=(520, 820)):
    """Amsterdam canal houses with stepped/bell gables."""
    r = random.Random(seed); x = x0; out = []
    while x < x1:
        w = r.uniform(170, 260); h = r.uniform(*h_range); col = r.choice(colors)
        top = y_base - h
        kind = r.choice(("step", "bell", "spout"))
        if kind == "step":
            d = f"M{x},{y_base} L{x},{top + 140} L{x + w * .18},{top + 140} L{x + w * .18},{top + 90} L{x + w * .34},{top + 90} L{x + w * .34},{top + 40} L{x + w * .66},{top + 40} L{x + w * .66},{top + 90} L{x + w * .82},{top + 90} L{x + w * .82},{top + 140} L{x + w},{top + 140} L{x + w},{y_base} Z"
        elif kind == "bell":
            d = f"M{x},{y_base} L{x},{top + 150} Q{x + w * .1},{top + 90} {x + w * .25},{top + 90} Q{x + w * .4},{top + 80} {x + w * .5},{top} Q{x + w * .6},{top + 80} {x + w * .75},{top + 90} Q{x + w * .9},{top + 90} {x + w},{top + 150} L{x + w},{y_base} Z"
        else:
            d = f"M{x},{y_base} L{x},{top + 120} L{x + w * .5},{top} L{x + w},{top + 120} L{x + w},{y_base} Z"
        out.append(path(d, col, INK, 7))
        rows = int(h // 170)
        for rr in range(rows):
            for cc in range(2):
                wx = x + w * (0.2 + 0.4 * cc); wy = top + 200 + rr * 150
                if wy > y_base - 110: continue
                on = r.random() < lit
                out.append(rect(wx, wy, w * 0.22, 96, "#cfae6a" if on else "#202630", INK, 5))
                out.append(line(wx + w * .11, wy, wx + w * .11, wy + 96, INK, 4))
        x += w + r.uniform(-6, 4)
    return "".join(out)


def snow_ground(y, seed=3):
    out = [path(f"M-20,{y} Q300,{y - 36} 640,{y - 10} Q1000,{y - 44} 1380,{y - 8} L1380,{CH + 20} L-20,{CH + 20} Z", "#aeb6bd", INK, 8)]
    out.append(clipped(path(f"M-20,{y} L1380,{y} L1380,{CH + 20} L-20,{CH + 20} Z", "#000", sw=0), ell(900, y + 500, 800, 420, "#6f7a86", "none", op=0.35)))
    out.append(speckle(seed, 60, 0, y, CW, y + 700, "#7f8a95", 0.35, 3, 12))
    return "".join(out)


def bare_tree(x, y, s=1.0, seed=2, col="#2a2522"):
    r = random.Random(seed); out = []

    def branch(px, py, ang, ln, w, depth):
        if depth == 0 or ln < 20: return
        nx, ny = px + math.cos(ang) * ln, py + math.sin(ang) * ln
        out.append(line(px, py, nx, ny, INK, w + 4)); out.append(line(px, py, nx, ny, col, w))
        for da in (-0.5, 0.45):
            branch(nx, ny, ang + da + r.uniform(-.2, .2), ln * r.uniform(.62, .78), max(3, w * .68), depth - 1)
    branch(0, 0, -math.pi / 2, 210, 30, 6)
    return g("".join(out), f"translate({x} {y}) scale({s})")


def person_sil(x, y, s=1.0, col="#1b1a1f", helmet=False, bag=False, cap=False, rifle=False, walk=0.0):
    """Small silhouette figure (background extras)."""
    p = [ell(0, -168, 26, 30, col, INK, 5), path(f"M-34,-140 Q0,-156 34,-140 L40,20 L-40,20 Z", col, INK, 5),
         path(f"M-30,20 L{-34 + walk * 14},150 L-6,150 L0,20 Z", col, INK, 5), path(f"M30,20 L{34 - walk * 14},150 L6,150 L0,20 Z", col, INK, 5)]
    if helmet: p.append(path("M-34,-176 Q0,-224 34,-176 L38,-164 L-38,-164 Z", "#2a2c2a", INK, 5))
    if cap: p.append(path("M-30,-184 Q0,-208 30,-184 L38,-176 L-30,-172 Z", "#2a2c2a", INK, 5))
    if bag: p.append(ell(42, -60, 36, 60, "#3a342a", INK, 5, rot=12))
    if rifle: p.append(line(26, -110, 80, -250, INK, 9) + line(26, -110, 34, 30, INK, 9))
    return g("".join(p), f"translate({x} {y}) scale({s})")


def paper_sheet(x, y, w, h, rot=0, fill=PAPER, lines_n=0):
    p = rect(-w / 2, -h / 2, w, h, fill, sw=8) + clipped(rect(-w / 2, -h / 2, w, h, "#000", sw=0), ell(w * .35, h * .3, w, h, "#7a6c4c", "none", op=0.25))
    for i in range(lines_n):
        p += line(-w / 2 + 40, -h / 2 + 90 + i * 46, w / 2 - 40, -h / 2 + 90 + i * 46, "#6a5d44", 4, 0.6)
    return g(p, f"translate({x} {y}) rotate({rot})")


def sprout(x, y, k=1.0):
    """A tulip leaf pair growing from the bulb; k 0..1."""
    return g(path("M0,0 C-20,-80 -90,-150 -70,-300 C-40,-230 10,-150 0,0 Z", "#667a4a", INK, 7) + path("M0,0 C20,-90 70,-170 100,-290 C50,-230 -4,-140 0,0 Z", "#76904f", INK, 7),
             f"translate({x} {y}) scale({k})")


# ------------------------------------------------------------------ optional AI/hand-made background images
def img_layer(path_, grade=0.18):
    """Full-canvas background from an image file (cover-fit), slightly darkened so it sits with the drawn characters."""
    import base64, mimetypes
    mt = mimetypes.guess_type(path_)[0] or "image/png"
    b64 = base64.b64encode(open(path_, "rb").read()).decode()
    return (f'<image x="0" y="0" width="{CW}" height="{CH}" preserveAspectRatio="xMidYMid slice" href="data:{mt};base64,{b64}"/>'
            f'<rect width="{CW}" height="{CH}" fill="#0b0d12" opacity="{grade}"/>')
