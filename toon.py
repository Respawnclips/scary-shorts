"""Cartoon drawing helpers: every function returns an SVG fragment for a 1350x2400 canvas.
Characters stand with their feet at (x, y). Thick dark outlines, muted night palette."""
import random, itertools

_n = itertools.count()
OUT = 'stroke="#0d0f15" stroke-width="6"'


def uid():
    return f"g{next(_n)}"


def tint(col, k):
    """Lighter (k > 0) or darker (k < 0) version of a #rrggbb colour."""
    if not (isinstance(col, str) and len(col) == 7 and col[0] == "#"): return col
    c = [int(col[j:j + 2], 16) for j in (1, 3, 5)]
    c = [v + (255 - v) * k if k > 0 else v * (1 + k) for v in c]
    return "#" + "".join(f"{int(round(v)):02x}" for v in c)


def texture(body, fx=0.012, fy=0.03, dark=.5, seed=3, col="#000000"):
    """Static layers only (slow filter): paint soft brush-like blotches over the shapes in body."""
    i = uid(); r, g, b = (int(col[j:j + 2], 16) / 255 for j in (1, 3, 5))
    return (f'<filter id="{i}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="{fx} {fy}" numOctaves="5" seed="{seed}"/>'
            f'<feColorMatrix values="0 0 0 0 {r:.3f} 0 0 0 0 {g:.3f} 0 0 0 0 {b:.3f} {dark * 4:.2f} 0 0 0 {-dark * 1.75:.2f}" result="n"/>'
            f'<feComposite in="n" in2="SourceAlpha" operator="in" result="m"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="m"/></feMerge></filter>'
            f'<g filter="url(#{i})">{body}</g>')


def sky(top="#141d36", bot="#5d6f8a"):
    i = uid()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="1350" height="2400" fill="url(#{i})"/>'
            + _cloudwash(top, bot))


def _cloudwash(top, bot):
    """Painted cloud banks over a sky gradient, in the sky's own colours."""
    out = ""
    for k, (col, op, sd) in enumerate(((tint(bot, .22), .55, 4), (tint(top, -.45), .6, 11))):
        i = uid(); r, g, b = (int(col[j:j + 2], 16) / 255 for j in (1, 3, 5)) if len(col) == 7 else (.1, .1, .15)
        out += (f'<filter id="{i}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".0011 .0042" numOctaves="5" seed="{sd}"/>'
                f'<feColorMatrix values="0 0 0 0 {r:.3f} 0 0 0 0 {g:.3f} 0 0 0 0 {b:.3f} 4.2 0 0 0 -2"/></filter>'
                f'<rect width="1350" height="2400" filter="url(#{i})" opacity="{op}"/>')
    return out


def stars(seed=1, n=45, ymax=1100):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(0, 1350)}" cy="{r.randint(0, ymax)}" r="{r.choice([2, 2, 3, 4])}" '
                   f'fill="#dfe6f5" opacity="{r.uniform(.35, .9):.2f}"/>' for _ in range(n))


def glow(x, y, r, col, op=0.8):
    i = uid()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/>')


def moon(x, y, r=110, col="#ebe6d0"):
    return (glow(x, y, r * 3.2, col, 0.38) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" {OUT}/>'
            f'<circle cx="{x - r * .3}" cy="{y - r * .2}" r="{r * .18}" fill="#cfc9b0"/>'
            f'<circle cx="{x + r * .32}" cy="{y + r * .3}" r="{r * .12}" fill="#cfc9b0"/>'
            f'<circle cx="{x + r * .1}" cy="{y - r * .5}" r="{r * .08}" fill="#cfc9b0"/>')


def clouds(seed=3, col="#0c1122", n=7, ymax=900, op=.85):
    r = random.Random(seed); s = f'<g fill="{col}" opacity="{op}">'
    for _ in range(n):
        x, y = r.randint(-100, 1350), r.randint(0, ymax)
        for k in range(5):
            s += f'<ellipse cx="{x + k * 110}" cy="{y + r.randint(-30, 30)}" rx="{r.randint(120, 200)}" ry="{r.randint(60, 100)}"/>'
    return s + '</g>'


def fog(y, h, col="#93a3bb", op=.45):
    i = uid()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/>'
            f'</linearGradient></defs><rect x="0" y="{y}" width="1350" height="{h}" fill="url(#{i})"/>')


def bare_tree(x, y, h, col="#1a2233", seed=None, w=None):
    r = random.Random(seed if seed is not None else int(x)); w = w or max(8, h / 20)
    tx = x + r.randint(-15, 15)
    s = f'<g fill="none" stroke="{col}"><path d="M{x},{y} L{tx},{y - h}" stroke-width="{w:.0f}"/>'
    for k in range(6):
        f = r.uniform(.35, .95); bx = x + (tx - x) * f; by = y - h * f
        d = 1 if k % 2 else -1; L = h * r.uniform(.2, .36)
        ex, ey = bx + d * L, by - L * r.uniform(.5, 1.0)
        s += f'<path d="M{bx:.0f},{by:.0f} Q{bx + d * L * .5:.0f},{by - L * .1:.0f} {ex:.0f},{ey:.0f}" stroke-width="{w * .45:.0f}"/>'
        s += f'<path d="M{(bx + ex) / 2 + d * L * .1:.0f},{(by + ey) / 2:.0f} l{d * L * .3:.0f},{-L * .38:.0f}" stroke-width="{max(3, w * .26):.0f}"/>'
    return s + '</g>'


def treeline(y, col="#27344a", seed=2, hmin=280, hmax=560, step=95, x0=-40, x1=1400):
    r = random.Random(seed)
    return "".join(bare_tree(x + r.randint(-25, 25), y, r.randint(hmin, hmax), col, seed * 100 + x)
                   for x in range(x0, x1, step))


def ground(y, col="#4a4035", seed=5, pebbles=True):
    r = random.Random(seed)
    i = uid()
    s = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{tint(col, .2)}"/><stop offset=".35" stop-color="{col}"/>'
         f'<stop offset="1" stop-color="{tint(col, -.45)}"/></linearGradient></defs>')
    s += texture(f'<path d="M-20,{y} Q340,{y - 34} 675,{y} T1370,{y - 12} L1370,2420 L-20,2420Z" fill="url(#{i})" {OUT}/>', .006, .035, .32, seed)
    if pebbles:
        for _ in range(22):
            px, py = r.randint(0, 1350), r.randint(y + 40, 2380)
            s += f'<ellipse cx="{px}" cy="{py}" rx="{r.randint(10, 22)}" ry="{r.randint(5, 9)}" fill="none" stroke="#0d0f15" stroke-width="3" opacity=".55"/>'
    return s


def road(y, col="#6a5a47", x=675, far=50, near=440):
    i = uid()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{tint(col, .28)}"/><stop offset="1" stop-color="{tint(col, -.35)}"/></linearGradient></defs>'
            + texture(f'<path d="M{x - far},{y} L{x + far},{y} L{x + near},2420 L{x - near},2420Z" fill="url(#{i})" {OUT}/>', .008, .05, .3, 9) +
            f'<path d="M{x - far * .3},{y + 40} L{x - near * .35},2420 M{x + far * .3},{y + 40} L{x + near * .35},2420" stroke="#0d0f15" stroke-width="3" opacity=".3" fill="none"/>')


def trunk(x, w=190, col="#2a2320", lean=30):
    """Big framing tree at the edge of the picture."""
    return (f'<path d="M{x},2420 L{x + lean},-20 L{x + lean + w * .8},-20 L{x + w},2420Z" fill="{col}" {OUT}/>'
            f'<path d="M{x + w * .35},2300 Q{x + w * .45},1500 {x + lean + w * .3},600 M{x + w * .7},2000 Q{x + w * .72},1400 {x + lean + w * .6},900 '
            f'M{x + w * .5},700 q-10,-200 10,-420" fill="none" stroke="#0d0f15" stroke-width="4" opacity=".7"/>'
            f'<path d="M{x + w * .55},1250 q20,-18 44,-4 q-22,22 -44,4z" fill="#0d0f15"/>')


def bush(x, y, s=1, col="#2b4534"):
    b = f'<g transform="translate({x},{y}) scale({s})" {OUT} fill="{col}">'
    for cx, cy, r in ((-110, -40, 70), (-40, -90, 85), (50, -80, 90), (125, -35, 72), (0, -30, 80)):
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'
    return b + f'<rect x="-190" y="-20" width="390" height="140" stroke="none"/></g>'


def grass(y=2330, col="#24382b", seed=8, n=26):
    r = random.Random(seed); s = f'<g fill="{col}" {OUT}>'
    for _ in range(n):
        x = r.randint(-20, 1350); h = r.randint(60, 150)
        s += f'<path d="M{x},{y + 90} L{x + 14},{y - h} L{x + 34},{y + 90} L{x + 56},{y - h * .7:.0f} L{x + 74},{y + 90}Z"/>'
    return s + '</g>'


def person(x, y, s=1.0, coat="#7c2f2b", pants="#22252d", skin="#e2c29a", hair="#17181d",
           flip=False, back=False, hat=False, scared=False, arm="down"):
    """arm: down | hold (forearm out, e.g. lantern) | reach (hand up and forward)."""
    seed = (abs(int(x)) * 7 + abs(int(y))) % 97
    mode = {"hold": "hold", "reach": "reach"}.get(arm, "stand")
    return human(x, y - 25 * s, s * .9, seed * .37 + .5, mode, coat=coat, pants=pants, skin=skin, hair=hair, flip=flip, back=back, hat=hat,
                 expr="scared" if scared else "calm", look=(.2, 0))


def lantern(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M0,-52 v18" fill="none"/>'
            f'<rect x="-18" y="-34" width="36" height="52" rx="6" fill="#f7d76e"/><path d="M-22,-34 h44 M-22,18 h44" fill="none"/></g>')


def hound(x, y, s=1.0, flip=False, outline="#3b4356"):
    """Huge black dog, side view, facing left (flip=True faces right). Eye is at (-300,-368)*s."""
    f = -1 if flip else 1
    i = uid()
    shapes = ('<ellipse cx="60" cy="-250" rx="235" ry="112"/><ellipse cx="-120" cy="-275" rx="135" ry="135"/>'
              '<ellipse cx="-250" cy="-362" rx="92" ry="82"/><path d="M-310,-395 L-436,-352 L-430,-312 L-300,-300Z"/>'
              '<path d="M-300,-306 L-412,-288 L-330,-266Z"/><path d="M-242,-430 L-214,-528 L-188,-424Z"/><path d="M-290,-424 L-278,-506 L-244,-430Z"/>'
              '<path d="M-172,-200 L-192,0 L-138,0 L-110,-200Z"/><path d="M-92,-200 L-102,0 L-48,0 L-30,-200Z"/>'
              '<path d="M170,-222 L212,-110 L190,0 L244,0 L264,-120 L252,-242Z"/><path d="M108,-200 L128,0 L182,0 L172,-200Z"/>'
              '<path d="M280,-292 Q402,-332 424,-436 Q382,-340 270,-250Z"/>'
              '<path d="M-60,-372 l30,-56 l26,50 l34,-48 l22,52 l36,-40 l18,50Z"/>')
    return (f'<g transform="translate({x},{y}) scale({f * s},{s})"><defs><g id="{i}">{shapes}</g></defs>'
            f'<use href="#{i}" stroke="{outline}" stroke-width="16" fill="{outline}"/><use href="#{i}" fill="#07080c"/>'
            '<path d="M-420,-312 l12,22 l12,-22 l12,20 l12,-22 l12,20 l12,-22 l12,20 l12,-20Z" fill="#f1efe6" stroke="#0d0f15" stroke-width="2"/>'
            '<ellipse cx="-300" cy="-368" rx="17" ry="12" fill="#ff2a1a"/><circle cx="-303" cy="-369" r="5" fill="#ffd9a0"/></g>')


def church(x, y, s=1.0, lit="#f3c555", stone="#59606e", dark="#343946"):
    c = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    c += f'<rect x="-270" y="-330" width="400" height="330" fill="{stone}"/><path d="M-292,-330 L-70,-505 L150,-330Z" fill="{dark}"/>'
    c += f'<rect x="120" y="-640" width="172" height="640" fill="#626978"/><path d="M106,-640 L206,-840 L306,-640Z" fill="{dark}"/>'
    c += '<path d="M206,-840 v-70 M184,-884 h44" fill="none" stroke-width="8"/>'
    c += '<path d="M-125,0 L-125,-150 A55,55 0 0 1 -15,-150 L-15,0Z" fill="#3b2a1f"/><path d="M-70,-200 V0" fill="none" stroke-width="4"/>'
    for wx, wy in ((-232, -110), (40, -110), (180, -400)):
        c += f'<path d="M{wx},{wy} v-92 a26,26 0 0 1 52,0 v92Z" fill="{lit}"/>'
    c += '<g fill="none" stroke-width="3" opacity=".6"><path d="M-240,-280 h50 M-150,-250 h60 M0,-270 h44 M150,-560 h50 M220,-260 h50 M160,-120 h46 M-200,-30 h40 M40,-40 h50"/></g>'
    return c + '</g>'


def gravestone(x, y, s=1.0, col="#69707f"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-44,0 v-96 a44,44 0 0 1 88,0 v96Z" fill="{col}"/>'
            '<path d="M0,-108 v52 M-18,-90 h36" fill="none" stroke-width="5"/></g>')


def bolt(x, y, s=1.0):
    pts = "0,0 -70,330 -10,320 -110,700 -30,690 -150,1080 60,600 -10,610 90,290 20,300 80,0"
    return (f'<g transform="translate({x},{y}) scale({s})"><polygon points="{pts}" fill="#fff8c9" stroke="#ffffff" stroke-width="10"/></g>'
            + glow(x - 30 * s, y + 500 * s, 520 * s, "#dfe6ff", .55))


def signpost(x, y, text, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-12" y="-330" width="24" height="330" fill="#4b3a2b"/>'
            f'<path d="M-170,-320 h300 l50,42 l-50,42 h-300Z" fill="#8a6f4e"/>'
            f'<text x="-158" y="-264" font-size="38" font-weight="bold" fill="#17120d" stroke="none">{text}</text></g>')


def fence(y, col="#3a2f26", step=170):
    s = f'<g {OUT} fill="{col}"><rect x="-20" y="{y - 120}" width="1400" height="20"/><rect x="-20" y="{y - 60}" width="1400" height="20"/>'
    for x in range(40, 1400, step):
        s += f'<path d="M{x - 16},{y} v-170 l16,-22 l16,22 v170Z"/>'
    return s + '</g>'


def hotel(x, y, s=1.0, lit="#f3c555", wall="#5a4a42", roof="#2d2623", rows=6, cols=5, seed=3):
    """Tall Victorian hotel, front view, centred on x, feet at y. Some windows lit, some dark."""
    r = random.Random(seed)
    w, h = 150 * cols + 60, 170 * rows + 80
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    g += f'<rect x="{-w // 2}" y="{-h}" width="{w}" height="{h}" fill="{wall}"/>'
    g += f'<path d="M{-w // 2 - 24},{-h} L{-w // 2 + 40},{-h - 90} H{w // 2 - 40} L{w // 2 + 24},{-h}Z" fill="{roof}"/>'
    g += f'<rect x="{-w // 2 - 24}" y="{-h - 16}" width="{w + 48}" height="26" fill="{roof}"/>'
    for ry in range(rows):
        for cx in range(cols):
            wx = -w // 2 + 50 + cx * 150
            wy = -h + 50 + ry * 170
            on = r.random() < .42
            g += f'<rect x="{wx}" y="{wy}" width="64" height="104" rx="10" fill="{lit if on else "#14161f"}"/>'
            g += f'<path d="M{wx + 32},{wy} v104 M{wx},{wy + 48} h64" fill="none" stroke-width="3"/>'
    g += '<path d="M-60,0 V-120 A60,60 0 0 1 60,-120 V0Z" fill="#2a1d15"/>'
    return g + '</g>'


def tallhat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><ellipse cx="0" cy="0" rx="68" ry="15" fill="#17181d"/>'
            '<path d="M-38,-2 Q-36,-70 0,-72 Q36,-70 38,-2Z" fill="#17181d"/></g>')


# ---------------------------------------------------------------- animated clown (rigged, for "actor" scenes)
import math as _m


def clown(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), mouth=None, head_rot=None,
          bust=False, balloon=True, candy=True):
    """Rigged clown, feet at (x, y), ~700 units tall, drawn for time t (seconds).
    mode: walk | wave | stand | face (head only, centred at x,y).  bust=True hides everything below the chest.
    Nested transforms = a real skeleton: hips -> knees -> shoes, shoulders -> elbows -> hands, neck -> head."""
    sn = _m.sin
    blink = 0.12 if (t % 3.3) < 0.13 else 1.0
    if mode == "walk":
        ph = t * 5.2
        la, ra = sn(ph) * 27, -sn(ph) * 27
        lk, rk = max(0, sn(ph + 1.3)) * 38, max(0, sn(ph + 1.3 + _m.pi)) * 38
        bob = -abs(sn(ph)) * 16; lean = 5 + sn(ph * 2) * 1.2
        arm_l, el_l = -sn(ph) * 24 + 8, -14
        arm_r, el_r = sn(ph) * 24 - 8, -14 - 8 * sn(ph)
        hr = sn(ph) * 3 + (0 if head_rot is None else head_rot)
        mo = 0.18 + 0.06 * sn(t * 2) if mouth is None else mouth
    elif mode == "wave":
        bob = sn(t * 2.2) * 5; lean = sn(t * 1.7) * 2.5
        la = ra = lk = rk = 0
        arm_l, el_l = 8 + sn(t * 1.5) * 3, -20
        arm_r, el_r = -152 + sn(t * 9) * 4, 28 + sn(t * 9) * 30          # raised arm, waving forearm
        hr = sn(t * 1.3) * 6 + (0 if head_rot is None else head_rot)
        mo = 0.3 + 0.2 * (sn(t * 3) > 0.4) if mouth is None else mouth
    else:                                                                # stand / face
        bob = sn(t * 1.6) * 4; lean = sn(t * 1.1) * 1.5
        la = ra = lk = rk = 0; arm_l, el_l, arm_r, el_r = 4, -10, -4, -10
        hr = sn(t * 0.8) * 5 + (0 if head_rot is None else head_rot)
        mo = 0.25 if mouth is None else mouth
    lx, ly = look
    SUIT, DOTS, SKIN, RED = "#d8a935", "#2f5aa8", "#efe8dc", "#cf2430"

    def sleeve(a, e, hold=None):
        g = f'<g transform="rotate({a})"><path d="M-27,-16 Q-34,50 -22,112 L22,112 Q34,50 27,-16Z" fill="{SUIT}"/>'
        g += f'<circle cx="-4" cy="40" r="9" fill="{DOTS}" stroke="none"/><circle cx="8" cy="82" r="8" fill="{DOTS}" stroke="none"/>'
        g += f'<g transform="translate(0,104) rotate({e})"><path d="M-23,-6 Q-26,40 -18,92 L18,92 Q26,40 23,-6Z" fill="{SUIT}"/>'
        g += f'<path d="M-24,80 h48 l-4,20 h-40Z" fill="#fff" />'
        g += '<g transform="translate(0,104)"><circle r="24" fill="#f6f6f6"/><circle cx="-20" cy="6" r="10" fill="#f6f6f6"/><circle cx="19" cy="8" r="10" fill="#f6f6f6"/>'
        up = -(a + e + lean)
        if hold == "balloon":
            sw = sn(t * 2.4) * 9
            g += (f'<g transform="rotate({up + sw * .6:.1f})"><path d="M0,0 Q{20 + sw:.1f},-300 {10 + sw * 2:.1f},-560" stroke="#e8e2d0" stroke-width="4" fill="none"/>'
                  f'<g transform="translate({10 + sw * 2:.1f},-630)"><ellipse rx="64" ry="78" fill="{RED}"/><path d="M-14,78 l14,22 l14,-22Z" fill="{RED}"/>'
                  f'<ellipse cx="-22" cy="-30" rx="14" ry="22" fill="#fff" opacity=".35" stroke="none"/></g></g>')
        if hold == "lolly":
            g += (f'<g transform="rotate({up:.1f})"><path d="M0,0 V-170" stroke="#e8e2d0" stroke-width="9"/><g transform="translate(0,-196)">'
                  f'<circle r="46" fill="#fff"/><path d="M0,0 m0,-38 a38,38 0 1 1 -2,0 M0,-22 a22,22 0 1 0 2,0 M0,-8 a8,8 0 1 1 -1,0" fill="none" stroke="#e23a56" stroke-width="9"/></g></g>')
        g += '</g></g></g>'
        return g

    def leg(a, k):
        return (f'<g transform="rotate({a})"><path d="M-44,-8 Q-52,60 -36,132 L36,132 Q52,60 44,-8Z" fill="{SUIT}"/>'
                f'<path d="M-44,40 h88 M-40,86 h80" stroke="{DOTS}" stroke-width="10" fill="none"/>'
                f'<g transform="translate(0,128) rotate({k})"><path d="M-34,0 L34,0 L29,100 L-29,100Z" fill="#7a2c80"/>'
                f'<g transform="translate(0,96)"><path d="M-40,-6 Q-30,40 0,38 Q86,40 96,16 Q96,-8 52,-10 L36,-14Z" fill="{RED}"/>'
                f'<circle cx="86" cy="12" r="20" fill="#e8c43a" stroke="none"/><path d="M-40,-6 h76" stroke="#0d0f15" stroke-width="6"/></g></g></g>')

    def head(rot):
        eyes = ""
        for ex in (-30, 30):
            eyes += (f'<g transform="translate({ex},-98)"><path d="M-22,-34 L0,-48 L22,-34 L0,-22Z" fill="#2c64c8" stroke-width="4"/>'
                     f'<ellipse rx="18" ry="{22 * blink:.1f}" fill="#fff" stroke-width="4"/>'
                     f'<circle cx="{lx * 9:.1f}" cy="{ly * 8:.1f}" r="{6.5 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/></g>')
        brow = f'<path d="M-52,-132 L-12,-118 M52,-132 L12,-118" stroke="#8a1a22" stroke-width="9" fill="none"/>'
        open_ = 16 + 44 * mo
        mouth_ = (f'<path d="M-62,-62 Q0,-30 62,-62 Q0,{-30 + open_ - 6:.1f} -62,-62Z" fill="#1a0509" stroke-width="5"/>')
        teeth = ""
        for i in range(8):
            u = (i + .5) / 8; px = -62 + 124 * u; py = -62 + 2 * 32 * u * (1 - u) * 1.0
            teeth += f'<path d="M{px - 8:.1f},{py:.1f} l8,{10 + 10 * mo:.1f} l8,-{10 + 10 * mo:.1f}Z" fill="#f4efe2" stroke-width="2"/>'
        smile = (f'<path d="M-84,-108 Q-96,-40 -62,-62 Q0,-30 62,-62 Q96,-40 84,-108" fill="none" stroke="{RED}" stroke-width="22"/>')
        return (f'<g transform="rotate({rot})">'
                + f'<g fill="#c9481f"><circle cx="-76" cy="-120" r="34"/><circle cx="-90" cy="-84" r="30"/><circle cx="76" cy="-120" r="34"/><circle cx="90" cy="-84" r="30"/><circle cx="-48" cy="-170" r="30"/><circle cx="48" cy="-170" r="30"/></g>'
                + f'<path d="M-36,-176 L10,-262 L50,-174Z" fill="{DOTS}"/><circle cx="10" cy="-266" r="16" fill="{RED}"/>'
                + f'<ellipse cx="0" cy="-92" rx="76" ry="84" fill="{SKIN}"/>'
                + eyes + brow + smile + mouth_ + teeth
                + f'<circle cx="0" cy="-74" r="24" fill="{RED}"/><circle cx="-7" cy="-82" r="7" fill="#ff8a8a" stroke="none"/></g>')

    f = -1 if flip else 1
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return out + f'<g transform="translate(0,0)">{head(hr)}</g></g>'
    out += f'<g transform="translate(0,{bob:.1f})">'
    if not bust:
        out += f'<g transform="translate(-40,-250)">{leg(la, lk)}</g><g transform="translate(40,-250)">{leg(ra, rk)}</g>'
    out += f'<g transform="translate(0,-250) rotate({lean})">'
    out += f'<g transform="translate(-76,-228)">{sleeve(arm_l, el_l, "lolly" if candy and mode == "walk" else None)}</g>' if mode != "wave" else f'<g transform="translate(-76,-228)">{sleeve(arm_l, el_l, "lolly" if candy else None)}</g>'
    out += (f'<path d="M-80,0 Q-112,-120 -70,-250 L70,-250 Q112,-120 80,0Z" fill="{SUIT}"/>'
            f'<circle cx="-40" cy="-60" r="14" fill="{DOTS}" stroke="none"/><circle cx="44" cy="-130" r="14" fill="{DOTS}" stroke="none"/><circle cx="-30" cy="-190" r="12" fill="{DOTS}" stroke="none"/>'
            f'<g fill="{RED}"><circle cx="0" cy="-60" r="15"/><circle cx="0" cy="-120" r="15"/><circle cx="0" cy="-180" r="15"/></g>')
    out += f'<path d="M-62,-250 l12,24 l16,-24 l16,24 l16,-24 l16,24 l16,-24 l16,24 l12,-24 l-6,-20 h-98Z" fill="#fafafa"/>'
    out += f'<g transform="translate(0,-262)">{head(hr)}</g>'
    out += f'<g transform="translate(76,-228)">{sleeve(arm_r, el_r, "balloon" if balloon and mode == "walk" else None)}</g>'
    out += '</g></g></g>'
    return out


def human(x, y, s=1.0, t=0.0, mode="stand", coat="#7c2f2b", pants="#22252d", skin="#e2c29a", hair="#17181d",
          hat=False, flip=False, expr="calm", look=(0.0, 0.0), back=False, hold=None, num=None, socks=None, longhair=False, horns=False, beard=None, skirt=None, mask=None, nursecap=False, hold_l=None, helmet=False, spikes=False, cape=None, mustache=None, goatee=None, feather=None, shirt=None, crown=False, cowboy=None, flycap=None):
    """Rigged, animated person (feet at (x, y), ~430 units tall), drawn for time t. Use inside an "actor" scene
    (SCENES[name]["actor"] = dict(box=(x0, y0, x1, y1), fn=lambda ts, t: human(...))) so the main character really moves.
    mode: stand (breathing, looking around) | walk | wave (one arm waving) | dance (wild jerky dancing) | run | cheer (jumping, arms up) | wash (scrubbing at a sink) | scared (trembling, hands up) | reach (arm out) | point | chop (swings a held hatchet down) | carry (walks hugging something; use hold="painting") | back (stand, seen from behind).
    hold extras: hatchet, painting (framed portrait, stays upright), whistle.
    expr: calm | scared | shocked | grin.   hold: None | lantern (hand holds a lantern that swings).   back=True hides the face."""
    sn = _m.sin
    ph = t * (5.0 if mode == "walk" else 9.0 if mode == "run" else 0)
    bob = lean = 0.0; la = ra = lk = rk = 0.0
    al, el, ar, er = 4 + sn(t * 1.4) * 2, -8, -4 - sn(t * 1.4) * 2, -8
    hr = sn(t * 0.9) * 4 + look[0] * 6
    if mode == "sing":
        bob = sn(t * 2.4) * 4; lean = sn(t * 1.3) * 3
        al, el = 62 + sn(t * 1.7) * 16, 40 + sn(t * 2.3) * 14
        ar, er = -96 - sn(t * 1.5 + 1) * 26, -24 - sn(t * 2.1) * 16
        hr = sn(t * 1.2) * 7 - 4; expr = "sing"
    elif mode in ("walk", "run"):
        amp = 26 if mode == "walk" else 42
        la, ra = sn(ph) * amp, -sn(ph) * amp
        lk, rk = max(0, sn(ph + 1.3)) * (34 if mode == "walk" else 60), max(0, sn(ph + 1.3 + _m.pi)) * (34 if mode == "walk" else 60)
        bob = -abs(sn(ph)) * (10 if mode == "walk" else 18); lean = 4 if mode == "walk" else 12
        al, ar = -sn(ph) * amp * .9 + 6, sn(ph) * amp * .9 - 6; el = er = -18 if mode == "walk" else -70
    elif mode == "scared":
        tr = sn(t * 38) * 2.2
        bob = tr * .6; lean = -4 + tr; al, el, ar, er = 150 + sn(t * 30) * 3, 30, -150 - sn(t * 31) * 3, -30
        hr = tr * 2; expr = "scared" if expr == "calm" else expr
    elif mode == "cheer":
        bob = -abs(sn(t * 6)) * 38; al, ar = 148 + sn(t * 7) * 9, -148 - sn(t * 7) * 9; el, er = 8, -8
        la, ra = sn(t * 6) * 9, -sn(t * 6) * 9; expr = "grin"
    elif mode == "wash":
        bob = sn(t * 1.8) * 2; al, ar = -10 + sn(t * 8) * 5, 10 - sn(t * 8 + 1) * 5; el, er = -38 + sn(t * 8) * 8, 38 - sn(t * 8 + 1) * 8
    elif mode == "bow":
        lean = 40 * max(0.0, min(1.0, (t % 6) / 1.0)) if False else 42; al, el, ar, er = 20, -6, -20, -6; hr = 8; bob = 0
    elif mode == "dance":
        ph = t * 7.0
        bob = -abs(sn(ph)) * 22; lean = sn(ph * .5) * 9
        la, ra = sn(ph) * 30, -sn(ph) * 30
        lk, rk = max(0, sn(ph + 1.5)) * 50, max(0, sn(ph + 1.5 + _m.pi)) * 50
        al, el = 100 + sn(ph) * 45, 30 + sn(ph * 2) * 25
        ar, er = -100 - sn(ph + 1.2) * 45, -30 - sn(ph * 2 + 1) * 25
        hr = sn(ph * .5) * 14
    elif mode == "chop":                                                      # raise slowly, strike fast (hatchet / axe)
        u = (t * 1.1) % 1.0
        k = u / 0.7 if u < 0.7 else 1 - (u - 0.7) / 0.3
        k = k * k * (3 - 2 * k)
        ar, er = -40 - 130 * k, -10 - 30 * k; lean = 8 - 10 * k; bob = sn(t * 1.6) * 2
        al, el = -30 + 20 * k, -20
    elif mode == "carry":                                                     # walking with something heavy held with both arms
        ph = t * 4.4; la, ra = sn(ph) * 22, -sn(ph) * 22
        lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 1.3 + _m.pi)) * 30
        bob = -abs(sn(ph)) * 8; lean = 6; al, el, ar, er = -30, -40, -40, -50
    elif mode == "reach":
        ar, er = -92 + sn(t * 3) * 3, -6; bob = sn(t * 1.6) * 2
    elif mode == "hold":
        ar, er = -28, -62; bob = sn(t * 1.6) * 2
    elif mode == "point":
        ar, er = -88, 0; lean = 2; bob = sn(t * 1.6) * 2
    elif mode == "wave":
        ar, er = -150 + sn(t * 4) * 8, -25 + sn(t * 9) * 22; bob = sn(t * 1.6) * 2
    else:
        bob = sn(t * 1.8) * 3
    if hold == "lantern" and mode in ("stand", "walk", "back"):
        ar, er = -75, -35
    lx, ly = look
    blink = 0.12 if (t % 3.7) < 0.12 else 1.0
    f = -1 if flip else 1
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><ellipse cx="6" cy="28" rx="100" ry="16" fill="#000" opacity=".34" stroke="none"/><g transform="translate(0,{bob:.1f})">'
    cd, cl, pd, sd, hl = tint(coat, -.32), tint(coat, .16), tint(pants, -.35), tint(skin, -.24), tint(hair, .22)
    ND = 'stroke="none"'; FL = f'fill="none" stroke="{tint(coat, -.6)}" stroke-width="3.5"'

    def arm(a, e, item):
        fist = bool(item)
        th = 1 if a >= 0 else -1                                              # thumb on the inner side
        hand = (f'<path d="M-11,78 Q-19,92 -15,106 Q-10,118 2,117 Q15,115 15,101 Q16,88 11,78Z" fill="{skin}" stroke-width="4.5"/>'
                f'<path d="M-6,104 v11 M2,104 v12 M9,102 v10" fill="none" stroke="{tint(skin, -.55)}" stroke-width="2.5"/>' if fist else
                f'<path d="M-10,78 Q-16,92 -13,106 L-12,120 Q-8,127 -4,120 L-3,124 Q1,131 5,123 L6,120 Q11,125 13,117 L14,100 Q14,88 10,78Z" fill="{skin}" stroke-width="4.5"/>'
                f'<path d="M-4,106 v13 M5,106 v13" fill="none" stroke="{tint(skin, -.55)}" stroke-width="2.5"/>'
                f'<path d="M{-10 * th},86 Q{-25 * th},92 {-22 * th},106 Q{-17 * th},110 {-12 * th},100Z" fill="{skin}" stroke-width="4"/>')
        g = (f'<g transform="rotate({a:.1f})"><g transform="translate(0,98) rotate({e:.1f})">{hand}'
             f'<path d="M-19,-6 Q-21,40 -15,80 Q0,86 15,80 Q21,40 19,-6 Q0,-20 -19,-6Z" fill="{coat}"/><path d="M4,-8 Q8,40 3,81 Q10,82 14,79 Q20,40 18,-4Z" fill="{cd}" {ND} opacity=".7"/>'
             f'<path d="M-15,69 Q0,75 16,69" {FL}/></g>'
             f'<path d="M-23,4 Q-22,-20 0,-20 Q22,-20 24,4 Q26,56 19,98 Q12,114 0,114 Q-12,114 -19,98 Q-27,56 -23,4Z" fill="{coat}"/>'
             f'<path d="M7,-15 Q12,50 4,111 Q14,109 17,97 Q24,50 21,2 Q18,-12 7,-15Z" fill="{cd}" {ND} opacity=".7"/>'
             f'<path d="M-17,86 q9,7 17,3 M-18,97 q7,4 12,3" {FL}/><g transform="translate(0,98) rotate({e:.1f})">')
        if spikes:
            for yy in (14, 52):
                g += f'<path d="M-16,{yy - 10} L-46,{yy} L-16,{yy + 10}Z M16,{yy - 10} L46,{yy} L16,{yy + 10}Z" fill="#e4ebf5" stroke-width="4"/>'
        if item == "sword":
            g += ('<g transform="translate(0,92)"><path d="M-9,12 L-7,150 L0,176 L7,150 L9,12Z" fill="#dfe6f0" stroke-width="5"/>'
                  '<rect x="-34" y="2" width="68" height="13" fill="#c9a24a"/></g>')
        if item == "rod":
            g += f'<g transform="translate(0,94) rotate({-(a + e + lean):.1f})"><path d="M-14,10 Q70,-70 170,-110" fill="none" stroke="#a8743c" stroke-width="12"/></g>'
        if item == "hook":
            g += ('<g transform="translate(0,96)"><path d="M0,0 V34 Q0,96 -46,78 L-38,62 Q-20,72 -14,36 V0Z" fill="#b8c0cc" stroke-width="5"/></g>')
        if item == "jewels":
            g += (f'<g transform="translate(0,96) rotate({-(a + e + lean):.1f})"><path d="M0,-44 L12,-14 L44,0 L12,14 L0,44 L-12,14 L-44,0 L-12,-14Z" fill="#e8eef8" stroke-width="4"/>'
                  '<circle r="19" fill="#2c6ac4"/><circle r="8" fill="#c8303a"/></g>')
        if item == "pot":
            g += (f'<g transform="translate(0,96) rotate({-(a + e + lean):.1f})"><path d="M-48,-6 H48 L38,58 Q0,74 -38,58Z" fill="#8a8f9c"/>'
                  '<ellipse cx="0" cy="-6" rx="48" ry="12" fill="#b8bec9"/><path d="M48,8 h40" fill="none" stroke-width="12"/></g>')
        if item == "stick":
            g += ('<g transform="translate(0,92)"><rect x="-7" y="-10" width="14" height="96" rx="6" fill="#a8743c"/><circle cx="0" cy="92" r="17" fill="#c9965a"/></g>')
        if item == "keys":
            g += (f'<g transform="translate(0,96) rotate({-(a + e + lean) + sn(t * 5) * 14:.1f})"><circle cy="16" r="17" fill="none" stroke="#e8c04a" stroke-width="7"/>'
                  '<path d="M-8,30 L-24,92 l16,5 M-18,70 l14,4 M8,30 L22,92 l-16,5 M18,70 l-14,4" fill="none" stroke="#e8c04a" stroke-width="8"/></g>')
        if item == "musket":
            g += ('<g transform="translate(0,92)"><rect x="-9" y="-70" width="18" height="120" rx="6" fill="#5a3a22"/>'
                  '<rect x="-5" y="40" width="10" height="170" fill="#2b2f3a"/></g>')
        if item == "parcel":
            g += (f'<g transform="translate(0,96) rotate({-(a + e + lean):.1f})"><rect x="-50" y="-8" width="100" height="70" rx="5" fill="#b08a5a"/>'
                  '<path d="M0,-8 V62 M-50,27 H50" fill="none" stroke="#e8dcc0" stroke-width="6"/><rect x="10" y="2" width="26" height="18" fill="#c8303a" stroke-width="3"/></g>')
        if item == "paper":
            g += (f'<g transform="translate(0,96) rotate({-(a + e + lean):.1f})"><rect x="-16" y="-92" width="120" height="150" fill="#ece4cc" stroke-width="5"/>'
                  '<path d="M-4,-72 H92 M-4,-52 H92" fill="none" stroke="#0d0f15" stroke-width="8"/><path d="M-4,-30 H40 M-4,-14 H40 M-4,2 H40 M-4,18 H40 M54,-30 H92 M54,-14 H92 M54,2 H92 M54,18 H92" fill="none" stroke="#6a6458" stroke-width="4"/></g>')
        if item == "case":
            g += (f'<g transform="translate(0,94) rotate({-(a + e + lean):.1f})"><path d="M-18,22 v-22 h36 v22" fill="none"/>'
                  f'<rect x="-52" y="22" width="104" height="72" rx="8" fill="#3a2a1e"/></g>')
        if item == "hatchet":
            g += ('<g transform="translate(0,92)"><rect x="-8" y="-14" width="16" height="140" rx="6" fill="#a8743c"/>'
                  '<path d="M-6,96 L-60,82 Q-74,112 -60,142 L-6,128Z" fill="#c8ced8" stroke-width="5"/></g>')
        if item == "painting":
            g += (f'<g transform="translate(0,96) rotate({-(a + e + lean):.1f})"><rect x="-74" y="-130" width="148" height="200" fill="#b8902e" stroke-width="5"/>'
                  '<rect x="-56" y="-112" width="112" height="164" fill="#5a6a4a" stroke-width="3"/><path d="M-56,-40 Q-20,-60 0,-44 Q30,-70 56,-50 V52 H-56Z" fill="#7a7a52" stroke="none"/>'
                  '<path d="M-34,52 Q-36,-10 0,-12 Q36,-10 34,52Z" fill="#3a2a1e" stroke-width="3"/><ellipse cx="0" cy="-54" rx="22" ry="28" fill="#d8b47a" stroke-width="3"/>'
                  '<path d="M-24,-56 Q-26,-90 0,-88 Q26,-90 24,-56 L28,-10 L16,-30 Q0,-80 -16,-30 L-28,-10Z" fill="#2a1c14" stroke-width="3"/>'
                  '<path d="M-7,-44 q7,4 14,0" fill="none" stroke-width="2"/><path d="M-20,30 q20,-10 40,0" fill="none" stroke="#d8b47a" stroke-width="8"/></g>')
        if item == "torch":
            fl = sn(t * 11 + a) * 8
            g += (f'<g transform="translate(0,96) rotate({-(a + e + lean):.1f})"><rect x="-7" y="-90" width="14" height="150" rx="5" fill="#6a4a2c"/>'
                  f'<path d="M0,-86 Q-34,{-130 + fl * .4:.0f} 0,{-190 - fl:.0f} Q34,{-130 + fl * .4:.0f} 0,-86Z" fill="#e8892a" stroke-width="4"/>'
                  f'<path d="M0,-90 Q-16,-120 0,{-158 - fl * .7:.0f} Q16,-120 0,-90Z" fill="#f6d36a" stroke="none"/></g>')
        if item == "spear":
            g += ('<g transform="translate(0,92)"><rect x="-6" y="-120" width="12" height="400" rx="5" fill="#a8743c"/>'
                  '<path d="M-14,-120 L0,-190 L14,-120Z" fill="#c8ced8" stroke-width="4"/></g>')
        if item == "whistle":
            g += f'<g transform="translate(0,96) rotate({-(a + e + lean):.1f})"><rect x="-8" y="-12" width="44" height="18" rx="6" fill="#c8ced8" stroke-width="4"/></g>'
        if item == "lantern":
            sw = sn(t * 2.1) * 6
            g += (f'<g transform="translate(0,92) rotate({-(a + e + lean) * .9 + sw:.1f})"><path d="M0,0 V30" stroke="#0d0f15" stroke-width="5"/>'
                  f'<rect x="-18" y="30" width="36" height="52" rx="6" fill="#f3c555"/><rect x="-22" y="26" width="44" height="10" fill="#3a3d49"/>'
                  f'<rect x="-22" y="78" width="44" height="10" fill="#3a3d49"/></g>')
        return g + '</g></g>'

    def leg(a, k):
        c2 = socks or pants
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,94) rotate({k:.1f})">'
                f'<path d="M-19,66 Q-26,92 -20,100 Q10,104 48,100 Q50,84 20,74Z" fill="#2a2421"/><path d="M-22,99 H50 V107 H-22Z" fill="#0d0f15" stroke-width="3"/><path d="M-10,82 q12,6 24,0" fill="none" stroke="#5a4e46" stroke-width="3"/>'
                f'<path d="M-24,-4 Q-25,40 -21,80 Q0,88 22,80 Q24,40 24,-4 Q0,-18 -24,-4Z" fill="{c2}"/><path d="M5,-6 Q9,40 4,83 Q14,83 20,79 Q23,40 22,-2Z" fill="{tint(c2, -.35)}" {ND} opacity=".7"/></g>'
                f'<path d="M-29,-8 H29 Q30,50 24,92 Q14,108 0,108 Q-14,108 -24,92 Q-30,50 -29,-8Z" fill="{pants}"/><path d="M8,-6 Q12,50 5,105 Q16,104 22,91 Q27,50 26,-6Z" fill="{pd}" {ND} opacity=".7"/>'
                f'<path d="M-20,84 q10,8 20,5" fill="none" stroke="{pd}" stroke-width="4"/></g>')

    o += f'<g transform="translate(-24,-170)">{leg(la, lk)}</g><g transform="translate(24,-170)">{leg(ra, rk)}</g>'
    if skirt:
        sw = sn(ph) * 10
        o += f'<path d="M-52,-185 L52,-185 L{88 + sw:.0f},-30 Q0,-10 {-88 + sw:.0f},-30Z" fill="{skirt}"/>'
    o += f'<g transform="translate(0,-170) rotate({lean:.1f})">'
    if cape:
        fl = sn(t * 2.0) * 16 + (sn(ph) * 20 if mode in ("walk", "run") else 0)
        o += (f'<path d="M-52,-158 Q{-150 + fl:.0f},-40 {-132 + fl:.0f},122 Q{-60 + fl * .5:.0f},96 0,128 Q{60 + fl * .5:.0f},96 '
              f'{132 + fl:.0f},122 Q{150 + fl:.0f},-40 52,-158Z" fill="{cape}"/>')
    o += f'<g transform="translate(-52,-150)">{arm(al, el, hold_l)}</g>'
    TR = "M-60,4 Q-56,-50 -62,-96 Q-68,-148 -44,-162 Q0,-186 44,-162 Q68,-148 62,-96 Q56,-50 60,4 Q0,20 -60,4Z"
    o += f'<path d="{TR}" fill="{coat}"/><path d="M20,-172 Q34,-90 22,10 Q44,9 57,3 Q54,-50 60,-96 Q64,-146 43,-159Z" fill="{cd}" {ND} opacity=".65"/>'
    o += f'<path d="M-52,-140 Q-58,-110 -52,-70" fill="none" stroke="{cl}" stroke-width="6" opacity=".8"/><path d="M-52,-42 q18,12 30,8 M50,-52 q-14,14 -26,12 M-46,-12 q12,4 20,0" {FL}/>'
    if back:
        o += f'<path d="M0,-168 V8 M-40,-128 Q0,-112 40,-128" {FL}/>'
    elif num:
        o += f'<text x="0" y="-70" font-size="64" font-weight="bold" fill="#fff" stroke="none" text-anchor="middle" font-family="DejaVu Sans">{num}</text>'
    elif not (shirt or spikes):
        o += (f'<path d="M0,-138 V10" {FL}/>' + "".join(f'<circle cx="9" cy="{yy}" r="4.5" fill="{tint(coat, -.6)}" {ND}/>' for yy in (-112, -78, -44, -10))
              + f'<path d="M-46,-34 h26 v26 q-13,6 -26,0Z M24,-34 h24 v26 q-13,6 -24,0Z" {FL}/>'
              f'<path d="M-15,-172 L0,-138 L15,-172Z" fill="{tint(skin, -.3)}" stroke-width="4"/>'
              f'<path d="M-24,-176 L-36,-150 L-14,-124 L0,-140 L-14,-174Z M24,-176 L36,-150 L14,-124 L0,-140 L14,-174Z" fill="{cl}" stroke-width="4.5"/>')
    if spikes:
        for yy in (-135, -95, -55, -18):
            o += f'<path d="M-62,{yy - 12} L-100,{yy} L-62,{yy + 12}Z M62,{yy - 12} L100,{yy} L62,{yy + 12}Z" fill="#e4ebf5" stroke-width="4"/>'
            o += f'<path d="M-36,{yy - 6} l10,-30 l10,30Z M16,{yy - 6} l10,-30 l10,30Z" fill="#e4ebf5" stroke-width="4"/>'
    if shirt:
        o += (f'<path d="M-24,-166 L0,-70 L24,-166 Q0,-176 -24,-166Z" fill="{shirt}" stroke-width="4"/>'
              '<path d="M-18,-166 L0,-154 L18,-166 L18,-146 L0,-154 L-18,-146Z" fill="#14161b" stroke-width="3"/>')
    o += f'<path d="M-13,-200 V-170 Q0,-160 13,-170 V-200Z" fill="{sd}"/>'
    # head
    o += f'<g transform="translate(0,-194) rotate({hr:.1f}) scale(1.24)">' + (f'<path d="M-48,-44 Q-56,20 -46,58 Q-32,66 -26,44 L-24,0 H24 L26,44 Q32,66 46,58 Q56,20 48,-44Z" fill="{hair}"/>' if longhair else "") + (
        f'<path d="M-40,-42 q-14,-4 -12,11 q3,14 14,10Z M40,-42 q14,-4 12,11 q-3,14 -14,10Z" fill="{skin}" stroke-width="4"/>'
        f'<path d="M-41,-46 Q-42,-81 0,-81 Q42,-81 41,-46 Q43,-18 25,-1 Q10,11 0,11 Q-10,11 -25,-1 Q-43,-18 -41,-46Z" fill="{skin}" stroke-width="5"/>'
        + ("" if back else f'<path d="M22,-78 Q34,-40 12,9 Q18,6 25,-2 Q41,-18 39,-46 Q40,-70 22,-78Z" fill="{sd}" {ND} opacity=".6"/>'
           f'<ellipse cx="-24" cy="-16" rx="9" ry="6" fill="#c8504a" opacity=".22" {ND}/><ellipse cx="25" cy="-16" rx="8" ry="6" fill="#c8504a" opacity=".22" {ND}/>'))
    if back:
        o += f'<path d="M-44,-38 A44,44 0 0 1 44,-38 L42,-8 Q0,10 -42,-8Z" fill="{hair}"/>'
    else:
        o += (f'<path d="M-45,-34 Q-52,-92 -4,-93 Q50,-94 45,-34 Q41,-50 34,-58 Q18,-54 4,-64 Q-4,-52 -22,-56 Q-38,-52 -45,-34Z" fill="{hair}" stroke-width="5"/>'
              f'<path d="M-32,-72 Q-20,-86 0,-85 M12,-84 Q28,-80 34,-68" fill="none" stroke="{hl}" stroke-width="4"/>')
        wide = expr in ("scared", "shocked")
        rx_, ry_ = {"calm": (11, 10), "scared": (12, 13), "shocked": (13, 15), "grin": (11, 8.5), "sad": (11, 9), "sing": (10, 9)}[expr]
        for sg in (-1, 1):
            ex = 16 * sg; px, py = ex + lx * 4.5, -32 + ly * 3.5
            if blink < .5:
                o += f'<path d="M{ex - rx_},-31 Q{ex},-26 {ex + rx_},-31" fill="none" stroke-width="4"/>'
                continue
            pr = 3.0 if wide else 4.2                                            # fear = tiny pupils
            o += (f'<ellipse cx="{ex}" cy="-32" rx="{rx_}" ry="{ry_}" fill="#f6f1e6" stroke-width="2.5"/>'
                  f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr + 1.8:.1f}" fill="#5a4030" {ND}/><circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="#0d0a0c" {ND}/>'
                  f'<circle cx="{px - 2:.1f}" cy="{py - 2.6:.1f}" r="1.8" fill="#fff" {ND}/>'
                  f'<path d="M{ex - rx_ - 1},{-32 - ry_ * .25:.1f} Q{ex},{-33 - ry_ * 1.25:.1f} {ex + rx_ + 1},{-32 - ry_ * .25:.1f}" fill="none" stroke-width="4.5"/>'
                  f'<path d="M{ex - rx_ + 2},{-26 + ry_ * .6:.1f} q{rx_ - 2},4 {2 * rx_ - 4},0" fill="none" stroke="{sd}" stroke-width="2"/>')
        br = {"calm": (-49, -52), "scared": (-52, -60), "shocked": (-56, -62), "grin": (-51, -48), "sad": (-46, -55), "sing": (-51, -55)}[expr]      # outer, inner
        for sg in (-1, 1):
            o += f'<path d="M{29 * sg},{br[0]} Q{18 * sg},{min(br) - 4} {7 * sg},{br[1]}" fill="none" stroke="{tint(hair, -.2)}" stroke-width="5.5"/>'
        o += f'<path d="M-2,-28 Q-8,-16 -5,-14 Q0,-11 5,-15" fill="none" stroke="{tint(skin, -.55)}" stroke-width="3.5"/>'
        if wide:
            mo = 7 + abs(sn(t * 9)) * 2.5
            o += (f'<ellipse cx="0" cy="-1" rx="9" ry="{mo:.1f}" fill="#2a1014" stroke-width="3"/><path d="M-6,{-1 - mo * .55:.1f} h12" stroke="#f0e8d8" stroke-width="3"/>'
                  f'<path d="M30,-58 q7,10 0,14 q-7,-4 0,-14Z" fill="#bfe0ef" stroke-width="2"/>')
        elif expr == "sad":
            o += '<path d="M-10,1 q10,-7 20,0" fill="none" stroke-width="4"/>'
        elif expr == "sing":
            o += f'<ellipse cx="0" cy="-1" rx="9" ry="{4 + 6 * abs(sn(t * 7)):.1f}" fill="#2a1014" stroke-width="3"/>'
        elif expr == "grin":
            o += '<path d="M-15,-7 Q0,-3 15,-7 Q10,7 0,7 Q-10,7 -15,-7Z" fill="#f6f1e6" stroke-width="3.5"/><path d="M-19,-10 q3,4 5,3 M19,-10 q-3,4 -5,3" fill="none" stroke-width="3"/>'
        else:
            o += f'<path d="M-10,-2 Q0,2 11,-3" fill="none" stroke-width="4"/><path d="M-4,4 q4,2 8,0" fill="none" stroke="{sd}" stroke-width="3"/>'
    if mask and not back:
        o += f'<path d="M-44,-48 Q0,-70 44,-48 Q46,-6 24,8 Q0,18 -24,8 Q-46,-6 -44,-48Z" fill="{mask}"/>'
        for ex in (-15, 15):
            o += (f'<ellipse cx="{ex}" cy="-34" rx="9" ry="{7 * blink:.1f}" fill="#e8e2d4" stroke-width="3"/>'
                  f'<circle cx="{ex + lx * 4:.1f}" cy="{-34 + ly * 3:.1f}" r="{3.4 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>')
        o += '<path d="M-12,-4 h24" fill="none" stroke="#7a7e8c" stroke-width="4"/>'
    if mustache and not back:
        o += f'<path d="M0,-19 Q-14,-28 -34,-10 Q-16,-12 0,-13 Q16,-12 34,-10 Q14,-28 0,-19Z" fill="{mustache}" stroke-width="3"/>'
    if goatee and not back:
        o += f'<path d="M-12,0 Q0,40 12,0 Q0,-4 -12,0Z" fill="{goatee}" stroke-width="3"/>'
    if feather:
        sw = sn(t * 2.2) * 8
        o += (f'<path d="M-46,-58 Q-40,-100 6,-102 Q44,-100 46,-58 Q0,-76 -46,-58Z" fill="{coat}"/>'
              f'<path d="M20,-92 Q{40 + sw:.0f},-170 {96 + sw:.0f},-176 Q{70 + sw:.0f},-130 36,-86Z" fill="{feather}" stroke-width="4"/>')
    if nursecap:
        o += ('<path d="M-38,-66 L-46,-108 Q0,-124 46,-108 L38,-66 Q0,-80 -38,-66Z" fill="#f4f6f8" stroke-width="5"/>'
              '<path d="M0,-108 v24 M-12,-96 h24" fill="none" stroke="#b0303a" stroke-width="7"/>')
    if beard:
        o += f'<path d="M-36,-20 Q-40,30 0,62 Q40,30 36,-20 Q16,-2 0,-8 Q-16,-2 -36,-20Z" fill="{beard}" stroke-width="5"/><path d="M-12,-8 q12,7 24,0" fill="none" stroke-width="4"/>'
    if hat:
        o += '<ellipse cx="0" cy="-66" rx="62" ry="13" fill="#2a2622"/><path d="M-34,-68 Q-32,-118 0,-120 Q32,-118 34,-68Z" fill="#2a2622"/>'
    if helmet:
        o += ('<path d="M-47,-44 Q-48,-104 0,-106 Q48,-104 47,-44 Q24,-62 0,-60 Q-24,-62 -47,-44Z" fill="#9aa5b8"/>'
              '<path d="M-47,-46 L-44,-6 L-30,-14 L-30,-52Z M47,-46 L44,-6 L30,-14 L30,-52Z" fill="#8792a6" stroke-width="5"/>'
              '<path d="M0,-106 Q10,-146 46,-140 Q22,-128 18,-102Z" fill="#a8303a" stroke-width="5"/>')
    if crown:
        o += ('<path d="M-40,-66 L-46,-118 L-22,-92 L0,-126 L22,-92 L46,-118 L40,-66Z" fill="#e8c04a" stroke-width="5"/>'
              '<circle cx="0" cy="-82" r="8" fill="#c8303a" stroke-width="3"/><circle cx="-26" cy="-78" r="6" fill="#2c6ac4" stroke-width="3"/><circle cx="26" cy="-78" r="6" fill="#2c6ac4" stroke-width="3"/>')
    if cowboy:
        o += (f'<path d="M-36,-68 Q-44,-122 -14,-118 Q0,-106 14,-118 Q44,-122 36,-68Z" fill="{cowboy}"/>'
              f'<path d="M-86,-78 Q-60,-50 0,-60 Q60,-50 86,-78 Q50,-72 0,-76 Q-50,-72 -86,-78Z" fill="{cowboy}"/>'
              '<path d="M-37,-78 Q0,-70 37,-78" fill="none" stroke="#c9a24a" stroke-width="6"/>')
    if flycap:
        o += (f'<path d="M-46,-34 Q-52,-92 0,-94 Q52,-92 46,-34 L38,-6 L30,-50 Q0,-64 -30,-50 L-38,-6Z" fill="{flycap}"/>'
              '<g fill="#bfe0ef" stroke-width="4"><ellipse cx="-17" cy="-68" rx="14" ry="10"/><ellipse cx="17" cy="-68" rx="14" ry="10"/></g>')
    if horns:
        o += '<path d="M-34,-68 L-52,-128 L-12,-76Z M34,-68 L52,-128 L12,-76Z" fill="#2a1014" stroke-width="5"/>'
    o += '</g>'
    o += f'<g transform="translate(52,-150)">{arm(ar, er, hold)}</g>'
    return o + '</g></g></g>'


# ---------------------------------------------------------------- Jersey Devil rig (horse head, bat wings, hooves, forked tail)
def devil(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), shriek=None, body="#3a2b33"):
    """Rigged, animated Jersey Devil, feet at (x, y), ~620 units tall, faces LEFT (flip=True faces right).
    mode: stand (breathing, wings folded-ish, tail swaying) | fly (hovering, big wing flaps, legs dangling) | face (head only, centred at x,y).
    shriek: mouth opening 0-1 (None = automatic)."""
    sn = _m.sin
    fly = mode == "fly"
    fl = sn(t * (7.5 if fly else 2.0))
    wa = (-8 + fl * 40) if fly else (-4 + fl * 7)
    hov = (-sn(t * 3.7) * 34 - 120) if fly else sn(t * 1.7) * 3
    sway = sn(t * 2.6) * 18
    nr = sn(t * .9) * 4 + look[0] * 6
    blink = 0.12 if (t % 3.1) < 0.12 else 1.0
    mo = (0.15 + 0.1 * sn(t * 2)) if shriek is None else shriek
    MEM, BELLY, EYE = "#2a1d2e", "#5a4048", "#ff3a22"

    def wing(side):
        a = wa * side
        g = (f'<g transform="rotate({-(30 * side) + a * side * -1:.1f})"><g transform="scale({side},1)">'
             f'<path d="M0,0 L-130,-310 L-360,-290 L-290,-190 L-340,-100 L-200,-110 L-120,-20Z" fill="{MEM}"/>'
             f'<path d="M0,0 L-130,-310 L-8,-30" fill="{body}"/>'
             f'<path d="M-130,-310 L-290,-190 M-130,-310 L-200,-110" fill="none" stroke-width="5"/>'
             f'<path d="M-130,-310 L-170,-352 L-146,-320" fill="{body}"/></g></g>')
        return g

    def hind(sd, ph):
        a = (-30 + sn(t * 3.7 + ph) * 12) if fly else sd * 3
        k = (50 + sn(t * 3.7 + ph) * 10) if fly else 0
        return (f'<g transform="rotate({a:.1f})"><path d="M-30,-10 Q-60,60 -30,130 L26,120 Q30,50 28,-10Z" fill="{body}"/>'
                f'<g transform="translate(0,124) rotate({k:.1f})"><path d="M-24,-6 L-34,60 L-26,92 L24,92 L22,60 L26,-6Z" fill="{body}"/>'
                f'<path d="M-30,88 L-44,126 L38,126 L26,88Z" fill="#17101a"/></g></g>')

    def head():
        eyes = ""
        for ex, ey in ((-52, -22), (4, -34)):
            eyes += (f'<ellipse cx="{ex}" cy="{ey}" rx="13" ry="{11 * blink:.1f}" fill="{EYE}" stroke-width="4"/>'
                     f'<circle cx="{ex + look[0] * 4:.1f}" cy="{ey + look[1] * 3:.1f}" r="{4 * (1 if blink > .5 else .1):.1f}" fill="#ffe9a0" stroke="none"/>')
        op = 12 + 56 * mo
        teeth = "".join(f'<path d="M{-150 + i * 22},{14 + i * 0.6:.1f} l8,{14:.0f} l8,-14Z" fill="#f4efe2" stroke-width="2"/>' for i in range(5))
        return (f'<g transform="rotate({nr:.1f})">'
                f'<path d="M-14,-70 L-6,-176 L30,-76Z M-46,-72 L-62,-170 L-12,-84Z" fill="#17101a"/>'          # ears + horns
                f'<path d="M20,-70 q60,-90 14,-150 q-6,70 -40,100Z" fill="#17101a"/>'
                f'<ellipse cx="0" cy="-20" rx="64" ry="62" fill="{body}"/>'
                f'<path d="M-40,-50 Q-150,-30 -200,18 Q-204,44 -176,44 L-60,{34 + op * .1:.1f}Z" fill="{body}"/>'  # snout (top)
                f'<path d="M-60,{34 + op * .1:.1f} L-176,{44}  L-190,{44 + op:.1f} Q-150,{58 + op:.1f} -50,{52 + op:.1f}Z" fill="#241823"/>'
                f'<path d="M-176,{44} L-190,{44 + op:.1f}" stroke-width="5" fill="none"/>'
                + eyes + f'<g transform="translate(0,{op * .15:.1f})">{teeth}</g>'
                f'<circle cx="-186" cy="12" r="6" fill="#0d0f15" stroke="none"/>'
                f'<path d="M-30,-62 q20,-26 54,-8 M-50,-52 q-20,-14 -28,-34" fill="none" stroke-width="4" opacity=".5"/></g>')

    f = -1 if flip else 1
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return out + head() + '</g>'
    out += f'<g transform="translate(0,{hov:.1f})">'
    out += f'<g transform="translate(70,-260) rotate({sway - 10:.1f})"><path d="M0,-12 Q150,-30 190,80 Q210,150 170,200 L196,214 L214,178 L226,214 L240,196 L214,120 Q196,40 0,18Z" fill="{body}"/>'
    out += f'<path d="M176,198 l-28,38 l44,-18 l36,26 l-6,-44Z" fill="#17101a"/></g>'
    out += f'<g transform="translate(20,-380)">{wing(-1)}</g><g transform="translate(-20,-380)">{wing(1)}</g>'
    out += f'<g transform="translate(-36,-230)">{hind(-1, 0)}</g><g transform="translate(40,-230)">{hind(1, 2.2)}</g>'
    out += (f'<g transform="rotate({sn(t * 1.5) * 2:.1f})"><path d="M-84,-230 Q-110,-330 -60,-430 L60,-430 Q110,-330 84,-230Z" fill="{body}"/>'
            f'<path d="M-50,-250 Q0,-210 50,-250 Q56,-330 0,-400 Q-56,-330 -50,-250Z" fill="{BELLY}" stroke="none"/>')
    arm = -20 + sn(t * 2.2) * 8 if not fly else -40 + sn(t * 7.5) * 14
    out += (f'<g transform="translate(-60,-380) rotate({arm:.1f})"><path d="M-14,0 Q-26,60 -12,110 L16,106 Q22,50 14,0Z" fill="{body}"/>'
            f'<path d="M-14,108 l-6,26 M0,110 l0,28 M12,108 l8,26" stroke="#e8e0d0" stroke-width="6" fill="none"/></g>')
    out += (f'<g transform="translate(-20,-420) rotate({-12 + nr * .5:.1f})"><path d="M-30,10 Q-70,-60 -40,-130 L10,-120 Q-10,-60 30,10Z" fill="{body}"/>'
            f'<g transform="translate(-24,-146)">{head()}</g></g></g>')
    return out + '</g></g>'


# ---------------------------------------------------------------- the Brown Lady (floating ghost woman rig)
def lady(x, y, s=1.0, t=0.0, mode="glide", flip=False, look=(0.0, 0.0), alpha=0.92, gown="#6b4a34", face_only=False):
    """Rigged, animated ghost woman in an old brown gown, ~620 units tall, feet (hem) at (x, y). She floats.
    mode: glide (drifting, arms swaying) | beckon (one arm waves toward you) | stand (still, breathing) | face (head only, centred at x,y)."""
    sn = _m.sin
    hov = -26 - sn(t * 1.6) * 16
    lean = sn(t * 1.1) * 3
    hr = sn(t * .7) * 5 + look[0] * 6
    blink = 0.12 if (t % 4.1) < 0.14 else 1.0
    if mode == "beckon":
        a1, e1 = -120 + sn(t * 3) * 10, 40 + sn(t * 3) * 25
        a2, e2 = 10, -10
    elif mode == "stand":
        a1, e1, a2, e2 = 6, -10, -6, -10
    else:
        a1, e1 = 14 + sn(t * 1.4) * 8, -16 + sn(t * 1.9) * 8
        a2, e2 = -14 - sn(t * 1.3 + 1) * 8, -16 - sn(t * 1.7) * 8
    HAIR, SKIN = "#2a2020", "#e3dccd"

    def sleeve(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-20,-10 Q-30,60 -18,118 L18,118 Q30,60 20,-10Z" fill="{gown}"/>'
                f'<g transform="translate(0,114) rotate({e:.1f})"><path d="M-17,-4 Q-24,50 -14,96 L14,96 Q24,50 17,-4Z" fill="{gown}"/>'
                f'<path d="M-20,86 q20,22 40,0 l0,16 q-20,16 -40,0Z" fill="#e8e2d2"/><circle cx="0" cy="110" r="15" fill="{SKIN}"/></g></g>')

    def head():
        eyes = "".join(f'<ellipse cx="{ex}" cy="-8" rx="10" ry="{14 * blink:.1f}" fill="#06070b" stroke-width="3"/>'
                       f'<circle cx="{ex + look[0] * 3:.1f}" cy="{-8 + look[1] * 3:.1f}" r="3" fill="#cfe8ff" stroke="none"/>' for ex in (-17, 17))
        return (f'<g transform="rotate({hr:.1f})"><path d="M-48,-30 Q-60,60 -34,92 L38,92 Q60,60 48,-30Z" fill="{HAIR}"/>'
                f'<ellipse cx="0" cy="-2" rx="44" ry="54" fill="{SKIN}"/>'
                f'<path d="M-46,-14 Q-40,-72 0,-70 Q40,-72 46,-14 Q20,-46 0,-44 Q-20,-46 -46,-14Z" fill="{HAIR}"/>'
                f'<circle cx="0" cy="-86" r="26" fill="{HAIR}"/>'
                + eyes + f'<path d="M-9,30 q9,-6 18,0" fill="none" stroke-width="4"/>'
                f'<path d="M-26,-26 l14,-4 M26,-26 l-14,-4" fill="none" stroke-width="3" opacity=".6"/></g>')

    f = -1 if flip else 1
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if face_only or mode == "face":
        return out + head() + '</g>'
    out += f'<g opacity="{alpha}" transform="translate(0,{hov:.1f})">'
    # skirt with a waving hem
    w1, w2, w3 = sn(t * 2.2) * 22, sn(t * 2.2 + 1.6) * 26, sn(t * 2.2 + 3.1) * 22
    out += (f'<path d="M-70,-300 Q-150,-140 {-190 + w1:.1f},0 Q{-110 + w1:.1f},{26 + w2 * .3:.1f} {-60 + w2:.1f},8 Q0,{30 - w2 * .3:.1f} {60 + w3:.1f},8 '
            f'Q{110 + w3:.1f},{26 + w3 * .3:.1f} {190 + w3:.1f},0 Q150,-140 70,-300Z" fill="{gown}"/>'
            f'<path d="M-30,-250 Q-50,-120 {-60 + w1:.1f},-20 M30,-250 Q50,-120 {60 + w3:.1f},-20 M0,-260 Q0,-120 {w2:.1f},-10" fill="none" stroke-width="4" opacity=".4"/>')
    out += f'<g transform="translate(0,-300) rotate({lean:.1f})">'
    out += f'<g transform="translate(-60,-196)">{sleeve(a1, e1)}</g>'
    out += (f'<path d="M-62,0 Q-76,-100 -56,-214 Q0,-236 56,-214 Q76,-100 62,0Z" fill="{gown}"/>'
            f'<path d="M-40,-214 Q0,-170 40,-214" fill="#e8e2d2" stroke-width="5"/>')
    out += f'<rect x="-12" y="-244" width="24" height="34" fill="{SKIN}"/><g transform="translate(0,-292)">{head()}</g>'
    out += f'<g transform="translate(60,-196)">{sleeve(a2, e2)}</g>'
    return out + '</g></g></g>'


# ---------------------------------------------------------------- shared set pieces for the 2026-11-12 stories
def pine(x, y, h, col="#14241f", seed=None):
    r = random.Random(seed if seed is not None else int(x))
    s = f'<g fill="{col}"><rect x="{x - 8}" y="{y - h * .2:.0f}" width="16" height="{h * .2:.0f}"/>'
    for i in range(5):
        w = h * (.34 - i * .05); yy = y - h * .12 - i * h * .19
        s += f'<path d="M{x - w:.0f},{yy:.0f} L{x + r.randint(-6, 6)},{yy - h * .3:.0f} L{x + w:.0f},{yy:.0f}Z"/>'
    return s + '</g>'


def pineline(y, col="#101c1a", seed=3, hmin=380, hmax=700, step=110, x0=-40, x1=1400):
    r = random.Random(seed)
    return "".join(pine(x + r.randint(-30, 30), y, r.randint(hmin, hmax), col, seed * 31 + x) for x in range(x0, x1, step))


def waves(y, col="#1d3552", seed=4, rows=9, hi=34, line="#0d0f15"):
    r = random.Random(seed); s = ''
    for k in range(rows):
        yy = y + k * 110; ph = r.randint(0, 90)
        d = f'M-20,{yy} '
        for xx in range(-20, 1400, 130):
            d += f'q65,{-hi - k * 6 + (ph % 20)} 130,0 '
        s += f'<path d="{d} L1400,2420 L-20,2420Z" fill="{col}" stroke="{line}" stroke-width="5" opacity="{.75 + k * .03:.2f}"/>'
    return s


def snow(y, col="#cfd9e6"):
    return (f'<path d="M-20,{y} Q340,{y - 40} 675,{y} T1370,{y - 14} L1370,2420 L-20,2420Z" fill="{col}" {OUT}/>'
            f'<path d="M100,{y + 80} q80,-30 190,0 M700,{y + 140} q100,-34 230,0 M300,{y + 260} q80,-26 170,0" fill="none" stroke="#9fb0c8" stroke-width="6"/>')


def hoofprints(x0, y0, x1, y1, n=9, col="#7f8fa8"):
    s = ''
    for i in range(n):
        u = i / (n - 1); px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + (14 if i % 2 else -14)
        s += (f'<g transform="translate({px:.0f},{py:.0f})" fill="{col}" stroke="#0d0f15" stroke-width="3"><path d="M-14,-18 Q-4,-6 -4,18 L-16,18 Q-26,0 -14,-18Z"/>'
              f'<path d="M14,-18 Q4,-6 4,18 L16,18 Q26,0 14,-18Z"/></g>')
    return s


def ship(x, y, s=1.0, hull="#4a3a2e", sail="#d6cfb8", lean=0.0):
    """Old two-masted sailing ship, side view, centred on x, waterline at y."""
    g = f'<g transform="translate({x},{y}) rotate({lean}) scale({s})" {OUT}>'
    g += f'<path d="M-420,-110 L420,-110 L340,40 L-340,40Z" fill="{hull}"/><path d="M-420,-110 H420 v-26 H-420Z" fill="#2b2119"/>'
    g += '<rect x="-12" y="-760" width="24" height="650" fill="#3a2b1f"/><rect x="-250" y="-640" width="24" height="530" fill="#3a2b1f"/><rect x="190" y="-560" width="24" height="450" fill="#3a2b1f"/>'
    g += (f'<path d="M-170,-720 Q-60,-620 -170,-340 H150 Q60,-620 150,-720Z" fill="{sail}"/><path d="M-120,-340 Q0,-300 120,-340 V-160 H-120Z" fill="{sail}"/>'
          f'<path d="M-244,-600 Q-340,-480 -420,-200 L-240,-200Z" fill="{sail}"/><path d="M210,-520 Q330,-400 390,-210 L214,-210Z" fill="{sail}"/>')
    g += '<path d="M-12,-760 L-12,-800 l70,16 l-70,16" fill="#8c2a2a"/>'
    return g + '</g>'


def window(x, y, w, h, lit="#f3c555"):
    return (f'<g {OUT}><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{lit}"/><path d="M{x + w / 2},{y} v{h} M{x},{y + h / 2} h{w}" fill="none"/></g>')


# ---------------------------------------------------------------- Spring-heeled Jack rig (cloak, helmet, glowing eyes, spring boots)
def jack(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), flame=None, cloak="#14151f"):
    """Rigged, animated Spring-heeled Jack, ~600 units tall, feet at (x, y). Faces RIGHT (flip=True faces left).
    mode: stand (cloak swaying, breathing) | leap (bounces high on spring boots, legs tucking, cloak flaring) | claw (arm reaches out at you) | face (head only, centred at x,y).
    flame: 0-1 size of the blue fire from his mouth (None = automatic flicker in leap/claw)."""
    sn = _m.sin
    ph = (t * 1.25) % 1.0
    air = max(0.0, sn(ph * _m.pi)) if mode == "leap" else 0.0
    up = -air * 330
    sq = (1 - air) * (max(0, sn(ph * _m.pi * 2 + 2.2)) * 0 + 0)      # placeholder (no squash)
    tuck = air * 70
    fl = flame if flame is not None else (0.5 + 0.5 * sn(t * 9) if mode in ("leap", "claw") else 0.0)
    fl = max(0.0, fl)
    br = sn(t * 1.8) * 3
    flap = sn(t * 3.1) * 8 + (air * 30 if mode == "leap" else 0)
    hr = sn(t * .8) * 3 + look[0] * 5
    blink = 0.15 if (t % 3.3) < .12 else 1.0
    a1, e1, a2, e2 = 8 + sn(t * 1.5) * 4, -20, -8 - sn(t * 1.4) * 4, -20
    if mode == "leap":
        a1, e1, a2, e2 = 130 - air * 30, 20, 40 + air * 40, 30
    elif mode == "claw":
        a1, e1 = -95 + sn(t * 3) * 6, -10 + sn(t * 4) * 8
    SK, EYE = "#232733", "#ff7a1a"

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-16,-8 Q-22,50 -12,104 L12,104 Q22,50 16,-8Z" fill="{cloak}"/>'
                f'<g transform="translate(0,100) rotate({e:.1f})"><path d="M-14,-4 Q-18,40 -10,84 L10,84 Q18,40 14,-4Z" fill="{cloak}"/>'
                f'<path d="M-12,82 l-10,38 M0,86 l0,44 M12,82 l12,36" stroke="#c9ccd6" stroke-width="6" stroke-linecap="round" fill="none"/>'
                f'<circle cx="0" cy="88" r="14" fill="#2b2f3d"/></g></g>')

    def leg(a, k):
        coil = "".join(f'<path d="M-22,{60 + i * 15} h44" stroke="#e0b24a" stroke-width="5" fill="none"/>' for i in range(3))
        return (f'<g transform="rotate({a:.1f})"><path d="M-24,-6 L24,-6 L20,96 L-20,96Z" fill="#1a1c27"/>'
                f'<g transform="translate(0,92) rotate({k:.1f})"><path d="M-20,0 L20,0 L16,96 L-16,96Z" fill="#1a1c27"/>{coil}'
                f'<path d="M-20,92 Q-24,114 0,114 Q44,114 50,102 Q46,92 18,92Z" fill="#8a6a2a"/></g></g>')

    def head():
        eyes = "".join(f'<path d="M{ex - 15},-20 Q{ex},{-34 * blink - 4:.1f} {ex + 15},-20 Q{ex},{-8 + 12 * (1 - blink):.1f} {ex - 15},-20Z" fill="{EYE}" stroke-width="3"/>' for ex in (-18, 18))
        mouth = ""
        if fl > .05:
            mouth = (f'<path d="M-10,12 Q0,{34 + fl * 20:.0f} 10,12Z" fill="#06070b" stroke-width="3"/>'
                     f'<path d="M10,16 Q{50 + fl * 70:.0f},{10 + sn(t * 12) * 8:.0f} {60 + fl * 110:.0f},{20 + sn(t * 9) * 12:.0f} Q{40 + fl * 50:.0f},{36} 8,24Z" fill="#7fc8ff" stroke="#e8f6ff" stroke-width="3"/>'
                     f'<path d="M14,20 Q{40 + fl * 40:.0f},18 {50 + fl * 70:.0f},22" fill="none" stroke="#fff" stroke-width="4"/>')
        else:
            mouth = '<path d="M-12,14 q12,8 24,0" fill="none" stroke-width="4"/>'
        return (f'<g transform="rotate({hr:.1f})"><path d="M-44,-30 Q-50,-100 0,-130 Q50,-100 44,-30Z" fill="#2a2c38"/>'
                f'<path d="M-20,-110 L0,-190 L20,-110Z" fill="#2a2c38"/>'      # pointed helmet spike
                f'<ellipse cx="0" cy="0" rx="40" ry="46" fill="{SK}"/>'
                f'<path d="M-46,-26 Q0,-50 46,-26 L46,-12 Q0,-30 -46,-12Z" fill="#14151f"/>' + eyes + mouth +
                f'<path d="M-34,24 L-10,60 L0,30 L12,60 L34,24Z" fill="#0b0c12" opacity=".0"/></g>')

    f = -1 if flip else 1
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return out + head() + '</g>'
    out += f'<g transform="translate(0,{up:.1f})">'
    # cloak behind
    out += (f'<g transform="translate(0,-340)"><path d="M-40,-150 Q{-150 - flap * 3:.0f},0 {-190 - flap * 4:.0f},{190 - air * 60:.0f} Q{-110 - flap:.0f},{150 - air * 40:.0f} {-60},{190 - air * 50:.0f} '
            f'Q-10,{140 - air * 30:.0f} 30,{196 - air * 50:.0f} L50,-150Z" fill="#0c0d14"/></g>')
    out += f'<g transform="translate(-24,-250)">{leg(-4 - tuck * .3, tuck * 1.2)}</g><g transform="translate(24,-250)">{leg(6 + tuck * .2, tuck * 1.5)}</g>'
    out += f'<g transform="translate(0,-250) rotate({sn(t * 1.1) * 2 + (-6 if mode == "claw" else 0):.1f})">'
    out += f'<g transform="translate(-44,-190)">{arm(a2, e2)}</g>'
    out += (f'<path d="M-46,0 Q-60,-100 -44,-200 Q0,-226 44,-200 Q60,-100 46,0Z" fill="{cloak}"/>'
            f'<path d="M-30,-190 Q0,-150 30,-190" fill="#2b2f3d" stroke-width="4"/><circle cx="0" cy="-130" r="14" fill="#e0b24a" stroke-width="3"/>')
    out += f'<rect x="-10" y="-232" width="20" height="26" fill="{SK}"/><g transform="translate(0,{-276 + br:.1f})">{head()}</g>'
    out += f'<g transform="translate(44,-190)">{arm(a1, e1)}</g>'
    return out + '</g></g></g>'


# ---------------------------------------------------------------- the Bell Witch (hooded floating spirit rig)
def wraith(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(0.0, 0.0), alpha=0.9, robe="#1d1a26", glowc="#d8f0ff"):
    """Rigged, animated hooded spirit, ~600 units tall, hem at (x, y). Floats; no legs.
    mode: float (drifting, arms swaying) | reach (both arms stretch toward you) | loom (leans in, arms spread) | face (hood only, centred at x,y)."""
    sn = _m.sin
    hov = -34 - sn(t * 1.5) * 18
    lean = sn(t * 1.0) * 4
    hr = sn(t * .6) * 5 + look[0] * 5
    blink = 0.2 if (t % 3.9) < .15 else 1.0
    if mode == "reach":
        a1, e1, a2, e2 = -100 + sn(t * 2.6) * 8, 8 + sn(t * 3) * 10, -96 - sn(t * 2.4) * 8, 6 + sn(t * 3.3) * 10
        lean = -8
    elif mode == "loom":
        a1, e1, a2, e2 = 70 + sn(t * 2) * 10, 12, -70 - sn(t * 2.2) * 10, 12
        lean = -4 + sn(t * 2.5) * 3
    else:
        a1, e1, a2, e2 = 16 + sn(t * 1.4) * 8, -18 + sn(t * 1.9) * 8, -16 - sn(t * 1.3 + 1) * 8, -18 - sn(t * 1.7) * 8

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-18,-8 Q-34,70 -16,150 L16,150 Q30,70 18,-8Z" fill="{robe}"/>'
                f'<g transform="translate(0,146) rotate({e:.1f})"><path d="M-14,-4 Q-24,50 -10,110 L10,110 Q24,50 14,-4Z" fill="{robe}"/>'
                f'<path d="M-10,106 l-12,46 M-3,110 l-3,56 M5,110 l3,56 M12,106 l14,44" stroke="#cfd6e0" stroke-width="5" stroke-linecap="round" fill="none"/></g></g>')

    def head():
        eyes = "".join(f'<ellipse cx="{ex}" cy="-4" rx="11" ry="{15 * blink:.1f}" fill="{glowc}" stroke-width="3"/>'
                       f'<circle cx="{ex + look[0] * 3:.1f}" cy="{-4 + look[1] * 3:.1f}" r="3.5" fill="#06070b" stroke="none"/>' for ex in (-20, 20))
        return (f'<g transform="rotate({hr:.1f})"><path d="M-70,80 Q-84,-60 -30,-110 Q0,-130 30,-110 Q84,-60 70,80 Q0,40 -70,80Z" fill="{robe}"/>'
                f'<path d="M-46,56 Q-54,-50 0,-84 Q54,-50 46,56 Q0,28 -46,56Z" fill="#07080d"/>' + eyes +
                f'<path d="M-14,30 q14,8 28,0" fill="none" stroke="#cfd6e0" stroke-width="3" opacity=".6"/></g>')

    f = -1 if flip else 1
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return out + head() + '</g>'
    out += f'<g opacity="{alpha}" transform="translate(0,{hov:.1f})">'
    w1, w2, w3 = sn(t * 2.4) * 26, sn(t * 2.4 + 1.7) * 30, sn(t * 2.4 + 3.2) * 26
    out += (f'<path d="M-76,-300 Q-170,-120 {-200 + w1:.0f},10 L{-130 + w1:.0f},{-30 + w2 * .3:.0f} L{-70 + w2:.0f},30 L{-10 + w2:.0f},-24 L{50 + w3:.0f},34 L{110 + w3:.0f},-20 L{200 + w3:.0f},10 '
            f'Q170,-120 76,-300Z" fill="{robe}"/>'
            f'<path d="M-30,-250 Q-50,-120 {-60 + w1:.0f},-20 M30,-250 Q50,-120 {60 + w3:.0f},-20" fill="none" stroke="#0d0f15" stroke-width="4" opacity=".4"/>')
    out += f'<g transform="translate(0,-300) rotate({lean:.1f})">'
    out += f'<g transform="translate(-62,-190)">{arm(a1, e1)}</g>'
    out += f'<path d="M-64,0 Q-80,-100 -58,-206 Q0,-230 58,-206 Q80,-100 64,0Z" fill="{robe}"/>'
    out += f'<g transform="translate(0,-262)">{head()}</g>'
    out += f'<g transform="translate(62,-190)">{arm(a2, e2)}</g>'
    return out + '</g></g></g>'


# ---------------------------------------------------------------- rigs and props for the 2026-11-14 stories
def mothman(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), body="#55535e", wingc="#3b3644"):
    """Rigged, animated Mothman, ~620 units tall, feet at (x, y). Faces LEFT (flip=True faces right).
    mode: stand (breathing, wings twitching, eyes glowing) | fly (hovering, big wing flaps, legs dangling) | face (eyes close-up, centred at x,y)."""
    sn = _m.sin
    fly = mode == "fly"
    fl = sn(t * (8.5 if fly else 1.7))
    wa = fl * (34 if fly else 5)
    hov = (-150 - sn(t * 2.9) * 36) if fly else sn(t * 1.6) * 2
    sway = sn(t * 1.3) * 3
    blink = 0.15 if (t % 3.4) < .13 else 1.0
    EYE = "#ff2a1a"

    def wing(side):
        a = (-14 + wa) if not fly else (26 + wa)
        return (f'<g transform="rotate({-side * a:.1f})"><g transform="scale({side},1)">'
                f'<path d="M0,0 L-70,-340 L-330,-310 L-400,-160 L-270,-30 L-310,100 L-110,50Z" fill="{wingc}"/>'
                f'<path d="M0,0 L-70,-340 L-20,-20Z" fill="{body}"/>'
                f'<path d="M-70,-340 L-250,-150 M-70,-340 L-180,-30 M-70,-340 L-300,-60" fill="none" stroke-width="4" opacity=".55"/>'
                f'<circle cx="-250" cy="-200" r="34" fill="#8a7f6e" stroke-width="4"/><circle cx="-250" cy="-200" r="14" fill="#1a1620" stroke="none"/>'
                f'<circle cx="-170" cy="-80" r="22" fill="#8a7f6e" stroke-width="4"/><circle cx="-170" cy="-80" r="9" fill="#1a1620" stroke="none"/></g></g>')

    def leg(ph, sd):
        a = (-22 + sn(t * 3.0 + ph) * 12) if fly else sd * 3
        k = (46 + sn(t * 3.0 + ph) * 12) if fly else 0
        return (f'<g transform="rotate({a:.1f})"><path d="M-34,-6 Q-52,60 -26,124 L26,124 Q38,60 34,-6Z" fill="{body}"/>'
                f'<g transform="translate(0,120) rotate({k:.1f})"><path d="M-22,-4 L-30,60 L-24,112 L24,112 L18,60 L26,-4Z" fill="{body}"/>'
                f'<path d="M-30,104 L-44,138 L38,138 L24,104Z" fill="#1a1620"/></g></g>')

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-14,-6 Q-20,60 -10,120 L10,120 Q20,60 14,-6Z" fill="{body}"/>'
                f'<g transform="translate(0,116) rotate({e:.1f})"><path d="M-11,-4 Q-14,40 -8,92 L8,92 Q14,40 11,-4Z" fill="{body}"/>'
                f'<path d="M-8,88 l-8,34 M0,90 l0,40 M8,88 l10,32" stroke="#1a1620" stroke-width="6" stroke-linecap="round" fill="none"/></g></g>')

    def head(scale=1.0):
        eyes = ""
        for ex in (-36, 36):
            eyes += (f'<g stroke="none">{glow(ex, -34, 80, "#ff2a1a", .35)}</g><ellipse cx="{ex}" cy="-34" rx="30" ry="{38 * blink:.1f}" fill="{EYE}" stroke-width="4"/>'
                     f'<ellipse cx="{ex + look[0] * 5:.1f}" cy="{-34 + look[1] * 4:.1f}" rx="9" ry="{12 * blink:.1f}" fill="#ffd0a0" stroke="none"/>')
        return (f'<g transform="scale({scale})"><path d="M-84,10 Q-96,-70 -40,-100 Q0,-116 40,-100 Q96,-70 84,10 Q0,36 -84,10Z" fill="{body}"/>'
                f'<path d="M-60,-84 q-14,-30 -4,-56 M60,-84 q14,-30 4,-56" fill="none" stroke-width="6"/>' + eyes + '</g>')

    f = -1 if flip else 1
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return out + head(1.6) + '</g>'
    out += f'<g transform="translate(0,{hov:.1f})">'
    out += f'<g transform="translate(24,-440)">{wing(-1)}</g><g transform="translate(-24,-440)">{wing(1)}</g>'
    out += f'<g transform="translate(-36,-250)">{leg(0, -1)}</g><g transform="translate(36,-250)">{leg(2.2, 1)}</g>'
    aa = (-18 + sn(t * 3.0) * 10) if fly else 6 + sn(t * 1.4) * 3
    out += f'<g transform="translate(0,-250) rotate({sway:.1f})">'
    out += f'<g transform="translate(-72,-228)">{arm(aa, -14)}</g>'
    out += (f'<path d="M-70,0 Q-92,-120 -68,-232 Q0,-264 68,-232 Q92,-120 70,0Z" fill="{body}"/>'
            f'<path d="M-40,-200 q20,10 40,0 M-44,-150 q22,10 44,0 M-40,-100 q20,10 40,0" fill="none" stroke-width="4" opacity=".45"/>')
    out += f'<g transform="translate(0,-262)">{head()}</g>'
    out += f'<g transform="translate(72,-228)">{arm(-aa, 14)}</g>'
    return out + '</g></g></g>'


def yuki(x, y, s=1.0, t=0.0, mode="glide", flip=False, look=(0.0, 0.0), alpha=0.95, frost=True):
    """Rigged, animated snow woman (Yuki-onna): white kimono, long black hair, pale-blue skin, floats, ~640 units tall, hem at (x, y).
    mode: glide (drifting, hair and sleeves blowing) | reach (one long sleeve and hand stretch toward you) | stand (still, breathing) | face (head only, centred at x,y).
    frost: breath puffs from her mouth."""
    sn = _m.sin
    hov = -24 - sn(t * 1.5) * 14
    lean = sn(t * 1.0) * 3
    hr = sn(t * .7) * 4 + look[0] * 6
    blink = 0.12 if (t % 4.3) < .14 else 1.0
    if mode == "reach":
        a1, e1 = -100 + sn(t * 2.4) * 6, 10 + sn(t * 3) * 12
        a2, e2 = 12, -12
        lean = -6
    elif mode == "stand":
        a1, e1, a2, e2 = 8, -10, -8, -10
    else:
        a1, e1 = 14 + sn(t * 1.3) * 8, -14 + sn(t * 1.8) * 8
        a2, e2 = -14 - sn(t * 1.2 + 1) * 8, -14 - sn(t * 1.6) * 8
    KIM, SKIN, HAIR, OBI = "#e9eff6", "#d6e6f0", "#0c0d14", "#7f93bd"
    blow = sn(t * 2.2) * 16

    def sleeve(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-24,-10 Q-48,70 -30,150 L30,150 Q44,70 22,-10Z" fill="{KIM}"/>'
                f'<g transform="translate(0,146) rotate({e:.1f})"><path d="M-26,-4 Q-40,56 -24,128 L24,128 Q38,56 24,-4Z" fill="{KIM}"/>'
                f'<path d="M-24,120 L24,120" stroke="{OBI}" stroke-width="8"/>'
                f'<path d="M-10,126 l-6,34 M0,128 l0,42 M10,126 l8,34" stroke="{SKIN}" stroke-width="9" stroke-linecap="round" fill="none"/></g></g>')

    def head():
        eyes = "".join(f'<ellipse cx="{ex}" cy="-4" rx="11" ry="{12 * blink:.1f}" fill="#f4fbff" stroke-width="3"/>'
                       f'<circle cx="{ex + look[0] * 3:.1f}" cy="{-4 + look[1] * 3:.1f}" r="{6 * (1 if blink > .5 else .2):.1f}" fill="#4fa8e8" stroke="none"/>' for ex in (-18, 18))
        puffs = ""
        if frost:
            for i in range(5):
                p = ((t * .8) + i * .2) % 1.0
                puffs += f'<circle cx="{-4 - p * 160 * (1 if mode == "reach" else .5):.0f}" cy="{34 + p * 10 - p * 30:.0f}" r="{10 + p * 26:.0f}" fill="#eaf6ff" stroke="none" opacity="{(1 - p) * .55:.2f}"/>'
        hairflow = f'<path d="M-50,-30 Q-70,70 {-60 + blow:.0f},150 L{-10 + blow:.0f},120 Q-20,60 -34,20Z M50,-30 Q70,70 {60 + blow:.0f},150 L{10 + blow:.0f},120 Q20,60 34,20Z" fill="{HAIR}"/>'
        return (f'<g transform="rotate({hr:.1f})">{hairflow}'
                f'<ellipse cx="0" cy="-2" rx="44" ry="54" fill="{SKIN}"/>'
                f'<path d="M-48,-14 Q-44,-76 0,-74 Q44,-76 48,-14 Q24,-44 6,-34 Q-10,-48 -48,-14Z" fill="{HAIR}"/>'
                + eyes + f'<path d="M-9,30 q9,5 18,0" fill="none" stroke="#6a8fb8" stroke-width="4"/>'
                f'<path d="M-30,-24 l16,-2 M30,-24 l-16,-2" fill="none" stroke-width="3" opacity=".6"/>{puffs}</g>')

    f = -1 if flip else 1
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return out + head() + '</g>'
    out += f'<g opacity="{alpha}" transform="translate(0,{hov:.1f})">'
    w1, w2, w3 = sn(t * 2.2) * 24, sn(t * 2.2 + 1.6) * 28, sn(t * 2.2 + 3.1) * 24
    out += (f'<path d="M-66,-300 Q-130,-140 {-170 + w1:.1f},0 Q{-100 + w1:.1f},{22 + w2 * .3:.1f} {-50 + w2:.1f},8 Q0,{26 - w2 * .3:.1f} {50 + w3:.1f},8 '
            f'Q{100 + w3:.1f},{22 + w3 * .3:.1f} {170 + w3:.1f},0 Q130,-140 66,-300Z" fill="{KIM}"/>'
            f'<path d="M-30,-250 Q-44,-120 {-50 + w1:.1f},-20 M30,-250 Q44,-120 {50 + w3:.1f},-20" fill="none" stroke-width="4" opacity=".35"/>')
    out += f'<g transform="translate(0,-300) rotate({lean:.1f})">'
    out += f'<g transform="translate(-62,-196)">{sleeve(a1, e1)}</g>'
    out += (f'<path d="M-62,0 Q-76,-100 -56,-214 Q0,-236 56,-214 Q76,-100 62,0Z" fill="{KIM}"/>'
            f'<path d="M-56,-70 H56 V-10 H-56Z" fill="{OBI}" stroke-width="5"/><path d="M-40,-214 L0,-150 L40,-214" fill="none" stroke-width="5"/>')
    out += f'<rect x="-12" y="-244" width="24" height="34" fill="{SKIN}"/><g transform="translate(0,-292)">{head()}</g>'
    out += f'<g transform="translate(62,-196)">{sleeve(a2, e2)}</g>'
    return out + '</g></g></g>'


def car(x, y, s=1.0, t=0.0, flip=False, body="#6a2a2a", beams=True, speed=1.0, passengers=True):
    """Old-fashioned sedan, side view facing LEFT (flip=True faces right), wheels touching y. Wheels spin, body bounces, headlight beam."""
    sn = _m.sin
    f = -1 if flip else 1
    bounce = sn(t * 14 * speed) * 3 * speed
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if beams:
        o += '<path d="M-300,-110 L-1000,-250 L-1000,40 Z" fill="#fff1b0" opacity=".28" stroke="none"/>'
    o += f'<g transform="translate(0,{bounce:.1f})">'
    o += (f'<path d="M-290,-80 Q-300,-160 -230,-175 L240,-175 Q300,-170 300,-90 L300,-60 L-290,-60Z" fill="{body}"/>'
          f'<path d="M-150,-175 L-90,-290 L120,-290 L210,-175Z" fill="{body}"/>'
          f'<path d="M-130,-180 L-80,-272 L-10,-272 L-10,-180Z M10,-180 L10,-272 L112,-272 L180,-180Z" fill="#9fb4c8"/>'
          + (('<circle cx="-50" cy="-228" r="22" fill="#e2c29a" stroke-width="4"/><circle cx="64" cy="-228" r="22" fill="#d6b48c" stroke-width="4"/>') if passengers else "") +
          f'<ellipse cx="-280" cy="-120" rx="20" ry="26" fill="#fff1b0"/><rect x="-300" y="-72" width="600" height="14" fill="#b8bcc8"/></g>')
    for wx in (-170, 170):
        a = (t * 400 * speed) % 360
        o += (f'<g transform="translate({wx},-52)"><circle r="56" fill="#14161b"/><circle r="30" fill="#aab0bc" stroke-width="4"/>'
              f'<g transform="rotate({a:.0f})"><path d="M-30,0 H30 M0,-30 V30" stroke-width="5" fill="none"/></g></g>')
    return o + '</g>'


def snow_particles(t, n=70, seed=3, speed=260, drift=-220, w=1350, h=2400, op=.85):
    """Falling, drifting snowflakes (call from an actor fn; time-driven)."""
    r = random.Random(seed); s = ''
    for i in range(n):
        x0, y0, sp, rad = r.uniform(0, w), r.uniform(0, h), r.uniform(.6, 1.4), r.choice([3, 4, 5, 7])
        x = (x0 + drift * sp * t) % w; y = (y0 + speed * sp * t) % h
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" fill="#f2f7ff" opacity="{op}"/>'
    return s


# ---------------------------------------------------------------- rigs for the 2026-11-15 stories: sailing ship + wolf-like beast
def galleon(x, y, s=1.0, t=0.0, ghost=False, flip=False, alpha=1.0, roll=1.0, tattered=None):
    """Animated old sailing ship, side view, bow to the RIGHT (flip=True: bow left), waterline at (x, y), ~900 units tall.
    Rocks on the waves, sails billow, pennant flutters. ghost=True: pale green hull, torn sails, glowing windows."""
    sn = _m.sin
    tat = ghost if tattered is None else tattered
    hull, dark = ("#2f463f", "#17261f") if ghost else ("#5a4331", "#2b2119")
    sail = "#b4cbc0" if ghost else "#d6cfb8"
    rock = sn(t * .9) * 3.2 * roll
    bob = sn(t * 1.3 + 1) * 10 * roll
    bil = sn(t * 1.1) * 16
    f = -1 if flip else 1
    g = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})">'
    if ghost:
        g += glow(0, -300, 620, "#7fffc8", .22)
    g += f'<g transform="translate(0,{bob:.1f}) rotate({rock:.2f})" {OUT}>'
    for mx, top, w in ((-250, -620, 120), (-10, -800, 160), (240, -690, 125)):
        g += f'<rect x="{mx - 11}" y="{top}" width="22" height="{-top - 100}" fill="#3a2b1f"/>'
    for mx, top, w, h in ((-250, -590, 105, 210), (-10, -760, 140, 250), (-10, -480, 170, 260), (240, -660, 108, 220), (240, -430, 130, 200)):
        b = bil * (.6 if mx != 240 else .9)
        bot = top + h
        d = f'M{mx - w},{top} Q{mx},{top - 12 + b * .3:.0f} {mx + w},{top} L{mx + w + b:.0f},{bot} '
        if tat:
            n = 6
            for k in range(n):
                xx = mx + w + b - (2 * w + 0) * (k + .5) / n
                yy = bot + (34 if k % 2 == 0 else -22) + sn(t * 2 + k) * 8
                d += f'L{xx:.0f},{yy:.0f} '
            d += f'L{mx - w + b:.0f},{bot}Z'
        else:
            d += f'Q{mx + b * .5:.0f},{bot + 20 + bil:.0f} {mx - w + b:.0f},{bot}Z'
        g += f'<path d="{d}" fill="{sail}"/>'
        g += f'<path d="M{mx},{top} Q{mx + b * .4:.0f},{(top + bot) / 2:.0f} {mx + b * .5:.0f},{bot}" fill="none" stroke="#0d0f15" stroke-width="3" opacity=".35"/>'
        if tat:
            g += f'<ellipse cx="{mx - w * .35:.0f}" cy="{top + h * .45:.0f}" rx="{w * .16:.0f}" ry="{h * .12:.0f}" fill="{dark}" opacity=".55" stroke="none"/>'
    pw = sn(t * 5) * 8
    g += f'<path d="M-10,-800 L-10,-850 q60,{-8 + pw:.0f} 100,{4 - pw:.0f} q-50,{14 + pw:.0f} -100,{12 - pw:.0f}" fill="{"#d8f4e8" if ghost else "#8c2a2a"}" stroke-width="4"/>'
    g += f'<path d="M-440,-150 L440,-160 Q480,-168 540,-215 L430,40 L-330,40 Q-430,0 -440,-150Z" fill="{hull}"/>'
    g += f'<path d="M-440,-150 L-440,-290 L-250,-290 L-250,-155Z" fill="{hull}"/><path d="M-440,-290 h190" stroke-width="10"/>'
    g += f'<path d="M-440,-150 L440,-160 L430,-132 L-440,-122Z" fill="{dark}"/>'
    g += '<path d="M520,-205 L680,-290" stroke-width="12" fill="none"/>'
    lit = "#b8ffe0" if ghost else "#f3c555"
    for wx in (-405, -350, -295):
        g += f'<rect x="{wx}" y="-262" width="38" height="46" fill="{lit}" stroke-width="4"/>'
    for px in range(-180, 420, 110):
        g += f'<circle cx="{px}" cy="-70" r="15" fill="{lit}" stroke-width="4"/>'
    g += f'<path d="M-330,40 Q-100,70 330,40" fill="none" stroke="{dark}" stroke-width="5" opacity=".5"/>'
    return g + '</g></g>'


def gevaudan(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), fur="#7b4a2e", fur2="#93603d", jaw=None):
    """Rigged, animated wolf-like beast (reddish coat, dark stripe down the back), paws at (x, y), ~380 units tall, faces LEFT (flip=True: right).
    mode: stand (breathing, tail swaying, head sweeping) | prowl (walking) | leap (bounds through the air) | howl (head thrown back) | face (head only, centred at x,y).
    jaw: 0-1 mouth opening (None = automatic)."""
    sn = _m.sin
    blink = 0.15 if (t % 3.1) < .12 else 1.0
    ph = t * 5.0
    body_rot = 0.0; lift = 0.0; head_rot = sn(t * .7) * 6 + look[0] * 6
    fa = [0, 0]; ba = [0, 0]; fk = [0, 0]; bk = [0, 0]; tail = 16 + sn(t * 1.6) * 8
    jw = 0.1 if jaw is None else jaw
    bob = sn(t * 1.8) * 3
    if mode == "prowl":
        fa = [sn(ph) * 30, -sn(ph) * 30]; ba = [-sn(ph) * 28, sn(ph) * 28]
        fk = [max(0, sn(ph + 1.3)) * 40, max(0, sn(ph + 1.3 + _m.pi)) * 40]
        bk = [max(0, sn(ph + 1.3)) * 40, max(0, sn(ph + 1.3 + _m.pi)) * 40]
        bob = -abs(sn(ph)) * 9; head_rot = 10 + sn(ph) * 4 + look[0] * 4; tail = 8 + sn(ph) * 6
        if jaw is None: jw = 0.0
    elif mode == "leap":
        c = (t * 1.1) % 1.0
        air = max(0.0, sn(c * _m.pi))
        lift = -air * 300; body_rot = -air * 16 + 8
        fa = [75 * air, 62 * air]; ba = [-72 * air, -60 * air]; fk = [-10 * air] * 2; bk = [30 * air] * 2
        head_rot = -6; tail = -10; bob = 0
        if jaw is None: jw = 0.55 * air + .1
    elif mode == "howl":
        head_rot = 58 + sn(t * 1.2) * 4; bob = sn(t * 1.4) * 4; tail = 24
        if jaw is None: jw = 0.85 + sn(t * 2.2) * .08
    elif mode == "stand":
        head_rot += sn(t * 1.1) * 8 + 4
        if jaw is None: jw = 0.12 + .06 * sn(t * 2)
    f = -1 if flip else 1

    def head():
        eye = (f'<ellipse cx="-88" cy="-20" rx="15" ry="{12 * blink:.1f}" fill="#ffd34a" stroke-width="4"/>'
               f'<ellipse cx="{-88 + look[0] * 3:.1f}" cy="{-20 + look[1] * 3:.1f}" rx="4" ry="{10 * blink:.1f}" fill="#1a0c06" stroke="none"/>')
        op = jw * 34
        return (f'<path d="M-6,-48 L14,-132 L48,-40Z" fill="{fur}"/><path d="M-62,-54 L-54,-138 L-18,-56Z" fill="{fur}"/>'
                f'<ellipse cx="-34" cy="-4" rx="88" ry="64" fill="{fur}"/>'
                f'<path d="M-104,-22 Q-196,-18 -226,12 Q-210,38 -112,34Z" fill="{fur2}"/>'
                f'<g transform="translate(-112,30) rotate({-op:.1f})"><path d="M0,-4 Q-88,10 -118,-4 L-108,-30 L0,-30Z" fill="{fur2}"/>'
                f'<path d="M-96,-6 l8,-20 l10,20 l10,-20 l10,20" fill="#f1efe6" stroke-width="2"/></g>'
                f'<path d="M-120,32 Q-112,{32 - op * .6:.0f} -112,{32 - op:.0f}" fill="none"/>'
                f'<path d="M-204,22 l8,24 l10,-22 l10,24 l10,-22 l10,22 l10,-22" fill="#f1efe6" stroke-width="2"/>'
                f'<ellipse cx="-226" cy="10" rx="14" ry="11" fill="#0d0f15"/>{eye}'
                f'<path d="M-112,-40 l50,12" stroke-width="5" fill="none"/>')

    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return out + f'<g transform="rotate({head_rot * .3:.1f})">' + head() + '</g></g>'
    out += f'<g transform="translate(0,{lift + bob:.1f}) rotate({body_rot:.1f},0,-200)">'

    def leg(hx, a, k, shade):
        c = "#5e3920" if shade else fur
        return (f'<g transform="translate({hx},-190) rotate({a:.1f})"><path d="M-30,-10 L30,-10 L22,120 L-22,120Z" fill="{c}"/>'
                f'<g transform="translate(0,116) rotate({k:.1f})"><path d="M-20,0 L20,0 L16,84 L-16,84Z" fill="{c}"/>'
                f'<ellipse cx="-12" cy="88" rx="34" ry="15" fill="{c}"/></g></g>')

    out += leg(-130, fa[1], fk[1], True) + leg(170, ba[1], bk[1], True)
    out += f'<g transform="translate(250,-260) rotate({tail:.1f})"><path d="M0,0 Q70,10 70,110 Q40,70 -10,40Z" fill="{fur}"/><path d="M50,60 q16,40 20,50 q-24,-10 -30,-30" fill="#5e3920" stroke="none"/></g>'
    out += f'<ellipse cx="40" cy="-235" rx="215" ry="108" fill="{fur}"/><ellipse cx="-160" cy="-262" rx="100" ry="105" fill="{fur}"/>'
    out += '<path d="M-90,-335 Q60,-352 250,-300 Q60,-322 -90,-312Z" fill="#35200f" stroke="none"/>'
    out += f'<path d="M-40,-150 q70,40 160,10" fill="none" stroke="#0d0f15" stroke-width="4" opacity=".35"/>'
    out += leg(-130, fa[0], fk[0], False) + leg(170, ba[0], bk[0], False)
    out += f'<g transform="translate(-232,-300) rotate({head_rot:.1f})">' + head() + '</g>'
    return out + '</g></g>'


# ---------------------------------------------------------------- Headless horseman rig (galloping horse + rider without a head, glowing pumpkin)
def horseman(x, y, s=1.0, t=0.0, mode="gallop", flip=False, pumpkin=True, horse="#2a2f42", cloak="#1c2030", ember="#ff9a2e", held="pumpkin"):
    """Rigged, animated headless rider on a black horse, hooves at (x, y), ~760 units tall, ~600 wide, faces LEFT (flip=True: right).
    mode: gallop | trot | rear (horse rears up) | stand (breathing, tail swishing, horse stamping) | throw (rider hurls the pumpkin arm forward).
    pumpkin: glowing jack-o'-lantern held in the raised hand."""
    sn = _m.sin
    ph = t * (9.0 if mode == "gallop" else 5.5 if mode == "trot" else 0)
    bob = rot = 0.0
    fa = [0, 0]; ba = [0, 0]; fk = [0, 0]; bk = [0, 0]
    arm = -60 + sn(t * 1.5) * 4; head = sn(t * 1.3) * 3
    tail = 14 + sn(t * 1.7) * 6; wave = 1.0
    if mode in ("gallop", "trot"):
        a = 38 if mode == "gallop" else 24
        fa = [sn(ph) * a, sn(ph + 1.0) * a]; ba = [-sn(ph + 2.4) * a, -sn(ph + 3.4) * a]
        fk = [max(0, sn(ph + 1.5)) * 62, max(0, sn(ph + 2.5)) * 62]; bk = [max(0, sn(ph + 3.9)) * 62, max(0, sn(ph + 4.9)) * 62]
        bob = -abs(sn(ph)) * (22 if mode == "gallop" else 9); rot = sn(ph * 1.0 + .4) * (3 if mode == "gallop" else 1.5)
        head = sn(ph) * 5 + 6; tail = 38 + sn(ph) * 10; wave = 2.2 if mode == "gallop" else 1.4
        arm = -100 + sn(ph) * 5
    elif mode == "rear":
        c = .5 + .5 * sn(t * 1.6)
        rot = 22 * c; fa = [-70 * c, -50 * c]; fk = [-60 * c, -40 * c]; head = -12 * c; tail = 30; wave = 1.6
        arm = -150 + sn(t * 3) * 6; bob = -4 * c
    elif mode == "throw":
        c = (t * .9) % 1.0
        arm = -40 - 140 * (sn(c * _m.pi) ** .6) if c < .6 else -50
        ph = t * 8.0; a = 30
        fa = [sn(ph) * a, sn(ph + 1.0) * a]; ba = [-sn(ph + 2.4) * a, -sn(ph + 3.4) * a]
        fk = [max(0, sn(ph + 1.5)) * 55, max(0, sn(ph + 2.5)) * 55]; bk = [max(0, sn(ph + 3.9)) * 55, max(0, sn(ph + 4.9)) * 55]
        bob = -abs(sn(ph)) * 18; tail = 36; wave = 2.0
    else:
        bob = sn(t * 1.8) * 3; fa[1] = max(0, sn(t * 2.4)) * -22; fk[1] = max(0, sn(t * 2.4)) * 40
        head = -6 + sn(t * 1.1) * 6; tail = 18 + sn(t * 2.0) * 14
    f = -1 if flip else 1
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    out += f'<g transform="translate(0,{bob:.1f}) rotate({rot:.1f},150,-60)">'

    def leg(hx, a, k, shade):
        c = "#10121a" if shade else horse
        return (f'<g transform="translate({hx},-250) rotate({a:.1f})"><path d="M-32,-14 L32,-14 L20,130 L-20,130Z" fill="{c}"/>'
                f'<g transform="translate(0,126) rotate({k:.1f})"><path d="M-19,0 L19,0 L14,100 L-14,100Z" fill="{c}"/>'
                f'<path d="M-24,92 L24,92 L22,128 L-26,128Z" fill="#2a2d3a" stroke-width="4"/></g></g>')

    out += leg(-110, fa[1], fk[1], True) + leg(150, ba[1], bk[1], True)
    out += f'<g transform="translate(205,-330) rotate({tail:.1f})"><path d="M0,0 Q90,20 80,160 Q50,90 -10,60Z" fill="#0b0c12"/></g>'
    # rider (behind the horse's body, saddle at (40,-400))
    r = f'<g transform="translate(40,-400)">'
    wv = sn(t * (9 if mode in ("gallop", "throw") else 3)) * 10 * wave
    ck = ''
    ck += f'<path d="M20,-60 Q150,-30 {210 + wv * 2:.0f},{60 + wv:.0f} Q150,60 {120 + wv:.0f},{150 + wv:.0f} Q60,120 10,40Z" fill="{cloak}"/>'
    ck += f'<path d="M40,-30 Q150,10 {190 + wv * 2:.0f},{70 + wv:.0f}" fill="none" stroke="#2c3040" stroke-width="4"/>'
    r += f'<g transform="rotate({-14 + head * .5:.1f})"><path d="M-48,0 Q-64,-110 -34,-210 Q10,-236 56,-206 Q80,-110 52,0Z" fill="#242838"/>'
    r += '<path d="M-34,-208 Q10,-190 56,-206 L52,-232 Q4,-250 -36,-232Z" fill="#161824" stroke-width="5"/>'      # collar, neck stump
    r += '<path d="M-26,-232 Q10,-216 48,-232" fill="#050609" stroke="none"/>'
    # raised arm with pumpkin
    r += f'<g transform="translate(-40,-190) rotate({arm:.1f})"><path d="M-22,-8 Q-30,50 -20,104 L20,104 Q30,50 22,-8Z" fill="#242838"/>'
    r += f'<g transform="translate(0,100) rotate({-30 + arm * -.1:.1f})"><path d="M-19,-4 Q-22,40 -15,84 L15,84 Q22,40 19,-4Z" fill="#242838"/><circle cx="0" cy="92" r="16" fill="#8a8f9c"/>'
    if pumpkin and held == "head":
        ex = sn(t * 3.1) * 7; ey = sn(t * 2.3) * 3
        r += (f'<g transform="translate(0,104) rotate({sn(t * 1.7) * 6:.1f})"><circle cx="0" cy="0" r="120" fill="#9fe8a8" opacity="{.18 + .06 * sn(t * 9):.2f}" stroke="none"/>'
              f'<path d="M-52,-18 Q-56,-70 0,-74 Q56,-70 52,-18 Q56,40 20,62 Q0,70 -20,62 Q-56,40 -52,-18Z" fill="#c9d3bd"/>'
              f'<path d="M-52,-24 Q-70,-70 -30,-86 Q-10,-70 -4,-88 Q30,-84 40,-80 Q70,-60 52,-24 Q30,-56 0,-52 Q-30,-56 -52,-24Z" fill="#1a1a22" stroke-width="4"/>'
              f'<ellipse cx="-22" cy="-14" rx="12" ry="14" fill="#fff4b8" stroke-width="4"/><ellipse cx="22" cy="-14" rx="12" ry="14" fill="#fff4b8" stroke-width="4"/>'
              f'<circle cx="{-22 + ex:.1f}" cy="{-14 + ey:.1f}" r="5" fill="#2a0e0a" stroke="none"/><circle cx="{22 + ex:.1f}" cy="{-14 + ey:.1f}" r="5" fill="#2a0e0a" stroke="none"/>'
              f'<path d="M-34,-36 l22,6 M34,-36 l-22,6" stroke="#1a1a22" stroke-width="5" fill="none"/>'
              f'<path d="M-36,22 Q0,52 36,22 Q0,34 -36,22Z" fill="#3a0c08" stroke-width="4"/><path d="M-24,26 v8 M-12,30 v8 M0,32 v8 M12,30 v8 M24,26 v8" stroke="#f2ecd6" stroke-width="6"/></g>')
    elif pumpkin:
        fl = 1 + .08 * sn(t * 23) + .05 * sn(t * 37)
        r += (f'<g transform="translate(0,112)"><circle cx="0" cy="0" r="{110 * fl:.0f}" fill="{ember}" opacity=".28" stroke="none"/>'
              f'<ellipse cx="0" cy="0" rx="62" ry="54" fill="#e0701c"/><path d="M-24,-50 Q-30,0 -24,50 M24,-50 Q30,0 24,50" fill="none" stroke="#a84c10" stroke-width="4"/>'
              f'<path d="M-6,-54 q4,-24 22,-26" fill="none" stroke="#2a4a22" stroke-width="8"/>'
              f'<path d="M-38,-14 L-18,-14 L-28,-34Z M18,-14 L38,-14 L28,-34Z" fill="#ffd25a" stroke-width="3"/>'
              f'<path d="M-30,12 L-18,26 L-8,14 L4,28 L14,14 L24,26 L32,12 Q0,44 -30,12Z" fill="#ffd25a" stroke-width="3"/></g>')
    r += '</g></g></g>'
    # other arm holding the reins
    r += '<path d="M10,-150 Q-40,-120 -90,-100" fill="none" stroke="#242838" stroke-width="36" stroke-linecap="round"/>'
    r += '</g>'
    # horse body, neck, head
    out += f'<g transform="translate(0,0)">'
    out += r
    out += f'<ellipse cx="20" cy="-330" rx="215" ry="105" fill="{horse}"/>'
    out += f'<path d="M-130,-300 Q-200,-480 -250,-560 L-170,-600 Q-100,-480 -40,-400Z" fill="{horse}"/>'
    out += '<path d="M-200,-560 Q-120,-500 -60,-380 Q-110,-500 -170,-590Z" fill="#0b0c12" stroke="none"/>'
    out += (f'<g transform="translate(-220,-580) rotate({head:.1f})"><path d="M-10,-30 L20,-100 L48,-30Z" fill="{horse}"/>'
            f'<path d="M-28,-40 Q60,-70 76,-10 Q20,40 -150,110 Q-190,100 -176,70 Q-60,10 -28,-40Z" fill="{horse}"/>'
            f'<ellipse cx="-168" cy="90" rx="22" ry="16" fill="#0b0c12" stroke="none"/>'
            f'<ellipse cx="-4" cy="-8" rx="13" ry="11" fill="#ff7a2a" stroke-width="4"/><circle cx="-4" cy="-8" r="5" fill="#ffd25a" stroke="none"/></g>')
    out += leg(-110, fa[0], fk[0], False) + leg(150, ba[0], bk[0], False)
    out += f'<g transform="translate(40,-400)">{ck}</g>'
    out += '<path d="M-120,-270 Q20,-230 160,-270" fill="none" stroke="#0d0f15" stroke-width="4" opacity=".4"/>'
    out += '<path d="M10,-420 Q60,-450 110,-420 L100,-380 Q55,-395 10,-380Z" fill="#3a2a22" stroke-width="5"/>'   # saddle
    return out + '</g></g></g>'


# ---------------------------------------------------------------- Ghost light (orb) rig
def orb(x, y, s=1.0, t=0.0, mode="float", col="#ffe9a8", seed=0, split=None):
    """Animated glowing ghost light centred at (x, y), radius ~60*s. mode: float (drifting, pulsing) | flicker (fast flicker) | dance (circles around).
    split: 0-1 shows a smaller twin orb splitting off to the right."""
    sn = _m.sin
    if mode == "dance":
        dx, dy = sn(t * 1.7 + seed) * 120, sn(t * 2.3 + seed * 2) * 60
    elif mode == "flicker":
        dx, dy = sn(t * 3 + seed) * 20, sn(t * 4 + seed) * 12
    else:
        dx, dy = sn(t * .8 + seed) * 50, sn(t * 1.1 + seed * 1.7) * 30
    pul = 1 + .12 * sn(t * (14 if mode == "flicker" else 3) + seed)
    if mode == "flicker" and sn(t * 17 + seed) > .9:
        pul *= .55

    def one(ox, oy, k):
        r = 60 * s * k * pul
        return (f'<circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r * 4.2:.0f}" fill="{col}" opacity=".10"/>'
                f'<circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r * 2.4:.0f}" fill="{col}" opacity=".22"/>'
                f'<circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r * 1.3:.0f}" fill="{col}" opacity=".55"/>'
                f'<circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r * .7:.0f}" fill="#fffdf0"/>')
    o = '<g>' + one(x + dx, y + dy, 1.0)
    if split:
        o += one(x + dx + split * 260 * s, y + dy - split * 40 + sn(t * 2.1) * 20, .7)
    return o + '</g>'


# ---------------------------------------------------------------- Hairy Hand rig (Dartmoor)
def hairyhand(x, y, s=1.0, t=0.0, mode="reach", rot=0.0, flip=False, skin="#8c7562", hair="#241a14", alpha=1.0, seed=1):
    """Rigged, animated shaggy hand. (x, y) = wrist; the hand points UP (rot rotates it clockwise around the wrist), the forearm
    trails 300 units downward. mode: reach (fingers wiggle, sways) | grip (clenched, trembling) | crawl (fingers walking) | wave."""
    sn = _m.sin
    f = -1 if flip else 1
    sway = sn(t * 1.7 + seed) * 5
    if mode == "grip":
        c1 = [68 + sn(t * 31 + i) * 3 for i in range(4)]; c2 = [78 + sn(t * 29 + i) * 3 for i in range(4)]
        th = 50; sway = sn(t * 33) * 2.5
    elif mode == "crawl":
        c1 = [max(0, sn(t * 6 + i * 1.2)) * 36 - 8 for i in range(4)]; c2 = [max(0, sn(t * 6 + i * 1.2 + .8)) * 44 for i in range(4)]
        th = 10 + sn(t * 6) * 8; sway = sn(t * 3) * 3
    elif mode == "wave":
        c1 = [6 + sn(t * 4 + i) * 6 for i in range(4)]; c2 = [6 + sn(t * 4 + i + .5) * 8 for i in range(4)]
        th = 0; sway = sn(t * 4) * 16
    else:
        c1 = [14 + sn(t * 3 + i * .9) * 12 for i in range(4)]; c2 = [20 + sn(t * 3.4 + i * .9) * 14 for i in range(4)]
        th = -10 + sn(t * 2.4) * 6
    o = (f'<g transform="translate({x},{y}) rotate({rot + sway:.1f}) scale({f * s},{s})" {OUT} opacity="{alpha}">'
         f'<path d="M-44,0 L-54,330 L54,330 L44,0Z" fill="{skin}"/>')
    rr = random.Random(seed * 7 + 3); hs = f'<g stroke="{hair}" stroke-width="4" fill="none" stroke-linecap="round">'
    for _ in range(46):
        px, py = rr.randint(-38, 38), rr.randint(-100, 300); a = rr.choice([-1, 1]) * rr.randint(10, 24)
        hs += f'<path d="M{px},{py} l{a * .5:.0f},-{rr.randint(14, 28)}"/>'
    hs += '</g>'
    L1, L2, W = (78, 60, 24)
    for i, (px, k) in enumerate(zip((-36, -12, 12, 36), (.9, 1.1, 1.0, .8))):
        l1, l2 = L1 * k, L2 * k
        o += (f'<g transform="translate({px},-96) rotate({(c1[i] * (1 if i > 1 else .8)) * (-1 if px < 0 else 1) * .6 + c1[i] * .4:.1f})">'
              f'<rect x="{-W / 2}" y="{-l1}" width="{W}" height="{l1 + 8}" rx="12" fill="{skin}"/>'
              f'<g transform="translate(0,{-l1}) rotate({c2[i]:.1f})"><rect x="{-W * .45}" y="{-l2}" width="{W * .9}" height="{l2 + 6}" rx="12" fill="{skin}"/>'
              f'<path d="M{-W * .3},{-l2 + 6} l{W * .3},10 l{W * .3},-10" fill="none" stroke-width="3"/></g></g>')
    o += (f'<g transform="translate(-44,-34) rotate({-48 + th:.1f})"><rect x="-14" y="-74" width="28" height="84" rx="14" fill="{skin}"/></g>'
          f'<path d="M-50,10 Q-56,-60 -44,-104 L44,-104 Q56,-60 50,10Z" fill="{skin}"/>')
    return o + hs + '</g>'


# ---------------------------------------------------------------- Baba Yaga rig (hunched witch; walks, points, cackles, flies in a mortar)
def babayaga(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), dress="#4b2f52", scarf="#8a2f2f", skin="#b4c098", cackle=False):
    """Rigged, animated Baba Yaga, feet at (x, y), ~430 units tall, faces RIGHT (flip=True faces left).
    mode: stand (leaning on a broom, breathing) | walk (hobbling) | point (arm out, leaning forward) | fly (sitting in a flying mortar, broom trailing; (x, y) = mortar centre)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 4.2
    bob = la = ra = lk = rk = 0.0; lean = 14.0
    al, el, ar, er = 8, 20, -20, -30
    if mode == "walk":
        la, ra = sn(ph) * 20, -sn(ph) * 20; lk, rk = max(0, sn(ph + 1.3)) * 26, max(0, sn(ph + 1.3 + _m.pi)) * 26
        bob = -abs(sn(ph)) * 8; ar, er = -sn(ph) * 14 - 25, -35
    elif mode == "point":
        ar, er = -95 + sn(t * 3) * 3, -4; lean = 22; bob = sn(t * 1.6) * 3
    else:
        bob = sn(t * 1.7) * 3; ar = -22 + sn(t * 1.3) * 4
    if cackle:
        bob += sn(t * 17) * 4; lean += sn(t * 17) * 3
    blink = 0.15 if (t % 4.1) < .12 else 1.0
    hr = sn(t * .9) * 4 + look[0] * 8
    wild = sn(t * 2.4)

    def arm(a, e, item):
        g = (f'<g transform="rotate({a:.1f})"><path d="M-16,-6 Q-22,40 -12,88 L12,88 Q20,40 16,-6Z" fill="{dress}"/>'
             f'<g transform="translate(0,84) rotate({e:.1f})"><path d="M-13,-4 Q-16,36 -9,76 L9,76 Q16,36 13,-4Z" fill="{dress}"/>'
             f'<path d="M-8,70 q-6,26 -2,38 M0,72 q0,28 2,40 M8,70 q6,26 2,36" fill="none" stroke-width="7" stroke="#0d0f15"/>'
             f'<circle cx="0" cy="84" r="14" fill="{skin}"/>')
        if item == "broom":
            g += ('<g transform="translate(0,84)"><rect x="-6" y="-170" width="12" height="400" fill="#6a4a2c"/>'
                  '<path d="M-26,150 L26,150 L52,260 L-52,260Z" fill="#b89a4a"/><path d="M-26,176 H26 M-14,150 V260 M14,150 V260" fill="none" stroke-width="3"/></g>')
        return g + '</g></g>'

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><path d="M-22,-4 L22,-4 L18,76 L-18,76Z" fill="{dress}"/>'
                f'<g transform="translate(0,74) rotate({k:.1f})"><path d="M-17,0 L17,0 L15,58 L-15,58Z" fill="{skin}"/>'
                f'<path d="M-16,54 Q-18,76 2,76 Q34,76 38,66 Q34,56 16,54Z" fill="#14161b"/></g></g>')

    if mode == "fly":
        fb = sn(t * 2.2) * 14
        o = f'<g transform="translate({x},{y + fb:.1f}) rotate({sn(t * 1.6) * 4:.1f}) scale({f * s},{s})" {OUT}>'
        # broom trailing behind (left), swept by her
        o += (f'<g transform="translate(-30,60) rotate({-62 + sn(t * 3) * 6:.1f})"><rect x="-6" y="0" width="12" height="260" fill="#6a4a2c"/>'
              f'<g transform="translate(0,255) rotate({sn(t * 5) * 8:.1f})"><path d="M-30,0 L30,0 L56,120 L-56,120Z" fill="#b89a4a"/><path d="M-14,0 V120 M14,0 V120" fill="none" stroke-width="3"/></g></g>')
        o += f'<g transform="translate(10,-60) rotate({lean * .6:.1f})"><path d="M-60,0 Q-70,-100 -30,-150 L40,-150 Q74,-90 60,0Z" fill="{dress}"/>'
        o += f'<g transform="translate(34,-132)">{arm(-50 + sn(t * 2) * 6, -40, None)}</g>'
        o += _baba_head(t, skin, scarf, blink, hr, look, cackle, wild, -178)
        o += '</g>'
        o += (f'<path d="M-130,-70 Q-140,60 -90,110 L90,110 Q140,60 130,-70Z" fill="#7a7a86"/><ellipse cx="0" cy="-70" rx="130" ry="26" fill="#4a4a56"/>'
              f'<path d="M-100,10 H100 M-110,-30 H110" fill="none" stroke-width="4" opacity=".6"/>'
              f'<g transform="translate(70,-30) rotate({-22 + sn(t * 2.4) * 6:.1f})"><rect x="-9" y="-190" width="18" height="260" rx="8" fill="#9a9aa6"/></g></g>')
        return o
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f})">'
    o += f'<g transform="translate(-16,-150)">{leg(la, lk)}</g><g transform="translate(18,-150)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(0,-150) rotate({lean:.1f})">'
    o += f'<g transform="translate(-34,-140)">{arm(al, el, "broom" if mode == "stand" else None)}</g>'
    o += (f'<path d="M-62,10 Q-74,-80 -46,-150 Q0,-176 52,-148 Q74,-70 64,10Z" fill="{dress}"/>'
          f'<path d="M-40,-30 H50 M-30,-70 H44" fill="none" stroke-width="4" opacity=".35"/>')
    o += _baba_head(t, skin, scarf, blink, hr, look, cackle, wild, -182)
    o += f'<g transform="translate(40,-140)">{arm(ar, er, None)}</g>'
    return o + '</g></g></g>'


def _baba_head(t, skin, scarf, blink, hr, look, cackle, wild, hy):
    lx, ly = look
    o = f'<g transform="translate(14,{hy}) rotate({hr:.1f})">'
    o += f'<path d="M-44,-20 Q-70,30 -52,70 Q-40,40 -34,10Z M-30,10 Q-56,60 -30,92 Q-26,50 -18,16Z" fill="#d9dbe0" stroke-width="4"/>'
    o += f'<circle cx="0" cy="-30" r="44" fill="{skin}"/>'
    o += f'<path d="M-48,-30 A48,48 0 0 1 48,-30 Q24,-60 0,-56 Q-26,-62 -48,-30Z" fill="{scarf}"/><path d="M-46,-26 q-18,20 -8,48 q10,-20 14,-30Z" fill="{scarf}"/>'
    o += f'<path d="M28,-30 Q80,-18 70,6 Q56,-6 36,-8Z" fill="{skin}"/>'
    o += f'<path d="M-6,-12 Q4,-6 18,-14" fill="none" stroke-width="4"/>'
    for ex in (-10, 16):
        o += (f'<ellipse cx="{ex}" cy="-34" rx="8" ry="{8 * blink:.1f}" fill="#fff" stroke-width="3"/>'
              f'<circle cx="{ex + lx * 3:.1f}" cy="{-34 + ly * 2:.1f}" r="{3.4 if blink > .5 else .1}" fill="#0d0f15" stroke="none"/>')
    o += '<path d="M-20,-50 l16,-6 M10,-52 l18,4" fill="none" stroke-width="4"/>'
    if cackle:
        o += f'<path d="M-6,0 Q14,{20 + abs(wild) * 8:.0f} 36,-2 Q14,-8 -6,0Z" fill="#2a1014" stroke-width="4"/><path d="M8,-4 l4,10 l4,-10Z" fill="#c8ccd4" stroke-width="2"/>'
    else:
        o += '<path d="M-4,4 Q16,12 38,-4" fill="none" stroke-width="4"/><path d="M14,6 l4,10 l4,-10Z" fill="#c8ccd4" stroke-width="2"/>'
    o += '<circle cx="-14" cy="-6" r="5" fill="#7a5a4a" stroke-width="2"/>'
    return o + '</g>'


# ---------------------------------------------------------------- Baba Yaga's hut on chicken legs
def hutlegs(x, y, s=1.0, t=0.0, mode="stand", flip=False, door=0.0, spin=False):
    """Rigged hut standing on two huge chicken legs, feet at (x, y), ~700 units tall, front faces RIGHT (flip=True faces left).
    mode: stand (shifting weight, creaking) | walk (stomping along) .  door: 0-1 how far the door is open (light spills out). spin=True turns the hut like a lazy top."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 3.0
    if mode == "walk":
        a1, a2 = sn(ph) * 30, -sn(ph) * 30; k1, k2 = max(0, sn(ph + 1.2)) * 50, max(0, sn(ph + 1.2 + _m.pi)) * 50
        bob = -abs(sn(ph)) * 16; tilt = sn(ph) * 2
    else:
        a1, a2 = sn(t * 1.1) * 5, -sn(t * 1.1) * 5 - 4; k1 = k2 = 6 + sn(t * 1.1) * 4
        bob = sn(t * 1.1) * 6; tilt = sn(t * .7) * 1.5

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><path d="M-22,0 L22,0 L16,160 L-16,160Z" fill="#d9a83e"/><path d="M-18,50 h36 M-16,100 h32" fill="none" stroke-width="4"/>'
                f'<g transform="translate(0,160) rotate({-k:.1f})"><path d="M-16,0 L16,0 L12,150 L-12,150Z" fill="#c9962e"/><path d="M-12,60 h24 M-12,100 h24" fill="none" stroke-width="4"/>'
                f'<g transform="translate(0,150) rotate({k * .6 - a * .5:.1f})"><path d="M-14,0 L14,0 L10,14 L-10,14Z" fill="#c9962e"/>'
                f'<path d="M-6,8 Q60,10 84,34 Q40,40 -6,30Z M-6,8 Q-50,10 -74,34 Q-30,40 6,30Z M0,8 Q80,-8 120,10 Q70,30 6,26Z" fill="#d9a83e"/></g></g></g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    o += f'<g transform="translate(-70,{-310 + bob:.1f})">{leg(a1, k1)}</g><g transform="translate(60,{-300 + bob:.1f})">{leg(a2, k2)}</g>'
    sx = abs(_m.cos(t * 1.1)) * .75 + .25 if spin else 1.0
    o += f'<g transform="translate(0,{-310 + bob:.1f}) rotate({tilt:.1f}) scale({sx:.2f},1)">'
    o += ('<rect x="-200" y="-300" width="400" height="300" fill="#6a4a2c"/>'
          '<path d="M-200,-100 H200 M-200,-200 H200" fill="none" stroke-width="5"/><path d="M-224,-300 L0,-470 L224,-300Z" fill="#a8935a"/>'
          '<path d="M-150,-320 l-10,24 M-90,-340 l-6,40 M-30,-356 l0,56 M40,-350 l6,50 M110,-334 l10,34" fill="none" stroke-width="4"/>'
          '<rect x="-150" y="-230" width="90" height="90" fill="#f3c555"/><path d="M-105,-230 V-140 M-150,-185 H-60" fill="none" stroke-width="5"/>'
          '<rect x="40" y="-250" width="110" height="250" fill="#2a1a10"/>')
    if door > 0:
        o += (f'<rect x="40" y="-250" width="110" height="250" fill="#ffcf6a"/>'
              f'<path d="M40,-250 L{40 + 90 * (1 - door * .7):.0f},{-250 + 14 * door:.0f} L{40 + 90 * (1 - door * .7):.0f},{-14 * door:.0f} L40,0Z" fill="#4a2f1a"/>')
    else:
        o += '<circle cx="62" cy="-120" r="8" fill="#d9b44a"/>'
    o += '</g></g>'
    return o


# ---------------------------------------------------------------- Dutchman helpers (Arizona desert)
def saguaro(x, y, s=1.0, col="#2c4a34"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT} fill="{col}"><rect x="-34" y="-420" width="68" height="420" rx="34"/>'
            '<path d="M-34,-250 Q-110,-250 -110,-330 L-110,-380 Q-110,-410 -84,-410 Q-60,-410 -60,-380 L-60,-330 Q-60,-300 -34,-300Z"/>'
            '<path d="M34,-200 Q106,-200 106,-270 L106,-320 Q106,-350 82,-350 Q58,-350 58,-320 L58,-270 Q58,-250 34,-250Z"/></g>')


def needle(x, y, s=1.0, col="#6a4a3a", hi="#9a6a4a"):
    """Weaver's Needle-style rock spire, base centred at (x, y)."""
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-260,0 L-200,-260 L-120,-420 L-80,-900 L-30,-1000 L20,-960 L60,-560 L110,-420 L230,-200 L300,0Z" fill="{col}"/>'
            f'<path d="M-30,-1000 L20,-960 L60,-560 L110,-420 L40,-420 L-10,-700Z" fill="{hi}" stroke="none"/>'
            '<path d="M-120,-420 L-60,-300 L-90,-100 M110,-420 L70,-300 L100,-90" fill="none" stroke-width="4" opacity=".6"/></g>')


def mesa(x, y, w, h, col="#5a3a34", hi="#7a4a3c"):
    return (f'<g {OUT}><path d="M{x - w / 2:.0f},{y} L{x - w * .4:.0f},{y - h} L{x + w * .4:.0f},{y - h} L{x + w / 2:.0f},{y}Z" fill="{col}"/>'
            f'<path d="M{x - w * .4:.0f},{y - h} L{x + w * .4:.0f},{y - h} L{x + w * .38:.0f},{y - h * .85:.0f} L{x - w * .38:.0f},{y - h * .85:.0f}Z" fill="{hi}" stroke="none"/></g>')


def nuggets(x, y, s=1.0, n=14, seed=2):
    r = random.Random(seed); o = f'<g transform="translate({x},{y}) scale({s})" {OUT} stroke-width="4">'
    for i in range(n):
        px, py, w = r.randint(-120, 120), r.randint(-60, 10) + abs(r.randint(-120, 120)) * -.2, r.randint(18, 34)
        o += f'<path d="M{px - w},{py} l{w * .4:.0f},-{w * .8:.0f} l{w * 1.2:.0f},-{w * .2:.0f} l{w * .7:.0f},{w:.0f}Z" fill="{r.choice(["#e8b830", "#f3cc48", "#d9a820"])}"/>'
    return o + '</g>'


def mine_door(x, y, s=1.0, lit=True):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-220,0 L-190,-380 Q0,-470 190,-380 L220,0Z" fill="#4a3a34"/>'
            f'<path d="M-140,0 L-130,-300 Q0,-360 130,-300 L140,0Z" fill="{"#e8b830" if lit else "#07060a"}"/>'
            '<path d="M-150,0 V-320 M150,0 V-320 M-170,-330 H170" fill="none" stroke="#6a4a2c" stroke-width="22"/></g>')


# ---------------------------------------------------------------- misc helpers for Baba Yaga
def skullpost(x, y, s=1.0, t=0.0, col="#ffd060"):
    fl = 1 + .08 * _m.sin(t * 9 + x)
    return (glow(x, y - 150 * s, 160 * s * fl, col, .45) +
            f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-12" y="-230" width="24" height="230" fill="#8a7a5a"/>'
            f'<path d="M-52,-230 Q-60,-330 0,-336 Q60,-330 52,-230 L30,-196 H-30Z" fill="#e8e2c8"/>'
            f'<ellipse cx="-20" cy="-270" rx="14" ry="18" fill="{col}"/><ellipse cx="20" cy="-270" rx="14" ry="18" fill="{col}"/>'
            f'<path d="M-6,-242 l6,-12 l6,12Z M-24,-212 V-198 M0,-212 V-198 M24,-212 V-198" fill="#0d0f15" stroke-width="4"/></g>')


def bonefence(y, step=130, col="#d9d2b4", x0=-40, x1=1400):
    o = f'<g {OUT} fill="{col}"><path d="M{x0},{y - 120} H{x1} M{x0},{y - 40} H{x1}" fill="none" stroke="#6a5a42" stroke-width="14"/>'
    for i, x in enumerate(range(x0, x1, step)):
        h = 220 + (i * 37) % 70
        o += f'<rect x="{x - 12}" y="{y - h}" width="24" height="{h}" rx="10"/><circle cx="{x}" cy="{y - h - 4}" r="20"/>'
    return o + '</g>'


# ---------------------------------------------------------------- rigs for the 2026-11-18 stories
def kappa(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), skin="#4f8a5a", shell="#6a5a2e", water=1.0, fangs=False):
    """Rigged, animated kappa (Japanese river imp), feet at (x, y), ~380 units tall, faces RIGHT (flip=True faces left).
    mode: stand (breathing, looking around) | walk | bow (bows deeply, head dish spills water) | reach (arm out, grabbing) | face (head only at x,y).
    water: 0..1 amount of water in the head dish."""
    sn = _m.sin
    ph = t * 5.0 if mode == "walk" else 0
    bob = sn(t * 1.8) * 3; lean = 0.0; hr = sn(t * .9) * 3 + look[0] * 4
    la = ra = lk = rk = 0.0
    al, el, ar, er = 10 + sn(t * 1.4) * 4, 12, -10 - sn(t * 1.4) * 4, 12
    bend = 0.0
    if mode == "walk":
        la, ra = sn(ph) * 26, -sn(ph) * 26
        lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 1.3 + _m.pi)) * 30
        bob = -abs(sn(ph)) * 9; lean = 6; al, ar = -sn(ph) * 22, sn(ph) * 22
    elif mode == "bow":
        bend = 40 + sn(t * 1.2) * 4; hr = 25 + sn(t * 1.0) * 3; al, el = 25, 10; ar, er = -25, 10
    elif mode == "reach":
        ar, er = -88 + sn(t * 3) * 5, -10 + sn(t * 4) * 8; lean = 8; fangs = True
    blink = 0.15 if (t % 3.4) < .13 else 1.0
    f = -1 if flip else 1
    wl = max(0.0, min(1.0, water))

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-14,-6 Q-20,40 -12,80 L12,80 Q20,40 14,-6Z" fill="{skin}"/>'
                f'<g transform="translate(0,76) rotate({e:.1f})"><path d="M-12,-2 Q-16,34 -9,66 L9,66 Q16,34 12,-2Z" fill="{skin}"/>'
                f'<path d="M-14,62 l-8,26 l14,-10 l6,12 l6,-12 l14,10 l-8,-26Z" fill="#8ab070" stroke-width="4"/></g></g>')

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><path d="M-20,-4 L20,-4 L16,70 L-16,70Z" fill="{skin}"/>'
                f'<g transform="translate(0,66) rotate({k:.1f})"><path d="M-16,0 L16,0 L13,60 L-13,60Z" fill="{skin}"/>'
                f'<path d="M-18,56 Q-20,74 0,74 Q34,74 40,66 Q36,58 16,56Z" fill="#8ab070" stroke-width="4"/></g></g>')

    def head():
        dish = (f'<ellipse cx="0" cy="-58" rx="30" ry="9" fill="#3a2a1a" stroke-width="4"/>'
                f'<ellipse cx="0" cy="-59" rx="{24 * wl + 2:.0f}" ry="{6 * wl + 1:.0f}" fill="#7fd0f0" stroke="none"/>')
        eyes = "".join(f'<ellipse cx="{ex}" cy="-22" rx="11" ry="{12 * blink:.1f}" fill="#f6f0c0" stroke-width="3"/>'
                       f'<circle cx="{ex + 3 + look[0] * 3:.1f}" cy="{-22 + look[1] * 3:.1f}" r="3.6" fill="#0d0f15" stroke="none"/>' for ex in (-8, 26))
        fg = '<path d="M10,6 l4,12 l5,-12 M24,6 l4,12 l5,-12" fill="#fff" stroke-width="3"/>' if fangs else ''
        return (f'<g transform="rotate({hr:.1f})"><path d="M-40,-30 Q-44,-60 -24,-66 L-16,-52 L-6,-68 L6,-52 L16,-68 L24,-52 L30,-60 Q44,-50 40,-30Z" fill="#2a3a20" stroke-width="4"/>'
                f'<circle cx="0" cy="-20" r="44" fill="{skin}"/>' + dish + eyes +
                f'<path d="M26,-8 Q64,-12 62,4 Q60,16 26,12Z" fill="#e2b84a" stroke-width="4"/><path d="M28,2 H58" stroke-width="3"/>' + fg + '</g>')

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f})">'
    o += f'<g transform="translate(0,-170)">{leg(la, lk)}</g>'
    if mode == "face":
        return f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>' + head() + '</g>'
    o += f'<g transform="translate(-14,-170)">{leg(ra, rk)}</g>' if False else f'<g transform="translate(26,-170)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(0,-170) rotate({lean + bend:.1f})">'
    o += f'<g transform="translate(-18,-130)">{arm(al, el)}</g>'
    o += (f'<path d="M-52,-6 Q-74,-80 -40,-150 Q0,-170 40,-150 Q70,-80 50,-6Z" fill="{shell}"/>'
          f'<path d="M-60,-130 Q-100,-90 -60,-20 Q-30,-60 -30,-130Z" fill="{shell}"/>'
          f'<path d="M-48,-110 l22,16 M-52,-70 l24,10 M-40,-40 l22,6" stroke-width="4" fill="none"/>'
          f'<path d="M-30,-8 Q-34,-80 -14,-150 Q18,-162 34,-130 Q40,-70 30,-8Z" fill="#a8c080" stroke-width="4"/>')
    o += f'<g transform="translate(6,-168)">{head()}</g>'
    o += f'<g transform="translate(24,-130)">{arm(ar, er)}</g>'
    if bend:
        o += f'<path d="M20,-190 q{10 + sn(t * 9) * 3:.0f},{40 + 120 * wl:.0f} {6 + sn(t * 7) * 4:.0f},{150 + sn(t * 6) * 8:.0f}" fill="none" stroke="#7fd0f0" stroke-width="10" stroke-linecap="round" opacity=".8"/>' if wl > 0 else ''
    return o + '</g></g></g>'


def ghostman(x, y, s=1.0, t=0.0, mode="stand", flip=False, expr="calm", look=(1, 0), alpha=0.62):
    """The Grey Man: a pale grey, see-through gentleman in a hat and long coat (rigged via human()). mode as in human(); wisps of mist at the feet."""
    body = human(0, 0, 1.0, t, mode, coat="#8f9aa8", pants="#7a8594", skin="#cdd5dd", hair="#6a7380", hat=True, expr=expr, look=look)
    mist = "".join(f'<ellipse cx="{mx + sn_(t * 1.2 + mx) * 16:.0f}" cy="{8 + k * 4}" rx="{120 - k * 20}" ry="{18}" fill="#c8d4e0" opacity=".35" stroke="none"/>' for k, mx in enumerate((-30, 20, 0)))
    f = -1 if flip else 1
    return f'<g transform="translate({x},{y}) scale({f * s},{s})">{mist}<g opacity="{alpha}">{body}</g></g>'


def sn_(v):
    return _m.sin(v)


def torchlit_hall_floor(y=2050):
    return f'<rect x="-20" y="{y}" width="1400" height="500" fill="#4a3a30" {OUT}/><path d="M-20,{y + 120} H1370 M-20,{y + 260} H1370" stroke="#2a1e18" stroke-width="6"/>'


def devilman(x, y, s=1.0, t=0.0, mode="stand", flip=False, expr="grin", look=(1, 0)):
    """Red horned Devil with a swishing tail (rigged via human(); modes as in human())."""
    f = -1 if flip else 1
    sw = _m.sin(t * 3) * 14
    tail = (f'<g transform="translate(-40,-200)" {OUT}><path d="M0,0 Q-70,{20 + sw:.0f} -90,{-50 + sw:.0f} Q-100,{-90 + sw:.0f} -130,{-80 + sw:.0f}" fill="none" stroke-width="14"/>'
            f'<path d="M-130,{-80 + sw:.0f} l-22,-8 l10,24Z" fill="#7a1f1f"/></g>')
    body = human(0, 0, 1.0, t, mode, coat="#7a1f1f", pants="#4a1418", skin="#b83a2a", hair="#2a1014", expr=expr, look=look, horns=True)
    return f'<g transform="translate({x},{y}) scale({f * s},{s})">{tail}{body}</g>'


def bunyip(x, y, s=1.0, t=0.0, mode="swim", flip=False, look=(1, 0), rise=1.0, fur="#3a4638", fur2="#566a4e"):
    """Bunyip: a shaggy swamp beast with a long swaying neck and a dog-like head, faces RIGHT (flip=True: left).
    (x, y) = water line under the body. mode: swim (neck low, swaying) | rise (neck up) | roar (neck up, mouth open, shaking) | peek (only the head above water).
    rise 0..1 scales how far the neck stretches."""
    sn = _m.sin
    f = -1 if flip else 1
    jaw = 0.0
    if mode == "roar":
        jaw = 26 + sn(t * 9) * 8; rise = max(rise, .9)
    elif mode == "swim":
        rise = min(rise, .45)
    elif mode == "peek":
        rise = 0.0
    L = 60 + 90 * rise
    a1 = -6 + sn(t * 1.1) * 7 + (sn(t * 14) * 2 if mode == "roar" else 0)
    a2 = 22 + sn(t * 1.3 + 1) * 9
    a3 = 30 + sn(t * 1.5 + 2) * 8 - (14 if mode == "roar" else 0)
    blink = 0.12 if (t % 3.2) < .12 else 1.0
    lx, ly = look
    head = (f'<g transform="rotate({-a3 + 20:.1f})">'
            f'<path d="M-30,-38 L-52,-84 L-8,-52Z M10,-44 L14,-92 L40,-48Z" fill="{fur}" stroke-width="5"/>'
            f'<path d="M-6,34 Q-52,64 -40,10 Q-70,-20 -30,-44 Q10,-62 52,-34 Q120,-30 128,-2 Q124,14 60,22 Q30,46 -6,34Z" fill="{fur2}" stroke-width="6"/>'
            f'<path d="M-30,-40 q-10,22 -4,40 M-6,-52 q-6,22 0,40 M-48,-4 q-12,16 -8,32" fill="none" stroke="#0d0f15" stroke-width="4"/>'
            f'<g transform="translate(46,16) rotate({jaw:.1f})"><path d="M0,0 Q70,4 84,-6 Q80,18 40,24 Q10,26 0,18Z" fill="{fur}" stroke-width="5"/>'
            + ('<path d="M20,0 l6,-14 l8,14 M50,0 l5,-12 l7,12" fill="#fff" stroke-width="3"/>' if jaw > 4 else '') + '</g>'
            f'<ellipse cx="62" cy="-14" rx="13" ry="{13 * blink:.1f}" fill="#ffe28a" stroke-width="4"/>'
            f'<circle cx="{66 + lx * 3:.1f}" cy="{-14 + ly * 3:.1f}" r="{4 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>'
            f'<ellipse cx="118" cy="-8" rx="9" ry="6" fill="#0d0f15" stroke="none"/></g>')
    neck = (f'<g transform="rotate({a1:.1f})"><path d="M-38,0 L-26,{-L} L26,{-L} L40,0Z" fill="{fur}" stroke-width="6"/>'
            f'<g transform="translate(0,{-L}) rotate({a2:.1f})"><circle cx="0" cy="0" r="30" fill="{fur}" stroke-width="6"/><path d="M-26,0 L-18,{-L * .8:.0f} L18,{-L * .8:.0f} L26,0Z" fill="{fur}" stroke-width="6"/>'
            f'<g transform="translate(0,{-L * .8:.0f}) rotate({a3 * .4:.1f})">{head}</g></g></g>')
    body = (f'<path d="M-190,10 Q-170,-120 -40,-130 Q80,-140 190,10Z" fill="{fur}" stroke-width="6"/>'
            f'<path d="M-130,-30 q10,-40 30,-60 M-60,-40 q10,-40 30,-70 M20,-40 q10,-40 30,-70 M90,-30 q10,-30 28,-50" fill="none" stroke="{fur2}" stroke-width="10" stroke-linecap="round"/>')
    inner = (neck if mode == "peek" else body + f'<g transform="translate(70,-110)">{neck}</g>')
    rip = "".join(f'<ellipse cx="{k * 90 + sn(t * 1.5 + k) * 12:.0f}" cy="{14 + abs(k) * 2}" rx="{150 - abs(k) * 20}" ry="14" fill="none" stroke="#9ec0d8" stroke-width="5" opacity=".55"/>' for k in (-1, 0, 1))
    return f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{sn(t * 1.2) * 4:.1f})">{inner}</g>{rip}</g>'


# ---------------------------------------------------------------- rigs for the 2026-11-20 stories (kelpie, ghost train, lightning bird)
def kelpie(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), coat="#2c3446", mane="#1f7a72", eyec="#8ff0ff", water=None):
    """Kelpie: a wet black water-horse with a weed mane, faces RIGHT (flip=True: left), hooves at (x, y).
    mode: stand (breathing, ear flicks, tail swish) | walk | gallop | rear (up on hind legs, pawing) | peek (only head and neck above the water line at y).
    water: if given (e.g. 1.0) draws ripples around the water line."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.15 if (t % 4.1) < .12 else 1.0
    ph = t * (4.2 if mode == "walk" else 10.5 if mode == "gallop" else 0)
    bob = 0.0; rot = 0.0; amp = 0.0; kn = 0.0; hr = sn(t * 1.1) * 4; open_ = 0.0
    fa = [0.0, 0.0]; fk = [0.0, 0.0]; ha = [0.0, 0.0]; hk = [0.0, 0.0]
    if mode in ("walk", "gallop"):
        amp = 24 if mode == "walk" else 48
        kn = 38 if mode == "walk" else 70
        fa = [sn(ph) * amp, -sn(ph) * amp]; ha = [-sn(ph + .5) * amp, sn(ph + .5) * amp]
        fk = [max(0, sn(ph + 1.4)) * kn, max(0, -sn(ph + 1.4)) * kn]; hk = [max(0, sn(ph + 1.9)) * kn, max(0, -sn(ph + 1.9)) * kn]
        bob = -abs(sn(ph)) * (8 if mode == "walk" else 22); rot = sn(ph) * (1 if mode == "walk" else 3); hr += 6 + sn(ph * 2) * (2 if mode == "walk" else 5)
    elif mode == "rear":
        rot = 38 + sn(t * 3) * 3; fa = [-50 + sn(t * 6) * 18, -70 + sn(t * 6 + 1) * 18]; fk = [90, 70]; hr = -6 + sn(t * 4) * 4; open_ = 14 + sn(t * 8) * 6
    else:
        bob = sn(t * 1.7) * 3
    sw = sn(t * (3 if mode in ("stand", "peek") else 7))
    ear = sn(t * 0.8) * 8 + (sn(t * 17) * 10 if (t % 5) < .4 else 0)

    def leg(hx, hy, a, k, near):
        c = coat if near else "#1c2230"
        return (f'<g transform="translate({hx},{hy}) rotate({a:.1f})"><path d="M-26,-6 L26,-6 L18,124 L-18,124Z" fill="{c}"/>'
                f'<g transform="translate(0,120) rotate({-k:.1f})"><path d="M-18,0 L18,0 L13,112 L-13,112Z" fill="{c}"/>'
                f'<path d="M-17,106 h34 l5,18 h-44Z" fill="#0f1218"/></g></g>')

    seaweed = "".join(
        f'<path d="M{128 + k * 17},{-396 - k * 20} q{20 + sn(t * 2.2 + k) * 14:.0f},{-8 + k} {34 + sn(t * 2.6 + k * 1.3) * 12:.0f},{16 + k * 4} q{-12 + sn(t * 2 + k) * 8:.0f},{14} {-6},{44 + k * 3}" '
        f'fill="none" stroke="{mane}" stroke-width="{12 - k}" stroke-linecap="round"/>' for k in range(6))
    tail = (f'<path d="M-170,-350 Q{-250 + sw * 22:.0f},-330 {-262 + sw * 30:.0f},-190 Q{-250 + sw * 30:.0f},-90 {-214 + sw * 36:.0f},-40 Q{-216 + sw * 20:.0f},-170 -150,-290Z" fill="{mane}"/>'
            f'<path d="M{-240 + sw * 28:.0f},-120 q-6,24 4,46" fill="none" stroke="#9ee6f0" stroke-width="5" opacity=".7"/>')
    eye = (f'<ellipse cx="62" cy="-12" rx="12" ry="{12 * blink:.1f}" fill="{eyec}" stroke-width="4"/>'
           f'<circle cx="{64 + look[0] * 3:.1f}" cy="{-12 + look[1] * 3:.1f}" r="{4.5 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>')
    head = (f'<g transform="rotate({hr:.1f})"><path d="M-14,-30 L-24,-86 L14,-42Z" fill="{coat}" transform="rotate({ear:.1f} -10 -34)" stroke-width="5"/>'
            f'<path d="M-30,-14 Q-30,-52 14,-56 Q70,-52 120,-4 Q150,20 138,44 Q124,62 96,58 Q40,60 -4,38 Q-30,26 -30,-14Z" fill="{coat}"/>'
            f'<path d="M64,36 L132,40 Q140,50 126,60 Q96,66 62,52Z" fill="#161b27" transform="rotate({open_ * .8:.1f} 60 40)" stroke-width="5"/>'
            f'<path d="M-30,-14 Q-52,6 -44,40 Q-14,30 -4,0Z" fill="{mane}" stroke-width="4"/>' + eye +
            f'<ellipse cx="128" cy="20" rx="7" ry="9" fill="#0d0f15" stroke="none"/>'
            + ('<path d="M92,50 l4,12 l5,-12 M112,50 l4,10 l4,-10" fill="#f4f4ea" stroke-width="3"/>' if open_ > 8 else '') + '</g>')
    neck = (f'<path d="M96,-386 Q150,-470 176,-566 L252,-540 Q238,-440 214,-352Z" fill="{coat}"/>' + seaweed
            + f'<g transform="translate(232,-552)">{head}</g>')
    body = (f'<path d="M-180,-300 Q-196,-396 -70,-392 Q60,-384 160,-402 Q226,-392 214,-300 Q204,-214 110,-204 Q0,-192 -110,-204 Q-190,-214 -180,-300Z" fill="{coat}"/>'
            f'<path d="M-150,-300 q60,-60 120,-10 M60,-330 q40,-20 90,0" fill="none" stroke="#4a5570" stroke-width="6" opacity=".7"/>')
    if mode == "peek":
        out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(-170,330) scale(1)">{neck}</g></g>'
        return out + (_ripples(x, y, s, t) if water else "")
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f}) rotate({-rot:.1f} -120 0)">'
    out += leg(-120, -232, ha[1], hk[1], False) + leg(130, -228, fa[1], fk[1], False) + tail + body + neck
    out += leg(-90, -236, ha[0], hk[0], True) + leg(160, -226, fa[0], fk[0], True)
    return out + '</g></g>' + (_ripples(x, y, s, t) if water else "")


def _ripples(x, y, s, t):
    return "".join(f'<ellipse cx="{x + k * 150 * s + _m.sin(t * 1.5 + k) * 10:.0f}" cy="{y + 8 + abs(k) * 6}" rx="{(240 - abs(k) * 50) * s:.0f}" ry="{20 * s:.0f}" fill="none" stroke="#a8d4e4" stroke-width="5" opacity=".6"/>' for k in (-1, 0, 1))


def steam_engine(x, y, s=1.0, t=0.0, speed=1.0, flip=False, ghost=0.0, flag=True):
    """Old steam locomotive (side view, faces RIGHT, flip=True: left), wheels on the rails at (x, y). Rolling wheels, working rods, smoke puffs.
    ghost 0..1 makes it pale and see-through with a cold glow. flag draws black funeral drapes."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 6.0 * speed
    body_c = "#2a2c38" if not ghost else "#6f7f95"
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} opacity="{1 - ghost * .35:.2f}">'
    for k in range(7):
        age = (t * .9 + k * .5) % 3.5
        o += f'<circle cx="{190 + age * 110:.0f}" cy="{-470 - age * 120:.0f}" r="{34 + age * 22:.0f}" fill="#c9d2de" opacity="{max(0, .6 - age * .17):.2f}" stroke="none"/>'
    o += (f'<rect x="-330" y="-110" width="640" height="26" fill="#14161c"/>'
          f'<path d="M-330,-96 L-410,-60 L-410,-20 L-330,-40Z" fill="#14161c"/>'
          f'<rect x="-310" y="-380" width="260" height="280" fill="{body_c}"/><path d="M-330,-380 h300 v-30 h-300Z" fill="#14161c"/>'
          f'<rect x="-270" y="-340" width="90" height="100" fill="{"#d8f0ff" if ghost else "#f3c555"}"/>'
          f'<rect x="-50" y="-330" width="360" height="230" rx="30" fill="{body_c}"/><path d="M-50,-330 q180,-40 360,0" fill="none"/>'
          f'<rect x="250" y="-460" width="64" height="150" fill="#14161c"/><path d="M230,-470 h104 l-20,-34 h-64Z" fill="#14161c"/>'
          f'<rect x="60" y="-400" width="80" height="80" rx="40" fill="#8a8f9a"/><path d="M310,-250 L400,-120 L310,-110Z" fill="#14161c"/>'
          f'<circle cx="326" cy="-286" r="26" fill="{"#e8f6ff" if ghost else "#f3e08a"}"/>')
    if ghost:
        o += f'<circle cx="326" cy="-286" r="{90 + sn(t * 3) * 8:.0f}" fill="#bfe8ff" opacity=".25" stroke="none"/>'
    for wx, wr in ((-210, 78), (-60, 78), (90, 78), (240, 78)):
        a = ph * 57.3
        o += (f'<g transform="translate({wx},{-wr + 4})"><circle r="{wr}" fill="#1b1d26"/><circle r="{wr - 16}" fill="#3a3d4a" stroke-width="4"/>'
              f'<g transform="rotate({a:.0f})">' + "".join(f'<path d="M0,0 L{(wr - 12) * _m.cos(i * 1.047):.0f},{(wr - 12) * sn(i * 1.047):.0f}" stroke-width="6"/>' for i in range(6)) + '</g></g>')
    rod = sn(ph) * 34
    o += f'<rect x="{-215 + rod:.0f}" y="-98" width="300" height="18" fill="#8a8f9a"/><circle cx="{-210 + 34 * _m.cos(ph) * 0:.0f}" cy="-74" r="10" fill="#8a8f9a"/>'
    if flag:
        o += ('<path d="M-300,-300 q40,60 90,10 q40,60 90,10" fill="none" stroke="#08090d" stroke-width="22"/>'
              f'<path d="M300,-330 q{10 + sn(t * 3) * 6:.0f},50 40,60 l-20,60Z" fill="#08090d"/>')
    return o + '</g>'


def impundulu(x, y, s=1.0, t=0.0, mode="perch", flip=False, look=(1, 0), spark=0.0, body_c="#1d2230", belly="#e8e8f0"):
    """Impundulu, the lightning bird: a huge black-and-white bird with a crest, faces RIGHT (flip=True: left). (x, y) = feet (perch) or body centre (fly/glide).
    mode: perch (wings folded, head turning, preening) | fly (strong wing beats) | glide (wings spread) | screech (perched, beak wide open, wings half spread).
    spark 0..1 adds crackling lightning around the claws and wing tips."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.15 if (t % 3.3) < .12 else 1.0
    lx, ly = look
    flying = mode in ("fly", "glide")
    if mode == "fly":
        wa = sn(t * 5.5) * 55 - 5; wb = sn(t * 5.5 - 1.0) * 40 + 10; bob = sn(t * 5.5 + 1.2) * 18; tilt = sn(t * 5.5) * 3
    elif mode == "glide":
        wa = -8 + sn(t * 1.3) * 5; wb = 6 + sn(t * 1.6) * 5; bob = sn(t * 1.2) * 8; tilt = -3
    elif mode == "screech":
        wa = 62 + sn(t * 9) * 5; wb = 20; bob = sn(t * 8) * 3; tilt = 0
    else:
        wa = wb = 0; bob = sn(t * 1.5) * 2; tilt = 0
    beak_open = 18 + sn(t * 10) * 6 if mode == "screech" else (4 if mode == "perch" and (t % 6) < .5 else 0)
    hr = sn(t * 0.9) * 6 + (14 if (mode == "perch" and 3 < (t % 8) < 5) else 0)

    def wing(near):
        c = body_c if near else "#141824"
        ang = -wa if near else -wa * .92
        return (f'<g transform="translate({-10 if near else 0},-215) rotate({ang:.1f})"><g transform="scale(-1,-1)">'
                f'<path d="M-40,0 Q-70,150 -30,250 L40,300 L60,230 L100,310 L120,230 L160,290 L150,150 Q130,50 60,0Z" fill="{c}"/>'
                f'<g transform="translate(20,240) rotate({-wb:.1f})"><path d="M-50,0 Q-60,120 -20,200 L30,250 L46,190 L80,260 L96,180 L132,230 L120,90 Q100,20 50,0Z" fill="{"#f1f1f6" if near else "#c9c9d6"}"/></g></g></g>')

    def tailf():
        return (f'<g transform="translate(-170,-170) rotate({18 + sn(t * 1.6) * 4 - (tilt * 2):.1f})"><path d="M0,-20 L-190,-30 L-170,-6 L-200,12 L-168,26 L-186,50 L0,34Z" fill="#141824"/>'
                f'<path d="M-90,-26 L-120,-26 M-90,10 L-130,12" stroke="#f1f1f6" stroke-width="10"/></g>')

    head = (f'<g transform="translate(150,-290) rotate({hr:.1f})"><path d="M-30,-40 Q-44,-96 -80,-124 Q-30,-112 0,-64 Q20,-118 4,-150 Q40,-120 38,-56Z" fill="#a8222a" stroke-width="5"/>'
            f'<path d="M-40,40 Q-52,-20 -10,-50 Q40,-64 70,-30 L92,0 L50,12 Q30,50 -10,52Z" fill="{body_c}"/><path d="M-6,44 Q20,56 46,18 L56,6 Q30,40 -6,44Z" fill="{belly}" stroke-width="4"/>'
            f'<g transform="rotate({-beak_open * .5:.1f} 60 0)"><path d="M54,-20 Q120,-36 156,12 Q116,6 56,4Z" fill="#e8c46a" stroke-width="5"/></g>'
            f'<g transform="rotate({beak_open:.1f} 60 4)"><path d="M54,4 Q110,10 140,34 Q96,36 52,24Z" fill="#d2a850" stroke-width="5"/></g>'
            f'<ellipse cx="32" cy="-12" rx="12" ry="{12 * blink:.1f}" fill="#ffe36a" stroke-width="4"/><circle cx="{34 + lx * 3:.1f}" cy="{-12 + ly * 3:.1f}" r="{4.5 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/></g>')
    neck = f'<path d="M80,-210 Q150,-250 170,-330 L214,-320 Q210,-230 130,-150Z" fill="{body_c}"/>' + head
    body = (f'<path d="M-190,-170 Q-190,-290 -40,-300 Q110,-300 170,-230 Q190,-150 100,-100 Q-20,-70 -140,-110 Q-190,-130 -190,-170Z" fill="{body_c}"/>'
            f'<path d="M20,-150 Q110,-170 150,-210 Q180,-150 100,-104 Q50,-90 10,-110Z" fill="{belly}" stroke-width="4"/>')
    legs = ""
    if not flying:
        legs = (f'<path d="M10,-110 L-8,-24 M-8,-24 l-34,22 M-8,-24 l4,32 M-8,-24 l34,20" fill="none" stroke="#0d0f15" stroke-width="22"/>'
                f'<path d="M10,-110 L-8,-24 M-8,-24 l-34,22 M-8,-24 l4,32 M-8,-24 l34,20" fill="none" stroke="#7a6a5a" stroke-width="10" stroke-linecap="round"/>')
    else:
        legs = '<path d="M20,-104 L50,-30 l-30,20 M50,-30 l26,18" fill="none" stroke="#7a6a5a" stroke-width="12" stroke-linecap="round"/>'
    folded = ('' if (flying or mode == "screech") else
              f'<path d="M-170,-230 Q-40,-300 120,-210 Q40,-130 -120,-150Z" fill="#141824"/><path d="M-100,-210 Q10,-240 80,-196" fill="none" stroke="#f1f1f6" stroke-width="8"/>')
    sp = ""
    if spark > 0:
        r = random.Random(int(t * 12) % 50)
        for k in range(5):
            bx, by = r.choice((-20, 40, 70)) if not flying else r.randint(-200, 200), (-24 if not flying else r.randint(-420, -100))
            pts = f'M{bx},{by} ' + " ".join(f'l{r.randint(-40, 40)},{r.randint(-50, -10)}' for _ in range(4))
            sp += f'<path d="{pts}" fill="none" stroke="#f4fbff" stroke-width="6" stroke-linecap="round"/><path d="{pts}" fill="none" stroke="#8fd0ff" stroke-width="14" opacity=".4"/>'
        sp = f'<g opacity="{spark:.2f}">{sp}</g>'
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f}) rotate({tilt:.1f})">'
    if flying:
        o += wing(False) + legs + tailf() + body + neck + wing(True)
    else:
        o += tailf() + (wing(False) if mode == "screech" else "") + legs + body + folded + (wing(True) if mode == "screech" else "") + neck
    return o + sp + '</g></g>'


# ---------------------------------------------------------------- Krampus rig (horned goat-legged beast, chains, birch switches)
def krampus(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), fur="#2b211e", fur2="#4a382f", roar=None):
    """Rigged, animated Krampus (Alpine winter beast), faces RIGHT (flip=True: left), feet at (x, y), ~600 units tall.
    mode: stand (breathing, head turning, swinging chains) | walk (heavy stomping) | roar (arms up, mouth wide) | reach (arm stretched forward).
    roar: mouth opening 0-1 (None = automatic)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 4.2 if mode == "walk" else 0
    bob = sn(t * 1.6) * 3; lean = 6; la = ra = 0.0; lk = rk = 0.0
    a1, e1, a2, e2 = 10 + sn(t * 1.5) * 4, -20, -8 - sn(t * 1.5) * 4, -26   # near arm (chains), far arm (switches)
    hr = sn(t * .8) * 5 + look[0] * 4
    mo = 0.12 + 0.08 * sn(t * 2.1)
    if mode == "walk":
        la, ra = sn(ph) * 22, -sn(ph) * 22
        lk, rk = max(0, sn(ph + 1.2)) * 26, max(0, sn(ph + 1.2 + _m.pi)) * 26
        bob = -abs(sn(ph)) * 14; lean = 12
        a1, a2 = -sn(ph) * 24 + 10, sn(ph) * 24 - 8
    elif mode == "roar":
        bob = sn(t * 9) * 3; lean = -8; a1, e1, a2, e2 = -140 + sn(t * 8) * 6, -20, 140 - sn(t * 8) * 6, 20; hr = -8 + sn(t * 9) * 3; mo = 0.9
    elif mode == "reach":
        a1, e1 = -85 + sn(t * 3) * 4, -10; lean = 14; hr = 6
    if roar is not None:
        mo = roar
    blink = 0.15 if (t % 3.4) < .12 else 1.0
    chain_sw = sn(t * 2.3) * 8

    def leg(a, k):
        return (f'<g transform="rotate({-20 + a:.1f})"><path d="M-30,-8 Q-48,70 -26,136 L28,136 Q46,60 30,-8Z" fill="{fur}"/>'
                f'<path d="M-34,40 l10,10 l-8,10 M30,40 l-10,10 l8,10" fill="none" stroke="{fur2}" stroke-width="5"/>'
                f'<g transform="translate(0,132) rotate({58 + k:.1f})"><path d="M-20,-6 L-26,112 L20,112 L24,-6Z" fill="{fur}"/>'
                f'<g transform="translate(0,108) rotate({-38 - a * .5:.1f})"><path d="M-22,0 L-28,38 L-34,70 L26,70 L22,0Z" fill="#17110f"/></g></g></g>')

    def arm(a, e, kind):
        g = (f'<g transform="rotate({a:.1f})"><path d="M-26,-12 Q-40,60 -24,130 L24,130 Q40,60 26,-12Z" fill="{fur}"/>'
             f'<path d="M-28,30 l12,10 l-12,10 M-26,80 l12,10 l-12,10" fill="none" stroke="{fur2}" stroke-width="5"/>'
             f'<g transform="translate(0,126) rotate({e:.1f})"><path d="M-22,-6 Q-30,60 -16,128 L20,128 Q32,60 22,-6Z" fill="{fur}"/>'
             f'<circle cx="0" cy="132" r="22" fill="{fur}"/><path d="M-18,146 l-6,26 M0,152 l0,28 M18,146 l6,26" stroke="#e8dcc4" stroke-width="7" stroke-linecap="round" fill="none"/>'
             f'<rect x="-27" y="96" width="54" height="14" rx="5" fill="#6a6a74"/>')
        if kind == "chain":
            g += (f'<g transform="translate(0,136) rotate({chain_sw - a * .4:.1f})"><path d="M0,0 q-6,40 4,80 q10,40 -6,90 q-10,30 4,60" fill="none" stroke="#0d0f15" stroke-width="16"/>'
                  f'<path d="M0,0 q-6,40 4,80 q10,40 -6,90 q-10,30 4,60" fill="none" stroke="#9aa0ae" stroke-width="7" stroke-dasharray="14 7"/>'
                  f'<circle cx="4" cy="230" r="16" fill="#d9b24a"/></g>')
        elif kind == "switch":
            g += ('<g transform="translate(0,140) rotate(-18)">' + "".join(
                f'<path d="M0,0 L{-24 + i * 12},-190 " stroke="#7a5a34" stroke-width="5" fill="none"/>' for i in range(5))
                + '<rect x="-16" y="-14" width="32" height="26" rx="6" fill="#b89a5a"/></g>')
        return g + '</g></g>'

    eyec = "#ffcf3a"
    head = (f'<g transform="rotate({hr:.1f})">'
            f'<path d="M-30,-70 Q-60,-150 -20,-200 Q-26,-130 0,-96Z M16,-80 Q10,-190 70,-226 Q40,-150 56,-96Z" fill="#d8cdb0" stroke-width="5"/>'   # horns
            f'<path d="M-40,-30 q-40,-10 -62,-44 q40,-2 70,24Z" fill="{fur}"/>'                                                              # ear
            f'<circle cx="0" cy="-30" r="60" fill="{fur}"/>'
            f'<path d="M20,-60 Q96,-70 120,-20 Q130,30 112,{40 + 36 * mo:.0f} L20,{40 + 36 * mo:.0f}Z" fill="{fur}"/>'
            f'<path d="M20,{22 + 6 * mo:.0f} L116,{20 + 6 * mo:.0f} L108,{34 + 56 * mo:.0f} Q60,{52 + 56 * mo:.0f} 18,{46 + 56 * mo:.0f}Z" fill="#2a0f12" stroke-width="4"/>'
            f'<path d="M70,{36 + 20 * mo:.0f} q16,{50 + 40 * mo:.0f} -6,{80 + 40 * mo:.0f} q-22,-14 -30,-{60 - 30 * mo:.0f}Z" fill="#c4323c" stroke-width="4"/>'
            + "".join(f'<path d="M{34 + i * 17},{20 + 6 * mo:.0f} l7,16 l7,-16Z" fill="#f4efe2" stroke-width="2"/>' for i in range(5))
            + f'<ellipse cx="38" cy="-44" rx="13" ry="{11 * blink:.1f}" fill="{eyec}" stroke-width="4"/>'
              f'<circle cx="{40 + look[0] * 3:.1f}" cy="{-44 + look[1] * 3:.1f}" r="{4.5 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>'
              f'<path d="M20,-62 l36,12" stroke-width="6" fill="none"/>'
              f'<circle cx="112" cy="-12" r="5" fill="#0d0f15" stroke="none"/></g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f})">'
    o += f'<g transform="translate(-10,-262)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(-40,-290) rotate({-10 + sn(t * 2.4) * 8:.1f})"><path d="M0,0 Q-70,10 -110,-50 Q-80,-4 0,-26Z" fill="{fur}"/></g>'   # tail
    o += f'<g transform="translate(-6,-280) rotate({lean:.1f})">'
    o += f'<g transform="translate(40,-210)">{arm(a2, e2, "switch")}</g>'
    o += (f'<path d="M-62,0 Q-100,-120 -40,-232 Q40,-290 116,-200 Q132,-100 66,0Z" fill="{fur}"/>'
          f'<path d="M-20,-30 Q30,-60 80,-30 Q96,-130 40,-200 Q-30,-160 -20,-30Z" fill="{fur2}" stroke="none"/>'
          f'<path d="M-94,-90 l-26,-12 l22,-14 l-20,-18 l28,-6 M-70,-180 l-22,-16 l28,-4" fill="none" stroke="{fur2}" stroke-width="6"/>'
          f'<rect x="-52" y="-24" width="116" height="16" rx="6" fill="#6a5438"/>')
    o += f'<g transform="translate(96,-236)">{head}</g>'
    o += f'<g transform="translate(60,-216)">{arm(a1, e1, "chain")}</g></g>'
    o += f'<g transform="translate(26,-262)">{leg(la, lk)}</g>'
    return o + '</g></g>'


# ---------------------------------------------------------------- knocker rig (small mine goblin with candle hat and pick)
def knocker(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), skin="#7e9a6a", coat="#5a4630", hat="#3a2c22", glowc="#ffd36a"):
    """Rigged, animated Tommyknocker (mine spirit), ~250 units tall, faces RIGHT (flip=True: left), feet at (x, y).
    mode: stand (breathing, looking about) | knock (swings the pick at the wall in front of it) | walk | wave | peek (hides behind its own feet line: only head and hat, sinks and rises)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 6 if mode == "walk" else 0
    bob = sn(t * 2.0) * 2; la = ra = 0.0; lk = rk = 0.0
    a1, e1, a2, e2 = 8, -12, -8, -12; hr = sn(t * 1.1) * 4 + look[0] * 5
    if mode == "walk":
        la, ra = sn(ph) * 28, -sn(ph) * 28; lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 4.4)) * 30
        bob = -abs(sn(ph)) * 7; a1, a2 = -sn(ph) * 26, sn(ph) * 26
    elif mode == "knock":
        sw = sn(t * 7.0)
        a1, e1 = -110 + sw * 38, -20 + sw * 40; bob = -abs(sw) * 3; hr = 6
    elif mode == "wave":
        a1, e1 = -150 + sn(t * 7) * 14, 18 + sn(t * 7) * 20
    blink = 0.15 if (t % 3.1) < .12 else 1.0
    dy = 0.0
    if mode == "peek":
        dy = 70 + sn(t * 1.3) * 22 - 40

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><path d="M-12,0 L-14,40 L12,40 L12,0Z" fill="{coat}"/><g transform="translate(0,38) rotate({k:.1f})">'
                f'<path d="M-12,0 L-13,34 L11,34 L12,0Z" fill="{coat}"/><path d="M-14,30 Q-14,48 0,48 Q26,48 28,38 Q22,30 12,30Z" fill="#241a14"/></g></g>')

    def arm(a, e, pick):
        g = (f'<g transform="rotate({a:.1f})"><path d="M-10,0 L-12,46 L12,46 L10,0Z" fill="{coat}"/><g transform="translate(0,44) rotate({e:.1f})">'
             f'<path d="M-9,0 L-11,40 L11,40 L9,0Z" fill="{skin}"/><circle cx="0" cy="44" r="12" fill="{skin}"/>')
        if pick:
            g += ('<g transform="translate(0,44) rotate(-12)"><rect x="-5" y="-20" width="10" height="120" rx="4" fill="#6a4a2a"/>'
                  '<path d="M-60,-24 Q0,-52 62,-24 L56,-12 Q0,-36 -54,-12Z" fill="#8a909c"/></g>')
        return g + '</g></g>'

    head = (f'<g transform="rotate({hr:.1f})"><path d="M-30,-14 l-28,-14 l8,22 l24,6Z M30,-14 l28,-14 l-8,22 l-24,6Z" fill="{skin}"/>'
            f'<ellipse cx="0" cy="-20" rx="36" ry="34" fill="{skin}"/>'
            f'<path d="M-30,0 Q-26,52 0,58 Q26,52 30,0 Q0,22 -30,0Z" fill="#cfc8b4"/>'
            f'<path d="M4,-18 Q34,-12 36,12 Q20,18 8,6Z" fill="{skin}"/>'
            f'<ellipse cx="-12" cy="-28" rx="8" ry="{8 * blink:.1f}" fill="#fff" stroke-width="3"/><ellipse cx="14" cy="-28" rx="8" ry="{8 * blink:.1f}" fill="#fff" stroke-width="3"/>'
            f'<circle cx="{-12 + look[0] * 3:.1f}" cy="{-28 + look[1] * 2:.1f}" r="{3 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>'
            f'<circle cx="{14 + look[0] * 3:.1f}" cy="{-28 + look[1] * 2:.1f}" r="{3 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>'
            f'<path d="M-6,22 q8,8 16,0" fill="none" stroke-width="3.5"/>'
            f'<path d="M-40,-44 Q0,-92 40,-44Z" fill="{hat}"/><rect x="-46" y="-50" width="92" height="12" rx="5" fill="{hat}"/>'
            f'<rect x="-8" y="-80" width="16" height="22" fill="#e8dcc4" stroke-width="3"/>'
            f'<path d="M0,-84 q-9,-12 0,-26 q9,14 0,26Z" fill="{glowc}" stroke-width="3"/></g>')
    gl = glow(0, -110, 140, glowc, 0.35)
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob + dy:.1f})">'
    o += f'<g transform="translate(-12,-88)">{leg(ra, rk)}</g><g transform="translate(-30,-130)">{arm(a2, e2, False)}</g>'
    o += f'<path d="M-32,-84 Q-36,-150 -22,-178 Q0,-190 24,-176 Q40,-150 34,-84Z" fill="{coat}"/><path d="M-30,-110 H32" stroke="#241a14" stroke-width="8"/>'
    o += f'<g transform="translate(8,-88)">{leg(la, lk)}</g><g transform="translate(0,-186)">{head}</g><g transform="translate(24,-136)">{arm(a1, e1, mode == "knock")}</g>'
    return o + '</g></g>' + f'<g transform="translate({x},{y - 190 * s + dy * s}) scale({s})">{gl}</g>'


# ---------------------------------------------------------------- heavy coffin (prop that can rattle, tilt and slide)
def coffin(x, y, s=1.0, t=0.0, mode="still", angle=0.0, flip=False, lead="#59606e", trim="#c9a24a"):
    """Old lead-lined coffin, ~150 wide x 480 long when upright-lying; base-centre at (x, y), drawn lying along the x axis (length ~520, height ~150).
    mode: still | shake (rattling) | rock (slow heavy rocking) ; angle = extra tilt in degrees."""
    sn = _m.sin
    f = -1 if flip else 1
    sh = sn(t * 31) * 2.5 if mode == "shake" else 0
    rk = sn(t * 1.7) * 6 if mode == "rock" else 0
    jx = sn(t * 47) * 5 if mode == "shake" else 0
    o = f'<g transform="translate({x + jx:.1f},{y}) scale({f * s},{s}) rotate({angle + sh + rk:.1f})" {OUT}>'
    o += (f'<path d="M-260,-120 L-200,-150 L200,-150 L260,-120 L230,0 L-230,0Z" fill="{lead}"/>'
          f'<path d="M-200,-150 L-170,-110 L170,-110 L200,-150" fill="#6e7684" stroke-width="4"/>'
          f'<path d="M-230,0 L-250,-90 M230,0 L250,-90" stroke-width="3" fill="none" opacity=".5"/>'
          f'<path d="M-30,-60 h60 M0,-90 v60" stroke="{trim}" stroke-width="12" stroke-linecap="round"/>'
          + "".join(f'<circle cx="{cx}" cy="-70" r="10" fill="{trim}" stroke-width="3"/>' for cx in (-170, -100, 100, 170)))
    return o + '</g>'


# ---------------------------------------------------------------- rigs for the 2026-11-22 stories (ghost bride, tikbalang, death worm)
def bride(x, y, s=1.0, t=0.0, mode="stand", flip=False, expr="calm", look=(1, 0), alpha=0.8, headturn=0.0):
    """Pale ghost bride in a long white gown (rigged via human(); modes as in human()), floats and trails mist.
    headturn 0..1 twists the head sideways (uncanny)."""
    sn = _m.sin
    fl = sn(t * 1.3) * 10
    body = human(0, 0, 1.0, t, "stand" if mode == "glide" else mode, coat="#e6ecf4", pants="#e6ecf4", skin="#d6dee8", hair="#1c1a24", expr=expr, look=look, longhair=True)
    sway = sn(t * 1.6) * 8
    skirt = (f'<path d="M-62,-190 Q-120,-60 {-150 + sway:.0f},0 Q{-60 + sway:.0f},26 0,10 Q{60 + sway:.0f},26 {150 + sway:.0f},0 Q120,-60 62,-190Z" fill="#e6ecf4" {OUT}/>'
             f'<path d="M-40,-150 Q{-50 + sway:.0f},-60 {-70 + sway:.0f},0 M40,-150 Q{50 + sway:.0f},-60 {70 + sway:.0f},0 M0,-160 V10" fill="none" stroke="#9aa6b8" stroke-width="4"/>')
    veil = f'<path d="M-46,-430 Q{-110 - sway:.0f},-330 {-120 - sway * 2:.0f},-190 Q-60,-260 -30,-330Z" fill="#cfd8e6" opacity=".6" stroke-width="3" {OUT}/>'
    mist = "".join(f'<ellipse cx="{mx + sn(t * 1.2 + mx) * 16:.0f}" cy="{12 + k * 6}" rx="{150 - k * 25}" ry="20" fill="#c8d4e0" opacity=".4" stroke="none"/>' for k, mx in enumerate((-30, 20, 0)))
    f = -1 if flip else 1
    tw = f'<g transform="translate(0,-402) rotate({headturn * 70:.0f}) translate(0,402)">' if headturn else '<g>'
    return (f'<g transform="translate({x},{y - 30 - fl:.1f}) scale({f * s},{s})"><g transform="translate(0,{fl + 30:.1f})">{mist}</g><g opacity="{alpha}">'
            f'{body}{skirt}{veil}</g></g>')


def tikbalang(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), fur="#5a4634", mane="#1c1410", eyec="#ffcf5a", neigh=0.0):
    """Tikbalang: very tall, thin dark creature with a horse head and long limbs (rigged via human(), stretched).
    mode as in human() (stand / walk / scared / point / reach). neigh 0..1 opens the mouth and tosses the head."""
    sn = _m.sin
    f = -1 if flip else 1
    ST = 1.3
    body = human(0, 0, 1.0, t, mode, coat=fur, pants="#241c15", skin=fur, hair=mane, look=look)
    bob = -abs(sn(t * 5)) * 10 if mode == "walk" else -abs(sn(t * 9)) * 18 if mode == "run" else sn(t * 1.8) * 3
    lean = 4 if mode == "walk" else 12 if mode == "run" else 0
    hy = -402 * ST + bob * ST
    sway = sn(t * 1.1) * 6 + neigh * (sn(t * 9) * 8 - 10)
    blink = 0.12 if (t % 3.5) < .12 else 1.0
    lx, ly = look
    jaw = neigh * 22 + (3 if mode == "stand" else 0) * (sn(t * 2) + 1)
    head = (f'<g transform="translate({lean * 3:.0f},{hy:.1f}) rotate({sway:.1f})">'
            f'<path d="M-60,-50 Q-96,-70 -88,-150 Q-60,-110 -40,-92Z M60,-50 Q96,-70 88,-150 Q60,-110 40,-92Z" fill="{fur}"/>'
            f'<path d="M-30,-150 Q-70,-100 -62,-20 Q-40,40 -20,52 Q-10,100 0,106 Q10,100 20,52 Q40,40 62,-20 Q70,-100 30,-150 Q0,-170 -30,-150Z" fill="{fur}"/>'
            f'<path d="M-20,-152 Q-70,-190 -30,-230 Q-20,-190 0,-176 Q20,-190 30,-230 Q70,-190 20,-152Z M0,-176 Q-6,-100 -4,-20" fill="{mane}"/>'
            f'<path d="M-30,52 Q-24,90 -14,96 Q0,106 14,96 Q24,90 30,52Z" fill="#4a3a2c" stroke-width="5"/>'
            f'<ellipse cx="-9" cy="76" rx="5" ry="8" fill="#0d0f15" stroke="none"/><ellipse cx="9" cy="76" rx="5" ry="8" fill="#0d0f15" stroke="none"/>'
            f'<g transform="translate(0,{jaw:.1f})"><path d="M-22,96 Q0,{120 + jaw:.0f} 22,96 Q0,100 -22,96Z" fill="#2a1014" stroke-width="4"/></g>'
            + "".join(f'<ellipse cx="{ex}" cy="-34" rx="17" ry="{17 * blink:.1f}" fill="{eyec}" stroke-width="4"/><circle cx="{ex + lx * 5:.1f}" cy="{-34 + ly * 3:.1f}" r="{6 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>' for ex in (-30, 30))
            + '</g>')
    # human head is hidden by painting over it with a neck + the horse head
    neck = f'<path d="M-30,{-340 * ST:.0f} L-26,{hy:.0f} L26,{hy:.0f} L30,{-340 * ST:.0f}Z" fill="{fur}"/>'
    return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="scale(1,{ST})">{body}</g>{neck}{head}</g>')


def deathworm(x, y, s=1.0, t=0.0, mode="rise", flip=False, look=(1, 0), rise=1.0, col="#b23a22", col2="#d8663a", spit=0.0, zap=0.0, n=15):
    """Mongolian death worm: a blood-red segmented worm without eyes, coming out of a sand mound at (x, y).
    mode: lurk (only a small hump with ripples) | rise (swaying upright, mouth gaping) | lunge (head bent forward, mouth wide) | spit (head back, spraying yellow venom).
    rise 0..1 = how much of the body is out. spit/zap 0..1 draw yellow venom droplets / a blue-white shock bolt towards the facing side."""
    sn = _m.sin
    f = -1 if flip else 1
    if mode == "lurk":
        rise = min(rise, .22)
    seg = 36
    segs = []
    px, py = 0.0, 0.0
    N = max(2, int(n * rise + 1))
    bend = {"rise": 0.0, "lunge": 1.0, "spit": -.6, "lurk": 0.0}[mode]
    ang = -90.0
    for i in range(N):
        k = i / max(1, N - 1)
        ang += sn(t * 2.2 + i * .55) * (7 + 10 * k) + bend * (10 * k if k > .45 else 0)
        px += _m.cos(_m.radians(ang)) * seg
        py += _m.sin(_m.radians(ang)) * seg
        segs.append((px, py, ang))
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    o += '<ellipse cx="0" cy="6" rx="210" ry="38" fill="#c4a15e"/><ellipse cx="0" cy="-4" rx="150" ry="26" fill="#d8b872" stroke-width="5"/>'
    for i in range(N - 1, -1, -1):
        sx, sy, a = segs[i]
        r = 54 - 20 * (i / max(1, N)) + (4 if i == N - 1 else 0)
        o += f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{r:.1f}" fill="{col if i % 2 == 0 else col2}"/>'
    if mode != "lurk":
        hx, hy, ha = segs[-1]
        gape = 26 + sn(t * 8) * 6 + (18 if mode in ("lunge", "spit") else 0)
        o += (f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({ha + 90:.1f})"><path d="M-62,6 Q-66,-66 0,-72 Q66,-66 62,6Z" fill="{col}"/>'
              f'<ellipse cx="0" cy="-14" rx="{40 + gape * .25:.0f}" ry="{gape + 10:.0f}" fill="#2a0a10" stroke-width="5"/>'
              + "".join(f'<path d="M{-34 + j * 17},{-14 - (gape + 6)} l7,16 l7,-16Z" fill="#f4eed8" stroke-width="3"/>' for j in range(5))
              + "".join(f'<path d="M{-34 + j * 17},{-14 + (gape + 6)} l7,-16 l7,16Z" fill="#f4eed8" stroke-width="3"/>' for j in range(5))
              + '<ellipse cx="0" cy="-14" rx="18" ry="12" fill="#6a1a22" stroke="none"/></g>')
        if spit > 0:
            for j in range(10):
                u = ((t * 1.7 + j * .13) % 1.0)
                dx = hx + 80 + u * 520 * spit
                dy = hy - 40 + (-1 + 2 * u) * 120 * u + u * u * 260 + (j % 3) * 14
                o += f'<circle cx="{dx:.0f}" cy="{dy:.0f}" r="{16 - 10 * u:.0f}" fill="#e8d84a" stroke-width="3"/>'
        if zap > 0:
            pts = " ".join(f"{hx + 60 + k * 70:.0f},{hy - 20 + (28 if k % 2 else -28) * sn(t * 30 + k):.0f}" for k in range(8))
            o += f'<polyline points="{pts}" fill="none" stroke="#bfe8ff" stroke-width="10"/><polyline points="{pts}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
    grains = "".join(f'<circle cx="{(j - 3) * 55 + sn(t * 3 + j) * 10:.0f}" cy="{-10 - ((t * 60 + j * 20) % 70):.0f}" r="5" fill="#d8b872" stroke="none" opacity=".8"/>' for j in range(7))
    return o + grains + '</g>'


def dunes(y=1700, col="#6a5238", seed=3, hi=170, step=420, x0=-60, x1=1420):
    r = random.Random(seed)
    pts = f"M{x0},2400 L{x0},{y} "
    x = x0
    while x < x1:
        pts += f"Q{x + step / 2:.0f},{y - r.randint(hi // 2, hi):.0f} {x + step:.0f},{y + r.randint(-30, 30)} "
        x += step
    return f'<path d="{pts}L{x1 + step},2400Z" fill="{col}" {OUT}/>'


def tent(x, y, s=1.0, col="#7a6a50", lit=True):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-260,0 L0,-300 L260,0Z" fill="{col}"/>'
            f'<path d="M-70,0 L0,-170 L70,0Z" fill="{"#f3c555" if lit else "#17141a"}"/><path d="M0,-300 V-340" stroke-width="8"/></g>')


def campfire(x, y, s=1.0, t=0.0):
    fl = "".join(f'<path d="M{dx},0 Q{dx - 26},{-60 - h + _m.sin(t * 9 + dx) * 12:.0f} {dx},{-120 - h + _m.sin(t * 11 + dx) * 14:.0f} Q{dx + 26},{-60 - h} {dx},0Z" fill="{c}" stroke-width="4"/>' for dx, h, c in ((-24, 0, "#d8561f"), (22, 20, "#e88a2a"), (0, 40, "#f3c555")))
    return f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-70,10 L70,-10 M-70,-10 L70,10" stroke="#4a3322" stroke-width="22" stroke-linecap="round"/>{fl}</g>'


def bed(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-300" y="-140" width="600" height="110" rx="16" fill="#8a3a3a"/>'
            f'<rect x="-300" y="-30" width="600" height="30" fill="#3a2a22"/><rect x="-300" y="-260" width="70" height="260" fill="#3a2a22"/><rect x="-250" y="-200" width="130" height="60" rx="22" fill="#d8d2c0"/></g>')


def farmhouse(x, y, s=1.0, lit="#f3c555", wall="#8a7a66", roof="#3a2c28", snow_=True):
    d = (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-260" y="-300" width="520" height="300" fill="{wall}"/>'
         f'<path d="M-300,-290 L0,-470 L300,-290Z" fill="{roof}"/>'
         f'<rect x="-190" y="-220" width="90" height="100" fill="{lit}"/><rect x="100" y="-220" width="90" height="100" fill="{lit}"/>'
         f'<rect x="-40" y="-170" width="80" height="170" fill="#3a2a22"/><rect x="150" y="-460" width="50" height="110" fill="#5a4a46"/>')
    if snow_:
        d += '<path d="M-300,-290 L0,-470 L300,-290 L260,-286 L0,-436 L-260,-286Z" fill="#e8eef6" stroke-width="4"/>'
    return d + '</g>'


def bench_court(y=1500):
    return (f'<rect x="-20" y="{y}" width="1400" height="900" fill="#5a3f2c" {OUT}/><rect x="300" y="{y - 300}" width="750" height="320" fill="#6b4a32" {OUT}/>'
            f'<rect x="270" y="{y - 330}" width="810" height="50" fill="#4a3322" {OUT}/><rect x="-20" y="{y - 700}" width="1400" height="700" fill="#2a2430"/>'
            f'<path d="M0,{y} H1350" stroke="#0d0f15" stroke-width="8"/>')


# ---------------------------------------------------------------- 2026-11-23 rigs: Wampus Cat, steamer (Baychimo), banshee
def _cathead(t, fur, fur2, eyec, look, scream, blink, rot=0.0):
    """Front-view cat face centred at (0,0), ~120 wide. scream 0..1 opens the mouth."""
    lx, ly = look
    eyes = "".join(
        f'<path d="M{ex - 17},-6 Q{ex},{-24 * blink - 4:.1f} {ex + 17},-6 Q{ex},{12 * blink - 2:.1f} {ex - 17},-6Z" fill="{eyec}" stroke-width="4"/>'
        f'<rect x="{ex + lx * 4 - 2.5:.1f}" y="{-6 - 11 * blink + ly * 2:.1f}" width="5" height="{22 * blink:.1f}" rx="2" fill="#0d0f15" stroke="none"/>' for ex in (-26, 26))
    mouth = (f'<path d="M-22,28 Q0,{34 + scream * 40:.0f} 22,28 Q0,{26 + scream * 14:.0f} -22,28Z" fill="#2a1014" stroke-width="4"/>'
             + (f'<path d="M-14,30 l4,{10 + scream * 8:.0f} l5,-9 M14,30 l-4,{10 + scream * 8:.0f} l-5,-9" fill="#f4f4ea" stroke-width="3"/>' if scream > .2 else ''))
    return (f'<g transform="rotate({rot:.1f})"><path d="M-54,-30 L-72,-104 L-16,-58Z M54,-30 L72,-104 L16,-58Z" fill="{fur}"/>'
            f'<path d="M-48,-40 L-60,-86 L-28,-58Z M48,-40 L60,-86 L28,-58Z" fill="#c07a74" stroke="none"/>'
            f'<path d="M-64,0 Q-70,40 -40,56 Q0,70 40,56 Q70,40 64,0 Q60,-54 0,-58 Q-60,-54 -64,0Z" fill="{fur}"/>'
            f'<path d="M-14,-56 v22 M0,-58 v26 M14,-56 v22 M-60,-6 l22,6 M60,-6 l-22,6" stroke="{fur2}" stroke-width="7" fill="none"/>'
            + eyes + '<path d="M-8,14 L8,14 L0,24Z" fill="#c07a74" stroke-width="3"/>' + mouth +
            '<path d="M-34,24 l-58,-8 M-34,30 l-58,6 M34,24 l58,-8 M34,30 l58,6" stroke="#e6e0d0" stroke-width="3" fill="none"/></g>')


def wampus(x, y, s=1.0, t=0.0, mode="prowl", flip=False, look=(1, 0), fur="#8a6a3a", fur2="#5a4226", eyec="#ffe04a", scream=0.0):
    """Wampus Cat: half woman, half cougar with glowing yellow eyes. Feet at (x, y).
    mode: prowl (four-legged walk, faces RIGHT) | crouch (low, tail twitching) | run |
          upright (stands on hind legs like a woman, tall; claws out, sways) | upwalk (walks upright) | rear (upright, arms spread, screaming)
    scream 0..1 opens the mouth."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.15 if (t % 4.3) < .12 else 1.0
    if mode in ("upright", "upwalk", "rear"):
        hm = {"upright": "stand", "upwalk": "walk", "rear": "scared"}[mode]
        body = human(0, 0, 1.0, t, hm, coat=fur, pants=fur2, skin=fur, hair=fur2, look=look)
        sw = sn(t * 2.2) * 26
        tail = (f'<path d="M-10,-180 Q-140,-170 {-190 + sw:.0f},-250 Q{-230 + sw:.0f},-330 {-190 + sw * 1.4:.0f},-380 Q{-160 + sw:.0f},-310 {-120 + sw * .6:.0f},-250 Q-70,-200 10,-150Z" fill="{fur}" {OUT}/>'
                f'<path d="M{-196 + sw:.0f},-290 q22,-8 30,6 M{-200 + sw:.0f},-340 q20,-8 28,6" stroke="{fur2}" stroke-width="9" fill="none"/>')
        bob = (-abs(sn(t * 5)) * 10 if hm == "walk" else sn(t * 1.8) * 3)
        claws = "".join(f'<path d="M{cx},{cy} l{dx},30" stroke="#f4f4ea" stroke-width="5" stroke-linecap="round" fill="none"/>' for cx, cy, dx in ((0, 0, 0),))
        head = f'<g transform="translate(0,{-410 + bob:.1f}) scale(1.05)">{_cathead(t, fur, fur2, eyec, look, scream, blink, sn(t * 1.1) * 4)}</g>'
        dress = (f'<path d="M-60,-186 Q-96,-80 -112,-8 L112,-8 Q96,-80 60,-186Z" fill="#6a5a46" {OUT}/>'
                 f'<path d="M-90,-40 q10,10 20,0 M-30,-20 q10,10 20,0 M40,-30 q10,10 20,0" stroke="#0d0f15" stroke-width="4" fill="none"/>')
        neck = f'<rect x="-22" y="-430" width="44" height="60" fill="{fur}" stroke="none"/>'
        return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>{tail}{body}{dress}{neck}{head}</g>')
    # quadruped, faces right
    ph = t * (5.0 if mode == "prowl" else 11.0 if mode == "run" else 0)
    low = 70 if mode == "crouch" else 0
    amp = 26 if mode == "prowl" else 52 if mode == "run" else 0
    kn = 30 if mode == "prowl" else 60 if mode == "run" else 0
    bob = -abs(sn(ph)) * (6 if mode == "prowl" else 22) if amp else sn(t * 1.6) * 3
    wig = sn(t * 3.4) * 20 if mode == "crouch" else sn(t * 2.1) * 14
    def leg(hx, hy, a, k, near):
        c = fur if near else fur2
        return (f'<g transform="translate({hx},{hy}) rotate({a:.1f})"><path d="M-26,-6 L26,-6 L16,92 L-14,92Z" fill="{c}"/>'
                f'<g transform="translate(0,88) rotate({-k:.1f})"><path d="M-14,0 L16,0 L11,{86 - low * .5:.0f} L-11,{86 - low * .5:.0f}Z" fill="{c}"/>'
                f'<ellipse cx="6" cy="{88 - low * .5:.0f}" rx="26" ry="12" fill="{c}"/><path d="M20,{90 - low * .5:.0f} l8,6 M14,{94 - low * .5:.0f} l7,6" stroke="#f4f4ea" stroke-width="3" fill="none"/></g></g>')
    hy = -214 + low
    legs_far = leg(-120, hy, sn(ph + .6) * amp, max(0, sn(ph + 2)) * kn, False) + leg(120, hy, -sn(ph + .6) * amp, max(0, sn(ph + 3.5)) * kn, False)
    legs_near = leg(-100, hy, -sn(ph) * amp, max(0, sn(ph + 1.4)) * kn, True) + leg(140, hy, sn(ph) * amp, max(0, sn(ph + 2.8)) * kn, True)
    tail = (f'<path d="M-170,{hy - 30} Q{-290 + wig:.0f},{hy - 20} {-300 + wig:.0f},{hy - 150} Q{-300 + wig:.0f},{hy - 220} {-250 + wig:.0f},{hy - 240} Q{-260 + wig:.0f},{hy - 170} {-230 + wig:.0f},{hy - 110} Q{-210 + wig:.0f},{hy - 40} -150,{hy + 14}Z" fill="{fur}"/>')
    body = (f'<path d="M-200,{hy - 10} Q-210,{hy - 100} -80,{hy - 106} Q40,{hy - 116} 150,{hy - 100} Q222,{hy - 80} 214,{hy - 10} Q190,{hy + 50} 60,{hy + 46} Q-100,{hy + 54} -200,{hy - 10}Z" fill="{fur}"/>'
            f'<path d="M-130,{hy - 100} l16,50 M-60,{hy - 106} l12,60 M20,{hy - 110} l10,60 M100,{hy - 104} l8,56" stroke="{fur2}" stroke-width="12" fill="none"/>')
    neck = f'<path d="M120,{hy - 90} Q200,{hy - 130} 240,{hy - 110} L250,{hy - 10} Q190,{hy + 10} 140,{hy + 30}Z" fill="{fur}"/>'
    head = f'<g transform="translate(262,{hy - 70 + sn(t * 1.3) * 3:.1f})">{_cathead(t, fur, fur2, eyec, look, scream, blink, 8 + sn(t * 1.2) * 3)}</g>'
    ans = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f})">{tail}{legs_far}{body}{neck}{legs_near}{head}</g></g>'
    return ans


def icefield(y=1700, seed=5, col="#d8e4f0", shade="#9fb4cc", n=7):
    """Jagged Arctic pack ice from y down to the bottom."""
    r = random.Random(seed)
    d = f"M-20,2420 L-20,{y} "
    xx = -20
    while xx < 1400:
        d += f"L{xx + r.randint(40, 90)},{y - r.randint(20, 70)} L{xx + r.randint(110, 170)},{y + r.randint(-10, 20)} "
        xx += 170
    out = f'<path d="{d}L1400,2420Z" fill="{col}" {OUT}/>'
    for _ in range(n):
        px, py = r.randint(0, 1250), r.randint(y + 60, 2360)
        out += f'<path d="M{px},{py} l{r.randint(50, 110)},{r.randint(-20, 10)} l{r.randint(30, 80)},{r.randint(10, 40)}" fill="none" stroke="{shade}" stroke-width="6"/>'
    return out


def steamer(x, y, s=1.0, t=0.0, flip=False, roll=1.0, smoke=0.0, lights=False, tilt=0.0, alpha=1.0):
    """Old cargo steamer (the Baychimo), side view, ~760 wide, ~520 tall, waterline/ice at (x, y). Rolls gently; flag flutters;
    smoke 0..1 draws a funnel plume; lights=True lights the windows (ghostly)."""
    sn = _m.sin
    f = -1 if flip else 1
    rl = sn(t * .8) * 2.2 * roll + tilt
    fl = sn(t * 4) * 10
    win = "#f3c555" if lights else "#1a2030"
    sm = ""
    for k in range(5 if smoke else 0):
        u = (t * .35 + k * .2) % 1.0
        sm += f'<circle cx="{-60 + u * 160 + sn(t + k) * 12:.0f}" cy="{-470 - u * 260:.0f}" r="{34 + u * 70:.0f}" fill="#6f7a8c" opacity="{(1 - u) * .55 * smoke:.2f}" stroke="none"/>'
    g = f'<g opacity="{alpha}" transform="translate({x},{y}) scale({f * s},{s}) rotate({rl:.2f} 0 0)" {OUT}>'
    g += sm
    g += '<rect x="170" y="-440" width="14" height="260" fill="#3a2b1f"/><rect x="-250" y="-420" width="14" height="240" fill="#3a2b1f"/>'
    g += f'<path d="M184,-436 q{50 + fl * .5:.0f},{-12 + fl * .3:.0f} {100 + fl:.0f},0 l-20,12 l12,14 l-92,2Z" fill="#8c2a2a" stroke-width="4"/>'
    g += '<path d="M-236,-420 L-390,-170 M-236,-420 L-60,-200 M184,-436 L330,-190 M184,-436 L40,-200" stroke="#0d0f15" stroke-width="3" fill="none"/>'
    g += '<path d="M-380,-190 L400,-190 L330,10 L-330,10 Q-400,-60 -380,-190Z" fill="#1c2230"/><path d="M-372,-130 H388 L378,-100 H-366Z" fill="#8c2a2a" stroke-width="4"/>'
    g += '<rect x="-210" y="-300" width="300" height="112" fill="#d8d4c4"/><rect x="-170" y="-380" width="190" height="82" fill="#d8d4c4"/>'
    g += f'<rect x="-150" y="-360" width="46" height="40" fill="{win}" stroke-width="4"/><rect x="-92" y="-360" width="46" height="40" fill="{win}" stroke-width="4"/><rect x="-34" y="-360" width="46" height="40" fill="{win}" stroke-width="4"/>'
    g += "".join(f'<circle cx="{wx}" cy="-244" r="20" fill="{win}" stroke-width="4"/>' for wx in (-160, -90, -20, 50))
    g += '<rect x="90" y="-420" width="86" height="240" fill="#14161b"/><rect x="90" y="-360" width="86" height="34" fill="#d8863a" stroke-width="4"/>'
    g += '<path d="M-212,-300 H92 M-172,-380 H22" stroke="#0d0f15" stroke-width="4"/><path d="M-380,-190 L400,-190" stroke="#0d0f15" stroke-width="8"/>'
    g += '<path d="M-368,-190 v-50 M-300,-190 v-50 M300,-190 v-50 M360,-190 v-50 M-370,-240 H-210 M270,-240 H394" stroke="#0d0f15" stroke-width="5" fill="none"/>'
    return g + '</g>'


def shipwheel(x, y, s=1.0, t=0.0, spin=1.0, col="#6a4a2c"):
    """Wooden ship's wheel that turns by itself; centre at (x, y)."""
    a = t * 40 * spin
    sp = "".join(f'<g transform="rotate({k * 45})"><rect x="-9" y="-190" width="18" height="380" rx="8" fill="{col}"/><rect x="-16" y="-214" width="32" height="46" rx="10" fill="{col}"/>'
                 f'<rect x="-16" y="168" width="32" height="46" rx="10" fill="{col}"/></g>' for k in range(4))
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><g transform="rotate({a:.1f})"><circle r="150" fill="none" stroke="{col}" stroke-width="30"/>'
            f'<circle r="150" fill="none" stroke="#0d0f15" stroke-width="3"/>{sp}<circle r="40" fill="#8a6a3c"/></g></g>')


def banshee(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(1, 0), alpha=0.92, gown="#c4ced8", hair="#aeb4c0", wail=0.0, face_only=False):
    """Banshee: pale woman in a long gown, wild long grey hair, red-rimmed eyes. Hem at (x, y), ~480 tall, no legs.
    mode: float (drifts, arms hang, hair streams) | wail (head thrown back, arms spread, mouth open) | comb (sits/hovers, one arm combing her hair) | reach.
    wail 0..1 opens the mouth. face_only draws just the head centred at (x, y)."""
    sn = _m.sin
    f = -1 if flip else 1
    hov = -26 - sn(t * 1.4) * 14
    blink = 0.15 if (t % 4.0) < .13 else 1.0
    if mode == "wail":
        wail = max(wail, .6 + .4 * sn(t * 6)); la, lb, ra, rb = 140 + sn(t * 3) * 8, 10, -140 - sn(t * 3.3) * 8, -10; hr = -10 + sn(t * 5) * 3
    elif mode == "comb":
        la, lb, ra, rb = 150 + sn(t * 5) * 10, -70 + sn(t * 5) * 14, -8, -6; hr = 6 + sn(t * 1.2) * 3
    elif mode == "reach":
        la, lb, ra, rb = 8, -6, -98 + sn(t * 2.5) * 6, 4; hr = 4
    else:
        la, lb, ra, rb = 14 + sn(t * 1.5) * 6, -10, -14 - sn(t * 1.4) * 6, -10; hr = sn(t * .9) * 5 + look[0] * 4
    # hair: long wavy strands behind the head
    strands = ""
    for k in range(7):
        ox = (k - 3) * 15; L = 330 + (k % 3) * 40
        w = sn(t * 1.8 + k * .9) * 24
        strands += (f'<path d="M{ox},-30 Q{ox * 2.4 + w:.0f},{L * .35:.0f} {ox * 2 + w * 1.5:.0f},{L:.0f} Q{ox * 1.2 + w * .5:.0f},{L * .5:.0f} {ox * .5 + 10},-20Z" fill="{hair}" stroke-width="4"/>')
    def head():
        ey = "".join(f'<ellipse cx="{ex}" cy="-6" rx="12" ry="{11 * blink:.1f}" fill="#fff" stroke="#b02a2a" stroke-width="5"/>'
                     f'<circle cx="{ex + look[0] * 3:.1f}" cy="{-6 + look[1] * 2:.1f}" r="3.5" fill="#0d0f15" stroke="none"/>' for ex in (-19, 19))
        mo = (f'<ellipse cx="0" cy="{24 + wail * 6:.0f}" rx="{10 + wail * 12:.0f}" ry="{4 + wail * 24:.0f}" fill="#2a1014" stroke-width="4"/>')
        return (f'<g transform="rotate({hr:.1f})"><g transform="translate(0,-30)">{strands}</g>'
                f'<ellipse cx="0" cy="0" rx="48" ry="58" fill="#dfe6ee"/>'
                f'<path d="M-50,-10 Q-56,-70 0,-72 Q56,-70 50,-10 Q40,-46 0,-44 Q-40,-46 -50,-10Z" fill="{hair}" stroke-width="4"/>'
                + ey + '<path d="M-30,-24 l16,6 M30,-24 l-16,6" stroke-width="4" fill="none"/>' + mo + '</g>')
    if face_only:
        return f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>{head()}</g>'

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-16,-6 Q-34,60 -22,120 L22,120 Q36,60 16,-6Z" fill="{gown}"/>'
                f'<g transform="translate(0,116) rotate({e:.1f})"><path d="M-20,0 Q-34,50 -26,100 L26,100 Q34,50 20,0Z" fill="{gown}"/>'
                f'<circle cx="0" cy="104" r="14" fill="#dfe6ee"/><path d="M-8,112 l-4,26 M0,114 l0,30 M8,112 l5,26" stroke="#dfe6ee" stroke-width="6" stroke-linecap="round" fill="none"/>'
                + ('<g transform="translate(0,120)"><rect x="-26" y="0" width="52" height="16" rx="4" fill="#e8dcc0"/>' + ''.join(f'<path d="M{-22 + i * 9},16 v18" stroke="#e8dcc0" stroke-width="4"/>' for i in range(6)) + '</g>' if mode == "comb" and a > 100 else '')
                + '</g></g>')
    w1, w2, w3 = sn(t * 2.2) * 22, sn(t * 2.2 + 1.8) * 26, sn(t * 2.2 + 3.4) * 22
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g opacity="{alpha}" transform="translate(0,{hov:.1f})">'
    out += (f'<path d="M-62,-330 Q-150,-130 {-176 + w1:.0f},6 L{-110 + w1:.0f},-26 L{-56 + w2:.0f},30 L{-4 + w2:.0f},-20 L{54 + w3:.0f},34 L{108 + w3:.0f},-22 L{180 + w3:.0f},6 Q150,-130 62,-330Z" fill="{gown}"/>'
            f'<path d="M-24,-280 Q-40,-140 {-48 + w1:.0f},-20 M26,-280 Q42,-140 {50 + w3:.0f},-20" fill="none" stroke="#8d98a8" stroke-width="4" opacity=".7"/>')
    out += f'<g transform="translate(-52,-306)">{arm(la, lb)}</g>'
    out += f'<path d="M-58,-250 Q-66,-320 -40,-346 Q0,-360 40,-346 Q66,-320 58,-250Z" fill="{gown}"/>'
    out += f'<g transform="translate(0,-396)">{head()}</g>'
    out += f'<g transform="translate(52,-306)">{arm(ra, rb)}</g>'
    return out + '</g></g>'


def nainrouge(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), skin="#b03a2e", skin2="#7a221e", grin=0.0):
    """Nain Rouge: little red dwarf with pointed ears, glowing eyes, wolfish fur and hooves. Feet at (x, y), ~300 tall.
    mode: stand (sways, rubs hands) | walk (waddle) | dance (hops, arms up) | point (right arm points, laughs). grin 0..1 opens the mouth."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 6
    bob = 0.0; la = ra = 0.0
    al, el, ar, er = -40 + sn(t * 6) * 12, 80, 40 - sn(t * 6.3) * 12, -80
    sway = sn(t * 2) * 3
    if mode == "walk":
        la, ra = sn(ph) * 30, -sn(ph) * 30; bob = -abs(sn(ph)) * 10; sway = sn(ph) * 5
        al, el, ar, er = -sn(ph) * 35, -20, sn(ph) * 35, 20
    elif mode == "dance":
        ph = t * 8
        la, ra = sn(ph) * 35, -sn(ph) * 35; bob = -abs(sn(ph)) * 32; sway = sn(ph) * 8
        al, el, ar, er = 140 + sn(ph) * 25, 30, -140 - sn(ph + 1) * 25, -30; grin = max(grin, .8)
    elif mode == "point":
        al, el, ar, er = 20, 20, -88 + sn(t * 3) * 4, 0; grin = max(grin, .5 + .4 * sn(t * 7)); sway = sn(t * 6) * 3
    blink = 0.2 if (t % 3.3) < .12 else 1.0
    hr = sn(t * 1.1) * 4 + look[0] * 5

    def leg(a):
        return (f'<g transform="translate(0,-100) rotate({a:.1f})"><path d="M-20,0 Q-26,50 -16,92 L18,92 Q26,50 20,0Z" fill="{skin2}"/>'
                f'<path d="M-22,88 L24,88 L28,108 L-24,108Z" fill="#1d1416"/></g>')

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-12,0 Q-18,36 -10,66 L12,66 Q18,36 12,0Z" fill="{skin}"/>'
                f'<g transform="translate(0,62) rotate({e:.1f})"><path d="M-11,0 Q-16,30 -9,58 L11,58 Q16,30 11,0Z" fill="{skin}"/>'
                f'<circle cx="0" cy="62" r="13" fill="{skin2}"/><path d="M-8,70 l-4,16 M0,72 l0,18 M8,70 l4,16" stroke="#1d1416" stroke-width="5" stroke-linecap="round" fill="none"/></g></g>')
    ey = "".join(f'<ellipse cx="{ex}" cy="-4" rx="12" ry="{9 * blink:.1f}" fill="#ffe04a"/><circle cx="{ex + look[0] * 3:.1f}" cy="{-4 + look[1] * 2:.1f}" r="3.5" fill="#0d0f15" stroke="none"/>' for ex in (-22, 22))
    mo = (f'<path d="M-30,24 Q0,{40 + grin * 26:.0f} 30,24 Q0,{30 + grin * 10:.0f} -30,24Z" fill="#2a0e10" stroke-width="4"/>'
          '<path d="M-22,26 l5,12 l5,-10 M4,28 l5,10 l5,-12 M16,26 l3,8" fill="#f4f0dc" stroke="none"/>')
    head = (f'<g transform="rotate({hr:.1f})"><path d="M-48,-30 L-98,-80 L-60,-4Z M48,-30 L98,-80 L60,-4Z" fill="{skin}"/>'
            f'<path d="M-54,-18 Q-60,-86 0,-92 Q60,-86 54,-18 Q56,44 0,56 Q-56,44 -54,-18Z" fill="{skin}"/>'
            f'<path d="M-44,-62 L-30,-96 L-14,-66 L0,-100 L14,-66 L30,-96 L44,-62Z" fill="{skin2}"/>'
            + ey + '<path d="M-36,-24 l22,10 M36,-24 l-22,10" stroke-width="5" fill="none"/>' + mo + '</g>')
    return (f'<g transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}><g transform="rotate({sway:.1f})">'
            f'{leg(la)}{leg(ra)}'
            f'<path d="M-46,-90 Q-62,-150 -42,-196 Q0,-216 42,-196 Q62,-150 46,-90Z" fill="{skin}"/>'
            f'<path d="M-30,-160 q10,10 0,22 M10,-170 q10,10 0,24 M26,-140 q8,8 0,18" stroke="{skin2}" stroke-width="4" fill="none"/>'
            f'<g transform="translate(-44,-186)">{arm(al, el)}</g>'
            f'<g transform="translate(0,-252)">{head}</g>'
            f'<g transform="translate(44,-186)">{arm(ar, er)}</g></g></g>')


def watcher(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), alpha=1.0, cloak="#0c0f1a", edge="#3a4668", eyes=0.0):
    """Dark Watcher: very tall silhouette in a long cloak and wide-brimmed hat. Feet at (x, y), ~620 tall.
    mode: stand (cloak sways, head turns slowly) | walk (strides) | turn (head turns to face you) | wave (one arm raised). eyes 0..1 = glowing eyes."""
    sn = _m.sin
    f = -1 if flip else 1
    sw = sn(t * 1.1) * 6
    hr = sn(t * .6) * 8 + look[0] * 6
    la = ra = 0.0; bob = 0.0
    al, ar = 6 + sn(t * 1.2) * 3, -6 - sn(t * 1.2) * 3
    if mode == "walk":
        ph = t * 3.2; la, ra = sn(ph) * 24, -sn(ph) * 24; bob = -abs(sn(ph)) * 8; al, ar = -sn(ph) * 14, sn(ph) * 14; sw = sn(ph) * 8
    elif mode == "turn":
        hr = 0; eyes = max(eyes, .8)
    elif mode == "wave":
        ar = -150 + sn(t * 5) * 14
    leg = lambda a: f'<g transform="translate(0,-200) rotate({a:.1f})"><path d="M-20,0 L-16,196 L24,196 L20,0Z" fill="{cloak}"/></g>'
    face = ""
    if eyes > 0:
        face = f'<ellipse cx="-16" cy="-6" rx="9" ry="6" fill="#fff6c0"/><ellipse cx="16" cy="-6" rx="9" ry="6" fill="#fff6c0"/>' + glow(0, -6, 60, "#fff6c0", .3 * eyes)
    head = (f'<g transform="rotate({hr:.1f})"><ellipse cx="0" cy="0" rx="42" ry="50" fill="{cloak}"/>{face}'
            f'<ellipse cx="0" cy="-40" rx="110" ry="20" fill="{cloak}"/><path d="M-52,-42 Q-48,-120 0,-124 Q48,-120 52,-42Z" fill="{cloak}"/></g>')
    arm = lambda a: f'<g transform="rotate({a:.1f})"><path d="M-14,0 Q-26,120 -16,250 L16,250 Q26,120 14,0Z" fill="{cloak}"/></g>'
    return (f'<g opacity="{alpha:.2f}" transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" stroke="{edge}" stroke-width="5">'
            f'{leg(la)}{leg(ra)}'
            f'<path d="M-62,-520 Q-92,-250 {-118 + sw:.0f},-30 L{118 + sw:.0f},-30 Q92,-250 62,-520Z" fill="{cloak}"/>'
            f'<g transform="translate(-58,-500)">{arm(al)}</g><g transform="translate(58,-500)">{arm(ar)}</g>'
            f'<g transform="translate(0,-560)">{head}</g></g>')


# ---------------------------------------------------------------- 2026-11-25 rigs: Bigfoot, cobra, jiangshi + scenery
def bigfoot(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), fur="#3b2a22", fur2="#5a4034", roar=0.0):
    """Bigfoot: tall hunched ape-man, long arms. Feet at (x, y), ~560 tall.
    mode: stand (breathes, arms sway, looks around) | walk | run | throw (winds up and hurls rocks) | roar (arms up, beats chest). roar 0..1 opens the mouth."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * (4.0 if mode == "walk" else 8.5)
    bob = lean = 0.0; la = ra = 0.0
    al, el, ar, er = 6 + sn(t * 1.3) * 3, 6, -6 - sn(t * 1.3) * 3, -6
    hr = sn(t * .8) * 4 + look[0] * 5
    rock = False
    if mode in ("walk", "run"):
        amp = 22 if mode == "walk" else 36
        la, ra = sn(ph) * amp, -sn(ph) * amp
        bob = -abs(sn(ph)) * (10 if mode == "walk" else 22); lean = 3 if mode == "walk" else 13
        al, ar = -sn(ph) * amp * 1.2, sn(ph) * amp * 1.2
        er, el = (-8, 8) if mode == "walk" else (-60, 60)
    elif mode == "throw":
        p = (t * 1.1) % 1.0
        rock = p < .62
        if p < .62:
            k = p / .62; ar = -60 - 110 * k; er = -20 - 40 * k; lean = -6 * k
        else:
            k = (p - .62) / .38; ar = -170 + 150 * k; er = -60 + 55 * k; lean = -6 + 18 * k
        al, el = 25 + sn(t * 3) * 4, 10
    elif mode == "roar":
        roar = max(roar, .7 + .3 * sn(t * 9)); beat = sn(t * 11) * 14
        al, el, ar, er = 120 + beat, 70, -120 - beat, -70; bob = -abs(sn(t * 5.5)) * 8
    blink = 0.15 if (t % 4.1) < .12 else 1.0
    fx, fy = look

    def leg(a):
        return (f'<g transform="translate(0,-232) rotate({a:.1f})"><path d="M-36,0 Q-46,110 -34,226 L34,226 Q48,110 36,0Z" fill="{fur}"/>'
                f'<path d="M-34,216 Q-44,248 -10,248 Q50,248 58,234 Q52,214 34,214Z" fill="{fur2}"/></g>')

    def arm(a, e, item=False):
        g = (f'<g transform="rotate({a:.1f})"><path d="M-27,-6 Q-36,90 -25,172 L25,172 Q36,90 27,-6Z" fill="{fur}"/>'
             f'<path d="M-30,60 l-12,18 l16,-4 M28,90 l12,18 l-16,-4" fill="none" stroke="{fur2}" stroke-width="5"/>'
             f'<g transform="translate(0,166) rotate({e:.1f})"><path d="M-23,-4 Q-30,84 -19,158 L19,158 Q30,84 23,-4Z" fill="{fur}"/>'
             f'<circle cx="0" cy="166" r="27" fill="{fur2}"/>')
        if item:
            g += '<g transform="translate(0,176)"><path d="M-30,-6 L-10,-30 L24,-24 L34,6 L10,26 L-22,20Z" fill="#8a8d94" stroke-width="5"/></g>'
        return g + '</g></g>'
    mo = (f'<path d="M-22,34 Q0,{40 + roar * 26:.0f} 22,34 Q0,{34 + roar * 4:.0f} -22,34Z" fill="#240e10" stroke-width="4"/>'
          + ('<path d="M-14,36 l4,10 l5,-9 M6,36 l5,9 l4,-10" fill="#f4f0dc" stroke="none"/>' if roar > .3 else ''))
    ey = "".join(f'<ellipse cx="{ex}" cy="-10" rx="10" ry="{9 * blink:.1f}" fill="#fff" stroke-width="3"/>'
                 f'<circle cx="{ex + fx * 3:.1f}" cy="{-10 + fy * 2:.1f}" r="4" fill="#0d0f15" stroke="none"/>' for ex in (-21, 21))
    head = (f'<g transform="rotate({hr:.1f})"><path d="M-50,-10 Q-58,-84 0,-96 Q58,-84 50,-10 Q54,52 0,58 Q-54,52 -50,-10Z" fill="{fur}"/>'
            f'<path d="M-16,-96 L0,-124 L16,-96Z" fill="{fur}"/>'
            f'<ellipse cx="0" cy="14" rx="36" ry="38" fill="#7a6254" stroke-width="4"/>' + ey +
            '<path d="M-40,-26 Q0,-10 40,-26 L36,-18 Q0,-2 -36,-18Z" fill="#1d1412" stroke-width="3"/>'
            '<path d="M-8,10 l-4,8 M8,10 l4,8" stroke-width="4" fill="none"/>' + mo + '</g>')
    torso = (f'<path d="M-76,0 Q-128,-110 -104,-250 Q-60,-304 0,-304 Q60,-304 104,-250 Q128,-110 76,0Z" fill="{fur}"/>'
             f'<ellipse cx="0" cy="-130" rx="52" ry="96" fill="{fur2}" opacity=".7" stroke="none"/>'
             f'<path d="M-100,-200 l-18,18 l24,-2 M96,-150 l20,16 l-26,0 M-80,-60 l-16,20 l22,-4 M70,-40 l14,22 l-20,-6" fill="none" stroke="{fur2}" stroke-width="5"/>')
    return (f'<g transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>'
            f'{leg(la)}{leg(ra)}'
            f'<g transform="translate(0,-222) rotate({lean:.1f})"><g transform="translate(-106,-250)">{arm(al, el)}</g>'
            f'{torso}<g transform="translate(0,-292)">{head}</g><g transform="translate(106,-250)">{arm(ar, er, rock)}</g></g></g>')


def cobra(x, y, s=1.0, t=0.0, mode="sway", flip=False, look=(1, 0), col="#6a7a3a", col2="#c8b868", strike=0.0):
    """Cobra: coiled tail, rearing neck with a flared hood. Base at (x, y), ~380 tall.
    mode: sway (rears and sways, tongue flicks) | strike (lunges forward and back, hood wide) | low (near the ground)."""
    sn = _m.sin
    f = -1 if flip else 1
    if mode == "strike":
        strike = max(strike, max(0.0, sn(t * 2.4)) ** 2)
    rear = .45 if mode == "low" else 1.0
    pts = []
    for k in range(11):
        pts.append((-340 + k * 34, -sn(k * .95 + t * 1.4) * 16 - 14))
    neck = []
    N = 13
    for k in range(N + 1):
        v = k / N
        px = 12 * sn(t * 1.7 + v * 2.6) * v + strike * 300 * v * v + 8
        py = -v * 330 * rear
        neck.append((px, py))
    body = pts + neck
    d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in body)
    nd = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in neck)
    hx, hy = neck[-1]
    flick = max(0.0, sn(t * 7)) * 30
    hood = 76 * (1.0 + .18 * strike)
    tongue = (f'<path d="M0,38 l0,{14 + flick:.0f} l-8,10 M0,{52 + flick:.0f} l8,10" stroke="#c43a4a" stroke-width="4" fill="none"/>' if flick > 8 else '')
    face = (f'<ellipse cx="0" cy="0" rx="40" ry="32" fill="{col}"/>'
            + "".join(f'<ellipse cx="{ex}" cy="-6" rx="9" ry="9" fill="#ffe04a" stroke-width="3"/><ellipse cx="{ex + look[0] * 2:.1f}" cy="-6" rx="2.6" ry="8" fill="#0d0f15" stroke="none"/>' for ex in (-18, 18))
            + tongue)
    return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} fill="none">'
            f'<path d="{d}" stroke="#0d0f15" stroke-width="50" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{nd}" stroke="{col2}" stroke-width="12" stroke-linecap="round" opacity=".7"/>'
            f'<g transform="translate({hx:.0f},{hy + 20:.0f})"><ellipse cx="0" cy="40" rx="{hood:.0f}" ry="{hood * 1.05:.0f}" fill="{col}"/>'
            f'<path d="M-30,10 Q0,70 30,10" stroke="{col2}" stroke-width="10" fill="none"/><ellipse cx="0" cy="62" rx="{hood * .36:.0f}" ry="{hood * .5:.0f}" fill="{col2}" stroke="none" opacity=".6"/>'
            f'<g transform="translate(0,-26)">{face}</g></g></g>')


def jiangshi(x, y, s=1.0, t=0.0, mode="hop", flip=False, look=(1, 0), robe="#2c4a5a", trim="#b8963a", skin="#8fa58f", paper="#f0d060", speed=1.0, tilt=0.0):
    """Jiangshi (Chinese hopping corpse): stiff, pale, in an old official robe and cap, yellow paper charm on the forehead, arms straight out. Feet at (x, y), ~480 tall.
    mode: hop (hops with feet together) | stand (stiff, swaying) | sniff (hops slowly, head swings side to side, sniffing) | lean (leans forward, arms out)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 5.2 * speed
    lift = 0.0; lean = 4.0; hr = 0.0; arms = -88 + sn(t * 1.5) * 2; sway = 0.0
    if mode == "hop":
        lift = abs(sn(ph)) * 74; lean = 6 + lift / 74 * 7; arms = -88 + sn(ph * 2) * 4
    elif mode == "sniff":
        ph = t * 2.2; lift = abs(sn(ph)) * 34; hr = sn(t * 2.4) * 16 + tilt; lean = 8
    elif mode == "lean":
        lean = 16 + sn(t * 1.3) * 2; hr = sn(t * 1.9) * 6
    else:
        sway = sn(t * 1.2) * 3
    paper_sw = sn(t * 4.3 + lift * .03) * 5
    blink = 0.0
    legs = ''.join(f'<path d="M{dx - 20},-110 L{dx - 18},-26 L{dx + 22},-26 L{dx + 20},-110Z" fill="#1c1a22"/><path d="M{dx - 24},-30 Q{dx - 26},-2 {dx},-2 Q{dx + 44},-2 {dx + 46},-14 Q{dx + 40},-30 {dx + 22},-30Z" fill="#0f1016"/>' for dx in (-24, 24))
    sleeve = lambda dy, c: (f'<g transform="translate(0,{dy}) rotate({arms:.1f})"><path d="M-26,-4 Q-34,100 -22,200 L22,200 Q34,100 26,-4Z" fill="{c}"/>'
                            f'<path d="M-24,170 h48" stroke="{trim}" stroke-width="7"/><path d="M-12,196 L-14,246 L14,246 L12,196Z" fill="{skin}"/>'
                            f'<path d="M-14,240 l-3,22 M-4,246 l-1,26 M6,246 l1,26 M14,240 l4,22" stroke="#0d0f15" stroke-width="5" fill="none"/></g>')
    # head
    eyes = (f'<path d="M-30,-4 q9,7 18,0 M12,-4 q9,7 18,0" fill="none" stroke-width="5"/>'
            f'<path d="M-30,6 q10,8 20,0 M10,6 q10,8 20,0" fill="none" stroke="#5a6a5a" stroke-width="4"/>')
    head = (f'<g transform="rotate({hr:.1f})"><circle cx="0" cy="-44" r="50" fill="{skin}"/>'
            f'<g transform="translate(0,-44)">{eyes}<path d="M-14,34 q14,10 28,0" fill="#2a1a1a" stroke-width="4"/><path d="M-7,34 l2,9 l3,-8 M3,35 l3,8 l2,-7" fill="#f4f0dc" stroke="none"/></g>'
            f'<path d="M-62,-62 Q0,-94 62,-62 L56,-92 Q0,-132 -56,-92Z" fill="#14151c"/><path d="M-66,-60 Q0,-80 66,-60 L66,-50 Q0,-68 -66,-50Z" fill="{trim}"/>'
            f'<g transform="translate(0,-64) skewX({paper_sw:.1f})"><path d="M-20,0 L20,0 L18,58 L0,68 L-18,58Z" fill="{paper}" stroke-width="4"/>'
            f'<path d="M-9,12 h18 M-10,26 h20 M-7,40 h14 M0,8 v46" stroke="#b02a22" stroke-width="4" fill="none"/></g></g>')
    body = (f'<g transform="translate(0,-110) rotate({lean + sway:.1f})">'
            f'<g transform="translate(0,-170)">{sleeve(0, "#223a48")}</g>'
            f'<path d="M-66,44 L-76,-170 Q-40,-205 0,-205 Q40,-205 76,-170 L66,44Z" fill="{robe}"/>'
            f'<path d="M0,-200 V44" stroke="{trim}" stroke-width="7" fill="none"/><path d="M-66,34 H66" stroke="{trim}" stroke-width="8"/>'
            f'<rect x="-34" y="-136" width="68" height="56" fill="none" stroke="{trim}" stroke-width="6"/><path d="M-22,-124 h44 M-22,-108 h44 M-22,-92 h44" stroke="{trim}" stroke-width="3"/>'
            f'<g transform="translate(0,-190)">{sleeve(0, robe)}</g>'
            f'<rect x="-14" y="-224" width="28" height="30" fill="{skin}"/><g transform="translate(0,-196)">{head}</g></g>')
    return (f'<g transform="translate({x},{y - lift:.1f}) scale({f * s},{s})" {OUT}>{legs}{body}</g>')


def volcano(x, y, w=1100, h=900, col="#4a5470", snow_="#dce4ee"):
    return (f'<path d="M{x - w / 2},{y} L{x - w * .12},{y - h} L{x - w * .04},{y - h * .93} L{x + w * .06},{y - h * 1.0} L{x + w * .14},{y - h * .96} L{x + w / 2},{y}Z" fill="{col}" {OUT}/>'
            f'<path d="M{x - w * .12},{y - h} L{x - w * .04},{y - h * .93} L{x + w * .06},{y - h} L{x + w * .14},{y - h * .96} L{x + w * .2},{y - h * .72} L{x + w * .08},{y - h * .78} L{x - w * .02},{y - h * .7} L{x - w * .1},{y - h * .78} L{x - w * .18},{y - h * .7}Z" fill="{snow_}" {OUT}/>')


def cabin(x, y, s=1.0, lit="#f3c555", logs="#6a4a30", roof="#3a2a22", shake=0.0, t=0.0):
    sh = _m.sin(t * 40) * shake
    g = f'<g transform="translate({x + sh:.1f},{y}) scale({s})" {OUT}><rect x="-230" y="-250" width="460" height="250" fill="{logs}"/>'
    for yy in range(-210, 0, 42):
        g += f'<path d="M-230,{yy} H230" stroke="#2a1c12" stroke-width="5"/>'
    g += (f'<path d="M-270,-240 L0,-400 L270,-240Z" fill="{roof}"/><rect x="-170" y="-190" width="90" height="90" fill="{lit}"/>'
          f'<path d="M-125,-190 V-100 M-170,-145 H-80" stroke="#2a1c12" stroke-width="5"/><rect x="60" y="-180" width="90" height="180" fill="#2a1c12"/>'
          f'<rect x="130" y="-420" width="46" height="100" fill="#4a3a36"/></g>')
    return g


def pyramid(x, y, s=1.0, col="#a8946a", shade="#7a6a4a"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-420,0 L0,-420 L420,0Z" fill="{col}"/><path d="M0,-420 L420,0 L120,0Z" fill="{shade}"/></g>')


def torch(x, y, s=1.0, t=0.0):
    fl = f'<path d="M0,-6 Q-30,{-50 - _m.sin(t * 9) * 10:.0f} 0,{-110 - _m.sin(t * 11) * 12:.0f} Q30,-50 0,-6Z" fill="#e8892a" stroke-width="4"/><path d="M0,-6 Q-14,-34 0,{-66 - _m.sin(t * 13) * 8:.0f} Q14,-34 0,-6Z" fill="#f6d36a" stroke="none"/>'
    return f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-10,0 L-16,230 L16,230 L10,0Z" fill="#4a3322"/><path d="M-26,0 L26,0 L18,-18 L-18,-18Z" fill="#2a2a30"/>{fl}</g>'


def tomb_wall(y=1500, stone="#6a5a44", seed=12):
    r = random.Random(seed)
    g = f'<rect width="1350" height="2400" fill="#1c1812"/><rect x="-20" y="-20" width="1390" height="{y + 20}" fill="{stone}" {OUT}/>'
    for row in range(0, y, 130):
        off = 0 if (row // 130) % 2 == 0 else 100
        for cx in range(-100 + off, 1400, 200):
            g += f'<rect x="{cx}" y="{row}" width="200" height="130" fill="none" stroke="#2a2218" stroke-width="4" opacity=".6"/>'
    # abstract wall paintings: eyes, waves, little birds, figures (original, not real glyphs)
    for gx in range(80, 1300, 210):
        for gy in range(150, y - 150, 260):
            k = r.randint(0, 3)
            c = r.choice(["#b8452e", "#2f7a8a", "#d8b44a"])
            if k == 0:
                g += f'<path d="M{gx},{gy} q40,-34 80,0 q-40,34 -80,0Z" fill="none" stroke="{c}" stroke-width="6"/><circle cx="{gx + 40}" cy="{gy}" r="9" fill="{c}" stroke="none"/>'
            elif k == 1:
                g += f'<path d="M{gx},{gy} q20,-26 40,0 t40,0 t40,0" fill="none" stroke="{c}" stroke-width="6"/>'
            elif k == 2:
                g += f'<path d="M{gx + 20},{gy + 40} L{gx + 40},{gy - 20} L{gx + 60},{gy + 40}M{gx + 40},{gy - 20} v-26" fill="none" stroke="{c}" stroke-width="6"/><circle cx="{gx + 40}" cy="{gy - 56}" r="12" fill="{c}" stroke="none"/>'
            else:
                g += f'<rect x="{gx + 10}" y="{gy - 30}" width="60" height="60" fill="none" stroke="{c}" stroke-width="6"/><path d="M{gx + 10},{gy} h60" stroke="{c}" stroke-width="5"/>'
    return g + f'<rect x="-20" y="{y}" width="1390" height="{2420 - y}" fill="#3a3024" {OUT}/>'


def goldshrine(x, y, s=1.0, gold="#d8b43a", dark="#8a6a1e"):
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-300" y="-420" width="600" height="420" fill="{gold}"/><rect x="-300" y="-470" width="600" height="60" fill="{dark}"/>'
    for px in (-250, -90, 90, 250):
        g += f'<rect x="{px - 14}" y="-410" width="28" height="400" fill="{dark}"/>'
    g += f'<path d="M-200,-300 q50,-40 100,0 q-50,40 -100,0Z M100,-300 q50,-40 100,0 q-50,40 -100,0Z" fill="#2f7a8a"/><path d="M-60,-200 h120 v60 h-120Z" fill="#b8452e"/>'
    return g + '</g>'


def sealed_door(x, y, s=1.0, glow_=0.0):
    g = (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-260,0 L-260,-520 Q0,-640 260,-520 L260,0Z" fill="#7a6a50"/>'
         f'<path d="M-190,0 L-190,-480 Q0,-570 190,-480 L190,0Z" fill="#4a3e2e"/><path d="M-190,-250 H190" stroke="#2a2218" stroke-width="8"/>'
         f'<path d="M-60,-330 q60,-40 120,0 q-60,40 -120,0Z" fill="#d8b43a"/><circle cx="0" cy="-330" r="12" fill="#0d0f15"/><path d="M0,-400 v-40" stroke="#d8b43a" stroke-width="10"/></g>')
    if glow_ > 0:
        g += glow(x, y - 330 * s, 260 * s, "#ffd860", .5 * glow_)
    return g


def cairo_city(y=1700, lit=1.0, seed=7, col="#1f2a40", shapes=True, windows=True):
    """Night skyline with domes and minarets; `lit` 0..1 = share of windows still lit (decreasing in a story animation).
    Use shapes=True/windows=False for the static buildings and shapes=False/windows=True in an actor for animated windows."""
    r = random.Random(seed); g = ''
    for bx in range(-40, 1400, 190):
        h = r.randint(260, 520); w = 170
        if shapes:
            g += f'<rect x="{bx}" y="{y - h}" width="{w}" height="{h + 700}" fill="{col}" {OUT}/>'
        dome = r.random() < .5
        if shapes:
            if dome:
                g += f'<path d="M{bx + 10},{y - h} Q{bx + w / 2},{y - h - 150} {bx + w - 10},{y - h}Z" fill="{col}" {OUT}/><path d="M{bx + w / 2},{y - h - 148} v-50" stroke="#0d0f15" stroke-width="6"/>'
            else:
                g += f'<rect x="{bx + w / 2 - 14}" y="{y - h - 160}" width="28" height="160" fill="{col}" {OUT}/><path d="M{bx + w / 2 - 22},{y - h - 160} L{bx + w / 2},{y - h - 220} L{bx + w / 2 + 22},{y - h - 160}Z" fill="{col}" {OUT}/>'
        for wy in range(y - h + 40, y + 500, 90):
            for wx in (bx + 30, bx + 100):
                v = r.random()
                if windows and v < lit * 0.85:
                    g += f'<rect x="{wx}" y="{wy}" width="36" height="46" fill="#f3c555" stroke="#0d0f15" stroke-width="3"/>'
    return g


def bamboo(x, y, h=1200, col="#4a7a52", seed=1):
    r = random.Random(seed); g = f'<g {OUT}>'
    for i, dx in enumerate((-50, 0, 46)):
        hh = h * r.uniform(.8, 1.0)
        g += f'<rect x="{x + dx - 16}" y="{y - hh}" width="32" height="{hh}" fill="{col}"/>'
        for k in range(1, int(hh // 150)):
            g += f'<path d="M{x + dx - 16},{y - k * 150} h32" stroke="#0d0f15" stroke-width="5"/><path d="M{x + dx + 16},{y - k * 150} q50,-20 80,-50 q-50,8 -80,20Z" fill="{col}" stroke-width="4"/>'
    return g + '</g>'


def inn(x, y, s=1.0, lit="#f3c555", wall="#7a5a44", roof="#2c2430"):
    g = (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-300" y="-300" width="600" height="300" fill="{wall}"/>'
         f'<path d="M-380,-290 Q-260,-300 -200,-380 L200,-380 Q260,-300 380,-290 L330,-250 L-330,-250Z" fill="{roof}"/>'
         f'<path d="M-330,-250 Q-200,-260 -150,-330 L-150,-380 M330,-250 Q200,-260 150,-330" fill="none"/>'
         f'<rect x="-230" y="-230" width="110" height="110" fill="{lit}"/><path d="M-175,-230 V-120 M-230,-175 H-120" stroke="#2a1c12" stroke-width="6"/>'
         f'<rect x="-50" y="-200" width="100" height="200" fill="#3a1e18"/><path d="M0,-200 V0" stroke="#0d0f15" stroke-width="5"/>'
         f'<rect x="120" y="-230" width="110" height="110" fill="{lit}"/><path d="M175,-230 V-120 M120,-175 H230" stroke="#2a1c12" stroke-width="6"/>'
         f'<ellipse cx="-300" cy="-190" rx="26" ry="36" fill="#c8382e" stroke-width="5"/><ellipse cx="300" cy="-190" rx="26" ry="36" fill="#c8382e" stroke-width="5"/></g>')
    return g + glow(x - 300 * s, y - 190 * s, 140 * s, "#ff8a60", .35) + glow(x + 300 * s, y - 190 * s, 140 * s, "#ff8a60", .35)


# ---------------------------------------------------------------- 050-052 rigs: Flatwoods monster, pontianak, digger + scenery
def flatwoods(x, y, s=1.0, t=0.0, mode="hover", flip=False, look=(1, 0), aura=1.0, skirt="#2b3a36", face="#c4452e"):
    """Flatwoods monster: tall, hovering, dark metallic body, spade-shaped hood around a round red face, two glowing green eyes, clawed arms.
    Hem at (x, y), ~640 tall incl. hood. mode: hover (bobs, head turns slowly) | glide (drifts, leans forward) | reach (arms raised toward you) | stand (still, arms down).
    aura 0..1 = strength of the glow around the head."""
    sn = _m.sin
    f = -1 if flip else 1
    hov = -40 - sn(t * 1.6) * 16
    lean = 0.0; hr = sn(t * .8) * 16 + look[0] * 6
    a1, e1, a2, e2 = 12 + sn(t * 1.7) * 5, 10, -12 - sn(t * 1.5) * 5, -10
    if mode == "glide":
        lean = 7 + sn(t * 1.2) * 2; a1, e1, a2, e2 = 40, 25, -40, -25
        hov = -34 - sn(t * 1.1) * 8
    elif mode == "reach":
        a1, e1, a2, e2 = 98 + sn(t * 3.2) * 6, 14, -98 - sn(t * 3.1) * 6, -14; hr = sn(t * 1.4) * 8; lean = -3
    elif mode == "stand":
        hov = -sn(t * 1.2) * 3
    blink = 0.1 if (t % 3.6) < .12 else 1.0
    pulse = .75 + .25 * sn(t * 5)

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-14,-4 Q-24,70 -16,150 L16,150 Q24,70 14,-4Z" fill="{skirt}"/>'
                f'<g transform="translate(0,146) rotate({e:.1f})"><path d="M-14,-2 Q-20,60 -12,130 L12,130 Q20,60 14,-2Z" fill="{skirt}"/>'
                f'<path d="M-12,126 l-18,56 M0,130 l-2,62 M12,126 l18,56" stroke="#0d0f15" stroke-width="9" stroke-linecap="round" fill="none"/>'
                f'<path d="M-12,126 l-18,56 M0,130 l-2,62 M12,126 l18,56" stroke="#7a8a82" stroke-width="3" stroke-linecap="round" fill="none"/></g></g>')
    eyes = "".join(f'<ellipse cx="{ex}" cy="-8" rx="15" ry="{14 * blink:.1f}" fill="#b8ff8a" stroke-width="4"/>'
                   f'<ellipse cx="{ex + look[0] * 4:.1f}" cy="-8" rx="4" ry="{11 * blink:.1f}" fill="#0d1a10" stroke="none"/>' for ex in (-24, 24))
    head = (f'<g transform="rotate({hr:.1f})"><g stroke="none">{glow(0, -30, 330 * aura + 10, "#ff6a3a", .30 * pulse)}</g>'
            f'<path d="M0,-170 C-130,-110 -170,-20 -96,36 Q-52,62 0,48 Q52,62 96,36 C170,-20 130,-110 0,-170Z" fill="{skirt}"/>'
            f'<path d="M0,-150 C-96,-100 -120,-30 -78,14" fill="none" stroke="#5a6e66" stroke-width="4"/>'
            f'<circle cx="0" cy="-8" r="62" fill="{face}"/>' + eyes +
            '<path d="M-16,30 q16,8 32,0" fill="none" stroke-width="4"/></g>')
    body = (f'<path d="M-58,-470 Q-70,-380 -64,-330 Q-150,-170 -130,-4 Q0,24 130,-4 Q150,-170 64,-330 Q70,-380 58,-470Z" fill="{skirt}"/>'
            f'<path d="M-34,-420 Q-40,-250 -70,-20 M34,-420 Q40,-250 70,-20 M0,-440 V-10" fill="none" stroke="#5a6e66" stroke-width="4" opacity=".8"/>')
    mist = "".join(f'<ellipse cx="{mx + sn(t * 1.1 + mx) * 14:.0f}" cy="{8 + k * 4}" rx="{170 - k * 26}" ry="22" fill="#b8c8c0" opacity=".38" stroke="none"/>' for k, mx in enumerate((-20, 24, 0)))
    return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,30)">{mist}</g>'
            f'<g transform="translate(0,{hov:.1f}) rotate({lean:.1f})">{body}<g transform="translate(-62,-420)">{arm(a1, e1)}</g>'
            f'<g transform="translate(0,-492)">{head}</g><g transform="translate(62,-420)">{arm(a2, e2)}</g></g></g>')


def pontianak(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(1, 0), alpha=0.95, gown="#e9edf2", hair="#0b0b12", face_only=False, tilt=0.0):
    """Pontianak (Malay ghost): pale woman in a tattered white gown, very long black hair hiding half her face, glowing red eyes. Hem at (x, y), ~500 tall.
    mode: float (drifts, arms hang) | reach (arms out toward you) | tilt (head tilts far sideways, stares) | perch (hunched, crouching low like on a branch).
    tilt adds extra head tilt in degrees. face_only draws only the head centred at (x, y)."""
    sn = _m.sin
    f = -1 if flip else 1
    hov = -30 - sn(t * 1.3) * 14
    hr = sn(t * .9) * 4 + look[0] * 4 + tilt
    la, lb, ra, rb = 10 + sn(t * 1.5) * 5, -8, -10 - sn(t * 1.4) * 5, -8
    crouch = 0.0
    if mode == "reach":
        la, lb, ra, rb = 92 + sn(t * 2.4) * 5, 4, -92 - sn(t * 2.2) * 5, -4
    elif mode == "tilt":
        hr = 38 + sn(t * 1.1) * 6 + tilt
    elif mode == "perch":
        crouch = 1.0; hov = -sn(t * 1.6) * 4; la, lb, ra, rb = 30, 40, -30, -40; hr = sn(t * 1.2) * 8 + tilt
    blink = 0.15 if (t % 4.4) < .12 else 1.0
    pulse = .7 + .3 * sn(t * 4)
    strands = ""
    for k in range(9):
        ox = (k - 4) * 14; L = 380 + (k % 4) * 40
        w = sn(t * 1.7 + k * .8) * 22
        strands += f'<path d="M{ox},-40 Q{ox * 2.2 + w:.0f},{L * .4:.0f} {ox * 1.8 + w * 1.4:.0f},{L:.0f} Q{ox * 1.1 + w * .4:.0f},{L * .5:.0f} {ox * .4 + 8},-30Z" fill="{hair}" stroke-width="3"/>'

    def head():
        eyes = (f'<ellipse cx="14" cy="-4" rx="12" ry="{12 * blink:.1f}" fill="#1a0a0c" stroke-width="4"/>'
                f'<circle cx="{14 + look[0] * 3:.1f}" cy="{-4 + look[1] * 2:.1f}" r="{6 * pulse + 1:.1f}" fill="#ff3a2a" stroke="none"/>'
                f'<ellipse cx="-20" cy="-4" rx="12" ry="{12 * blink:.1f}" fill="#1a0a0c" stroke-width="4"/>'
                f'<circle cx="{-20 + look[0] * 3:.1f}" cy="{-4 + look[1] * 2:.1f}" r="{6 * pulse + 1:.1f}" fill="#ff3a2a" stroke="none"/>')
        return (f'<g transform="rotate({hr:.1f})"><g transform="translate(0,-30)">{strands}</g>'
                f'<ellipse cx="0" cy="0" rx="46" ry="56" fill="#d9e0e6"/>' + eyes +
                '<path d="M-12,30 q12,6 24,0" fill="#2a1014" stroke-width="4"/>'
                f'<path d="M-50,-8 Q-58,-70 0,-72 Q58,-70 52,-8 Q30,-40 4,-34 Q-8,-4 -26,-10 Q-40,-40 -50,-8Z" fill="{hair}" stroke-width="3"/>'
                f'<path d="M-48,0 Q-60,60 -50,130 L-34,130 Q-40,60 -30,10Z" fill="{hair}" stroke-width="3"/></g>')
    if face_only:
        return f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>{head()}</g>'

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-14,-6 Q-30,56 -20,112 L20,112 Q32,56 14,-6Z" fill="{gown}"/>'
                f'<g transform="translate(0,108) rotate({e:.1f})"><path d="M-18,0 Q-30,48 -22,96 L22,96 Q30,48 18,0Z" fill="{gown}"/>'
                f'<circle cx="0" cy="98" r="13" fill="#d9e0e6"/><path d="M-8,106 l-5,36 M0,108 l0,40 M8,106 l6,36" stroke="#d9e0e6" stroke-width="6" stroke-linecap="round" fill="none"/>'
                f'<path d="M-8,106 l-5,36 M0,108 l0,40 M8,106 l6,36" stroke="#0d0f15" stroke-width="1.5" fill="none"/></g></g>')
    w1, w2, w3 = sn(t * 2.1) * 22, sn(t * 2.1 + 1.8) * 26, sn(t * 2.1 + 3.4) * 22
    sc = 1 - .28 * crouch
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g opacity="{alpha}" transform="translate(0,{hov:.1f}) scale(1,{sc:.2f})">'
    out += (f'<path d="M-60,-340 Q-150,-130 {-170 + w1:.0f},6 L{-110 + w1:.0f},-24 L{-56 + w2:.0f},30 L{-4 + w2:.0f},-18 L{54 + w3:.0f},34 L{108 + w3:.0f},-22 L{176 + w3:.0f},6 Q150,-130 60,-340Z" fill="{gown}"/>'
            f'<path d="M-26,-290 Q-40,-140 {-46 + w1:.0f},-20 M28,-290 Q42,-140 {50 + w3:.0f},-20" fill="none" stroke="#9aa6b6" stroke-width="4" opacity=".7"/>'
            f'<path d="M-30,-120 l10,40 M40,-90 l-8,50" stroke="#7a6a5a" stroke-width="4" opacity=".5" fill="none"/>')
    out += f'<g transform="translate(-50,-316)">{arm(la, lb)}</g>'
    out += f'<path d="M-56,-260 Q-64,-330 -38,-354 Q0,-366 38,-354 Q64,-330 56,-260Z" fill="{gown}"/>'
    out += f'<g transform="translate(0,-404)">{head()}</g>'
    out += f'<g transform="translate(50,-316)">{arm(ra, rb)}</g>'
    return out + '</g></g>'


def _ik(sx, sy, hx, hy, l1, l2, bend=1):
    """Two-bone IK: elbow point for a shoulder (sx,sy) reaching (hx,hy)."""
    d = max(1e-3, min(_m.hypot(hx - sx, hy - sy), l1 + l2 - 1))
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = _m.sqrt(max(0, l1 * l1 - a * a))
    ux, uy = (hx - sx) / d, (hy - sy) / d
    return sx + ux * a - bend * uy * h, sy + uy * a + bend * ux * h


def digger(x, y, s=1.0, t=0.0, mode="dig", flip=False, coat="#6a4a3a", pants="#2a2a34", skin="#e2c29a", hair="#14141a", hat=True, look=(1, 0)):
    """Treasure digger seen from the side, facing right (feet at (x, y), ~430 tall). Arms use IK so the hands really hold the tool.
    mode: dig (stabs a shovel into the ground and heaves a load) | pull (hauls on a rope, leaning back) | flee (runs, looking back over the shoulder) | gaze (stands, hand over eyes, looking down)."""
    sn = _m.sin
    f = -1 if flip else 1
    lean = 8.0; bob = 0.0; la = ra = 0.0; lk = rk = 0.0
    sh = (10, -330)
    tool = None
    if mode == "dig":
        p = (t * 1.1) % 1.0
        k = sn(p * _m.pi * 2) * .5 + .5
        lean = 12 + 26 * k
        hand = (150 + 60 * (1 - k), -150 + 150 * k)
        ang = 12 - 55 * (1 - k) + (-40 if p > .65 else 0)
        tool = ("shovel", hand, ang)
    elif mode == "pull":
        k = sn(t * 2.2) * .5 + .5
        lean = -14 - 8 * k; hand = (130 + 20 * k, -140 + 10 * k)
        tool = ("rope", hand, 0)
        la, ra = 10, -8
    elif mode == "flee":
        ph = t * 9.0
        la, ra = sn(ph) * 40, -sn(ph) * 40
        lk, rk = max(0, sn(ph + 1.3)) * 60, max(0, sn(ph + 1.3 + _m.pi)) * 60
        bob = -abs(sn(ph)) * 16; lean = 14
        tool = ("flail", (60 + sn(ph) * 60, -140 + sn(ph + 1) * 50), 0)
    else:
        lean = 6 + sn(t * 1.4) * 2; hand = (56, -228 + sn(t * 2) * 4)
        tool = ("brow", hand, 0)
    blink = 0.12 if (t % 3.5) < .12 else 1.0
    o = f'<g transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>'
    # legs
    for dx, a, k_ in ((-26, la, lk), (26, ra, rk)):
        o += (f'<g transform="translate({dx},-170) rotate({a:.1f})"><path d="M-28,-6 L28,-6 L24,88 L-24,88Z" fill="{pants}"/>'
              f'<g transform="translate(0,84) rotate({k_:.1f})"><path d="M-24,0 L24,0 L20,82 L-20,82Z" fill="{pants}"/>'
              f'<path d="M-22,78 Q-24,100 0,100 Q40,100 46,90 Q44,80 20,78Z" fill="#14161b"/></g></g>')
    # torso (bends forward at the hips)
    o += f'<g transform="translate(0,-170) rotate({lean:.1f})">'
    o += f'<path d="M-52,0 Q-64,-80 -50,-160 Q0,-184 52,-160 Q64,-80 52,0Z" fill="{coat}"/><path d="M-52,-40 H52" stroke="#2a1c12" stroke-width="8"/>'
    # tool + arms are drawn in torso space: shoulder at (10,-150)
    shx, shy = 10, -150
    if tool[0] in ("shovel", "rope", "flail", "brow"):
        hx, hy = tool[1][0], tool[1][1] + 170 * 0 + 0
        # hand coordinates are given in the torso frame (origin = hip), y up negative
        hx, hy = tool[1][0], tool[1][1] + 170 - 170 + 0
    hx, hy = tool[1]
    hy = hy + 20
    ex, ey = _ik(shx, shy, hx, hy, 105, 100, bend=-1 if tool[0] != "brow" else 1)
    if tool[0] == "shovel":
        ang = tool[2]
        o += (f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({ang:.1f})"><rect x="-8" y="-60" width="16" height="250" rx="5" fill="#7a5a36"/>'
              f'<path d="M-30,186 L30,186 L22,260 L0,282 L-22,260Z" fill="#8a9098"/><path d="M-22,260 H22" stroke="#0d0f15" stroke-width="3"/>'
              f'<ellipse cx="0" cy="290" rx="30" ry="9" fill="#5a4636" stroke="none" opacity=".0"/></g>')
    elif tool[0] == "rope":
        o += (f'<path d="M{hx:.0f},{hy:.0f} Q{hx + 80:.0f},{hy - 60:.0f} {hx + 300:.0f},{hy - 120:.0f}" fill="none" stroke="#b8975a" stroke-width="12"/>'
              f'<path d="M{hx:.0f},{hy:.0f} Q{hx + 80:.0f},{hy - 60:.0f} {hx + 300:.0f},{hy - 120:.0f}" fill="none" stroke="#0d0f15" stroke-width="3" stroke-dasharray="10 12"/>')
    for ar_ in (1, 0):
        px, py = (ex, ey) if ar_ else (ex - 4, ey + 6)
        o += (f'<path d="M{shx},{shy} L{px:.0f},{py:.0f} L{hx:.0f},{hy:.0f}" fill="none" stroke="#0d0f15" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="M{shx},{shy} L{px:.0f},{py:.0f} L{hx:.0f},{hy:.0f}" fill="none" stroke="{coat}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>'
              if ar_ else '')
    o += f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="16" fill="{skin}"/>'
    # head
    o += (f'<g transform="translate(14,-186)"><rect x="-10" y="-8" width="22" height="26" fill="{skin}"/><circle cx="6" cy="-36" r="40" fill="{skin}"/>'
          f'<path d="M-34,-40 A40,40 0 0 1 46,-40 Q20,-60 4,-52 Q-18,-62 -34,-40Z" fill="{hair}"/>'
          f'<ellipse cx="22" cy="-34" rx="7" ry="{8 * blink:.1f}" fill="#fff" stroke-width="3"/><circle cx="{24 + look[0] * 2:.1f}" cy="-34" r="3" fill="#0d0f15" stroke="none"/>'
          f'<path d="M14,-12 q10,5 20,0" fill="none" stroke-width="4"/>'
          + ('<ellipse cx="6" cy="-64" rx="56" ry="12" fill="#2a2622"/><path d="M-22,-66 Q-20,-112 6,-114 Q32,-112 34,-66Z" fill="#2a2622"/>' if hat else '') + '</g>')
    return o + '</g></g>'


def oak_big(x, y, s=1.0, col="#243026", trunkc="#3a2c22"):
    """Big old oak with a thick horizontal branch (and a rope-block hanging from it)."""
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-60,0 Q-50,-300 -40,-520 L40,-520 Q50,-300 70,0Z" fill="{trunkc}"/>'
            f'<path d="M-30,-480 Q-200,-560 -330,-520 L-330,-560 Q-190,-620 -20,-560Z M30,-500 Q200,-600 340,-560 L330,-520 Q200,-540 40,-460Z" fill="{trunkc}"/>'
            f'<g fill="{col}"><circle cx="-250" cy="-640" r="120"/><circle cx="-80" cy="-720" r="150"/><circle cx="110" cy="-690" r="150"/><circle cx="280" cy="-620" r="120"/><circle cx="0" cy="-600" r="120"/></g>'
            f'<path d="M-250,-545 V-440" stroke="#b8975a" stroke-width="7"/><circle cx="-250" cy="-425" r="16" fill="#6a6a70"/></g>')


def hill_night(y, col="#1b2a24", seed=2, hi=260):
    return dunes(y, col, seed, hi, 520)


def frangipani(x, y, s=1.0, col="#f4eccf"):
    pet = "".join(f'<ellipse cx="0" cy="-26" rx="13" ry="30" fill="{col}" transform="rotate({a})"/>' for a in range(0, 360, 72))
    return f'<g transform="translate({x},{y}) scale({s})" {OUT} stroke-width="4">{pet}<circle r="9" fill="#f0c040"/></g>'


def banyan(x, y, s=1.0, col="#1b2c26", bark="#2a2a26"):
    roots = "".join(f'<path d="M{dx},-520 Q{dx + k},-250 {dx + k * 1.4},0 L{dx + k * 1.4 + 22},0 Q{dx + k + 22},-250 {dx + 20},-520Z" fill="{bark}"/>' for dx, k in ((-200, -40), (-110, 20), (-20, -10), (60, 40), (150, -20), (230, 30)))
    leaves = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>' for cx, cy, rx, ry in ((-250, -640, 180, 110), (-60, -740, 220, 130), (170, -700, 220, 120), (330, -610, 160, 100), (0, -600, 260, 90)))
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-210,0 Q-150,-300 -130,-480 L130,-480 Q160,-300 240,0Z" fill="{bark}"/>{roots}<path d="M-120,-480 Q0,-560 120,-480 L130,-380 Q0,-420 -130,-380Z" fill="{bark}"/>'
            f'<g fill="{col}">{leaves}</g><path d="M-180,-560 v140 M-120,-540 v190 M260,-540 v170 M330,-520 v120" stroke="{bark}" stroke-width="9" fill="none"/></g>')


def kampung_house(x, y, s=1.0, lit="#f3c555", wall="#6a4a34", roof="#2a2a30"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-170,-90 V-20 M170,-90 V-20 M-60,-90 V-20 M60,-90 V-20" stroke="#4a3626" stroke-width="16"/>'
            f'<rect x="-210" y="-330" width="420" height="250" fill="{wall}"/><path d="M-270,-320 L-120,-480 L120,-480 L270,-320Z" fill="{roof}"/>'
            f'<rect x="-150" y="-260" width="90" height="100" fill="{lit}"/><rect x="60" y="-260" width="90" height="100" fill="{lit}"/>'
            f'<rect x="-30" y="-270" width="60" height="190" fill="#2a1a12"/><path d="M-40,-80 L-70,0 M40,-80 L70,0" stroke="#4a3626" stroke-width="10"/></g>')


def coconut_palm(x, y, h=900, col="#264a3a", seed=1):
    r = _random(seed)
    fr = "".join(f'<path d="M0,0 Q{d * 120},{-60 - r.randint(0, 40)} {d * 260},{40 + r.randint(0, 50)} Q{d * 130},{-10} 0,18Z" fill="{col}" transform="rotate({a})"/>' for d, a in ((1, -10), (-1, 10), (1, -50), (-1, 50), (1, 24), (-1, -24)))
    return (f'<g {OUT}><path d="M{x},{y} Q{x + 60},{y - h * .5} {x + 20},{y - h} L{x + 52},{y - h} Q{x + 100},{y - h * .5} {x + 60},{y}Z" fill="#3a2e24"/>'
            f'<g transform="translate({x + 36},{y - h})">{fr}<circle cx="0" cy="14" r="18" fill="#4a3a28"/><circle cx="26" cy="22" r="16" fill="#4a3a28"/></g></g>')


def _random(seed):
    return random.Random(seed)


def money_pit_section(x, y, w=380, depth=1500, water=0.0, t=0.0):
    """Cutaway of the Oak Island Money Pit: earth layers, oak log platforms every ten feet, flagstone. water 0..1 = flood level from the bottom."""
    d = (f'<g {OUT}><rect x="{x - w / 2 - 250}" y="{y}" width="{w + 500}" height="{depth}" fill="#4a3a2c"/>'
         f'<path d="M{x - w / 2 - 250},{y + 380} Q{x},{y + 340} {x + w / 2 + 250},{y + 400} M{x - w / 2 - 250},{y + 800} Q{x},{y + 840} {x + w / 2 + 250},{y + 780}" stroke="#2c2018" stroke-width="5" fill="none"/>'
         f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="{depth}" fill="#16110d"/>')
    for i in range(6):
        yy = y + 180 + i * 220
        d += (f'<rect x="{x - w / 2}" y="{yy}" width="{w}" height="46" fill="#7a5a36"/>'
              + "".join(f'<path d="M{x - w / 2 + k * 64},{yy} v46" stroke="#0d0f15" stroke-width="3"/>' for k in range(1, 6)))
    wl = y + depth - water * (depth - 140)
    if water > 0:
        d += (f'<path d="M{x - w / 2},{wl + _m.sin(t * 2) * 8:.0f} Q{x - w / 4},{wl - 14 + _m.sin(t * 2.6) * 8:.0f} {x},{wl:.0f} T{x + w / 2},{wl + _m.sin(t * 2.3) * 8:.0f} V{y + depth} H{x - w / 2}Z" fill="#2d6a88" opacity=".85" stroke="#0d0f15"/>')
    return d + '</g>'


# ---------------------------------------------------------------- limb helper + Dover Demon rig + hanging doll rig
def _limb2(x0, y0, a1, l1, a2, l2, col, w=15, foot=True):
    """Thin two-segment limb (angles in degrees, 0 = straight down, + = toward +x). Returns svg with outline, knee knob and hand/foot."""
    r = _m.radians
    x1, y1 = x0 + l1 * _m.sin(r(a1)), y0 + l1 * _m.cos(r(a1))
    x2, y2 = x1 + l2 * _m.sin(r(a2)), y1 + l2 * _m.cos(r(a2))
    d = f"M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}"
    return (f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="{w + 8}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{w * .75:.1f}" fill="{col}" stroke-width="4"/>'
            + (f'<ellipse cx="{x2 + 6:.1f}" cy="{y2:.1f}" rx="{w * 1.1:.1f}" ry="{w * .7:.1f}" fill="{col}" stroke-width="4"/>' if foot else ''))


def demon(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), skin="#b79d84", eyec="#ff9a1e", peek=1.0):
    """Dover Demon: thin pale creature, huge melon-shaped head, two big glowing orange eyes, no nose or mouth, spindly limbs.
    Feet at (x, y), ~470 tall standing. mode: stand (sways, head tilts, blinks) | walk (stiff slow stride) | crawl (low on all fours, e.g. along a wall) | peek (only the head rises from below y, peek 0..1 = how far)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.1 if (t % 4.3) < .13 else 1.0
    pulse = .8 + .2 * sn(t * 3.1)
    lx, ly = look

    def head(hx, hy, rot):
        eyes = "".join(
            '<g stroke="none">' + glow(ex, 14, 62, eyec, .55 * pulse) + '</g>'
            + f'<ellipse cx="{ex}" cy="14" rx="22" ry="{26 * blink:.1f}" fill="{eyec}" stroke-width="4"/>'
            f'<ellipse cx="{ex + lx * 4:.1f}" cy="{14 + ly * 3:.1f}" rx="6" ry="{12 * blink:.1f}" fill="#3a1a06" stroke="none"/>'
            for ex in (-34, 34))
        return (f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({rot:.1f})"><ellipse cx="0" cy="0" rx="76" ry="94" fill="{skin}" {OUT}/>'
                f'<path d="M-50,-40 Q0,-70 50,-40" fill="none" stroke="#8a7560" stroke-width="4" opacity=".5"/>' + eyes + '</g>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "peek":
        o += f'<g transform="translate(0,{(1 - peek) * 190:.1f})">' + head(0, -120, sn(t * .8) * 6 + 8 * sn(t * 2.3)) + '</g>'
        return o + '</g>'
    if mode == "crawl":
        ph = t * 3.2
        hip, sh = (-110, -150), (80, -160)
        sway = sn(ph) * 4
        o += _limb2(hip[0] - 10, hip[1], -30 + sn(ph + 3.14) * 30, 80, 10 + sn(ph + 3.14) * 22, 80, skin, 14)
        o += _limb2(hip[0] + 10, hip[1], -30 + sn(ph) * 30, 80, 10 + sn(ph) * 22, 80, skin, 14)
        o += f'<path d="M{hip[0]},{hip[1]} Q-20,{-175 + sway:.0f} {sh[0]},{sh[1]}" fill="none" stroke="#0d0f15" stroke-width="36" stroke-linecap="round"/>'
        o += f'<path d="M{hip[0]},{hip[1]} Q-20,{-175 + sway:.0f} {sh[0]},{sh[1]}" fill="none" stroke="{skin}" stroke-width="26" stroke-linecap="round"/>'
        o += _limb2(sh[0] - 6, sh[1], 25 + sn(ph + 1.6) * 28, 78, 8 + sn(ph + 1.6) * 20, 78, skin, 14)
        o += _limb2(sh[0] + 8, sh[1], 25 + sn(ph + 4.7) * 28, 78, 8 + sn(ph + 4.7) * 20, 78, skin, 14)
        o += head(150 + sn(ph) * 4, -165 + sn(ph * 2) * 5, 78 + sn(t * .9) * 4)
        return o + '</g>'
    ph = t * 3.0
    walk = mode == "walk"
    bob = abs(sn(ph)) * -8 if walk else sn(t * 1.5) * 3
    sw = sn(ph) * 24 if walk else 0
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += _limb2(-16, -200, -sw * .5 - 3, 100, -sw * .3, 100, skin, 15)
    o += _limb2(16, -200, sw * .5 + 3, 100, sw * .3, 100, skin, 15)
    o += f'<g transform="rotate({(4 if walk else sn(t * 1.1) * 2):.1f},0,-200)">'
    o += f'<path d="M0,-196 L0,-290" stroke="#0d0f15" stroke-width="40" stroke-linecap="round"/><path d="M0,-196 L0,-290" stroke="{skin}" stroke-width="30" stroke-linecap="round"/>'
    o += _limb2(-14, -282, 14 - sw * .8 + sn(t * 1.6) * 3, 92, 8 - sw * .6, 96, skin, 12)
    o += _limb2(14, -282, -14 + sw * .8 - sn(t * 1.6 + 1) * 3, 92, -8 + sw * .6, 96, skin, 12)
    o += head(0, -380, sn(t * .9) * 5 + lx * 3 + (8 * sn(t * .35) if not walk else 0)) + '</g></g></g>'
    return o


def doll(x, y, s=1.0, t=0.0, mode="hang", seed=0, flip=False, look=(1, 0), alive=0.0, rope=260, dress="#c9a0a8", hair="#2a1c14", skin="#e6d8c4"):
    """Creepy old doll hanging from a rope tied at (x, y) (the knot); the doll's feet end ~rope+450 below. Missing arm/eye depends on seed.
    mode: hang (swings gently, head lolls) | watch (head slowly turns toward you, eyes glow when alive>0) | spin (turns around on the rope).
    alive 0..1 makes the eye sockets glow pale yellow."""
    sn = _m.sin
    f = -1 if flip else 1
    sw = sn(t * 1.25 + seed * 1.7) * 6 + sn(t * .53 + seed) * 3
    hr = sn(t * .7 + seed) * 12
    if mode == "watch":
        hr = 38 * sn(t * .55 + seed * .8) * (.5 + .5 * alive) + look[0] * 6
    spin = (_m.cos(t * (1.2 if mode == "spin" else .0) + seed) if mode == "spin" else 1.0)
    glw = alive * (.7 + .3 * sn(t * 4 + seed))
    blink = .12 if (t % 5.3) < .12 else 1.0
    missing = seed % 3
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="rotate({sw:.1f})">'
    o += f'<path d="M0,0 V{rope}" stroke="#7a6a4a" stroke-width="8" fill="none"/><g transform="translate(0,{rope}) scale({spin:.3f},1)">'
    arm_sw = sn(t * 1.25 + seed * 1.7 - .8) * 10

    def arm(side):
        if missing == 1 and side < 0:
            return f'<path d="M{side * 44},108 l{side * 10},22" stroke="#7a5a4a" stroke-width="12" fill="none"/>'
        return (f'<g transform="translate({side * 44},106) rotate({side * (26 + arm_sw)})"><path d="M-9,0 L-8,92 L8,92 L9,0Z" fill="{skin}"/>'
                f'<circle cx="0" cy="98" r="11" fill="{skin}"/></g>')
    o += arm(-1) + arm(1)
    for sd, ph in ((-1, 0), (1, 1.4)):
        o += (f'<g transform="translate({sd * 22},296) rotate({sn(t * 1.25 + seed + ph) * 6 + sd * 3:.1f})"><path d="M-9,0 L-8,120 L8,120 L9,0Z" fill="{skin}"/>'
              f'<path d="M-14,114 Q-16,138 4,136 Q26,136 22,114Z" fill="#3a2a2a"/></g>')
    o += f'<path d="M-44,98 L44,98 L70,300 L-70,300Z" fill="{dress}"/><path d="M-30,150 h60 M-40,210 h80" stroke="#8a6068" stroke-width="5" fill="none"/>'
    o += f'<path d="M-24,98 L-22,70 L22,70 L24,98Z" fill="{skin}"/>'
    o += f'<g transform="translate(0,34) rotate({hr:.1f})"><path d="M-46,-6 Q-58,50 -40,70 L40,70 Q58,50 46,-6Z" fill="{hair}"/><circle cx="0" cy="0" r="46" fill="{skin}"/>'
    o += f'<path d="M-46,-8 A46,46 0 0 1 46,-8 Q24,-34 0,-24 Q-22,-34 -46,-8Z" fill="{hair}"/><path d="M12,-44 l-8,22 l8,14 l-6,16" fill="none" stroke="#6a5a4a" stroke-width="3"/>'
    for ex in (-19, 19):
        gone = (missing == 2 and ex > 0)
        if gone:
            o += f'<ellipse cx="{ex}" cy="2" rx="12" ry="12" fill="#0d0f15" stroke-width="3"/>'
        else:
            o += (f'<ellipse cx="{ex}" cy="2" rx="12" ry="{12 * blink:.1f}" fill="#f4f0e4" stroke-width="3"/><circle cx="{ex + look[0] * 3:.1f}" cy="{2 + look[1] * 2:.1f}" r="5" fill="#0d0f15" stroke="none"/>')
        if glw > .05:
            o += '<g stroke="none">' + glow(ex, 2, 46, "#fff2a0", .75 * glw) + '</g>'
    o += '<path d="M-14,28 q14,10 28,0" fill="#8a2a2a" stroke-width="3"/></g></g></g></g>'
    return o


# ---------------------------------------------------------------- 056-058 rigs: Loch Ness monster, rougarou, curupira
def nessie(x, y, s=1.0, t=0.0, mode="neck", flip=False, look=(1, 0), rise=1.0, col="#4f6e64", col2="#6a8a7c"):
    """Loch Ness monster. (x, y) = waterline in the middle of the body; faces +x (flip faces -x). ~1100 wide, neck up to ~560 tall.
    mode: hump (three back humps glide and bob) | neck (humps + long neck, small head looks around) | peek (only the head rises from the water).
    rise 0..1 = how far it has come up out of the water (parts below the waterline are hidden)."""
    sn = _m.sin
    f = -1 if flip else 1
    cid = uid()
    blink = .12 if (t % 4.4) < .13 else 1.0
    sink = (1 - rise) * 260
    body = mode != "peek"
    n = {"hump": 0.0, "neck": 1.0, "peek": .26}[mode] * (rise if mode != "peek" else 1.0)
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    o += f'<defs><clipPath id="{cid}"><rect x="-1400" y="-1600" width="2800" height="1600"/></clipPath></defs><g clip-path="url(#{cid})">'
    sw = sn(t * .8) * 38
    base = (150, sink - 10)
    if body:
        o += f'<ellipse cx="-90" cy="{sink + 30:.1f}" rx="470" ry="86" fill="{col}"/>'
        tail = sn(t * 1.3) * 26
        o += (f'<path d="M-470,{sink + 20:.1f} Q-580,{sink - 20:.1f} -650,{sink - 110 + tail:.1f}" fill="none" stroke="#0d0f15" stroke-width="72" stroke-linecap="round"/>'
              f'<path d="M-470,{sink + 20:.1f} Q-580,{sink - 20:.1f} -650,{sink - 110 + tail:.1f}" fill="none" stroke="{col}" stroke-width="56" stroke-linecap="round"/>')
        for k, hx in enumerate((-340, -130, 70)):
            h = (118 - k * 14) * (.88 + .12 * sn(t * 1.5 + k * 1.4))
            o += f'<ellipse cx="{hx}" cy="{sink + 12 + sn(t * 1.1 + k) * 8:.1f}" rx="104" ry="{h:.1f}" fill="{col}"/>'
            o += f'<path d="M{hx - 60},{sink - h * .55:.1f} q60,-26 120,0" fill="none" stroke="{col2}" stroke-width="9" stroke-linecap="round" opacity=".8"/>'
    if n > .02:
        hx, hy = 190 + sw * 1.2, sink - 20 - 560 * n
        d = (f'M{base[0]},{base[1] + 30:.1f} C{300 + sw:.1f},{sink - 200 * n:.1f} {70 + sw:.1f},{sink - 380 * n:.1f} {hx:.1f},{hy:.1f}')
        o += (f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="{58 + 30 * n:.0f}" stroke-linecap="round"/>'
              f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{44 + 28 * n:.0f}" stroke-linecap="round"/>'
              f'<path d="{d}" fill="none" stroke="{col2}" stroke-width="10" stroke-linecap="round" opacity=".55" transform="translate(-9,0)"/>')
        rot = -8 + sn(t * .6) * 9 + look[0] * 5
        lx, ly = look
        o += (f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({rot:.1f})"><ellipse cx="22" cy="0" rx="74" ry="44" fill="{col}"/>'
              f'<path d="M40,14 Q92,10 100,24 Q86,44 30,40Z" fill="{col2}"/><path d="M52,28 Q80,32 100,26" fill="none" stroke-width="4"/>'
              f'<circle cx="92" cy="8" r="5" fill="#0d0f15" stroke="none"/><circle cx="-14" cy="-40" r="12" fill="{col2}" stroke-width="4"/><circle cx="26" cy="-42" r="12" fill="{col2}" stroke-width="4"/>'
              f'<ellipse cx="34" cy="-6" rx="17" ry="{17 * blink:.1f}" fill="#f4f0d0" stroke-width="4"/>'
              f'<circle cx="{38 + lx * 5:.1f}" cy="{-6 + ly * 3:.1f}" r="{7 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/></g>')
    o += '</g>'
    for k, cx in enumerate(((-340, -130, 70) if body else ()) + ((190 + sw * 1.2,) if n > .02 else ())):
        r = ((t * .7 + k * .33) % 1.0)
        o += (f'<ellipse cx="{cx}" cy="0" rx="{110 + r * 150:.0f}" ry="{14 + r * 12:.0f}" fill="none" stroke="#d6e6ee" stroke-width="5" opacity="{(1 - r) * .6:.2f}"/>')
    return o + '</g>'


def _wolfhead(t, fur, fur2, eyec, look, jaw, rot, ear_tw=0.0, blink=1.0):
    """Wolf head facing +x, centred at the origin (skull), snout reaching to x~125. jaw 0..30 degrees open."""
    lx, ly = look
    o = f'<g transform="rotate({rot:.1f})">'
    o += f'<path d="M-30,-40 L-18,-112 L22,-52Z" fill="{fur}" transform="rotate({ear_tw:.1f},-10,-40)"/><path d="M8,-50 L34,-116 L58,-36Z" fill="{fur}" transform="rotate({ear_tw:.1f},30,-40)"/>'
    o += f'<g transform="rotate({jaw:.1f},30,36)"><path d="M30,24 L124,22 L120,44 Q70,60 24,52Z" fill="{fur2}"/>'
    if jaw > 6:
        o += '<path d="M60,24 l8,16 l8,-16 M92,22 l6,14 l7,-14" fill="#f4f0e4" stroke-width="3"/>'
    o += '</g>'
    o += f'<ellipse cx="0" cy="0" rx="62" ry="58" fill="{fur}"/><path d="M26,-20 Q90,-30 128,10 L124,30 L30,34Z" fill="{fur2}"/><ellipse cx="128" cy="10" rx="14" ry="11" fill="#14131a" stroke-width="4"/>'
    if jaw > 6:
        o += '<path d="M60,28 l8,-14 l8,14 M92,28 l6,-12 l7,12" fill="#f4f0e4" stroke-width="3"/>'
    o += ('<g stroke="none">' + glow(34, -14, 54, eyec, .6) + '</g>'
          f'<ellipse cx="34" cy="-14" rx="16" ry="{12 * blink:.1f}" fill="{eyec}" stroke-width="4"/><ellipse cx="{36 + lx * 4:.1f}" cy="{-14 + ly * 2:.1f}" rx="4" ry="{10 * blink:.1f}" fill="#1a1208" stroke="none"/>'
          '<path d="M16,-34 l32,12" stroke-width="6" fill="none"/>')
    return o + '</g>'


def rougarou(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), fur="#3b3446", fur2="#5a5068", eyec="#ffd23a", peek=1.0):
    """Rougarou (Cajun swamp werewolf): hunched man-sized beast with a wolf head and claws, glowing yellow eyes. Feet at (x, y), ~480 tall.
    mode: stand (breathes, head sways) | walk (slow stalk) | run | howl (head thrown back, jaw open) | count (crouched, tapping the ground with a claw) | peek (only the head rises from below y; peek 0..1)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = .1 if (t % 4.1) < .12 else 1.0
    lx, ly = look
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "peek":
        o += f'<g transform="translate(0,{(1 - peek) * 210:.1f})">' + _wolfhead(t, fur, fur2, eyec, look, 0, sn(t * .9) * 6, sn(t * 3) * 5, blink) + '</g>'
        return o + '</g>'
    ph = t * (4.2 if mode == "walk" else 9.0 if mode == "run" else 0)
    hipy = -200; lean = 22; bob = 0.0; head_rot = sn(t * .8) * 5 + lx * 5; jaw = 0.0
    la = ra = 0.0; lk = rk = 0.0
    a_f, e_f, a_b, e_b = 14, 8, -6, 4
    if mode in ("walk", "run"):
        amp = 30 if mode == "walk" else 52
        la, ra = sn(ph) * amp, -sn(ph) * amp
        lk, rk = max(0, sn(ph + 1.3)) * 40, max(0, sn(ph + 1.3 + _m.pi)) * 40
        bob = -abs(sn(ph)) * (10 if mode == "walk" else 24); lean = 26 if mode == "walk" else 44
        a_f, a_b = -sn(ph) * amp * 1.1 + 30, sn(ph) * amp * 1.1 + 20
        e_f = e_b = 20 if mode == "walk" else 50
    elif mode == "howl":
        lean = -6; head_rot = -58 + sn(t * 1.4) * 4; jaw = 26 + sn(t * 2.4) * 4; bob = sn(t * 2) * 3
        a_f, a_b = 40, -30; e_f = e_b = 30
    elif mode == "count":
        hipy = -120; lean = 62; bob = sn(t * 1.2) * 3
        la, ra = 70, 58; lk, rk = -70, -62
        a_f = 20 + max(0, sn(t * 5)) * 26; e_f = 30; a_b = 8; e_b = 12; head_rot = 28 + sn(t * 2.5) * 8
    else:
        bob = sn(t * 1.8) * 3; jaw = max(0, sn(t * .7)) * 6
    ox = sn(t * 1.5) * 2
    o += f'<g transform="translate({ox:.1f},{bob:.1f})">'
    for sd, a, k in ((-1, la, lk), (1, ra, rk)):
        o += _limb2(sd * 22, hipy, a * .8 + 10, 105, a * .3 - 14 + k, 105, fur, 38)
    o += f'<g transform="translate(0,{hipy}) rotate({lean:.1f})">'
    o += _limb2(-30, -170, -a_b, 112, -a_b - e_b, 110, fur, 30)
    o += (f'<path d="M-52,10 Q-76,-110 -30,-190 Q40,-250 76,-176 Q96,-100 58,10Z" fill="{fur}"/>'
          f'<path d="M-10,-60 q30,-20 54,0 M-18,-120 q36,-20 62,2" fill="none" stroke="{fur2}" stroke-width="7" stroke-linecap="round"/>'
          f'<path d="M-52,-10 l-14,28 l20,-14 l8,26 l12,-24 l18,22 l6,-26 M30,-6 l8,26 l16,-22" fill="{fur2}" stroke-width="4"/>')
    o += _limb2(38, -178, a_f, 112, a_f + e_f, 110, fur, 30)
    o += f'<g transform="translate(30,-236) rotate({-lean * .6:.1f})">' + _wolfhead(t, fur, fur2, eyec, look, jaw, head_rot, sn(t * 3.3) * 4, blink) + '</g>'
    return o + '</g></g></g>'


def curupira(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), skin="#cf8a58", fire="#e8421e", fire2="#ffb23a", peek=1.0):
    """Curupira (Brazilian forest spirit): small figure with a blazing red hair, pointed ears and FEET THAT POINT BACKWARDS. Feet at (x, y), ~340 tall; faces +x.
    mode: stand | walk (walks forward on backward feet) | wave (one arm waves, grin) | angry (stomps, fists, hair roars) | whistle (puffed mouth, music notes) | offer (arm out to receive a gift) | peek (head rises from below y, peek 0..1)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = .1 if (t % 3.6) < .12 else 1.0
    lx, ly = look
    big = 1.35 if mode == "angry" else 1.0
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'

    def head(hx, hy, rot):
        fl = ""
        for k, (dx, h) in enumerate(((-62, 120), (-34, 170), (0, 200), (34, 165), (62, 115), (-84, 70), (84, 66))):
            fh = (h * big) * (.85 + .15 * sn(t * 7 + k * 1.7)); sway = sn(t * 5 + k * 2.1) * 12
            fl += (f'<path d="M{dx - 30},-30 Q{dx - 36 + sway * .5:.0f},{-fh * .55:.0f} {dx + sway:.0f},{-fh:.0f} Q{dx + 36 + sway * .5:.0f},{-fh * .5:.0f} {dx + 30},-30Z" fill="{fire}"/>'
                   f'<path d="M{dx - 14},-34 Q{dx - 16 + sway * .4:.0f},{-fh * .4:.0f} {dx + sway * .8:.0f},{-fh * .66:.0f} Q{dx + 18},{-fh * .35:.0f} {dx + 14},-34Z" fill="{fire2}" stroke="none"/>')
        er = 9 if mode != "angry" else 8
        o2 = f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({rot:.1f})"><g stroke="none">' + glow(0, -60, 150, "#ff7a2a", .35) + '</g>' + fl
        o2 += (f'<path d="M-52,-6 L-96,-40 L-60,-48Z M52,-6 L96,-40 L60,-48Z" fill="{skin}" stroke-width="5"/>'
               f'<circle cx="0" cy="0" r="58" fill="{skin}"/><path d="M-50,-30 Q0,-60 50,-30 Q40,-52 0,-54 Q-40,-52 -50,-30Z" fill="{fire}" stroke="none"/>')
        for ex in (-21, 21):
            o2 += (f'<ellipse cx="{ex}" cy="2" rx="{er + 3}" ry="{(er + 4) * blink:.1f}" fill="#fff" stroke-width="3"/>'
                   f'<circle cx="{ex + lx * 4:.1f}" cy="{2 + ly * 3:.1f}" r="{5 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>')
        if mode == "angry":
            o2 += '<path d="M-40,-20 l28,12 M40,-20 l-28,12" stroke-width="7" fill="none"/><path d="M-22,30 q22,-18 44,0 q-22,12 -44,0Z" fill="#3a0e0e" stroke-width="4"/><path d="M-14,30 l5,8 l5,-8 M4,30 l5,8 l5,-8" fill="#f4f0e4" stroke-width="2"/>'
        elif mode == "whistle":
            o2 += '<circle cx="0" cy="32" r="9" fill="#3a0e0e" stroke-width="4"/><path d="M-30,-14 q14,-6 24,0 M30,-14 q-14,-6 -24,0" fill="none" stroke-width="4"/>'
        elif mode in ("wave", "offer", "walk", "stand", "peek"):
            o2 += '<path d="M-22,26 q22,22 44,0Z" fill="#3a0e0e" stroke-width="4"/>'
        return o2 + '</g>'

    if mode == "peek":
        o += f'<g transform="translate(0,{(1 - peek) * 230:.1f})">' + head(0, -90, sn(t * 1.1) * 5) + '</g>'
        return o + '</g>'
    ph = t * (5.0 if mode == "walk" else 0)
    sw = sn(ph) * 24 if mode == "walk" else 0
    bob = -abs(sn(ph)) * 8 if mode == "walk" else sn(t * 1.7) * 3
    if mode == "angry":
        bob = -abs(sn(t * 7)) * 22
    a_f, e_f, a_b, e_b = 8, 8, -8, -8
    if mode == "walk":
        a_f, a_b = -sw * .8, sw * .8
    elif mode == "wave":
        a_f = 148 + sn(t * 6) * 14; e_f = 20 + sn(t * 6) * 16; a_b = -6
    elif mode == "angry":
        a_f, e_f, a_b, e_b = 54 + sn(t * 9) * 10, 80, -54 - sn(t * 9) * 10, -80
    elif mode == "offer":
        a_f, e_f = 78 + sn(t * 2) * 4, 8
    elif mode == "whistle":
        a_f, a_b = 24, -24; e_f, e_b = 70, -70
    o += f'<g transform="translate(0,{bob:.1f})">'
    for sd, a in ((-1, sw), (1, -sw)):
        hx0 = sd * 20
        k = 18 if mode == "angry" and sd > 0 else 0
        o += _limb2(hx0, -150, a * .4, 78, a * .3, 78 - k, skin, 26, foot=False)
        fx = hx0 + _m.sin(_m.radians(a * .4)) * 78 + _m.sin(_m.radians(a * .3)) * (78 - k)
        fy = -150 + _m.cos(_m.radians(a * .4)) * 78 + _m.cos(_m.radians(a * .3)) * (78 - k)
        o += (f'<path d="M{fx + 20:.1f},{fy - 6:.1f} Q{fx + 24:.1f},{fy + 18:.1f} {fx:.1f},{fy + 16:.1f} L{fx - 40:.1f},{fy + 16:.1f} Q{fx - 52:.1f},{fy - 10:.1f} {fx - 28:.1f},{fy - 10:.1f}Z" fill="{skin}"/>'
              f'<path d="M{fx - 40:.1f},{fy + 6:.1f} h-2 M{fx - 22:.1f},{fy + 16:.1f} v0" stroke-width="3" fill="none"/>'
              + "".join(f'<circle cx="{fx - 44 + q * 10:.1f}" cy="{fy + 4 - q * 2:.1f}" r="7" fill="{skin}" stroke-width="3"/>' for q in range(3)))
    o += f'<path d="M-44,-140 Q-52,-250 -30,-290 L30,-290 Q52,-250 44,-140Z" fill="{skin}"/>'
    o += '<path d="M-48,-150 Q0,-120 48,-150 L40,-100 Q0,-80 -40,-100Z" fill="#3f8a4a" stroke-width="5"/><path d="M-20,-120 l-6,24 M0,-116 v30 M20,-120 l6,24" stroke-width="3" fill="none"/>'
    o += f'<g transform="translate(-48,-262)">{_limb2(0, 0, a_b, 70, a_b + e_b, 68, skin, 22)}</g>'
    o += f'<g transform="translate(48,-262)">{_limb2(0, 0, a_f, 70, a_f + e_f, 68, skin, 22)}</g>'
    o += head(sn(t * 1.7) * 2 + lx * 3, -346 + (4 if mode == "angry" else 0), sn(t * .9) * 4 + (lx * 4))
    return o + '</g></g>'


# ---------------------------------------------------------------- 059-061 rigs: Wendigo, phantom drummer (+ small props)
def _claws(x, y, ang, col="#e8e4d0", n=3, ln=34):
    r = _m.radians
    return "".join(f'<path d="M{x:.1f},{y:.1f} l{ln * _m.sin(r(ang + d)):.1f},{ln * _m.cos(r(ang + d)):.1f}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>' for d in (-24, 0, 24)[:n])


def wendigo(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), bone="#a39f90", torso="#4e4a44", skull="#d9d5c4", eyec="#7ff0ff", howl=None):
    """Wendigo: gaunt, very tall winter spirit with antlers, skull face and glowing eyes; faces +x, feet at (x, y), ~800 tall incl. antlers.
    mode: stand (sways, head turns, breathes) | walk (long slow strides) | howl (head thrown back, mouth open, arms spread) | reach (front arm stretches out, head low)."""
    sn = _m.sin
    f = -1 if flip else 1
    walk = mode == "walk"
    ph = t * 2.8 if walk else 0
    sw = sn(ph) * 24 if walk else 0
    bob = -abs(sn(ph)) * 10 if walk else sn(t * 1.3) * 4
    hl = (howl if howl is not None else (.5 + .5 * sn(t * 2.0))) if mode == "howl" else 0
    blink = .15 if (t % 4.1) < .12 else 1.0
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    o += f'<g transform="translate(0,{bob:.1f})">'
    for sd, a in ((-1, sw), (1, -sw)):
        k = max(0, sn(ph + (1.6 if sd > 0 else 1.6 + _m.pi))) * 30 if walk else 0
        o += _limb2(sd * 28, -340, a * .8, 175, a * .3 - k * .3 + 8, 170, bone, 24, foot=False)
        fx = sd * 28 + _m.sin(_m.radians(a * .8)) * 175 + _m.sin(_m.radians(a * .3 - k * .3 + 8)) * 170
        fy = -340 + _m.cos(_m.radians(a * .8)) * 175 + _m.cos(_m.radians(a * .3 - k * .3 + 8)) * 170
        o += f'<path d="M{fx - 22:.1f},{fy - 8:.1f} L{fx + 64:.1f},{fy + 2:.1f} L{fx + 52:.1f},{fy + 14:.1f} L{fx - 26:.1f},{fy + 14:.1f}Z" fill="{bone}" stroke-width="5"/>'
    lean = 6 + (hl * -4) if mode != "reach" else 14
    o += f'<g transform="translate(0,-340) rotate({lean:.1f})">'
    o += f'<path d="M-44,0 Q-62,-110 -50,-225 L50,-225 Q62,-110 44,0Z" fill="{torso}"/>'
    o += ''.join(f'<path d="M-44,{-60 - i * 38} Q0,{-40 - i * 38} 44,{-60 - i * 38}" fill="none" stroke="#2a2824" stroke-width="5" opacity=".8"/>' for i in range(4))
    o += '<path d="M0,-225 V-8" stroke="#2a2824" stroke-width="4" opacity=".7" fill="none"/>'
    # arms
    for sd in (-1, 1):
        if mode == "walk":
            a = sd * -sw * .9
            a2 = a - 12
        elif mode == "howl":
            a = sd * (62 + hl * 22); a2 = a * 1.05
        elif mode == "reach":
            a = (88 + sn(t * 2) * 5) if sd > 0 else -14; a2 = (96 + sn(t * 3) * 4) if sd > 0 else -22
        else:
            a = sd * (9 + sn(t * 1.3) * 3); a2 = a * 1.5
        sx, sy = sd * 56, -212
        o += _limb2(sx, sy, a, 150, a2, 165, bone, 17, foot=False)
        ex = sx + _m.sin(_m.radians(a)) * 150 + _m.sin(_m.radians(a2)) * 165
        ey = sy + _m.cos(_m.radians(a)) * 150 + _m.cos(_m.radians(a2)) * 165
        o += _claws(ex, ey, a2, n=3)
    # head
    hx = sn(t * .8) * 3 + look[0] * 4
    tilt = -hl * 30 if mode == "howl" else (14 if mode == "reach" else sn(t * .7) * 5)
    o += f'<rect x="-14" y="-262" width="28" height="44" fill="{bone}" stroke-width="5"/>'
    o += f'<g transform="translate({hx:.1f},-282) rotate({tilt:.1f})">'
    ant = ''
    for sd in (-1, 1):
        ant += (f'<path d="M{sd * 22},-48 Q{sd * 70},-100 {sd * 54},-190 M{sd * 56},-120 Q{sd * 110},-140 {sd * 120},-210 M{sd * 60},-160 Q{sd * 20},-190 {sd * 30},-250 M{sd * 54},-190 Q{sd * 84},-250 {sd * 70},-290" '
                f'fill="none" stroke="#0d0f15" stroke-width="22" stroke-linecap="round"/>'
                f'<path d="M{sd * 22},-48 Q{sd * 70},-100 {sd * 54},-190 M{sd * 56},-120 Q{sd * 110},-140 {sd * 120},-210 M{sd * 60},-160 Q{sd * 20},-190 {sd * 30},-250 M{sd * 54},-190 Q{sd * 84},-250 {sd * 70},-290" '
                f'fill="none" stroke="#5a4632" stroke-width="12" stroke-linecap="round"/>')
    o += ant
    o += f'<path d="M-48,-4 Q-56,-70 -26,-96 Q0,-108 30,-96 Q54,-70 48,-4 Q70,6 74,30 Q60,48 30,46 L-30,46 Q-50,30 -48,-4Z" fill="{skull}"/>'
    jaw = hl * 34
    o += f'<path d="M-30,44 L30,44 L26,{70 + jaw:.0f} Q0,{84 + jaw:.0f} -26,{70 + jaw:.0f}Z" fill="{skull}" stroke-width="5"/>'
    if hl > .05 or mode == "howl":
        o += f'<path d="M-24,46 L24,46 L20,{66 + jaw:.0f} Q0,{74 + jaw:.0f} -20,{66 + jaw:.0f}Z" fill="#150a0e" stroke="none"/>'
    o += '<path d="M-22,46 l4,14 l5,-14 M-6,46 l4,16 l5,-16 M10,46 l4,14 l5,-14" fill="#f4f0e0" stroke-width="3"/>'
    for ex in (-22, 22):
        o += (f'<ellipse cx="{ex}" cy="-44" rx="18" ry="{22 * blink:.1f}" fill="#0b0b10" stroke-width="4"/>'
              f'<circle cx="{ex + look[0] * 4:.1f}" cy="{-44 + look[1] * 4:.1f}" r="{7 if blink > .5 else 1}" fill="{eyec}" stroke="none"/>')
    o += '<path d="M-6,-14 l-8,18 h16Z" fill="#2a2824" stroke-width="3"/>'
    o += '</g></g></g></g>'
    return o


def _arm3(sx, sy, hx, hy, col, w=15, l1=88, l2=88, bend=1):
    ex, ey = _ik(sx, sy, hx, hy, l1, l2, bend)
    d = f"M{sx:.1f},{sy:.1f} L{ex:.1f},{ey:.1f} L{hx:.1f},{hy:.1f}"
    return (f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="{w + 8}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def phantom_drummer(x, y, s=1.0, t=0.0, mode="drum", flip=False, look=(1, 0), alpha=.88, coat="#8a3030", pale="#dfe4d0", drum_c="#c8a050", beat=None):
    """Ghostly drummer (17th-century coat, feathered hat, side drum on his belly); no legs, a wavy wisp tail. Faces +x, base of the wisp at (x, y), ~600 tall.
    mode: stand (sways, sticks resting) | drum (sticks hammer the drum, drum jolts) | march (floats forward, slow beat) | face (head only, centred at x, y).
    alpha: ghost opacity."""
    sn = _m.sin
    f = -1 if flip else 1
    fl = alpha * (.9 + .1 * sn(t * 13))
    rate = {"drum": 11.0, "march": 5.0}.get(mode, 0)
    hov = sn(t * 1.6) * 9 - 24
    sway = sn(t * 1.3) * 10
    blink = .15 if (t % 3.9) < .12 else 1.0
    if mode == "face":
        o = f'<g transform="translate({x},{y}) scale({f * s},{s}) translate(0,490)" {OUT} opacity="{fl:.2f}">'
        hov = 0
    else:
        o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} opacity="{fl:.2f}"><g transform="translate({sway * .5:.1f},{hov:.1f})">'
    if mode != "face":
        o += (f'<path d="M-62,-250 Q-76,-130 -34,-84 Q-10,-44 {sway * 2:.0f},-4 Q16,-48 40,-84 Q76,-130 62,-250Z" fill="{coat}"/>'
              f'<path d="M-62,-250 Q-70,-380 -48,-440 L48,-440 Q70,-380 62,-250Z" fill="{coat}"/>'
              f'<path d="M-52,-420 L52,-420 M-56,-380 L56,-380" stroke="#e8c860" stroke-width="5" fill="none"/>')
        # arms and drum
        hit = [max(0, sn(t * rate + k * _m.pi)) for k in (0, 1)] if rate else [0, 0]
        jolt = (sn(t * rate * 2) * 3 if rate else 0)
        dy = -300 + jolt
        for k, sx in enumerate((-26, 34)):
            hx = 40 + k * 44
            hy = -352 + jolt - hit[k] * 70 if rate else -318 - k * 6
            o += _arm3(sx, -415, hx, hy, coat, 17, 96, 96, 1)
            o += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="11" fill="{pale}" stroke-width="4"/>'
            o += f'<path d="M{hx:.1f},{hy:.1f} l{44 if rate else 30},{-24 if rate else 50}" stroke="#0d0f15" stroke-width="14" stroke-linecap="round"/><path d="M{hx:.1f},{hy:.1f} l{44 if rate else 30},{-24 if rate else 50}" stroke="#e8dcc0" stroke-width="7" stroke-linecap="round"/>'
        o_arm = ''
        o += (f'<g transform="translate(70,{dy:.1f}) rotate(-8)"><rect x="-70" y="0" width="140" height="92" rx="8" fill="{drum_c}"/>'
              f'<path d="M-70,16 L-40,70 L-10,16 L20,70 L50,16 L70,40" fill="none" stroke="#a82a2a" stroke-width="6"/>'
              f'<ellipse cx="0" cy="0" rx="70" ry="20" fill="#efe8d0"/><ellipse cx="0" cy="92" rx="70" ry="14" fill="{drum_c}"/></g>')
        # front arms drawn over drum? keep sticks on top
        o += f'<g transform="translate(0,-492)">'
    else:
        o += '<g transform="translate(0,-492)">'
    hr = sn(t * .9) * 4 + look[0] * 4
    o += f'<g transform="rotate({hr:.1f})"><rect x="-12" y="30" width="24" height="26" fill="{pale}" stroke-width="4"/>'
    o += f'<circle cx="0" cy="0" r="48" fill="{pale}"/>'
    for ex in (-17, 17):
        o += (f'<ellipse cx="{ex}" cy="-2" rx="11" ry="{15 * blink:.1f}" fill="#0b0b10" stroke-width="3"/>'
              f'<circle cx="{ex + look[0] * 3:.1f}" cy="{-2 + look[1] * 3:.1f}" r="{4 if blink > .5 else 1}" fill="#9ff0d8" stroke="none"/>')
    o += f'<path d="M-16,26 q16,10 32,0" fill="none" stroke-width="4"/><path d="M-4,12 l-4,10 h8Z" fill="#8a8e7c" stroke-width="2"/>'
    o += ('<path d="M-82,-22 Q0,-8 82,-22 Q60,-36 0,-34 Q-60,-36 -82,-22Z" fill="#2a2430"/><path d="M-46,-26 Q-44,-96 0,-100 Q44,-96 46,-26Z" fill="#2a2430"/>'
          f'<path d="M30,-80 Q96,-100 110,-30 Q80,-70 36,-66Z" fill="#e8dcc0" stroke-width="4"/></g></g>')
    o += '</g>' if mode == "face" else '</g></g>'
    return o


def cipher_page(x, y, s=1.0, rot=0.0, seed=1, glowc=None, curl=0.0):
    """Old paper covered in rows of numbers."""
    r = random.Random(seed)
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT} stroke-width="5"><rect x="-150" y="-200" width="300" height="400" fill="#e4d8b4"/>'
    for row in range(11):
        txt = " ".join(str(r.choice([73, 95, 26, 811, 14, 8, 218, 5, 37, 114, 301, 12])) for _ in range(3))
        g += f'<text x="-132" y="{-160 + row * 33}" font-size="22" fill="#3a2a1a" stroke="none" font-family="DejaVu Sans Mono">{txt}</text>'
    return g + '</g>'


def iron_box(x, y, s=1.0, open_=0.0):
    lid = -open_ * 70
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-130" y="-110" width="260" height="110" fill="#4a4e5a"/>'
            f'<path d="M-130,-60 H130 M-60,-110 V0 M60,-110 V0" stroke-width="5" fill="none"/>'
            f'<g transform="translate(-130,-110) rotate({lid})"><path d="M0,0 L260,0 L240,-50 L20,-50Z" fill="#5a5e6c"/><rect x="118" y="-8" width="24" height="26" fill="#c9a24a" stroke-width="4"/></g></g>')


# ---------------------------------------------------------------- Nuckelavee rig (sea horse with a rider torso growing from its back)
def nuckelavee(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), coat="#3a2430", mane="#5a1a2a", eyec="#ff5a2a", steam=0.0):
    """Nuckelavee (Orkney sea demon): dark horse (kelpie body) with a long-armed rider torso on its back, one huge glowing eye. Faces RIGHT, hooves at (x, y).
    mode: stand | walk | gallop | rear. steam 0-1 draws breath clouds from the nostrils."""
    sn = _m.sin
    f = -1 if flip else 1
    base = kelpie(0, 0, 1.0, t, mode, False, look, coat=coat, mane=mane, eyec=eyec)
    ph = t * (4.2 if mode == "walk" else 10.5 if mode == "gallop" else 0)
    bob = sn(t * 1.7) * 3 if mode in ("stand",) else -abs(sn(ph)) * (8 if mode == "walk" else 22) if mode in ("walk", "gallop") else 0
    rot = 0.0 if mode in ("stand",) else (sn(ph) * (1 if mode == "walk" else 3) if mode in ("walk", "gallop") else 38 + sn(t * 3) * 3)
    sw = sn(t * 1.3); sw2 = sn(t * 1.9 + 1.2)
    blink = 0.2 if (t % 4.8) < .14 else 1.0
    lean = sn(t * .9) * 5 + (8 if mode in ("walk", "gallop") else 0)
    arm = lambda a, b, ph_: (f'<g transform="rotate({a + sn(t * 1.6 + ph_) * 6:.1f})"><path d="M-14,0 Q-22,90 -12,190 L12,190 Q22,90 14,0Z" fill="{coat}"/>'
                              f'<g transform="translate(0,186) rotate({b + sn(t * 2 + ph_) * 8:.1f})"><path d="M-12,0 Q-18,100 -8,210 L12,210 Q20,100 12,0Z" fill="{coat}"/>'
                              f'<path d="M-10,206 l-8,40 M0,208 l0,46 M10,206 l8,40" stroke="#d8c8c0" stroke-width="6" stroke-linecap="round" fill="none"/></g></g>')
    torso = (f'<g transform="translate(40,-392) rotate({lean:.1f})">'
             f'<g transform="translate(-40,-90)">{arm(24 + sw * 10, -10, 0)}</g><g transform="translate(40,-90)">{arm(-16 - sw2 * 12, 8, 2)}</g>'
             f'<path d="M-52,10 Q-64,-80 -40,-150 Q0,-176 44,-150 Q66,-80 52,10Z" fill="{coat}"/>'
             f'<path d="M-24,-130 q24,30 0,70 M18,-120 q-18,30 6,64" stroke="#7a2a3a" stroke-width="5" fill="none" opacity=".7"/>'
             f'<g transform="translate({sn(t * 1.1) * 6:.1f},-190) rotate({sn(t * .8) * 8 + look[0] * 5:.1f})"><path d="M-62,-6 Q-70,-80 0,-92 Q70,-80 62,-6 Q40,44 0,48 Q-40,44 -62,-6Z" fill="#cfc4b8"/>'
             f'<ellipse cx="6" cy="-30" rx="26" ry="{26 * blink:.1f}" fill="#1a0a0c" stroke-width="5"/><circle cx="{6 + look[0] * 4:.1f}" cy="-30" r="{13 * (1 if blink > .5 else .1):.1f}" fill="{eyec}" stroke="none"/>'
             f'<path d="M-40,18 Q0,40 40,16 L30,30 Q0,50 -30,32Z" fill="#2a0e14" stroke-width="4"/></g></g>')
    st = ""
    if steam:
        for k in range(5):
            st += f'<circle cx="{300 + k * 36 + sn(t * 2 + k) * 8:.0f}" cy="{-560 - k * 20 + sn(t * 3 + k) * 6:.0f}" r="{14 + k * 8}" fill="#c8d4e0" opacity="{(.5 - k * .08) * steam:.2f}" stroke="none"/>'
    out = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    out += f'<g transform="translate(0,{bob:.1f}) rotate({-rot:.1f} -120 0)">'
    out += base.replace(f'<g transform="translate(0,0) scale(1.0,1.0)" {OUT}>', '<g>', 1) if False else ''
    out += '</g></g>'
    # draw the horse via kelpie at the same spot, then the torso on top (shares the bob)
    horse = kelpie(x, y, s, t, mode, flip, look, coat=coat, mane=mane, eyec=eyec)
    tor = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f}) rotate({-rot:.1f} -120 0)">{torso}{st}</g></g>'
    return horse + tor


# ---------------------------------------------------------------- Voynich / railway helpers
def voynich_page(x, y, w=520, h=700, seed=1, glowc=None, rot=0.0):
    """One page of the mystery manuscript: cream parchment with odd plants, text lines in an unknown script, a star circle."""
    r = random.Random(seed)
    g = f'<g transform="translate({x},{y}) rotate({rot})" {OUT}>'
    if glowc:
        g += glow(0, 0, h * .75, glowc, .45)
    g += f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="#d9c79a"/>'
    for k in range(7):
        yy = -h / 2 + h * .62 + k * 34
        g += f'<path d="M{-w / 2 + 40},{yy} q{r.randint(20, 60)},-14 {r.randint(80, 140)},0 t{r.randint(60, 100)},0 t{r.randint(40, 90)},0" fill="none" stroke="#5a3a22" stroke-width="5" stroke-dasharray="{r.randint(6, 12)} {r.randint(5, 9)}" stroke-linecap="round"/>'
    px = 0
    g += f'<path d="M0,{h * .22} Q-8,{-h * .05} 4,{-h * .2}" stroke="#2f6a3a" stroke-width="14" fill="none"/>'
    for k in range(5):
        a = -50 + k * 25
        g += (f'<g transform="translate(2,{-h * .12 + k * 20}) rotate({a})"><path d="M0,0 Q40,-30 90,-10 Q60,30 0,0Z" fill="#4a9a58"/></g>'
              f'<g transform="translate(2,{-h * .12 + k * 20}) rotate({180 - a})"><path d="M0,0 Q40,-30 70,-6 Q50,24 0,0Z" fill="#6ab070"/></g>')
    g += f'<circle cx="2" cy="{-h * .24}" r="30" fill="#b84a6a"/><circle cx="2" cy="{-h * .24}" r="12" fill="#e8c860"/>'
    return g + '</g>'


def star_wheel(x, y, r=240, t=0.0, col="#2a3a7a"):
    g = f'<g transform="translate({x},{y}) rotate({t * 6:.1f})" {OUT}><circle r="{r}" fill="#d9c79a"/><circle r="{r * .78}" fill="none" stroke="{col}" stroke-width="8"/><circle r="{r * .45}" fill="{col}" opacity=".5"/>'
    for k in range(12):
        a = k * 30
        g += f'<g transform="rotate({a})"><path d="M0,{-r * .5} L-14,{-r * .78} L14,{-r * .78}Z" fill="#e8c860"/><circle cy="{-r * .92}" r="10" fill="#b84a6a"/></g>'
    return g + '</g>'


def rails(y_far=1500, y_near=2400, cx=675, far=70, near=620, col="#4a4036", tie="#3a2c22"):
    """Railroad in perspective, vanishing point at (cx, y_far)."""
    g = f'<g {OUT}>'
    for k in range(14):
        f_ = (k / 13) ** 1.9
        yy = y_far + (y_near - y_far) * f_
        w = far + (near - far) * f_
        g += f'<rect x="{cx - w * 1.15}" y="{yy:.0f}" width="{w * 2.3}" height="{8 + 38 * f_:.0f}" fill="{tie}"/>'
    g += (f'<path d="M{cx - far},{y_far} L{cx - near},{y_near}" stroke="#8a8f9a" stroke-width="14" fill="none"/>'
          f'<path d="M{cx + far},{y_far} L{cx + near},{y_near}" stroke="#8a8f9a" stroke-width="14" fill="none"/>')
    return g + '</g>'


def engine_front(x, y, s=1.0, t=0.0, lit=1.0):
    """Old steam locomotive seen head-on (bottom centre at (x, y)), big headlight."""
    g = (glow(x, y - 330 * s, 900 * s, "#fff2b0", .55 * lit)
         + f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-230" y="-560" width="460" height="540" rx="40" fill="#2c3040"/>'
           f'<path d="M-250,-540 H250 L200,-640 H-200Z" fill="#1e2230"/><rect x="-60" y="-780" width="120" height="180" fill="#1e2230"/><path d="M-110,-780 H110 L70,-840 H-70Z" fill="#1e2230"/>'
           f'<circle cx="0" cy="-360" r="110" fill="#fff6c0"/><circle cx="0" cy="-360" r="70" fill="#ffffff" stroke="none"/>'
           f'<path d="M-230,-20 L0,-150 L230,-20Z" fill="#555a68"/><rect x="-280" y="-60" width="560" height="50" fill="#3a3f50"/></g>')
    return g


# ---------------------------------------------------------------- 2026-12-01 rigs: Chupacabra, Ankou + cart, carriage
def _chupa_side(t, look, mouth, blink, col, col2, eyec, rot=0.0):
    """Side view head facing right, origin at the neck joint. mouth 0..1."""
    jaw = mouth * 26
    return (f'<g transform="rotate({rot:.1f})"><path d="M-14,-50 L-46,-124 L24,-66Z M22,-58 L6,-132 L56,-70Z" fill="{col2}"/>'
            f'<g transform="translate(24,26) rotate({jaw:.1f})"><path d="M-30,-4 Q50,6 116,-8 L122,2 Q60,40 -30,26Z" fill="{col2}"/>'
            f'<path d="M70,-8 l6,18 l8,-17 M100,-9 l5,16 l7,-15" fill="#f4f4ea" stroke-width="3"/></g>'
            f'<path d="M-34,-44 Q20,-82 80,-46 Q130,-30 150,4 Q146,26 70,22 Q20,34 -22,28 Q-52,-6 -34,-44Z" fill="{col}"/>'
            f'<path d="M96,-8 l30,-4" stroke="#0d0f15" stroke-width="4" fill="none"/><circle cx="130" cy="-8" r="5" fill="#0d0f15" stroke="none"/>'
            f'<path d="M26,-20 Q50,-40 78,-20 Q52,0 26,-20Z" fill="{eyec}" stroke-width="4"/>'
            f'<rect x="{50 + look[0] * 6 - 2:.1f}" y="{-34 + 9 * (1 - blink) + look[1] * 3:.1f}" width="5" height="{22 * blink:.1f}" rx="2" fill="#0d0f15" stroke="none"/></g>')


def _chupa_front(t, look, mouth, blink, col, col2, eyec, rot=0.0):
    """Front view head centred at (0,0), ~150 wide."""
    ex = "".join(
        f'<path d="M{sx * 14},-10 Q{sx * 44},{-44 * blink - 2:.1f} {sx * 74},-18 Q{sx * 44},{14 * blink:.1f} {sx * 14},-10Z" fill="{eyec}" stroke-width="4"/>'
        f'<rect x="{sx * 44 + look[0] * 7 - 3:.1f}" y="{-30 * blink - 4 + look[1] * 3:.1f}" width="6" height="{26 * blink + 4:.1f}" rx="3" fill="#0d0f15" stroke="none"/>' for sx in (-1, 1))
    m = 10 + mouth * 46
    return (f'<g transform="rotate({rot:.1f})"><path d="M-60,-60 L-98,-150 L-20,-86Z M60,-60 L98,-150 L20,-86Z M0,-92 L-18,-170 L18,-170Z" fill="{col2}"/>'
            f'<path d="M-78,-50 Q0,-120 78,-50 Q92,20 50,80 Q0,110 -50,80 Q-92,20 -78,-50Z" fill="{col}"/>'
            f'<path d="M-4,-80 v38 M-30,-84 l8,28 M30,-84 l-8,28" stroke="{col2}" stroke-width="7" fill="none"/>'
            + ex + '<path d="M-12,22 l-4,10 M12,22 l4,10" stroke="#0d0f15" stroke-width="5"/>'
            f'<path d="M-44,50 Q0,{50 + m * .6:.0f} 44,50 Q0,{54 + m:.0f} -44,50Z" fill="#2a0a10" stroke-width="4"/>'
            + (f'<path d="M-34,52 l6,{14 + mouth * 12:.0f} l6,-12 M34,52 l-6,{14 + mouth * 12:.0f} l-6,-12" fill="#f4f4ea" stroke-width="3"/>' if mouth > .1 else '') + '</g>')


def chupa(x, y, s=1.0, t=0.0, mode="prowl", flip=False, look=(1, 0), col="#7a8a62", col2="#4a5a3e", eyec="#ff2a2a", mouth=0.0):
    """Chupacabra: dog-sized spiky reptile-dog with glowing red eyes, ~340 tall upright. Feet at (x, y).
    mode: prowl (four-legged walk, faces RIGHT) | stalk (low creep) | run | upright (hind legs, arms hanging, sways) | hiss (upright, arms out, mouth open) | face (front head only, centred at (x, y), s ~ 3-6).
    mouth 0..1 opens the jaw."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.15 if (t % 4.1) < .12 else 1.0
    if mode == "face":
        return f'<g transform="translate({x},{y}) scale({f * s},{s})">{glow(0, 0, 150, eyec, .25)}<g {OUT}>{_chupa_front(t, look, mouth, blink, col, col2, eyec, sn(t * 1.3) * 4)}</g></g>'
    if mode in ("upright", "hiss"):
        hs = mode == "hiss"
        mo = max(mouth, .8 + sn(t * 9) * .2) if hs else mouth
        bob = sn(t * 1.9) * 4; sw = sn(t * 2.2)
        aa = (-70 + sn(t * 3) * 6) if hs else (12 + sw * 6)
        spikes = "".join(f'<path d="M{-6 - k * 10},{-340 + k * 38} l-34,{-14 - k} l8,34Z" fill="{col2}" stroke-width="4"/>' for k in range(7))
        def leg(a, k):
            return (f'<g transform="rotate({a:.1f})"><path d="M-30,-6 L30,-6 L20,96 L-22,96Z" fill="{col}"/>'
                    f'<g transform="translate(0,92) rotate({k:.1f})"><path d="M-18,0 L22,0 L14,90 L-14,90Z" fill="{col}"/><path d="M-14,86 Q-18,104 6,104 Q40,104 44,96 Q40,86 14,86Z" fill="{col2}"/></g></g>')
        def arm(a, e):
            return (f'<g transform="rotate({a:.1f})"><path d="M-14,0 L14,0 L10,86 L-10,86Z" fill="{col}"/><g transform="translate(0,84) rotate({e:.1f})">'
                    f'<path d="M-10,0 L10,0 L7,80 L-7,80Z" fill="{col}"/><path d="M-9,78 l-6,26 M0,80 l0,30 M9,78 l6,26" stroke="#f4f4ea" stroke-width="5" stroke-linecap="round" fill="none"/></g></g>')
        tail = f'<path d="M-30,-190 Q-170,-170 {-190 + sw * 16:.0f},-70 Q-150,-110 -20,-140Z" fill="{col}"/>'
        return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f})">{tail}'
                f'<g transform="translate(-26,-190)">{leg(sn(t * 1.5) * 4, 14)}</g><g transform="translate(34,-190)">{leg(-sn(t * 1.5) * 4 + 6, 20)}</g>'
                f'<path d="M-52,-170 Q-64,-300 -20,-350 Q40,-370 76,-330 Q80,-240 62,-170Z" fill="{col}"/>{spikes}'
                f'<path d="M-20,-190 Q10,-120 50,-180Z" fill="#a8b88a" stroke="none" opacity=".5"/>'
                f'<g transform="translate(40,-318)">{arm(aa + 8, -14)}</g>'
                f'<g transform="translate(62,-382) scale(.86) rotate({-8 + sn(t * 1.2) * 4:.1f})">{_chupa_side(t, look, mo, blink, col, col2, eyec)}</g>'
                f'<g transform="translate(22,-318)">{arm(aa - 6, -10)}</g></g></g>')
    ph = t * (5.5 if mode == "prowl" else 12.0 if mode == "run" else 3.0 if mode == "stalk" else 0)
    low = 60 if mode == "stalk" else 0
    amp = 26 if mode == "prowl" else 54 if mode == "run" else 14 if mode == "stalk" else 0
    kn = 30 if mode == "prowl" else 62 if mode == "run" else 18
    bob = (-abs(sn(ph)) * (6 if mode == "prowl" else 24)) if amp else sn(t * 1.6) * 3
    hy = -190 + low
    def leg(hx, a, k, near):
        c = col if near else col2
        return (f'<g transform="translate({hx},{hy}) rotate({a:.1f})"><path d="M-22,-6 L22,-6 L14,86 L-12,86Z" fill="{c}"/>'
                f'<g transform="translate(0,82) rotate({-k:.1f})"><path d="M-12,0 L14,0 L9,{80 - low * .5:.0f} L-9,{80 - low * .5:.0f}Z" fill="{c}"/>'
                f'<path d="M-6,{78 - low * .5:.0f} Q-6,{96 - low * .5:.0f} 18,{96 - low * .5:.0f} Q40,{94 - low * .5:.0f} 38,{86 - low * .5:.0f}Z" fill="{c}"/></g></g>')
    far = leg(-110, sn(ph + .6) * amp, max(0, sn(ph + 2)) * kn, False) + leg(110, -sn(ph + .6) * amp, max(0, sn(ph + 3.4)) * kn, False)
    near = leg(-86, -sn(ph) * amp, max(0, sn(ph + 1.4)) * kn, True) + leg(130, sn(ph) * amp, max(0, sn(ph + 2.8)) * kn, True)
    wig = sn(t * 2.6) * 16
    tail = f'<path d="M-170,{hy - 20} Q{-260 + wig:.0f},{hy - 10} {-300 + wig:.0f},{hy - 90} Q{-250 + wig:.0f},{hy - 60} -150,{hy + 20}Z" fill="{col}"/>'
    spikes = "".join(f'<path d="M{-150 + k * 52},{hy - 100 + abs(k - 3) * 4} l-14,-44 l34,38Z" fill="{col2}" stroke-width="4"/>' for k in range(7))
    body = (f'<path d="M-190,{hy - 6} Q-196,{hy - 96} -70,{hy - 104} Q50,{hy - 112} 140,{hy - 96} Q200,{hy - 76} 194,{hy - 6} Q170,{hy + 44} 50,{hy + 40} Q-100,{hy + 48} -190,{hy - 6}Z" fill="{col}"/>')
    neck = f'<path d="M110,{hy - 90} Q180,{hy - 120} 214,{hy - 100} L220,{hy - 10} Q170,{hy + 10} 130,{hy + 30}Z" fill="{col}"/>'
    head = f'<g transform="translate(206,{hy - 70 + sn(t * 1.3) * 3:.1f}) scale(.8)">{_chupa_side(t, look, mouth, blink, col, col2, eyec, 6 + sn(t * 1.2) * 3 + (14 if mode == "stalk" else 0))}</g>'
    return f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f})">{tail}{far}{body}{spikes}{neck}{near}{head}</g></g>'


def ankou(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), alpha=1.0, cloak="#15171f", edge="#3a4262", bone="#d9d5c4", eyec="#9fe8c8", scythe=True, face_only=False, turn=0.0):
    """The Ankou: tall skeleton in a long dark cloak and wide-brimmed hat, carrying a scythe. Feet at (x, y), ~600 tall. Faces RIGHT.
    mode: stand (sways, head turns slowly) | walk (glides forward) | point (free arm out) | raise (scythe lifted) | turn (head swings to face you, eyes flare).
    face_only=True: only the head+hat, centred at (x, y) (use s ~ 3-5 for close-ups). turn 0..1 pushes the head to face the viewer."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.2 if (t % 5.0) < .1 else 1.0
    hr = sn(t * .6) * 6 + look[0] * 5
    fr = turn if mode != "turn" else .5 + .5 * sn(t * .9)
    def head():
        gl = 1.0 if mode == "turn" else .75
        eyes = "".join(f'<ellipse cx="{ex + look[0] * 3 * (1 - fr):.1f}" cy="-6" rx="10" ry="{12 * blink:.1f}" fill="#0b0d12" stroke-width="3"/>'
                       f'<circle cx="{ex + look[0] * 4:.1f}" cy="-6" r="{4.5 * blink:.1f}" fill="{eyec}" stroke="none"/>' for ex in (-17, 17))
        return (f'<g transform="rotate({hr:.1f})"><g stroke="none">{glow(0, -6, 80, eyec, .22 * gl)}</g><path d="M-34,-12 Q-38,-62 0,-66 Q38,-62 34,-12 Q34,14 22,30 L-22,30 Q-34,14 -34,-12Z" fill="{bone}"/>'
                + eyes + '<path d="M0,6 l-6,14 h12Z" fill="#0b0d12" stroke-width="3"/><path d="M-20,28 v16 h40 v-16" fill="#c9c4b0"/><path d="M-12,30 v14 M0,30 v14 M12,30 v14" stroke-width="3" fill="none"/>'
                '<ellipse cx="0" cy="-56" rx="96" ry="18" fill="#12141b"/><path d="M-46,-56 Q-44,-132 0,-136 Q44,-132 46,-56Z" fill="#12141b"/><path d="M-46,-72 H46" stroke="#4a3a2a" stroke-width="8" fill="none"/></g>')
    if face_only:
        return f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" stroke="{edge}" stroke-width="4">{head()}</g>'
    sw = sn(t * 1.1) * 5
    bob = 0.0; la = ra = 0.0
    al, ar = 6 + sn(t * 1.3) * 3, -6 - sn(t * 1.3) * 3
    sa = -8 + sn(t * 1.0) * 3          # scythe-arm angle
    if mode == "walk":
        ph = t * 3.0; la, ra = sn(ph) * 22, -sn(ph) * 22; bob = -abs(sn(ph)) * 6; al = -sn(ph) * 12; sa = -8 + sn(ph) * 8; sw = sn(ph) * 8
    elif mode == "point":
        sa = -28 + sn(t * 1.5) * 4
    elif mode == "raise":
        sa = -40 + sn(t * 1.5) * 4
    leg = lambda a: f'<g transform="translate(0,-170) rotate({a:.1f})"><path d="M-10,0 L-8,160 L10,160 L12,0Z" fill="{bone}"/><path d="M-12,156 Q-14,170 10,170 Q30,170 32,162 Q20,152 12,156Z" fill="{bone}"/></g>'
    arm = lambda a: (f'<g transform="rotate({a:.1f})"><path d="M-12,0 Q-22,70 -12,128 L12,128 Q22,70 12,0Z" fill="{cloak}"/>'
                     f'<circle cx="0" cy="136" r="12" fill="{bone}"/><path d="M-8,142 l-4,22 M0,144 v24 M8,142 l4,22" stroke="{bone}" stroke-width="6" stroke-linecap="round" fill="none"/></g>')
    blade = ('<g><rect x="-6" y="-520" width="12" height="720" fill="#4a3a2a"/><path d="M0,-520 Q-130,-560 -200,-470 Q-110,-500 0,-480Z" fill="#aab4c0"/></g>')
    scy = f'<g transform="translate(0,136)">{blade}</g>' if scythe else ''
    return (f'<g opacity="{alpha:.2f}" transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" stroke="{edge}" stroke-width="5">'
            f'{leg(la)}{leg(ra)}'
            f'<path d="M-60,-440 Q-96,-220 {-116 + sw:.0f},-24 L{-70 + sw:.0f},-8 L{-40 + sw:.0f},-30 L{0 + sw:.0f},-6 L{40 + sw:.0f},-30 L{70 + sw:.0f},-8 L{116 + sw:.0f},-24 Q96,-220 60,-440Z" fill="{cloak}"/>'
            f'<g transform="translate(-48,-420)">{arm(al)}</g>'
            f'<g transform="translate(0,-492)">{head()}</g>'
            f'<g transform="translate(48,-420)"><g transform="rotate({sa:.1f})">{scy}{arm(0)}</g></g>'
            + (f'<g transform="translate(-48,-420)"></g>' if False else '') + '</g>')


def wcart(x, y, s=1.0, t=0.0, speed=1.0, flip=False, lantern=True):
    """Old wooden hand cart (the Ankou's cart), side view facing right, ~560 wide, ~420 tall, wheel bottom at (x, y). Wheel turns and creaks (wobble)."""
    sn = _m.sin
    f = -1 if flip else 1
    ang = t * 60 * speed
    wob = sn(t * 9 * speed) * 1.6
    spokes = "".join(f'<path d="M0,0 L{110 * _m.cos(_m.radians(ang + k * 45)):.1f},{110 * _m.sin(_m.radians(ang + k * 45)):.1f}" stroke="#5a4028" stroke-width="10"/>' for k in range(8))
    sw = sn(t * 2.2) * 10
    lan = (f'<g transform="translate(300,-300) rotate({sw:.1f})"><path d="M0,0 V40" stroke-width="5"/><rect x="-18" y="40" width="36" height="52" rx="6" fill="#9fe8c8" stroke-width="5"/>'
           f'{glow(0, 66, 90, "#9fe8c8", .5)}</g>') if lantern else ''
    return (f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{wob:.1f})">'
            f'<path d="M-240,-250 H260 L300,-300 H400" fill="none" stroke-width="12" stroke="#3a2a1c"/>'
            f'<path d="M-250,-260 L-210,-170 H220 L260,-260Z" fill="#6a4a30"/><path d="M-250,-260 H260" stroke-width="10"/>'
            f'<path d="M-200,-260 v90 M-100,-260 v90 M0,-260 v90 M100,-260 v90 M200,-260 v90" stroke-width="4" opacity=".6"/>'
            f'<g transform="translate(0,-120) rotate({wob:.1f})"><circle r="124" fill="#3a2a1c"/><circle r="104" fill="#6a4a30"/>{spokes}<circle r="22" fill="#2a1c12"/></g>'
            f'{lan}</g></g>')


def carriage(x, y, s=1.0, lit="#f3c555", wall="#6a2e2e", roof="#2a2224"):
    """Old railway carriage, side view, ~900 wide, ~400 tall, wheel bottoms at (x, y)."""
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-450" y="-370" width="900" height="300" rx="14" fill="{wall}"/><rect x="-460" y="-390" width="920" height="34" rx="10" fill="{roof}"/>'
    g += '<rect x="-440" y="-80" width="880" height="30" fill="#1c1a1e"/>'
    for k in range(5):
        wx = -400 + k * 170
        g += f'<rect x="{wx}" y="-310" width="110" height="130" rx="8" fill="{lit}"/><path d="M{wx + 55},-310 v130" stroke-width="4"/>'
    for wx in (-300, -180, 180, 300):
        g += f'<circle cx="{wx}" cy="-40" r="40" fill="#2a2a34"/><circle cx="{wx}" cy="-40" r="12" fill="#8a8f9a" stroke-width="3"/>'
    return g + '</g>'


# ---------------------------------------------------------------- Kelly goblin ("visitor"): silvery little man, huge ears, glowing eyes, long arms
def visitor(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), skin="#aab6bf", skin2="#7f8c97", eyec="#ffe04a", peek=1.0, tilt=0.0):
    """Rigged, animated Kentucky 'little man', ~330 units tall, faces RIGHT (flip=True: left), feet at (x, y).
    mode: stand (arms up, swaying) | hover (floats above ground, legs dangling, arms up) | walk (shuffling) | wave (one arm reaches) | peek (only head and ears; peek 0..1 = how much is up)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 6 if mode == "walk" else 0
    lift = 0.0; sway = sn(t * 1.7) * 3 + tilt; la = ra = 4.0; lk = rk = 0.0
    a1, e1 = -140 - sn(t * 3.1) * 8, -30 - sn(t * 4.3) * 10
    a2, e2 = 140 + sn(t * 2.7) * 8, 30 + sn(t * 3.9) * 10
    if mode == "hover":
        lift = 70 + sn(t * 1.9) * 20; la = sn(t * 2.3) * 12 + 8; ra = -sn(t * 2.1) * 12 + 4; lk = 20 + sn(t * 2.6) * 10; rk = 20 + sn(t * 3.0) * 10
        sway = sn(t * 1.2) * 6 + tilt
    elif mode == "walk":
        la, ra = sn(ph) * 26, -sn(ph) * 26; lk, rk = max(0, sn(ph + 1.3)) * 28, max(0, sn(ph + 4.4)) * 28
        lift = -abs(sn(ph)) * 8
        a1, e1, a2, e2 = -120 - sn(ph) * 12, -30, 120 + sn(ph) * 12, 30
    elif mode == "wave":
        a2, e2 = 20, 10; a1, e1 = -160 - sn(t * 6) * 16, -20 - sn(t * 6) * 20
    blink = 0.15 if (t % 3.4) < .12 else 1.0
    hr = sn(t * 1.1) * 5 + look[0] * 6

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><path d="M-8,0 L-9,46 L9,46 L8,0Z" fill="{skin2}"/><g transform="translate(0,44) rotate({k:.1f})">'
                f'<path d="M-8,0 L-8,42 L8,42 L8,0Z" fill="{skin2}"/><path d="M-10,38 Q-12,52 4,52 Q26,52 28,44 Q18,38 8,38Z" fill="{skin}"/></g></g>')

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-7,0 L-8,74 L8,74 L7,0Z" fill="{skin}"/><g transform="translate(0,72) rotate({e:.1f})">'
                f'<path d="M-6,0 L-7,70 L7,70 L6,0Z" fill="{skin}"/><circle cx="0" cy="72" r="9" fill="{skin2}"/>'
                f'<path d="M-6,78 l-6,26 M0,80 l0,28 M6,78 l6,26" stroke-width="4" stroke-linecap="round" fill="none"/></g></g>')

    eyes = "".join(f'<ellipse cx="{ex}" cy="-4" rx="19" ry="{22 * blink:.1f}" fill="{eyec}"/><ellipse cx="{ex + look[0] * 4:.1f}" cy="{-4 + look[1] * 3:.1f}" rx="5" ry="{12 * blink:.1f}" fill="#0d0f15" stroke="none"/>' for ex in (-26, 26))
    head = (f'<g transform="rotate({hr:.1f})"><path d="M-48,-20 L-120,-96 L-60,10Z M48,-20 L120,-96 L60,10Z" fill="{skin}"/>'
            f'<path d="M-100,-80 L-62,-4 M100,-80 L62,-4" stroke="{skin2}" stroke-width="4" fill="none"/>'
            f'<ellipse cx="0" cy="0" rx="64" ry="54" fill="{skin}"/><path d="M-30,-44 Q0,-60 30,-44" stroke="#fff" stroke-width="5" opacity=".5" fill="none"/>'
            + eyes + '<path d="M-14,34 Q0,42 14,34" stroke-width="4" fill="none"/></g>')
    body = lambda: (f'<path d="M-30,-6 Q-38,-60 -24,-112 Q0,-122 24,-112 Q38,-60 30,-6Z" fill="{skin}"/><path d="M-18,-86 Q0,-72 18,-86" stroke="{skin2}" stroke-width="4" fill="none"/>')
    if mode == "peek":
        dy = (1 - peek) * 150 + sn(t * 1.4) * 4
        return (f'<g transform="translate({x},{y + dy:.1f}) scale({f * s},{s})" {OUT}><g transform="translate(0,-210)">{head}</g></g>'
                + glow(x, y - 210 * s + dy * s, 150 * s, eyec, .22))
    o = (f'<g transform="translate({x},{y - lift:.1f}) scale({f * s},{s})" {OUT}><g transform="rotate({sway:.1f}) translate(0,0)">'
         f'<g transform="translate(-14,-98)">{leg(ra, rk)}</g><g transform="translate(-26,-208)">{arm(a2, e2)}</g>'
         f'<g transform="translate(0,-92)">{body()}</g><g transform="translate(14,-98)">{leg(la, lk)}</g>'
         f'<g transform="translate(0,-262)">{head}</g><g transform="translate(26,-208)">{arm(a1, e1)}</g></g></g>')
    return o + glow(x, y - 230 * s - lift * s, 190 * s, eyec, .13 * (1 if mode != "walk" else .6))


# ---------------------------------------------------------------- Alux: knee-high Maya guardian sprite with straw hat
def alux(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1, 0), skin="#a8714a", tunic="#ece4cf", hat="#d0b070", glowc="#9fffd0", peek=1.0, stone=0.0):
    """Rigged, animated Alux, ~250 units tall, faces RIGHT (flip=True: left), feet at (x, y).
    mode: stand (breathing, looks around) | walk | throw (winds up and flings a pebble; stone 0..1 is the pebble's flight) | whistle (cheeks puffed, head back) | wave | peek (head and hat only; peek 0..1).
    The pebble flies right (or left with flip)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 6.5 if mode == "walk" else 0
    bob = sn(t * 2.1) * 2; la = ra = 0.0; lk = rk = 0.0
    a1, e1, a2, e2 = 8 + sn(t * 1.6) * 3, -10, -8 - sn(t * 1.5) * 3, -10
    hr = sn(t * 1.2) * 4 + look[0] * 5; whist = 0.0; held = False
    if mode == "walk":
        la, ra = sn(ph) * 28, -sn(ph) * 28; lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 4.4)) * 30
        bob = -abs(sn(ph)) * 7; a1, a2 = -sn(ph) * 26, sn(ph) * 26
    elif mode == "throw":
        c = (t * 1.4) % 1.0
        wind = max(0, 1 - abs(c - .35) / .35)
        a1 = -150 + wind * 70 + (max(0, c - .5) * 2) * 150; e1 = -40 - wind * 40; held = c < .55; hr = -6; bob = -wind * 4
    elif mode == "whistle":
        whist = 1.0; a1, e1, a2, e2 = 130, 120, -130, -120; hr = -8 + sn(t * 5) * 3
    elif mode == "wave":
        a1, e1 = -150 + sn(t * 7) * 14, 16 + sn(t * 7) * 18
    blink = 0.15 if (t % 3.3) < .12 else 1.0

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><path d="M-11,0 L-12,36 L11,36 L11,0Z" fill="{skin}"/><g transform="translate(0,34) rotate({k:.1f})">'
                f'<path d="M-11,0 L-12,34 L10,34 L11,0Z" fill="{skin}"/><path d="M-13,30 Q-14,46 0,46 Q22,46 24,38 Q20,30 10,30Z" fill="#5a3a22"/></g></g>')

    def arm(a, e, st):
        g = (f'<g transform="rotate({a:.1f})"><path d="M-10,0 L-11,42 L11,42 L10,0Z" fill="{skin}"/><g transform="translate(0,40) rotate({e:.1f})">'
             f'<path d="M-9,0 L-10,38 L10,38 L9,0Z" fill="{skin}"/><circle cx="0" cy="42" r="11" fill="{skin}"/>')
        if st:
            g += '<circle cx="0" cy="52" r="8" fill="#8a8a92"/>'
        return g + '</g></g>'

    mouth = ('<ellipse cx="6" cy="22" rx="7" ry="9" fill="#2a1014" stroke-width="3"/><circle cx="-22" cy="16" r="10" fill="#b8825a" stroke="none"/><circle cx="34" cy="16" r="10" fill="#b8825a" stroke="none"/>'
             if whist else '<path d="M-8,22 q10,8 20,0" fill="none" stroke-width="4"/>')
    eyes = "".join(f'<ellipse cx="{ex}" cy="-6" rx="11" ry="{12 * blink:.1f}" fill="#fff" stroke-width="3"/><circle cx="{ex + look[0] * 4:.1f}" cy="{-6 + look[1] * 3:.1f}" r="{4.5 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>' for ex in (-16, 20))
    head = (f'<g transform="rotate({hr:.1f})"><ellipse cx="0" cy="0" rx="42" ry="40" fill="{skin}"/><path d="M4,-8 Q30,-2 34,14 Q22,16 12,6Z" fill="{skin}" stroke-width="4"/>'
            + eyes + mouth +
            f'<ellipse cx="0" cy="-34" rx="84" ry="16" fill="{hat}"/><path d="M-40,-36 Q-38,-92 0,-96 Q38,-92 40,-36Z" fill="{hat}"/>'
            f'<path d="M-40,-40 Q0,-30 40,-40" stroke="#8a2f2f" stroke-width="9" fill="none"/><path d="M-60,-34 q60,14 120,0" stroke-width="3" fill="none" opacity=".5"/></g>')
    if mode == "peek":
        dy = (1 - peek) * 130 + sn(t * 1.4) * 4
        return (f'<g transform="translate({x},{y + dy:.1f}) scale({f * s},{s})" {OUT}><g transform="translate(0,-120)">{head}</g></g>'
                + glow(x, y - 120 * s + dy * s, 130 * s, glowc, .22))
    o = (f'<g transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>'
         f'<g transform="translate(-12,-76)">{leg(ra, rk)}</g><g transform="translate(-26,-120)">{arm(a2, e2, False)}</g>'
         f'<path d="M-34,-70 Q-40,-120 -22,-148 Q0,-158 22,-148 Q40,-120 34,-70Z" fill="{tunic}"/><path d="M-36,-96 H36" stroke="#8a2f2f" stroke-width="12"/>'
         f'<g transform="translate(10,-76)">{leg(la, lk)}</g><g transform="translate(0,-160)">{head}</g><g transform="translate(26,-120)">{arm(a1, e1, held)}</g></g>')
    if mode == "throw" and not held:
        c = (t * 1.4) % 1.0; u = (c - .55) / .45
        sx = (70 + u * 700) * f; sy = -150 - u * 60 + u * u * 160
        o += f'<g transform="translate({x},{y})"><circle cx="{sx * s:.1f}" cy="{sy * s:.1f}" r="{9 * s:.1f}" fill="#8a8a92" stroke="#0d0f15" stroke-width="4"/></g>'
    return o + glow(x, y - 160 * s, 120 * s, glowc, .16)


# ---------------------------------------------------------------- Gumiho: Korean nine-tailed fox; as a fox or as a woman whose tails give her away
def _tails(n, t, col, tip, reveal, ox=0, oy=0, spread=100, L=300):
    g = ""
    for k in range(n):
        a = -spread / 2 + spread * k / (n - 1) - 90 - 20 + _m.sin(t * 1.5 + k * .8) * 7
        ln = L * (0.85 + 0.15 * _m.sin(k * 1.7))
        c = _m.cos(_m.radians(a)); sv = _m.sin(_m.radians(a))
        ex, ey = ox + c * ln, oy + sv * ln
        mx, my = ox + c * ln * .5 - sv * 50, oy + sv * ln * .5 + c * 50
        g += (f'<g opacity="{reveal:.2f}"><path d="M{ox},{oy - 14} Q{mx:.0f},{my - 30:.0f} {ex:.0f},{ey:.0f} Q{mx + 40:.0f},{my + 30:.0f} {ox},{oy + 14}Z" fill="{col}"/>'
              f'<path d="M{ex - (ex - mx) * .35:.0f},{ey - (ey - my) * .35:.0f} Q{ex + 14:.0f},{ey + 12:.0f} {ex:.0f},{ey:.0f} Q{ex - 22:.0f},{ey + 22:.0f} {ex - (ex - mx) * .35 - 16:.0f},{ey - (ey - my) * .35 + 10:.0f}Z" fill="{tip}" stroke-width="3"/></g>')
    return g


def gumiho(x, y, s=1.0, t=0.0, mode="woman", flip=False, look=(1, 0), reveal=1.0, fur="#d9a05a", tip="#f4efe4", robe="#b8d4e2", skirt="#d7a8b8", hold=None, face_only=False, eyec="#7ff0ff"):
    """Rigged, animated Gumiho, feet at (x, y), faces RIGHT (flip=True: left).
    mode: woman (~430 tall beautiful woman in a long silk dress; reveal 0..1 fades in her nine fox tails and ears) | walk (the woman glides along) | fox (a four-legged fox, ~230 tall, nine tails swaying) | foxwalk (the fox trots).
    hold='lantern' gives the woman a swinging lantern. face_only (woman): just the head, centred at (x, y), for close-ups."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.15 if (t % 3.6) < .12 else 1.0
    hr = sn(t * .9) * 3 + look[0] * 4
    glowing = reveal > .5
    # ---- fox
    if mode in ("fox", "foxwalk"):
        ph = t * 7 if mode == "foxwalk" else 0
        bob = -abs(sn(ph)) * 8 if mode == "foxwalk" else sn(t * 2) * 2

        def leg(px, a, k):
            return (f'<g transform="translate({px},-96) rotate({a:.1f})"><path d="M-12,0 L-10,50 L10,50 L12,0Z" fill="{fur}"/><g transform="translate(0,48) rotate({k:.1f})">'
                    f'<path d="M-9,0 L-8,48 L9,48 L10,0Z" fill="{fur}"/><path d="M-12,44 Q-12,58 2,58 Q22,58 22,48Z" fill="#2a1c14"/></g></g>')
        sw = 24 if mode == "foxwalk" else 0
        legs = (leg(-70, -sn(ph) * sw, max(0, sn(ph + 1.3)) * 30) + leg(70, sn(ph) * sw, max(0, sn(ph + 3.6)) * 30))
        legs2 = (leg(-48, sn(ph) * sw, max(0, sn(ph + 3.6)) * 30) + leg(92, -sn(ph) * sw, max(0, sn(ph + 1.3)) * 30))
        eyes = f'<ellipse cx="22" cy="-16" rx="9" ry="{7 * blink:.1f}" fill="{eyec if glowing else "#ffd36a"}"/><circle cx="{24 + look[0] * 2:.1f}" cy="-16" r="3" fill="#0d0f15" stroke="none"/>'
        head = (f'<g transform="rotate({hr:.1f})"><path d="M-20,-34 L-14,-92 L14,-44Z M6,-40 L26,-90 L40,-34Z" fill="{fur}"/><path d="M-14,-78 L-8,-50 L2,-52Z M24,-74 L28,-46 L34,-48Z" fill="#3a2418" stroke="none"/>'
                f'<path d="M-36,0 Q-40,-50 0,-52 Q40,-50 48,-14 L96,6 Q100,22 80,26 Q40,30 20,34 Q-26,36 -36,0Z" fill="{fur}"/>'
                f'<path d="M20,34 Q50,28 80,26 Q60,40 20,42Z" fill="{tip}" stroke-width="4"/><circle cx="96" cy="6" r="7" fill="#0d0f15" stroke="none"/>' + eyes + '</g>')
        o = (f'<g transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>{legs2}'
             + _tails(9, t, fur, tip, reveal, -92, -150, 110, 280) +
             f'<path d="M-110,-120 Q-90,-190 0,-190 Q96,-190 112,-130 Q108,-90 0,-86 Q-100,-86 -110,-120Z" fill="{fur}"/><path d="M-60,-100 Q0,-84 70,-100" stroke="{tip}" stroke-width="12" fill="none"/>'
             + legs + f'<g transform="translate(112,-146)">{head}</g></g>')
        return o + glow(x + 90 * f * s, y - 160 * s, 160 * s, eyec, .12 * reveal)
    # ---- woman
    walk = mode == "walk"
    ph = t * 3.2 if walk else 0
    bob = -abs(sn(ph)) * 6 if walk else sn(t * 1.6) * 2
    sk = sn(ph) * 8 if walk else sn(t * 1.1) * 2
    la = 6 + sn(t * 1.3) * 3; ra = -6 - sn(t * 1.4) * 3
    if walk:
        la, ra = sn(ph) * 14, -sn(ph) * 14
    if hold == "lantern":
        ra = -34 + sn(t * 1.2) * 3
    eyes = ""
    for ex in (-15, 15):
        eyes += (f'<path d="M{ex - 11},-34 Q{ex},{-44 * blink + 4:.0f} {ex + 11},-34 Q{ex},{-28:.0f} {ex - 11},-34Z" fill="{eyec if glowing else "#fff"}" stroke-width="3"/>'
                 f'<circle cx="{ex + look[0] * 3:.1f}" cy="-35" r="{3 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>')
    ears = (f'<g opacity="{reveal:.2f}"><path d="M-40,-60 L-52,-120 L-12,-84Z M40,-60 L52,-120 L12,-84Z" fill="{fur}"/><path d="M-42,-70 L-48,-106 L-24,-84Z M42,-70 L48,-106 L24,-84Z" fill="#3a2418" stroke="none"/></g>')
    head = (f'<g transform="rotate({hr:.1f})"><path d="M-46,-46 Q-52,30 -30,70 L34,70 Q54,30 46,-46Z" fill="#0b0b12"/>' + ears +
            f'<circle cx="0" cy="-34" r="42" fill="#f1e2cf"/><path d="M-44,-42 A44,44 0 0 1 44,-42 Q22,-70 0,-60 Q-24,-70 -44,-42Z" fill="#0b0b12"/>'
            + eyes + '<path d="M-7,-12 q7,5 14,0" fill="#b0404a" stroke-width="3"/><circle cx="-30" cy="-22" r="7" fill="#e8a0a0" stroke="none" opacity=".5"/><circle cx="30" cy="-22" r="7" fill="#e8a0a0" stroke="none" opacity=".5"/></g>')
    if face_only:
        return f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>{head}</g>' + glow(x, y - 20 * s, 220 * s, eyec, .14 * reveal)
    arm_l = f'<g transform="rotate({la:.1f})"><path d="M-9,0 Q-14,40 -8,92 L10,92 Q14,40 9,0Z" fill="{robe}"/><circle cx="0" cy="98" r="10" fill="#f1e2cf"/></g>'
    lant = ''
    if hold == "lantern":
        lant = (f'<g transform="translate(0,98) rotate({-ra * .5 + sn(t * 2.1) * 5:.1f})"><path d="M0,0 V26" stroke="#0d0f15" stroke-width="4"/><rect x="-18" y="26" width="36" height="50" rx="6" fill="#f3c555"/>'
                f'<rect x="-22" y="22" width="44" height="9" fill="#3a3d49"/><rect x="-22" y="72" width="44" height="9" fill="#3a3d49"/></g>')
    arm_r = f'<g transform="rotate({ra:.1f})"><path d="M-9,0 Q-14,40 -8,92 L10,92 Q14,40 9,0Z" fill="{robe}"/><circle cx="0" cy="98" r="10" fill="#f1e2cf"/>{lant}</g>'
    o = (f'<g transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>' + _tails(9, t, fur, tip, reveal, -34, -230, 120, 330) +
         f'<g transform="translate({sk * .3:.1f},0)"><path d="M-30,-232 Q-120,-120 -134,-6 Q0,14 134,-6 Q120,-120 30,-232Z" fill="{skirt}"/>'
         f'<path d="M-60,-120 Q0,-100 60,-120 M-90,-60 Q0,-40 90,-60" stroke-width="3" fill="none" opacity=".4"/></g>'
         f'<g transform="translate(0,-232)"><g transform="translate(-34,-96)">{arm_l}</g><path d="M-36,0 Q-44,-60 -30,-110 L30,-110 Q44,-60 36,0Z" fill="{robe}"/>'
         f'<path d="M-12,-110 L0,-70 L12,-110" fill="none" stroke-width="4"/><rect x="-38" y="-30" width="76" height="14" fill="#a8445a" stroke-width="4"/>'
         f'<g transform="translate(34,-96)">{arm_r}</g><g transform="translate(0,-132)">{head}</g></g></g>')
    return o + glow(x, y - 300 * s, 230 * s, eyec, .12 * reveal)


# ---------------------------------------------------------------- Golem rig (clay giant, glowing eyes, cracks)
def golem(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0, 0), eyes=1.0, clay="#9a6a4a", clay2="#7c5238", word=True):
    """Clay giant, ~660 units tall, feet at (x, y). mode: stand | walk | rage (arms flailing, shaking) | lie (on its back) | still (frozen, head bowed).
    eyes: 0 (closed) .. 1 (glowing)."""
    sn = _m.sin
    bob = lean = la = ra = lk = rk = 0.0
    al, ar, el, er = 12, -12, -10, 10
    hr = sn(t * .8) * 3 + look[0] * 5
    if mode == "walk":
        ph = t * 3.4; la, ra = sn(ph) * 20, -sn(ph) * 20
        lk, rk = max(0, sn(ph + 1.3)) * 24, max(0, sn(ph + 1.3 + _m.pi)) * 24
        bob = -abs(sn(ph)) * 16; lean = sn(ph) * 3; al, ar = 12 - sn(ph) * 20, -12 + sn(ph) * 20
    elif mode == "rage":
        al, ar = 130 + sn(t * 8) * 40, -130 - sn(t * 8 + 2) * 40; el, er = 30 + sn(t * 11) * 20, -30 - sn(t * 11) * 20
        lean = sn(t * 6) * 7; bob = -abs(sn(t * 7)) * 22; la, ra = 8 + sn(t * 7) * 12, -8 + sn(t * 7) * 12; hr = sn(t * 9) * 12
    elif mode == "still":
        hr = 14; al, ar, el, er = 5, -5, 0, 0
    elif mode == "stand":
        bob = sn(t * 1.5) * 4; al, ar = 12 + sn(t * 1.5) * 3, -12 - sn(t * 1.5) * 3
    blink = 0.1 if (t % 4.1) < .14 else 1.0
    f = -1 if flip else 1
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "lie":
        o += '<g transform="rotate(-90) translate(0,0)">'; bob = sn(t * 1.2) * 2; al, ar, el, er = 4, -4, 0, 0
    o += f'<g transform="translate(0,{bob:.1f})">'
    def leg(hx, a, k):
        return (f'<g transform="translate({hx},-250) rotate({a:.1f})"><path d="M-52,-10 L52,-10 L44,130 L-44,130Z" fill="{clay2}"/>'
                f'<g transform="translate(0,122) rotate({k:.1f})"><path d="M-44,0 L44,0 L50,100 L-50,100Z" fill="{clay2}"/>'
                f'<path d="M-62,96 Q-64,130 -40,130 L66,130 Q78,100 46,94Z" fill="{clay}"/></g></g>')
    def arm(hx, a, e):
        return (f'<g transform="translate({hx},-480) rotate({a:.1f})"><path d="M-38,-20 Q-50,60 -32,140 L32,140 Q50,60 38,-20Z" fill="{clay}"/>'
                f'<g transform="translate(0,134) rotate({e:.1f})"><path d="M-32,0 L32,0 L44,120 L-44,120Z" fill="{clay}"/>'
                f'<path d="M-50,112 Q-60,180 0,182 Q60,180 50,112Z" fill="{clay2}"/><path d="M-18,150 v28 M14,150 v28" fill="none" stroke-width="4"/></g></g>')
    o += leg(-66, la, lk) + leg(66, ra, rk)
    o += f'<g transform="rotate({lean:.1f},0,-250)">'
    o += f'<path d="M-110,-250 Q-170,-420 -140,-510 Q-70,-560 0,-550 Q70,-560 140,-510 Q170,-420 110,-250 Q0,-220 -110,-250Z" fill="{clay}"/>'
    o += '<path d="M-100,-470 l40,50 -16,40 30,44 M90,-330 l-34,-22 10,-34 M40,-520 l10,40" fill="none" stroke="#4a2e1e" stroke-width="6"/>'
    o += f'<g transform="translate(0,-540) rotate({hr:.1f})"><path d="M-78,10 Q-92,-110 0,-122 Q92,-110 78,10 Q40,40 0,38 Q-40,40 -78,10Z" fill="{clay}"/>'
    o += '<path d="M-72,-58 Q-36,-76 -8,-52 M8,-52 Q36,-76 72,-58" fill="none" stroke="#4a2e1e" stroke-width="14"/>'
    for ex in (-34, 34):
        if eyes > .05:
            o += (f'<circle cx="{ex}" cy="-38" r="{30 * eyes:.0f}" fill="#ffb23a" opacity="{.35 * eyes:.2f}" stroke="none"/>'
                  f'<ellipse cx="{ex + look[0] * 4:.1f}" cy="-38" rx="15" ry="{12 * eyes * blink:.1f}" fill="#ffd25a" stroke-width="4"/>')
        else:
            o += f'<path d="M{ex - 16},-38 h32" fill="none" stroke-width="6"/>'
    o += '<path d="M-6,-34 L-14,-8 L14,-8 L6,-34" fill="none" stroke-width="5"/>'
    o += f'<path d="M-30,14 Q0,{26 if mode == "rage" else 10} 30,14 {"Q0,44 -30,14" if mode == "rage" else ""}" fill="#2a140c" stroke-width="6"/>'
    if word:
        o += '<g transform="translate(14,16) rotate(14)"><rect x="-8" y="-4" width="42" height="18" fill="#efe6c8" stroke-width="4"/><path d="M0,5 h26" stroke="#8a6a2a" stroke-width="3"/></g>'
    o += '</g>' + arm(-140, al, el) + arm(140, ar, er) + '</g></g>'
    if mode == "lie":
        o += '</g>'
    return o + '</g>'


# ---------------------------------------------------------------- Deacon of Myrká: grey horse with ghost rider (and optional passenger)
def deacon_ride(x, y, s=1.0, t=0.0, mode="ride", flip=False, rider=True, passenger=False, hat_off=0.0, pale="#cfd8d0"):
    """Grey horse, hooves at (x, y), ~760 units tall, faces RIGHT. mode: ride (gallop) | walk | stand.
    rider: the deacon in the saddle. hat_off 0..1: hat blows away and the back of the head turns to bare bone. passenger: Gudrun behind him."""
    sn = _m.sin
    ph = t * (9.0 if mode == "ride" else 4.0 if mode == "walk" else 0)
    amp = 36 if mode == "ride" else 20 if mode == "walk" else 0
    bob = -abs(sn(ph)) * (22 if mode == "ride" else 6) + (sn(t * 1.7) * 3 if mode == "stand" else 0)
    head = sn(ph if ph else t * 1.2) * 5
    tail = (-40 if mode == "ride" else -12) + sn(t * 3) * 8
    horse, dark = "#8d97a6", "#636d7d"
    f = -1 if flip else 1
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f})">'
    def leg(hx, off, col):
        a = sn(ph + off) * amp; k = max(0, sn(ph + off + 1.5)) * amp * 1.5
        return (f'<g transform="translate({hx},-250) rotate({a:.1f})"><path d="M-30,-14 L30,-14 L18,130 L-18,130Z" fill="{col}"/>'
                f'<g transform="translate(0,124) rotate({k:.1f})"><path d="M-17,0 L17,0 L13,102 L-13,102Z" fill="{col}"/><path d="M-22,94 L22,94 L26,128 L-20,128Z" fill="#242833"/></g></g>')
    o += leg(135, 1.0, dark) + leg(-140, 3.4, dark)
    o += f'<g transform="translate(-195,-360) rotate({tail:.1f})"><path d="M0,-10 Q-120,10 -110,170 Q-60,80 20,40Z" fill="#dfe4ea"/></g>'
    o += f'<ellipse cx="0" cy="-320" rx="215" ry="105" fill="{horse}"/>'
    o += f'<path d="M110,-370 Q190,-500 215,-575 L295,-540 Q240,-420 190,-290Z" fill="{horse}"/>'
    o += (f'<g transform="translate(250,-565) rotate({head:.1f})"><path d="M-26,-30 L-20,-100 L14,-50Z" fill="{horse}"/>'
          f'<path d="M-40,-30 Q20,-70 60,-30 L150,70 Q140,110 100,100 Q20,50 -20,50Z" fill="{horse}"/><circle cx="28" cy="-6" r="11" fill="#101218"/><circle cx="31" cy="-9" r="3" fill="#fff" stroke="none"/>'
          f'<ellipse cx="124" cy="80" rx="8" ry="11" fill="#101218" stroke="none"/><path d="M-28,-44 Q-90,0 -84,90 Q-50,40 -10,10Z" fill="#dfe4ea"/></g>')
    o += '<path d="M-70,-420 Q0,-396 70,-420 L60,-360 Q0,-340 -60,-360Z" fill="#6a2e2e"/>'
    if passenger:
        fl = sn(t * 7) * 10
        o += (f'<g transform="translate(-95,-415)"><path d="M-40,-150 Q-130,{-110 + fl:.0f} -170,{-60 + fl:.0f} Q-100,-60 -40,-80Z" fill="#c98a3a"/>'
              f'<path d="M-52,20 Q-60,-110 -10,-130 Q40,-110 50,0Z" fill="#3a6a5a"/><circle cx="-4" cy="-170" r="40" fill="#e2c29a"/>'
              f'<path d="M-46,-170 Q-40,-226 4,-214 Q42,-204 36,-182 Q0,-200 -14,-170 Q-20,-140 -46,-150Z" fill="#c98a3a"/>'
              f'<ellipse cx="12" cy="-170" rx="8" ry="10" fill="#fff" stroke-width="3"/><circle cx="15" cy="-170" r="3.5" fill="#0d0f15"/><path d="M10,-146 q10,-4 18,0" fill="none" stroke-width="4"/>'
              f'<path d="M0,-90 Q60,-70 100,-70" fill="none" stroke="#3a6a5a" stroke-width="30"/></g>')
    if rider:
        sw = sn(t * 6) * 8
        o += (f'<g transform="translate(5,-405) rotate({6 + sn(ph) * 2:.1f})"><path d="M-30,-180 Q-130,{-120 + sw:.0f} -160,{-20 + sw:.0f} Q-80,-40 -30,-30Z" fill="#14171f"/>'
              f'<path d="M-52,10 Q-62,-130 -30,-190 Q10,-210 46,-186 Q66,-110 52,10Z" fill="#242a3a"/>'
              f'<path d="M-6,-6 Q60,10 62,110" fill="none" stroke="#14171f" stroke-width="44"/><path d="M44,110 h46" fill="none" stroke="#0b0c10" stroke-width="26"/>'
              f'<g transform="translate(8,-236) rotate({sn(t * 1.4) * 3:.1f})"><circle cx="0" cy="0" r="46" fill="{pale}"/>')
        if hat_off > .02:
            o += (f'<path d="M-46,4 A46,46 0 0 1 4,-46 L10,-20 L-6,-8 L2,14 L-14,26 L-10,44 Q-40,34 -46,4Z" fill="#f4efdc" opacity="{min(1, hat_off * 1.6):.2f}"/>'
                  f'<path d="M-30,-22 l12,10 -8,12 M-16,-38 l4,16" fill="none" stroke-width="4" opacity="{min(1, hat_off * 1.6):.2f}"/>')
        o += ('<ellipse cx="18" cy="-4" rx="9" ry="11" fill="#10141c" stroke-width="3"/><circle cx="20" cy="-4" r="3.5" fill="#bff4ff" stroke="none"/>'
              '<path d="M12,22 q14,3 26,-3" fill="none" stroke-width="4"/>')
        hx, hy, hrot = -hat_off * 190, -hat_off * 190 - 34, -hat_off * 200
        o += (f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({hrot:.0f})"><ellipse cx="0" cy="0" rx="70" ry="14" fill="#14171f"/><path d="M-38,-2 Q-36,-62 0,-64 Q36,-62 38,-2Z" fill="#14171f"/></g></g>')
        o += f'<path d="M0,-150 Q60,-90 130,-90" fill="none" stroke="#242a3a" stroke-width="36"/><circle cx="136" cy="-90" r="15" fill="{pale}"/><path d="M142,-92 Q220,-130 330,-120" fill="none" stroke="#3a2a22" stroke-width="7"/></g>'
    o += leg(150, 0.0, horse) + leg(-125, 2.4, horse)
    return o + '</g></g>'


# ---------------------------------------------------------------- Parachute jumper rig (man in suit, falling, then under a canopy)
def jumper(x, y, s=1.0, t=0.0, chute=0.0, suit="#2a2f3c", tie="#14141a"):
    """Man in a suit with a pack, centred on (x, y). chute 0: free fall, limbs flailing; 1: parachute open above, swinging."""
    sn = _m.sin
    fall = chute < .5
    rot = sn(t * 2.6) * 16 if fall else sn(t * 1.5) * 8
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    if not fall:
        o += f'<g transform="rotate({sn(t * 1.5) * 6:.1f},0,-420)">'
        o += '<path d="M-270,-380 Q-250,-640 0,-650 Q250,-640 270,-380 Q200,-430 135,-385 Q68,-440 0,-390 Q-68,-440 -135,-385 Q-200,-430 -270,-380Z" fill="#d8d2bc"/>'
        o += '<path d="M-135,-385 Q-110,-600 0,-650 M135,-385 Q110,-600 0,-650 M0,-390 V-650" fill="none" stroke-width="4"/>'
        o += '<path d="M-270,-380 L-34,-90 M-135,-385 L-24,-90 M135,-385 L24,-90 M270,-380 L34,-90" fill="none" stroke="#c8ccd8" stroke-width="5"/>'
    else:
        o += '<g>'
    o += f'<g transform="rotate({rot:.1f})">'
    def limb(px, py, a, e, col, end):
        return (f'<g transform="translate({px},{py}) rotate({a:.1f})"><path d="M-20,-8 L20,-8 L17,80 L-17,80Z" fill="{col}"/>'
                f'<g transform="translate(0,76) rotate({e:.1f})"><path d="M-17,0 L17,0 L14,76 L-14,76Z" fill="{col}"/><circle cx="0" cy="82" r="17" fill="{end}"/></g></g>')
    w = sn(t * 7) * (16 if fall else 4)
    o += limb(-24, 56, (38 if fall else 8) + w, -20, suit, "#111318") + limb(24, 56, (-38 if fall else -8) + w, 20, suit, "#111318")
    o += limb(-46, -70, (112 if fall else 160) + w, 25, suit, "#e2c29a") + limb(46, -70, (-112 if fall else -160) - w, -25, suit, "#e2c29a")
    o += '<rect x="-70" y="-76" width="140" height="120" rx="26" fill="#6a6a3a"/>'
    o += f'<path d="M-52,-90 Q0,-106 52,-90 L44,70 L-44,70Z" fill="{suit}"/><path d="M-18,-96 L0,-40 L18,-96Z" fill="#e8e8e0" stroke-width="4"/><path d="M-6,-84 L6,-84 L9,-20 L0,-6 L-9,-20Z" fill="{tie}" stroke-width="3"/>'
    o += ('<g transform="translate(0,-142)"><circle r="44" fill="#e2c29a"/><path d="M-44,-4 A44,44 0 0 1 44,-4 Q10,-30 -44,-4Z" fill="#2a1e16"/>'
          '<path d="M-36,-2 H-6 V16 H-36Z M6,-2 H36 V16 H6Z M-6,4 H6" fill="#101218" stroke-width="5"/><path d="M-10,28 h20" fill="none" stroke-width="4"/></g>')
    return o + '</g></g></g>'


# ---------------------------------------------------------------- Hodag rig (Wisconsin lumber-camp beast: horns, back spikes, fangs)
def hodag(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0)):
    """Rigged, animated Hodag, feet at (x, y), ~700 wide, ~430 tall, faces LEFT (flip=True faces right).
    mode: stand (breathing, tail swaying) | walk | roar (head up, jaws open, shaking) | jerk (stiff puppet twitches)."""
    sn = _m.sin
    BODY, DARK, BELLY, BONE = "#4f7a45", "#33552f", "#a8b06a", "#e8e0c4"
    walk = mode == "walk"
    ph = t * 5
    if mode == "jerk":
        k = _m.floor(t * 3.2); t = k * .9 + min(.15, (t * 3.2 - k)) * 1.5
    br = sn(t * 2) * 5
    bob = -abs(sn(ph)) * 12 if walk else 0
    shake = sn(t * 40) * 4 if mode == "roar" else 0
    mo = 0.85 + sn(t * 18) * .15 if mode == "roar" else max(0, sn(t * 1.7)) * .35
    tail = sn(t * 2.4) * 14
    hr = (16 + sn(t * 9) * 3 if mode == "roar" else sn(t * 1.1) * 6 + (sn(t * 14) * 8 if mode == "jerk" else 0))
    blink = 0.12 if (t % 3.3) < 0.12 else 1.0

    def leg(px, off, col):
        a = sn(ph + off) * 24 if walk else sn(t * 1.5 + off) * 2
        return (f'<g transform="translate({px},-130) rotate({a:.1f})"><path d="M-38,-20 Q-56,50 -30,110 L28,110 Q50,40 40,-20Z" fill="{col}"/>'
                f'<path d="M-42,102 Q-72,106 -76,132 L34,132 L30,102Z" fill="{col}"/>'
                + "".join(f'<path d="M{c},130 l-20,6 14,-22Z" fill="{BONE}" stroke-width="4"/>' for c in (-62, -36, -10)) + '</g>')

    def spike(px, py, h, a=0):
        return f'<path d="M{px - 24},{py} L{px + a},{py - h} L{px + 26},{py + 4}Z" fill="{BONE}" stroke-width="5"/>'

    o = f'<g transform="translate({x + shake:.1f},{y}) scale({-s if flip else s},{s})" {OUT}>'
    o += leg(-90, 3.1, DARK) + leg(190, 0, DARK)
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += (f'<g transform="translate(220,-200) rotate({tail:.1f})"><path d="M-20,-60 Q130,-60 220,-150 Q190,10 -20,40Z" fill="{BODY}"/>'
          + spike(60, -56, 56, 14) + spike(130, -80, 48, 18) + '<path d="M214,-146 l52,-62 -6,66 40,-14 -56,40Z" fill="#e8e0c4" stroke-width="5"/></g>')
    for i, px in enumerate((-70, 0, 70, 140, 205)):
        o += spike(px, -295 - br + abs(i - 2) * 12, 90 - abs(i - 2) * 12, 18)
    o += (f'<path d="M-170,-210 Q-120,{-320 - br} 60,{-315 - br} Q250,-300 255,-180 Q250,-80 60,-82 Q-130,-80 -170,-210Z" fill="{BODY}"/>'
          f'<path d="M-130,-140 Q40,{-60 + br} 200,-120 Q60,-95 -130,-140Z" fill="{BELLY}" stroke-width="4"/>')
    for px, py in ((20, -240), (90, -200), (160, -250), (-50, -190)):
        o += f'<circle cx="{px}" cy="{py}" r="14" fill="{DARK}" stroke="none"/>'
    o += f'<g transform="translate(-150,-230) rotate({hr:.1f})">'
    o += f'<g transform="rotate({-mo * 26:.1f})"><path d="M20,50 Q-100,60 -205,52 Q-190,100 -80,108 Q10,110 40,70Z" fill="{DARK}"/>'
    o += f'<path d="M-180,60 L-165,22 L-150,60 M-130,62 L-116,30 L-100,62" fill="{BONE}" stroke-width="4"/></g>'
    for hx, hy, dx in ((-60, -92, -50), (20, -96, 40)):
        o += f'<path d="M{hx - 24},{hy + 10} Q{hx - 20},{hy - 80} {hx + dx},{hy - 115} Q{hx + 14},{hy - 60} {hx + 28},{hy + 4}Z" fill="{BONE}"/>'
    o += f'<path d="M50,60 Q70,-100 -40,-105 Q-130,-100 -150,-40 Q-225,-34 -228,20 Q-220,48 -150,42 L30,56Z" fill="{BODY}"/>'
    o += f'<circle cx="-198" cy="0" r="9" fill="#14161b" stroke="none"/>'
    o += "".join(f'<path d="M{c},42 l12,{h} 14,{-h}Z" fill="{BONE}" stroke-width="4"/>' for c, h in ((-195, 56), (-152, 32), (-108, 30), (-66, 52)))
    for ex, ey in ((-100, -50), (-22, -58)):
        o += (f'<ellipse cx="{ex}" cy="{ey}" rx="27" ry="{25 * blink:.1f}" fill="#ffd23a" stroke-width="5"/>'
              f'<ellipse cx="{ex - 4 + look[0] * 8:.1f}" cy="{ey + look[1] * 6:.1f}" rx="6" ry="{16 * blink:.1f}" fill="#14161b" stroke="none"/>')
    o += '<path d="M-132,-86 L-68,-68 M10,-94 L-52,-76" fill="none" stroke-width="11"/></g></g>'
    o += leg(-40, 0, BODY) + leg(150, 3.1, BODY)
    return o + '</g>'


# ---------------------------------------------------------------- Bakunawa rig (giant moon-eating sea serpent)
def bakunawa(x, y, s=1.0, t=0.0, mouth=0.2, flip=False, look=(0.0, 0.0), base=(350, 900), moon_in=0.0):
    """Animated sea serpent. (x, y) = head centre, faces LEFT (flip=True faces right); the body undulates from the head
    down to `base` (offset from the head, in rig units, behind the head). mouth 0-1 = how far the jaws gape.
    moon_in 0-1 draws a glowing lump travelling down the throat."""
    sn = _m.sin
    f = -1 if flip else 1
    bx, by = base
    n = 30
    pts = []
    for i in range(n):
        u = i / (n - 1)
        wob = sn(u * 7.5 - t * 2.6) * 130 * min(1, u * 3)
        pts.append((60 + bx * u + wob, 40 + by * u + sn(t * 1.7 + u * 3) * 14, 105 - 45 * u * u))
    o = f'<g transform="translate({x},{y + sn(t * 1.7) * 14:.1f}) scale({f * s},{s})">'
    fins = "".join(f'<path d="M{px + r * .6:.0f},{py - r * .5:.0f} q{70},{-50 + sn(t * 4 + i):.0f} {100},{10} q-50,0 -80,45Z" fill="#c8563c" {OUT}/>'
                   for i, (px, py, r) in enumerate(pts) if i % 4 == 2)
    o += fins
    o += "".join(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r:.0f}" fill="#0d0f15" stroke="#0d0f15" stroke-width="14"/>' for px, py, r in pts)
    for i, (px, py, r) in reversed(list(enumerate(pts))):
        o += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r:.0f}" fill="#2f7a72"/>'
        if i % 2 == 0:
            o += f'<path d="M{px - r * .5:.0f},{py:.0f} q{r * .25:.0f},{r * .4:.0f} {r * .5:.0f},0 q{r * .25:.0f},{r * .4:.0f} {r * .5:.0f},0" fill="none" stroke="#1c4f4c" stroke-width="6"/>'
    if moon_in > 0:
        px, py, r = pts[int(min(.99, moon_in) * (n - 1))]
        o += glow(px, py, r * 2.6, "#fff4c0", .8) + f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r * .6:.0f}" fill="#fff4c0" opacity=".85"/>'
    tx, ty, _ = pts[-1]
    o += f'<path d="M{tx - 40},{ty} q90,20 170,-80 q-10,80 -60,110 q60,10 90,70 q-130,20 -220,-50Z" fill="#c8563c" {OUT}/>'
    o += f'<g {OUT}><g transform="rotate({mouth * 26 + sn(t * 1.3) * 3:.1f})">'
    # upper head
    o += '<path d="M100,-50 Q40,-150 -90,-130 Q-210,-110 -300,-55 Q-320,-20 -286,-6 L-60,2 L40,40 Q130,20 100,-50Z" fill="#37897f"/>'
    o += '<path d="M-262,-62 Q-300,-150 -250,-190 Q-248,-120 -216,-86Z" fill="#e8dcb4"/>'
    o += '<path d="M-20,-126 q40,-120 150,-130 q-70,50 -60,140Z M50,-100 q90,-70 170,-40 q-80,10 -110,80Z" fill="#c8563c"/>'
    o += "".join(f'<path d="M{k},-8 l16,50 l20,-48Z" fill="#f4efe2" stroke-width="4"/>' for k in (-278, -226, -174, -122))
    blink = 0.15 if (t % 3.1) < .13 else 1
    o += (f'<ellipse cx="-80" cy="-72" rx="38" ry="{32 * blink:.1f}" fill="#ffd23c"/>'
          f'<ellipse cx="{-84 + look[0] * 14:.1f}" cy="{-72 + look[1] * 9:.1f}" rx="8" ry="{24 * blink:.1f}" fill="#0d0f15" stroke="none"/>'
          '<path d="M-132,-122 L-36,-96" fill="none" stroke-width="12"/><circle cx="-258" cy="-42" r="10" fill="#0d0f15"/></g>')
    # lower jaw
    o += (f'<g transform="rotate({-mouth * 20:.1f})"><path d="M30,20 L-270,16 Q-280,60 -210,84 Q-60,140 60,90Z" fill="#2f7a72"/>'
          '<path d="M-250,22 Q-120,70 10,28Z" fill="#7a2a34"/>'
          + "".join(f'<path d="M{k},20 l17,-42 l18,42Z" fill="#f4efe2" stroke-width="4"/>' for k in (-250, -200, -150))
          + f'<path d="M-200,84 q-10,60 -50,{80 + sn(t * 3) * 14:.0f} M-150,104 q0,60 -20,{90 + sn(t * 3 + 1) * 14:.0f}" fill="none" stroke-width="10"/></g></g>')
    return o + '</g>'


# ---------------------------------------------------------------- calf rig and 1897 airship
def calf(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), tilt=0.0):
    """Animated calf, feet at (x, y), ~260 units tall, faces LEFT (flip=True faces right).
    mode: stand (chewing, tail swishing) | struggle (kicking, head tossing) | dangle (legs paddling in the air)."""
    sn = _m.sin
    f = -1 if flip else 1
    sp = {"stand": 1.5, "struggle": 11, "dangle": 7}[mode]
    amp = {"stand": 2, "struggle": 24, "dangle": 30}[mode]
    o = f'<g transform="translate({x},{y}) scale({f * s},{s}) rotate({tilt:.1f} 0 -150)" {OUT}>'
    for i, lx in enumerate((-80, -40, 60, 100)):
        o += (f'<g transform="translate({lx},-110) rotate({sn(t * sp + i * 1.9) * amp:.1f})"><path d="M-17,0 H17 L12,100 H-12Z" fill="#8a5434"/>'
              '<rect x="-15" y="92" width="30" height="20" fill="#1c1410"/></g>')
    o += f'<path d="M122,-180 q{50 + sn(t * sp) * 20:.0f},20 {38 + sn(t * sp) * 30:.0f},100" fill="none" stroke-width="9"/>'
    o += '<ellipse cx="14" cy="-150" rx="132" ry="74" fill="#9a603a"/><ellipse cx="44" cy="-168" rx="46" ry="32" fill="#eee2cc" stroke="none"/>'
    hr = sn(t * sp * .7) * (4 if mode == "stand" else 18)
    blink = .12 if (t % 3.4) < .12 else 1
    o += (f'<g transform="translate(-108,-196) rotate({hr:.1f})"><path d="M-40,-52 l-52,-18 q8,38 48,40Z M30,-52 l52,-18 q-8,38 -48,40Z" fill="#9a603a"/>'
          '<ellipse cx="-6" cy="-24" rx="54" ry="60" fill="#9a603a"/><ellipse cx="-8" cy="10" rx="46" ry="32" fill="#e8c4a8"/>'
          '<circle cx="-24" cy="10" r="6" fill="#0d0f15"/><circle cx="8" cy="10" r="6" fill="#0d0f15"/>')
    r = 11 if mode == "stand" else 16
    for ex in (-28, 14):
        o += (f'<ellipse cx="{ex}" cy="-38" rx="{r}" ry="{r * blink:.1f}" fill="#fff" stroke-width="3"/>'
              f'<circle cx="{ex + look[0] * 5:.1f}" cy="{-38 + look[1] * 4:.1f}" r="{5 * blink:.1f}" fill="#0d0f15" stroke="none"/>')
    return o + '</g></g>'


def airship(x, y, s=1.0, t=0.0, beings=False, beam=0.0):
    """1897-style cigar airship centred at (x, y), ~900 wide, with spinning propeller, gondola and searchlight (beam 0-1)."""
    sn = _m.sin
    o = f'<g transform="translate({x},{y + sn(t * 1.6) * 16:.1f}) scale({s}) rotate({sn(t * 1.1) * 2:.1f})" {OUT}>'
    if beam:
        sw = sn(t * 1.3) * 90
        o += f'<path d="M-170,250 L{-330 + sw:.0f},1000 L{90 + sw:.0f},1000Z" fill="#fff2b0" opacity="{.26 * beam:.2f}" stroke="none"/>'
    o += '<path d="M-250,90 L-170,200 M250,90 L170,200 M0,125 V190" fill="none" stroke="#b8a878" stroke-width="7"/>'
    o += '<ellipse rx="450" ry="135" fill="#7a8296"/><path d="M-430,-30 Q0,-80 430,-30 M-430,40 Q0,100 430,40 M-200,-120 Q-250,0 -200,120 M0,-135 V135 M200,-120 Q250,0 200,120" fill="none" stroke-width="4" opacity=".7"/>'
    o += '<path d="M370,-60 l150,-90 l-20,140Z M370,60 l150,90 l-20,-140Z" fill="#8a4a3a"/>'
    o += f'<g transform="translate(-462,0)"><ellipse rx="16" ry="{100 * abs(sn(t * 17)) + 14:.0f}" fill="#caa96a"/><circle r="20" fill="#3a3d49"/></g>'
    o += '<path d="M-210,190 H210 L170,280 H-170Z" fill="#6a4a2e"/>'
    for i, wx in enumerate((-110, 0, 110)):
        o += f'<rect x="{wx - 36}" y="202" width="72" height="56" rx="10" fill="#f3d570"/>'
        if beings:
            hx = wx + sn(t * 1.4 + i * 2) * 8
            o += (f'<path d="M{hx - 20:.0f},258 Q{hx - 30:.0f},206 {hx:.0f},208 Q{hx + 30:.0f},206 {hx + 20:.0f},258Z" fill="#23262f" stroke="none"/>'
                  f'<circle cx="{hx - 8:.0f}" cy="228" r="5" fill="#8affc0" stroke="none"/><circle cx="{hx + 9:.0f}" cy="228" r="5" fill="#8affc0" stroke="none"/>')
    o += '<circle cx="-170" cy="262" r="24" fill="#fff8d0"/>'
    return o + '</g>' + glow(x - 170 * s, y + 262 * s, 170 * s, "#fff2b0", .6)


def jorogumo(x, y, s=1.0, t=0.0, mode="woman", flip=False, look=(0.0, 0.0), reveal=0.0):
    """Rigged jorogumo, feet at (x, y), ~430 tall. mode: woman (swaying kimono woman; reveal 0-1 grows spider legs out of her
    back and turns her eyes red) | spider (full giant spider, ~500 wide, pulsing body, stepping legs, glowing eyes, silk thread)."""
    sn = _m.sin
    f = -1 if flip else 1
    sp = mode == "spider"
    L = 1.0 if sp else max(0.0, min(1.0, reveal))
    cy = -230 if sp else -260
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})">'
    if L > 0.02:
        for side in (-1, 1):
            for i in range(4):
                a = sn(t * (4 if sp else 2.2) + i * 1.7 + side) * (16 if sp else 10) * L
                kx = side * (130 + i * 45) * L
                ky = cy - (150 - i * 18) * L - a * .4
                fx = side * (190 + i * 85) * L + a
                fy = -(0 if sp else 0) - max(0, -sn(t * 4 + i * 1.7 + side)) * 24 * (1 if sp else 0)
                d = f'M{side * 30 * L:.0f},{cy:.0f} L{kx:.0f},{ky:.0f} L{fx:.0f},{fy:.0f}'
                o += f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="26" stroke-linejoin="round" stroke-linecap="round"/>'
                o += f'<path d="{d}" fill="none" stroke="#3a2c48" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>'
    if sp:
        br = sn(t * 2.2) * 6
        o += f'<path d="M0,-130 q4,60 {sn(t * 1.6) * 20:.0f},130" fill="none" stroke="#e8e8f0" stroke-width="6"/>'
        o += f'<ellipse cx="0" cy="-200" rx="{150 + br}" ry="{120 + br * .6}" fill="#2c2038" {OUT}/>'
        for k, yy in enumerate((-260, -215, -170, -125)):
            o += f'<path d="M-{110 - abs(k - 1.5) * 18:.0f},{yy} Q0,{yy + 28} {110 - abs(k - 1.5) * 18:.0f},{yy}" fill="none" stroke="#e0b030" stroke-width="12"/>'
        o += f'<ellipse cx="0" cy="-340" rx="92" ry="74" fill="#3a2c48" {OUT}/>'
        o += glow(0, -345, 120, "#ff3a4a", .35)
        for ex, ey, r in ((-46, -352, 15), (46, -352, 15), (-18, -372, 11), (18, -372, 11), (-62, -322, 8), (62, -322, 8), (-28, -330, 9), (28, -330, 9)):
            o += f'<circle cx="{ex + look[0] * 3}" cy="{ey + look[1] * 2}" r="{r}" fill="#ff4a58" stroke="#0d0f15" stroke-width="3"/>'
        mo = 6 + max(0, sn(t * 3)) * 14
        o += f'<path d="M-30,-300 l-8,{mo + 24:.0f} l20,-{mo + 6:.0f}Z M30,-300 l8,{mo + 24:.0f} l-20,-{mo + 6:.0f}Z" fill="#f4efe4" stroke="#0d0f15" stroke-width="4"/>'
        return o + '</g>'
    sw = sn(t * 1.3) * 3
    blink = .12 if (t % 3.6) < .12 else 1.0
    o += f'<g transform="rotate({sw:.1f} 0 0)">'
    o += '<path d="M-50,-380 q-70,160 -40,360 h60 l10,-300Z M50,-380 q70,160 40,360 h-60 l-10,-300Z" fill="#14101c" ' + OUT + '/>'
    o += f'<path d="M-62,-330 L62,-330 L112,-14 H-112Z" fill="#6a2a52" {OUT}/>'
    o += f'<path d="M-92,-150 H92 V-100 H-92Z" fill="#e0b030" {OUT}/>'
    o += f'<path d="M-75,-60 q75,34 150,0" fill="none" stroke="#d9a0c0" stroke-width="7"/>'
    for sd in (-1, 1):
        ar = sd * (14 + sn(t * 1.8 + sd) * 6 + L * 22)
        o += f'<g transform="translate({sd * 60},-320) rotate({ar:.1f})"><path d="M{-sd * 20},0 L{sd * 28},170 L{sd * 78},150 L{sd * 52},-4Z" fill="#8a3a68" {OUT}/><circle cx="{sd * 52}" cy="170" r="20" fill="#efd8c0" {OUT}/></g>'
    hr = sn(t * .9) * 3 + look[0] * 5
    o += f'<g transform="translate(0,-385) rotate({hr:.1f})"><path d="M-54,-10 q0,-62 54,-62 q54,0 54,62 q0,30 -20,50 h-68 q-20,-20 -20,-50Z" fill="#14101c" {OUT}/>'
    o += f'<ellipse cx="0" cy="2" rx="44" ry="52" fill="#efd8c0" {OUT}/><path d="M-48,-14 q48,-52 96,0 q-48,-24 -96,0Z" fill="#14101c" stroke="none"/>'
    ec = "#ff3a4a" if L > .5 else "#14101c"
    for ex in (-18, 18):
        o += f'<ellipse cx="{ex + look[0] * 3}" cy="0" rx="8" ry="{9 * blink:.1f}" fill="{ec}" stroke="#0d0f15" stroke-width="3"/>'
    o += f'<path d="M-14,26 q14,{10 + L * 14:.0f} 28,0" fill="none" stroke="#a0303a" stroke-width="5"/></g></g>'
    return o + '</g>'


def squonk(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), k=0.0):
    """Rigged, animated squonk (sad warty creature with loose skin), feet at (x, y), ~320 wide, ~260 tall, faces LEFT.
    mode: stand (sobbing, shaking, tears) | walk (shuffling, crying) | dissolve (k 0-1: melts into tears and bubbles)."""
    sn = _m.sin
    f = -1 if flip else 1
    walk = mode == "walk"
    ph = t * 5
    sob = sn(t * 11) * (3 if mode == "stand" else 1.5)
    bob = -abs(sn(ph)) * 8 if walk else sob
    sq = 1 - k * .88
    o = f'<g opacity="{max(0.0, 1 - k * 1.1):.2f}" transform="translate({x},{y}) scale({f * s},{s * sq:.3f})" {OUT}>'
    SK, DK = "#9a8672", "#6e5c4c"
    for i, lx in enumerate((-95, -50, 60, 105)):
        sw = sn(ph + i * 1.6) * 20 if walk else 0
        o += f'<g transform="translate({lx},-90) rotate({sw:.1f})"><path d="M-18,0 H18 L14,92 H-14Z" fill="{DK}"/><ellipse cx="0" cy="92" rx="22" ry="10" fill="{DK}"/></g>'
    o += f'<path d="M130,-150 q{50 + sn(t * 3) * 12:.0f},-10 {44 + sn(t * 3) * 10:.0f},50" fill="none" stroke-width="9"/>'
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += f'<path d="M-140,-130 Q-130,-250 0,-250 Q140,-250 150,-130 Q150,-70 90,-60 Q60,-30 20,-62 Q-30,-30 -70,-60 Q-140,-60 -140,-130Z" fill="{SK}"/>'
    o += f'<path d="M-100,-170 q60,30 120,-6 M-70,-110 q50,24 110,-4 M40,-200 q40,10 70,40" fill="none" stroke="{DK}" stroke-width="5"/>'
    for wx, wy, r in ((-30, -220, 9), (30, -230, 11), (80, -190, 8), (-80, -200, 8), (10, -150, 7), (100, -130, 9), (-40, -120, 7), (60, -100, 6)):
        o += f'<circle cx="{wx}" cy="{wy}" r="{r}" fill="#7a9a6a" stroke-width="3"/>'
    hr = sn(t * 11) * 3 + look[0] * 4 + (8 if mode == "stand" else 0)
    o += (f'<g transform="translate(-135,-150) rotate({hr:.1f})"><path d="M-30,-60 q-40,40 -30,80 q10,30 50,30 q40,0 60,-30 q10,-50 -10,-80 q-30,-20 -70,0Z" fill="{SK}"/>'
          f'<ellipse cx="-52" cy="30" rx="30" ry="22" fill="#b0948a"/><circle cx="-62" cy="30" r="5" fill="#0d0f15"/>'
          f'<path d="M-10,-52 q20,-30 50,-10 q-20,0 -50,10Z" fill="{DK}" stroke-width="3"/>')
    blink = .15 if (t % 3.2) < .12 else 1.0
    o += (f'<ellipse cx="0" cy="-12" rx="17" ry="{19 * blink:.1f}" fill="#fff" stroke-width="3"/>'
          f'<circle cx="{look[0] * 4 - 3:.1f}" cy="{-6 + look[1] * 3:.1f}" r="7" fill="#0d0f15" stroke="none"/>'
          f'<path d="M-18,-34 q18,-8 36,10" fill="none" stroke-width="5"/>')
    for j in range(3):
        u = (t * 1.1 + j / 3) % 1
        o += f'<ellipse cx="{-2 - u * 10:.1f}" cy="{6 + u * 120:.1f}" rx="6" ry="9" fill="#9fd4ff" opacity="{1 - u:.2f}" stroke="none"/>'
    o += '</g></g>'
    if k > 0:
        for j in range(7):
            u = (t * .8 + j * .17) % 1
            o += f'<circle cx="{-110 + j * 38 + sn(t * 2 + j) * 8:.0f}" cy="{-30 - u * 80 * k:.0f}" r="{10 + (j % 3) * 6}" fill="#bfe4ff" opacity="{.7 * k * (1 - u):.2f}" stroke="#4a7aa0" stroke-width="3"/>'
    return o + '</g>'


# ================================================================ 083-085 rigs: Gef, Hudson's ghost bowlers, Black Bart, stagecoach
def _cap(pts, w, col):
    d = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    return (f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="{w + 12}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def _gefhead(t, look, talk, blink, fur, fur2):
    """Front view mongoose head centred at (0,0), ~150 wide."""
    o = (f'<circle cx="-62" cy="-58" r="26" fill="{fur}"/><circle cx="62" cy="-58" r="26" fill="{fur}"/>'
         '<circle cx="-62" cy="-58" r="12" fill="#c98a7a" stroke="none"/><circle cx="62" cy="-58" r="12" fill="#c98a7a" stroke="none"/>'
         f'<path d="M-72,-20 Q-74,-74 0,-80 Q74,-74 72,-20 Q68,36 26,58 Q0,68 -26,58 Q-68,36 -72,-20Z" fill="{fur}"/>'
         f'<path d="M-32,8 Q0,-8 32,8 Q36,46 0,62 Q-36,46 -32,8Z" fill="{fur2}"/>'
         '<path d="M-60,-40 q20,-14 40,-4 M20,-44 q20,-10 40,4" fill="none" stroke-width="4" opacity=".5"/>')
    mo = 3 + talk * 26
    o += (f'<path d="M-20,34 Q0,{34 + mo:.1f} 20,34 Q0,{30 + mo * .3:.1f} -20,34Z" fill="#4a1018" stroke-width="4"/>'
          f'<path d="M-10,34 v{min(10, mo * .4):.1f} M10,34 v{min(10, mo * .4):.1f}" stroke="#fff" stroke-width="5"/>'
          '<ellipse cx="0" cy="12" rx="13" ry="10" fill="#1a1216" stroke-width="4"/>')
    for sx in (-1, 1):
        o += (f'<ellipse cx="{sx * 31}" cy="-18" rx="12" ry="{14 * blink:.1f}" fill="#fff" stroke-width="4"/>'
              f'<circle cx="{sx * 31 + look[0] * 5:.1f}" cy="{-18 + look[1] * 4:.1f}" r="{7 * blink:.1f}" fill="#0d0f15" stroke="none"/>')
        for k in (-1, 1):
            o += f'<path d="M{sx * 30},{22 + k * 6} l{sx * 60},{k * 14}" stroke-width="2.5" fill="none" opacity=".7"/>'
    return o


def gef(x, y, s=1.0, t=0.0, mode="sit", flip=False, look=(0.0, 0.0), peek=1.0, talk=None, fur="#8a7054", fur2="#b09a78", alpha=1.0):
    """Rigged Gef the mongoose, feet at (x, y). mode: sit (upright on haunches, ~340 tall, talking, swaying) | peek (head + paws over a ledge,
    head centre at (x, y), peek 0-1 how far it has popped up; draw a ledge in fg) | run (side view scurry facing RIGHT, ~330 long).
    talk: 0-1 mouth opening (None = automatic chatter in sit/peek)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = .12 if (t % 3.3) < .13 else 1.0
    if talk is None:
        talk = (abs(sn(t * 13)) * (.55 + .35 * sn(t * 2.1))) if mode in ("sit", "peek") else 0.0
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "run":
        ph = t * 15
        o += _cap([(-95, -80), (-190 - sn(t * 6) * 10, -92 + sn(t * 9) * 12), (-300, -70 + sn(t * 7) * 26)], 30, fur)
        for lx, p0 in ((-85, 0), (-55, 1.6), (70, 3.1), (95, 4.6)):
            a = sn(ph + p0) * 32
            o += _cap([(lx, -70), (lx + a, -34), (lx + a * 1.5, 0)], 20, fur2)
        o += f'<ellipse cx="0" cy="{-78 + sn(ph) * 4:.1f}" rx="118" ry="44" fill="{fur}"/><path d="M-70,-100 q60,-14 130,0" fill="none" stroke="{fur2}" stroke-width="8"/>'
        o += (f'<g transform="translate(118,{-92 + sn(ph) * 4:.1f}) rotate({sn(ph) * 4:.1f})"><path d="M-30,-34 Q30,-50 80,-6 Q86,8 60,16 Q10,34 -30,22Z" fill="{fur}"/>'
              f'<circle cx="82" cy="-2" r="9" fill="#1a1216" stroke-width="3"/><circle cx="26" cy="-14" r="9" fill="#0d0f15" stroke="none"/>'
              f'<circle cx="-14" cy="-34" r="16" fill="{fur}"/></g></g>')
        return o
    if mode == "peek":
        e = (1 - peek) * 190
        bob = sn(t * 3.1) * 4
        o += f'<g transform="translate(0,{e + bob:.1f}) rotate({sn(t * 1.7) * 4 + look[0] * 5:.1f})">{_gefhead(t, look, talk, blink, fur, fur2)}</g>'
        for sx in (-1, 1):
            o += _cap([(sx * 40, 130 + e), (sx * 56, 86 + e + bob), (sx * 44, 70 + e + bob)], 22, fur2) if peek > .6 else ''
        return o + '</g>'
    # sit: upright on haunches
    br = sn(t * 2.2) * 5
    sway = sn(t * 1.3) * 3 + look[0] * 3
    o += _cap([(70, -12), (150, -20), (190, -70 + sn(t * 2) * 12), (170, -120)], 26, fur)
    o += f'<g transform="rotate({sway:.1f},0,-10)">'
    o += f'<ellipse cx="-58" cy="-22" rx="56" ry="28" fill="{fur2}"/><ellipse cx="58" cy="-22" rx="56" ry="28" fill="{fur2}"/>'
    o += f'<path d="M-82,-30 Q-96,-150 -50,-220 Q0,-250 50,-220 Q96,-150 82,-30 Q0,-6 -82,-30Z" fill="{fur}"/>'
    o += f'<path d="M-40,-150 Q0,-120 40,-150 Q30,-60 0,-50 Q-30,-60 -40,-150Z" fill="{fur2}" opacity=".8"/>'
    o += f'<g transform="translate(0,{-282 + br:.1f}) rotate({sn(t * .9) * 4 + look[0] * 6:.1f})">{_gefhead(t, look, talk, blink, fur, fur2)}</g>'
    arm = 14 + (sn(t * 7) * 12 if talk > .2 else 0)
    for sx in (-1, 1):
        o += _cap([(sx * 56, -208 + br), (sx * (80 + arm), -160), (sx * 22, -138)], 22, fur)
        o += f'<circle cx="{sx * 22}" cy="-138" r="14" fill="{fur2}" stroke-width="4"/>'
    return o + '</g></g>'


def _ninepin(x, y, fall=0.0, s=1.0, k=0):
    ang = fall * (70 + (k % 3) * 25) * (1 if k % 2 else -1)
    return (f'<g transform="translate({x + fall * (30 + k * 6) * (1 if k % 2 else -1):.0f},{y}) rotate({ang:.0f},0,0) scale({s})"><path d="M-10,0 Q-18,-34 -8,-62 Q-20,-82 -4,-100 Q0,-104 4,-100 Q20,-82 8,-62 Q18,-34 10,0Z" fill="#e8dcc0" stroke="#0d0f15" stroke-width="4"/>'
            '<path d="M-8,-58 h16" stroke="#8a2a2a" stroke-width="4"/></g>')


def bowler(x, y, s=1.0, t=0.0, mode="bowl", flip=False, look=(1.0, 0.0), alpha=.88, period=4.5, off=0.0, pins=False, ball=True,
           coat="#4a6a7a", pants="#8a7a50", skin="#a9c8bc", hat="#3a4a5a", beard="#d8e0dc"):
    """Ghostly little Dutch sailor, ~330 tall, feet at (x, y), faces RIGHT. mode: bowl (rolls a ball down the lane every `period` s, lane runs
    ~800 units to the right; pins=True draws 9 pins that get knocked down) | stare (faces you, glowing eyes, swaying) | stand | drink (raises a flagon)."""
    sn = _m.sin
    f = -1 if flip else 1
    u = ((t + off) / period) % 1
    bob = sn(t * 1.6) * 3
    a = 8 + sn(t * 1.6) * 3          # throwing arm angle (positive swings backward)
    lean = 0.0
    if mode == "bowl":
        if u < .35:
            k = u / .35; a = 8 + 72 * k; lean = -6 * k
        elif u < .5:
            k = (u - .35) / .15; a = 80 - 160 * k * k; lean = -6 + 22 * k
        else:
            k = min(1, (u - .5) / .3); a = -80 + 70 * k; lean = 16 - 14 * k
    elif mode == "drink":
        a = -150 + sn(t * 2) * 6
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if pins:
        for k, (px, py) in enumerate(((820, 0), (870, -22), (870, 22), (920, -44), (920, 0), (920, 44), (970, -22), (970, 22), (1020, 0))):
            fall = 0.0
            if u > .88:
                fall = min(1, (u - .88) / .08)
            elif u < .35:
                fall = 1.0 - min(1, u / .3)
            o += _ninepin(px, py * .35 - 4, fall, 1.0, k)
        if ball and u > .5:
            bx = 100 + min(1, (u - .5) / .38) * 700
            o += f'<ellipse cx="{bx:.0f}" cy="-26" rx="26" ry="26" fill="#3a2a22"/><path d="M{bx - 16:.0f},-34 q10,-10 22,-4" stroke="#8a7a6a" stroke-width="4" fill="none"/>'
    legs = 0 if mode != "walk" else 1
    o += _cap([(-26, -120 + bob), (-30, -62), (-34, -8)], 34, pants) + _cap([(28, -120 + bob), (30, -62), (36, -8)], 34, pants)
    o += '<ellipse cx="-34" cy="-2" rx="34" ry="14" fill="#1a1a22"/><ellipse cx="42" cy="-2" rx="34" ry="14" fill="#1a1a22"/>'
    o += f'<g transform="translate(0,{bob:.1f}) rotate({lean:.1f},0,-120)">'
    o += _cap([(-34, -230), (-40, -190), (-46, -150 + a * .3)], 28, coat) if mode != "stare" else ''
    o += f'<path d="M-62,-250 Q-80,-160 -66,-100 L70,-100 Q84,-160 62,-250 Q0,-276 -62,-250Z" fill="{coat}"/><path d="M0,-250 V-104" stroke-width="4" fill="none"/>'
    o += '<circle cx="0" cy="-200" r="6" fill="#d8c48a" stroke-width="3"/><circle cx="0" cy="-160" r="6" fill="#d8c48a" stroke-width="3"/>'
    sh = (30, -232)
    if mode == "stare":
        o += _cap([(-50, -236), (-72, -180), (-60, -130)], 28, coat) + _cap([(50, -236), (72, -180), (60, -130)], 28, coat)
        o += (f'<g transform="translate(0,-292) rotate({sn(t * 1.1) * 4:.1f})"><path d="M-56,16 Q-62,-60 0,-66 Q62,-60 56,16 Q40,76 0,96 Q-40,76 -56,16Z" fill="{beard}"/>'
              f'<path d="M-50,-8 Q-52,-56 0,-60 Q52,-56 50,-8 Q30,20 0,20 Q-30,20 -50,-8Z" fill="{skin}"/>'
              f'<path d="M-92,-52 Q0,-110 92,-52 L72,-38 Q0,-70 -72,-38Z" fill="{hat}"/><path d="M-52,-56 Q0,-130 52,-56Z" fill="{hat}"/>'
              + ''.join(f'<ellipse cx="{ex}" cy="-24" rx="13" ry="{10 * (.15 if (t % 4.3) < .12 else 1):.1f}" fill="#eaffd0" stroke-width="3"/><circle cx="{ex}" cy="-24" r="{16 + sn(t * 3) * 2:.0f}" fill="#bfffa0" opacity=".3" stroke="none"/>' for ex in (-24, 24))
              + '<path d="M-14,2 q14,14 28,0" fill="none" stroke-width="4"/></g>')
        return o + '</g></g>'
    hold = _cap([sh, (sh[0] + 40 * _m.sin(_m.radians(-a)), sh[1] + 40 * _m.cos(_m.radians(a))),
                 (sh[0] + 86 * _m.sin(_m.radians(-a)), sh[1] + 86 * _m.cos(_m.radians(a)))], 28, coat)
    hx, hy = sh[0] + 92 * _m.sin(_m.radians(-a)), sh[1] + 92 * _m.cos(_m.radians(a))
    o += hold + f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="15" fill="{skin}" stroke-width="4"/>'
    if mode == "bowl" and ball and u < .5:
        o += f'<ellipse cx="{hx + 6:.1f}" cy="{hy + 18:.1f}" rx="26" ry="26" fill="#3a2a22"/>'
    if mode == "drink":
        o += f'<rect x="{hx - 14:.1f}" y="{hy - 40:.1f}" width="30" height="48" rx="6" fill="#8a6a3a" stroke-width="4"/>'
    # head, profile
    hr = sn(t * 1.1) * 3 + (-8 if mode == "bowl" and .35 < u < .5 else 0)
    o += (f'<g transform="translate(16,-292) rotate({hr:.1f})"><path d="M-44,10 Q-52,-50 0,-60 Q50,-56 52,-14 L76,6 Q56,16 48,14 Q46,60 6,92 Q-36,70 -44,10Z" fill="{beard}"/>'
          f'<path d="M-40,-4 Q-44,-50 0,-56 Q44,-54 50,-14 L74,4 Q54,10 44,2 Q30,14 6,8 Q-24,10 -40,-4Z" fill="{skin}"/>'
          f'<path d="M-86,-48 Q0,-104 92,-44 L70,-30 Q0,-58 -66,-30Z" fill="{hat}"/><path d="M-46,-50 Q0,-124 46,-50Z" fill="{hat}"/>'
          f'<ellipse cx="22" cy="-24" rx="11" ry="{9 * (.15 if (t % 4.3) < .12 else 1):.1f}" fill="#eaffd0" stroke-width="3"/><circle cx="22" cy="-24" r="{15 + sn(t * 3) * 2:.0f}" fill="#bfffa0" opacity=".3" stroke="none"/>'
          '<path d="M16,10 q16,8 32,-2" fill="none" stroke-width="4"/></g>')
    o += _cap([(-24, -226), (-34, -180), (-40, -140)], 26, coat) if mode == "bowl" else ''
    return o + '</g></g>'


def bart(x, y, s=1.0, t=0.0, mode="stand", flip=False, alpha=1.0, look=(1.0, 0.0), sack=True, hatc="#2a2a2e", duster="#a99a78", duster2="#7e7058"):
    """Black Bart: long duster, derby hat over a flour sack with eye holes, shotgun. ~480 tall, feet at (x, y), faces RIGHT.
    mode: stand (gun low, breathing) | aim (shotgun levelled forward, steady) | walk | write (bowed, scribbling on a paper) | tip (raises his hat)."""
    sn = _m.sin
    f = -1 if flip else 1
    br = sn(t * 1.7) * 3
    ph = t * 5.2
    la = ra = lk = rk = 0.0
    bob = 0.0
    head_dy = 0.0
    if mode == "walk":
        la, ra = sn(ph) * 26, -sn(ph) * 26
        lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 1.3 + _m.pi)) * 30
        bob = -abs(sn(ph)) * 9
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    sw = sn(t * 2.1) * 4 + (la * .4)
    for hx, a, k, col in ((-18, la, lk, "#2a2a34"), (22, ra, rk, "#33333f")):
        kn = (hx + _m.sin(_m.radians(-a)) * 80, -150 + _m.cos(_m.radians(a)) * 80 + bob)
        ft = (kn[0] + _m.sin(_m.radians(-a + k)) * 80 * -1 * -1, min(0, kn[1] + 74))
        o += _cap([(hx, -170 + bob), kn, (kn[0] - k * .5, -12)], 30, col) + f'<ellipse cx="{kn[0] - k * .5 + 16:.0f}" cy="-6" rx="36" ry="14" fill="#1a1612"/>'
    o += f'<g transform="translate(0,{bob:.1f})">'
    # duster
    o += (f'<path d="M-60,-370 Q-78,-250 -72,-100 Q{-30 + sw:.0f},-70 {20 + sw:.0f},-92 Q{70 + sw:.0f},-78 {90 + sw:.0f},-104 Q70,-250 56,-370 Q0,-396 -60,-370Z" fill="{duster}"/>'
          f'<path d="M0,-380 V-98" stroke-width="4" fill="none"/><path d="M-72,-110 q40,22 90,0" fill="none" stroke="{duster2}" stroke-width="8"/>'
          f'<path d="M-50,-380 Q0,-340 50,-380 L40,-400 Q0,-380 -40,-400Z" fill="{duster2}"/>')
    gun = None
    if mode == "aim":
        tr = sn(t * 17) * .8
        gun = ((-40, -318 + br), (250, -330 + tr + br))
        arms = [[(-10, -350), (50, -300), (30, -314)], [(20, -352), (110, -330), (150, -330 + tr)]]
    elif mode == "walk":
        gun = ((60, -300), (-20, -470))
        arms = [[(10, -350), (40, -300), (60, -300)], [(10, -350), (20, -320), (34, -378)]]
    elif mode == "write":
        sc = sn(t * 14) * 9
        gun = ((-40, -170), (-150, -60))
        arms = [[(10, -350), (60, -300), (84, -300)], [(10, -350), (90, -310), (96 + sc, -296 + sn(t * 11) * 4)]]
    elif mode == "tip":
        k = (sn(t * 2.2) + 1) / 2
        gun = ((-40, -170), (-150, -60))
        arms = [[(10, -350), (30, -290), (24, -230)], [(10, -350), (60, -420 + k * 20), (24 + k * 18, -470 + k * 20)]]
    else:
        gun = ((-10, -230 + br), (120, -330 + br))
        arms = [[(10, -350), (50, -290), (34, -246 + br)], [(10, -350), (70, -300), (98, -300 + br)]]
    if gun:
        (gx0, gy0), (gx1, gy1) = gun
        o += _cap([(gx0, gy0), (gx1, gy1)], 14, "#4a4a52") + _cap([(gx0, gy0 + 14), (gx0 + (gx1 - gx0) * .4, gy0 + 14 + (gy1 - gy0) * .4)], 24, "#6a4a30")
    for pts in arms:
        o += _cap(pts, 30, duster) + f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="15" fill="#d8bd96" stroke-width="4"/>'
    if mode == "write":
        o += '<g transform="translate(116,-290) rotate(-8)"><rect x="-6" y="-64" width="80" height="100" fill="#efe6c8" stroke-width="4"/><path d="M8,-44 h52 M8,-24 h44 M8,-4 h56 M8,16 h38" stroke="#3a2a18" stroke-width="4"/></g>'
        head_dy = 22
    # head: flour sack + derby
    hr = sn(t * .9) * 3 + look[0] * 3 + (12 if mode == "write" else 0)
    o += f'<g transform="translate(6,{-420 + head_dy}) rotate({hr:.1f})">'
    bl = .15 if (t % 4.0) < .12 else 1.0
    if sack:
        o += ('<path d="M-46,30 Q-56,-30 -34,-62 Q0,-84 34,-62 Q58,-30 46,30 Q0,44 -46,30Z" fill="#cdbd90"/>'
              '<path d="M-44,26 q44,20 88,0" fill="none" stroke="#8a7a50" stroke-width="7"/>'
              '<path d="M-20,-30 v40 M16,-20 v30" fill="none" stroke="#a8986c" stroke-width="3"/>')
        for ex in (-18, 22):
            o += f'<ellipse cx="{ex}" cy="-12" rx="11" ry="{13 * bl:.1f}" fill="#0d0f15" stroke-width="3"/><circle cx="{ex + look[0] * 3:.1f}" cy="{-12 + look[1] * 2:.1f}" r="3.5" fill="#fff" stroke="none"/>'
    else:
        o += ('<path d="M-44,28 Q-54,-30 -34,-60 Q0,-80 34,-60 Q56,-30 46,28 Q30,52 0,56 Q-30,52 -44,28Z" fill="#e2c29a"/>'
              '<path d="M-40,20 Q0,70 42,20 Q30,60 0,64 Q-30,60 -40,20Z" fill="#8a8478"/><path d="M-30,30 Q0,16 32,30" fill="none" stroke="#8a8478" stroke-width="8"/>')
        for ex in (-18, 22):
            o += f'<ellipse cx="{ex}" cy="-10" rx="8" ry="{9 * bl:.1f}" fill="#fff" stroke-width="3"/><circle cx="{ex + look[0] * 3:.1f}" cy="-10" r="4" fill="#0d0f15" stroke="none"/>'
    hat_up = -30 if mode == "tip" and sn(t * 2.2) > .2 else 0
    o += (f'<g transform="translate(0,{hat_up})"><path d="M-62,-52 Q0,-76 66,-52 Q0,-34 -62,-52Z" fill="{hatc}"/><path d="M-38,-56 Q-36,-112 4,-114 Q44,-112 44,-56Z" fill="{hatc}"/>'
          '<path d="M-36,-70 H42" stroke="#555" stroke-width="6"/></g></g>')
    return o + '</g></g>'


def _horse(x, y, s, t, phase, trot=1.0, col="#6a4a34", mane="#2a1c14", flip=False, head_toss=0.0):
    sn = _m.sin
    ph = t * 9 * trot + phase
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    for lx, p0, c in ((-110, 0, col), (110, 3.1, col), (-70, 1.6, "#58402c"), (70, 4.7, "#58402c")):
        a = sn(ph + p0) * 26 * trot
        kn = (lx + a * 1.3, -110 + 6)
        o += _cap([(lx, -170), kn, (kn[0] - abs(a) * .6 + a * .4, -8 - max(0, sn(ph + p0 + 1.2)) * 24 * trot)], 26, c)
    bob = sn(ph * 2) * 4 * trot
    o += f'<g transform="translate(0,{bob:.1f})"><ellipse cx="0" cy="-200" rx="170" ry="72" fill="{col}"/>'
    o += _cap([(-170, -220), (-230 - sn(t * 3 + phase) * 14, -170), (-240, -80)], 20, mane)
    nk = head_toss * -10
    o += (f'<path d="M110,-220 Q160,-290 190,-300 L214,-270 Q170,-230 150,-170Z" fill="{col}"/><path d="M120,-232 Q150,-300 176,-300 Q150,-250 130,-196Z" fill="{mane}" stroke="none"/>'
          f'<g transform="translate(196,-292) rotate({22 + nk})"><path d="M-30,-20 Q10,-34 60,0 Q64,22 30,28 Q-20,30 -30,-20Z" fill="{col}"/><circle cx="-4" cy="-8" r="6" fill="#0d0f15" stroke="none"/><path d="M-20,-26 l-6,-26 l22,18Z" fill="{col}"/></g></g></g>')
    return o


def stagecoach(x, y, s=1.0, t=0.0, mode="trot", flip=False, lit="#f3c555", body="#7a2c2c"):
    """Old Wells-Fargo-style stagecoach with a team of two horses, side view facing RIGHT, ~1500 wide, wheel bottoms at (x, y).
    mode: trot (wheels turn, horses trot) | stop (rocking, horses stamping and tossing heads)."""
    sn = _m.sin
    f = -1 if flip else 1
    tr = 1.0 if mode == "trot" else 0.0
    rock = sn(t * 8) * 2.5 * tr + (sn(t * 2.3) * 1.2 if tr == 0 else 0)
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    o += _horse(1260, -10, 1.0, t, 0.0, tr or .25, head_toss=sn(t * 3) if not tr else 0) + _horse(960, -10, 1.0, t, 1.7, tr or .25, "#8a8a8e", "#3a3a40")
    o += '<path d="M600,-250 L1200,-250" stroke-width="8" fill="none"/>'
    o += f'<g transform="translate(0,{rock:.1f})">'
    o += f'<path d="M-30,-330 H620 L600,-100 H-10Z" fill="{body}"/><path d="M-60,-330 Q290,-480 650,-330Z" fill="#2c2224"/>'
    o += f'<rect x="20" y="-300" width="150" height="130" rx="10" fill="{lit}"/><rect x="250" y="-300" width="150" height="130" rx="10" fill="{lit}"/><rect x="460" y="-300" width="110" height="130" rx="10" fill="{lit}"/>'
    o += '<path d="M-10,-120 H600" stroke="#d8c48a" stroke-width="8" fill="none"/>'
    o += '<rect x="-90" y="-250" width="80" height="120" rx="8" fill="#5a4030"/>'
    # driver
    dr = sn(t * 8) * 3 * tr
    o += (f'<g transform="translate(540,{-400 + dr:.1f})"><rect x="-50" y="-6" width="100" height="24" fill="#3a2a1c" stroke-width="5"/><path d="M-30,0 Q-40,-80 0,-110 Q40,-80 30,0Z" fill="#4a5a6a"/><circle cx="0" cy="-130" r="26" fill="#e2c29a"/>'
          '<path d="M-38,-140 Q0,-186 38,-140Z" fill="#2a2420"/><path d="M-30,-60 L180,-40" stroke="#3a2a1c" stroke-width="8" fill="none"/></g>')
    o += '</g>'
    for wx, r in ((60, 130), (480, 120)):
        ang = t * 150 * tr
        sp = ''.join(f'<path d="M0,0 L{r * .92 * _m.cos(_m.radians(ang + k * 30)):.1f},{r * .92 * _m.sin(_m.radians(ang + k * 30)):.1f}" stroke="#d8c48a" stroke-width="7"/>' for k in range(12))
        o += f'<g transform="translate({wx},{-r + 6})"><circle r="{r}" fill="none" stroke="#3a2a1c" stroke-width="18"/><circle r="{r}" fill="none" stroke="#6a4a30" stroke-width="8"/>{sp}<circle r="16" fill="#2a1c12"/></g>'
    return o + '</g>'


# ---------------------------------------------------------------- Lambton Worm rig (spline body, lamprey mouth, big eyes)
def _spline(pts, n=12):
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1], p[i], p[i + 1], p[i + 2]
        steps = max(4, int(_m.hypot(c[0] - b[0], c[1] - b[1]) / n))
        for k in range(steps):
            u = k / steps
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u
                                    + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def wyrm(pts, t=0.0, r0=20, r1=80, wiggle=14, speed=4.0, head=True, mouth=0.4, look=(0.0, 0.0),
         col="#2f4a34", belly="#6a8452", eyec="#ffd23a", hs=None):
    """Rigged, animated worm-serpent along control points pts (tail first, head last). Radius grows r0 -> r1.
    The body ripples with time, the head blinks, looks around and opens a round mouth full of needle teeth (mouth 0-1).
    head=False draws only a body piece (use it to wrap coils behind / in front of another actor)."""
    sn = _m.sin
    q = _spline(pts); n = len(q)
    body = []
    for i, (px, py) in enumerate(q):
        ax, ay = q[max(0, i - 1)]; bx, by = q[min(n - 1, i + 1)]
        d = _m.hypot(bx - ax, by - ay) or 1
        w = sn(i * 0.32 - t * speed) * wiggle * (1 if i < n - 6 else 0.5)
        r = r0 + (r1 - r0) * (i / max(1, n - 1)) ** 0.6
        body.append((px - (by - ay) / d * w, py + (bx - ax) / d * w, r))
    o = '<g stroke="none">'
    o += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 6:.1f}" fill="#0d0f15"/>' for x, y, r in body)
    o += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}"/>' for x, y, r in body)
    for i in range(3, n - 2, 4):
        x, y, r = body[i]
        o += f'<circle cx="{x:.1f}" cy="{y + r * .38:.1f}" r="{r * .42:.1f}" fill="{belly}" opacity=".85"/>'
        o += f'<circle cx="{x:.1f}" cy="{y - r * .45:.1f}" r="{r * .17:.1f}" fill="#1b2c1e"/>'
    o += '</g>'
    if not head:
        return o
    hx, hy, r = body[-1]; px, py, _ = body[max(0, n - 7)]
    ang = _m.degrees(_m.atan2(hy - py, hx - px))
    k = (hs or r1) / 80
    flipv = -1 if abs(ang) > 90 else 1
    blink = 0.1 if (t % 3.1) < 0.14 else 1.0
    jaw = 24 + 46 * max(0.0, min(1.0, mouth)) + sn(t * 5) * 4
    o += f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({ang + sn(t * 1.7) * 4:.1f}) scale({k:.3f},{k * flipv:.3f})" {OUT}>'
    o += f'<path d="M-50,-78 Q40,-112 120,-62 Q160,0 120,66 Q40,108 -50,78Z" fill="{col}"/>'
    o += f'<path d="M-30,-72 L-52,-132 L4,-90 L20,-146 L50,-88" fill="{belly}"/>'
    o += f'<ellipse cx="124" cy="6" rx="{jaw * .55:.1f}" ry="{jaw:.1f}" fill="#3a0c14"/>'
    for i in range(12):
        a = i / 12 * 6.283
        ex, ey = 124 + _m.cos(a) * jaw * .55, 6 + _m.sin(a) * jaw
        o += (f'<path d="M{ex - 7 * _m.sin(a):.1f},{ey + 7 * _m.cos(a):.1f} L{124 + _m.cos(a) * jaw * .22:.1f},{6 + _m.sin(a) * jaw * .45:.1f} '
              f'L{ex + 7 * _m.sin(a):.1f},{ey - 7 * _m.cos(a):.1f}Z" fill="#f0ead2" stroke-width="2"/>')
    o += f'<ellipse cx="40" cy="-46" rx="30" ry="{30 * blink:.1f}" fill="{eyec}"/>'
    o += f'<ellipse cx="{46 + look[0] * 9:.1f}" cy="{-46 + look[1] * 9:.1f}" rx="7" ry="{20 * blink:.1f}" fill="#0d0f15" stroke="none"/>'
    o += '<path d="M2,-82 Q40,-92 74,-66" fill="none" stroke-width="9"/>'
    return o + '</g>'


# ---------------------------------------------------------------- Poe Toaster rig (black coat, wide hat, white scarf, silver-tipped cane)
def rose(x, y, s=1.0, rot=0.0):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s})" {OUT}><path d="M0,0 Q6,50 0,100" fill="none" stroke="#2f5a34" stroke-width="9"/>'
            '<path d="M2,48 q30,-18 40,4 q-22,16 -40,-4z" fill="#2f5a34" stroke-width="3"/>'
            '<circle r="30" fill="#c1202c"/><path d="M-14,-6 q14,-18 28,0 q-6,20 -20,12 q-6,-10 8,-12" fill="none" stroke-width="4"/></g>')


def bottle(x, y, s=1.0, rot=0.0):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s})" {OUT}><path d="M-34,0 V-92 Q-34,-112 -13,-124 V-168 H13 V-124 Q34,-112 34,-92 V0Z" fill="#3a5a44"/>'
            '<path d="M-31,-4 V-52 H31 V-4Z" fill="#a8641e" stroke="none"/><rect x="-26" y="-88" width="52" height="40" fill="#e8dfc4" stroke-width="4"/>'
            '<rect x="-15" y="-184" width="30" height="18" fill="#c9a24a" stroke-width="4"/></g>')


def toaster(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(1.0, 0.0), alpha=1.0, items=True):
    """Rigged, animated midnight visitor, feet at (x, y), ~520 units tall, faces +x.
    mode: walk (cane taps) | stand (breathing, looks around) | kneel (down at the grave) | toast (kneeling, raises a glass)
    | place (kneeling, lays the roses down) | face (head and shoulders only, centred at x, y)."""
    sn = _m.sin
    coat, coat2, skin = "#15161f", "#262838", "#d9bf9c"
    blink = 0.1 if (t % 3.4) < 0.13 else 1.0
    walk = mode == "walk"
    kn = mode in ("kneel", "toast", "place")
    ph = t * 4.4
    bob = -abs(sn(ph)) * 10 if walk else sn(t * 1.6) * 3
    drop = 108 if kn else 0
    hr = sn(t * .8) * 4 + (10 if mode in ("kneel", "place") else 0) + look[1] * 6
    f = -1 if flip else 1

    def head():
        h = f'<g transform="rotate({hr:.1f})"><rect x="-16" y="-14" width="32" height="30" fill="{skin}"/><circle cx="0" cy="-42" r="45" fill="{skin}"/>'
        h += '<path d="M-46,-50 Q-46,-6 -20,2 L-30,-60Z" fill="#8a8e9c" stroke-width="4"/>'
        h += '<path d="M-45,-66 H45 V-40 Q0,-52 -45,-40Z" fill="#000" opacity=".45" stroke="none"/>'
        for ex in (-3, 27):
            h += (f'<ellipse cx="{ex}" cy="-42" rx="9" ry="{8 * blink:.1f}" fill="#f4f1e6" stroke-width="3"/>'
                  f'<circle cx="{ex + look[0] * 4:.1f}" cy="{-42 + look[1] * 3:.1f}" r="{3.6 if blink > .5 else .5}" fill="#0d0f15" stroke="none"/>')
        h += '<path d="M-48,-22 Q0,-30 50,-24 Q54,14 12,22 Q-34,24 -46,6Z" fill="#eef0f2"/><path d="M-30,-2 Q10,8 44,-6" fill="none" stroke="#9aa0ac" stroke-width="4"/>'
        h += f'<ellipse cx="2" cy="-72" rx="100" ry="18" fill="{coat}"/><path d="M-48,-74 Q-50,-144 2,-146 Q52,-144 52,-74Z" fill="{coat}"/>'
        h += '<path d="M-48,-90 Q2,-80 52,-90" fill="none" stroke="#4a4e66" stroke-width="10"/>'
        return h + '</g>'

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" opacity="{alpha}" {OUT}>'
    sw = sn(t * 2.6) * 9
    if mode == "face":
        o += f'<g transform="translate(0,{sn(t * 1.5) * 3:.1f})"><path d="M-130,200 Q-120,40 -40,20 H40 Q120,40 130,200Z" fill="{coat}"/>'
        o += f'<path d="M-34,16 Q-50,100 {-30 + sw:.0f},170 L{10 + sw:.0f},168 Q-8,90 14,20Z" fill="#eef0f2"/>'
        o += f'<g transform="translate(0,12)">{head()}</g></g></g>'
        return o
    if kn:
        o += f'<path d="M-30,-96 L-96,-22 L-30,-10 L0,-66Z" fill="{coat2}"/><ellipse cx="-102" cy="-14" rx="34" ry="14" fill="#0d0f15"/>'
        o += f'<path d="M0,-96 L84,-92 L78,-8 L48,-8 L48,-56 L4,-52Z" fill="{coat2}"/><ellipse cx="76" cy="-8" rx="38" ry="14" fill="#0d0f15"/>'
    else:
        for side, p in ((-22, 0.0), (22, _m.pi)):
            a = sn(ph + p) * 24 if walk else 0
            o += (f'<g transform="translate({side},-180) rotate({a:.1f})"><path d="M-19,0 L-17,176 L17,176 L19,0Z" fill="{coat2}"/>'
                  '<path d="M-18,166 Q-18,186 4,184 Q42,184 40,174 Q34,164 17,162Z" fill="#0d0f15"/></g>')
    o += f'<g transform="translate(0,{bob + drop:.1f})">'
    sl = sn(ph) * 8 if walk else 0
    hem = -34 - drop
    o += f'<path d="M-60,-332 Q0,-356 60,-332 L{86 + sl:.0f},{hem} Q0,{hem + 22} {-86 + sl:.0f},{hem}Z" fill="{coat}"/>'
    o += f'<path d="M2,-320 L{8 + sl:.0f},{hem}" fill="none" stroke="#3a3d52" stroke-width="5"/><path d="M-30,-338 L2,-280 L34,-338" fill="{coat2}"/>'
    o += f'<path d="M-26,-340 Q-56,-290 {-44 + sw:.0f},-200 L{-14 + sw:.0f},-204 Q-26,-280 4,-334Z" fill="#eef0f2"/>'
    o += f'<g transform="translate(0,-346)">{head()}</g>'
    # far arm
    if mode == "place":
        hx, hy = 130 + sn(t * 1.5) * 8, -150 + sn(t * 1.5) * 20
        far = _arm3(-40, -300, hx, hy, coat, 30, 110, 110, 1) + (rose(hx + 8, hy - 78, .9, 12) + rose(hx - 24, hy - 66, .85, -14) + rose(hx + 40, hy - 56, .8, 34) if items else "")
        far += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="19" fill="#eef0f2"/>'
    else:
        a = sn(ph) * 36 if walk else 0
        far = _arm3(-46, -300, -70 - a, -170, coat, 30, 76, 76, 1) + f'<circle cx="{-70 - a:.1f}" cy="-168" r="18" fill="#eef0f2"/>'
    # near arm
    if mode == "toast":
        lift = min(1.0, (t % 7.0) / 1.4) if False else 1.0
        hx, hy = 128 + sn(t * 1.3) * 6, -352 + sn(t * 2.0) * 10
        near = _arm3(44, -300, hx, hy, coat, 30, 96, 96, 1)
        near += (f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({sn(t * 2) * 5:.1f})"><path d="M-30,-74 H30 Q28,-22 0,-20 Q-28,-22 -30,-74Z" fill="#cfe2ee" opacity=".92"/>'
                 '<path d="M-26,-52 H26 Q22,-24 0,-23 Q-22,-24 -26,-52Z" fill="#c4761e" stroke="none"/><path d="M0,-20 V22 M-22,24 H22" fill="none"/></g>')
        near += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="19" fill="#eef0f2"/>'
    else:
        hx = 104 + (sn(ph) * 26 if walk else 0); hy = -196
        near = _arm3(44, -300, hx, hy, coat, 30, 80, 80, -1)
        tipx, tipy = hx + 30 + (sn(ph) * 14 if walk else 0), -6 - drop - bob
        near += (f'<path d="M{hx:.1f},{hy:.1f} L{tipx:.1f},{tipy:.1f}" fill="none" stroke="#0d0f15" stroke-width="20"/>'
                 f'<path d="M{hx:.1f},{hy:.1f} L{tipx:.1f},{tipy:.1f}" fill="none" stroke="#4a3426" stroke-width="10"/>'
                 f'<circle cx="{hx:.1f}" cy="{hy - 10:.1f}" r="17" fill="#dfe6f0"/><circle cx="{tipx:.1f}" cy="{tipy:.1f}" r="9" fill="#dfe6f0" stroke-width="3"/>')
        near += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="18" fill="#eef0f2"/>'
    return o + far + near + '</g></g>'


def raven(x, y, s=1.0, t=0.0, flip=False):
    """Perched raven (feet at x, y): bobs, turns its head, caws and ruffles a wing."""
    sn = _m.sin
    hr = sn(t * 1.4) * 12; caw = max(0.0, sn(t * 2.3)) ** 6 * 16
    wing = max(0.0, sn(t * .9)) ** 8 * -26
    blink = 0.1 if (t % 2.7) < 0.12 else 1.0
    o = f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})" {OUT}>'
    o += '<path d="M-14,0 v-34 M20,0 v-34" fill="none" stroke="#6a6e7c" stroke-width="9"/>'
    o += '<path d="M-70,-52 L-150,-18 L-132,-4 L-40,-36Z" fill="#12141c"/>'
    o += '<ellipse cx="0" cy="-70" rx="72" ry="52" transform="rotate(-20 0 -70)" fill="#1a1d29"/>'
    o += f'<g transform="translate(14,-86) rotate({wing:.1f})"><path d="M0,0 Q-80,-6 -118,52 Q-50,56 6,26Z" fill="#262a3c"/></g>'
    o += (f'<g transform="translate(42,-108) rotate({hr:.1f})"><circle cx="8" cy="-16" r="36" fill="#1a1d29"/>'
          f'<path d="M36,-30 L92,{-14 - caw * .4:.1f} L36,-10Z" fill="#4a4e5c"/><path d="M36,-10 L84,{-6 + caw:.1f} L34,2Z" fill="#3a3e4c"/>'
          f'<ellipse cx="18" cy="-24" rx="9" ry="{9 * blink:.1f}" fill="#ffd23a" stroke-width="3"/><circle cx="20" cy="-24" r="{4 if blink > .5 else .5}" fill="#0d0f15" stroke="none"/></g>')
    return o + '</g>'


# ---------------------------------------------------------------- Nacken rig (water spirit with a fiddle); also usable as a human fiddler
def _violin(x, y, rot=0.0, s=1.0, wood="#a85a24"):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s})" {OUT}>'
            f'<path d="M-6,-30 Q30,-44 40,-24 Q34,-6 50,0 Q34,6 40,24 Q30,44 -6,30 Q-40,38 -50,0 Q-40,-38 -6,-30Z" fill="{wood}"/>'
            '<rect x="44" y="-8" width="80" height="16" fill="#2a1a12" stroke-width="4"/><circle cx="130" cy="0" r="12" fill="#2a1a12" stroke-width="4"/>'
            '<path d="M-26,0 H124" fill="none" stroke="#efe6c8" stroke-width="3"/><path d="M-4,-16 q10,6 0,12 M-4,4 q10,6 0,12" fill="none" stroke-width="3"/></g>')


def fiddler(x, y, s=1.0, t=0.0, pose="sit", flip=False, look=(0.0, 0.0), play=True, skin="#9fc4b0", hair="#1f4a3c",
            shirt="#d5ddd6", pants="#2f4a52", weeds=True, eyec="#8ff0ff", mouth=0.0, tempo=1.0, longhair=True):
    """Rigged, animated violin player. Faces +x. pose: sit (x,y = seat, legs hang below) | stand (x,y = feet) | face (head only, centred at x,y).
    play=True bows the fiddle in time and sways; play=False lowers fiddle and bow."""
    sn = _m.sin
    blink = 0.1 if (t % 3.6) < 0.13 else 1.0
    bow = sn(t * 5.2 * tempo)
    sway = sn(t * 2.1 * tempo) * (5 if play else 1.5)
    f = -1 if flip else 1

    def head(rot):
        h = f'<g transform="rotate({rot:.1f})">'
        if longhair:
            w = sn(t * 1.7) * 8
            h += (f'<path d="M-30,-96 Q-86,-70 -70,10 Q-96,60 {-76 + w:.0f},128 Q-46,110 -44,70 Q-34,100 {-14 + w * .5:.0f},110 L-6,-20Z" fill="{hair}"/>'
                  f'<path d="M30,-96 Q66,-70 56,-4 Q76,40 {60 + w:.0f},90 Q34,70 36,30Z" fill="{hair}"/>')
        h += f'<circle cx="0" cy="-48" r="50" fill="{skin}"/>'
        h += f'<path d="M-52,-52 Q-54,-108 2,-104 Q56,-102 50,-50 Q30,-84 8,-78 Q-14,-90 -30,-68 Q-40,-72 -52,-52Z" fill="{hair}"/>'
        for ex in (-8, 26):
            h += (f'<ellipse cx="{ex}" cy="-46" rx="11" ry="{11 * blink:.1f}" fill="#f4f8f4" stroke-width="3"/>'
                  f'<circle cx="{ex + look[0] * 4:.1f}" cy="{-46 + look[1] * 4:.1f}" r="{5 if blink > .5 else .5}" fill="{eyec if weeds else "#2a3a52"}" stroke-width="2"/>'
                  f'<circle cx="{ex + look[0] * 4:.1f}" cy="{-46 + look[1] * 4:.1f}" r="{2 if blink > .5 else 0}" fill="#0d0f15" stroke="none"/>')
        h += '<path d="M-22,-66 l24,6 M14,-60 l24,-8" fill="none" stroke-width="5"/>' if weeds else '<path d="M-20,-64 q12,-6 22,0 M16,-64 q12,-6 22,0" fill="none" stroke-width="4"/>'
        if mouth > .25:
            h += f'<ellipse cx="12" cy="-16" rx="13" ry="{6 + 16 * mouth:.1f}" fill="#2a1014" stroke-width="4"/>'
        else:
            h += '<path d="M-6,-20 q18,14 36,-2" fill="none" stroke-width="5"/>'
        if weeds:
            h += (f'<path d="M-44,-84 q-26,30 -14,66 M18,-100 q34,6 40,38" fill="none" stroke="#6a9a3a" stroke-width="9"/>'
                  f'<circle cx="-58" cy="-14" r="9" fill="#8ab84a" stroke-width="3"/><circle cx="60" cy="-60" r="8" fill="#8ab84a" stroke-width="3"/>')
        return h + '</g>'

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if pose == "face":
        return o + f'<g transform="translate(0,{48 + sn(t * 1.3) * 4:.1f})">{head(sn(t * .9) * 6)}</g></g>'
    if pose == "sit":
        kick = sn(t * 2.1 * tempo) * 7
        for i, dx in enumerate((-8, 32)):
            kx, ky = 92 + dx, 6 + i * 6
            o += _arm3(dx - 14, -8, kx + 20, ky + 100 + (kick if i else -kick) * .6, pants, 36, 108, 108, -1)
            o += f'<ellipse cx="{kx + 34}" cy="{ky + 108 + (kick if i else -kick) * .6:.1f}" rx="28" ry="12" fill="{skin}"/>'
        base = 0
    else:
        for dx in (-26, 26):
            o += f'<path d="M{dx - 18},-168 L{dx - 15},-8 L{dx + 15},-8 L{dx + 18},-168Z" fill="{pants}"/><ellipse cx="{dx + 10}" cy="-8" rx="32" ry="13" fill="#14161b"/>'
        base = -166
    o += f'<g transform="translate(0,{base}) rotate({sway:.1f})">'
    o += f'<path d="M-52,4 Q-66,-90 -46,-150 Q0,-176 46,-150 Q62,-90 50,4Z" fill="{shirt}"/><path d="M-16,-162 L2,-120 L22,-162" fill="{skin}"/>'
    if weeds:
        o += '<path d="M-50,-20 q30,30 20,52 M-4,4 q-6,26 8,40 M40,-4 q-18,24 -4,46" fill="none" stroke="#6a9a3a" stroke-width="9"/>'
    o += f'<g transform="translate(0,-162)">{head(sway * .8 + (10 if play else 0) + look[1] * 5)}</g>'
    if play:
        vx, vy = 70, -140
        o += _violin(vx, vy, 4, 1.0)
        o += _arm3(-36, -138, vx + 74, vy + 6, shirt, 27, 92, 92, -1) + f'<circle cx="{vx + 74}" cy="{vy + 6}" r="16" fill="{skin}"/>'
        off = bow * 44
        bx0, by0 = vx + 8 - 20 - off * .45, vy - 100 + off
        bx1, by1 = vx + 8 + 40 - off * .45 * -1 * 0, vy + 96 + off
        bx0, by0, bx1, by1 = vx - 22 + off * .35, vy - 66 + off, vx + 34 + off * .35, vy + 76 + off
        hx, hy = bx1, by1
        o += f'<path d="M{bx0:.1f},{by0:.1f} L{bx1:.1f},{by1:.1f}" fill="none" stroke="#efe6c8" stroke-width="8"/>'
        o += _arm3(34, -134, hx, hy, shirt, 27, 82, 82, 1) + f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="16" fill="{skin}"/>'
    else:
        o += _violin(-70, -20, 100, .9) + _arm3(-36, -138, -66, -30, shirt, 27, 70, 70, 1) + f'<circle cx="-66" cy="-30" r="16" fill="{skin}"/>'
        o += _arm3(34, -134, 96, -50, shirt, 27, 70, 70, -1) + f'<circle cx="96" cy="-50" r="16" fill="{skin}"/><path d="M96,-50 L186,16" fill="none" stroke="#efe6c8" stroke-width="8"/>'
    return o + '</g></g>'


def notes(x, y, t=0.0, n=6, col="#9ff0e0", spread=260, rise=420, s=1.0, drift=1.0, seed=0):
    """Music notes floating up and away from (x, y)."""
    o = ""
    for i in range(n):
        u = (t * .32 + i / n + seed * .13) % 1.0
        nx = x + drift * u * spread + _m.sin(u * 9 + i * 2) * 46
        ny = y - u * rise
        op = min(1.0, u * 5) * min(1.0, (1 - u) * 2.5)
        o += (f'<g transform="translate({nx:.1f},{ny:.1f}) scale({s}) rotate({_m.sin(t * 2 + i) * 12:.1f})" opacity="{op:.2f}">'
              f'<path d="M14,0 V-70 q26,6 30,30" fill="none" stroke="#0d0f15" stroke-width="15"/><path d="M14,0 V-70 q26,6 30,30" fill="none" stroke="{col}" stroke-width="7"/>'
              f'<ellipse cx="0" cy="2" rx="19" ry="14" transform="rotate(-20)" fill="{col}" stroke="#0d0f15" stroke-width="5"/></g>')
    return o


# ================================================================ 089-091 rigs: Grootslang, horse and rider
def _gem(x, y, r=30, col="#9fe8ff", rot=0.0):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})"><path d="M{-r},{-r * .25:.0f} L{-r * .5:.0f},{-r * .8:.0f} L{r * .5:.0f},{-r * .8:.0f} L{r},{-r * .25:.0f} L0,{r}Z" fill="{col}" stroke="#0d0f15" stroke-width="5"/>'
            f'<path d="M{-r},{-r * .25:.0f} H{r} M{-r * .5:.0f},{-r * .8:.0f} L0,{r} L{r * .5:.0f},{-r * .8:.0f}" fill="none" stroke="#eefcff" stroke-width="3"/></g>')


def gem(x, y, r=30, col="#9fe8ff", rot=0.0):
    return _gem(x, y, r, col, rot)


def sparkle(x, y, r=24, t=0.0, ph=0.0, col="#eefcff"):
    k = max(0.0, _m.sin(t * 4 + ph))
    q = r * (.35 + .65 * k)
    return (f'<path d="M{x},{y - q:.1f} L{x + q * .22:.1f},{y - q * .22:.1f} L{x + q:.1f},{y} L{x + q * .22:.1f},{y + q * .22:.1f} L{x},{y + q:.1f} '
            f'L{x - q * .22:.1f},{y + q * .22:.1f} L{x - q:.1f},{y} L{x - q * .22:.1f},{y - q * .22:.1f}Z" fill="{col}" stroke="none" opacity="{.35 + .65 * k:.2f}"/>')


def _slanghead(t, look, trumpet, blink, skin, skin2):
    """Front view elephant-like head with diamond eyes, centred at (0,0), ~560 wide."""
    sn = _m.sin
    o = ""
    flap = sn(t * 1.9) * 9 + trumpet * 10
    for d in (-1, 1):
        o += (f'<g transform="translate({d * 92},-40) scale({d},1) rotate({-flap:.1f})"><path d="M0,-40 Q120,-150 196,-70 Q236,20 160,104 Q100,150 20,66Z" fill="{skin}"/>'
              f'<path d="M30,-20 Q110,-100 160,-52 Q188,10 134,70 Q92,100 36,46Z" fill="{skin2}" stroke-width="4"/></g>')
    o += f'<path d="M-124,-40 Q-134,-170 0,-176 Q134,-170 124,-40 Q112,60 66,100 Q0,128 -66,100 Q-112,60 -124,-40Z" fill="{skin}"/>'
    o += f'<path d="M-70,-148 q40,-18 70,0 q30,-18 70,0 M-40,-112 q40,-14 80,0" fill="none" stroke="{skin2}" stroke-width="7"/>'
    for d in (-1, 1):
        ex = d * 58
        o += (f'<ellipse cx="{ex}" cy="-48" rx="42" ry="{34 * blink:.1f}" fill="#0d0f15"/>')
        if blink > .5:
            o += _gem(ex + look[0] * 9, -48 + look[1] * 7, 28, "#8ff4ff")
        o += f'<path d="M{ex - d * 46},-66 L{ex + d * 48},-104" fill="none" stroke-width="13"/>'
    # tusks
    for d in (-1, 1):
        o += f'<path d="M{d * 62},58 Q{d * 150},150 {d * 112},250 Q{d * 106},170 {d * 34},96Z" fill="#efe6c8"/>'
    # trunk: chain of circles-segments that sways, curls up when trumpeting
    pts = [(0.0, 20.0)]
    ang = 0.0
    for i in range(9):
        ang = sn(t * 2.2 - i * .55) * (5 + i * 2.6) - trumpet * i * i * 2.4
        a = _m.radians(ang)
        px, py = pts[-1]
        pts.append((px + 34 * _m.sin(a), py + 34 * _m.cos(a)))
    for i in range(len(pts) - 1):
        w = 88 - i * 6
        o += f'<path d="M{pts[i][0]:.1f},{pts[i][1]:.1f} L{pts[i + 1][0]:.1f},{pts[i + 1][1]:.1f}" fill="none" stroke="#0d0f15" stroke-width="{w + 12}"/>'
    for i in range(len(pts) - 1):
        w = 88 - i * 6
        o += f'<path d="M{pts[i][0]:.1f},{pts[i][1]:.1f} L{pts[i + 1][0]:.1f},{pts[i + 1][1]:.1f}" fill="none" stroke="{skin}" stroke-width="{w}"/>'
    for i in range(1, len(pts) - 1):
        px, py = pts[i]; w = (88 - i * 6) * .34
        o += f'<path d="M{px - w:.1f},{py:.1f} q{w:.1f},10 {w * 2:.1f},0" fill="none" stroke="{skin2}" stroke-width="5"/>'
    if trumpet > .3:
        o += f'<path d="M-50,92 Q0,{110 + 40 * trumpet:.0f} 50,92 Q0,100 -50,92Z" fill="#4a1018"/>'
    return o


def grootslang(x, y, s=1.0, t=0.0, mode="rise", flip=False, look=(0.0, 0.0), rise=1.0, trumpet=0.0, skin="#6a7a62", skin2="#4a5848"):
    """Rigged, animated Grootslang (elephant head, diamond eyes, serpent body). Coils rest at (x, y); ~760 tall.
    mode: rise (neck sways up out of the coils; rise 0-1 sets height) | head (head only, centred at x,y)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = .12 if (t % 3.4) < .14 else 1.0
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "head":
        return o + f'<g transform="translate({sn(t * .8) * 14:.1f},{sn(t * 1.5) * 8:.1f}) rotate({sn(t * .9) * 4:.1f})">{_slanghead(t, look, trumpet, blink, skin, skin2)}</g></g>'
    hh = 560 * max(.05, rise)
    sway = sn(t * 1.3) * 60
    neck = []
    for i in range(13):
        u = i / 12
        neck.append((sn(u * _m.pi * 1.7 + t * 1.3) * 90 * (1 - u * .4) + sway * u, -40 - hh * u))
    # back coil + tail
    tw = sn(t * 3) * 40
    o += _cap([(150, -30), (280, -10), (350, -80 + tw * .3), (400 + tw * .4, -160 + tw)], 52, skin2)
    o += f'<ellipse cx="0" cy="-46" rx="250" ry="84" fill="{skin}"/>'
    o += _cap(neck, 130, skin)
    for i in range(1, 12):
        px, py = neck[i]
        o += f'<path d="M{px - 34:.0f},{py:.0f} q34,22 68,0" fill="none" stroke="#c9c08a" stroke-width="12"/>'
    o += f'<ellipse cx="-16" cy="-10" rx="270" ry="66" fill="{skin2}"/>'
    o += f'<path d="M-250,-20 Q-10,44 240,-16" fill="none" stroke="#c9c08a" stroke-width="16"/>'
    for k in range(-4, 5):
        o += f'<path d="M{k * 52 - 22},{-30} q22,20 44,0" fill="none" stroke="{skin}" stroke-width="7"/>'
    hx, hy = neck[-1]
    o += f'<g transform="translate({hx:.1f},{hy - 30:.1f}) rotate({sn(t * 1.1) * 7 + look[0] * 5:.1f})">{_slanghead(t, look, trumpet, blink, skin, skin2)}</g>'
    return o + '</g>'


def rider(x, y, s=1.0, t=0.0, speed=1.0, flip=False, horse="#7a5236", mane="#2a1c16", coat="#3a3f4e", hair="#e8e4da", hat="#4a3a2a", wave=False):
    """Rigged horse with an old gentleman in the saddle (white moustache). Hooves at (x, y), ~600 wide, faces RIGHT.
    speed 0 = standing (breathing, tail swishing, head nodding); >0 = walking."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 4.6 * speed
    bob = -abs(sn(ph)) * 10 if speed else sn(t * 1.6) * 3
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'

    def leg(px, off, col):
        a = sn(ph + off) * 24 if speed else 0
        k = max(0, sn(ph + off + 1.7)) * 42 if speed else 0
        return (f'<g transform="translate({px},{-190 + bob:.1f}) rotate({a:.1f})"><path d="M-30,-20 L30,-20 L16,96 L-16,96Z" fill="{col}"/>'
                f'<g transform="translate(0,90) rotate({k:.1f})"><path d="M-15,0 H15 L12,{82 - bob:.0f} H-12Z" fill="{col}"/>'
                f'<path d="M-18,{80 - bob:.0f} H18 L24,{100 - bob:.0f} H-24Z" fill="#14161b"/></g></g>')

    o += leg(-130, _m.pi, "#5a3a26") + leg(120, 0, "#5a3a26")
    o += (f'<path d="M-180,{-260 + bob:.0f} Q{-270 + sn(t * 3) * 24:.0f},{-220 + bob:.0f} {-240 + sn(t * 3) * 40:.0f},{-90 + bob:.0f} '
          f'Q-220,{-200 + bob:.0f} -160,{-220 + bob:.0f}Z" fill="{mane}"/>')
    o += f'<g transform="translate(0,{bob:.1f})"><path d="M-190,-250 Q-120,-300 0,-272 Q120,-300 188,-258 Q210,-170 130,-148 Q0,-124 -130,-148 Q-215,-170 -190,-250Z" fill="{horse}"/></g>'
    o += leg(-150, 0, horse) + leg(150, _m.pi, horse)
    nod = sn(ph * 2) * 4 if speed else sn(t * 1.2) * 6
    o += (f'<g transform="translate(150,{-250 + bob:.0f}) rotate({nod:.1f})"><path d="M-40,10 Q0,-110 70,-170 L130,-140 Q90,-70 66,34Z" fill="{horse}"/>'
          f'<path d="M-30,0 Q-6,-110 66,-180 L88,-164 Q30,-100 4,-8Z" fill="{mane}"/>'
          f'<path d="M62,-176 Q112,-190 170,-112 Q196,-70 160,-62 Q120,-70 86,-112Z" fill="{horse}"/>'
          f'<path d="M72,-170 L68,-226 L104,-180Z" fill="{horse}"/>'
          f'<circle cx="108" cy="-138" r="{9 if (t % 3.1) > .12 else 2}" fill="#fff" stroke-width="4"/><circle cx="111" cy="-138" r="4" fill="#0d0f15" stroke="none"/>'
          '<circle cx="168" cy="-84" r="6" fill="#0d0f15" stroke="none"/></g>')
    # rider
    rb = bob * 1.2
    o += f'<g transform="translate(-10,{-268 + rb:.1f})">'
    o += f'<path d="M-70,-6 Q0,-24 74,-6 L66,26 Q0,40 -62,26Z" fill="#7a2c2c"/>'
    o += f'<path d="M-24,-20 Q50,-10 66,40 L56,128 L24,126 L30,50 L-30,22Z" fill="#2a2a34"/><path d="M22,120 H58 Q96,124 92,142 H24Z" fill="#14161b"/>'
    o += f'<g transform="rotate({3 + sn(ph) * 2:.1f})"><path d="M-48,0 Q-60,-90 -36,-146 Q6,-166 44,-144 Q60,-80 40,0Z" fill="{coat}"/>'
    look = sn(t * .7) * 6
    o += (f'<g transform="translate(2,-190) rotate({look:.1f})"><circle r="44" fill="#e2c29a"/>'
          f'<path d="M-44,-2 Q-52,30 -26,34 Q-30,10 -26,-14Z" fill="{hair}" stroke-width="4"/>'
          f'<circle cx="8" cy="-4" r="7" fill="#fff" stroke-width="3"/><circle cx="34" cy="-4" r="7" fill="#fff" stroke-width="3"/>'
          f'<circle cx="11" cy="-4" r="3" fill="#0d0f15" stroke="none"/><circle cx="36" cy="-4" r="3" fill="#0d0f15" stroke="none"/>'
          f'<path d="M-4,-20 q14,-8 26,0 M28,-20 q10,-6 20,2" fill="none" stroke="{hair}" stroke-width="7"/>'
          f'<path d="M24,16 Q6,6 -10,28 Q10,24 24,24 Q38,24 56,28 Q42,6 24,16Z" fill="{hair}" stroke-width="3"/>'
          f'<ellipse cx="0" cy="-34" rx="76" ry="15" fill="{hat}"/><path d="M-40,-36 Q-38,-92 0,-86 Q38,-92 40,-36Z" fill="{hat}"/></g>')
    if wave:
        o += _arm3(24, -122, 96 + sn(t * 5) * 18, -236, coat, 30, 80, 80, 1) + f'<circle cx="{96 + sn(t * 5) * 18:.0f}" cy="-236" r="17" fill="#e2c29a"/>'
    else:
        o += _arm3(14, -116, 110, -40, coat, 30, 80, 80, 1) + '<circle cx="110" cy="-40" r="17" fill="#e2c29a"/><path d="M110,-40 Q180,-20 244,-80" fill="none" stroke="#3a2418" stroke-width="7"/>'
    return o + '</g></g></g>'



# ================================================================ 092-094 rigs: Snallygaster, ghost nun
def snallygaster(x, y, s=1.0, t=0.0, mode="perch", flip=False, look=(1, 0), body_c="#4a5640", belly="#b0ad7c", wing_c="#6b4e44"):
    """Snallygaster (Maryland folklore): reptile-bird with bat wings, long metal beak with teeth, ONE eye in the middle of
    its forehead, little tentacles under the jaw and a long spade tail. Faces RIGHT (flip=True: left).
    (x, y) = feet (perch/screech) or roughly under the body (fly/glide); ~560 tall perched, ~900 wide wings open.
    mode: perch (wings half folded, breathing, head turning) | screech (wings raised, beak wide open, shaking)
          | fly (strong wing beats, legs tucked) | glide (wings spread, slow sway)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.12 if (t % 3.1) < .13 else 1.0
    lx, ly = look
    flying = mode in ("fly", "glide")
    if mode == "fly":
        wa = -32 + sn(t * 5.0) * 58; bob = sn(t * 5.0 + 1.3) * 22; tilt = sn(t * 5.0) * 3; jaw = 4 + 4 * max(0, sn(t * 2))
    elif mode == "glide":
        wa = -12 + sn(t * 1.4) * 8; bob = sn(t * 1.2) * 10; tilt = -4 + sn(t * .9) * 2; jaw = 6
    elif mode == "screech":
        wa = 6 + sn(t * 8) * 7; bob = sn(t * 30) * 3; tilt = -6; jaw = 30 + sn(t * 11) * 6
    else:
        wa = -62 + sn(t * 1.3) * 4; bob = sn(t * 1.6) * 3; tilt = 0; jaw = 3 if (t % 5) > .4 else 12
    hr = (-14 + sn(t * 9) * 2) if mode == "screech" else sn(t * .8) * 7 + ly * 5

    ws = 1.25 if mode == "perch" else 1.6

    def wing(near):
        c = wing_c if near else "#4a3630"
        ang = wa if near else wa * .85 - 6
        bones = "M0,0 L-70,-280 L-140,-380 M-70,-280 L-210,-310 M-70,-280 L-300,-230 M-70,-280 L-330,-110"
        return (f'<g transform="translate({-20 if near else 10},-270) rotate({ang:.1f}) scale({ws * (1 if near else .9):.2f})">'
                '<path d="M0,0 L-70,-280 L-140,-380 Q-160,-320 -210,-310 Q-240,-260 -300,-230 Q-300,-160 -330,-110 Q-220,-60 -200,-10 Q-100,-30 0,0Z" fill="' + c + '"/>'
                f'<path d="{bones}" fill="none" stroke="#0d0f15" stroke-width="7"/><path d="M-70,-280 l-20,-30 l26,8" fill="#e4e0d0" stroke-width="4"/></g>')

    pts = []
    for i in range(10):
        pts.append((-160 - i * 36, -190 + i * 9 + sn(t * 2.0 - i * .55) * i * 4.5))
    d = "M" + " L".join(f"{px:.0f},{py:.0f}" for px, py in pts)
    ex, ey = pts[-1]
    tail = (f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{body_c}" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{ex + 10:.0f},{ey - 4:.0f} L{ex - 40:.0f},{ey - 46:.0f} L{ex - 70:.0f},{ey + 6:.0f} L{ex - 34:.0f},{ey + 40:.0f}Z" fill="{wing_c}"/>')
    body = (f'<path d="M-185,-205 Q-170,-305 -20,-312 Q120,-312 175,-250 Q192,-170 92,-140 Q-40,-112 -150,-150 Q-188,-170 -185,-205Z" fill="{body_c}"/>'
            f'<path d="M-120,-150 Q0,-128 110,-150 Q150,-170 160,-210 Q100,-170 -10,-166 Q-90,-164 -120,-150Z" fill="{belly}" stroke-width="4"/>'
            + "".join(f'<path d="M{bx - 22},-{262 - (bx % 3) * 6} q22,-20 44,0" fill="none" stroke="#2e3828" stroke-width="5"/>' for bx in (-110, -40, 30, 100))
            + "".join(f'<path d="M{bx - 16},-305 L{bx},-345 L{bx + 16},-305Z" fill="#8a3a2e" stroke-width="5"/>' for bx in (-120, -60, 0, 60)))
    if flying:
        legs = (f'<path d="M-40,-140 Q-80,-100 -130,-100 M40,-140 Q10,-90 -40,-86" fill="none" stroke="#0d0f15" stroke-width="34" stroke-linecap="round"/>'
                f'<path d="M-40,-140 Q-80,-100 -130,-100 M40,-140 Q10,-90 -40,-86" fill="none" stroke="{body_c}" stroke-width="20" stroke-linecap="round"/>')
    else:
        legs = ""
        for lx0 in (-50, 60):
            legs += (f'<path d="M{lx0},-150 L{lx0 + 30},-80 L{lx0 + 6},-10" fill="none" stroke="#0d0f15" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<path d="M{lx0},-150 L{lx0 + 30},-80 L{lx0 + 6},-10" fill="none" stroke="{body_c}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>'
                     + "".join(f'<path d="M{lx0 + 6},-8 q{cx * .6:.0f},-6 {cx},14 q-4,-16 {-cx * .55:.0f},-4" fill="#e4e0d0" stroke-width="4"/>' for cx in (-40, 6, 46)))
    tw = [sn(t * 3 + k * 1.7) * 16 for k in range(3)]
    tent = "".join(f'<path d="M{10 + k * 26},34 q{tw[k]:.0f},40 0,80 q{-tw[k]:.0f},30 {tw[k] * .6:.0f},58" fill="none" stroke="#0d0f15" stroke-width="20" stroke-linecap="round"/>'
                   f'<path d="M{10 + k * 26},34 q{tw[k]:.0f},40 0,80 q{-tw[k]:.0f},30 {tw[k] * .6:.0f},58" fill="none" stroke="#7a5a6a" stroke-width="10" stroke-linecap="round"/>' for k in range(3))
    teeth = "".join(f'<path d="M{tx},6 l8,16 l8,-16Z" fill="#f4f0e4" stroke-width="3"/>' for tx in range(90, 250, 30)) if jaw > 10 else ""
    eye = (f'<ellipse cx="6" cy="-46" rx="30" ry="{30 * blink:.1f}" fill="#fff3c0" stroke-width="5"/>'
           + (f'<circle cx="{6 + lx * 8:.1f}" cy="{-46 + ly * 6:.1f}" r="16" fill="#e8402a" stroke-width="3"/><ellipse cx="{6 + lx * 9:.1f}" cy="{-46 + ly * 6:.1f}" rx="4" ry="12" fill="#0d0f15" stroke="none"/>' if blink > .5 else "")
           + '<path d="M-30,-84 Q6,-104 42,-84" fill="none" stroke-width="9"/>')
    head = (f'<g transform="translate(232,-392) rotate({hr:.1f})">'
            + tent
            + f'<g transform="rotate({jaw:.1f} 60 14)"><path d="M56,8 Q170,18 262,24 Q170,44 56,36Z" fill="#8f98a4"/></g>'
            + '<path d="M-74,-30 L-118,-70 L-70,-56 L-96,-104 L-46,-70Z" fill="#8a3a2e" stroke-width="5"/>'
            + f'<path d="M-62,14 Q-74,-60 0,-76 Q62,-78 84,-30 L84,24 Q22,52 -40,42Z" fill="{body_c}"/>'
            + '<path d="M60,-36 Q200,-42 304,12 Q190,4 66,10Z" fill="#b8c0c8"/><path d="M90,-24 Q190,-22 270,4" fill="none" stroke="#eef2f6" stroke-width="5"/>'
            + teeth + eye + '<circle cx="104" cy="-10" r="5" fill="#0d0f15" stroke="none"/></g>')
    neck = (f'<path d="M80,-300 Q170,-340 196,-420 L270,-396 Q246,-292 150,-196Z" fill="{body_c}"/>'
            f'<path d="M150,-230 Q220,-300 236,-372" fill="none" stroke="{belly}" stroke-width="14"/>')
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g transform="translate(0,{bob:.1f}) rotate({tilt:.1f})">'
    o += wing(False) + tail + legs + body + neck + head + wing(True)
    if mode == "screech":
        for k in range(3):
            u = (t * 1.8 + k / 3) % 1
            o += (f'<path d="M{560 + u * 160:.0f},{-460 - u * 90:.0f} q{40 + u * 30:.0f},{70 + u * 40:.0f} 0,{150 + u * 90:.0f}" fill="none" stroke="#f4f0e4" '
                  f'stroke-width="10" opacity="{(1 - u) * .8:.2f}" stroke-linecap="round"/>')
    return o + '</g></g>'


def heptagram(x, y, r=90, col="#e8dcc0", ring="#a8302a"):
    """Seven-pointed barn star (hex sign) in a circle."""
    pts = []
    for k in range(14):
        rr = r * (.92 if k % 2 == 0 else .42)
        a = -_m.pi / 2 + k * _m.pi / 7
        pts.append(f"{x + rr * _m.cos(a):.1f},{y + rr * _m.sin(a):.1f}")
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.12:.0f}" fill="{ring}" {OUT}/><circle cx="{x}" cy="{y}" r="{r:.0f}" fill="#1c2430" stroke="{col}" stroke-width="6"/>'
            f'<path d="M{" L".join(pts)}Z" fill="{col}" {OUT}/>')


def nun(x, y, s=1.0, t=0.0, mode="glide", look=(0, 0), alpha=0.85, habit="#2a2a36", wimple="#e6e8ee", face="#d6e2ea", eyes="#bfe8ff"):
    """Ghost nun: dark habit, white wimple, black veil, no feet (hem at (x, y), hovering), ~500 tall, front view.
    mode: glide (drifting, swaying, hands clasped, head a little bowed) | bow (head bowed low, praying hands, eyes shut)
          | look (head up, glowing eyes, looking around / at the viewer) | reach (one arm stretched out to the side)."""
    sn = _m.sin
    hov = -24 - sn(t * 1.3) * 12
    blink = 0.12 if (t % 4.2) < .13 else 1.0
    sway = sn(t * 1.1) * 4
    hy, hr, shut = -404, sn(t * .7) * 3, False
    la, lb, ra, rb = 10 + sn(t * 1.3) * 4, -6, -10 - sn(t * 1.2) * 4, 6
    if mode == "bow":
        hy, hr, shut = -386 + sn(t * 1.2) * 3, sn(t * .5) * 2, True
    elif mode == "look":
        hr = sn(t * .9) * 10 + look[0] * 6
    elif mode == "reach":
        ra, rb = -96 + sn(t * 2.4) * 6, 6; hr = 6
    elif mode == "glide":
        hy = -396; hr = sn(t * .7) * 4
    w1, w2, w3 = sn(t * 2.0) * 18, sn(t * 2.0 + 1.8) * 22, sn(t * 2.0 + 3.4) * 18

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-20,-6 Q-36,60 -26,118 L26,118 Q38,60 20,-6Z" fill="{habit}"/>'
                f'<g transform="translate(0,114) rotate({e:.1f})"><path d="M-22,0 Q-40,50 -40,96 L40,96 Q40,50 22,0Z" fill="{habit}"/>'
                f'<circle cx="0" cy="100" r="15" fill="{face}"/></g></g>')
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><g opacity="{alpha:.2f}" transform="translate(0,{hov:.1f}) rotate({sway:.1f} 0 -300)">'
    o += f'<path d="M-70,{hy + 10} Q-120,{hy + 140} -100,-200 L100,-200 Q120,{hy + 140} 70,{hy + 10}Z" fill="#14141c"/>'
    o += (f'<path d="M-62,-332 Q-130,-150 {-150 + w1:.0f},4 L{-90 + w1:.0f},-22 L{-40 + w2:.0f},22 L{10 + w2:.0f},-16 L{62 + w3:.0f},26 L{110 + w3:.0f},-20 L{156 + w3:.0f},4 Q130,-150 62,-332Z" fill="{habit}"/>'
          f'<path d="M-28,-290 Q-36,-140 {-44 + w1:.0f},-20 M28,-290 Q40,-140 {46 + w3:.0f},-20" fill="none" stroke="#0d0f15" stroke-width="4" opacity=".6"/>'
          '<path d="M-54,-236 Q0,-220 54,-236" fill="none" stroke="#a89a7a" stroke-width="8"/><path d="M30,-232 Q40,-180 30,-140" fill="none" stroke="#a89a7a" stroke-width="7"/>')
    o += f'<g transform="translate(-50,-312)">{arm(la, lb)}</g>'
    o += f'<path d="M-60,-256 Q-68,-326 -42,-350 Q0,-364 42,-350 Q68,-326 60,-256Z" fill="{habit}"/>'
    o += f'<path d="M-44,-350 Q0,-300 44,-350 Q30,-372 0,-374 Q-30,-372 -44,-350Z" fill="{wimple}"/>'
    o += '<path d="M0,-300 v60 M-18,-280 h36" fill="none" stroke="#a89a7a" stroke-width="7"/>'
    o += f'<g transform="translate(0,{hy}) rotate({hr:.1f})">'
    o += f'<path d="M-62,-30 Q-64,-92 0,-98 Q64,-92 62,-30 L56,40 Q0,30 -56,40Z" fill="#14141c"/>'
    o += f'<ellipse cx="0" cy="-4" rx="50" ry="60" fill="{wimple}"/><ellipse cx="0" cy="2" rx="36" ry="44" fill="{face}"/>'
    o += f'<path d="M-52,-52 Q0,-74 52,-52" fill="none" stroke="{wimple}" stroke-width="12"/>'
    if shut:
        o += '<path d="M-24,-4 q10,6 20,0 M4,-4 q10,6 20,0" fill="none" stroke-width="4"/>'
    else:
        lx, ly = look
        for ex in (-14, 14):
            o += (f'<ellipse cx="{ex}" cy="-4" rx="11" ry="{10 * blink:.1f}" fill="#1a1e2a" stroke-width="3"/>'
                  + (f'<circle cx="{ex + lx * 3:.1f}" cy="{-4 + ly * 2:.1f}" r="4" fill="{eyes}" stroke="none"/>' if blink > .5 else ""))
    o += '<path d="M-8,24 q8,-3 16,0" fill="none" stroke-width="4"/></g>'
    o += f'<g transform="translate(50,-312)">{arm(ra, rb)}</g>'
    return o + '</g></g>'


# ---------------------------------------------------------------- Tailypo rig (Appalachian varmint: big ears, saucer eyes, long tail)
def _tailyhead(t, look, mouth, blink, fur, fur2, eyec, rot=0.0):
    """Front/3-4 head centred at (0,0), ~150 wide. mouth 0..1 opens it (whisper / hiss)."""
    lx, ly = look
    tw = _m.sin(t * 3.1) * 6
    o = (f'<g transform="rotate({rot:.1f})"><path d="M-40,-30 L{-108 + tw:.0f},-138 L-6,-56Z M40,-30 L{108 - tw:.0f},-138 L6,-56Z" fill="{fur}"/>'
         f'<path d="M-40,-44 L{-88 + tw:.0f},-114 L-20,-62Z M40,-44 L{88 - tw:.0f},-114 L20,-62Z" fill="#8a5a5a" stroke="none"/>'
         f'<path d="M-76,0 Q-84,-60 0,-66 Q84,-60 76,0 Q72,52 0,62 Q-72,52 -76,0Z" fill="{fur}"/>'
         f'<path d="M-76,-4 l-22,10 l20,6 M76,-4 l22,10 l-20,6" fill="{fur}"/>'
         f'<path d="M-20,-62 l6,22 M0,-66 v22 M20,-62 l-6,22" stroke="{fur2}" stroke-width="7" fill="none"/>')
    for ex in (-30, 30):
        o += (f'<ellipse cx="{ex}" cy="-10" rx="24" ry="{25 * blink:.1f}" fill="{eyec}" stroke-width="4"/>'
              + (f'<circle cx="{ex + lx * 8:.1f}" cy="{-10 + ly * 7:.1f}" r="10" fill="#0d0f15" stroke="none"/>'
                 f'<circle cx="{ex + lx * 8 - 4:.1f}" cy="{-14 + ly * 7:.1f}" r="3" fill="#fff" stroke="none"/>' if blink > .5 else ""))
    o += f'<ellipse cx="0" cy="30" rx="34" ry="22" fill="{fur2}"/><path d="M-9,16 L9,16 L0,26Z" fill="#1a1014" stroke-width="3"/>'
    op = 4 + 26 * mouth
    o += (f'<path d="M-24,38 Q0,{38 + op:.0f} 24,38 Q0,{44 + op * .2:.0f} -24,38Z" fill="#2a1014" stroke-width="4"/>'
          f'<path d="M-16,39 l4,{8 + mouth * 6:.0f} l4,-8 M16,39 l-4,{8 + mouth * 6:.0f} l-4,-8" fill="#f4f0e0" stroke-width="2"/>'
          '<path d="M-30,34 l-50,-8 M-30,40 l-48,8 M30,34 l50,-8 M30,40 l48,8" stroke="#cfc8b4" stroke-width="3" fill="none"/></g>')
    return o


def tailypo(x, y, s=1.0, t=0.0, mode="prowl", flip=False, look=(1, 0), tail=1.0, mouth=0.0,
            fur="#3e3a40", fur2="#5e5660", eyec="#ffd84a"):
    """Tailypo: lean dark varmint the size of a big dog, pointed ears, huge yellow eyes, long ringed tail. Feet at (x, y), faces RIGHT.
    mode: prowl (four-legged sneak) | run | crouch (low, tail lashing, ready to pounce) | scratch (up on hind legs, claws raking at a
          wall to its right) | rear (upright, arms spread, mouth open: 'all I want's my tailypo') | stand (upright, breathing, looking).
    tail 0..1: 1 = full long tail, 0 = cut stump.  mouth 0..1 opens the mouth (whisper / hiss)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.12 if (t % 3.9) < .12 else 1.0
    L = 0.12 + 0.88 * tail

    def tail_path(bx, by, ang, wig):
        if tail < 0.05:
            return (f'<g transform="translate({bx},{by}) rotate({ang:.1f})"><path d="M0,-16 L-34,-12 Q-46,0 -34,12 L0,16Z" fill="{fur}"/>'
                    f'<path d="M-36,-10 Q-44,0 -36,10" stroke="#e8e0d0" stroke-width="10" fill="none"/></g>')
        pts = []
        for i in range(9):
            u = i / 8
            pts.append((-u * 380 * L, -u * u * 260 * L + sn(t * 2.6 - u * 3) * wig * u))
        d = "M" + " L".join(f"{px:.0f},{py:.0f}" for px, py in pts)
        rings = "".join(f'<circle cx="{pts[i][0]:.0f}" cy="{pts[i][1]:.0f}" r="{17 - i:.0f}" fill="{fur2}" stroke="none"/>' for i in range(2, 9, 2))
        return (f'<g transform="translate({bx},{by}) rotate({ang:.1f})"><path d="{d}" fill="none" stroke="#0d0f15" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{d}" fill="none" stroke="{fur}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>{rings}</g>')

    def limb(hx, hy, a, k, c, l1=86, l2=80, w=24):
        return (f'<g transform="translate({hx},{hy}) rotate({a:.1f})"><path d="M-{w},-6 L{w},-6 L{w * .6:.0f},{l1} L-{w * .6:.0f},{l1}Z" fill="{c}"/>'
                f'<g transform="translate(0,{l1 - 4}) rotate({-k:.1f})"><path d="M-{w * .6:.0f},0 L{w * .6:.0f},0 L{w * .45:.0f},{l2} L-{w * .45:.0f},{l2}Z" fill="{c}"/>'
                f'<ellipse cx="8" cy="{l2}" rx="24" ry="11" fill="{c}"/>'
                f'<path d="M22,{l2 - 2} l14,8 M18,{l2 + 6} l12,10 M8,{l2 + 8} l6,12" stroke="#ece6d4" stroke-width="4" fill="none"/></g></g>')

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode in ("scratch", "rear", "stand"):
        bob = sn(t * 1.8) * 4
        if mode == "scratch":
            u = (t * 3.2) % 1.0
            a_r, e_r = -120 + 40 * u, -30 + 30 * u                      # raking downwards again and again
            a_l, e_l = -100 + 30 * ((u + .5) % 1.0), -30
            lean = 12; hr = 10 + sn(t * 6) * 3
        elif mode == "rear":
            a_r, e_r = -140 + sn(t * 2.4) * 10, -30 + sn(t * 3.1) * 12
            a_l, e_l = 140 - sn(t * 2.4) * 10, 30 - sn(t * 3.1) * 12
            lean = -4 + sn(t * 2) * 3; hr = sn(t * 1.4) * 6
        else:
            a_r, e_r, a_l, e_l = -20 + sn(t * 1.5) * 4, -30, 20, 30; lean = 2; hr = sn(t * .9) * 8 + look[0] * 5
        o += f'<g transform="translate(0,{bob:.1f})">'
        o += tail_path(-30, -170, 20, 30)
        o += limb(-40, -190, 8, -30, fur2, 96, 92, 28) + limb(40, -190, -8, -30, fur, 96, 92, 28)
        o += f'<g transform="translate(0,-180) rotate({lean:.1f})">'
        o += f'<g transform="translate(-50,-230)">{limb(0, 0, a_l, e_l, fur2, 100, 92, 20)}</g>'
        o += (f'<path d="M-70,10 Q-96,-110 -56,-240 Q0,-268 56,-240 Q96,-110 70,10Z" fill="{fur}"/>'
              f'<path d="M-36,-30 Q0,-14 36,-30 M-40,-90 Q0,-74 40,-90 M-40,-150 Q0,-134 40,-150" stroke="{fur2}" stroke-width="10" fill="none"/>')
        o += f'<g transform="translate(0,-292)">{_tailyhead(t, look, mouth, blink, fur, fur2, eyec, hr)}</g>'
        o += f'<g transform="translate(50,-230)">{limb(0, 0, a_r, e_r, fur, 100, 92, 20)}</g>'
        return o + '</g></g></g>'
    ph = t * (5.0 if mode == "prowl" else 11.0 if mode == "run" else 0)
    low = 60 if mode == "crouch" else 20 if mode == "prowl" else 0
    amp = 26 if mode == "prowl" else 50 if mode == "run" else 0
    kn = 34 if mode == "prowl" else 60 if mode == "run" else 0
    bob = -abs(sn(ph)) * (6 if mode == "prowl" else 20) if amp else sn(t * 1.6) * 3
    hy = -170 + low
    wig = 40 if mode == "crouch" else 26
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += tail_path(-150, hy - 20, -8 if mode != "run" else -20, wig)
    o += limb(-110, hy, sn(ph + .6) * amp, max(0, sn(ph + 2)) * kn, fur2, 80 - low * .5, 76 - low * .4)
    o += limb(120, hy, -sn(ph + .6) * amp, max(0, sn(ph + 3.5)) * kn, fur2, 80 - low * .5, 76 - low * .4)
    o += (f'<path d="M-180,{hy - 10} Q-180,{hy - 96} -60,{hy - 100} Q60,{hy - 112} 160,{hy - 96} Q214,{hy - 70} 206,{hy - 10} '
          f'Q180,{hy + 46} 60,{hy + 40} Q-100,{hy + 50} -180,{hy - 10}Z" fill="{fur}"/>'
          f'<path d="M-120,{hy - 94} l10,40 M-50,{hy - 100} l8,46 M20,{hy - 104} l6,46 M90,{hy - 100} l4,40" stroke="{fur2}" stroke-width="11" fill="none"/>')
    o += limb(-90, hy, -sn(ph) * amp, max(0, sn(ph + 1.4)) * kn, fur, 80 - low * .5, 76 - low * .4)
    o += limb(150, hy, sn(ph) * amp, max(0, sn(ph + 2.8)) * kn, fur, 80 - low * .5, 76 - low * .4)
    o += f'<path d="M130,{hy - 84} Q200,{hy - 124} 236,{hy - 104} L248,{hy - 14} Q190,{hy + 6} 140,{hy + 24}Z" fill="{fur}"/>'
    o += f'<g transform="translate(262,{hy - 84 + sn(t * 1.3) * 3:.1f})">{_tailyhead(t, look, mouth, blink, fur, fur2, eyec, 6 + sn(t * 1.2) * 3)}</g>'
    return o + '</g></g>'


# ---------------------------------------------------------------- Okiku rig (Japanese plate-counting ghost: kimono, long black hair)
def _plate(x, y, s=1.0, rot=0.0, col="#e8eef4", blue="#3a5aa8"):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s})"><ellipse rx="58" ry="20" fill="{col}" stroke-width="5"/>'
            f'<ellipse rx="34" ry="11" fill="none" stroke="{blue}" stroke-width="5"/><path d="M-12,-2 q12,-8 24,0" fill="none" stroke="{blue}" stroke-width="4"/></g>')


def okiku(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(0.0, 0.0), alpha=0.9, ghost=True, plate=True, scream=0.0,
          kimono=None, obi=None):
    """Okiku: young servant in a kimono with long black hair. Hem at (x, y), ~560 tall standing, ~360 kneeling. Front view.
    mode: kneel (seiza, counts plates from a stack: right hand lifts a plate each ~1.1 s) | float (ghost hovering, arms hanging forward, hair over face)
          | count (ghost, holds a plate up, counting, head nodding) | scream (head thrown back, arms flung out, mouth wide; scream 0..1)
          | rise (like float, but slowly lifting her head to look at you).
    ghost=True: pale blue-white, no feet, wavy hem.  ghost=False: living colours (indigo kimono, warm skin)."""
    sn = _m.sin
    KIM = kimono or ("#c8d8e4" if ghost else "#34466e")
    OBI = obi or ("#8aa0b8" if ghost else "#b8443a")
    SKIN = "#dfeaf0" if ghost else "#ecd0b0"
    HAIR = "#08090e"
    blink = 0.12 if (t % 4.1) < .13 else 1.0
    kneel = mode == "kneel"
    hov = (-30 - sn(t * 1.3) * 14) if ghost and not kneel else 0
    sway = sn(t * 1.0) * 3 if ghost else 0
    body_top = -230 if kneel else -400
    hr, hy_off, lean = sn(t * .8) * 4 + look[0] * 5, 0, 0
    a1, e1, a2, e2 = 20, -50, -20, 50                       # left / right arms
    face_hide = 0.0
    if kneel:
        u = (t * .9) % 1.0
        k = sn(u * _m.pi)
        a2, e2 = -30 - 50 * k, 60 - 40 * k                    # right arm lifts a plate from the stack and sets it down
        a1, e1 = 30, -70; hr = -8 + 6 * k; lean = 4
    elif mode in ("float", "rise"):
        a1, e1 = 8 + sn(t * 1.2) * 4, -8
        a2, e2 = -8 - sn(t * 1.2 + 1) * 4, 8
        lift = 0.0 if mode == "float" else min(1.0, max(0.0, (t % 9999) * 0 + look[1]))
        hy_off = 18; hr = 14 + sn(t * .6) * 3; face_hide = 0.65
        if mode == "rise":
            hy_off, hr, face_hide = 6, 4 + sn(t * .6) * 3, 0.2
    elif mode == "count":
        a2, e2 = -70 + sn(t * 1.9) * 8, 70
        a1, e1 = 50, -80
        hr = sn(t * 3.6) * 6
    elif mode == "scream":
        sc = max(scream, .2)
        a1, e1 = 120 + sn(t * 18) * 4, 20
        a2, e2 = -120 - sn(t * 19) * 4, -20
        hr = sn(t * 22) * 3 * sc; lean = sn(t * 30) * 2 * sc; hy_off = -6

    def arm(a, e, hand_item):
        g = (f'<g transform="rotate({a:.1f})"><path d="M-26,-10 Q-40,60 -30,126 L30,126 Q40,60 26,-10Z" fill="{KIM}"/>'
             f'<g transform="translate(0,120) rotate({e:.1f})"><path d="M-30,-6 L30,-6 L44,96 Q0,116 -40,100Z" fill="{KIM}"/>'
             f'<path d="M-34,92 Q0,104 40,92" fill="none" stroke="{OBI}" stroke-width="6"/>'
             f'<ellipse cx="0" cy="112" rx="15" ry="18" fill="{SKIN}"/>')
        if hand_item:
            g += _plate(0, 126, .8, -(a + e + lean))
        return g + '</g></g>'

    f = -1 if flip else 1
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}><g opacity="{alpha:.2f}" transform="translate(0,{hov:.1f}) rotate({sway:.1f} 0 -300)">'
    sw = sn(t * 1.6) * 10 if ghost else 0
    # hair behind the body
    hb = body_top - 120
    if ghost:
        o += (f'<path d="M-62,{hb} Q{-96 + sw:.0f},{hb + 160} {-82 + sw:.0f},{body_top + 150} L{82 + sw:.0f},{body_top + 150} Q{96 + sw:.0f},{hb + 160} 62,{hb}Z" fill="{HAIR}"/>')
    if kneel:
        o += (f'<path d="M-150,0 Q-170,-110 -70,-220 L70,-220 Q170,-110 150,0 Q0,22 -150,0Z" fill="{KIM}"/>'
              f'<path d="M-120,-60 Q0,-40 120,-60" fill="none" stroke-width="4" opacity=".5"/>')
    else:
        w1, w2, w3 = (sn(t * 2.1) * 20, sn(t * 2.1 + 1.7) * 24, sn(t * 2.1 + 3.3) * 20) if ghost else (0, 0, 0)
        hem = (f'L{-120 + w1:.0f},0 L{-80 + w1:.0f},-26 L{-40 + w2:.0f},10 L{0 + w2:.0f},-22 L{40 + w2:.0f},12 L{80 + w3:.0f},-24 L{120 + w3:.0f},0'
               if ghost else 'L-96,0 L96,0')
        o += f'<path d="M-70,{body_top + 10} Q-104,-200 {-120 + w1 if ghost else -96:.0f},0 {hem} Q104,-200 70,{body_top + 10}Z" fill="{KIM}"/>'
        o += f'<path d="M20,{body_top + 100} L{40 + w2 * .3:.0f},-6" fill="none" stroke-width="4" opacity=".5"/>'
    o += f'<g transform="translate(0,{body_top}) rotate({lean:.1f})">'
    o += f'<g transform="translate(-58,-150)">{arm(a1, e1, plate and mode in ("count",) and False)}</g>'
    o += (f'<path d="M-64,20 Q-74,-80 -58,-160 Q0,-178 58,-160 Q74,-80 64,20Z" fill="{KIM}"/>'
          f'<path d="M-64,-60 H64 V0 H-64Z" fill="{OBI}" stroke-width="5"/><path d="M-36,-162 L0,-96 L36,-162" fill="none" stroke-width="5"/>'
          f'<path d="M-30,-162 L0,-110 L30,-162" fill="none" stroke="#f0ece4" stroke-width="6"/>')
    o += f'<rect x="-12" y="-196" width="24" height="40" fill="{SKIN}"/>'
    # head
    o += f'<g transform="translate(0,{-232 + hy_off}) rotate({hr:.1f})">'
    o += f'<ellipse cx="0" cy="0" rx="44" ry="54" fill="{SKIN}"/>'
    if mode == "scream":
        sc = max(scream, .2)
        o += ('<ellipse cx="-17" cy="-6" rx="11" ry="13" fill="#0d1018" stroke-width="3"/><ellipse cx="17" cy="-6" rx="11" ry="13" fill="#0d1018" stroke-width="3"/>'
              '<circle cx="-17" cy="-6" r="4" fill="#bfe8ff" stroke="none"/><circle cx="17" cy="-6" r="4" fill="#bfe8ff" stroke="none"/>'
              f'<ellipse cx="0" cy="30" rx="{12 + 6 * sc:.0f}" ry="{8 + 18 * sc:.0f}" fill="#120a10" stroke-width="4"/>')
    else:
        for ex in (-17, 17):
            if ghost:
                o += (f'<ellipse cx="{ex}" cy="-4" rx="11" ry="{9 * blink:.1f}" fill="#141824" stroke-width="3"/>'
                      + (f'<circle cx="{ex + look[0] * 3:.1f}" cy="{-4 + look[1] * 2:.1f}" r="3.5" fill="#bfe8ff" stroke="none"/>' if blink > .5 else ""))
            else:
                o += (f'<ellipse cx="{ex}" cy="-4" rx="8" ry="{8 * blink:.1f}" fill="#fff" stroke-width="3"/>'
                      + (f'<circle cx="{ex + look[0] * 3:.1f}" cy="{-4 + look[1] * 2:.1f}" r="3.6" fill="#0d0f15" stroke="none"/>' if blink > .5 else ""))
        o += ('<path d="M-8,28 q8,-4 16,0" fill="none" stroke-width="4"/>' if ghost or mode != "kneel"
              else '<path d="M-8,26 q8,5 16,0" fill="none" stroke-width="4"/>')
    # fringe and side hair (ghost: strands hanging over the face)
    o += f'<path d="M-48,-6 Q-50,-70 0,-68 Q50,-70 48,-6 Q30,-40 0,-36 Q-30,-40 -48,-6Z" fill="{HAIR}"/>'
    if not ghost:
        o += f'<ellipse cx="0" cy="-74" rx="34" ry="22" fill="{HAIR}"/><path d="M14,-86 l34,-16" stroke="#c8a040" stroke-width="6"/>'
    if face_hide > 0:
        o += (f'<path d="M-46,-20 Q{-30 + sw * .4:.0f},40 {-20 + sw * .5:.0f},{60 + 40 * face_hide:.0f} L{-4 + sw * .5:.0f},{56 + 30 * face_hide:.0f} Q-12,10 -20,-30Z" fill="{HAIR}"/>'
              f'<path d="M46,-20 Q{30 + sw * .4:.0f},40 {22 + sw * .5:.0f},{64 + 40 * face_hide:.0f} L{8 + sw * .5:.0f},{56 + 30 * face_hide:.0f} Q14,10 22,-30Z" fill="{HAIR}"/>')
    o += '</g>'
    o += f'<g transform="translate(58,-150)">{arm(a2, e2, plate and mode in ("count", "kneel"))}</g>'
    o += '</g>'
    if kneel and plate:                                       # the stack of ten plates in front of her
        for i in range(6):
            o += _plate(160, -10 - i * 14, .9)
    return o + '</g></g>'


# ---------------------------------------------------------------- Tarasque rig (lion head, spiked turtle shell, six legs, scorpion tail)
def tarasque(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0)):
    """Rigged, animated Tarasque, feet at (x, y), ~650 wide, ~470 tall, faces LEFT (flip=True faces right).
    mode: stand (breathing, tail swaying) | walk | roar (head up, jaws open, shaking) | tame (head lowered, calm, slow tail)."""
    sn = _m.sin
    BODY, DARK, BELLY = "#5f7a4a", "#3e5535", "#b8b070"
    SH, SH2, MANE, TAN, TAN2 = "#7a5a38", "#4e3a24", "#d8862a", "#c8a460", "#e0c488"
    walk = mode == "walk"
    ph = t * 3.6
    sp = .5 if mode == "tame" else 1.0
    br = sn(t * 2) * 4
    bob = -abs(sn(ph)) * 10 if walk else 0
    shake = sn(t * 40) * 4 if mode == "roar" else 0
    mo = (0.85 + sn(t * 18) * .15) if mode == "roar" else (0.05 if mode == "tame" else max(0, sn(t * 1.7)) * .3)
    tail = sn(t * 2.4 * sp) * 10
    hr = (-14 + sn(t * 9) * 3) if mode == "roar" else (14 + sn(t * 1.1) * 3 if mode == "tame" else sn(t * 1.1) * 5)
    blink = 0.12 if (t % 3.3) < 0.12 else (0.35 if mode == "tame" else 1.0)

    def leg(px, off, col):
        a = sn(ph + off) * 22 if walk else sn(t * 1.5 + off) * 2
        return (f'<g transform="translate({px},-140) rotate({a:.1f})"><path d="M-34,-20 Q-50,50 -28,112 L26,112 Q46,40 36,-20Z" fill="{col}"/>'
                f'<path d="M-38,104 Q-66,108 -70,134 L32,134 L28,104Z" fill="{col}"/>'
                + "".join(f'<path d="M{c},132 l-18,6 12,-20Z" fill="#e8e0c4" stroke-width="4"/>' for c in (-56, -32, -8)) + '</g>')

    o = f'<g transform="translate({x + shake:.1f},{y}) scale({-s if flip else s},{s})" {OUT}>'
    o += leg(-110, 3.1, DARK) + leg(10, 0.4, DARK) + leg(150, 2.0, DARK)
    o += f'<g transform="translate(0,{bob:.1f})">'
    # scorpion tail
    o += (f'<g transform="translate(230,-230) rotate({tail:.1f})"><path d="M0,0 Q120,20 150,-80 Q160,-170 90,-230 Q60,-250 40,-230" fill="none" stroke="#0d0f15" stroke-width="44" stroke-linecap="round"/>'
          f'<path d="M0,0 Q120,20 150,-80 Q160,-170 90,-230 Q60,-250 40,-230" fill="none" stroke="{BODY}" stroke-width="32" stroke-linecap="round"/>'
          f'<path d="M30,-250 L-6,-226 L34,-212Z" fill="#e8e0c4" stroke-width="5"/>'
          + "".join(f'<path d="M{px},{py} l{dx},-26" stroke="#0d0f15" stroke-width="5" fill="none"/>' for px, py, dx in ((80, 6, 12), (140, -40, 14), (150, -120, 12), (118, -190, 6))) + '</g>')
    # body + belly
    o += (f'<path d="M-200,-230 Q-120,-330 40,-330 Q230,-320 262,-230 Q250,-120 60,-110 Q-150,-110 -200,-230Z" fill="{BODY}"/>'
          f'<path d="M-160,-170 Q40,{-100 + br:.0f} 230,-170 Q60,-140 -160,-170Z" fill="{BELLY}" stroke-width="4"/>')
    # shell
    o += f'<path d="M-150,-250 Q-110,{-440 - br:.0f} 60,{-444 - br:.0f} Q240,-430 258,-250 Q60,-215 -150,-250Z" fill="{SH}"/>'
    for k in range(5):
        px = -110 + k * 80
        o += f'<path d="M{px - 34},{-300 - br - abs(k - 2) * -8 + 10 * abs(k - 2)} Q{px},{-352 - br} {px + 34},{-300 - br + 10 * abs(k - 2)}" fill="none" stroke="{SH2}" stroke-width="7"/>'
    for k, (px, py, h) in enumerate(((-100, -380, 70), (-30, -420, 84), (50, -440, 90), (130, -430, 84), (200, -385, 70), (240, -320, 56))):
        o += f'<path d="M{px - 24},{py + 12 - br} L{px + 8},{py - h - br} L{px + 28},{py + 14 - br}Z" fill="#e8e0c4" stroke-width="5"/>'
    o += leg(-60, 1.6, BODY) + leg(60, 4.7, BODY) + leg(200, 3.1, BODY)
    # lion head
    o += f'<g transform="translate(-200,{-250 + br:.0f}) rotate({hr:.1f})">'
    for i in range(16):
        a = i * _m.tau / 16 + .1
        c1, c2 = _m.cos(a - .2), _m.sin(a - .2)
        c3, c4 = _m.cos(a + .2), _m.sin(a + .2)
        tr = 128 + (i % 2) * 18 + sn(t * 3 + i) * 3
        o += f'<path d="M{c1 * 70:.0f},{c2 * 70:.0f} L{_m.cos(a) * tr:.0f},{_m.sin(a) * tr:.0f} L{c3 * 70:.0f},{c4 * 70:.0f}Z" fill="{MANE if i % 2 else "#b86a1c"}" stroke-width="5"/>'
    o += f'<circle r="86" fill="#a85a1c"/><path d="M20,-84 a18,18 0 1 1 34,10Z M-20,-90 a18,18 0 1 0 -34,10Z" fill="{TAN}" stroke-width="4"/>'
    o += f'<ellipse cx="-14" cy="0" rx="74" ry="66" fill="{TAN}"/>'
    o += f'<path d="M-52,36 Q-70,-6 -150,6 Q-176,22 -150,40 Q-90,62 -52,36Z" fill="{TAN2}"/>'
    o += f'<g transform="translate(-60,34) rotate({mo * 34:.1f})"><path d="M10,-6 Q-50,-14 -92,-2 Q-96,26 -50,34 Q4,34 14,8Z" fill="#a88848"/>'
    o += '<path d="M-84,0 l8,16 8,-16M-52,0 l8,14 8,-14" fill="#fff" stroke-width="3"/></g>'
    o += f'<ellipse cx="-142" cy="8" rx="16" ry="11" fill="#1a1216" stroke-width="4"/>'
    o += ('<path d="M-112,36 l8,26 8,-26 M-80,40 l8,24 8,-24" fill="#fff" stroke-width="3"/>' if mo > .3 else '')
    ex, ey = -42, -22
    o += (f'<ellipse cx="{ex}" cy="{ey}" rx="19" ry="{17 * blink:.1f}" fill="#ffd23a" stroke-width="4"/>'
          f'<ellipse cx="{ex - 3 + look[0] * 6:.1f}" cy="{ey + look[1] * 4:.1f}" rx="4.5" ry="{13 * blink:.1f}" fill="#14161b" stroke="none"/>')
    br_ = "M-70,-50 L-20,-38" if mode != "tame" else "M-70,-34 L-20,-48"
    o += f'<path d="{br_}" fill="none" stroke-width="9"/>'
    o += '</g></g>'
    return o + '</g>'


# ---------------------------------------------------------------- small bush plane (faces RIGHT; flip=True faces left)
def plane(x, y, s=1.0, t=0.0, flip=False, body="#b83a2a"):
    sn = _m.sin
    bob = sn(t * 2.2) * 6
    pr = abs(sn(t * 45))
    return (f'<g transform="translate({x},{y + bob:.1f}) scale({-s if flip else s},{s}) rotate({sn(t * 1.3) * 2:.1f})" {OUT}>'
            f'<path d="M-170,-30 L-250,-110 L-210,-110 L-130,-40Z" fill="{body}"/><path d="M-200,-14 L-270,-18 L-250,10Z" fill="{body}"/>'
            f'<path d="M-190,0 Q-100,-60 80,-56 Q170,-50 190,0 Q100,50 -190,0Z" fill="{body}"/>'
            f'<path d="M20,-52 Q60,-90 110,-54Z" fill="#9fd0e8"/><rect x="-150" y="-86" width="260" height="16" rx="6" fill="#3a3d49"/><path d="M-60,-70 L-70,-34 M50,-70 L60,-48" stroke="#0d0f15" stroke-width="7"/>'
            f'<path d="M-60,20 L-90,64 M60,20 L90,64" stroke="#0d0f15" stroke-width="9"/><circle cx="-90" cy="70" r="16" fill="#2a2a30"/><circle cx="90" cy="70" r="16" fill="#2a2a30"/>'
            f'<ellipse cx="196" cy="-6" rx="{6 + 5 * pr:.0f}" ry="76" fill="#c8ced8" opacity=".75" stroke-width="3"/></g>')


# ---------------------------------------------------------------- Cadejo rig (shaggy hoofed spirit dog, faces LEFT)
def cadejo(x, y, s=1.0, t=0.0, mode="stand", flip=False, col="#e9ecf2", shade="#b9c2d4", eyec="#7fd8ff", chain=False, line="#0d0f15"):
    """Hooves at (x, y), ~440 units tall. mode: stand | walk | growl | leap | sit | slink."""
    sn = _m.sin
    ph = t * 5.4
    bob = sn(t * 2.0) * 4; legs = [0, 0, 0, 0]; knee = [0, 0, 0, 0]; hr = sn(t * 1.1) * 4; jaw = 4 + 3 * sn(t * 2.6); tilt = 0; crouch = 0
    if mode in ("walk", "slink"):
        legs = [sn(ph) * 24, sn(ph + _m.pi) * 24, sn(ph + _m.pi) * 24, sn(ph) * 24]
        knee = [max(0, sn(ph + o)) * 30 for o in (1.3, 4.4, 4.4, 1.3)]
        bob = -abs(sn(ph)) * 10
        if mode == "slink": crouch = 40; hr = 24
    elif mode == "growl":
        crouch = 28; hr = 16 + sn(t * 23) * 2; jaw = 26 + sn(t * 17) * 8; bob = sn(t * 31) * 2.5
    elif mode == "leap":
        legs = [62, 48, -52, -64]; knee = [-20, -10, 24, 30]; tilt = -12 + sn(t * 4) * 4; hr = -6; jaw = 30
    elif mode == "sit":
        tilt = 24; legs = [-24, -24, -84, -84]; knee = [0, 0, 80, 80]; hr = -18 + sn(t * .9) * 6
    blink = 0.12 if (t % 3.1) < 0.12 else 1.0
    f = -1 if flip else 1
    OL = f'stroke="{line}" stroke-width="6"'
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OL}>'

    def leg(px, a, k, c):
        return (f'<g transform="translate({px},{-170 + crouch * .6}) rotate({a:.1f})"><path d="M-26,-20 L26,-20 L17,82 L-15,82Z" fill="{c}"/>'
                f'<g transform="translate(0,76) rotate({k:.1f})"><path d="M-15,-4 L15,-4 L12,{76 - crouch * .5:.0f} L-12,{76 - crouch * .5:.0f}Z" fill="{c}"/>'
                f'<path d="M-18,{70 - crouch * .5:.0f} L14,{70 - crouch * .5:.0f} L19,{96 - crouch * .5:.0f} L-28,{96 - crouch * .5:.0f}Z" fill="#8a7658"/>'
                f'<path d="M-5,{82 - crouch * .5:.0f} V{96 - crouch * .5:.0f}" fill="none" stroke-width="4"/></g></g>')

    o += f'<g transform="translate(0,{bob:.1f}) rotate({tilt:.1f} 110 -170)">'
    o += leg(-70, legs[1], knee[1], shade) + leg(160, legs[3], knee[3], shade)
    wag = sn(t * (7 if mode != "growl" else 2)) * 14
    o += (f'<g transform="translate(176,{-226 + crouch}) rotate({wag:.1f})"><path d="M-14,-18 Q60,-30 92,-116 L104,-80 L128,-96 Q130,-30 90,4 L98,22 L60,18 L52,40 Q20,34 -10,26Z" fill="{col}"/></g>')
    o += f'<g transform="translate(0,{crouch})">'
    o += (f'<path d="M-130,-250 L-106,-284 L-88,-262 L-52,-296 L-30,-268 L10,-292 L30,-266 L70,-286 L92,-262 L140,-272 L150,-250 '
          f'Q212,-232 196,-180 L212,-160 L176,-150 L170,-118 L132,-142 L96,-112 L72,-142 L30,-116 L6,-146 L-36,-114 L-52,-146 L-96,-120 L-100,-150 Q-156,-160 -130,-250Z" fill="{col}"/>'
          f'<path d="M-60,-190 q40,22 90,0 M60,-210 q34,20 80,4" fill="none" stroke="{shade}" stroke-width="7"/>')
    o += '</g>'
    o += leg(-104, legs[0], knee[0], col) + leg(126, legs[2], knee[2], col)
    o += f'<g transform="translate(-112,{-244 + crouch}) rotate({hr:.1f})">'
    o += f'<path d="M-20,30 Q-50,-10 -36,-60 L40,-50 Q50,10 30,44Z" fill="{col}"/>'
    o += f'<g transform="translate(-44,-58)">'
    o += f'<path d="M-12,-46 L6,-124 L30,-50Z M34,-48 L70,-112 L68,-30Z" fill="{col}"/>'
    o += f'<g transform="rotate({-jaw * .7:.1f} -30 30)"><path d="M-30,26 L-126,30 Q-130,52 -100,54 L-10,60Z" fill="{shade}"/>'
    o += ('<path d="M-118,31 l9,-18 l9,19 l9,-16 l9,16 l9,-15 l9,15" fill="#f4efe2" stroke-width="3"/>' if jaw > 12 else "") + '</g>'
    o += (f'<path d="M-60,-30 Q-20,-72 40,-52 Q88,-30 72,24 L86,44 L56,42 L60,68 L28,48 L12,62 L-6,34 L-134,20 Q-150,-6 -126,-18 L-72,-20Z" fill="{col}"/>'
          f'<ellipse cx="-132" cy="-6" rx="17" ry="13" fill="#14141c"/>')
    if jaw > 12:
        o += '<path d="M-116,21 l9,18 l9,-17 l9,16 l9,-15 l9,14 l9,-13" fill="#f4efe2" stroke-width="3"/>'
    o += glow(-44, -16, 58, eyec, .9)
    o += f'<ellipse cx="-44" cy="-16" rx="17" ry="{12 * blink:.1f}" fill="{eyec}" stroke-width="4"/><circle cx="-49" cy="-16" r="{4.5 * (blink > .5):.1f}" fill="#0d0f15" stroke="none"/>'
    o += '<path d="M-70,-32 L-22,-30" fill="none" stroke-width="7"/>' if mode in ("growl", "leap", "slink") else ""
    o += '</g></g>'
    if chain:
        sw = sn(t * 3.2) * 10
        o += f'<g fill="none" stroke="#9aa4b4" stroke-width="10"><path d="M-128,{-222 + crouch} l44,34" stroke-width="18" stroke="#5a6070"/>'
        px, py = -112, -196 + crouch
        for i in range(13):
            qx = -112 + i * 31 + (sw if 2 < i < 10 else 0); qy = min(-8 - bob, py + i * (26 - crouch * .2))
            o += f'<ellipse cx="{qx:.0f}" cy="{qy:.0f}" rx="{22 if i % 2 else 12}" ry="{11 if i % 2 else 19}"/>'
        o += '</g>'
    return o + '</g></g>'


# ---------------------------------------------------------------- Kraken rig
def tentacle(x, y, length=600, ang=-90, t=0.0, ph=0.0, w=90, col="#8a3f4a", sucker="#e0a8a0", curl=1.0, side=1):
    """Waving tapering arm from base (x, y); ang: direction in degrees (-90 = up)."""
    sn, cs = _m.sin, _m.cos
    a = _m.radians(ang); px, py = x, y; n = 18; L = []; R = []; dots = ""
    for i in range(n + 1):
        u = i / n
        aa = a + sn(t * 2.0 + ph - u * 4.2) * 0.55 * u + side * curl * 2.6 * u ** 3
        wd = w * (1 - u * .9) / 2
        nx, ny = -sn(aa), cs(aa)
        L.append((px + nx * wd, py + ny * wd)); R.append((px - nx * wd, py - ny * wd))
        if 1 < i < n - 1:
            dots += f'<circle cx="{px + nx * wd * .45 * side:.0f}" cy="{py + ny * wd * .45 * side:.0f}" r="{wd * .34:.0f}" fill="{sucker}" stroke-width="3"/>'
        px += cs(aa) * length / n; py += sn(aa) * length / n
    pts = L + R[::-1]
    return (f'<g {OUT}><path d="M' + " L".join(f"{p:.0f},{q:.0f}" for p, q in pts) + f'Z" fill="{col}"/>{dots}</g>')


def kraken_head(x, y, s=1.0, t=0.0, eye=1.0, look=(0.0, 0.0), col="#8a3f4a", shade="#6a2c3a", eyec="#ffd23a"):
    """Huge domed head, base centre at (x, y), ~620 wide and 560 tall. eye: 0 closed .. 1 wide open."""
    sn = _m.sin
    br = 1 + sn(t * 1.5) * .02
    blink = 0.08 if (t % 4.1) < 0.14 else 1.0
    o = f'<g transform="translate({x},{y}) scale({s},{s * br:.3f})" {OUT}>'
    o += f'<path d="M-290,30 Q-340,-200 -230,-380 Q-110,-570 40,-560 Q250,-540 300,-320 Q340,-150 290,30Z" fill="{col}"/>'
    o += f'<g fill="{shade}" stroke="none"><ellipse cx="-120" cy="-410" rx="46" ry="32"/><ellipse cx="90" cy="-460" rx="30" ry="22"/><ellipse cx="180" cy="-330" rx="52" ry="36"/><ellipse cx="-220" cy="-260" rx="28" ry="22"/></g>'
    lx, ly = look
    for ex, sd in ((-130, 1), (130, -1)):
        o += f'<g transform="translate({ex},-160)">'
        h = 62 * eye * blink
        if h > 6:
            o += glow(0, 0, 150, eyec, .6 * eye)
            o += f'<ellipse rx="78" ry="{h:.0f}" fill="{eyec}"/><ellipse cx="{lx * 30:.0f}" cy="{ly * 16:.0f}" rx="17" ry="{h * .8:.0f}" fill="#14080a" stroke="none"/>'
            o += f'<circle cx="{lx * 30 + 24:.0f}" cy="{-h * .3:.0f}" r="10" fill="#fff" stroke="none"/>'
        else:
            o += '<path d="M-78,0 Q0,34 78,0" fill="none" stroke-width="10"/>'
        o += f'<path d="M-96,{-50 - 30 * eye:.0f} L{92:.0f},{-50 - 30 * eye + 34 * sd:.0f}" fill="none" stroke="{shade}" stroke-width="30" transform="scale(1,1)"/></g>'
    return o + '</g>'


def squid(x, y, s=1.0, t=0.0, col="#a84a52", shade="#7a2e3c"):
    """Giant squid swimming to the LEFT, centre at (x, y), ~900 long."""
    sn = _m.sin
    o = f'<g transform="translate({x},{y}) scale({s})">'
    for i, dy in enumerate((-46, -24, 0, 24, 46)):
        o += tentacle(-60, dy, 330 + (i == 2) * 110, 180 + dy * .35, t * 1.4, i * 1.3, 34, col, "#e0a8a0", .25, 1 if i < 2 else -1)
    fl = sn(t * 3) * 14
    o += (f'<g {OUT}><path d="M280,-60 L{450 + fl:.0f},-160 L430,0 L{450 + fl:.0f},160 L280,60Z" fill="{shade}"/>'
          f'<path d="M-90,-70 Q120,-120 340,-52 Q460,0 340,52 Q120,120 -90,70Z" fill="{col}"/>'
          f'<path d="M60,-50 q110,-20 220,6" fill="none" stroke="{shade}" stroke-width="12"/>'
          f'<circle cx="-30" cy="-6" r="46" fill="#f4efe2"/><circle cx="{-42 + sn(t) * 8:.0f}" cy="-6" r="24" fill="#14080a" stroke="none"/><circle cx="-34" cy="-18" r="8" fill="#fff" stroke="none"/></g>')
    return o + '</g>'


def gemsack(x, y, s=1.0, t=0.0, open_=True, col="#8a6a44"):
    """Leather pouch with gems, bottom centre at (x, y), ~150 units tall."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-70,0 Q-108,-70 -40,-112 L40,-112 Q108,-70 70,0Z" fill="{col}"/>'
    if open_:
        o += '<ellipse cx="0" cy="-112" rx="46" ry="13" fill="#3a2a1a"/>'
        for gx, gy, r, c in ((-24, -122, 18, "#9fe8ff"), (8, -132, 22, "#e8f4ff"), (30, -118, 14, "#ff6a7a"), (-4, -112, 13, "#6ae89a")):
            o += gem(gx, gy, r, c)
    else:
        o += '<path d="M-34,-112 L-52,-146 H52 L34,-112Z" fill="#7a5a38"/>'
    return o + '<path d="M-42,-106 H42" fill="none" stroke="#e8c04a" stroke-width="9"/></g>'


# ---------------------------------------------------------------- 104-106 rigs: Mari Lwyd, rokurokubi (long neck), sleeping futon
def mari(x, y, s=1.0, t=0.0, mode="stand", flip=False, jaw=None, tilt=0.0, look=(1.0, 0.0), ph=0.0):
    """Welsh Mari Lwyd: a horse skull on a pole over a white sheet, the carrier's boots showing. Faces RIGHT; feet at (x, y), ~700 tall.
    mode: stand | walk | charge. jaw 0-1 opens the mouth (None = snaps by itself)."""
    sn = _m.sin
    w = t * (5.0 if mode == "walk" else 9.0 if mode == "charge" else 1.6) + ph
    bob = -abs(sn(w)) * (16 if mode == "walk" else 34 if mode == "charge" else 0) + (sn(w) * 5 if mode == "stand" else 0)
    sway = sn(w * .5) * (4 if mode != "stand" else 2.5) + (10 if mode == "charge" else 0)
    if jaw is None:
        jaw = max(0.0, sn(t * 7.5 + ph)) * (1.0 if (t % 2.2) < 1.3 else .15)
    f = -1 if flip else 1
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    for i, bx in enumerate((-46, 46)):
        lift = max(0, sn(w + i * _m.pi)) * (34 if mode != "stand" else 0)
        o += f'<g transform="translate({bx},{-lift:.0f})"><rect x="-22" y="-130" width="44" height="112" fill="#2a2e3a"/><path d="M-26,-26 Q-28,2 0,2 Q50,2 52,-10 Q46,-28 26,-30Z" fill="#14161b"/></g>'
    o += f'<g transform="translate(0,{bob:.1f}) rotate({sway:.1f} 0 -100)">'
    fl = sn(w * 1.3) * 14
    o += (f'<path d="M-30,-520 Q-96,-430 -108,-300 Q-140,-180 {-156 + fl:.0f},-76 Q-110,-112 -74,-70 Q-36,-116 0,-74 Q40,-116 78,-72 Q112,-112 {152 + fl:.0f},-84 '
          f'Q130,-240 96,-330 Q84,-440 46,-520Z" fill="#e9e6dc"/>')
    o += '<path d="M-50,-400 Q-66,-270 -80,-120 M10,-430 Q2,-280 6,-110 M58,-360 Q70,-240 86,-130" fill="none" stroke="#a8a496" stroke-width="7"/>'
    # head on top of the pole
    o += f'<g transform="translate(0,-525) rotate({tilt + sn(w * .8) * 7:.1f})">'
    cols = ("#c8303a", "#2f8a5a", "#e8c04a", "#3a6ac4", "#c8303a", "#e8c04a")
    for i, c in enumerate(cols):
        dx = -52 + i * 13
        a = sn(w * 1.6 + i * .9) * 26 - 16
        d = f"M{dx},-70 Q{dx - 56 + a * .4:.0f},30 {dx - 70 + a:.0f},{150 + i % 3 * 30}"
        o += f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="24"/><path d="{d}" fill="none" stroke="{c}" stroke-width="14"/>'
    o += f'<g transform="rotate({jaw * 26:.1f} -6 -10)"><path d="M-20,-14 Q20,30 70,30 L196,40 Q222,44 214,62 Q150,84 66,64 Q-6,48 -34,4Z" fill="#d9d3c0"/>'
    o += '<path d="M112,42 v-13 M134,43 v-13 M156,44 v-13 M178,44 v-13" fill="none" stroke="#f4f1e6" stroke-width="12"/></g>'
    o += '<path d="M-58,-20 Q-62,-92 8,-100 Q62,-98 96,-66 L214,-24 Q244,-10 232,18 Q224,34 196,30 L76,8 Q40,22 -10,10 Q-52,6 -58,-20Z" fill="#ece7d6"/>'
    o += '<path d="M110,24 v13 M132,27 v13 M154,30 v13 M176,32 v13" fill="none" stroke="#f4f1e6" stroke-width="12"/>'
    o += '<path d="M100,-46 L190,-16 M196,4 q14,-8 22,2" fill="none" stroke="#8a8474" stroke-width="6"/>'
    lx, ly = look
    o += (f'<circle cx="24" cy="-48" r="31" fill="#14161b"/><circle cx="{24 + lx * 7:.0f}" cy="{-48 + ly * 6:.0f}" r="{19 if (t % 4.1) > .14 else 3}" fill="#4ee08a"/>'
          f'<circle cx="{30 + lx * 7:.0f}" cy="{-55 + ly * 6:.0f}" r="6" fill="#eafff0" stroke="none"/>')
    for ex, a in ((-34, -20), (-2, 8)):
        o += f'<path transform="translate({ex},-90) rotate({a + sn(t * 3 + ex) * 8:.1f})" d="M-20,6 Q-22,-50 0,-86 Q22,-50 18,6Z" fill="#1c1a22"/>'
    for i, c in enumerate(("#c8303a", "#e8c04a", "#2f8a5a")):
        o += f'<circle cx="{-46 + i * 27}" cy="{-84 - (i == 1) * 8}" r="17" fill="{c}" stroke-width="5"/><circle cx="{-46 + i * 27}" cy="{-84 - (i == 1) * 8}" r="6" fill="#f4f1e6" stroke="none"/>'
    return o + '</g></g></g>'


def longneck(x, y, hx, hy, s=1.0, t=0.0, face="sleep", look=(0.0, 0.0), flip=False, amp=50, skin="#f0d4b8", tongue=0.0):
    """Rokurokubi neck + head: the neck starts at the shoulders (x, y) and snakes to the head centre (hx, hy).
    face: sleep | awake | smile | yawn | surprise."""
    sn = _m.sin
    L = _m.hypot(hx - x, hy - y) + 1e-3
    nx, ny = -(hy - y) / L, (hx - x) / L
    k = min(1.0, L / (380 * s)) * amp * s
    c1 = (x + (hx - x) * .25 + nx * k * (1.6 + sn(t * 2.1)), y + (hy - y) * .45 + ny * k * (1.6 + sn(t * 2.1)))
    c2 = (x + (hx - x) * .75 - nx * k * (1.6 + sn(t * 1.7 + 2)), y + (hy - y) * .6 - ny * k * (1.6 + sn(t * 1.7 + 2)))
    d = f"M{x:.0f},{y:.0f} C{c1[0]:.0f},{c1[1]:.0f} {c2[0]:.0f},{c2[1]:.0f} {hx:.0f},{hy:.0f}"
    o = f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="{52 * s:.0f}"/><path d="{d}" fill="none" stroke="{skin}" stroke-width="{40 * s:.0f}"/>'
    f = -1 if flip else 1
    tilt = sn(t * 1.3) * 7
    o += f'<g transform="translate({hx:.0f},{hy:.0f}) scale({f * s},{s}) rotate({tilt:.1f})" {OUT}>'
    o += '<path d="M-78,-10 Q-86,-96 0,-100 Q86,-96 78,-10 Q84,50 62,74 L44,10 L-44,10 L-62,74 Q-84,50 -78,-10Z" fill="#14121a"/>'
    o += '<ellipse cx="0" cy="-104" rx="42" ry="30" fill="#14121a"/><path d="M-48,-128 L52,-86" stroke="#e8c04a" stroke-width="9" fill="none"/><circle cx="-48" cy="-128" r="11" fill="#c8303a" stroke-width="4"/>'
    o += f'<path d="M-58,-30 Q-58,62 0,70 Q58,62 58,-30 Q56,-72 0,-74 Q-56,-72 -58,-30Z" fill="{skin}"/>'
    o += '<path d="M-60,-28 Q-50,-84 0,-78 Q50,-84 60,-28 Q30,-60 2,-58 Q-30,-60 -60,-28Z" fill="#14121a"/>'
    lx, ly = look
    blink = (t % 3.3) < .13
    if face == "sleep" or face == "yawn" or blink:
        o += '<path d="M-38,-12 q14,12 28,0 M10,-12 q14,12 28,0" fill="none" stroke-width="5"/>'
    else:
        r = 15 if face == "surprise" else 11
        for ex in (-23, 23):
            o += f'<ellipse cx="{ex}" cy="-12" rx="{r}" ry="{r}" fill="#fff" stroke-width="3"/><circle cx="{ex + lx * 5:.0f}" cy="{-12 + ly * 4:.0f}" r="6" fill="#14121a" stroke="none"/>'
    o += '<circle cx="-36" cy="14" r="11" fill="#e89a90" stroke="none" opacity=".7"/><circle cx="36" cy="14" r="11" fill="#e89a90" stroke="none" opacity=".7"/>'
    if face in ("yawn", "surprise"):
        o += f'<ellipse cx="0" cy="34" rx="{12 if face == "yawn" else 9}" ry="{18 if face == "yawn" else 12}" fill="#6a1a24" stroke-width="4"/>'
    elif face == "smile":
        o += '<path d="M-20,28 q20,22 40,0" fill="none" stroke="#a8303a" stroke-width="7"/>'
    else:
        o += '<path d="M-10,34 q10,6 20,0" fill="none" stroke="#a8303a" stroke-width="7"/>'
    if tongue > 0:
        ly_ = 40 + 62 * tongue + sn(t * 9) * 10 * tongue
        o += f'<path d="M-12,34 Q{-18 + sn(t * 7) * 8:.0f},{ly_:.0f} 4,{ly_ + 8:.0f} Q22,{ly_:.0f} 12,34Z" fill="#d8485a" stroke-width="4"/>'
    return o + '</g>'


def futon(x, y, s=1.0, t=0.0, col="#7a2c3c", trim="#e8dcc0"):
    """Sleeping mat with a breathing quilt; pillow at the left, shoulders at about (x-190*s, y-90*s)."""
    b = _m.sin(t * 1.8) * 9
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-380,0 L390,0 L430,56 L-420,56Z" fill="#c8b48a"/>'
            '<ellipse cx="-290" cy="-28" rx="88" ry="34" fill="#e8e4da"/>'
            f'<path d="M-200,-4 Q-216,{-118 - b:.0f} -90,{-128 - b:.0f} Q70,{-150 - b * 1.4:.0f} 190,-96 Q300,-104 384,-4Z" fill="{col}"/>'
            f'<path d="M-200,-4 Q-216,{-118 - b:.0f} -90,{-128 - b:.0f} L-60,{-126 - b:.0f} Q-150,-96 -140,-4Z" fill="{trim}"/>'
            '<g fill="#e8a0a8" stroke="none"><circle cx="0" cy="-70" r="16"/><circle cx="130" cy="-46" r="13"/><circle cx="240" cy="-52" r="15"/><circle cx="-60" cy="-36" r="11"/></g></g>')


# ---------------------------------------------------------------- 2026-12-15 rigs: Lizard Man, camel, desert ghoul
def lizardman(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), skin="#4f8a44", skin2="#35602f", eyec="#ff2a1a"):
    """Rigged swamp lizard man, feet at (x, y), ~600 units tall, front view, three-fingered hands, red eyes, tail.
    mode: stand (breathing, tail swaying) | run (charging, arms reaching) | cling (arms reach forward and down to grip) | head (head and shoulders only, centred at x,y)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.12 if (t % 4.1) < 0.12 else 1.0
    lx, ly = look

    def hand():
        return (f'<path d="M-22,-6 L-52,44 L-34,48 L-12,22 L-8,66 L8,66 L12,22 L34,48 L52,44 L22,-6Z" fill="{skin}" stroke-width="5"/>'
                '<path d="M-52,44 l-4,18 l16,-13 M-8,66 l8,20 l8,-20 M52,44 l4,18 l-16,-13" fill="#e8e4c8" stroke-width="3"/>')

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-28,-6 L-20,118 L20,118 L28,-6Z" fill="{skin}"/>'
                f'<g transform="translate(0,114) rotate({e:.1f})"><path d="M-20,-4 L-13,112 L13,112 L20,-4Z" fill="{skin}"/>'
                f'<g transform="translate(0,112)">{hand()}</g></g></g>')

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})"><path d="M-38,-8 L38,-8 L22,112 L-22,112Z" fill="{skin2}"/>'
                f'<g transform="translate(0,108) rotate({k:.1f})"><path d="M-22,-4 L22,-4 L15,100 L-15,100Z" fill="{skin2}"/>'
                '<g transform="translate(0,100)">' + f'<path d="M-20,-4 L-56,30 L-22,24 L0,38 L22,24 L56,30 L20,-4Z" fill="{skin}"/></g></g></g>')

    def head():
        jaw = 12 + abs(sn(t * (7 if mode == "run" else 1.7))) * (26 if mode in ("run", "cling") else 8)
        h = (f'<g transform="rotate({sn(t * 1.3) * 5 + lx * 7:.1f})">'
             f'<path d="M-34,-150 L-14,-186 L0,-154 L16,-190 L34,-150Z" fill="{skin2}"/>'
             f'<path d="M-84,-60 Q-100,-160 0,-162 Q100,-160 84,-60 Q70,-6 0,4 Q-70,-6 -84,-60Z" fill="{skin}"/>'
             f'<path d="M-56,-34 Q0,-46 56,-34 Q44,{jaw - 6:.0f} 0,{jaw:.0f} Q-44,{jaw - 6:.0f} -56,-34Z" fill="#2a0c10"/>'
             '<path d="M-48,-33 l9,17 l9,-19 l9,17 l9,-18 M12,-38 l9,18 l9,-17 l9,19 l9,-17" fill="#f4f0d8" stroke-width="3"/>'
             '<path d="M-14,-62 l-4,-8 M14,-62 l4,-8" stroke-width="8" fill="none"/>')
        for ex in (-40, 40):
            h += (f'<circle cx="{ex}" cy="-102" r="48" fill="{eyec}" opacity=".28" stroke="none"/>'
                  f'<ellipse cx="{ex}" cy="-102" rx="27" ry="{22 * blink:.1f}" fill="{eyec}"/>'
                  f'<ellipse cx="{ex + lx * 8:.1f}" cy="{-102 + ly * 6:.1f}" rx="5" ry="{17 * blink:.1f}" fill="#140406" stroke="none"/>')
        h += f'<path d="M-76,-128 L-14,-116 M76,-128 L14,-116" stroke="{skin2}" stroke-width="16" fill="none"/>'
        return h + '</g>'

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "head":
        return o + f'<path d="M-150,180 Q-130,-10 0,-10 Q130,-10 150,180Z" fill="{skin2}"/><g transform="translate(0,{sn(t * 2) * 5:.1f})">{head()}</g></g>'
    bob, lean = sn(t * 2.0) * 4, 0
    al, el, ar, er = 14 + sn(t * 1.5) * 4, -10, -14 - sn(t * 1.5) * 4, 10
    la = ra = lk = rk = 0.0
    if mode == "run":
        ph = t * 9.5
        la, ra = sn(ph) * 34, -sn(ph) * 34
        lk, rk = max(0, sn(ph + 1.3)) * 55, max(0, sn(ph + 1.3 + _m.pi)) * 55
        bob = -abs(sn(ph)) * 30
        al, el, ar, er = 70 + sn(ph) * 40, 45, -70 + sn(ph) * 40, -45
    elif mode == "cling":
        bob = sn(t * 17) * 5
        al, el, ar, er = 68 + sn(t * 9) * 7, -62, -68 - sn(t * 9 + 1) * 7, 62
        la, ra, lk, rk = 48, -48, -60, 60
    tw = sn(t * (4 if mode == "run" else 1.6)) * 50
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += (f'<path d="M30,-250 Q{190 + tw:.0f},-170 {230 + tw:.0f},-60 Q{250 + tw:.0f},0 {330 + tw:.0f},-30 Q{270 + tw:.0f},50 {200 + tw:.0f},-20 '
          f'Q{150 + tw * .5:.0f},-130 0,-200Z" fill="{skin2}"/>')
    o += f'<g transform="translate(-42,-236)">{leg(la, lk)}</g><g transform="translate(42,-236)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(0,-230) rotate({lean:.1f})">'
    o += f'<g transform="translate(-86,-190)">{arm(al, el)}</g><g transform="translate(86,-190)">{arm(ar, er)}</g>'
    o += (f'<path d="M-62,10 Q-72,-90 -112,-190 Q-60,-244 0,-236 Q60,-244 112,-190 Q72,-90 62,10 Q0,40 -62,10Z" fill="{skin}"/>'
          '<path d="M-44,-170 Q0,-190 44,-170 Q50,-60 0,-6 Q-50,-60 -44,-170Z" fill="#b9c478"/>'
          '<path d="M-42,-130 q42,14 84,0 M-40,-90 q40,14 80,0 M-30,-52 q30,12 60,0" fill="none" stroke-width="4"/>')
    for sx_, sy_ in ((-82, -160), (-66, -130), (-84, -186), (72, -140), (86, -176), (60, -100), (-58, -60)):
        o += f'<path d="M{sx_ - 12},{sy_} q12,14 24,0" fill="none" stroke="{skin2}" stroke-width="6"/>'
    o += f'<g transform="translate(0,-222)">{head()}</g>'
    return o + '</g></g></g>'


def camel(x, y, s=1.0, t=0.0, mode="walk", flip=False, rider=True, robe="#e4dcc4", sash="#8a3030", look=(1, 0), expr="calm", point=False):
    """Rigged camel (side view, faces RIGHT), feet at (x, y), ~560 units tall with rider. mode: walk | stand."""
    sn = _m.sin
    f = -1 if flip else 1
    walk = mode == "walk"
    ph = t * 3.6
    bob = -abs(sn(ph)) * 10 if walk else sn(t * 1.5) * 3
    col, col2 = "#b08250", "#8a6038"

    def leg(px, off, c):
        a = sn(ph + off) * 20 if walk else 0
        k = max(0, sn(ph + off + 1.6)) * 30 if walk else 0
        return (f'<g transform="translate({px},-230) rotate({a:.1f})"><path d="M-20,-10 L-13,112 L13,112 L20,-10Z" fill="{c}"/>'
                f'<g transform="translate(0,110) rotate({k:.1f})"><path d="M-12,-4 L-9,104 L-24,120 L24,120 L9,104 L12,-4Z" fill="{c}"/></g></g>')

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    o += leg(-130, _m.pi, col2) + leg(110, _m.pi * 1.5, col2)
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += f'<path d="M-180,-250 Q{-215 + sn(t * 2.4) * 14:.0f},-190 -200,-130" fill="none" stroke="{col2}" stroke-width="18"/>'
    o += (f'<path d="M-185,-260 Q-170,-320 -100,-320 Q-40,-430 30,-325 Q100,-320 150,-300 Q170,-210 110,-200 Q0,-175 -120,-200 Q-190,-200 -185,-260Z" fill="{col}"/>')
    nk = sn(ph) * 5 if walk else sn(t * 1.1) * 4
    o += (f'<g transform="translate(130,-270) rotate({nk:.1f})"><path d="M-20,-30 Q70,0 80,-70 Q84,-130 100,-170 L150,-160 Q140,-90 140,-40 Q120,70 -10,50Z" fill="{col}"/>'
          f'<path d="M92,-200 Q150,-220 200,-175 Q215,-140 180,-138 Q130,-130 96,-150Z" fill="{col}"/>'
          f'<path d="M104,-196 L98,-232 L126,-204Z" fill="{col2}"/><circle cx="140" cy="-184" r="{8 if (t % 3.3) > .12 else 2}" fill="#0d0f15" stroke="none"/>'
          '<path d="M166,-150 h34 M184,-170 l14,6" fill="none" stroke-width="4"/>'
          f'<path d="M180,-156 Q40,-90 -60,-70" fill="none" stroke="#4a3020" stroke-width="7"/></g>')
    o += f'<path d="M-105,-330 Q-35,-370 40,-328 L56,-230 L-115,-230Z" fill="{sash}"/><path d="M-115,-232 H56" stroke="#e8c04a" stroke-width="10" fill="none"/>'
    if rider:
        lx, ly = look
        blink = .12 if (t % 3.7) < .12 else 1.0
        ar = (f'<path d="M-6,-440 Q40,-430 {120 if point else 70},{-430 if point else -360}" fill="none" stroke="#0d0f15" stroke-width="44"/>'
              f'<path d="M-6,-440 Q40,-430 {120 if point else 70},{-430 if point else -360}" fill="none" stroke="{robe}" stroke-width="32"/>'
              f'<circle cx="{124 if point else 74}" cy="{-430 if point else -356}" r="17" fill="#c89870"/>')
        o += (f'<g transform="rotate({sn(ph) * 2 if walk else 0:.1f},-35,-340)">'
              f'<path d="M-90,-330 Q-90,-460 -35,-478 Q20,-460 24,-330Z" fill="{robe}"/>'
              f'<path d="M-30,-350 L40,-300 L30,-240 L4,-244 L8,-296 L-50,-320Z" fill="{robe}"/>'
              f'<path d="M-84,-510 Q-90,-586 -32,-590 Q26,-586 20,-510 L30,-440 L0,-468 L-64,-468 L-96,-440Z" fill="{robe}"/>'
              '<ellipse cx="-30" cy="-516" rx="36" ry="42" fill="#c89870"/>'
              f'<path d="M-70,-552 Q-30,-574 12,-552 L10,-536 Q-30,-556 -68,-536Z" fill="{sash}"/>')
        for ex in (-44, -12):
            r_ = 11 if expr in ("scared", "shocked") else 7
            o += (f'<ellipse cx="{ex}" cy="-520" rx="{r_}" ry="{r_ * blink:.1f}" fill="#fff" stroke-width="3"/>'
                  f'<circle cx="{ex + lx * 4:.1f}" cy="{-520 + ly * 4:.1f}" r="{3.5 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>')
        o += '<path d="M-56,-498 Q-30,-478 -4,-498 Q-10,-466 -30,-462 Q-52,-466 -56,-498Z" fill="#2a1c14"/>'
        if expr in ("scared", "shocked"):
            o += '<ellipse cx="-30" cy="-486" rx="8" ry="10" fill="#2a1014" stroke-width="3"/>'
        o += ar + '</g>'
    o += '</g>'
    o += leg(-100, 0, col) + leg(120, _m.pi * .5, col)
    return o + '</g>'


def ghoula(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), true=0.0, lift=0.0, robe="#7a2448", veil="#2a1840"):
    """Rigged desert ghoul in the shape of a veiled woman, hooves at (x, y), ~480 units tall.
    mode: stand | beckon (one arm calls you closer) | flee (arms up, trembling). lift 0..1 raises the hem and shows the donkey legs
    and hooves. true 0..1 turns the face grey with glowing eyes and a toothy grin."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    blink = .12 if (t % 3.9) < .12 else 1.0
    bob = sn(t * 1.8) * 4; lean = sn(t * 1.1) * 2
    al, el, ar, er = 16 + sn(t * 1.4) * 4, -14, -16 - sn(t * 1.4) * 4, 14
    if mode == "beckon":
        ar, er = -105 + sn(t * 2.2) * 6, -55 + sn(t * 5) * 34
    elif mode == "flee":
        al, el, ar, er = 140 + sn(t * 24) * 6, 30, -140 - sn(t * 23) * 6, -30
        lean = -12 + sn(t * 30) * 2; bob = sn(t * 33) * 3
    skin = "#8f9a86" if true > .5 else "#d8a878"
    hem = -10 - 210 * max(0.0, min(1.0, lift))

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-20,-8 L-24,96 L24,96 L20,-8Z" fill="{robe}"/>'
                f'<g transform="translate(0,92) rotate({e:.1f})"><path d="M-22,-4 L-30,72 L30,72 L22,-4Z" fill="{robe}"/>'
                f'<path d="M-12,70 L-16,104 L-6,96 L0,110 L6,96 L16,104 L12,70Z" fill="{skin}" stroke-width="4"/></g></g>')

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    # donkey legs and hooves (always there, under the robe)
    for side in (-1, 1):
        st = sn(t * 2.0 + side) * 3
        o += (f'<g transform="translate({side * 38},0) rotate({st:.1f},0,-200)">'
              f'<path d="M-24,-230 L24,-230 L14,-118 L30,-86 L16,-44 L-8,-44 L4,-88 L-14,-120Z" fill="#6a5648"/>'
              f'<path d="M-14,-46 L22,-46 L38,0 L-28,0Z" fill="#17141a"/><path d="M-14,-46 L22,-46" stroke="#c8b8a0" stroke-width="7" fill="none"/></g>')
    o += f'<g transform="translate(0,{bob:.1f}) rotate({lean:.1f},0,-200)">'
    sw = sn(t * 1.7) * 14
    o += (f'<path d="M-52,-330 Q-60,-220 {-112 + sw:.0f},{hem:.0f} Q-56,{hem + 26:.0f} 0,{hem:.0f} Q56,{hem - 24:.0f} {112 + sw:.0f},{hem:.0f} Q60,-220 52,-330Z" fill="{robe}"/>'
          f'<path d="M{-106 + sw:.0f},{hem - 8:.0f} Q-56,{hem + 16:.0f} 0,{hem - 10:.0f} Q56,{hem - 34:.0f} {106 + sw:.0f},{hem - 8:.0f}" fill="none" stroke="#e8c04a" stroke-width="10"/>'
          '<path d="M-54,-250 Q0,-234 54,-250" fill="none" stroke="#e8c04a" stroke-width="14"/>')
    o += f'<g transform="translate(-48,-322)">{arm(al, el)}</g>'
    o += f'<g transform="translate(0,-336) rotate({sn(t * .9) * 4 + lx * 6:.1f})">'
    o += (f'<path d="M-72,-30 Q-78,-142 0,-146 Q78,-142 72,-30 Q{96 + sw:.0f},60 82,110 L40,20 L-40,20 L-82,110 Q{-96 + sw:.0f},60 -72,-30Z" fill="{veil}"/>'
          f'<ellipse cx="0" cy="-52" rx="46" ry="56" fill="{skin}"/>'
          '<path d="M-48,-64 Q-44,-116 0,-112 Q44,-116 48,-64 Q22,-92 0,-86 Q-22,-92 -48,-64Z" fill="#17101a"/>'
          '<circle cx="0" cy="-104" r="9" fill="#e8c04a" stroke-width="3"/>')
    for ex in (-19, 19):
        if true > .5:
            o += (f'<circle cx="{ex}" cy="-58" r="30" fill="#ffd23a" opacity=".35" stroke="none"/>'
                  f'<ellipse cx="{ex}" cy="-58" rx="15" ry="{12 * blink:.1f}" fill="#ffd23a"/><ellipse cx="{ex + lx * 4:.1f}" cy="-58" rx="3" ry="{10 * blink:.1f}" fill="#140c10" stroke="none"/>')
        else:
            o += (f'<ellipse cx="{ex}" cy="-58" rx="11" ry="{8 * blink:.1f}" fill="#fff" stroke-width="3"/>'
                  f'<circle cx="{ex + lx * 4:.1f}" cy="{-58 + ly * 3:.1f}" r="{5 * (1 if blink > .5 else .1):.1f}" fill="#3a2410" stroke="none"/>')
    if true > .5:
        o += ('<path d="M-32,-24 Q0,-12 32,-24 Q22,12 0,14 Q-22,12 -32,-24Z" fill="#2a0c10" stroke-width="4"/>'
              '<path d="M-24,-20 l6,13 l7,-12 l7,13 l7,-13 l7,12 l7,-13" fill="#f4f0d8" stroke-width="2"/>'
              '<path d="M-34,-84 l24,10 M34,-84 l-24,10" fill="none" stroke-width="7"/>')
    else:
        o += '<path d="M-14,-20 q14,11 28,0" fill="none" stroke="#8a2a2a" stroke-width="7"/><path d="M-32,-76 q12,-8 24,-2 M8,-78 q12,-6 24,2" fill="none" stroke-width="4"/>'
    o += '</g>'
    o += f'<g transform="translate(48,-322)">{arm(ar, er)}</g>'
    return o + '</g></g>'


# ---------------------------------------------------------------- 2026-12-16 rigs: Yule Cat, flying canoe, stolen portrait
def yulecat(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), meow=0.0, fur="#2a2836", fur2="#474458", eyec="#ffd23a"):
    """The giant black Yule Cat, side body with front-facing head, faces RIGHT, paws at (x, y), ~560 units tall.
    mode: walk | sit | pounce (crouch and leap, paws forward) | head (huge face only, centred at x, y)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    blink = .1 if (t % 3.6) < .13 else 1.0

    def head():
        h = f'<g transform="rotate({sn(t * 1.2) * 5 + lx * 6:.1f})">'
        tw = 10 if (t % 2.7) < .2 else 0
        h += (f'<path d="M-128,-40 L{-140 - tw},-186 L-40,-112Z M128,-40 L{140 + tw},-186 L40,-112Z" fill="{fur}"/>'
              f'<path d="M-112,-78 L{-124 - tw},-152 L-68,-108Z M112,-78 L{124 + tw},-152 L68,-108Z" fill="#8a5a6a" stroke-width="3"/>'
              f'<path d="M-140,0 Q-150,-128 0,-130 Q150,-128 140,0 L170,30 L128,36 L140,70 L96,66 Q50,104 0,104 Q-50,104 -96,66 L-140,70 L-128,36 L-170,30Z" fill="{fur}"/>')
        for ex in (-58, 58):
            h += (f'<circle cx="{ex}" cy="-28" r="62" fill="{eyec}" opacity=".22" stroke="none"/>'
                  f'<ellipse cx="{ex}" cy="-28" rx="40" ry="{34 * blink:.1f}" fill="{eyec}"/>'
                  f'<ellipse cx="{ex + lx * 14:.1f}" cy="{-28 + ly * 10:.1f}" rx="{8 + 5 * meow:.0f}" ry="{29 * blink:.1f}" fill="#0d0a06" stroke="none"/>'
                  f'<circle cx="{ex + lx * 14 + 8:.1f}" cy="{-40 + ly * 10:.1f}" r="{6 * blink:.1f}" fill="#fff" stroke="none"/>')
        h += f'<ellipse cx="0" cy="40" rx="62" ry="34" fill="{fur2}" stroke="none"/><path d="M-18,20 L18,20 L0,40Z" fill="#c87a8a" stroke-width="4"/>'
        if meow > .05:
            h += (f'<path d="M-44,48 Q0,40 44,48 Q30,{60 + 66 * meow:.0f} 0,{62 + 70 * meow:.0f} Q-30,{60 + 66 * meow:.0f} -44,48Z" fill="#3a0c14"/>'
                  '<path d="M-34,50 l8,26 l10,-24 M34,50 l-8,26 l-10,-24" fill="#f4f0e0" stroke-width="3"/>')
        else:
            h += '<path d="M0,40 v12 M0,52 q-16,18 -36,6 M0,52 q16,18 36,6" fill="none" stroke-width="6"/>'
        for d in (-1, 1):
            for k, dy_ in enumerate((-16, 4, 24)):
                h += f'<path d="M{d * 56},{40 + dy_ * .4:.0f} Q{d * 140},{30 + dy_:.0f} {d * 214},{34 + dy_ * 2 + sn(t * 3 + k) * 6:.0f}" fill="none" stroke="#e8e4f0" stroke-width="4"/>'
        return h + '</g>'

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "head":
        return o + f'<g transform="translate(0,{sn(t * 1.6) * 8:.1f})">{head()}</g></g>'
    tail = sn(t * 2.2) * 40
    if mode == "sit":
        o += (f'<path d="M-80,-40 Q-280,-20 {-290 + tail:.0f},-190 Q{-300 + tail:.0f},-290 {-230 + tail:.0f},-300 Q{-250 + tail:.0f},-200 {-200 + tail * .5:.0f},-130 Q-150,-90 -60,-110Z" fill="{fur}"/>'
              f'<path d="M-170,0 Q-190,-230 -30,-300 L110,-300 Q180,-180 130,0Z" fill="{fur}"/>'
              f'<path d="M-6,-260 Q40,-200 90,-260 L74,-150 L56,-180 L40,-130 L24,-180 L6,-150Z" fill="{fur2}" stroke="none"/>')
        for px in (10, 100):
            o += f'<path d="M{px - 30},-170 L{px - 26},-20 Q{px - 40},6 {px},6 Q{px + 40},6 {px + 26},-20 L{px + 30},-170" fill="{fur}"/><path d="M{px - 12},6 v-18 M{px + 12},6 v-18" fill="none" stroke-width="4"/>'
        o += f'<g transform="translate(46,-{356 + sn(t * 1.8) * 4:.0f})">{head()}</g>'
        return o + '</g>'
    pounce = mode == "pounce"
    ph = t * (8.0 if pounce else 3.6)

    def leg(px, off, c):
        a = sn(ph + off) * (16 if not pounce else 10)
        k = max(0, sn(ph + off + 1.6)) * 26
        if pounce:
            a += -52 if px > 0 else 46
        return (f'<g transform="translate({px},-220) rotate({a:.1f})"><path d="M-38,-20 L-28,110 L28,110 L38,-20Z" fill="{c}"/>'
                f'<g transform="translate(0,106) rotate({k:.1f})"><path d="M-27,-6 L-24,86 Q-36,118 4,118 Q52,118 38,86 L27,-6Z" fill="{c}"/>'
                '<path d="M-4,118 v-18 M18,116 v-18" fill="none" stroke-width="4"/></g></g>')

    bob = -abs(sn(ph)) * (34 if pounce else 9)
    o += f'<g transform="translate(0,{bob:.1f}) rotate({-8 if pounce else 0})">'
    o += (f'<path d="M-190,-290 Q-340,-300 {-360 + tail:.0f},-440 Q{-365 + tail:.0f},-540 {-290 + tail:.0f},-545 Q{-315 + tail:.0f},-460 {-290 + tail * .6:.0f},-400 Q-260,-350 -170,-350Z" fill="{fur}"/>')
    o += leg(-150, _m.pi, "#1c1a26") + leg(110, _m.pi * 1.5, "#1c1a26")
    o += (f'<path d="M-220,-260 Q-220,-390 -90,-390 Q30,-420 140,-390 Q230,-360 200,-240 Q120,-160 -30,-180 Q-190,-160 -220,-260Z" fill="{fur}"/>'
          f'<path d="M-160,-372 l20,-38 l18,36 l24,-42 l16,42 l26,-40 l14,40" fill="{fur}"/>'
          f'<path d="M-130,-200 l22,40 l16,-36 l22,42 l16,-38 l24,36 l14,-40" fill="{fur}"/>')
    o += leg(-120, 0, fur) + leg(150, _m.pi * .5, fur)
    o += f'<g transform="translate(220,{-390 + sn(ph) * 6:.0f}) scale(.95)">{head()}</g>'
    return o + '</g></g>'


def flying_canoe(x, y, s=1.0, t=0.0, tilt=0.0, crew=5, flip=False, drunk=False, speed=1.0, trail=True, scared=False, empty=False):
    """Bewitched bark canoe with paddling lumberjacks, faces RIGHT, hull centre at (x, y), ~900 wide.
    drunk: the last man (steersman) wobbles with a bottle. scared: everyone throws up their arms."""
    sn = _m.sin
    f = -1 if flip else 1
    bob = sn(t * 2.0) * 18
    o = f'<g transform="translate({x},{y + bob:.1f}) scale({f * s},{s}) rotate({tilt + sn(t * 1.3) * 3:.1f})" {OUT}>'
    if trail:
        o += '<g stroke="none">'
        for i in range(16):
            u = (t * .9 * speed + i / 16) % 1.0
            o += f'<circle cx="{-440 - u * 420:.0f}" cy="{20 + sn(i * 2.3 + t * 3) * 55:.0f}" r="{16 * (1 - u) + 3:.0f}" fill="#ffd98a" opacity="{.85 * (1 - u):.2f}"/>'
        o += '</g>'
    coats = ["#8a3030", "#2c5a4a", "#7a5a26", "#34507a", "#6a3a62"]
    caps = ["#c8303a", "#2a2a30", "#c8303a", "#8a6a3a", "#2a2a30"]
    step = 640 / max(1, crew - 1)
    if not empty:
        for i in range(crew):
            px = -320 + i * step
            st = sn(t * 4.2 * speed + i * .25)
            wob = sn(t * 3.1) * 16 if (drunk and i == 0) else st * 9
            blink = .12 if (t + i * .7) % 3.3 < .12 else 1.0
            o += f'<g transform="translate({px:.0f},-30) rotate({wob:.1f})">'
            o += f'<path d="M-46,10 Q-52,-110 0,-118 Q52,-110 46,10Z" fill="{coats[i % 5]}"/>'
            o += f'<circle cx="0" cy="-150" r="40" fill="{"#e0a890" if (drunk and i == 0) else "#e2c29a"}"/>'
            o += f'<path d="M-40,-166 Q-30,-226 14,-206 Q52,-196 40,-166Z" fill="{caps[i % 5]}"/><circle cx="-34" cy="-206" r="11" fill="#e8e4da" stroke-width="4"/>'
            for ex in (2, 24):
                o += f'<ellipse cx="{ex}" cy="-152" rx="{10 if scared else 7}" ry="{(10 if scared else 7) * blink:.1f}" fill="#fff" stroke-width="3"/><circle cx="{ex + 2}" cy="-152" r="3.5" fill="#0d0f15" stroke="none"/>'
            o += f'<path d="M-16,-132 Q0,-92 34,-128 Q20,-118 -16,-132Z" fill="{"#8a3a22" if i % 2 else "#2a1c14"}" stroke-width="3"/>'
            if scared:
                o += '<ellipse cx="16" cy="-128" rx="8" ry="11" fill="#2a1014" stroke-width="3"/>'
                for d in (-1, 1):
                    o += f'<path d="M{d * 34},-86 L{d * 74 + sn(t * 22 + i) * 6:.0f},-192" stroke-width="34" fill="none"/><path d="M{d * 34},-86 L{d * 74 + sn(t * 22 + i) * 6:.0f},-192" stroke="{coats[i % 5]}" stroke-width="22" fill="none"/>'
            elif drunk and i == 0:
                ang = -110 + sn(t * 2.6) * 30
                o += (f'<g transform="translate(26,-90) rotate({ang:.0f})"><rect x="-12" y="0" width="24" height="76" fill="{coats[0]}"/>'
                      '<circle cy="84" r="14" fill="#e2c29a"/><path d="M-13,90 h26 v34 l-8,10 v22 h-10 v-22 l-8,-10Z" fill="#3a6a3a"/></g>')
            else:
                o += (f'<g transform="translate(10,-80) rotate({-42 + st * 30:.1f})"><path d="M0,0 L40,44" stroke-width="30" fill="none"/><path d="M0,0 L40,44" stroke="{coats[i % 5]}" stroke-width="18" fill="none"/>'
                      '<path d="M22,-4 L58,170" stroke="#a8743c" stroke-width="12" fill="none"/><ellipse cx="66" cy="208" rx="19" ry="46" fill="#a8743c" transform="rotate(-10,66,208)"/>'
                      '<circle cx="40" cy="44" r="14" fill="#e2c29a"/></g>')
            o += '</g>'
    o += ('<path d="M-500,-110 Q-430,20 -300,56 Q0,104 300,56 Q430,20 500,-110 Q440,-60 380,-48 Q0,-10 -380,-48 Q-440,-60 -500,-110Z" fill="#b07a3a"/>'
          '<path d="M-452,-52 Q0,28 452,-52" fill="none" stroke="#5a3a1c" stroke-width="12"/>'
          '<path d="M-300,4 l-6,40 M-150,22 l-4,52 M0,28 v54 M150,22 l4,52 M300,4 l6,40" fill="none" stroke="#5a3a1c" stroke-width="5"/>')
    return o + '</g>'


def duchess_portrait(x, y, s=1.0, cut=False, frame=True, t=0.0):
    """Original cartoon take on an 18th-century portrait of a lady in a big black hat, centred at (x, y), 440x560.
    cut=True: the canvas has been sliced out, leaving a ragged dark hole in the gold frame."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    if frame:
        o += '<rect x="-220" y="-280" width="440" height="560" fill="#c89a32"/><rect x="-196" y="-256" width="392" height="512" fill="#8a6a1e"/>'
        for cx_, cy_ in ((-208, -268), (208, -268), (-208, 268), (208, 268), (0, -268), (0, 268)):
            o += f'<circle cx="{cx_}" cy="{cy_}" r="20" fill="#e8c04a" stroke-width="4"/>'
    if cut:
        o += ('<rect x="-176" y="-236" width="352" height="472" fill="#1a1418"/>'
              '<path d="M-176,-236 H176 V236 H-176Z M-158,-216 L-70,-206 L20,-222 L150,-208 L160,-60 L146,80 L164,214 L40,204 L-60,222 L-160,206 L-148,60 L-166,-80Z" fill="#8a9a8a" fill-rule="evenodd" stroke-width="4"/>')
        return o + '</g>'
    blink = .12 if (t % 4.2) < .14 else 1.0
    o += ('<rect x="-176" y="-236" width="352" height="472" fill="#6a7a6a"/>'
          '<path d="M-176,60 Q-60,-10 40,60 Q110,0 176,40 V236 H-176Z" fill="#4a5a44" stroke="none"/>'
          '<path d="M-120,236 Q-110,60 -40,40 L44,40 Q116,60 124,236Z" fill="#e8e4da"/>'
          '<path d="M-70,62 Q0,130 74,62 L60,120 Q0,160 -56,120Z" fill="#c8d4e0" stroke-width="4"/>'
          '<path d="M-92,-60 Q-130,60 -74,110 Q-60,40 -40,10 L48,10 Q70,40 82,110 Q134,60 96,-60Z" fill="#8a7a6a"/>'
          '<rect x="-20" y="0" width="40" height="48" fill="#f0cfb0" stroke-width="4"/>'
          '<ellipse cx="0" cy="-48" rx="56" ry="68" fill="#f0cfb0"/>')
    for ex in (-21, 21):
        o += f'<ellipse cx="{ex}" cy="-54" rx="10" ry="{8 * blink:.1f}" fill="#fff" stroke-width="3"/><circle cx="{ex + 2}" cy="-54" r="{4 * (1 if blink > .5 else .1):.1f}" fill="#2a1c14" stroke="none"/>'
    o += ('<path d="M-16,-14 q16,10 32,-2" fill="none" stroke="#a8404a" stroke-width="7"/>'
          '<path d="M-58,-68 Q-50,-120 0,-114 Q56,-118 58,-68 Q20,-100 -58,-68Z" fill="#8a7a6a"/>'
          '<ellipse cx="6" cy="-116" rx="138" ry="34" fill="#17141a" transform="rotate(-10,6,-116)"/>'
          '<path d="M-60,-122 Q-60,-188 10,-182 Q76,-186 70,-134Z" fill="#17141a"/>'
          '<path d="M20,-176 Q70,-236 130,-212 Q160,-170 120,-140 Q118,-190 40,-160Z" fill="#2c2a3a"/>'
          '<path d="M-58,-140 Q4,-124 70,-146" fill="none" stroke="#4a6a9a" stroke-width="14"/>')
    return o + '</g>'


# ---------------------------------------------------------------- Tombstone Thunderbird: featherless alligator-headed flyer
def thunderbird(x, y, s=1.0, t=0.0, mode="fly", flip=False, look=(1.0, 0.0), roar=0.0, hide="#6f6a4e", belly="#c4b27e", wingc="#8a5a44"):
    """Body centred on (x, y), ~1000 units wide at s=1, faces RIGHT. mode: fly (big flaps) | rest (wings drooping, panting)
    | spread (wings flat, still)."""
    sn = _m.sin
    if mode == "fly":
        fl = sn(t * 4.2); bob = -fl * 26
    elif mode == "rest":
        fl = -0.72 + sn(t * 2.6) * 0.07; bob = sn(t * 2.6) * 6
    else:
        fl = 0.12; bob = 0
    blink = 0.12 if (t % 3.1) < 0.13 else 1.0
    f = -1 if flip else 1

    def wing(shade, sx, k):
        tipx, tipy = sx * 520, -250 * k - 40
        elx, ely = sx * 230, -210 * k - 90
        d = (f'M{sx * 30},-40 Q{elx * .6:.0f},{ely - 40:.0f} {elx:.0f},{ely:.0f} L{tipx:.0f},{tipy:.0f} '
             f'Q{sx * 430:.0f},{tipy + 90:.0f} {sx * 400:.0f},{tipy + 190:.0f} Q{sx * 320:.0f},{tipy + 130:.0f} {sx * 260:.0f},{ely + 230:.0f} '
             f'Q{sx * 180:.0f},{ely + 170:.0f} {sx * 120:.0f},{40:.0f} L{sx * 20},40Z')
        bones = (f'<path d="M{sx * 30},-30 L{elx:.0f},{ely:.0f} L{tipx:.0f},{tipy:.0f} M{elx:.0f},{ely:.0f} L{sx * 400:.0f},{tipy + 190:.0f} '
                 f'M{elx:.0f},{ely:.0f} L{sx * 260:.0f},{ely + 230:.0f}" fill="none" stroke="#3a2a22" stroke-width="12"/>')
        return f'<path d="{d}" fill="{shade}"/>' + bones + f'<path d="M{elx:.0f},{ely:.0f} l{sx * 6},-44 l{sx * 22},36Z" fill="#e8e0c8" stroke-width="4"/>'

    o = f'<g transform="translate({x},{y + bob * s:.0f}) scale({f * s},{s})" {OUT}>'
    o += wing("#64402f", -0.9, fl * .9)
    tw = sn(t * 2.3) * 34
    o += f'<path d="M-90,-30 Q-260,{-10 + tw:.0f} -360,{40 - tw:.0f} Q-430,{70 - tw:.0f} -500,{20 + tw:.0f} Q-430,{120 - tw:.0f} -340,{96 - tw:.0f} Q-230,{60 + tw:.0f} -90,70Z" fill="{hide}"/>'
    for lx in (-60, 40):
        o += f'<path d="M{lx},50 L{lx - 16},130 L{lx - 40},150 M{lx - 16},130 L{lx},156 M{lx - 16},130 L{lx + 22},148" fill="none" stroke="#3a2a22" stroke-width="20"/>'
    o += f'<ellipse cx="0" cy="10" rx="140" ry="84" fill="{hide}"/><path d="M-110,48 Q0,120 118,40 Q20,66 -110,48Z" fill="{belly}"/>'
    for i in range(5):
        o += f'<path d="M{-100 + i * 40},{-60 - (i % 3) * 6} l18,-34 l18,32Z" fill="#4a4634" stroke-width="4"/>'
    jaw = max(roar, 0.15 + 0.12 * sn(t * 2.6)) if mode != "spread" else .2
    o += f'<path d="M90,-30 Q180,-60 200,-130 L270,-96 Q230,10 110,50Z" fill="{hide}"/>'
    o += f'<g transform="translate(232,-120) rotate({sn(t * 1.7) * 5 + (8 if mode == "rest" else 0):.1f})">'
    o += f'<g transform="rotate({jaw * 30:.1f})"><path d="M-10,14 L210,16 Q222,34 196,40 L20,62 Q-20,56 -10,14Z" fill="{belly}"/>'
    o += '<path d="M60,18 l10,-18 l10,18 l18,0 l10,-18 l10,18 l18,0 l10,-18 l10,18" fill="#f4efe2" stroke-width="3"/></g>'
    o += f'<path d="M-44,-6 Q-34,-72 34,-62 Q70,-56 90,-28 L222,-20 Q250,-8 232,14 L-20,24Z" fill="{hide}"/>'
    o += '<path d="M62,14 l10,20 l10,-20 M110,14 l10,20 l10,-20 M160,14 l10,20 l10,-20" fill="#f4efe2" stroke-width="3"/>'
    o += f'<circle cx="212" cy="-20" r="6" fill="#2a1c14"/><path d="M-6,-50 L-34,-112 L24,-60Z" fill="#4a4634"/>'
    o += f'<ellipse cx="30" cy="-32" rx="23" ry="{20 * blink:.1f}" fill="#ffd23a"/><ellipse cx="{30 + look[0] * 8:.1f}" cy="{-32 + look[1] * 6:.1f}" rx="6" ry="{15 * blink:.1f}" fill="#0d0f15" stroke="none"/>'
    o += '<path d="M0,-62 L58,-48" fill="none" stroke-width="10"/></g>'
    o += wing(wingc, 0.95 if mode != "spread" else 1.0, fl)
    return o + '</g>'


# ---------------------------------------------------------------- old US Navy patrol blimp
def blimp(x, y, s=1.0, t=0.0, sag=0.0, door=0.0, crew=True, flip=False, props=True, tilt=0.0):
    """Envelope centred on (x, y), ~900 wide at s=1, nose to the RIGHT. sag 0..1 bends the middle down; door 0..1 = gondola door open."""
    sn = _m.sin
    f = -1 if flip else 1
    g = sag * 110
    o = f'<g transform="translate({x},{y + sn(t * 1.7) * 7:.0f}) rotate({tilt:.1f}) scale({f * s},{s})" {OUT}>'
    o += f'<path d="M-380,-20 L-500,-150 L-420,-150 L-300,-60Z M-380,20 L-500,150 L-420,150 L-300,70Z" fill="#8a93a8"/>'
    o += (f'<path d="M-440,0 C-300,-190 -100,{-180 + g * 1.6:.0f} 0,{-170 + g * 1.5:.0f} C120,{-175 + g * 1.5:.0f} 440,-170 450,-6 '
          f'C440,150 140,{170 + g * .5:.0f} 0,{165 + g * .8:.0f} C-130,{170 + g * .5:.0f} -300,140 -440,0Z" fill="#b9c1d2"/>')
    o += f'<path d="M-420,30 C-240,{120 + g:.0f} 220,{150 + g:.0f} 430,40" fill="none" stroke="#8a93a8" stroke-width="16"/>'
    o += f'<path d="M-250,{-110 + g:.0f} Q-270,0 -250,{120 + g * .4:.0f} M180,-138 Q200,0 180,140" fill="none" stroke="#7a8298" stroke-width="5" opacity=".7"/>'
    o += f'<circle cx="190" cy="0" r="62" fill="#e8e6da"/><circle cx="190" cy="0" r="50" fill="#27447a" stroke="none"/><path d="M190,-44 L202,-12 L236,-12 L208,8 L219,40 L190,21 L161,40 L172,8 L144,-12 L178,-12Z" fill="#f4f2ea" stroke="none"/>'
    o += f'<text x="-70" y="{26 + g * .9:.0f}" font-size="84" font-weight="bold" fill="#27447a" stroke="none" text-anchor="middle" font-family="DejaVu Sans" transform="scale({f},1)">NAVY</text>'
    gy = 165 + g * .8
    o += f'<path d="M-90,{gy - 8:.0f} L-70,{gy + 40:.0f} M90,{gy - 10:.0f} L70,{gy + 40:.0f}" fill="none"/>'
    o += f'<path d="M-130,{gy + 36:.0f} H130 L108,{gy + 132:.0f} H-96Z" fill="#59616f"/>'
    for i, wx in enumerate((-108, -38, 34)):
        o += f'<rect x="{wx}" y="{gy + 50:.0f}" width="56" height="42" rx="8" fill="#bfe0ef"/>'
        if crew and i > 0:
            o += f'<circle cx="{wx + 28}" cy="{gy + 76:.0f}" r="15" fill="#e2c29a" stroke-width="4"/><path d="M{wx + 12},{gy + 72:.0f} a16,16 0 0 1 32,0Z" fill="#5a3a22" stroke-width="3"/>'
    if door > 0:
        o += f'<rect x="-108" y="{gy + 50:.0f}" width="52" height="80" fill="#0d0f15"/>'
        o += f'<g transform="translate(-108,{gy + 50:.0f}) rotate({door * 24 + sn(t * 2.4) * 8:.1f})"><rect x="-46" y="0" width="46" height="80" fill="#6a7282"/></g>'
    o += f'<path d="M-40,{gy + 132:.0f} v20 M50,{gy + 132:.0f} v20" fill="none" stroke-width="10"/><circle cx="6" cy="{gy + 160:.0f}" r="18" fill="#14161b"/>'
    if props:
        for px in (-156, 148):
            sp = abs(sn(t * 23 + px)) * 44 + 8
            o += f'<path d="M{px},{gy + 70:.0f} h{20 if px < 0 else -20}" fill="none" stroke-width="10"/><ellipse cx="{px}" cy="{gy + 70:.0f}" rx="8" ry="{sp:.0f}" fill="#3a3d49"/>'
    return o + '</g>'


# ---------------------------------------------------------------- Vetala: pale Indian tree spirit
def vetala(x, y, s=1.0, t=0.0, mode="hang", flip=False, look=(1.0, 0.0), talk=0.0, alpha=0.96):
    """Rigged spirit. hang: (x, y) is the branch it hooks its knees over (head hangs ~330 below). sit: (x, y) is its seat
    (clinging on a shoulder). fly: (x, y) is its middle, streaking to the right."""
    sn = _m.sin
    skin, shade, cloth = "#8fd8c8", "#5aa89c", "#d86a2a"
    blink = 0.12 if (t % 2.9) < 0.13 else 1.0
    mo = talk * (0.35 + 0.65 * abs(sn(t * 8)))
    lx, ly = look
    f = -1 if flip else 1

    def limb(px, py, a, e, l1=92, l2=86, hand=True):
        g = (f'<g transform="translate({px},{py}) rotate({a:.1f})"><path d="M0,0 V{l1}" fill="none" stroke="{OUTC}" stroke-width="34"/><path d="M0,0 V{l1}" fill="none" stroke="{skin}" stroke-width="22"/>'
             f'<g transform="translate(0,{l1}) rotate({e:.1f})"><path d="M0,0 V{l2}" fill="none" stroke="{OUTC}" stroke-width="30"/><path d="M0,0 V{l2}" fill="none" stroke="{skin}" stroke-width="18"/>')
        if hand:
            g += f'<path d="M-9,{l2} l-12,34 M0,{l2} l0,40 M9,{l2} l12,34" fill="none" stroke="{skin}" stroke-width="10"/>'
        return g + '</g></g>'

    def head(upright):
        sw = sn(t * 2.2) * 18
        # long white hair always falls with gravity
        if upright:
            hair = f'<path d="M-60,-80 Q-110,10 {-90 + sw:.0f},110 L-40,40 L-20,104 L10,30 L40,100 L50,30 L{92 + sw:.0f},104 Q110,0 60,-80Z" fill="#e8ece6"/>'
        else:
            hair = f'<path d="M-58,-50 Q-80,-160 {-60 + sw:.0f},-230 L-30,-130 L{-4 + sw:.0f},-250 L22,-130 L{62 + sw:.0f},-214 Q84,-130 58,-50Z" fill="#e8ece6"/>'
        h = hair + f'<ellipse cx="0" cy="-30" rx="66" ry="72" fill="{skin}"/><path d="M-62,-42 L-112,-78 L-58,-4Z M62,-42 L112,-78 L58,-4Z" fill="{skin}"/>'
        h += '<path d="M-48,-80 Q0,-122 48,-80 Q20,-92 0,-76 Q-20,-92 -48,-80Z" fill="#e8ece6"/>'
        for ex in (-27, 27):
            h += (f'<ellipse cx="{ex}" cy="-40" rx="20" ry="{21 * blink:.1f}" fill="#fff3a0"/>'
                  f'<circle cx="{ex + lx * 7:.1f}" cy="{-40 + ly * 7:.1f}" r="{8 if blink > .5 else 1}" fill="#c8301a" stroke="none"/>')
        h += '<path d="M-52,-72 L-12,-60 M52,-72 L12,-60" fill="none" stroke-width="8"/>'
        h += f'<path d="M-36,0 Q0,{18 + mo * 4:.0f} 36,0 Q0,{26 + mo * 34:.0f} -36,0Z" fill="#2a1014" stroke-width="5"/>'
        h += '<path d="M-22,6 l6,14 l7,-11 M22,6 l-6,14 l-7,-11" fill="#f4efe2" stroke-width="3"/>'
        return h

    def torso():
        return (f'<path d="M-44,0 Q-62,-84 -46,-158 Q0,-182 46,-158 Q62,-84 44,0Z" fill="{skin}"/>'
                f'<path d="M-26,-118 q26,12 52,0 M-24,-86 q24,12 48,0 M-20,-56 q20,10 40,0" fill="none" stroke="{shade}" stroke-width="7"/>'
                f'<path d="M-50,-16 H50 L62,62 L34,34 L14,80 L-8,38 L-34,74 L-60,40Z" fill="{cloth}"/>')

    OUTC = "#0d0f15"
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} opacity="{alpha}">'
    if mode == "hang":
        sway = sn(t * 1.6) * 8
        o += f'<g transform="rotate({sway:.1f})">'
        for sx in (-30, 30):
            o += f'<path d="M{sx},92 C{sx},-20 {sx * 2.2:.0f},-50 {sx * 2.4:.0f},12" fill="none" stroke="{OUTC}" stroke-width="36"/><path d="M{sx},92 C{sx},-20 {sx * 2.2:.0f},-50 {sx * 2.4:.0f},12" fill="none" stroke="{skin}" stroke-width="24"/>'
        o += f'<g transform="translate(0,84) rotate(180)">{torso()}</g>'
        o += limb(-46, 222, 14 + sn(t * 2.1) * 12, 10) + limb(46, 222, -14 - sn(t * 1.8) * 12, -10)
        o += f'<g transform="translate(0,270)">{head(False)}</g></g>'
    elif mode == "sit":
        o += f'<g transform="translate(0,{sn(t * 2.3) * 5:.1f})">'
        o += limb(-34, -8, 30 + sn(t * 3) * 6, -40, 80, 74, False) + limb(34, -8, -34 - sn(t * 3 + 1) * 6, 40, 80, 74, False)
        o += f'<g transform="rotate({8 + sn(t * 1.4) * 4:.1f})">{torso()}'
        o += limb(-48, -142, 40 + sn(t * 2) * 8, -86, 78, 72)
        o += f'<g transform="translate(0,-196) rotate({sn(t * 1.9) * 9:.1f})">{head(True)}</g>'
        o += limb(48, -142, -70 - sn(t * 2.6) * 18, -40 - sn(t * 3.1) * 14, 78, 72) + '</g></g>'
    else:
        w = sn(t * 7)
        o += f'<g transform="translate(0,{w * 14:.0f})">'
        for i in range(4):
            o += f'<path d="M{-110 - i * 20},{-50 + i * 34} q-90,{w * 20:.0f} -{200 - i * 20},0" fill="none" stroke="#bff4e8" stroke-width="10" opacity=".55"/>'
        o += f'<path d="M-40,-30 Q-150,{w * 40:.0f} -270,{-20 - w * 30:.0f} Q-150,{60 + w * 30:.0f} -40,40Z" fill="{cloth}"/>'
        o += f'<g transform="translate(-40,0) rotate(78)">{torso()}{limb(-44, -140, 150 + w * 12, 12)}{limb(44, -140, -152 - w * 12, -12)}</g>'
        o += f'<g transform="translate(166,-20) rotate({6 + w * 6:.1f})">{head(True)}</g></g>'
    return o + '</g>'


def speech(x, y, text, s=1.0, rx=230, ry=120, fs=110, tail=(-60, 110), fill="#efe8dc", tc="#17120d"):
    """Comic speech bubble centred at (x, y); tail points to (x+tail[0], y+tail[1])."""
    tx, ty = tail
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><ellipse rx="{rx}" ry="{ry}" fill="{fill}"/>'
            f'<path d="M{tx * .3 - 40:.0f},{ry - 20} L{tx},{ty} L{tx * .3 + 40:.0f},{ry - 14}Z" fill="{fill}"/>'
            f'<text x="0" y="{fs * .34:.0f}" font-size="{fs}" font-weight="bold" fill="{tc}" stroke="none" text-anchor="middle">{text}</text></g>')


def giant_stone(x, y, w=900, marks=False, tilt=0.0):
    """The Cardiff Giant: a stone man lying on his back, head to the left, toes up (centre of body at (x, y) on the ground)."""
    st, sh = "#b9b6a6", "#8d8a7c"
    hw = w / 2
    o = f'<g transform="translate({x},{y}) rotate({tilt})" {OUT} stroke-linejoin="round">'
    # legs
    for dy in (-12, -88):
        o += f'<path d="M{-hw * .05:.0f},{dy - 36} H{hw * .82:.0f} Q{hw * .9:.0f},{dy - 36} {hw * .9:.0f},{dy} Q{hw * .9:.0f},{dy + 36} {hw * .82:.0f},{dy + 36} H{-hw * .05:.0f}Z" fill="{st}"/>'
    # feet pointing up
    o += f'<path d="M{hw * .8:.0f},-124 L{hw * .98:.0f},-190 L{hw * 1.02:.0f},-100Z M{hw * .8:.0f},-44 L{hw * .98:.0f},-8 L{hw * 1.02:.0f},-64Z" fill="{sh}"/>'
    # torso
    o += f'<path d="M{-hw * .62:.0f},-150 Q{-hw * .3:.0f},-190 {hw * .1:.0f},-150 L{hw * .1:.0f},6 Q{-hw * .3:.0f},40 {-hw * .62:.0f},6Z" fill="{st}"/>'
    # arms folded
    o += f'<path d="M{-hw * .5:.0f},-120 Q{-hw * .2:.0f},-60 {hw * .02:.0f},-96 L{hw * .0:.0f},-60 Q{-hw * .25:.0f},-20 {-hw * .52:.0f},-70Z" fill="{sh}"/>'
    # head
    o += f'<ellipse cx="{-hw * .78:.0f}" cy="-72" rx="96" ry="106" fill="{st}"/>'
    o += f'<path d="M{-hw * .78 - 60:.0f},-100 q26,-18 52,0 M{-hw * .78 + 14:.0f},-100 q26,-18 52,0" fill="none" stroke-width="8"/>'
    o += f'<path d="M{-hw * .78 + 10:.0f},-90 q-14,34 6,46" fill="none" stroke-width="8"/><path d="M{-hw * .78 - 40:.0f},-30 q36,18 76,0" fill="none" stroke-width="8"/>'
    o += f'<path d="M{-hw * .78 - 96:.0f},-96 Q{-hw * .78 - 20:.0f},-210 {-hw * .78 + 96:.0f},-100 Q{-hw * .78:.0f},-160 {-hw * .78 - 96:.0f},-96Z" fill="{sh}"/>'
    if marks:
        for i in range(9):
            mx, my = -hw * .55 + i * hw * .14, -120 + (i % 3) * 36
            o += f'<path d="M{mx:.0f},{my} l26,-12 M{mx + 4:.0f},{my + 14} l24,-10" fill="none" stroke="#ff6a3a" stroke-width="7"/>'
    return o + '</g>'


def sealskin(x, y, s=1.0, col="#4f525c", rot=0.0):
    """A limp, empty seal skin (static prop) lying on the ground at (x, y)."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT} stroke-linejoin="round" fill="{col}">'
            '<path d="M-190,0 Q-160,-70 -60,-60 Q40,-110 140,-50 Q220,-40 200,10 Q150,40 60,30 Q-20,50 -90,36 Q-160,50 -190,0Z"/>'
            '<path d="M-190,0 Q-250,-30 -240,20 Q-210,30 -190,0Z M130,-48 Q190,-110 230,-70 Q200,-40 150,-30Z"/>'
            '<ellipse cx="-30" cy="-20" rx="16" ry="9" fill="#0d0f15" stroke="none"/><ellipse cx="40" cy="-14" rx="16" ry="9" fill="#0d0f15" stroke="none"/></g>')


def seal(x, y, s=1.0, t=0.0, mode="swim", flip=False, look=(1.0, 0.0), up=1.0, col="#6c6f78", belly="#a8a99f"):
    """Rigged seal. swim: (x, y) is the water surface; the head bobs, blinks, whiskers twitch, a flipper waves; up (0-1) raises the head.
    rock: (x, y) is a rock top; the seal lies there, breathing, head turning, tail flipper flapping. Faces right (flip=True faces left)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = 0.1 if (t % 3.3) < 0.14 else 1.0
    lx, ly = look
    eye = lambda ex, ey: (f'<ellipse cx="{ex}" cy="{ey}" rx="21" ry="{23 * blink:.1f}" fill="#0b0b10"/>'
                          f'<circle cx="{ex + lx * 6 - 6:.1f}" cy="{ey + ly * 6 - 8:.1f}" r="{6 if blink > .5 else 0}" fill="#fff" stroke="none"/>')
    wh = sn(t * 9) * 4

    def head():
        h = f'<path d="M-100,-10 Q-110,-110 0,-118 Q104,-116 108,-10 Q110,70 0,84 Q-104,70 -100,-10Z" fill="{col}"/>'
        h += f'<ellipse cx="40" cy="26" rx="72" ry="52" fill="{belly}"/>'
        h += '<ellipse cx="86" cy="4" rx="26" ry="19" fill="#15151b"/>'
        h += eye(-8, -30) + eye(62, -34)
        h += '<path d="M-6,-62 q22,-12 44,-2 M56,-64 q24,-10 44,6" fill="none" stroke-width="6"/>'
        for k in (-1, 0, 1):
            h += f'<path d="M64,{34 + k * 14} q60,{k * 20 + wh:.0f} 112,{k * 32 + wh * 2:.0f}" fill="none" stroke="#efe8dc" stroke-width="4"/>'
        h += f'<path d="M20,52 q24,{10 + 4 * sn(t * 1.3):.0f} 52,-2" fill="none" stroke-width="6"/>'
        return h

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} stroke-linejoin="round">'
    if mode == "swim":
        bob = sn(t * 1.6) * 9
        hy = -60 - 150 * up + bob
        o += f'<path d="M-330,60 Q-250,-40 -130,-30 Q-60,{hy + 80:.0f} 40,{hy + 90:.0f} L40,200 L-330,200Z" fill="{col}"/>'
        o += f'<g transform="translate(0,{hy:.0f}) rotate({sn(t * .9) * 6 + lx * 5:.1f})">{head()}</g>'
        o += (f'<g transform="translate(-60,{hy + 140:.0f}) rotate({-40 + sn(t * 3.2) * 28:.0f})"><path d="M0,0 Q-26,70 8,120 Q50,60 30,0Z" fill="{col}"/></g>')
    else:
        br = sn(t * 1.8) * 5
        o += f'<g transform="translate(0,{br * .4:.1f})"><path d="M-330,-10 Q-300,-170 -120,-150 Q80,-170 120,-40 Q120,0 40,2 H-300Z" fill="{col}"/>'
        o += f'<path d="M-120,-12 Q0,-60 100,-30 Q60,0 -100,0Z" fill="{belly}" stroke="none"/>'
        o += f'<g transform="translate(-320,-30) rotate({sn(t * 2.4) * 16:.1f})"><path d="M0,0 Q-70,-50 -120,-10 Q-70,10 -120,50 Q-50,50 0,24Z" fill="{col}"/></g>'
        o += f'<g transform="translate(100,-190) rotate({sn(t * .8) * 8 + lx * 6:.1f})">{head()}</g>'
        o += f'<g transform="translate(-20,-60) rotate({20 + sn(t * 2.6) * 24:.0f})"><path d="M0,0 Q50,40 20,100 Q-30,70 -26,0Z" fill="{col}"/></g></g>'
    return o + '</g>'


def _limb(x1, y1, x2, y2, w, col, ol="#0d0f15"):
    """Thick outlined limb segment (round caps)."""
    return (f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{ol}" stroke-width="{w + 10}" stroke-linecap="round" fill="none"/>'
            f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>')


def hidebehind(x, y, s=1.0, t=0.0, mode="stalk", flip=False, look=(1.0, 0.0), col="#58564a", glow_col="#e8f2c8"):
    """Rigged hidebehind: lanky bark-grey woodland creature (~520 units tall) with very long arms and two pale glowing eyes, no mouth.
    Feet at (x, y). mode: stalk (creeps, long strides) | peek (stands, sways, head leans out sideways) | freeze (stiff like a trunk, eyes only) | run (long fast strides).
    Faces right (flip=True faces left)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * (3.6 if mode == "stalk" else 8.0 if mode == "run" else 0)
    bob = lean = 0.0; la = ra = lk = rk = 0.0
    sh_a, el_a, sh_b, el_b = 8 + sn(t * 1.3) * 3, -10, -8 - sn(t * 1.3) * 3, -10
    hx = hy = 0.0; hr = sn(t * .8) * 3
    if mode in ("stalk", "run"):
        amp = 24 if mode == "stalk" else 40
        la, ra = sn(ph) * amp, -sn(ph) * amp
        lk, rk = max(0, sn(ph + 1.3)) * 40, max(0, sn(ph + 1.3 + _m.pi)) * 40
        bob = -abs(sn(ph)) * (9 if mode == "stalk" else 16); lean = 16 if mode == "stalk" else 28
        sh_a, sh_b = -sn(ph) * amp * 1.2 + 10, sn(ph) * amp * 1.2 - 10; el_a = el_b = -16 if mode == "stalk" else -60
        hx = 22; hr = 10
    elif mode == "peek":
        sw = sn(t * 1.1)
        lean = sw * 8; hx = 26 + 26 * sw; hy = 4; hr = 14 * sw
        sh_a, el_a = -18 + sn(t * 1.7) * 5, -30
    else:
        lean = 0; hr = 0
    blink = 0.15 if (t % 4.1) < 0.14 else 1.0
    lx, ly = look

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 150, 24, col)}'
                f'<g transform="translate(0,150) rotate({e:.1f})">{_limb(0, 0, 0, 160, 20, col)}'
                f'<path d="M0,160 l-14,50 M0,160 l2,56 M0,160 l16,46" stroke="#0d0f15" stroke-width="11" stroke-linecap="round" fill="none"/>'
                f'<path d="M0,160 l-14,50 M0,160 l2,56 M0,160 l16,46" stroke="{col}" stroke-width="5" stroke-linecap="round" fill="none"/></g></g>')

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 135, 26, col)}'
                f'<g transform="translate(0,135) rotate({k:.1f})">{_limb(0, 0, 0, 125, 22, col)}'
                f'<path d="M-6,122 Q-6,138 18,138 Q44,138 46,128 Q30,118 10,120Z" fill="#2c2b24" {OUT}/></g></g>')

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" stroke-linejoin="round"><g transform="translate(0,{bob:.1f})">'
    o += f'<g transform="translate(-14,-262)">{leg(la, lk)}</g><g transform="translate(14,-262)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(0,-262) rotate({lean:.1f})">'
    o += f'<g transform="translate(-6,-168)">{arm(sh_a, el_a)}</g>'
    o += f'<path d="M-30,6 Q-40,-90 -20,-176 L28,-176 Q44,-90 30,6Z" fill="{col}" {OUT}/>'
    o += '<path d="M-14,-120 q10,-8 22,0 M-18,-60 q14,-8 26,2" fill="none" stroke="#3a3a30" stroke-width="5"/>'
    o += f'<ellipse cx="-12" cy="-50" rx="14" ry="9" fill="#4d6a44"/><ellipse cx="14" cy="-130" rx="11" ry="7" fill="#4d6a44"/>'
    o += f'<g transform="translate(0,-176)">{_limb(0, 0, 4, -26, 20, col)}'
    o += (f'<g transform="translate({hx:.1f},{-34 + hy:.1f}) rotate({hr:.1f})">'
          f'<path d="M-38,-6 Q-42,-86 4,-92 Q46,-86 40,-4 Q22,26 0,28 Q-26,26 -38,-6Z" fill="{col}" {OUT}/>'
          '<path d="M-20,-92 L-34,-140 M-20,-92 L-4,-132 M14,-94 L30,-146 M14,-94 L38,-122" stroke="#0d0f15" stroke-width="14" stroke-linecap="round" fill="none"/>'
          f'<path d="M-20,-92 L-34,-140 M-20,-92 L-4,-132 M14,-94 L30,-146 M14,-94 L38,-122" stroke="{col}" stroke-width="7" stroke-linecap="round" fill="none"/>')
    for ex in (-10, 22):
        o += (f'<ellipse cx="{ex}" cy="-44" rx="17" ry="{21 * blink:.1f}" fill="#0b0d08"/>'
              f'<ellipse cx="{ex + lx * 4:.1f}" cy="{-44 + ly * 4:.1f}" rx="9" ry="{12 * blink:.1f}" fill="{glow_col}" stroke="none"/>')
    o += '<path d="M-14,-6 l14,-6 l14,6" fill="none" stroke="#2c2b24" stroke-width="5"/></g></g>'
    o += f'<g transform="translate(6,-168)">{arm(sh_b, el_b)}</g>'
    o += '</g></g></g>'
    return o


def domovoi(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1.0, 0.0), shirt="#a8442c", beard="#c9c8c0", skin="#d9a98a"):
    """Rigged domovoi: small shaggy Slavic house spirit (~260 units tall), huge grey beard, bushy brows, bast shoes.
    Feet at (x, y). mode: stand (breathing, looking around) | walk (tiptoe) | wave | eat (holds bread to mouth, munches) | angry (stomps, shakes a fist, jumps) | sit.
    Faces right (flip=True faces left)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 4.5
    bob = lean = 0.0; la = ra = lk = rk = 0.0
    al, el, ar, er = 10 + sn(t * 1.5) * 3, -12, -10 - sn(t * 1.5) * 3, -12
    hr = sn(t * .9) * 4 + look[0] * 4
    mouth = 0.0; item = None
    if mode == "walk":
        la, ra = sn(ph) * 24, -sn(ph) * 24
        lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 1.3 + _m.pi)) * 30
        bob = -abs(sn(ph)) * 6; lean = 6; al, ar = -sn(ph) * 20, sn(ph) * 20
    elif mode == "wave":
        ar, er = -150 + sn(t * 4) * 8, -25 + sn(t * 9) * 22; bob = sn(t * 1.6) * 2
    elif mode == "eat":
        k = .5 + .5 * sn(t * 2.2)
        ar, er = -40 - 80 * k, -60 - 40 * k; al, el = -20, -30; mouth = abs(sn(t * 7)) * .8 if k > .6 else 0; item = "bread"
        bob = sn(t * 1.8) * 2
    elif mode == "angry":
        j = abs(sn(t * 7))
        bob = -j * 16; ar, er = -130 + sn(t * 12) * 18, -50; al, el = 50 + sn(t * 11) * 14, 30
        la, ra = sn(t * 7) * 10, -sn(t * 7) * 10; mouth = .7; hr = sn(t * 10) * 6; lean = 4
    else:
        bob = sn(t * 1.8) * 2
    blink = 0.12 if (t % 3.3) < 0.12 else 1.0
    lx, ly = look

    def arm(a, e, it):
        g = (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 62, 20, shirt)}'
             f'<g transform="translate(0,62) rotate({e:.1f})">{_limb(0, 0, 0, 56, 17, shirt)}<circle cy="62" r="13" fill="{skin}" {OUT}/>')
        if it == "bread":
            g += f'<g transform="translate(0,66) rotate({-(a + e + lean):.1f})"><ellipse cx="14" cy="-6" rx="34" ry="20" fill="#c98a45" {OUT}/><path d="M-6,-14 q10,-6 20,0 M10,-4 q10,-6 20,0" fill="none" stroke="#7a4a1c" stroke-width="4"/></g>'
        return g + '</g></g>'

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 50, 22, "#4a3a2a")}'
                f'<g transform="translate(0,50) rotate({k:.1f})">{_limb(0, 0, 0, 44, 20, "#e0d6b8")}'
                f'<path d="M-18,40 Q-20,58 0,58 Q34,58 38,48 Q28,38 12,38Z" fill="#8a6a3a" {OUT}/></g></g>')

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" stroke-linejoin="round"><g transform="translate(0,{bob:.1f})">'
    o += f'<g transform="translate(-14,-100)">{leg(la, lk)}</g><g transform="translate(14,-100)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(0,-100) rotate({lean:.1f})">'
    o += f'<g transform="translate(-34,-96)">{arm(al, el, None)}</g>'
    o += f'<path d="M-44,10 Q-56,-60 -30,-110 L30,-110 Q56,-60 44,10Z" fill="{shirt}" {OUT}/><path d="M-44,-4 H44" stroke="#e8d8a0" stroke-width="9"/>'
    o += (f'<g transform="translate(0,-112) rotate({hr:.1f})">'
          f'<path d="M-52,-6 Q-62,-80 0,-86 Q62,-80 52,-6 Q56,70 6,120 Q-8,132 -14,118 Q-58,70 -52,-6Z" fill="{beard}" {OUT}/>'
          '<path d="M-30,40 q6,30 14,50 M10,44 q4,30 -2,60 M30,24 q8,26 4,44" fill="none" stroke="#8a8a84" stroke-width="5"/>'
          f'<ellipse cx="0" cy="-30" rx="42" ry="40" fill="{skin}" {OUT}/>'
          f'<path d="M-46,-50 Q-40,-92 0,-86 Q40,-92 46,-50 Q30,-70 0,-68 Q-30,-70 -46,-50Z" fill="{beard}" {OUT}/>')
    for ex in (-17, 17):
        o += (f'<ellipse cx="{ex}" cy="-34" rx="9" ry="{10 * blink:.1f}" fill="#fff" stroke-width="4"/>'
              f'<circle cx="{ex + lx * 3:.1f}" cy="{-34 + ly * 3:.1f}" r="{4.5 if blink > .5 else 0}" fill="#0d0f15" stroke="none"/>')
    o += ('<path d="M-30,-48 Q-18,-62 -6,-46 M30,-48 Q18,-62 6,-46" fill="none" stroke="#8a8a84" stroke-width="12" stroke-linecap="round"/>'
          f'<path d="M-6,-30 Q0,-8 12,-12 Q8,-28 6,-30Z" fill="#c98c6a" {OUT}/>'
          f'<ellipse cx="0" cy="2" rx="14" ry="{3 + 9 * mouth:.1f}" fill="#4a1c1c" stroke-width="4"/></g>')
    o += f'</g><g transform="translate(34,-196)">{arm(ar, er, item)}</g>'
    o += '</g></g>'
    return o


# ---------------------------------------------------------------- 122-124 rigs
def _wisp(x, y, t, n=3, col="#9aa0aa", sp=1.0):
    """A few rising smoke puffs from (x, y)."""
    o = ""
    for k in range(n):
        u = ((t * .8 * sp) + k / n) % 1.0
        o += f'<circle cx="{x + _m.sin(u * 6 + k) * 8:.1f}" cy="{y - u * 70:.1f}" r="{5 + u * 9:.1f}" fill="{col}" stroke="none" opacity="{.6 * (1 - u):.2f}"/>'
    return o


def blackbeard(x, y, s=1.0, t=0.0, mode="stand", flip=False, head=True, ghost=False, look=(1.0, 0.0), orb=False, alpha=1.0):
    """Rigged Blackbeard (~450 units tall): long dark coat, tricorn hat, huge black beard with smoking fuses, cutlass.
    Feet at (x, y). mode: stand (breathes, laughs) | fight (lunges and slashes the cutlass) | swim (lies flat, crawl strokes; (x, y) is the hip) | search (slow walk, arms groping ahead) | call (one arm raised, waving).
    head=False: headless (collar only; orb=True floats a pale light where the head should be). ghost=True: pale blue see-through colours. Faces right (flip=True left)."""
    sn = _m.sin
    f = -1 if flip else 1
    coat, coat2, pants, skin, hatc = (("#34456a", "#27345a", "#222c46", "#a9c8d8", "#1e2a44") if ghost else ("#6a1f24", "#4a1519", "#1d1f28", "#d6a888", "#17181d"))
    ph = t * (3.0 if mode == "search" else 5.0)
    bob = lean = 0.0; la = ra = lk = rk = 0.0
    al, el, ar, er = 8 + sn(t * 1.4) * 3, -12, -8 - sn(t * 1.4) * 3, -12
    hr = sn(t * .9) * 3 + look[0] * 3
    item = None; laugh = 0.0
    if mode == "stand":
        bob = sn(t * 1.6) * 3
        laugh = max(0.0, sn(t * 2.2)) ** 2; hr = -10 * laugh; lean = -4 * laugh
        ar, er = -30 - 20 * laugh, -50; item = "sword"
    elif mode == "fight":
        k = sn(t * 4.2)
        lean = 8 + 6 * k; bob = -abs(k) * 6
        ar, er = -70 + 110 * k, -20 + 20 * k; item = "sword"
        al, el = 40 - 20 * k, -30
        la, ra = 24, -18
    elif mode == "search":
        la, ra = sn(ph) * 20, -sn(ph) * 20
        lk, rk = max(0, sn(ph + 1.3)) * 28, max(0, sn(ph + 1.3 + _m.pi)) * 28
        bob = -abs(sn(ph)) * 6; lean = 6
        al, el = -84 + sn(t * 2) * 6, -10; ar, er = -92 + sn(t * 2 + 1) * 6, -8
    elif mode == "call":
        bob = sn(t * 1.6) * 2
        ar, er = -150 + sn(t * 3) * 8, -20 + sn(t * 6) * 14
    elif mode == "swim":
        la, ra = sn(t * 8) * 16, -sn(t * 8) * 16
        al, el = (t * 190) % 360, -6; ar, er = (t * 190 + 180) % 360, -6
        lean = 0; bob = sn(t * 2) * 6
    blink = 0.12 if (t % 3.5) < 0.12 else 1.0
    lx, ly = look

    def limb(a, k, col, up=64, lo=62, w=22):
        return (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, up, w, col)}'
                f'<g transform="translate(0,{up}) rotate({k:.1f})">{_limb(0, 0, 0, lo, w - 3, col)}')

    def arm(a, e, it, front=True):
        g = limb(a, e, coat, 70, 66, 24) + f'<circle cy="70" r="15" fill="{skin}" {OUT}/>'
        if it == "sword":
            g += ('<g transform="translate(0,70) rotate(-90)"><path d="M-8,4 L-6,150 L0,176 L6,150 L8,4Z" fill="#dfe6f0" stroke-width="5"/>'
                  '<rect x="-28" y="-2" width="56" height="12" fill="#c9a24a"/><rect x="-6" y="-26" width="12" height="28" fill="#4a3322"/></g>')
        return g + '</g></g>'

    def leg(a, k):
        return (limb(a, k, pants, 78, 74, 26) + f'<path d="M-16,70 Q-18,90 4,90 Q34,90 38,80 Q28,68 10,68Z" fill="#14161c" {OUT}/></g></g>')

    def headsvg():
        o = f'<g transform="rotate({hr:.1f})">'
        o += f'<path d="M-30,-8 Q-34,-62 0,-66 Q34,-62 30,-8Z" fill="{skin}" {OUT}/>'
        o += ('<path d="M-46,-10 Q-60,60 -10,92 Q0,104 10,92 Q60,60 46,-10 Q40,-40 28,-30 Q10,-20 0,-24 Q-10,-20 -28,-30 Q-40,-40 -46,-10Z" '
              'fill="#14141a" ' + OUT + '/>')
        o += '<path d="M-30,20 q-4,30 -20,44 M30,20 q4,30 20,44 M-10,40 q-2,20 -6,40 M12,40 q2,20 6,40" fill="none" stroke="#2c2c36" stroke-width="5"/>'
        for ex in (-14, 14):
            o += (f'<ellipse cx="{ex}" cy="-40" rx="9" ry="{9 * blink:.1f}" fill="#fff" stroke-width="4"/>'
                  f'<circle cx="{ex + lx * 3:.1f}" cy="{-40 + ly * 3:.1f}" r="{4 if blink > .5 else 0}" fill="#0d0f15" stroke="none"/>')
        o += '<path d="M-24,-56 L-4,-48 M24,-56 L4,-48" stroke="#14141a" stroke-width="7" stroke-linecap="round"/>'
        o += f'<ellipse cx="0" cy="{14 + 8 * laugh:.1f}" rx="{14 + 4 * laugh:.1f}" ry="{4 + 11 * laugh:.1f}" fill="#4a1010" stroke-width="4"/>'
        # tricorn hat
        o += (f'<path d="M-64,-56 Q-70,-84 -40,-86 L-30,-124 Q0,-136 30,-124 L40,-86 Q70,-84 64,-56 Q0,-72 -64,-56Z" fill="{hatc}" {OUT}/>'
              '<path d="M-30,-100 Q0,-110 30,-100" fill="none" stroke="#c9a24a" stroke-width="5"/>')
        o += f'<circle cx="-46" cy="-14" r="6" fill="#ff9a2a" stroke="none"/><circle cx="46" cy="-14" r="6" fill="#ff9a2a" stroke="none"/>'
        o += _wisp(-46, -18, t, 3, "#8a8e98") + _wisp(46, -18, t + .3, 3, "#8a8e98")
        return o + '</g>'

    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" stroke-linejoin="round">'
    if mode == "swim":
        o += f'<g transform="translate(0,{bob:.1f})">'
        for sgn, ph0 in ((-1, 0.0), (1, 3.14)):
            kick = sn(t * 8 + ph0) * 18
            o += _limb(-110, sgn * 14, -250, sgn * 14 + kick, 26, pants)
            o += f'<ellipse cx="-262" cy="{sgn * 14 + kick * 1.05:.1f}" rx="26" ry="12" fill="#14161c" {OUT}/>'
        o += f'<path d="M-120,-46 Q-130,0 -120,46 L96,46 Q112,0 96,-46Z" fill="{coat}" {OUT}/><rect x="-30" y="-46" width="16" height="92" fill="#c9a24a" {OUT}/>'
        for ph0 in (0.0, 3.14):
            ang = t * 5.2 + ph0
            hx_, hy_ = 60 + _m.cos(ang) * 150, -10 + _m.sin(ang) * 110
            o += _limb(60, -10, 60 + (hx_ - 60) * .5, -10 + (hy_ + 10) * .5 - 8, 24, coat) + _limb(60 + (hx_ - 60) * .5, -10 + (hy_ + 10) * .5 - 8, hx_, hy_, 20, coat)
            o += f'<circle cx="{hx_:.1f}" cy="{hy_:.1f}" r="15" fill="{skin}" {OUT}/>'
        o += f'<path d="M92,-26 L116,-14 L116,14 L92,26Z" fill="{coat2}" {OUT}/>'
        if head:
            o += f'<g transform="translate(150,-6) rotate(80) scale(.8)">{headsvg()}</g>'
        elif orb:
            o += glow(150, -30, 80, "#cfe8ff", .8)
        return o + '</g></g>'
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += f'<g transform="translate(-16,-150)">{leg(la, lk)}</g><g transform="translate(16,-150)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(0,-150) rotate({lean:.1f})">'
    o += f'<g transform="translate(-36,-124)">{arm(al, el, None)}</g>'
    o += (f'<path d="M-46,26 Q-62,-60 -34,-134 L34,-134 Q62,-60 46,26Z" fill="{coat}" {OUT}/>'
          f'<path d="M-6,-134 L0,26 M-46,-40 H46" stroke="{coat2}" stroke-width="8" fill="none"/><rect x="-46" y="-30" width="92" height="14" fill="#c9a24a" {OUT}/>')
    o += '<path d="M-30,-130 L0,-80 L30,-130" fill="#e8e4d4" ' + OUT + '/>'
    o += f'<g transform="translate(0,-134)">{_limb(0, 0, 0, -22, 22, skin)}'
    if head:
        o += f'<g transform="translate(0,-82)">{headsvg()}</g>'
    elif orb:
        o += glow(0, -80 + sn(t * 2) * 8, 90 + sn(t * 5) * 8, "#cfe8ff", .85) + f'<circle cx="0" cy="{-80 + sn(t * 2) * 8:.1f}" r="22" fill="#eaf6ff" stroke="none" opacity=".9"/>'
    o += '</g>'
    o += f'<g transform="translate(36,-124)">{arm(ar, er, item)}</g>'
    return o + '</g></g></g>'


def _bone(x, y, rot=0.0, L=60, col="#e8e2cc"):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})"><path d="M0,{-L / 2} V{L / 2}" stroke="#0d0f15" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M0,{-L / 2} V{L / 2}" stroke="{col}" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="-7" cy="{-L / 2}" r="8" fill="{col}" {OUT}/><circle cx="7" cy="{-L / 2}" r="8" fill="{col}" {OUT}/>'
            f'<circle cx="-7" cy="{L / 2}" r="8" fill="{col}" {OUT}/><circle cx="7" cy="{L / 2}" r="8" fill="{col}" {OUT}/></g>')


def silbon(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(1.0, 0.0), alpha=1.0, sack=True):
    """Rigged El Silbon, the Whistler (~640 units tall): very tall, thin, pale ghost in a ragged shirt and a wide llanero hat, big sack of bones on his back, glowing eyes.
    Feet at (x, y). mode: stand (sways, slowly turns his head) | walk (long creeping strides, sack rattles) | whistle (stands, lips pursed, music notes drift out) | count (hunched, holds up one bone at a time) | reach (long arm stretched out).
    Faces right (flip=True left)."""
    sn = _m.sin
    f = -1 if flip else 1
    skin, shirt, pants = "#bcc6c0", "#6a6a5a", "#2a2a30"
    ph = t * 3.2
    bob = lean = 0.0; la = ra = lk = rk = 0.0
    al, el, ar, er = 6 + sn(t * 1.1) * 3, -10, -6 - sn(t * 1.1) * 3, -12
    hr = sn(t * .7) * 5 + look[0] * 3
    whistle = 0.0; hold = None; sway = sn(t * 1.0) * 3
    if mode == "walk":
        la, ra = sn(ph) * 26, -sn(ph) * 26
        lk, rk = max(0, sn(ph + 1.3)) * 36, max(0, sn(ph + 1.3 + _m.pi)) * 36
        bob = -abs(sn(ph)) * 10; lean = 7; al, ar = -sn(ph) * 22 + 8, sn(ph) * 22 - 8
        sway = 0
    elif mode == "whistle":
        whistle = 1.0; hr = sn(t * 1.3) * 6 - 4
    elif mode == "count":
        lean = 22; bob = sn(t * 2) * 3
        k = .5 + .5 * sn(t * 2.4)
        ar, er = -50 - 50 * k, -60 - 30 * k; hold = "bone"; al, el = -30, -50; hr = 8
    elif mode == "reach":
        ar, er = -88 + sn(t * 3) * 4, -4; lean = 6; whistle = .5
    blink = 0.1 if (t % 4.3) < 0.12 else 1.0
    lx, ly = look

    def arm(a, e, h=None):
        g = (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 120, 16, shirt)}'
             f'<g transform="translate(0,120) rotate({e:.1f})">{_limb(0, 0, 0, 118, 13, skin)}'
             f'<path d="M0,118 l-9,34 M0,118 l1,38 M0,118 l11,32" stroke="#0d0f15" stroke-width="10" stroke-linecap="round" fill="none"/>'
             f'<path d="M0,118 l-9,34 M0,118 l1,38 M0,118 l11,32" stroke="{skin}" stroke-width="4" stroke-linecap="round" fill="none"/>')
        if h == "bone":
            g += _bone(14, 150, 20 + sn(t * 3) * 14, 70)
        return g + '</g></g>'

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 150, 18, pants)}'
                f'<g transform="translate(0,150) rotate({k:.1f})">{_limb(0, 0, 0, 140, 15, pants)}'
                f'<path d="M-12,134 Q-14,152 6,152 Q36,152 40,142 Q30,130 12,132Z" fill="#14141a" {OUT}/></g></g>')

    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" stroke-linejoin="round"><g transform="translate({sway:.1f},{bob:.1f})">'
    o += f'<g transform="translate(-10,-290)">{leg(la, lk)}</g><g transform="translate(10,-290)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(0,-290) rotate({lean:.1f})">'
    if sack:
        rat = sn(t * 9) * (3 if mode == "walk" else 1)
        o += f'<g transform="translate(-48,-200) rotate({rat:.1f})"><path d="M-10,-20 Q-90,0 -80,110 Q-60,190 10,170 Q40,100 24,-10Z" fill="#7a6a4a" {OUT}/><path d="M-6,-20 Q8,-44 22,-14" fill="none" stroke="#3a2c1c" stroke-width="8"/>'
        o += _bone(-30, -34, -20, 70) + _bone(-6, -42, 14, 60) + _bone(-52, -24, -50, 52) + '<path d="M-60,40 q20,20 50,10 M-64,90 q24,16 54,4" fill="none" stroke="#4a3a24" stroke-width="5"/></g>'
    o += f'<g transform="translate(-24,-250)">{arm(al, el, None)}</g>'
    o += (f'<path d="M-30,10 Q-40,-120 -22,-260 L26,-260 Q40,-120 30,10Z" fill="{shirt}" {OUT}/>'
          '<path d="M-26,-210 l30,60 M10,-180 l-14,80 M-20,-80 l24,50" stroke="#3a3a30" stroke-width="6" fill="none"/>')
    o += f'<g transform="translate(0,-262)">{_limb(0, 0, 3, -50, 15, skin)}'
    o += (f'<g transform="translate(6,-98) rotate({hr:.1f})">'
          f'<path d="M-36,-4 Q-42,-70 2,-76 Q44,-70 38,-4 Q34,36 0,52 Q-32,36 -36,-4Z" fill="{skin}" {OUT}/>'
          '<path d="M-38,-30 Q0,-52 40,-30 L40,-52 Q0,-70 -38,-52Z" fill="#26262e" stroke="none" opacity=".5"/>')
    for ex in (-14, 17):
        o += (f'<ellipse cx="{ex}" cy="-26" rx="12" ry="{15 * blink:.1f}" fill="#0b0d08"/>'
              f'<ellipse cx="{ex + lx * 3:.1f}" cy="{-26 + ly * 3:.1f}" rx="6" ry="{8 * blink:.1f}" fill="#e8ff9a" stroke="none"/>')
    if whistle:
        o += '<ellipse cx="4" cy="22" rx="7" ry="9" fill="#2a1210" stroke-width="4"/>'
    else:
        o += '<path d="M-12,24 Q4,30 20,22" fill="none" stroke="#3a2a28" stroke-width="5"/>'
    o += '<path d="M-10,-6 l8,18 l10,-4" fill="none" stroke="#7a8480" stroke-width="5"/>'
    # wide hat
    o += (f'<path d="M-100,-62 Q-110,-78 -60,-84 Q0,-90 62,-84 Q112,-78 104,-62 Q0,-48 -100,-62Z" fill="#2a2420" {OUT}/>'
          f'<path d="M-40,-84 Q-44,-130 0,-134 Q44,-130 40,-84Z" fill="#332b25" {OUT}/><path d="M-40,-92 H40" stroke="#8a7a52" stroke-width="7"/></g>')
    o += '</g>'
    o += f'<g transform="translate(24,-250)">{arm(ar, er, hold)}</g>'
    o += '</g></g></g>'
    if whistle:
        o += notes(x + f * (s * 16 + 30), y - 640 * s, t, 4, "#d8f0a0", 140 * s * f, 260 * s, s * .8, 1.0, 3)
    return o


def spectre(x, y, s=1.0, t=0.0, mode="stand", flip=False, alpha=.55, glory=True, **kw):
    """Brocken spectre: a giant faceless shadow of a person on a cloud bank, with a rainbow 'glory' ring round the head. Takes the same
    modes as human() (stand, wave, scared, point...), so it can copy what the hiker does. Feet at (x, y); s should be large (2-4)."""
    d = "#0e1220"
    o = f'<g opacity="{alpha:.2f}">' + human(x, y, s, t, mode, coat=d, pants=d, skin=d, hair=d, hat=True, flip=flip, expr="calm", **kw) + '</g>'
    if glory:
        hx, hy = x, y - 395 * s
        for i, (r, c) in enumerate(((1.0, "#c46a6a"), (.86, "#d8c26a"), (.72, "#6ac49a"), (.58, "#6a8ac4"))):
            o += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{(78 * s * r) + _m.sin(t * 1.6) * 3:.1f}" fill="none" stroke="{c}" stroke-width="{max(6, 9 * s * .5):.1f}" opacity="{.45 * alpha / .55:.2f}"/>'
        o += glow(hx, hy, 140 * s, "#ffffff", .22)
    return o


# ---------------------------------------------------------------- Yeti rig (big shaggy snow ape)
def yeti(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), col="#d3d9e4", alpha=1.0):
    """Rigged yeti, feet at (x, y), ~620 units tall. mode: walk | stand | whistle | roar | reach. Faces right (flip=True: left)."""
    sn = _m.sin
    f = -1 if flip else 1
    ph = t * 3.6
    bob = sn(t * 1.7) * 5; lean = sn(t * 1.1) * 2
    la = ra = lk = rk = 0.0
    sh_a, el_a, sh_b, el_b = 16 + sn(t * 1.4) * 4, -18, -16 - sn(t * 1.4) * 4, -18
    hr = sn(t * .8) * 5
    mouth = 0.0
    if mode == "walk":
        la, ra = sn(ph) * 25, -sn(ph) * 25
        lk, rk = max(0, sn(ph + 1.3)) * 40, max(0, sn(ph + 1.3 + _m.pi)) * 40
        bob = -abs(sn(ph)) * 18; lean = 10
        sh_a, sh_b = -sn(ph) * 32 + 8, sn(ph) * 32 - 8
    elif mode == "whistle":
        hr = -10 + sn(t * 1.2) * 4; mouth = .35 + .1 * sn(t * 6)
    elif mode == "roar":
        hr = -8 + sn(t * 25) * 3; mouth = .9 + .1 * sn(t * 14); lean = -4
        sh_a, el_a = 128 + sn(t * 8) * 10, 30; sh_b, el_b = -128 - sn(t * 8) * 10, -30
    elif mode == "reach":
        lean = 8; sh_b, el_b = -92 + sn(t * 2) * 6, -10; sh_a, el_a = -62 + sn(t * 2.4) * 6, -22
    blink = 0.12 if (t % 3.9) < 0.14 else 1.0
    lx, ly = look
    dk = "#a9b1c2"

    def tuft(px, py, n=3, d=1):
        return "".join(f'<path d="M{px + k * 16 * d},{py} l{6 * d},30 l{8 * d},-24" fill="{col}" stroke="#0d0f15" stroke-width="4"/>' for k in range(n))

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 160, 76, col)}{tuft(-30, 120)}'
                f'<g transform="translate(0,160) rotate({e:.1f})">{_limb(0, 0, 0, 140, 66, col)}{tuft(-26, 80)}'
                f'<ellipse cx="0" cy="168" rx="44" ry="40" fill="#4a4652" {OUT}/>'
                '<path d="M-20,196 l-3,24 M2,204 l0,26 M24,196 l4,24" stroke="#0d0f15" stroke-width="9" fill="none"/></g></g>')

    def leg(a, k):
        return (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 110, 86, col)}'
                f'<g transform="translate(0,110) rotate({k:.1f})">{_limb(0, 0, 0, 92, 76, col)}'
                f'<path d="M-44,92 Q-48,134 0,134 L60,134 Q92,132 82,108 Q50,86 4,90Z" fill="#4a4652" {OUT}/>{tuft(-30, 70)}</g></g>')

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" opacity="{alpha}" stroke-linejoin="round"><g transform="translate(0,{bob:.1f})">'
    o += f'<g transform="translate(-60,-232)">{leg(la, lk)}</g><g transform="translate(60,-232)">{leg(ra, rk)}</g>'
    o += f'<g transform="translate(0,-232) rotate({lean:.1f})">'
    o += f'<g transform="translate(-106,-208)">{arm(sh_a, el_a)}</g>'
    o += f'<path d="M-92,30 Q-150,-90 -138,-200 Q-110,-290 0,-286 Q110,-290 138,-200 Q150,-90 92,30 Q0,70 -92,30Z" fill="{col}" {OUT}/>'
    o += f'<path d="M-58,-150 Q0,-190 58,-150 Q76,-60 40,-6 Q0,14 -40,-6 Q-76,-60 -58,-150Z" fill="{dk}" stroke="none"/>'
    o += tuft(-78, 24, 5) + tuft(8, 30, 4) + tuft(-112, -110, 2) + tuft(84, -110, 2)
    o += f'<g transform="translate(0,-268) rotate({hr:.1f})">'
    o += f'<path d="M-96,-20 Q-104,-150 -24,-170 L-12,-196 L6,-172 L30,-192 L36,-164 Q104,-140 96,-18 Q70,44 0,48 Q-70,44 -96,-20Z" fill="{col}" {OUT}/>'
    o += f'<path d="M-62,-84 Q-40,-122 0,-102 Q40,-122 62,-84 Q70,-10 36,20 Q0,36 -36,20 Q-70,-10 -62,-84Z" fill="#565263" {OUT}/>'
    o += '<path d="M-52,-86 L-10,-72 M52,-86 L10,-72" stroke="#0d0f15" stroke-width="12" fill="none"/>'
    for ex in (-28, 28):
        o += (f'<ellipse cx="{ex}" cy="-56" rx="15" ry="{14 * blink:.1f}" fill="#f4e9b0" stroke="#0d0f15" stroke-width="4"/>'
              f'<circle cx="{ex + lx * 6:.1f}" cy="{-56 + ly * 5:.1f}" r="{6 * (1 if blink > .5 else .1):.1f}" fill="#0d0f15" stroke="none"/>')
    o += '<path d="M-14,-30 Q0,-42 14,-30 Q0,-18 -14,-30Z" fill="#25222c"/>'
    if mode == "whistle":
        o += f'<ellipse cx="0" cy="0" rx="{9 + mouth * 10:.1f}" ry="{9 + mouth * 14:.1f}" fill="#1c0c10" {OUT}/>'
    elif mouth > 0:
        o += (f'<ellipse cx="0" cy="{-2 + mouth * 8:.1f}" rx="36" ry="{8 + mouth * 28:.1f}" fill="#2a0e14" {OUT}/>'
              f'<path d="M-26,{-8 + mouth * 2:.1f} l8,18 l8,-16 M26,{-8 + mouth * 2:.1f} l-8,18 l-8,-16" fill="#f2efe4" stroke-width="3"/>')
    else:
        o += '<path d="M-24,0 Q0,10 24,0" fill="none" stroke="#0d0f15" stroke-width="6"/>'
    o += '</g>'
    o += f'<g transform="translate(106,-208)">{arm(sh_b, el_b)}</g>'
    return o + '</g></g></g>'


# ---------------------------------------------------------------- Soucouyant rig (fire spirit: woman of flame or ball of fire)
def fireball(x, y, s=1.0, t=0.0, vx=1.0, vy=0.0, face=True, look=(0.0, 0.0)):
    """Flying ball of fire with a flickering tail pointing away from the direction (vx, vy)."""
    sn = _m.sin
    ang = _m.degrees(_m.atan2(vy, vx))
    o = glow(x, y, 300 * s, "#ff8a2a", .55) + f'<g transform="translate({x},{y}) scale({s})" stroke-linejoin="round">'
    o += f'<g transform="rotate({ang:.1f})">'
    for k, (col, ln, w) in enumerate((("#b8321e", 330, 96), ("#ee7a22", 250, 80), ("#f8c43c", 160, 60))):
        a = sn(t * 13 + k) * 24; b = sn(t * 17 + k * 2) * 20
        o += (f'<path d="M0,{-w} Q{-ln * .4:.0f},{-w * .9 + a:.0f} {-ln:.0f},{b:.0f} Q{-ln * .55:.0f},{8 + a:.0f} {-ln * .8:.0f},{w * .7 + b:.0f} '
              f'Q{-ln * .3:.0f},{w * .7:.0f} 0,{w} A{w},{w} 0 0 0 0,{-w}Z" fill="{col}" stroke="#0d0f15" stroke-width="{6 if k == 0 else 0}"/>')
    o += '</g>'
    o += f'<circle r="{44 + sn(t * 15) * 4:.1f}" fill="#ffe9a0"/>'
    if face:
        lx, ly = look
        for ex in (-20, 20):
            o += f'<path d="M{ex - 14},-16 Q{ex},-2 {ex + 14},-12 Q{ex},10 {ex - 14},-16Z" fill="#2a0e0a"/><circle cx="{ex + lx * 4:.1f}" cy="{-6 + ly * 4:.1f}" r="3" fill="#fff" stroke="none"/>'
        o += f'<path d="M-24,18 Q0,{38 + sn(t * 8) * 6:.0f} 24,18 Q0,26 -24,18Z" fill="#2a0e0a"/>'
    return o + '</g>'


def soucouyant(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0):
    """Rigged woman of flame, feet at (x, y), ~480 units tall. mode: stand | rise | count (kneels, picks up grains) | shock."""
    sn = _m.sin
    f = -1 if flip else 1
    skin, robe, dk = "#ee8a34", "#b8321e", "#7a1c18"
    bob = sn(t * 2.0) * 6; lean = sn(t * 1.2) * 3
    al, el, ar, er = 26 + sn(t * 1.8) * 8, 14, -26 - sn(t * 1.8) * 8, -14
    hr = sn(t * 1.0) * 6 + look[0] * 6
    drop = 0
    if mode == "rise":
        al, el, ar, er = 134 + sn(t * 3) * 8, 26, -134 - sn(t * 3) * 8, -26; bob = -20 + sn(t * 3) * 12
    elif mode == "count":
        drop = 90; lean = 26 + sn(t * 2.4) * 3; hr = 16 + sn(t * 4.8) * 3
        al, el = -6, -20
        ar, er = -62 + sn(t * 4.8) * 16, -16 - sn(t * 4.8 + 1) * 24
    elif mode == "shock":
        tr = sn(t * 34) * 3; lean = -8 + tr; al, el, ar, er = 148, 30 + tr * 2, -148, -30 - tr * 2
    blink = 0.12 if (t % 3.4) < 0.12 else 1.0
    lx, ly = look
    fl = sn(t * 9) * 14; fl2 = sn(t * 11 + 2) * 14

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})">{_limb(0, 0, 0, 92, 24, skin)}'
                f'<g transform="translate(0,92) rotate({e:.1f})">{_limb(0, 0, 0, 90, 18, skin)}'
                f'<path d="M0,90 l-16,34 M0,90 l-2,42 M0,90 l12,38 M0,90 l24,24" stroke="#0d0f15" stroke-width="11" fill="none" stroke-linecap="round"/>'
                f'<path d="M0,90 l-16,34 M0,90 l-2,42 M0,90 l12,38 M0,90 l24,24" stroke="{skin}" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>')

    o = glow(x, y - 260 * s, 380 * s, "#ff8a2a", .35)
    o += f'<g transform="translate({x},{y}) scale({f * s},{s})" opacity="{alpha}" stroke-linejoin="round"><g transform="translate(0,{bob:.1f})">'
    o += f'<g transform="translate(0,{drop})">'
    if mode == "count":
        o += f'<path d="M-90,-90 Q-130,-20 -96,-90 L-120,-80 Q-40,-190 40,-160 L110,-90 Q80,-70 -90,-90Z" fill="{dk}" {OUT}/>'
    else:
        o += (f'<path d="M-52,-200 L52,-200 Q{80 + fl:.0f},-90 {104 + fl:.0f},0 L62,-34 L{36 + fl2:.0f},6 L6,-36 L{-26 - fl:.0f},8 L-58,-36 L{-106 + fl2:.0f},0 '
              f'Q{-80 + fl2:.0f},-90 -52,-200Z" fill="{robe}" {OUT}/>'
              f'<path d="M-24,-150 Q{-30 + fl:.0f},-80 -10,-44 Q0,-100 {26 + fl2:.0f},-56 Q30,-120 18,-160Z" fill="#ee7a22" stroke="none"/>')
    o += f'<g transform="translate(0,-200) rotate({lean:.1f})">'
    o += f'<g transform="translate(-42,-128)">{arm(al, el)}</g>'
    o += f'<path d="M-52,6 Q-60,-80 -44,-138 Q0,-164 44,-138 Q60,-80 52,6Z" fill="{robe}" {OUT}/>'
    o += f'<g transform="translate(0,-166) rotate({hr:.1f})">'
    o += (f'<path d="M-46,20 Q{-100 + fl:.0f},-50 {-64 + fl2:.0f},-110 L-44,-84 Q{-50 + fl:.0f},-150 {-10 + fl:.0f},-176 L-4,-116 Q{16 + fl2:.0f},-170 {52 + fl2:.0f},-162 L40,-98 '
          f'Q{70 + fl:.0f},-116 {92 + fl:.0f},-92 Q64,-70 60,-24 Q{96 + fl2:.0f},6 {66 + fl2:.0f},40 Q40,10 30,20Z" fill="#f8b032" {OUT}/>')
    o += f'<ellipse cx="0" cy="-36" rx="44" ry="50" fill="{skin}" {OUT}/>'
    o += '<path d="M-46,-54 Q-10,-70 4,-90 Q14,-68 46,-56 Q40,-96 0,-96 Q-40,-96 -46,-54Z" fill="#f8b032" stroke-width="4"/>'
    wide = 1.35 if mode == "shock" else 1.0
    for ex in (-17, 17):
        o += (f'<ellipse cx="{ex}" cy="-40" rx="{11 * wide:.1f}" ry="{10 * wide * blink:.1f}" fill="#fff2a8" stroke="#0d0f15" stroke-width="4"/>'
              f'<circle cx="{ex + lx * 4:.1f}" cy="{-40 + ly * 4:.1f}" r="{4 * (1 if blink > .5 else .1):.1f}" fill="#5a0c08" stroke="none"/>')
    o += '<path d="M-30,-60 l24,10 M30,-60 l-24,10" fill="none" stroke="#0d0f15" stroke-width="5"/>'
    if mode == "shock":
        o += '<ellipse cx="0" cy="-8" rx="12" ry="16" fill="#3a0c08" stroke="#0d0f15" stroke-width="4"/>'
    elif mode == "count":
        o += f'<ellipse cx="0" cy="-10" rx="9" ry="{4 + 5 * abs(sn(t * 4.8)):.1f}" fill="#3a0c08" stroke="#0d0f15" stroke-width="4"/>'
    else:
        o += '<path d="M-20,-14 Q0,6 20,-14 Q0,-6 -20,-14Z" fill="#3a0c08" stroke="#0d0f15" stroke-width="4"/>'
    o += '</g>'
    o += f'<g transform="translate(42,-128)">{arm(ar, er)}</g>'
    return o + '</g></g></g></g>'


def fairy(x, y, s=1.0, t=0.0, mode="hover", flip=False, look=(0.0, 0.0), dress="#bfe8d8", wing="#e8f4ff", glowc="#c8ffe0", alpha=1.0, ph=0.0, paper=False):
    """Tiny winged fairy, centre (x, y), ~230 units tall. mode: hover (bobs, wings beat) | dance (sways and spins) | flat (stiff cardboard cutout on a hatpin, paper=True look)."""
    sn = _m.sin
    f = -1 if flip else 1
    fl = sn(t * 34 + ph) * 28
    bob = sn(t * 2.4 + ph) * 12; sway = sn(t * 1.6 + ph) * 8
    arm1, arm2 = -50 + sn(t * 3 + ph) * 20, 50 - sn(t * 3 + ph) * 20
    leg = sn(t * 2.4 + ph) * 12
    if mode == "dance":
        sway = sn(t * 3.2 + ph) * 18; arm1, arm2 = -110 + sn(t * 6 + ph) * 20, 110 - sn(t * 6 + ph) * 20; bob = sn(t * 3.2 + ph) * 22
    if mode == "flat":
        fl = 0; bob = 0; sway = sn(t * 1.2 + ph) * 3
        dress, wing = "#d8c9a4", "#e8dcc0"
    o = ""
    if mode != "flat":
        o += glow(x, y, 190 * s, glowc, .42)
    o += f'<g transform="translate({x},{y + bob * s}) scale({f * s},{s}) rotate({sway:.1f})" opacity="{alpha}" stroke-linejoin="round" {OUT}>'
    for sg in (-1, 1):
        o += (f'<g transform="translate({sg * 10},-30) rotate({sg * (28 + fl):.1f})"><path d="M0,0 Q{sg * 70},-120 {sg * 40},-170 Q{sg * -10},-110 0,0Z" fill="{wing}" opacity=".9"/>'
              f'<path d="M0,0 Q{sg * 56},-40 {sg * 70},-66 Q{sg * 40},-20 0,0Z" fill="{wing}" opacity=".9" stroke-width="4"/></g>')
    o += f'<path d="M-14,40 Q-30,{90 + leg:.0f} -22,{110 + leg:.0f} M14,40 Q30,{90 - leg:.0f} 22,{110 - leg:.0f}" stroke-width="12" fill="none" stroke="#e8c9a8"/>'
    o += f'<path d="M-30,-40 L30,-40 L52,60 Q0,76 -52,60Z" fill="{dress}"/>'
    for a in (arm1, arm2):
        o += f'<g transform="translate({-26 if a < 0 else 26},-34) rotate({a:.1f})"><path d="M0,0 L0,64" stroke="#e8c9a8" stroke-width="12" stroke-linecap="round"/></g>'
    o += f'<circle cx="0" cy="-72" r="30" fill="#f0d4b8"/><path d="M-32,-72 Q-40,-120 0,-112 Q40,-120 32,-72 Q22,-98 0,-96 Q-22,-98 -32,-72Z" fill="#c8a040"/>'
    lx, ly = look
    for ex in (-11, 11):
        o += f'<circle cx="{ex + lx * 3:.1f}" cy="{-70 + ly * 3:.1f}" r="4" fill="#1a1a22" stroke="none"/>'
    o += '<path d="M-8,-56 Q0,-48 8,-56" fill="none" stroke-width="4"/>'
    if mode == "flat":
        o += '<path d="M0,40 V150" stroke="#cfd4da" stroke-width="5"/><circle cx="0" cy="-150" r="0" fill="none"/>'
    return o + '</g>'


# ---------------------------------------------------------------- rigs and props for the 2026-12-23 stories
def _flame(x, y, s, t, ph=0.0, hot="#ffd34a", mid="#ff8a1e", cold="#e0401a"):
    """Animated flame tuft, base at (x, y), ~150*s tall."""
    sn = _m.sin
    w = sn(t * 9 + ph) * 14 * s
    h = (150 + sn(t * 13 + ph) * 22) * s
    return (glow(x, y - h * .5, 150 * s, "#ff8a1e", .35) +
            f'<g stroke="none"><path d="M{x - 40 * s},{y} Q{x - 62 * s},{y - h * .5} {x + w},{y - h} Q{x + 54 * s},{y - h * .45} {x + 40 * s},{y}Z" fill="{cold}"/>'
            f'<path d="M{x - 28 * s},{y} Q{x - 40 * s},{y - h * .45} {x + w * .8:.1f},{y - h * .78:.1f} Q{x + 38 * s},{y - h * .4} {x + 28 * s},{y}Z" fill="{mid}"/>'
            f'<path d="M{x - 15 * s},{y} Q{x - 20 * s},{y - h * .3} {x + w * .5:.1f},{y - h * .5:.1f} Q{x + 20 * s},{y - h * .25} {x + 15 * s},{y}Z" fill="{hot}"/></g>')


def kasha(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), fur="#3a3040", fur2="#6a5868", eyec="#ffc83a"):
    """Rigged, animated Kasha, the two-tailed fire cat of Japanese folklore, side body with front-facing head, faces RIGHT,
    paws at (x, y), ~430 units tall. Both tails end in flames.
    mode: walk | sit (upright, tails curling) | hiss (arched back, fur spiked, mouth open, flames flaring) | face (head only, centred at x, y)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    hiss = mode == "hiss"
    blink = .1 if (t % 3.3) < .12 else 1.0
    mo = (.55 + .45 * sn(t * 7)) if hiss else 0.0

    def head():
        h = f'<g transform="rotate({sn(t * 1.3) * 4 + lx * 5:.1f})">'
        tw = 8 if (t % 2.4) < .2 else 0
        h += (f'<path d="M-96,-30 L{-108 - tw},-146 L-30,-86Z M96,-30 L{108 + tw},-146 L30,-86Z" fill="{fur}"/>'
              f'<path d="M-82,-58 L{-92 - tw},-118 L-48,-84Z M82,-58 L{92 + tw},-118 L48,-84Z" fill="#a85a5a" stroke-width="3"/>'
              f'<path d="M-104,0 Q-112,-100 0,-102 Q112,-100 104,0 L128,24 L96,28 L104,54 L72,50 Q38,80 0,80 Q-38,80 -72,50 L-104,54 L-96,28 L-128,24Z" fill="{fur}"/>')
        h += f'<path d="M-20,-100 L-10,-60 M0,-102 V-56 M20,-100 L10,-60" stroke="{fur2}" stroke-width="7" fill="none"/>'
        ey = 22 if hiss else 34
        for ex in (-42, 42):
            h += (f'<circle cx="{ex}" cy="-20" r="48" fill="{eyec}" opacity=".25" stroke="none"/>'
                  f'<ellipse cx="{ex}" cy="-20" rx="30" ry="{ey * blink:.1f}" fill="{eyec}"/>'
                  f'<ellipse cx="{ex + lx * 10:.1f}" cy="{-20 + ly * 8:.1f}" rx="{6 + 4 * mo:.0f}" ry="{ey * .9 * blink:.1f}" fill="#0d0a06" stroke="none"/>')
        h += f'<ellipse cx="0" cy="30" rx="46" ry="26" fill="{fur2}" stroke="none"/><path d="M-14,14 L14,14 L0,30Z" fill="#d07a8a" stroke-width="4"/>'
        if mo > .05:
            h += (f'<path d="M-36,36 Q0,28 36,36 Q26,{48 + 56 * mo:.0f} 0,{50 + 60 * mo:.0f} Q-26,{48 + 56 * mo:.0f} -36,36Z" fill="#3a0c14"/>'
                  '<path d="M-26,38 l6,22 l8,-20 M26,38 l-6,22 l-8,-20" fill="#f4f0e0" stroke-width="3"/>')
        else:
            h += '<path d="M0,30 v10 M0,40 q-12,14 -28,5 M0,40 q12,14 28,5" fill="none" stroke-width="5"/>'
        for d in (-1, 1):
            for k, dy_ in enumerate((-10, 6, 22)):
                h += f'<path d="M{d * 44},{30 + dy_ * .4:.0f} Q{d * 110},{22 + dy_:.0f} {d * 168},{26 + dy_ * 2 + sn(t * 3 + k) * 5:.0f}" fill="none" stroke="#e8e4f0" stroke-width="3"/>'
        return h + '</g>'

    def tails(bx, by):
        o = ""
        for k, (ph, dx) in enumerate(((0.0, 0), (1.8, 40))):
            sw = sn(t * (4.5 if hiss else 2.2) + ph) * (34 if hiss else 22)
            ex_, ey_ = bx - 130 - dx + sw, by - 300 - k * 40
            o += (f'<path d="M{bx},{by} Q{bx - 190 - dx},{by - 40} {ex_:.0f},{ey_:.0f}" fill="none" stroke="#0d0f15" stroke-width="40" stroke-linecap="round"/>'
                  f'<path d="M{bx},{by} Q{bx - 190 - dx},{by - 40} {ex_:.0f},{ey_:.0f}" fill="none" stroke="{fur}" stroke-width="28" stroke-linecap="round"/>')
            o += _flame(ex_, ey_ + 10, 1.0 + (.35 if hiss else 0), t, ph)
        return o

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return o + f'<g transform="translate(0,{sn(t * 1.6) * 6:.1f})">{head()}</g></g>'
    if mode == "sit":
        o += tails(-70, -60)
        o += (f'<path d="M-130,0 Q-150,-170 -30,-230 L80,-230 Q140,-130 100,0Z" fill="{fur}"/>'
              f'<path d="M-4,-200 Q34,-150 70,-200 L58,-110 L44,-134 L30,-96 L16,-134 L4,-110Z" fill="{fur2}" stroke="none"/>')
        for px in (10, 78):
            o += f'<path d="M{px - 22},-130 L{px - 18},-14 Q{px - 30},6 {px},6 Q{px + 30},6 {px + 18},-14 L{px + 22},-130" fill="{fur}"/><path d="M{px - 9},6 v-14 M{px + 9},6 v-14" fill="none" stroke-width="3"/>'
        o += f'<g transform="translate(34,-{268 + sn(t * 1.7) * 3:.0f})">{head()}</g>'
        return o + '</g>'
    ph = t * (6.5 if hiss else 3.8)

    def leg(px, off, c):
        a = sn(ph + off) * (7 if hiss else 17)
        k = max(0, sn(ph + off + 1.6)) * (6 if hiss else 24)
        return (f'<g transform="translate({px},-170) rotate({a:.1f})"><path d="M-30,-14 L-22,86 L22,86 L30,-14Z" fill="{c}"/>'
                f'<g transform="translate(0,82) rotate({k:.1f})"><path d="M-21,-4 L-18,66 Q-28,90 4,90 Q40,90 30,66 L21,-4Z" fill="{c}"/>'
                '<path d="M-3,90 v-14 M14,88 v-14" fill="none" stroke-width="3"/></g></g>')

    bob = -abs(sn(ph)) * (3 if hiss else 7)
    arch = -34 if hiss else 0
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += tails(-170, -250 + arch)
    o += leg(-120, _m.pi, "#241c2a") + leg(86, _m.pi * 1.5, "#241c2a")
    o += (f'<path d="M-180,-200 Q-190,{-300 + arch} -80,{-310 + arch * 1.4:.0f} Q30,{-330 + arch * 1.6:.0f} 120,{-300 + arch} Q190,-270 160,-190 Q100,-130 -20,-146 Q-150,-130 -180,-200Z" fill="{fur}"/>')
    if hiss:
        o += f'<path d="M-150,{-286 + arch} l16,-44 l18,40 l22,-48 l16,44 l24,-46 l14,44 l24,-40 l12,36" fill="{fur}"/>'
    o += leg(-90, 0, fur) + leg(116, _m.pi * .5, fur)
    o += f'<g transform="translate(176,{-296 + arch * .6 + sn(ph) * 4:.0f}) scale(.92)">{head()}</g>'
    return o + '</g></g>'


def scratcher(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(0.0, 0.0), alpha=0.85, shroud="#cfd6e4", glowc="#bfe8ff"):
    """Rigged, animated spirit in a long shroud and a frilled nightcap (the Cock Lane ghost), ~520 units tall, hem at (x, y), floats.
    mode: float (drifting, arms swaying) | scratch (one arm scratches back and forth at a wall to the right) | loom (leans forward, both arms out) | face (head only, centred at x, y)."""
    sn = _m.sin
    f = -1 if flip else 1
    hov = -26 - sn(t * 1.4) * 14
    lean = sn(t * 1.0) * 3
    blink = .15 if (t % 3.5) < .14 else 1.0
    lx, ly = look
    if mode == "scratch":
        a1, e1 = -78 + sn(t * 15) * 9, 22 + sn(t * 15 + 1) * 16
        a2, e2 = 14 + sn(t * 1.5) * 6, -12
        lean = 5
    elif mode == "loom":
        a1, e1, a2, e2 = -86 + sn(t * 2.4) * 8, 6, 86 - sn(t * 2.1) * 8, -6
        lean = -6 + sn(t * 2.5) * 3
    else:
        a1, e1 = -16 - sn(t * 1.3) * 7, 14 + sn(t * 1.7) * 8
        a2, e2 = 16 + sn(t * 1.2 + 1) * 7, -14 - sn(t * 1.6) * 8

    def arm(a, e):
        return (f'<g transform="rotate({a:.1f})"><path d="M-14,-6 Q-24,50 -10,110 L12,110 Q24,50 14,-6Z" fill="{shroud}"/>'
                f'<g transform="translate(0,106) rotate({e:.1f})"><path d="M-11,-4 Q-18,40 -8,88 L9,88 Q18,40 11,-4Z" fill="{shroud}"/>'
                '<path d="M-8,84 l-10,40 M-2,88 l-2,46 M5,88 l4,46 M10,84 l12,38" stroke="#0d0f15" stroke-width="5" stroke-linecap="round" fill="none"/></g></g>')

    def head():
        eyes = "".join(f'<ellipse cx="{ex}" cy="-2" rx="9" ry="{12 * blink:.1f}" fill="{glowc}" stroke-width="3"/>'
                       f'<circle cx="{ex + lx * 3:.1f}" cy="{-2 + ly * 3:.1f}" r="3" fill="#06070b" stroke="none"/>' for ex in (-17, 17))
        return (f'<g transform="rotate({sn(t * .7) * 4 + lx * 4:.1f})">'
                f'<path d="M-52,-20 Q-60,-96 0,-100 Q60,-96 52,-20 Q50,50 0,64 Q-50,50 -52,-20Z" fill="#e8e4ee"/>'
                f'<path d="M-62,-30 Q-70,-128 0,-130 Q70,-128 62,-30 Q40,-70 0,-72 Q-40,-70 -62,-30Z" fill="{shroud}"/>'
                f'<path d="M-60,-30 q-14,10 -6,26 q10,-8 12,-20 M60,-30 q14,10 6,26 q-10,-8 -12,-20" fill="{shroud}" stroke-width="4"/>'
                + eyes + f'<ellipse cx="0" cy="34" rx="12" ry="{9 + 5 * sn(t * 2):.1f}" fill="#1a1620" stroke-width="3"/></g>')

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return o + f'<g opacity="{alpha}">{glow(0, 0, 200, glowc, .3)}{head()}</g></g>'
    o += f'<g opacity="{alpha}" transform="translate(0,{hov:.1f})">' + glow(0, -300, 360, glowc, .22)
    w1, w2, w3 = sn(t * 2.2) * 22, sn(t * 2.2 + 1.7) * 26, sn(t * 2.2 + 3.2) * 22
    o += (f'<path d="M-62,-330 Q-140,-150 {-150 + w1:.0f},0 L{-100 + w1:.0f},-28 L{-50 + w2:.0f},26 L{w2:.0f},-24 L{50 + w3:.0f},28 L{100 + w3:.0f},-22 L{150 + w3:.0f},0 Q140,-150 62,-330Z" fill="{shroud}"/>'
          f'<path d="M-24,-290 Q-36,-150 {-44 + w1:.0f},-20 M24,-290 Q36,-150 {44 + w3:.0f},-20" fill="none" stroke="#0d0f15" stroke-width="4" opacity=".35"/>')
    o += f'<g transform="translate(0,-330) rotate({lean:.1f})">'
    o += f'<g transform="translate(-52,-120)">{arm(a2, e2)}</g>'
    o += f'<path d="M-56,0 Q-66,-70 -48,-140 Q0,-160 48,-140 Q66,-70 56,0Z" fill="{shroud}"/>'
    o += f'<g transform="translate(0,-196)">{head()}</g>'
    o += f'<g transform="translate(52,-120)">{arm(a1, e1)}</g>'
    return o + '</g></g></g>'


def pillory(x, y, s=1.0, col="#6a4a2c"):
    """Wooden pillory frame (a post with a hinged board with a head hole and two hand holes), base centre at (x, y), ~560 tall, ~420 wide.
    Draw an actor's head in the middle hole yourself: head centre is at (x, y - 400*s)."""
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
            f'<rect x="-210" y="-60" width="420" height="60" fill="#4a3a2a"/>'
            f'<rect x="-180" y="-560" width="40" height="500" fill="{col}"/><rect x="140" y="-560" width="40" height="500" fill="{col}"/>'
            f'<rect x="-200" y="-470" width="400" height="48" fill="{col}"/><rect x="-200" y="-420" width="400" height="48" fill="#7a5a38"/>'
            f'<circle cx="0" cy="-420" r="40" fill="#0d0f15"/><circle cx="-110" cy="-420" r="22" fill="#0d0f15"/><circle cx="110" cy="-420" r="22" fill="#0d0f15"/>'
            f'<rect x="-188" y="-570" width="376" height="24" fill="#3a2a1c"/></g>')


def hidden_board(x, y, s=1.0, ts=0.0):
    """Small flat wooden board with a handle (the hidden scratching board), centre at (x, y), tilts when ts grows."""
    sn = _m.sin
    return (f'<g transform="translate({x},{y}) scale({s}) rotate({sn(ts * 3) * 3:.1f})" {OUT}><rect x="-130" y="-70" width="260" height="140" rx="10" fill="#9a7a4a"/>'
            f'<path d="M-100,-30 h200 M-100,0 h200 M-100,30 h200" stroke="#6a4a2a" stroke-width="5" fill="none"/>'
            f'<path d="M-150,0 h-40" stroke-width="14" stroke-linecap="round"/><circle cx="-110" cy="-20" r="6" fill="#3a2a1a" stroke="none"/></g>')


# ---------------------------------------------------------------- 2026-12-24 rigs: Piasa bird, El Sombreron
def piasa(x, y, s=1.0, t=0.0, mode="fly", flip=False, look=(0.0, 0.0), col="#2f6b5a", col2="#a83a2c", eyec="#ff3a2a"):
    """Rigged, animated Piasa (winged horned river monster of Illinois legend, scaly body, long tail), faces RIGHT.
    mode: fly (body centre at (x, y), wings flap, tail sways) | perch (claws at (x, y), wings half open, breathing, head turns, ~520 tall)
    | roar (perch, mouth wide open, wings spread, flapping slowly) | face (head only, centred at x, y)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    blink = .1 if (t % 3.1) < .12 else 1.0
    roar = mode == "roar"
    mo = (.6 + .4 * sn(t * 6)) if roar else 0.0

    def head(sc=1.0):
        h = f'<g transform="scale({sc}) rotate({sn(t * 1.2) * 4 + lx * 4:.1f})">'
        h += (f'<path d="M-52,-70 Q-120,-120 -92,-210 Q-96,-130 -34,-96Z" fill="#d8cfae"/><path d="M52,-70 Q120,-120 92,-210 Q96,-130 34,-96Z" fill="#d8cfae"/>'
              f'<path d="M-16,-96 L0,-170 L16,-96Z" fill="{col2}"/>'
              f'<path d="M-82,-20 Q-84,-100 0,-102 Q84,-100 82,-20 Q80,52 0,74 Q-80,52 -82,-20Z" fill="{col}"/>')
        h += f'<path d="M-40,-92 q10,18 0,34 M0,-98 v36 M40,-92 q-10,18 0,34" fill="none" stroke="{col2}" stroke-width="6"/>'
        for ex in (-38, 38):
            h += (f'<circle cx="{ex}" cy="-26" r="32" fill="{eyec}" opacity=".3" stroke="none"/><ellipse cx="{ex}" cy="-26" rx="21" ry="{19 * blink:.1f}" fill="{eyec}"/>'
                  f'<rect x="{ex + lx * 6 - 3:.1f}" y="{-26 - 16 * blink + ly * 3:.1f}" width="6" height="{32 * blink:.1f}" rx="3" fill="#120808" stroke="none"/>')
            h += f'<path d="M{ex - 24},-50 L{ex + 24 * (1 if ex < 0 else -1) * .2},-40" fill="none" stroke-width="7"/>'
        h += '<path d="M-10,8 l10,-12 l10,12" fill="#120808" stroke-width="4"/>'
        if mo > .05:
            h += (f'<path d="M-40,30 Q0,22 40,30 Q30,{44 + 50 * mo:.0f} 0,{48 + 54 * mo:.0f} Q-30,{44 + 50 * mo:.0f} -40,30Z" fill="#3a0c10"/>'
                  '<path d="M-30,32 l6,22 l9,-20 M30,32 l-6,22 l-9,-20" fill="#f4f0e0" stroke-width="3"/>')
        else:
            h += '<path d="M-36,34 Q0,48 36,34" fill="none" stroke-width="5"/><path d="M-22,40 l5,12 l7,-10 M22,40 l-5,12 l-7,-10" fill="#f4f0e0" stroke-width="3"/>'
        for d in (-1, 1):
            for k, dy_ in enumerate((-8, 8, 24)):
                h += f'<path d="M{d * 60},{24 + dy_ * .4:.0f} Q{d * 120},{20 + dy_:.0f} {d * 176},{24 + dy_ * 1.8 + sn(t * 3 + k) * 5:.0f}" fill="none" stroke="{col2}" stroke-width="5"/>'
        return h + '</g>'

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    if mode == "face":
        return o + f'<g transform="translate(0,{sn(t * 1.5) * 6:.1f})">{head(1.4)}</g></g>'

    flying = mode == "fly"
    k_far = (.15 + .85 * sn(t * 5.0 - .5)) if flying else (.55 + .5 * sn(t * 1.6) if roar else .32 + .08 * sn(t * 1.3))
    k_near = (.15 + .85 * sn(t * 5.0)) if flying else (.6 + .55 * sn(t * 1.6 + .4) if roar else .38 + .08 * sn(t * 1.3 + .5))
    oy = 0 if flying else -200
    bob = (sn(t * 5.0 + 1.2) * 14) if flying else (sn(t * 1.8) * 3)
    tilt = (sn(t * 5.0 + 1.2) * 4) if flying else 0

    def wing(kk, dark):
        c = "#1f4a3e" if dark else col
        c2 = "#7a2a22" if dark else col2
        w = (f'<g transform="translate(-10,-70) scale(1,{kk:.3f})">'
             f'<path d="M0,0 L-40,-300 L-110,-250 L-150,-300 L-210,-220 L-260,-250 L-250,-150 L-190,-80 L-90,-10Z" fill="{c}"/>'
             f'<path d="M0,0 L-40,-300 M0,0 L-150,-300 M0,0 L-260,-250" fill="none" stroke="{c2}" stroke-width="7"/></g>')
        return w

    o += f'<g transform="translate(0,{oy + bob:.1f}) rotate({tilt:.1f})">'
    # tail
    sw = sn(t * (5.0 if flying else 1.6) - 1.0) * 40
    ex_, ey_ = -400 + sw * .3, 40 + sw
    o += (f'<path d="M-130,30 Q-270,{70 + sw * .6:.0f} {ex_:.0f},{ey_:.0f}" fill="none" stroke="#0d0f15" stroke-width="46" stroke-linecap="round"/>'
          f'<path d="M-130,30 Q-270,{70 + sw * .6:.0f} {ex_:.0f},{ey_:.0f}" fill="none" stroke="{col}" stroke-width="34" stroke-linecap="round"/>'
          f'<path d="M{ex_ - 10:.0f},{ey_:.0f} l-70,-50 l16,50 l-16,50Z" fill="{col2}"/>')
    # far wing
    o += wing(k_far, True)
    # legs
    if flying:
        o += f'<path d="M-30,70 Q-50,110 -20,130 M30,70 Q50,100 20,130" fill="none" stroke="{col}" stroke-width="22" stroke-linecap="round"/><path d="M-40,128 l14,12 M-20,132 l8,14 M14,130 l8,14 M26,126 l12,12" stroke-width="5"/>'
    else:
        for lx_ in (-40, 50):
            o += (f'<path d="M{lx_},60 L{lx_ + 8},170 L{lx_ - 6},200" fill="none" stroke="#0d0f15" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/>'
                  f'<path d="M{lx_},60 L{lx_ + 8},170 L{lx_ - 6},200" fill="none" stroke="{col}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>'
                  f'<path d="M{lx_ - 6},200 l-22,12 M{lx_ - 6},200 l4,18 M{lx_ - 6},200 l24,8" stroke="#d8cfae" stroke-width="8" stroke-linecap="round"/>')
    # body + neck
    br = sn(t * 1.6) * 3
    o += (f'<path d="M-170,10 Q-130,-90 0,-95 Q110,-95 150,-40 Q170,30 120,80 Q0,{115 + br:.0f} -120,80 Q-185,60 -170,10Z" fill="{col}"/>'
          f'<path d="M-90,50 Q0,{95 + br:.0f} 110,56 Q60,{110 + br:.0f} -20,{100 + br:.0f} Q-70,90 -90,50Z" fill="{col2}" stroke="none" opacity=".85"/>'
          f'<path d="M-100,-60 q14,20 0,34 M-50,-78 q14,22 0,36 M10,-82 q14,22 0,36 M70,-68 q14,22 0,34" fill="none" stroke="#1f4a3e" stroke-width="6"/>'
          f'<path d="M90,-50 Q150,-100 150,-170 L226,-160 Q226,-60 160,20Z" fill="{col}"/>')
    # head
    hr = sn(t * 1.1) * 4
    o += f'<g transform="translate(205,{-205 + hr:.1f})">{head(.82)}</g>'
    # near wing
    o += wing(k_near, False)
    return o + '</g></g>'


def sombreron(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), suit="#15151c", trim="#c8ccd8", skin="#d8b48a"):
    """Rigged, animated El Sombreron (tiny man in black, huge hat, silver buttons, guitar), ~330 tall incl. hat, feet at (x, y), faces RIGHT.
    mode: walk (guitar slung, swinging) | play (strums, sways, tilts head) | braid (both hands busy at head height, leaning) | flee (runs, one hand clutching the hat)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    ph = t * (5.2 if mode == "walk" else 10.0 if mode == "flee" else 0)
    bob = lean = 0.0
    la = ra = lk = rk = 0.0
    if mode in ("walk", "flee"):
        amp = 26 if mode == "walk" else 44
        la, ra = sn(ph) * amp, -sn(ph) * amp
        lk, rk = max(0, sn(ph + 1.3)) * 30, max(0, sn(ph + 1.3 + _m.pi)) * 30
        bob = -abs(sn(ph)) * (6 if mode == "walk" else 12)
        lean = 3 if mode == "walk" else 13
    elif mode == "play":
        bob = sn(t * 2.4) * 3
        lean = sn(t * 1.6) * 4
    elif mode == "braid":
        bob = sn(t * 2.0) * 2
        lean = 6 + sn(t * 1.4) * 2
    blink = .1 if (t % 3.4) < .12 else 1.0
    o = f'<g transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>'

    def leg(sg, a, k):
        return (f'<g transform="translate({sg * 12},-100) rotate({a:.1f})"><path d="M-9,0 L-8,56 L9,56 L10,0Z" fill="{suit}"/>'
                f'<g transform="translate(0,54) rotate({k:.1f})"><path d="M-8,0 L-8,40 L9,40 L9,0Z" fill="{suit}"/><path d="M-10,36 H24 Q26,52 8,52 H-10Z" fill="#05050a"/>'
                f'<path d="M-7,50 h-2" stroke-width="4"/></g></g>')

    o += leg(-1, la, lk) + leg(1, ra, rk)
    o += f'<g transform="translate(0,-100) rotate({lean:.1f})">'
    # guitar (behind body, slung) for walk/flee
    def guitar(gx, gy, rot):
        return (f'<g transform="translate({gx},{gy}) rotate({rot:.1f})"><path d="M-14,-70 L-14,-110 L-2,-110 L-2,-70 Q36,-62 34,-22 Q34,6 0,10 Q-40,8 -42,-22 Q-44,-60 -14,-70Z" fill="#8a4a24"/>'
                f'<circle cx="-4" cy="-26" r="11" fill="#1a0e08" stroke-width="4"/><path d="M-8,-110 v-26 h14 v26" fill="#4a2c18"/></g>')
    if mode in ("walk", "flee"):
        o += guitar(-4, -86, -28 + sn(ph) * 6)
    # torso
    o += f'<path d="M-26,0 Q-30,-70 -22,-120 H24 Q30,-70 26,0Z" fill="{suit}"/>'
    o += "".join(f'<circle cx="0" cy="{-14 - 20 * i}" r="4" fill="{trim}" stroke-width="3"/>' for i in range(5))
    o += f'<path d="M-24,-118 L0,-96 L24,-118" fill="none" stroke="{trim}" stroke-width="4"/>'
    # head
    hr = sn(t * 1.2) * 3 + lx * 4
    if mode == "play":
        hr += sn(t * 2.4) * 5 - 4
    o += f'<g transform="translate(0,-134) rotate({hr:.1f})"><rect x="-8" y="10" width="16" height="16" fill="{skin}"/><ellipse cx="0" cy="-8" rx="27" ry="31" fill="{skin}"/>'
    o += (f'<ellipse cx="-10" cy="-10" rx="6" ry="{7 * blink:.1f}" fill="#fff" stroke-width="3"/><ellipse cx="12" cy="-10" rx="6" ry="{7 * blink:.1f}" fill="#fff" stroke-width="3"/>'
          f'<circle cx="{-10 + lx * 2:.1f}" cy="{-10 + ly * 2:.1f}" r="3" fill="#0d0f15" stroke="none"/><circle cx="{12 + lx * 2:.1f}" cy="{-10 + ly * 2:.1f}" r="3" fill="#0d0f15" stroke="none"/>'
          f'<path d="M0,-6 l6,14 l-8,2" fill="none" stroke-width="4"/>')
    o += ('<path d="M-12,12 Q2,26 16,10" fill="#f4f0e0" stroke-width="4"/>' if mode in ("play", "walk", "braid") else '<ellipse cx="3" cy="14" rx="8" ry="9" fill="#3a0c14" stroke-width="4"/>')
    o += f'<path d="M-34,-6 Q-40,-20 -30,-30" stroke="none" fill="none"/>'
    # hat: huge brim, tall crown, silver band
    tip = sn(t * 3) * 2 if mode == "flee" else 0
    o += (f'<g transform="translate(0,-44) rotate({tip:.1f})"><path d="M-30,0 Q-34,-60 -20,-86 Q0,-100 20,-86 Q34,-60 30,0Z" fill="#0b0b10"/>'
          f'<path d="M-31,-8 H31" stroke="{trim}" stroke-width="9"/><ellipse cx="0" cy="0" rx="150" ry="20" fill="#0b0b10"/>'
          f'<path d="M-150,0 Q-150,12 -120,16 M150,0 Q150,12 120,16" fill="none" stroke="{trim}" stroke-width="3"/></g></g>')
    # arms
    def arm(sx, a1, a2, c=suit):
        return (f'<g transform="translate({sx},-112) rotate({a1:.1f})"><path d="M-8,-4 L-7,44 L8,44 L9,-4Z" fill="{c}"/>'
                f'<g transform="translate(0,42) rotate({a2:.1f})"><path d="M-7,0 L-6,40 L8,40 L8,0Z" fill="{c}"/><circle cx="0" cy="44" r="9" fill="{skin}"/></g></g>')
    if mode == "play":
        o += f'<g transform="translate(14,-70) rotate(-14)">' + guitar(0, 0, 90 + sn(t * 1.6) * 3).replace('<g transform="translate(0,0) rotate(', '<g transform="translate(0,0) scale(1.2) rotate(') + '</g>'
        o += arm(-22, -118 + sn(t * 1.4) * 4, -10) + arm(24, -70 + sn(t * 11) * 14, -80 + sn(t * 11 + 1) * 12)
    elif mode == "braid":
        o += arm(-22, -150 + sn(t * 6) * 18, -28 + sn(t * 7) * 24) + arm(24, -135 + sn(t * 6 + 1.5) * 18, -34 + sn(t * 7 + 1) * 24)
    elif mode == "flee":
        o += arm(-22, ra * 1.2, -50) + arm(24, -165 + sn(t * 12) * 6, -70, suit)
    else:
        o += arm(-22, ra * .9, -14) + arm(24, la * .9, -14)
    return o + '</g></g>'


# ---------------------------------------------------------------- Tokoloshe rig (small shaggy river sprite, ~290 tall, faces RIGHT)
def tokoloshe(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), alpha=1.0, k=0.0, fur="#4e4338", fur2="#85745e", eyec="#ffe04a"):
    """Rigged, animated Tokoloshe (hairy dwarf spirit, long arms, big ears, glowing eyes), feet at (x, y), faces RIGHT.
    mode: walk | creep (low, arms forward) | run | stand | swallow (k 0..1: raises a pebble to its mouth and gulps) | whisper (leans in, hand at mouth) |
    jump (hops up and down, arms up, tries to climb) | peek (hands up on a sill, staring).   alpha < 1 = fading to invisible."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    ph = t * (6.5 if mode == "walk" else 4.2 if mode == "creep" else 11.0 if mode == "run" else 0)
    bob = lean = 0.0
    la = ra = lk = rk = 0.0
    al, el = 8 + sn(t * 1.5) * 3, -10.0
    ar, er = -6 - sn(t * 1.5) * 3, -10.0
    mouth = 0.12
    cl = lambda v: max(0.0, min(1.0, v))
    if mode in ("walk", "creep", "run"):
        amp = {"walk": 30, "creep": 22, "run": 46}[mode]
        la, ra = sn(ph) * amp, -sn(ph) * amp
        lk, rk = max(0, sn(ph + 1.3)) * 36, max(0, sn(ph + 1.3 + _m.pi)) * 36
        bob = -abs(sn(ph)) * {"walk": 8, "creep": 4, "run": 14}[mode]
        lean = {"walk": 8, "creep": 24, "run": 18}[mode]
        if mode == "creep":
            al, el = -52 + sn(ph) * 10, -34
            ar, er = -64 - sn(ph) * 10, -30
        else:
            al, ar = ra * .9, la * .9
    elif mode == "swallow":
        e = cl(k * 2.0) * (1 - cl((k - .72) * 5))
        ar, er = -70 * e - 6, -130 * e - 10
        mouth = .12 + (.9 if .28 < k < .66 else 0)
        lean = 4 + (10 if .7 < k < .85 else 0)
    elif mode == "whisper":
        lean = 16 + sn(t * 1.4) * 3
        ar, er = -78, -125
        al, el = -34, -20
        mouth = .3 + abs(sn(t * 9)) * .5
        bob = sn(t * 2.0) * 3
    elif mode == "jump":
        bob = -abs(sn(t * 4.6)) * 80
        al = ar = -150 + sn(t * 9) * 16
        el = er = -18
        la, ra = sn(t * 9) * 22, -sn(t * 9) * 22
        lk = rk = 30
        mouth = .6
    elif mode == "peek":
        al = ar = -40
        el = er = -125
        bob = sn(t * 1.8) * 3
    else:
        bob = sn(t * 1.8) * 2.5
    blink = .1 if (t % 3.1) < .12 else 1.0
    hr = sn(t * 1.1) * 3 + lx * 5
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>'

    def leg(sg, a, kk):
        return (f'<g transform="translate({sg * 18},-86) rotate({a:.1f})"><path d="M-15,0 L-12,44 L14,44 L16,0Z" fill="{fur}"/>'
                f'<g transform="translate(0,42) rotate({kk:.1f})"><path d="M-12,0 L-11,38 L13,38 L13,0Z" fill="{fur}"/><path d="M-13,32 H36 Q42,48 20,48 H-13Z" fill="{fur2}"/></g></g>')

    def arm(sg, a1, a2):
        return (f'<g transform="translate({sg * 34},-172) rotate({a1:.1f})"><path d="M-12,-6 L-10,68 L11,68 L13,-6Z" fill="{fur}"/>'
                f'<g transform="translate(0,66) rotate({a2:.1f})"><path d="M-10,0 L-9,64 L10,64 L10,0Z" fill="{fur}"/>'
                f'<circle cx="0" cy="72" r="15" fill="{fur2}"/><path d="M-9,82 l-3,16 M0,86 l0,18 M9,82 l3,16" stroke-width="5" stroke-linecap="round"/></g></g>')

    o += arm(-1, al, el)
    o += leg(-1, la, lk) + leg(1, ra, rk)
    o += f'<g transform="translate(0,-86) rotate({lean:.1f})"><g transform="translate(0,86)">'
    o += f'<path d="M-36,-70 Q-58,-130 -32,-196 H36 Q58,-130 36,-70Z" fill="{fur}"/>'
    o += f'<path d="M-34,-100 l-12,10 l10,2 l-10,12 M30,-150 l14,8 l-10,4 l12,10" fill="none" stroke-width="4"/><ellipse cx="6" cy="-120" rx="22" ry="38" fill="{fur2}" stroke="none"/>'
    # head
    o += f'<g transform="translate(6,-222) rotate({hr:.1f})">'
    o += f'<path d="M-44,-14 L-100,-62 L-52,-4Z M44,-14 L100,-62 L52,-4Z" fill="{fur}"/><path d="M-50,-12 L-82,-46 M50,-12 L82,-46" stroke="#a86a6a" stroke-width="5" fill="none"/>'
    o += f'<ellipse cx="0" cy="0" rx="54" ry="46" fill="{fur}"/><path d="M-26,-42 l-6,-22 l16,14 l6,-22 l10,22 l14,-16 l-2,24" fill="{fur}"/>'
    o += f'<ellipse cx="4" cy="12" rx="36" ry="26" fill="{fur2}" stroke="none"/>'
    o += f'<path d="M-40,-14 Q-22,-30 -6,-12 M10,-12 Q28,-30 46,-14" fill="none" stroke-width="7"/>'
    for ex in (-20, 28):
        o += (f'<ellipse cx="{ex}" cy="-8" rx="13" ry="{13 * blink:.1f}" fill="{eyec}" stroke-width="4"/>'
              f'<ellipse cx="{ex + lx * 4:.1f}" cy="{-8 + ly * 3:.1f}" rx="4" ry="{9 * blink:.1f}" fill="#0d0f15" stroke="none"/>')
    o += f'<path d="M4,2 l-5,14 h12Z" fill="#2a1e1a" stroke-width="3"/>'
    o += (f'<path d="M-24,24 Q4,{26 + 24 * mouth:.1f} 32,22 Q6,{22 + 12 * mouth:.1f} -24,24Z" fill="#2a0c10" stroke-width="4"/>'
          f'<path d="M-16,24 l4,{6 + 6 * mouth:.1f} l4,-6 M8,24 l4,{6 + 6 * mouth:.1f} l4,-6 M20,23 l3,{5 + 5 * mouth:.1f} l3,-5" fill="#f4f0e0" stroke-width="3"/>')
    o += '</g>'
    o += '</g></g>'
    o += arm(1, ar, er)
    if mode == "swallow" and k < .55:
        e = cl(k * 2.0)
        px = 34 + 0
        # pebble follows the hand roughly: drawn near the mouth when raised
        o += f'<ellipse cx="{(24 + 34 * e):.0f}" cy="{(-100 - 100 * e):.0f}" rx="9" ry="7" fill="#b8b4a8" stroke-width="3"/>'
    return o + '</g>'


# ---------------------------------------------------------------- Jackalope rig (antlered jackrabbit, faces RIGHT, ~200 tall sitting)
def jackalope(x, y, s=1.0, t=0.0, mode="sit", flip=False, look=(0.0, 0.0), alpha=1.0, sing=0.0, fur="#a08060", fur2="#e0cdaa", antler="#d2bc94", eyec="#ffd23a"):
    """Rigged, animated jackalope, feet at (x, y), faces RIGHT.  mode: sit (breathes, ears twitch, looks around) | hop (arcing hops) |
    sing (sits up tall, head back, mouth opening and closing) | stare (low, still, big eyes).  sing=1 also opens the mouth in other modes."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    up = {"sit": -26, "sing": -64, "stare": -12, "hop": -14}[mode]
    hop = 0.0
    legstretch = 0.0
    if mode == "hop":
        ph = t * 5.2
        hop = -abs(sn(ph)) * 110
        up = -14 + sn(ph) * 24
        legstretch = max(0, sn(ph))
    up += sn(t * 1.7) * 2
    sing_open = 1.0 if mode == "sing" else sing
    mouth = (.25 + abs(sn(t * 7.5)) * .75) * sing_open
    blink = .1 if (t % 3.3) < .12 else 1.0
    ear = sn(t * 2.3) * 7 + (sn(t * 17) * 4 if (t % 2.7) < .35 else 0)
    head_tilt = (-26 if mode == "sing" else 0) + ly * 6 + sn(t * .9) * 3
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y + hop:.1f}) scale({f * s},{s})" {OUT}>'
    # tail + hind haunch + foot
    o += f'<circle cx="-92" cy="-62" r="21" fill="#f2ede0"/>'
    o += f'<path d="M-30,-4 H90 Q104,-4 104,-14 Q104,-24 88,-24 H-6Z" fill="{fur}" transform="rotate({-legstretch * 14:.1f} -30 -30)"/>'
    o += f'<ellipse cx="-36" cy="-58" rx="66" ry="54" fill="{fur}"/><path d="M-58,-84 q18,40 6,84" fill="none" stroke-width="4" opacity=".6"/>'
    # chest/body pivots about the haunch
    o += f'<g transform="translate(-24,-60) rotate({up:.1f})">'
    o += f'<ellipse cx="62" cy="-6" rx="96" ry="48" fill="{fur}"/><ellipse cx="82" cy="12" rx="62" ry="28" fill="{fur2}" stroke="none"/>'
    # front legs
    fl = -10 - legstretch * 60
    o += (f'<g transform="translate(112,18) rotate({fl + 90 - 90:.1f})"><path d="M-9,0 L-8,56 L10,56 L9,0Z" fill="{fur}"/><path d="M-9,52 h24 q4,10 -6,10 h-18Z" fill="{fur2}"/></g>')
    # head
    o += f'<g transform="translate(150,-18) rotate({-up * .55 + head_tilt:.1f})">'
    for sg, off in ((-1, 0), (1, 14)):
        o += f'<g transform="translate({-18 + off * .5},-30) rotate({-26 + sg * 6 + ear * sg:.1f})"><path d="M-14,0 Q-18,-90 4,-130 Q22,-90 16,0Z" fill="{fur}"/><path d="M-6,-8 Q-8,-80 4,-110 Q12,-80 8,-8Z" fill="#c88a86" stroke="none"/></g>'
    # antlers (two beams with tines), behind the head
    for ax, rot in ((-4, -12), (22, 14)):
        o += (f'<g transform="translate({ax},-40) rotate({rot})" fill="none" stroke-linecap="round">'
              f'<path d="M0,0 L-4,-60 L8,-110 M-3,-40 L-30,-66 M2,-80 L26,-96 M-1,-62 L-24,-96" stroke="#0d0f15" stroke-width="17"/>'
              f'<path d="M0,0 L-4,-60 L8,-110 M-3,-40 L-30,-66 M2,-80 L26,-96 M-1,-62 L-24,-96" stroke="{antler}" stroke-width="8"/></g>')
    o += f'<ellipse cx="0" cy="0" rx="50" ry="42" fill="{fur}"/><ellipse cx="32" cy="14" rx="30" ry="22" fill="{fur2}" stroke="none"/>'
    o += f'<path d="M44,2 q16,4 18,14 q-4,10 -20,6Z" fill="{fur}"/><ellipse cx="58" cy="8" rx="8" ry="6" fill="#d89a9a" stroke-width="3"/>'
    o += (f'<path d="M30,24 Q50,{24 + 30 * mouth:.1f} 62,18 Q46,{22 + 10 * mouth:.1f} 30,24Z" fill="#3a1016" stroke-width="3"/>'
          f'<path d="M50,{20 + 4 * mouth:.1f} v{8 + 8 * mouth:.1f} h7 v-8" fill="#f4f0e0" stroke-width="3" opacity="{1 if mouth > .2 else 0}"/>')
    o += (f'<ellipse cx="20" cy="-8" rx="13" ry="{13 * blink:.1f}" fill="{eyec}" stroke-width="4"/>'
          f'<ellipse cx="{22 + lx * 4:.1f}" cy="{-8 + ly * 3:.1f}" rx="5" ry="{9 * blink:.1f}" fill="#0d0f15" stroke="none"/>'
          f'<path d="M32,12 l40,-6 M32,18 l42,6" stroke-width="2" fill="none" opacity=".7"/>')
    o += '</g></g>'
    return o + '</g>'


# ---------------------------------------------------------------- Hoop snake rig (striped snake that bites its tail and rolls, faces RIGHT)
def _snakebody(pts, w, col, col2):
    d = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    return (f'<path d="{d}" fill="none" stroke="#0d0f15" stroke-width="{w + 12}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col2}" stroke-width="{w * .5:.0f}" stroke-dasharray="{w * .45:.0f} {w * .85:.0f}" stroke-linejoin="round" opacity=".9"/>')


def _snakehead(px, py, ang, mouth, look, blink, col, t, eyec="#ffd23a"):
    lx, ly = look
    tongue = max(0.0, _m.sin(t * 7)) * 34
    return (f'<g transform="translate({px:.1f},{py:.1f}) rotate({ang:.1f})">'
            f'<path d="M20,0 l{40 + tongue:.0f},0 m0,0 l14,-10 m-14,10 l14,10" fill="none" stroke="#c8303a" stroke-width="5" opacity="{1 if tongue > 6 else 0}"/>'
            f'<path d="M-30,-30 Q10,-44 50,-16 Q58,-4 52,{6 + 30 * mouth:.0f} Q10,{40 + 20 * mouth:.0f} -30,30Z" fill="{col}"/>'
            f'<path d="M52,{6 + 30 * mouth:.0f} Q20,{14 + 16 * mouth:.0f} 8,6" fill="#3a0c14" stroke-width="4" opacity="{1 if mouth > .15 else 0}"/>'
            f'<path d="M34,{2 + 4 * mouth:.0f} l4,12 l4,-12" fill="#f4f0e0" stroke-width="3" opacity="{1 if mouth > .15 else 0}"/>'
            f'<ellipse cx="18" cy="-14" rx="12" ry="{12 * blink:.1f}" fill="{eyec}" stroke-width="4"/>'
            f'<ellipse cx="{20 + lx * 3:.1f}" cy="{-14 + ly * 3:.1f}" rx="3.5" ry="{9 * blink:.1f}" fill="#0d0f15" stroke="none"/></g>')


def hoopsnake(x, y, s=1.0, t=0.0, mode="coil", flip=False, look=(0.0, 0.0), k=1.0, col="#6c7a3a", col2="#d6cc84", alpha=1.0):
    """Rigged, animated hoop snake, feet/ground at (x, y), faces RIGHT.
    mode: coil (rears up, sways, tongue flicks) | loop (k 0..1: curls into a ring, head reaching for its own tail; k=1 = closed ring) |
    roll (closed ring spinning like a wheel; move x yourself) | strike (body stretched flat, wavering, stinger driven into something at (0,-150), head on the left)."""
    sn = _m.sin
    f = -1 if flip else 1
    blink = .1 if (t % 3.3) < .12 else 1.0
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})">'
    R = 150
    stinger = lambda px, py, ang: (f'<g transform="translate({px:.1f},{py:.1f}) rotate({ang:.1f})"><path d="M0,-12 L64,0 L0,12Z" fill="#c8ced8" stroke="#0d0f15" stroke-width="5"/></g>')
    if mode == "coil":
        pts = []
        for i in range(0, 25):
            u = i / 24
            pts.append((-300 + u * 300, -20 + 12 * sn(u * 15 + t * 2.2)))
        for i in range(1, 41):
            v = i / 40
            pts.append((46 * sn(v * 7 - t * 2.0) * (.35 + v * .65) + v * 30, -20 - v * 300 + 8 * sn(t * 1.4)))
        hx, hy = pts[-1]
        o += stinger(-300, -20, 180)
        o += _snakebody(pts, 42, col, col2)
        o += _snakehead(hx + 6, hy - 6, -70 + sn(t * 1.1) * 14 + look[0] * 8, .15 + .1 * abs(sn(t * 3)), look, blink, col, t)
    elif mode in ("loop", "roll"):
        kk = 1.0 if mode == "roll" else max(0.05, min(1.0, k))
        a = 0.0
        rot = 0.0
        if mode == "roll":
            rot = (t * 560) % 360
        N = 64
        pts = []
        phi_end = 2 * _m.pi * kk
        for i in range(N + 1):
            ph = phi_end * i / N
            r = R + (sn(i * .7 + t * 6) * 4 if mode == "roll" else sn(i * .5 + t * 3) * 6)
            pts.append((r * sn(ph), -R - 10 + r * _m.cos(ph)))
        bounce = -abs(sn(t * 9)) * 10 if mode == "roll" else 0
        o += f'<g transform="translate(0,{bounce:.1f})">'
        if mode == "roll":
            for i in range(4):
                o += f'<ellipse cx="{-R - 60 - i * 70}" cy="{-24 - i * 18}" rx="{40 + i * 14}" ry="{16 + i * 6}" fill="#9a8a6a" opacity="{.45 - i * .1:.2f}"/>'
        o += f'<g transform="rotate({rot:.1f} 0 {-R - 10})">'
        o += stinger(pts[0][0] - 4, pts[0][1] + 6, 90 + 90 + (0 if kk >= 1 else 0))
        o += _snakebody(pts, 40, col, col2)
        ex, ey = pts[-1]
        ang = _m.degrees(_m.atan2(-_m.sin(phi_end), _m.cos(phi_end)))
        mo = .08 if kk >= 1 else .5 + .3 * abs(sn(t * 5))
        o += _snakehead(ex, ey, ang, mo, look, blink, col, t)
        o += '</g></g>'
    else:  # strike: stinger stuck in a tree trunk at (0,-150), body leaning away to the left
        pts = []
        for i in range(0, 37):
            u = i / 36
            pts.append((-u * 460, -150 + 46 * sn(u * 9 - t * 8) * u + 30 * u * u))
        hx, hy = pts[-1]
        o += _snakebody(pts[::-1], 40, col, col2)
        o += stinger(8, -150, 0)
        o += _snakehead(hx - 6, hy, 180 + sn(t * 6) * 10, .5 + .4 * abs(sn(t * 5)), look, blink, col, t)
    return o + '</g>'


# ---------------------------------------------------------------- Wild man of Orford rig (hairy sea-man, ~400 tall, faces RIGHT)
def wildman(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), k=0.0, skin="#c8a07c", hair="#5e5a46", alpha=1.0, fish=False):
    """Rigged, animated hairy wild man with long matted hair, feet at (x, y), faces RIGHT.
    mode: stand (hunched, breathing, looks around) | thrash (flailing, caught in a net) | eat (gnaws a raw fish) | run | dive (k 0..1: leaps forward in an arc) |
    laugh (head back, shoulders shaking, one arm waving: for peeking out of the sea)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    ph = t * (11.0 if mode == "run" else 0)
    bob = lean = 0.0
    la = ra = lk = rk = 0.0
    al, el = 8 + sn(t * 1.5) * 3, -12.0
    ar, er = -8 - sn(t * 1.5) * 3, -12.0
    mouth = .12
    hr = sn(t * 1.1) * 4 + lx * 6
    rot = 0.0
    lift = 0.0
    showfish = fish
    if mode == "stand":
        bob = sn(t * 1.8) * 3; lean = 14 + sn(t * 1.2) * 2
        al, ar = 14 + sn(t * 1.3) * 5, 10 - sn(t * 1.1) * 5
    elif mode == "thrash":
        bob = sn(t * 13) * 7; lean = sn(t * 10) * 9
        al, ar = -120 + sn(t * 11) * 50, -135 + sn(t * 9 + 1) * 55
        el, er = -40 + sn(t * 12) * 30, -50 + sn(t * 8) * 30
        la, ra = sn(t * 12) * 22, -sn(t * 12) * 22
        lk, rk = 24, 24 + sn(t * 9) * 10
        mouth = .5 + abs(sn(t * 8)) * .5; hr = sn(t * 9) * 12
    elif mode == "eat":
        e = .5 + .5 * sn(t * 3.4)
        lean = 16; bob = sn(t * 3.4) * 2
        ar, er = -40 - 50 * e, -70 - 60 * e
        al, el = 18, -16
        mouth = .1 + .6 * e; hr = -4 + sn(t * 3.4) * 4
        showfish = True
    elif mode == "run":
        la, ra = sn(ph) * 46, -sn(ph) * 46
        lk, rk = max(0, sn(ph + 1.3)) * 56, max(0, sn(ph + 1.3 + _m.pi)) * 56
        bob = -abs(sn(ph)) * 16; lean = 22
        al, ar = -sn(ph) * 40 + 6, sn(ph) * 40 - 6; el = er = -60
        mouth = .4
    elif mode == "dive":
        kk = max(0.0, min(1.0, k))
        rot = 20 + kk * 75
        lift = -_m.sin(kk * _m.pi) * 170
        al = ar = -168; el = er = -6
        la, ra = 10, 6; lk = rk = 18
        mouth = .6
    elif mode == "laugh":
        bob = sn(t * 14) * 4; lean = -10
        ar, er = -150 + sn(t * 4) * 12, -25 + sn(t * 9) * 22
        al, el = 24, -20
        mouth = .6 + abs(sn(t * 8)) * .4; hr = -14 + sn(t * 3) * 3
    blink = .1 if (t % 3.2) < .12 else 1.0
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y + lift:.1f}) scale({f * s},{s})" {OUT}>'
    o += f'<g transform="translate(0,{-90 + bob:.1f}) rotate({rot:.1f}) translate(0,90)">'

    def leg(sg, a, kk):
        return (f'<g transform="translate({sg * 17},-92) rotate({a:.1f})"><path d="M-15,0 L-12,48 L14,48 L16,0Z" fill="{skin}"/>'
                f'<path d="M-14,10 l-6,8 l6,2 M12,18 l8,6 l-8,4" fill="none" stroke="{hair}" stroke-width="4"/>'
                f'<g transform="translate(0,46) rotate({kk:.1f})"><path d="M-12,0 L-11,40 L13,40 L13,0Z" fill="{skin}"/><path d="M-13,34 H34 Q40,50 18,50 H-13Z" fill="{skin}"/></g></g>')

    def arm(sg, a1, a2, fz):
        g = (f'<g transform="translate({sg * 36},-188) rotate({a1:.1f})"><path d="M-13,-6 L-11,66 L12,66 L14,-6Z" fill="{skin}"/>'
             f'<path d="M-12,10 l-8,10 l8,2 M12,30 l9,8 l-9,3" fill="none" stroke="{hair}" stroke-width="4"/>'
             f'<g transform="translate(0,64) rotate({a2:.1f})"><path d="M-11,0 L-10,62 L11,62 L11,0Z" fill="{skin}"/><circle cx="0" cy="70" r="14" fill="{skin}"/>'
             f'<path d="M-9,80 l-3,14 M0,84 l0,16 M9,80 l3,14" stroke-width="5" stroke-linecap="round"/>')
        if fz:
            g += ('<g transform="translate(0,84) rotate(-70)"><path d="M-40,0 Q-8,-24 40,-8 L62,-26 L62,22 L40,6 Q-8,22 -40,0Z" fill="#9ab4c4" stroke-width="4"/>'
                  '<circle cx="-24" cy="-3" r="4" fill="#0d0f15" stroke="none"/></g>')
        return g + '</g></g>'

    o += arm(-1, al, el, False)
    o += leg(-1, la, lk) + leg(1, ra, rk)
    o += f'<g transform="translate(0,-92) rotate({lean:.1f}) translate(0,92)">'
    o += f'<path d="M-40,-80 Q-62,-150 -36,-212 H40 Q62,-150 40,-80Z" fill="{skin}"/>'
    o += (f'<path d="M-34,-110 l-14,10 l12,2 l-12,12 M-30,-170 l-12,8 l12,3 M30,-150 l16,8 l-12,4 l14,12 M24,-100 l12,8 l-10,3" fill="none" stroke="{hair}" stroke-width="5"/>'
          f'<path d="M-38,-86 Q0,-60 38,-86 L40,-70 Q0,-40 -40,-70Z" fill="{hair}" stroke-width="4"/>')
    o += f'<g transform="translate(6,-238) rotate({hr:.1f})">'
    o += f'<path d="M-62,-6 Q-80,-70 -26,-72 Q10,-96 52,-60 Q74,-30 56,10 Q70,90 20,100 Q-6,60 -34,96 Q-80,80 -62,-6Z" fill="{hair}"/>'
    o += f'<ellipse cx="4" cy="0" rx="40" ry="42" fill="{skin}"/>'
    o += f'<path d="M-30,30 Q4,86 40,30 Q20,50 4,52 Q-12,50 -30,30Z" fill="{hair}" stroke-width="4"/>'
    for ex in (-14, 22):
        o += (f'<ellipse cx="{ex}" cy="-8" rx="11" ry="{12 * blink:.1f}" fill="#fff" stroke-width="4"/>'
              f'<circle cx="{ex + lx * 3:.1f}" cy="{-8 + ly * 3:.1f}" r="4.5" fill="#0d0f15" stroke="none"/>')
    o += f'<path d="M-28,-24 Q-14,-34 -2,-22 M12,-22 Q26,-34 40,-22" fill="none" stroke-width="6"/>'
    o += f'<path d="M6,-2 l-7,18 h14Z" fill="{skin}" stroke-width="3"/>'
    o += f'<path d="M-12,30 Q6,{30 + 28 * mouth:.1f} 24,30 Q6,{26 + 8 * mouth:.1f} -12,30Z" fill="#2a0c10" stroke-width="4"/>'
    o += '</g></g>'
    o += arm(1, ar, er, showfish)
    return o + '</g></g>'


# ---------------------------------------------------------------- Dokkaebi rig (Korean goblin: horns, wild hair, tiger-stripe loincloth, magic club; faces RIGHT)
def dokkaebi(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0, skin="#4f7f8c", skin2="#7fb0b8", hair="#1c1a26", club=True):
    """Rigged, animated dokkaebi, ~470 tall incl. horns, feet at (x, y), faces RIGHT.
    mode: stand (club resting on shoulder, grinning, belly breathing) | walk (club on shoulder) | wrestle (crouched, both arms forward, shoving and swaying) |
    laugh (head back, belly shaking, club raised) | club (raises the glowing magic club overhead and swings it)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    ph = t * (5.0 if mode == "walk" else 0)
    bob = lean = 0.0
    la = ra = lk = rk = 0.0
    al, el, ar, er = 8, -14.0, -150.0, -50.0
    mouth = .25
    hr = sn(t * 1.1) * 3 + lx * 5
    glowv = 0.0
    if mode == "stand":
        bob = sn(t * 1.7) * 3
        ar, er = -140 + sn(t * 1.4) * 4, -60
        al = 12 + sn(t * 1.3) * 4
    elif mode == "walk":
        la, ra = sn(ph) * 28, -sn(ph) * 28
        lk, rk = max(0, sn(ph + 1.3)) * 34, max(0, sn(ph + 1.3 + _m.pi)) * 34
        bob = -abs(sn(ph)) * 9; lean = 5
        al = sn(ph) * 24; ar, er = -138 + sn(ph) * 3, -58
    elif mode == "wrestle":
        bob = 10 + sn(t * 5) * 5; lean = 12 + sn(t * 4.2) * 5
        la, ra = -16, 20
        lk, rk = 24, 28
        al, el = -88 + sn(t * 4.2) * 10, -30
        ar, er = -78 - sn(t * 4.2 + 1) * 12, -40
        mouth = .5 + .3 * abs(sn(t * 6)); club = False
    elif mode == "laugh":
        bob = sn(t * 15) * 5; lean = -14
        al, el = 18, -20
        ar, er = -160 + sn(t * 3) * 6, -30
        hr = -16 + sn(t * 3) * 3; mouth = .7 + .3 * abs(sn(t * 8))
    elif mode == "club":
        u = (t * .9) % 1.0
        sw = _m.sin(u * _m.pi * 2)
        bob = sn(t * 2) * 3; lean = -6 + 6 * sw
        al, el = 14, -18
        ar, er = -165 + 25 * sw, -20 - 30 * sw
        glowv = 1.0; mouth = .45 + .2 * abs(sn(t * 5))
    blink = .1 if (t % 3.5) < .12 else 1.0
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>'

    def leg(sg, a, kk):
        return (f'<g transform="translate({sg * 22},-106) rotate({a:.1f})"><path d="M-20,0 L-15,56 L17,56 L21,0Z" fill="{skin}"/>'
                f'<g transform="translate(0,54) rotate({kk:.1f})"><path d="M-15,0 L-14,44 L16,44 L16,0Z" fill="{skin}"/>'
                f'<path d="M-16,40 H40 Q46,58 22,58 H-16Z" fill="{skin2}"/><path d="M26,40 l4,-6 M34,42 l4,-6" stroke-width="4"/></g></g>')

    def clubsvg():
        g = (f'<g transform="translate(0,84)">' + (f'<g stroke="none">{glow(0, -150, 150, "#ffd23a", .55)}</g>' if glowv else '') +
             '<path d="M-12,40 L-12,-60 Q-52,-84 -46,-190 Q0,-226 46,-190 Q52,-84 12,-60 L12,40Z" fill="#8a5a2c"/>'
             '<circle cx="-24" cy="-160" r="9" fill="#c89a4a" stroke-width="3"/><circle cx="20" cy="-176" r="9" fill="#c89a4a" stroke-width="3"/>'
             '<circle cx="-6" cy="-132" r="9" fill="#c89a4a" stroke-width="3"/><circle cx="26" cy="-136" r="8" fill="#c89a4a" stroke-width="3"/>'
             '<circle cx="-30" cy="-120" r="8" fill="#c89a4a" stroke-width="3"/><circle cx="2" cy="-196" r="8" fill="#c89a4a" stroke-width="3"/></g>')
        return g

    def arm(sg, a1, a2, c):
        g = (f'<g transform="translate({sg * 44},-228) rotate({a1:.1f})"><path d="M-17,-8 L-14,70 L15,70 L18,-8Z" fill="{skin}"/>'
             f'<g transform="translate(0,68) rotate({a2:.1f})"><path d="M-14,0 L-12,64 L13,64 L15,0Z" fill="{skin}"/><circle cx="0" cy="72" r="17" fill="{skin2}"/>')
        if c and club:
            g += clubsvg()
        return g + '</g></g>'

    o += arm(-1, al, el, False)
    o += leg(-1, la, lk) + leg(1, ra, rk)
    o += f'<g transform="translate(0,-106) rotate({lean:.1f}) translate(0,106)">'
    o += f'<path d="M-52,-100 Q-76,-190 -48,-260 H52 Q80,-190 54,-100Z" fill="{skin}"/><ellipse cx="2" cy="-170" rx="38" ry="52" fill="{skin2}" stroke="none"/>'
    o += '<path d="M-58,-92 H58 L64,-40 Q0,-24 -64,-40Z" fill="#e0b030" stroke-width="5"/>'
    o += '<path d="M-40,-92 l8,50 M-10,-92 l4,56 M22,-92 l-2,56 M46,-92 l-8,50" stroke-width="7" fill="none"/>'
    o += f'<g transform="translate(8,-292) rotate({hr:.1f})">'
    o += f'<path d="M-52,-24 Q-70,-110 -20,-96 Q-14,-142 8,-100 Q36,-150 46,-92 Q86,-100 62,-20Z" fill="{hair}"/>'
    o += f'<path d="M-36,-70 Q-56,-130 -34,-150 Q-20,-110 -18,-80Z M26,-80 Q44,-136 66,-146 Q62,-100 46,-72Z" fill="#e8e0c8" stroke-width="5"/>'
    o += f'<ellipse cx="0" cy="0" rx="58" ry="56" fill="{skin}"/><ellipse cx="2" cy="22" rx="40" ry="28" fill="{skin2}" stroke="none"/>'
    for ex in (-22, 26):
        o += (f'<ellipse cx="{ex}" cy="-10" rx="14" ry="{15 * blink:.1f}" fill="#fff4b0" stroke-width="4"/>'
              f'<circle cx="{ex + lx * 4:.1f}" cy="{-10 + ly * 3:.1f}" r="5.5" fill="#0d0f15" stroke="none"/>')
    o += '<path d="M-42,-34 L-8,-22 M12,-22 L48,-36" fill="none" stroke-width="8"/><path d="M4,0 l-8,18 h16Z" fill="#3a6a74" stroke-width="3"/>'
    o += (f'<path d="M-34,24 Q4,{24 + 36 * mouth:.1f} 42,24 Q4,{20 + 12 * mouth:.1f} -34,24Z" fill="#2a0c10" stroke-width="5"/>'
          f'<path d="M-24,26 l5,{8 + 8 * mouth:.1f} l5,-8 M24,26 l5,{8 + 8 * mouth:.1f} l5,-8" fill="#f4f0e0" stroke-width="3"/>')
    o += '</g></g>'
    o += arm(1, ar, er, True)
    return o + '</g>'


def broom(x, y, s=1.0, rot=0.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT}><rect x="-9" y="-330" width="18" height="260" rx="6" fill="#8a6a3c"/>'
            f'<path d="M-40,-80 Q-60,10 -48,40 L48,40 Q60,10 40,-80Z" fill="#c8a860"/><path d="M-26,-70 l-6,100 M-8,-70 l-2,104 M10,-70 l2,104 M28,-70 l6,100" fill="none" stroke-width="4"/>'
            f'<rect x="-44" y="-96" width="88" height="22" rx="6" fill="#6a4a2c"/><path d="M-30,10 q10,-14 20,0 M12,22 q12,-10 22,2" fill="none" stroke="#7a1c1c" stroke-width="6" opacity=".6"/></g>')


def fishnet(x0, y0, x1, y1, col="#d8d0b0", n=11, sag=.0):
    """Mesh of net lines in the box; draw it in fg over an actor."""
    w, h = x1 - x0, y1 - y0
    g = f'<g fill="none" stroke="{col}" stroke-width="5" opacity=".9">'
    for i in range(n + 1):
        px = x0 + w * i / n
        g += f'<path d="M{px:.0f},{y0} Q{px + (i - n / 2) * 6:.0f},{y0 + h * .55 + sag:.0f} {x0 + w * (.18 + .64 * i / n):.0f},{y1}"/>'
    for j in range(1, 9):
        py = y0 + h * j / 9
        inset = (j / 9) ** 2 * w * .16
        g += f'<path d="M{x0 + inset:.0f},{py:.0f} Q{x0 + w / 2:.0f},{py + 36:.0f} {x1 - inset:.0f},{py:.0f}"/>'
    return g + '</g>'


def keep(x, y, s=1.0, lit="#f3c555", stone="#6a6e7a", dark="#3c404c"):
    """Squat medieval castle keep with three corner turrets, centred on x, base at y (~700 tall)."""
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}>'
    g += f'<rect x="-210" y="-560" width="420" height="560" fill="{stone}"/>'
    for tx in (-250, 250):
        g += f'<rect x="{tx - 62}" y="-640" width="124" height="640" fill="{dark}"/><path d="M{tx - 76},-640 h152 v-30 h-30 v18 h-24 v-18 h-44 v18 h-24 v-18 h-30Z" fill="{dark}"/>'
    g += f'<rect x="-52" y="-700" width="104" height="160" fill="{stone}"/><path d="M-66,-700 h132 v-30 h-26 v18 h-20 v-18 h-34 v18 h-20 v-18 h-26Z" fill="{stone}"/>'
    g += f'<path d="M-210,-560 h420 v-34 h-36 v20 h-30 v-20 h-48 v20 h-30 v-20 h-48 v20 h-30 v-20 h-48 v20 h-30 v-20 h-48 v20 h-30 v-20 h-36Z" fill="{stone}"/>'
    g += f'<path d="M-60,0 V-120 Q0,-190 60,-120 V0Z" fill="#14121a"/>'
    for wx, wy in ((-130, -420), (130, -420), (0, -360), (-130, -250), (130, -250)):
        g += f'<path d="M{wx - 14},{wy + 50} v-60 q14,-24 28,0 v60Z" fill="{lit}"/>'
    g += f'<path d="M-14,-640 v-50 q14,-22 28,0 v50Z" fill="{lit}"/>'
    return g + '</g>'


# ---------------------------------------------------------------- La Llorona rig (white gown, long black hair, crying)
def llorona(x, y, s=1.0, t=0.0, mode="float", flip=False, look=(0.0, 0.0), alpha=0.92, gown="#e6edf6", hair="#0b0b12", eyec="#9fe8ff"):
    """Rigged, animated weeping woman ghost, ~480 tall, hem at (x, y), hovering. Faces the camera.
    mode: float (drifts, arms hanging out, gown waving) | wail (head back, hands at face, mouth open) | reach (arms rise and fall towards you) | walk (slow glide, searching)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    bob = sn(t * 1.5) * 10 - 24
    al, el = 24 + sn(t * 1.3) * 5, -18.0
    hr = sn(t * 1.1) * 4 + lx * 5
    lean = 0.0
    mouth = .25
    if mode == "wail":
        al, el = 150 + sn(t * 3) * 4, 38 + sn(t * 4) * 5
        hr = -9 + sn(t * 2.4) * 3; mouth = .65 + .35 * abs(sn(t * 3.2)); bob += sn(t * 7) * 3
    elif mode == "reach":
        u = sn(t * 1.6)
        al, el = 78 + 22 * u, -4 - 14 * u
        hr = sn(t * 1.2) * 3; mouth = .5 + .3 * abs(sn(t * 3))
    elif mode == "walk":
        al, el = 14 + sn(t * 2.4) * 10, -22
        lean = 4 + sn(t * 1.6) * 2; hr = sn(t * 1.8) * 9 + lx * 6; bob += sn(t * 2.4) * 4
    ar, er = -al, -el
    blink = .1 if (t % 4.1) < .12 else 1.0
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y + bob:.1f}) scale({f * s},{s})" {OUT}>'
    o += f'<g stroke="none">{glow(0, -240, 300, "#bfe8ff", .22)}</g>'
    sw = sn(t * 1.7) * 18
    o += (f'<path d="M-62,-440 Q-120,-300 {-96 + sw:.0f},-120 Q{-60 + sw:.0f},-60 {-34 + sw:.0f},-70 Q{10 + sw * .5:.0f},-40 {50 + sw:.0f},-70 '
          f'Q{86 + sw:.0f},-110 {104 + sw:.0f},-130 Q130,-300 62,-440Z" fill="{hair}"/>')
    pts = [(-150 + k * 50 + sn(t * 2 + k) * 6, 8 + sn(t * 3 + k * 1.7) * 14 + (18 if k % 2 else 0)) for k in range(7)]
    hem = "".join(f"L{px:.0f},{py:.0f} " for px, py in pts[::-1])
    o += f'<path d="M-52,-350 Q-72,-200 {pts[0][0] + 6:.0f},{pts[0][1]:.0f} " fill="none" stroke="none"/>'
    o += (f'<path d="M-52,-350 Q-80,-190 {pts[0][0]:.0f},{pts[0][1]:.0f} {"".join(f"L{px:.0f},{py:.0f} " for px, py in pts[1:])}'
          f'Q{80 + sw * .3:.0f},-190 52,-350Z" fill="{gown}"/>')
    o += '<path d="M-20,-330 Q-30,-170 -40,-30 M20,-330 Q26,-170 36,-30 M0,-300 Q4,-150 0,-20" fill="none" stroke="#9aa8bc" stroke-width="4" opacity=".6"/>'

    def arm(a, e, sg):
        return (f'<g transform="translate({sg * 50},-330) rotate({a:.1f})"><path d="M-22,-6 Q-34,50 -32,108 L32,108 Q34,50 22,-6Z" fill="{gown}"/>'
                f'<g transform="translate(0,104) rotate({e:.1f})"><path d="M-30,0 Q-38,50 -26,100 L26,100 Q38,50 30,0Z" fill="{gown}"/>'
                f'<circle cx="0" cy="106" r="17" fill="#d8e2ea"/><path d="M-8,118 l-4,22 M2,122 l0,24 M12,118 l5,20" stroke-width="5" fill="none"/></g></g>')

    o += arm(al, el, -1) + arm(ar, er, 1)
    o += f'<g transform="translate(0,-350) rotate({lean:.1f})"><rect x="-14" y="-6" width="28" height="30" fill="#d8e2ea"/>'
    o += f'<g transform="translate(0,-48) rotate({hr:.1f})">'
    o += f'<path d="M-62,10 Q-70,-70 0,-76 Q70,-70 62,10 Q40,-34 0,-30 Q-40,-34 -62,10Z" fill="{hair}"/>'
    o += '<ellipse cx="0" cy="0" rx="48" ry="58" fill="#dde6ee"/>'
    o += f'<path d="M-52,-18 Q-50,-70 0,-70 Q50,-70 52,-18 Q30,-52 0,-44 Q-30,-52 -52,-18Z" fill="{hair}" stroke="none"/>'
    o += f'<path d="M-50,-20 Q-62,40 -56,100 L-40,100 Q-38,40 -34,-4Z M50,-20 Q62,40 56,100 L40,100 Q38,40 34,-4Z" fill="{hair}"/>'
    for ex in (-19, 21):
        o += (f'<ellipse cx="{ex}" cy="-6" rx="13" ry="{15 * blink:.1f}" fill="#0d0f15" stroke-width="3"/>'
              f'<circle cx="{ex + lx * 3:.1f}" cy="{-6 + ly * 2:.1f}" r="4.5" fill="{eyec}" stroke="none"/>')
    o += '<path d="M-34,-24 L-8,-16 M12,-16 L38,-26" fill="none" stroke-width="5"/>'
    for k, ex in enumerate((-19, 21)):
        ty = ((t * 1.1 + k * .5) % 1.0)
        o += f'<ellipse cx="{ex}" cy="{14 + ty * 64:.0f}" rx="5" ry="8" fill="#9fe8ff" stroke="none" opacity="{1 - ty:.2f}"/>'
    o += f'<ellipse cx="1" cy="30" rx="{10 + 8 * mouth:.1f}" ry="{6 + 22 * mouth:.1f}" fill="#1a0c12" stroke-width="4"/>'
    o += '</g></g>'
    return o + '</g>'


# ---------------------------------------------------------------- Bear Lake Monster rig (swimming serpent, horse-like head with ears)
def bearlake(x, y, s=1.0, t=0.0, mode="swim", flip=False, look=(0.0, 0.0), alpha=1.0, k=None, col="#5c6e4a", col2="#93a272", eyec="#ffe27a"):
    """Rigged, animated lake serpent. (x, y) = waterline where the neck rises; head on the right, humps trail to the left (flip=True mirrors).
    mode: swim (neck raised, humps rolling) | rise (neck high, mouth opening, roars) | dive (head low, only eyes and ears above the water).
    k overrides the neck height 0..1. Draw a water layer in fg over the lower part."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    rise = {"swim": .55, "rise": 1.0, "dive": .12}.get(mode, .55) if k is None else k
    mouth = (.3 + .7 * abs(sn(t * 2.6))) if mode == "rise" else (.12 + .1 * sn(t * 3))
    H = 120 + 380 * rise
    hx, hy = 70 + sn(t * .9) * 30 + 70 * rise, -H + sn(t * 1.7) * 12
    c1 = (-90 + sn(t * 1.2) * 40, -H * .45)
    c2 = (hx - 120 + sn(t * 1.5 + 1) * 30, -H * .8)
    blink = .1 if (t % 3.3) < .12 else 1.0
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s},{s})" {OUT}>'
    # trailing humps and tail
    for i in range(3):
        cx = -300 - i * 300
        h = (150 - i * 30) * (.62 + .38 * sn(t * 2.1 - i * 1.4))
        w = 170 - i * 20
        o += f'<path d="M{cx - w},6 Q{cx - w * .5:.0f},{-h * 1.9:.0f} {cx},{-h * 1.9:.0f} Q{cx + w * .6:.0f},{-h * 1.9:.0f} {cx + w},6Z" fill="{col}"/>'
        o += f'<path d="M{cx - w * .5:.0f},{-h * 1.2:.0f} q{w * .5:.0f},-20 {w:.0f},0" fill="none" stroke="{col2}" stroke-width="10" stroke-linecap="round"/>'
    tl = sn(t * 2.1 - 4.2) * 30
    o += f'<path d="M-1000,6 Q-1180,{-30 + tl:.0f} -1380,{-110 + tl * 2:.0f} Q-1200,{-8 + tl:.0f} -950,6Z" fill="{col}"/>'
    o += f'<path d="M-170,8 Q-150,-170 -20,-190 Q70,-170 90,8Z" fill="{col}"/>'
    nk = f'M-30,0 C{c1[0]:.0f},{c1[1]:.0f} {c2[0]:.0f},{c2[1]:.0f} {hx:.0f},{hy + 30:.0f}'
    o += f'<path d="{nk}" fill="none" stroke="#0d0f15" stroke-width="86" stroke-linecap="round"/><path d="{nk}" fill="none" stroke="{col}" stroke-width="74" stroke-linecap="round"/>'
    o += f'<path d="{nk}" fill="none" stroke="{col2}" stroke-width="22" stroke-linecap="round" opacity=".7" transform="translate(16,0)"/>'
    hr = sn(t * 1.3) * 5 - 6 * rise + lx * 6
    o += f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({hr:.1f})">'
    o += (f'<path d="M-40,-34 L-70,-112 L-4,-52Z" fill="{col}"/><path d="M-4,-44 L-14,-122 L38,-46Z" fill="{col}"/>'
          f'<path d="M-40,-44 L-58,-92 L-24,-54Z" fill="#c88a78" stroke="none"/><path d="M-6,-52 L-12,-104 L22,-54Z" fill="#c88a78" stroke="none"/>')
    o += f'<g transform="translate(-8,22) rotate({mouth * 34:.1f})"><path d="M-6,0 Q50,22 100,6 Q84,44 -2,38Z" fill="{col}"/>'
    o += '<path d="M60,12 l6,16 l8,-16 M26,14 l4,12 l7,-12" fill="#f4f0e0" stroke-width="3"/></g>'
    o += f'<path d="M-52,-34 Q10,-62 96,-24 Q124,2 100,24 Q30,10 -8,26 Q-56,20 -52,-34Z" fill="{col}"/>'
    o += '<path d="M60,-20 l8,-4 M52,-6 l8,-4" stroke-width="3" fill="none"/><circle cx="96" cy="-6" r="6" fill="#0d0f15" stroke="none"/>'
    o += (f'<ellipse cx="14" cy="-20" rx="15" ry="{15 * blink:.1f}" fill="{eyec}" stroke-width="4"/><circle cx="{17 + lx * 3:.1f}" cy="{-20 + ly * 2:.1f}" r="5.5" fill="#0d0f15" stroke="none"/>')
    o += '<path d="M-6,-40 L28,-34" fill="none" stroke-width="6"/>'
    o += '</g>'
    # wake ripples
    for r in range(3):
        u = ((t * .6 + r / 3) % 1.0)
        o += f'<ellipse cx="-20" cy="6" rx="{80 + u * 220:.0f}" ry="{14 + u * 34:.0f}" fill="none" stroke="#bfe0f0" stroke-width="5" opacity="{(1 - u) * .6:.2f}"/>'
    return o + '</g>'


def furcoat(x, y, s=1.0, col="#6a4a34"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-170,0 Q-190,-60 -110,-80 Q-60,-120 0,-90 Q80,-130 130,-70 Q200,-50 170,0 Q60,24 -170,0Z" fill="{col}"/>'
            f'<path d="M-100,-20 l16,-30 M-20,-30 l10,-36 M60,-24 l18,-34 M120,-14 l16,-24" stroke="#3a2a1e" stroke-width="5" fill="none"/></g>')


def reeds(y, seed=1, n=16, col="#1c2a24", x0=0, x1=1350):
    r = random.Random(seed); g = f'<g fill="none" stroke="{col}" stroke-linecap="round">'
    for _ in range(n):
        px = r.randint(x0, x1); h = r.randint(180, 420); bend = r.randint(-60, 60)
        g += f'<path d="M{px},{y} Q{px + bend // 2},{y - h * .6:.0f} {px + bend},{y - h}" stroke-width="{r.randint(7, 12)}"/>'
        if r.random() < .5:
            g += f'<path d="M{px + bend},{y - h} l0,-60" stroke-width="18"/>'
    return g + '</g>'


def lakewater(y, col="#14283e", col2="#1e3c58", seed=3):
    """Opaque water body from y down, with a wavy top edge; put in mid/fg."""
    r = random.Random(seed); d = f'M-20,{y} '
    for i in range(0, 15):
        d += f'Q{i * 100 + 30},{y + r.randint(-16, 16)} {i * 100 + 80},{y} '
    d += 'L1370,2420 L-20,2420Z'
    s = f'<path d="{d}" fill="{col}" {OUT}/>'
    for i in range(10):
        yy = y + 70 + i * 90
        s += f'<path d="M{r.randint(0, 600)},{yy} q60,-14 120,0 t120,0" fill="none" stroke="{col2}" stroke-width="5" opacity=".8"/>'
    return s


def fachwerk(x, y, s=1.0, lit="#f3c555", wall="#cdbf9a", beam="#3a2a1e", roof="#4a2c2c"):
    """Half-timbered gabled German inn, centred on x, base at y (~620 tall incl. roof)."""
    g = f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-230" y="-380" width="460" height="380" fill="{wall}"/>'
    g += f'<path d="M-270,-370 L0,-620 L270,-370Z" fill="{roof}"/><path d="M-200,-376 L0,-566 L200,-376Z" fill="{wall}"/>'
    g += f'<path d="M-230,-190 H230 M-76,-380 V0 M76,-380 V0 M-230,-380 L-76,-190 M230,-380 L76,-190 M0,-566 V-380" stroke="{beam}" stroke-width="14" fill="none"/>'
    for wx in (-170, 100):
        g += f'<rect x="{wx}" y="-340" width="70" height="90" fill="{lit}"/><path d="M{wx + 35},-340 v90 M{wx},-295 h70" stroke="{beam}" stroke-width="5" fill="none"/>'
        g += f'<rect x="{wx}" y="-150" width="70" height="90" fill="{lit}"/><path d="M{wx + 35},-150 v90 M{wx},-105 h70" stroke="{beam}" stroke-width="5" fill="none"/>'
    g += f'<rect x="-34" y="-150" width="68" height="150" rx="6" fill="#4a3322"/><circle cx="-14" cy="-70" r="6" fill="#e8c04a" stroke="none"/>'
    g += f'<rect x="-30" y="-440" width="60" height="50" fill="{lit}"/><path d="M-30,-415 h60 M0,-440 v50" stroke="{beam}" stroke-width="5"/>'
    return g + '</g>'


# ---------------------------------------------------------------- Leshy rig (Slavic forest spirit, backwards shoes, no shadow)
def leshy(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), alpha=1.0, k=1.0, bark="#3d4a2c", moss="#6f8a45", beard="#8fb060", eyec="#b4ff7a", peek=1.0):
    """Rigged, animated Leshy, ~470 tall at k=1, feet at (x, y), faces the camera. Shoes are on the wrong feet (toes point inward/back); he casts no shadow.
    mode: stand (breathes, sways, looks around) | walk (slow stride) | loom (k grows, arms spread wide, grinning) | beckon (one arm curls 'come here') | laugh (shakes, mouth wide).
    k scales the whole figure (e.g. 2.2 = pine-tall)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    la = ra = 0.0
    al, el = 12 + sn(t * 1.3) * 4, -14.0
    ar, er = -12 - sn(t * 1.3) * 4, 14.0
    bob = sn(t * 1.5) * 4
    hr = sn(t * 1.0) * 4 + lx * 6
    mouth = .15
    lean = sn(t * .8) * 2
    if mode == "walk":
        ph = t * 3.6
        la, ra = sn(ph) * 22, -sn(ph) * 22
        al, ar = -sn(ph) * 24 + 8, sn(ph) * 24 - 8
        bob = abs(sn(ph)) * 8
        lean = 4
    elif mode == "loom":
        al, el = 118 + sn(t * 1.4) * 10, -22 + sn(t * 2) * 8
        ar, er = -118 - sn(t * 1.4 + 1) * 10, 22 - sn(t * 2) * 8
        mouth = .6 + .3 * abs(sn(t * 2.2)); hr = sn(t * .8) * 5; bob += sn(t * 5) * 3
    elif mode == "beckon":
        u = sn(t * 4.2)
        al, el = 100 + sn(t * 1.1) * 4, 30 + 55 * u
        mouth = .4 + .2 * abs(sn(t * 1.6))
    elif mode == "laugh":
        al, el = 40 + sn(t * 9) * 10, -30
        ar, er = -40 - sn(t * 9 + 1) * 10, 30
        mouth = .7 + .3 * abs(sn(t * 9)); bob += sn(t * 9) * 5; hr = sn(t * 9) * 5
    blink = .1 if (t % 3.7) < .12 else 1.0
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y}) scale({f * s * k},{s * k})" {OUT}>'

    def leg(sg, a):
        # sg=-1 left leg, +1 right leg; toe points toward the centre-back (wrong way round)
        toe = -sg
        return (f'<g transform="translate({sg * 36},{-190 + bob:.1f}) rotate({a:.1f})">'
                f'<path d="M-24,0 L-20,150 L20,150 L24,0Z" fill="{bark}"/>'
                f'<path d="M-20,150 L-24,176 L{toe * 70},180 L{toe * 76},152 L20,150Z" fill="#8a3a2a"/>'
                f'<path d="M{toe * 20},160 L{toe * 28},176 M{toe * 40},158 L{toe * 46},178" stroke-width="4" fill="none"/></g>')

    o += leg(-1, la) + leg(1, ra)
    o += (f'<g transform="translate({lean:.1f},{bob:.1f})">')
    # shaggy coat
    pts = [(-92, -400), (-110, -300), (-100, -220), (-112, -170)]
    fr = "".join(f"L{-112 + i * 28 + sn(t * 2 + i) * 4:.0f},{-170 + (24 if i % 2 else 0)} " for i in range(9))
    o += (f'<path d="M-72,-410 Q-120,-300 -112,-176 {fr} L112,-176 Q124,-300 72,-410 Q0,-440 -72,-410Z" fill="{bark}"/>')
    o += f'<path d="M-76,-340 q20,-30 44,-8 M40,-300 q24,-26 46,0 M-60,-240 q14,-24 36,-4" fill="none" stroke="{moss}" stroke-width="12" stroke-linecap="round"/>'
    o += '<path d="M-100,-250 L100,-250" stroke="#8a2f2f" stroke-width="22" fill="none"/>'

    def arm(a, e, sg):
        return (f'<g transform="translate({sg * 82},-380) rotate({a:.1f})"><path d="M-20,0 L-16,96 L16,96 L20,0Z" fill="{bark}"/>'
                f'<g transform="translate(0,94) rotate({e:.1f})"><path d="M-17,0 L-14,92 L14,92 L17,0Z" fill="{bark}"/>'
                f'<path d="M-14,92 q-10,24 -4,40 M0,92 q2,28 0,46 M14,92 q10,22 6,38" fill="none" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M-14,92 q-10,24 -4,40 M0,92 q2,28 0,46 M14,92 q10,22 6,38" fill="none" stroke="{moss}" stroke-width="4" stroke-linecap="round"/></g></g>')

    o += arm(al, el, -1) + arm(ar, er, 1)
    # beard to the chest
    o += (f'<path d="M-70,-440 Q-96,-340 -50,-290 Q-20,-250 0,-270 Q20,-250 50,-290 Q96,-340 70,-440Z" fill="{beard}"/>'
          f'<path d="M-40,-380 q10,40 4,70 M0,-360 q4,40 0,80 M40,-380 q-10,40 -4,70" stroke-width="4" fill="none" opacity=".6"/>')
    # head
    o += f'<g transform="translate(0,-470) rotate({hr:.1f})">'
    o += (f'<path d="M-52,-30 L-96,-68 L-66,-6Z M52,-30 L96,-68 L66,-6Z" fill="#8aa070"/>'
          f'<path d="M-30,-62 L-50,-130 L-18,-80 M30,-62 L52,-130 L18,-80" fill="none" stroke="#4a3a22" stroke-width="9" stroke-linecap="round"/>'
          f'<path d="M-50,-124 q-20,-6 -26,8 q16,8 26,-8 M52,-124 q20,-6 26,8 q-16,8 -26,-8" fill="{moss}" stroke-width="4"/>')
    o += '<ellipse cx="0" cy="0" rx="62" ry="68" fill="#a8bd8c"/>'
    o += f'<path d="M-62,-10 Q-64,-70 0,-76 Q64,-70 62,-10 Q40,-40 0,-34 Q-40,-40 -62,-10Z" fill="{moss}" stroke-width="4"/>'
    for sg, c in ((-1, eyec), (1, "#8fd8ff")):
        o += (f'<ellipse cx="{sg * 26}" cy="-6" rx="17" ry="{15 * blink:.1f}" fill="#10140c" stroke-width="4"/>'
              f'<circle cx="{sg * 26 + lx * 4:.1f}" cy="{-6 + ly * 3:.1f}" r="7" fill="{c}" stroke="none"/>')
    o += '<path d="M-48,-26 L-10,-14 M10,-14 L48,-26" stroke-width="8" fill="none" stroke-linecap="round"/>'
    o += '<path d="M-6,0 Q-16,24 0,28 Q16,24 6,0" fill="#8aa070" stroke-width="4"/>'
    o += (f'<path d="M-30,38 Q0,{44 + 30 * mouth:.0f} 30,38 Q0,{40 + 4 * mouth:.0f} -30,38Z" fill="#1a0c10" stroke-width="4"/>'
          f'<path d="M-14,40 l4,{6 + 10 * mouth:.0f} l5,-{6 + 10 * mouth:.0f} M8,40 l4,{6 + 10 * mouth:.0f} l5,-{6 + 10 * mouth:.0f}" fill="#f2efd6" stroke-width="2"/>')
    o += '</g></g></g>'
    return o


# ---------------------------------------------------------------- Piltdown skull rig (the forged "missing link")
def piltdown(x, y, s=1.0, t=0.0, mode="show", flip=False, look=(0.0, 0.0), alpha=1.0, bone="#b89a64", bone2="#8c7040", fur="#c8641e"):
    """Rigged, animated skull + jaw, ~300 wide, centre of the skull at (x, y). Eyes in the sockets move and blink.
    mode: show (hovers, bobs, looks around) | slip (jaw loosens, drifts sideways and rattles, skull looks worried) | grin (jaw is an orange ape jaw: chatters and grins, orange fur tufts)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    bob = sn(t * 1.3) * 10
    rot = sn(t * .9) * 4 + lx * 4
    jy, jx, jr = 0.0, 0.0, 0.0
    ape = False
    if mode == "slip":
        u = .5 + .5 * sn(t * 1.6)
        jy, jx, jr = 18 + 26 * u, 40 * sn(t * .8), sn(t * 9) * 5 * u
    elif mode == "grin":
        ape = True
        jy = 14 + 22 * abs(sn(t * 5)); jr = sn(t * 5) * 2
    blink = .15 if (t % 3.2) < .12 else 1.0
    jc = fur if ape else bone
    o = f'<g opacity="{alpha:.2f}" transform="translate({x},{y + bob:.1f}) scale({f * s},{s}) rotate({rot:.1f})" {OUT}>'
    # jaw (behind, drawn first so cranium overlaps)
    o += f'<g transform="translate({jx:.1f},{jy:.1f}) rotate({jr:.1f},0,110)">'
    o += (f'<path d="M-96,86 Q-110,150 -60,176 Q0,196 70,176 Q124,150 108,92 Q60,120 0,118 Q-50,120 -96,86Z" fill="{jc}"/>')
    tc = "#f4f0e0"
    o += ''.join(f'<path d="M{-70 + i * 28},112 l8,-{18 + (12 if i in (0, 5) else 0)} l8,{18 + (12 if i in (0, 5) else 0)}Z" fill="{tc}" stroke-width="3"/>' for i in range(6))
    if ape:
        o += f'<path d="M-70,160 q20,18 40,6 M20,170 q24,12 46,-8" stroke="#8a3a10" stroke-width="6" fill="none" stroke-linecap="round"/>'
    o += '</g>'
    # cranium
    o += f'<path d="M-130,40 Q-150,-110 -10,-150 Q150,-140 140,0 Q130,70 90,100 Q40,90 0,96 Q-60,90 -100,100 Q-130,90 -130,40Z" fill="{bone}"/>'
    o += f'<path d="M-90,-90 q40,-40 100,-40 M-120,-20 q4,-40 24,-60" fill="none" stroke="{bone2}" stroke-width="8" stroke-linecap="round"/>'
    o += f'<path d="M20,-120 q30,40 10,70 M-20,-100 l18,30 l-10,20" fill="none" stroke="{bone2}" stroke-width="5"/>'
    if ape:
        o += f'<path d="M-110,-40 q-20,-30 -4,-56 M-60,-136 q-6,-28 14,-40 M60,-140 q10,-26 30,-30" fill="none" stroke="{fur}" stroke-width="10" stroke-linecap="round"/>'
    for sg in (-1, 1):
        ex = sg * 50 + 10
        o += (f'<ellipse cx="{ex}" cy="10" rx="34" ry="{36 * blink:.1f}" fill="#14100a"/>'
              f'<circle cx="{ex + lx * 8:.1f}" cy="{10 + ly * 6:.1f}" r="9" fill="#ffe9a8" stroke="none"/>')
    o += '<path d="M-14,56 l14,-26 l16,26 q-14,14 -30,0Z" fill="#14100a" stroke-width="4"/>'
    worry = "M-90,-34 L-20,-24 M40,-24 L110,-40" if mode != "grin" else "M-90,-30 L-20,-40 M40,-40 L110,-26"
    o += f'<path d="{worry}" fill="none" stroke-width="8" stroke-linecap="round"/>'
    return o + '</g>'


# ---------------------------------------------------------------- 149 Ozark Howler / 150 Lustig / 151 Churel
def howler(x, y, s=1.0, t=0.0, mode="walk", flip=False, look=(0.0, 0.0), alpha=1.0, fur="#3a3128", fur2="#6b5a46", eyec="#ff3b2a"):
    """Rigged, animated Ozark Howler (shaggy bear-bodied beast with bull horns and glowing red eyes), faces RIGHT, paws at (x, y).
    mode: walk | prowl (low head, slow stalk) | howl (rears up, head back, mouth open) | face (head only, centred at x, y)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    howl, prowl = mode == "howl", mode == "prowl"
    blink = .1 if (t % 3.9) < .12 else 1.0
    mo = (.55 + .45 * sn(t * 2.3)) if howl else (.08 if mode == "face" else 0.0)

    def head(rot=0.0):
        h = f'<g transform="rotate({rot + sn(t * 1.1) * 3:.1f})">'
        for d in (-1, 1):
            h += f'<path d="M{d * 64},-66 Q{d * 160},-70 {d * 148},-214 Q{d * 118},-140 {d * 44},-104Z" fill="#d9d0b8"/>'
            h += f'<path d="M{d * 78},-80 Q{d * 118},-90 {d * 132},-150" fill="none" stroke="#a89c80" stroke-width="5"/>'
            h += f'<path d="M{d * 70},-70 L{d * 100},-124 L{d * 36},-100Z" fill="{fur}"/>'
        h += (f'<path d="M-96,-10 Q-112,-104 0,-108 Q112,-104 96,-10 L120,30 L82,38 L94,68 Q50,104 0,104 Q-50,104 -94,68 L-82,38 L-120,30Z" fill="{fur}"/>'
              f'<path d="M-30,-104 L-18,-60 M0,-108 V-56 M30,-104 L18,-60" stroke="{fur2}" stroke-width="7" fill="none"/>')
        ey = 20 if howl else 28
        for ex in (-44, 44):
            h += (f'<circle cx="{ex}" cy="-18" r="52" fill="{eyec}" opacity=".28" stroke="none"/>'
                  f'<ellipse cx="{ex}" cy="-18" rx="25" ry="{ey * blink:.1f}" fill="{eyec}"/>'
                  f'<ellipse cx="{ex + lx * 8:.1f}" cy="{-18 + ly * 6:.1f}" rx="5" ry="{ey * .85 * blink:.1f}" fill="#160604" stroke="none"/>')
        h += f'<ellipse cx="0" cy="44" rx="54" ry="42" fill="{fur2}" stroke="none"/><path d="M-20,20 L20,20 L0,40Z" fill="#14100c" stroke-width="4"/>'
        if mo > .12:
            h += (f'<path d="M-44,50 Q0,40 44,50 Q34,{60 + 70 * mo:.0f} 0,{64 + 76 * mo:.0f} Q-34,{60 + 70 * mo:.0f} -44,50Z" fill="#3a0a10"/>'
                  '<path d="M-34,52 l5,22 l9,-20 M34,52 l-5,22 l-9,-20" fill="#f4f0e0" stroke-width="3"/>')
        else:
            h += '<path d="M0,40 v10 M0,50 q-14,14 -34,4 M0,50 q14,14 34,4" fill="none" stroke-width="5"/><path d="M-26,62 l4,16 l8,-14 M26,62 l-4,16 l-8,-14" fill="#f4f0e0" stroke-width="3"/>'
        return h + '</g>'

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} opacity="{alpha}">'
    if mode == "face":
        return o + f'<g transform="translate(0,{sn(t * 1.5) * 5:.1f})">{head()}</g></g>'
    ph = t * (2.4 if prowl else 3.6)
    amp = 12 if prowl else 18

    def leg(px, off, c):
        a = sn(ph + off) * (4 if howl else amp)
        k = max(0, sn(ph + off + 1.6)) * (2 if howl else 20)
        return (f'<g transform="translate({px},-150) rotate({a:.1f})"><path d="M-34,-10 L-24,84 L24,84 L34,-10Z" fill="{c}"/>'
                f'<g transform="translate(0,80) rotate({k:.1f})"><path d="M-24,-2 L-20,62 Q-32,70 -34,76 L38,76 Q34,64 20,62 L24,-2Z" fill="{c}"/>'
                '<path d="M-16,76 v-12 M2,76 v-12 M20,76 v-12" fill="none" stroke-width="3"/></g></g>')

    bob = -abs(sn(ph)) * (3 if prowl else 6) if mode != "howl" else sn(t * 1.6) * 2
    o += f'<g transform="translate(0,{bob:.1f})">'
    o += (f'<path d="M-190,-190 Q-230,-170 -250,-110 Q-216,-130 -196,-150Z" fill="{fur}"/>')  # tail tuft
    o += leg(-130, _m.pi, "#241e18") + leg(100, _m.pi * 1.5, "#241e18")
    rear = -16 if howl else 0
    o += f'<g transform="rotate({rear} -120 -150)">'
    o += (f'<path d="M-200,-200 Q-210,-310 -90,-318 Q40,-350 130,-320 Q210,-290 190,-210 Q120,-120 -20,-136 Q-170,-120 -200,-200Z" fill="{fur}"/>'
          f'<path d="M-170,-290 l14,-40 l18,36 l22,-44 l16,40 l24,-46 l14,42 l26,-40 l12,36 l22,-30" fill="{fur}"/>')
    o += leg(-92, 0, fur) + leg(130, _m.pi * .5, fur)
    hy = -300 + (50 if prowl else 0)
    hx = 196
    hr = -42 if howl else (10 if prowl else 0)
    o += f'<g transform="translate({hx},{hy + sn(ph) * 3:.0f}) scale(.92)">{head(hr)}</g>'
    return o + '</g></g></g>'


def churel(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), true=0.0, alpha=1.0, sari="#7a2448", hair="#0b0b12", skin="#e0c4a8"):
    """Rigged, animated Churel (ghost of South Asian village folklore): a graceful woman in a sari whose FEET POINT BACKWARDS.
    mode: stand | walk (glides, feet backwards) | beckon (arm waves her over) | reach. true=0..1 fades her lovely face into the true one (red eyes, fangs, hair flaring)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    walk = mode == "walk"
    ph = t * 3.6
    bob = (-abs(sn(ph)) * 7) if walk else sn(t * 1.6) * 4
    blink = .1 if (t % 3.4) < .12 else 1.0
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} opacity="{alpha}">'
    # feet: toes point BACK (-x) while she faces +x
    for off, sg in ((0, 1), (_m.pi, -1)):
        lift = max(0, sn(ph + off)) * 18 if walk else 0
        fx = (sn(ph + off) * 34) if walk else sg * 22
        o += (f'<g transform="translate({fx:.1f},{-lift:.1f})"><path d="M-6,-20 Q-70,-24 -86,-4 Q-86,6 -60,6 L20,6 Q34,0 30,-20Z" fill="{skin}"/>'
              '<path d="M-86,-4 Q-90,-10 -80,-14 M-64,6 v-14" fill="none" stroke-width="3"/>'
              '<path d="M-4,-30 H28 V-12 H-4Z" fill="#c8a888" stroke="none"/></g>')
    o += f'<g transform="translate(0,{bob:.1f})">'
    sw = sn(t * 1.3) * 3
    # hair behind
    spread = 1 + .5 * true
    o += (f'<path d="M-62,-420 Q{-120 * spread},-250 {-96 * spread},-60 Q-30,-120 0,-120 Q30,-120 {96 * spread},-60 Q{120 * spread},-250 62,-420Z" fill="{hair}"/>')
    # sari
    o += (f'<path d="M-62,-300 Q-100,-150 -84,-22 L84,-22 Q100,-150 62,-300 Q0,-330 -62,-300Z" fill="{sari}"/>'
          f'<path d="M-62,-300 Q-20,-250 60,-170 L66,-120 Q-10,-190 -70,-250Z" fill="#c8a24a" stroke-width="4"/>'
          f'<path d="M-84,-60 Q-30,-40 0,-52 Q40,-40 84,-60" fill="none" stroke="#c8a24a" stroke-width="7"/>')
    # arms
    if mode == "beckon":
        ar, er = -125 + sn(t * 1.2) * 4, -20 + sn(t * 5) * 34
    elif mode == "reach":
        ar, er = -95, -8
    else:
        ar, er = -6 + sn(t * 1.4) * 3, -10
    o += (f'<g transform="translate(-58,-296) rotate({6 + sw:.1f})"><path d="M-14,0 Q-20,60 -12,110 L14,110 Q20,60 14,0Z" fill="{skin}"/><circle cy="116" r="15" fill="{skin}"/></g>')
    o += (f'<g transform="translate(58,-296) rotate({ar:.1f})"><path d="M-14,0 Q-20,60 -12,100 L14,100 Q20,60 14,0Z" fill="{skin}"/>'
          f'<g transform="translate(0,100) rotate({er:.1f})"><path d="M-12,0 Q-15,40 -10,80 L12,80 Q16,40 12,0Z" fill="{skin}"/><circle cy="86" r="15" fill="{skin}"/></g></g>')
    # head
    o += f'<g transform="translate(0,-352) rotate({sn(t * .9) * 4 + lx * 5:.1f})">'
    o += (f'<path d="M-50,-22 Q-62,-92 0,-96 Q62,-92 50,-22 Q40,50 0,64 Q-40,50 -50,-22Z" fill="{skin}"/>'
          f'<path d="M-52,-30 Q-60,-98 0,-100 Q60,-98 52,-30 Q30,-70 0,-66 Q-30,-70 -52,-30Z" fill="{hair}"/>')
    ec = "#ff2a2a" if true > .5 else "#2a1a14"
    ey = (14 + 8 * true) * blink
    for ex in (-22, 22):
        if true > .5:
            o += f'<circle cx="{ex}" cy="-10" r="26" fill="#ff2a2a" opacity=".3" stroke="none"/>'
        o += f'<ellipse cx="{ex}" cy="-10" rx="11" ry="{ey:.1f}" fill="#f4eee0" stroke-width="3"/><circle cx="{ex + lx * 4:.1f}" cy="{-10 + ly * 3:.1f}" r="{6 + 2 * true:.1f}" fill="{ec}" stroke="none"/>'
    o += '<path d="M-3,0 L-6,16 L3,16" fill="none" stroke-width="3"/>'
    if true > .5:
        o += ('<path d="M-24,30 Q0,22 24,30 Q18,56 0,60 Q-18,56 -24,30Z" fill="#3a0a10"/>'
              '<path d="M-16,32 l4,16 l7,-14 M16,32 l-4,16 l-7,14" fill="#f4f0e0" stroke-width="3"/>')
    else:
        o += '<path d="M-14,32 Q0,42 14,32" fill="none" stroke="#a8404a" stroke-width="5"/>'
    o += '<circle cx="0" cy="-44" r="5" fill="#c8303a" stroke="none"/></g></g></g>'
    return o


def eiffel(x, y, h=1500, col="#2a2c36", lit="#e8c870"):
    """Iron lattice tower, centred on x, base at y, height h."""
    w = h * .38
    g = f'<g transform="translate({x},{y})" {OUT}>'
    g += (f'<path d="M{-w / 2},0 Q{-w * .2},{-h * .35} {-w * .09},{-h * .62} L{-w * .03},{-h} L{w * .03},{-h} L{w * .09},{-h * .62} Q{w * .2},{-h * .35} {w / 2},0 '
          f'L{w * .36},0 Q{w * .16},{-h * .3} 0,{-h * .3} Q{-w * .16},{-h * .3} {-w * .36},0Z" fill="{col}"/>')
    for fy, fw in ((.3, .2), (.62, .1)):
        g += f'<rect x="{-w * fw:.0f}" y="{-h * fy - 20:.0f}" width="{w * fw * 2:.0f}" height="32" fill="{col}"/>'
    for k in range(7):
        yy = -h * (.36 + k * .09)
        ww = w * (.14 - k * .016)
        g += f'<path d="M{-ww:.0f},{yy:.0f} L{ww:.0f},{yy - h * .09:.0f} M{ww:.0f},{yy:.0f} L{-ww:.0f},{yy - h * .09:.0f}" stroke="#14151c" stroke-width="5" fill="none"/>'
    g += f'<circle cx="0" cy="{-h - 14}" r="10" fill="{lit}" stroke="none"/>'
    return g + '</g>'


def parisline(y, col="#1d2234", seed=4, lit="#e8c870", step=210):
    """Row of grey Paris apartment blocks with mansard roofs and lit windows."""
    r = random.Random(seed); g = f'<g {OUT}>'
    x = -60
    while x < 1400:
        h = r.randint(420, 640); w = step - 8
        g += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h + 200}" fill="{col}"/><path d="M{x - 8},{y - h} L{x + 30},{y - h - 70} H{x + w - 30} L{x + w + 8},{y - h}Z" fill="#14182a"/>'
        for wy in range(y - h + 60, y - 40, 110):
            for wx in (x + 34, x + 112):
                on = r.random() < .45
                g += f'<rect x="{wx}" y="{wy}" width="46" height="66" fill="{lit if on else "#101524"}" stroke-width="4"/>'
        x += step
    return g + '</g>'


def gaslamp(x, y, s=1.0, lit="#ffd88a"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-16,0 L-9,-330 H9 L16,0Z" fill="#1a1c24"/><path d="M-30,-330 H30 L38,-400 H-38Z" fill="#232733"/>'
            f'<path d="M-24,-396 H24 L0,-440Z" fill="#14161c"/><rect x="-18" y="-390" width="36" height="52" fill="{lit}" stroke-width="3"/></g>' + glow(x, y - 370 * s, 220 * s, lit, .35))


def cash(x, y, s=1.0, rot=0.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {OUT}><rect x="-60" y="-34" width="120" height="68" rx="4" fill="#8aa876"/>'
            '<rect x="-60" y="-12" width="120" height="14" fill="#b6caa0" stroke="none"/><circle r="14" fill="#6a8a58" stroke-width="4"/></g>')


# ---------------------------------------------------------------- 152 Kuchisake-onna and 154 Beast of Busco rigs
def kuchisake(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), reveal=0.0, alpha=1.0, coat="#c8c0b0", hair="#0b0b12", skin="#e8d8c8", scissors=True, tilt=0.0):
    """Rigged Kuchisake-onna (Japanese urban legend): tall woman in a long coat and white surgical mask, huge scissors.
    Faces +x, feet at (x, y). mode: stand | walk | beckon | reach (arm out). reveal=0..1 lowers the mask and shows a wide, stretched cartoon smile."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    walk = mode == "walk"
    ph = t * 3.4
    bob = (-abs(sn(ph)) * 6) if walk else sn(t * 1.5) * 3
    blink = .1 if (t % 3.7) < .12 else 1.0
    cd, cl, sd, hl = tint(coat, -.3), tint(coat, .3), tint(skin, -.22), tint(hair, .2)
    ND = 'stroke="none"'; FL = f'fill="none" stroke="{tint(coat, -.6)}" stroke-width="3.5"'
    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} opacity="{alpha}"><ellipse cx="4" cy="2" rx="104" ry="15" fill="#000" opacity=".34" {ND}/>'
    for off in (0, _m.pi):
        lift = max(0, sn(ph + off)) * 16 if walk else 0
        fx = (sn(ph + off) * 30) if walk else (18 if off == 0 else -18)
        o += (f'<g transform="translate({fx:.1f},{-lift:.1f})"><path d="M-14,-120 Q-16,-60 -11,-20 L12,-20 Q17,-60 14,-120Z" fill="{sd}"/>'
              f'<path d="M-12,-34 Q-16,-4 -12,4 H34 Q36,-8 14,-16 L12,-34 Q0,-26 -12,-34Z" fill="#14121a"/></g>')
    o += f'<g transform="translate(0,{bob:.1f})">'
    sw = sn(t * 1.3) * 3 + (sn(ph) * 7 if walk else 0)
    # long hair behind the body, ends in strands that swing
    o += (f'<path d="M-52,-440 Q-104,-330 {-88 + sw:.0f},-150 L{-72 + sw:.0f},-176 L{-60 + sw:.0f},-132 L{-40 + sw:.0f},-170 H{40 + sw:.0f} L{58 + sw:.0f},-128 L{70 + sw:.0f},-172 L{88 + sw:.0f},-146 Q104,-330 52,-440Z" fill="{hair}"/>')
    arm_ = (f'<path d="M-20,2 Q-18,-18 0,-18 Q18,-18 20,2 Q22,50 16,92 Q0,112 -16,92 Q-22,50 -20,2Z" fill="{coat}"/><path d="M5,-14 Q10,50 3,103 Q14,98 16,90 Q21,50 18,0Z" fill="{cd}" {ND} opacity=".75"/>')
    fore = (f'<path d="M-16,-4 Q-19,40 -15,76 Q0,84 15,76 Q19,40 16,-4 Q0,-16 -16,-4Z" fill="{coat}"/><path d="M4,-8 Q8,36 3,78 Q12,78 14,74 Q18,40 15,-2Z" fill="{cd}" {ND} opacity=".75"/><path d="M-16,62 Q0,70 16,62" {FL}/>')
    hand = (f'<path d="M-9,74 Q-14,90 -11,104 L-10,126 Q-7,132 -4,126 L-2,130 Q2,136 5,129 L6,122 Q11,126 12,117 L13,98 Q13,84 9,74Z" fill="{skin}" stroke-width="4"/><path d="M-4,102 v20 M4,102 v20" fill="none" stroke="{tint(skin, -.5)}" stroke-width="2.5"/>')
    o += f'<g transform="translate(-50,-312) rotate({7 + sw * .6:.1f})"><g transform="translate(0,92) rotate(-6)">{hand}{fore}</g>{arm_}</g>'
    # trench coat: shoulders, belt, flared hem, folds
    hem = sw * 1.6
    o += (f'<path d="M-46,-338 Q-66,-330 -62,-280 Q-60,-240 -46,-208 Q{-74 + hem:.0f},-130 {-86 + hem:.0f},-62 Q{hem:.0f},-40 {86 + hem:.0f},-62 Q{74 + hem:.0f},-130 46,-208 Q60,-240 62,-280 Q66,-330 46,-338 Q0,-356 -46,-338Z" fill="{coat}"/>'
          f'<path d="M20,-342 Q34,-270 18,-208 Q{44 + hem:.0f},-120 {40 + hem:.0f},-50 Q{70 + hem:.0f},-54 {83 + hem:.0f},-63 Q{72 + hem:.0f},-130 44,-208 Q58,-240 60,-280 Q62,-326 44,-335Z" fill="{cd}" {ND} opacity=".7"/>'
          f'<path d="M-50,-300 Q-54,-266 -44,-232 M{-44 + hem * .5:.0f},-170 Q{-58 + hem:.0f},-120 {-62 + hem:.0f},-84" fill="none" stroke="{cl}" stroke-width="6" opacity=".8"/>'
          f'<path d="M6,-296 L4,-216 M4,-196 Q{6 + hem:.0f},-120 {8 + hem:.0f},-50 M-26,-190 Q{-38 + hem:.0f},-130 {-36 + hem:.0f},-66 M30,-190 Q{44 + hem:.0f},-130 {48 + hem:.0f},-70" {FL}/>'
          + "".join(f'<circle cx="{xx}" cy="{yy}" r="5" fill="{tint(coat, -.6)}" {ND}/>' for xx in (-14, 24) for yy in (-272, -240))
          + f'<path d="M-50,-222 Q0,-208 50,-222 L49,-198 Q0,-184 -49,-198Z" fill="{cd}"/><rect x="-14" y="-218" width="28" height="26" rx="4" fill="#3a3230" stroke-width="4"/><rect x="-6" y="-211" width="12" height="12" fill="{cd}" {ND}/>'
          f'<path d="M-13,-372 V-326 Q0,-312 13,-326 V-372Z" fill="{sd}"/>'
          f'<path d="M-20,-350 L-46,-330 L-30,-286 L4,-304 L-12,-344Z M20,-350 L46,-330 L34,-286 L4,-304 L12,-344Z" fill="{cl}" stroke-width="5"/>')
    if mode == "beckon":
        ar, er = -120 + sn(t * 1.2) * 4, -20 + sn(t * 5) * 34
    elif mode == "reach":
        ar, er = -96, -6
    else:
        ar, er = -8 + sn(t * 1.4) * 3, -14
    sc = ''
    if scissors:
        sc = ('<g transform="translate(0,126) rotate(188)"><path d="M-3,4 L-14,-90 L-4,-150 L4,-90 L5,4Z" fill="#c9ced8" stroke-width="4"/><path d="M3,4 L14,-90 L6,-150 L-2,-90 L-5,4Z" fill="#eef2f8" stroke-width="4"/>'
              '<circle cy="-14" r="5" fill="#6a7080" stroke-width="3"/><ellipse cx="-15" cy="22" rx="13" ry="19" fill="none" stroke="#7a2026" stroke-width="8"/><ellipse cx="15" cy="22" rx="13" ry="19" fill="none" stroke="#7a2026" stroke-width="8"/></g>')
    o += f'<g transform="translate(50,-312) rotate({ar:.1f})"><g transform="translate(0,92) rotate({er:.1f})">{sc}{hand}{fore}</g>{arm_}</g>'
    # head
    o += f'<g transform="translate(0,-366) rotate({sn(t * .9) * 3 + lx * 5 + tilt:.1f}) scale(1.08)">'
    o += (f'<path d="M-46,-40 Q-48,-92 0,-94 Q48,-92 46,-40 Q48,-2 26,22 Q10,38 0,38 Q-10,38 -26,22 Q-48,-2 -46,-40Z" fill="{skin}" stroke-width="5"/>'
          f'<path d="M22,-86 Q38,-30 12,34 Q22,28 28,18 Q46,-4 43,-40 Q44,-70 22,-86Z" fill="{sd}" {ND} opacity=".65"/>')
    for ex in (-20, 20):
        px, py = ex + lx * 5, -24 + ly * 3
        o += f'<ellipse cx="{ex}" cy="-20" rx="17" ry="15" fill="#5a3040" opacity=".38" {ND}/>'                         # sunken eyes
        if blink < .5:
            o += f'<path d="M{ex - 13},-23 Q{ex},-17 {ex + 13},-23" fill="none" stroke-width="4"/>'
        else:
            o += (f'<path d="M{ex - 14},-23 Q{ex},-38 {ex + 14},-25 Q{ex},-12 {ex - 14},-23Z" fill="#f4eee0" stroke-width="3"/>'
                  f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6.6" fill="#7a1a1e" {ND}/><circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="#0a0608" {ND}/><circle cx="{px - 2.4:.1f}" cy="{py - 2.6:.1f}" r="1.8" fill="#fff" {ND}/>'
                  f'<path d="M{ex - 16},-22 Q{ex},-40 {ex + 16},-26" fill="none" stroke-width="5"/>')
    o += f'<path d="M-36,-42 Q-22,-50 -8,-42 M36,-42 Q22,-50 8,-42" fill="none" stroke="{hair}" stroke-width="4"/><path d="M-1,-18 Q-6,-6 -3,-3 Q1,-1 5,-4" fill="none" stroke="{tint(skin, -.5)}" stroke-width="3"/>'
    if reveal > .02:
        r_ = min(1.0, reveal); w = 14 + 24 * r_; up = 8 - 14 * r_; lo = 18 + 12 * r_
        o += f'<path d="M{-w},{up:.0f} Q0,{14 + 2 * r_:.0f} {w},{up:.0f} Q{w * .5:.0f},{lo:.0f} 0,{lo:.0f} Q{-w * .5:.0f},{lo:.0f} {-w},{up:.0f}Z" fill="#3a0a10" stroke="#7a1a22" stroke-width="4"/>'
        for k in range(-3, 4):                                                    # row of teeth along the upper lip
            tx = k * w * .24; ty = 12 - (k / 3) ** 2 * (4 + 8 * r_)
            o += f'<path d="M{tx - w * .11:.1f},{ty:.1f} L{tx:.1f},{ty + 3 + 6 * r_:.1f} L{tx + w * .11:.1f},{ty:.1f}Z" fill="#efe8d6" stroke-width="1.5"/>'
        o += f'<path d="M{-w},{up:.0f} l-5,-6 M{w},{up:.0f} l5,-6" fill="none" stroke="#7a1a22" stroke-width="3.5"/>'
    mk = 1 - reveal
    if mk > .02:
        o += (f'<g transform="translate(0,{(1 - mk) * 46:.1f}) rotate({(1 - mk) * -8:.1f})"><path d="M-40,-8 Q-20,-14 0,-14 Q20,-14 40,-8 Q40,20 24,32 Q10,42 0,42 Q-10,42 -24,32 Q-40,20 -40,-8Z" fill="#eef1f4" stroke-width="4"/>'
              '<path d="M20,-12 Q26,14 10,39 Q18,37 24,31 Q38,20 38,-7Z" fill="#b4bccb" stroke="none" opacity=".8"/>'
              '<path d="M-40,-4 L-47,-22 M40,-4 L47,-22" fill="none" stroke-width="3"/><path d="M-32,4 Q0,10 32,4 M-29,15 Q0,21 29,15 M-22,26 Q0,31 22,26" fill="none" stroke="#a3abba" stroke-width="2.5"/></g>')
    # fringe + side locks in front of the face
    o += (f'<path d="M-50,-8 Q-64,-104 0,-106 Q64,-104 50,-8 Q46,-46 38,-56 L30,-50 L22,-58 L10,-50 L0,-58 L-10,-50 L-20,-58 L-30,-50 L-38,-56 Q-46,-46 -50,-8Z" fill="{hair}" stroke-width="4"/>'
          f'<path d="M-46,-40 Q-60,20 {-48 + sw * .5:.0f},84 Q-38,40 -38,-40Z M46,-40 Q60,20 {48 + sw * .5:.0f},84 Q38,40 38,-40Z" fill="{hair}" stroke-width="4"/>'
          f'<path d="M-38,-80 Q-22,-98 0,-97 M14,-96 Q32,-92 42,-74 M-48,-10 Q-53,20 -48,44" fill="none" stroke="{hl}" stroke-width="4"/>')
    o += '</g></g></g>'
    return o


def busco(x, y, s=1.0, t=0.0, mode="swim", flip=False, look=(0.0, 0.0), alpha=1.0, rise=1.0, shell="#4c5a3a", shell2="#6e7c50", skin="#59634a", eyec="#ffe27a", mouth=0.0):
    """Rigged Beast of Busco (giant snapping turtle, side view, faces +x, shell waterline/feet at (x, y), ~700 wide).
    mode: swim (shell hump + head sticking up, bobbing in water; rise=0..1 how far it is above water) | walk (plods on land, legs move) | face (huge head, centred at x, y)."""
    sn = _m.sin
    f = -1 if flip else 1
    lx, ly = look
    blink = .1 if (t % 4.1) < .14 else 1.0
    mo = max(mouth, .1 + .08 * sn(t * 1.3))

    def head(rot=0.0, sc=1.0):
        h = f'<g transform="rotate({rot + sn(t * 1.0) * 2:.1f}) scale({sc})">'
        h += (f'<path d="M-70,-50 Q-60,-96 10,-92 Q96,-90 130,-30 Q144,0 118,{14 + 40 * mo:.0f} Q50,{30 + 52 * mo:.0f} -50,{40 + 20 * mo:.0f} Q-90,20 -70,-50Z" fill="{skin}"/>'
              f'<path d="M126,-24 Q150,-10 130,{10 + 30 * mo:.0f}" fill="none" stroke-width="5"/>'
              f'<path d="M-60,-30 q40,-30 90,-14 M-40,0 q30,10 70,0" fill="none" stroke="{shell}" stroke-width="5"/>'
              f'<circle cx="52" cy="-46" r="24" fill="{eyec}" opacity=".3" stroke="none"/><ellipse cx="52" cy="-46" rx="13" ry="{13 * blink:.1f}" fill="{eyec}" stroke-width="4"/>'
              f'<ellipse cx="{52 + lx * 5:.1f}" cy="{-46 + ly * 4:.1f}" rx="4" ry="{9 * blink:.1f}" fill="#120a04" stroke="none"/>')
        if mo > .2:
            h += f'<path d="M-30,{36 + 18 * mo:.0f} Q50,{52 + 30 * mo:.0f} 116,{18 + 30 * mo:.0f} Q60,{40 + 24 * mo:.0f} -30,{36 + 18 * mo:.0f}Z" fill="#3a0a10" stroke-width="4"/>'
        return h + '</g>'

    o = f'<g transform="translate({x},{y}) scale({f * s},{s})" {OUT} opacity="{alpha}">'
    if mode == "face":
        return o + f'<g transform="translate(0,{sn(t * 1.4) * 5:.1f}) scale(1.0)">{head(0, 2.4)}</g></g>'
    walk = mode == "walk"
    ph = t * 2.2
    if walk:
        bob = -abs(sn(ph)) * 5
        for px, off in ((-190, 0), (150, _m.pi)):
            a = sn(ph + off) * 18
            o += f'<g transform="translate({px},-80) rotate({a:.1f})"><path d="M-44,-30 Q-60,50 -50,84 L50,84 Q58,50 44,-30Z" fill="{skin}"/><path d="M-34,84 v-14 M0,84 v-14 M34,84 v-14" fill="none" stroke-width="4"/></g>'
        o += f'<g transform="translate(0,{bob:.1f})">'
        o += f'<path d="M-330,-110 Q-390,-100 -380,-60 Q-330,-70 -300,-100Z" fill="{skin}"/><path d="M-340,-104 l-20,-34 l30,10 l8,-36 l16,36" fill="{shell}"/>'
        for px, off in ((-120, _m.pi), (230, 0)):
            a = sn(ph + off) * 18
            o += f'<g transform="translate({px},-80) rotate({a:.1f})"><path d="M-44,-30 Q-60,50 -50,84 L50,84 Q58,50 44,-30Z" fill="{skin}"/><path d="M-34,84 v-14 M0,84 v-14 M34,84 v-14" fill="none" stroke-width="4"/></g>'
        o += (f'<path d="M-340,-80 Q-340,-380 -20,-400 Q300,-390 330,-110 Q330,-60 270,-60 L-290,-60 Q-340,-60 -340,-80Z" fill="{shell}"/>'
              f'<path d="M-250,-330 Q-80,-360 -40,-190 Q-170,-170 -300,-200Z M-20,-380 Q140,-350 130,-200 Q40,-170 -30,-190Z M160,-340 Q280,-300 290,-160 Q210,-180 140,-200Z" fill="{shell2}" stroke-width="4"/>')
        hy = -170 + sn(ph * .5) * 6
        o += f'<g transform="translate(330,{hy:.0f}) scale(.62)">{head(-6 + sn(ph) * 5)}</g></g></g>'
        return o
    # swimming in water: only shell top + head visible; draw ripples around
    bobw = sn(t * 1.3) * 5
    r = rise
    o += f'<g transform="translate(0,{bobw:.1f})">'
    o += (f'<path d="M-330,{60 - 170 * r + 170:.0f} Q-300,{-300 * r:.0f} -20,{-330 * r:.0f} Q280,{-300 * r:.0f} 330,{60:.0f}Z" fill="{shell}"/>'
          f'<path d="M-200,{-230 * r:.0f} Q-60,{-300 * r:.0f} 40,{-240 * r:.0f} Q-40,{-180 * r:.0f} -190,{-170 * r:.0f}Z M80,{-250 * r:.0f} Q190,{-240 * r:.0f} 230,{-160 * r:.0f} Q150,{-140 * r:.0f} 70,{-170 * r:.0f}Z" fill="{shell2}" stroke-width="4"/>')
    if r > .3:
        o += f'<g transform="translate(330,{-60 - 140 * r:.0f}) scale(.62)">{head(-10 + sn(t * .8) * 6)}</g>'
    o += '</g>'
    o += (f'<path d="M-420,16 q60,-16 120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0" fill="none" stroke="#bcd4e8" stroke-width="6" opacity="{.5 + .3 * sn(t * 2):.2f}"/>')
    return o + '</g>'


# Second-generation creature rigs (same names and signatures) replace the older ones above.
from beasts import *
