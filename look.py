"""Picture engine for make_short.py: camera, light, shading, bloom, grading and captions.

Works on the same SCENES format (layers bg / mid / glow / fg + actor). Everything here is automatic, so every rig profits:
- characters are drawn straight in screen space, so close-ups stay razor sharp
- form shading + rim light computed from the silhouette of mid / actor / fg
- the scene's `glow` layer really lights the characters and the ground
- depth of field on the background in close-ups, bloom, colour grade, soft dust, handheld drift
- captions: 1-3 words at a time below the middle, spoken word highlighted
"""
import os, re
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

try:
    import numba                            # optional: same picture, about twice as fast
    _fast = numba.njit(fastmath=True, cache=True, nogil=True)
except Exception:
    numba = None
    _fast = lambda f: f

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
CW, CH = 1350, 2400
SS = 1.5                                    # static layers are drawn 1.5x bigger than the canvas (sharp when zoomed in)
CAP_Y = 0.70                                # caption height: under the faces, above TikTok's own buttons and text
CAP_FONT = f"{HERE}/fonts/InterDisplay-Black.otf"
DEPTH = {"bg": 0.25, "mid": 0.6, "glow": 0.6, "fg": 1.0}
SVG = (f'<svg id="s" xmlns="http://www.w3.org/2000/svg" width="{{w}}" height="{{h}}" viewBox="0 0 {CW} {CH}" '
       'stroke-linejoin="round" stroke-linecap="round" font-family="DejaVu Sans">{body}</svg>')
PAGE = '<html><body style="margin:0;background:transparent;overflow:hidden">{}</body></html>'


def actor_box(actor):
    """The story's box with some extra room: figures are a bit taller than when the older stories were written."""
    x0, y0, x1, y1 = actor["box"]
    return max(0, x0 - 50), max(0, y0 - 300), min(CW, x1 + 50), y1


# ---------------- per-pixel loops (only used when numba is there; the numpy versions stand next to every call) ----------------
@_fast
def _k_over(dst, src, lr, use_lit, halo, use_halo):
    for y in range(dst.shape[0]):
        for x in range(dst.shape[1]):
            q = 1 - src[y, x, 3]
            if use_halo: q *= 1 - np.float32(.30) * halo[y, x]
            if use_lit:
                dst[y, x, 0] = dst[y, x, 0] * q + src[y, x, 0] * lr[y, x, 0]
                dst[y, x, 1] = dst[y, x, 1] * q + src[y, x, 1] * lr[y, x, 1]
                dst[y, x, 2] = dst[y, x, 2] * q + src[y, x, 2] * lr[y, x, 2]
            else:
                for c in range(3): dst[y, x, c] = dst[y, x, c] * q + src[y, x, c]


@_fast
def _k_glow(dst, g):
    for y in range(dst.shape[0]):
        for x in range(dst.shape[1]):
            q = 1 - g[y, x, 3] * np.float32(.6)
            for c in range(3): dst[y, x, c] = dst[y, x, c] * q + g[y, x, c] * np.float32(.85)


@_fast
def _k_shade(img, a, d1, d2, rim, c0, c1, c2, amount):
    dk, lt, r = np.float32(.55 * amount), np.float32(.18 * amount), np.float32(.75 * amount)
    for y in range(img.shape[0]):
        for x in range(img.shape[1]):
            if img[y, x, 3] == 0: continue
            d = d1[y, x] - d2[y, x]
            m = 1 - dk * d if d > 0 else 1 - lt * d
            e = rim[y, x] * a[y, x] * r
            img[y, x, 0] = img[y, x, 0] * m + e * c0
            img[y, x, 1] = img[y, x, 1] * m + e * c1
            img[y, x, 2] = img[y, x, 2] * m + e * c2


@_fast
def _k_grade1(img, bloom, k, vig):
    for y in range(img.shape[0]):
        for x in range(img.shape[1]):
            for c in range(3): img[y, x, c] = min(max((img[y, x, c] + bloom[y, x, c] * k) * vig[y, x, 0], np.float32(0)), np.float32(1))


@_fast
def _k_grade2(img, grain, f, out):
    sc = (np.float32(.022), np.float32(.008), np.float32(-.006)); hc = (np.float32(-.03), np.float32(.006), np.float32(.02))
    one, zero = np.float32(1), np.float32(0)
    for y in range(img.shape[0]):
        for x in range(img.shape[1]):
            g = np.float32(.114) * img[y, x, 0] + np.float32(.587) * img[y, x, 1] + np.float32(.299) * img[y, x, 2]
            s = min(max(one - g * np.float32(2.2), zero), one); h = min(max(g * np.float32(1.8) - np.float32(.8), zero), one)
            for c in range(3):
                v = g + (img[y, x, c] - g) * np.float32(1.14) + s * sc[c] + h * hc[c]
                v = min(max(v, zero), one)
                v = v * np.float32(.75) + v * v * (3 - 2 * v) * np.float32(.25)
                out[y, x, c] = np.uint8(min(max((v + grain[y, x, 0]) * f, zero), one) * 255)


def _decode(png):
    """PNG -> premultiplied float32 BGRA, colour 0-1."""
    a = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_UNCHANGED)
    if a.shape[2] == 3: a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
    a = a.astype(np.float32) / 255
    a[..., :3] *= a[..., 3:]
    return a


def paper_texture(w, h):
    """Soft painted-paper mottling (multiplier around 1) so flat colour areas do not look like clip art."""
    r = np.random.default_rng(1); m = np.zeros((h, w), np.float32)
    for n, amp in ((9, .055), (40, .045), (220, .03)):
        m += cv2.resize(r.standard_normal((int(n * h / w), n)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * amp
    return np.clip(1 + m, .75, 1.25)[..., None]


def pack(a):
    """Layers are kept as 16-bit whole numbers: half the memory of float32, no visible loss."""
    return (np.clip(a, 0, 1) * 65535 + .5).astype(np.uint16)


def unpack(a):
    return a.astype(np.float32) / 65535


def render_static(scenes):
    """{scene: {layer: premultiplied BGRA at SS scale (see pack), or None when empty}}"""
    from playwright.sync_api import sync_playwright
    out = {}; paper = paper_texture(int(CW * SS), int(CH * SS))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": int(CW * SS), "height": int(CH * SS)})
        for name, layers in scenes.items():
            out[name] = {}
            for L in ("bg", "mid", "glow", "fg"):
                if not layers.get(L): out[name][L] = None; continue
                pg.set_content(PAGE.format(SVG.format(w=int(CW * SS), h=int(CH * SS), body=layers[L])))
                a = _decode(pg.screenshot(omit_background=True))
                if L != "glow": a[..., :3] *= paper
                out[name][L] = pack(a[..., :3] if L == "bg" else a); del a
            act = layers.get("actor")                                # where is the character? (used to keep heads clear of the caption)
            if act:
                x0, y0, x1, y1 = actor_box(act)
                pg.set_content(PAGE.format(SVG.format(w=CW // 5, h=CH // 5, body=act["fn"](1.8, 1.8))))
                al = _decode(pg.screenshot(omit_background=True, clip=dict(x=0, y=0, width=CW // 5, height=CH // 5)))[..., 3]
                al[:max(0, y0 // 5)] = 0
                ys = np.where((al > .6).sum(1) >= 11)[0]                 # at least 55 units wide: loose snow, sparks and notes are not a head
                if len(ys): out[name]["top"], out[name]["height"] = float(ys[0] * 5), float((ys[-1] - ys[0]) * 5)
        b.close()
    return out


class Actor:
    """Draws the animated character for one frame, already in screen space."""
    def __init__(self):
        from playwright.sync_api import sync_playwright
        self.p = sync_playwright().start(); self.b = self.p.chromium.launch()
        self.pg = self.b.new_page(viewport={"width": W, "height": H})
        self.pg.set_content(PAGE.format(SVG.format(w=W, h=H, body="")))

    def draw(self, actor, ts, t, crop):
        ox, oy, cw, ch = crop
        x0, y0, x1, y1 = actor_box(actor); z = W / cw
        sx0, sy0 = max(0, int((x0 - ox) * z)), max(0, int((y0 - oy) * z))
        sx1, sy1 = min(W, int((x1 - ox) * z) + 1), min(H, int((y1 - oy) * z) + 1)
        img = np.zeros((H, W, 4), np.float32)
        if sx1 - sx0 < 2 or sy1 - sy0 < 2: return img
        self.pg.evaluate("([b, s]) => { const e = document.getElementById('s'); e.setAttribute('viewBox', b); e.innerHTML = s; }",
                         [f"{ox:.3f} {oy:.3f} {cw:.3f} {ch:.3f}", actor["fn"](ts, t)])
        png = self.pg.screenshot(clip={"x": sx0, "y": sy0, "width": sx1 - sx0, "height": sy1 - sy0}, omit_background=True)
        img[sy0:sy1, sx0:sx1] = _decode(png)
        return img

    def close(self):
        self.b.close(); self.p.stop()


def crop_layer(a, crop):
    ox, oy, cw, ch = crop; q = a.shape[1] / CW                    # q = pixels per canvas unit (blurred copies are stored smaller)
    M = np.float32([[cw * q / W, 0, ox * q], [0, ch * q / H, oy * q]])
    return unpack(cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE))


def blur(a, s, k=4):
    """Fast big blur: shrink, blur, grow."""
    h, w = a.shape[:2]
    sm = cv2.resize(a, (w // k, h // k), interpolation=cv2.INTER_LINEAR)
    return cv2.resize(cv2.GaussianBlur(sm, (0, 0), max(.6, s / k)), (w, h), interpolation=cv2.INTER_LINEAR)


def _shift(a, dx, dy):
    return cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), a.shape[1::-1], borderMode=cv2.BORDER_REPLICATE)


def shade(img, z, light, rim_col, amount=1.0):
    """Give a flat drawing volume: darker away from the light, thin bright rim on the lit side. light = (x, y) direction."""
    a = np.clip(img[..., 3] * 2 - 1, 0, 1)                        # soft shadows (half transparent) take no part
    lx, ly = light
    soft = blur(a, 26 * z)
    d1, d2 = _shift(soft, lx * 22 * z, ly * 22 * z), _shift(soft, -lx * 22 * z, -ly * 22 * z)
    if numba:
        k = 5.0 * z; rim = cv2.GaussianBlur(cv2.max(cv2.subtract(a, _shift(a, -lx * k, -ly * k)), 0), (0, 0), 1.4 * z)
        _k_shade(img, a, d1, d2, rim, *(np.float32(c) for c in rim_col), amount)
        return img
    d = d1 - d2                                                                                # + = lit edge ... - = shadow edge
    m = 1 - .55 * amount * np.clip(d, 0, 1) + .18 * amount * np.clip(-d, 0, 1)
    img[..., :3] *= m[..., None]
    k = 5.0 * z
    rim = np.clip(a - _shift(a, -lx * k, -ly * k), 0, 1)
    rim = cv2.GaussianBlur(rim, (0, 0), 1.4 * z) * a
    img[..., :3] += rim[..., None] * np.float32(rim_col) * (.75 * amount)
    return img


def soften(a, s):
    """Blurred copy at half size: the out-of-focus version of a layer."""
    return cv2.GaussianBlur(cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), (0, 0), s)


_NO = np.zeros((1, 1, 3), np.float32), np.zeros((1, 1), np.float32)


def over(dst, src, lit=None, halo=None):
    """Put src on dst. lit = light map for src, halo = darkening of dst around src."""
    if numba:
        l = _NO[0] if lit is None else lit
        _k_over(dst, src, l, lit is not None, _NO[1] if halo is None else halo, halo is not None)
        return dst
    if halo is not None: dst *= 1 - .30 * halo[..., None]
    if lit is not None: src[..., :3] *= lit
    dst *= 1 - src[..., 3:]
    dst += src[..., :3]
    return dst


def _curve(x):
    y = x * x * (3 - 2 * x)                                        # gentle S-curve
    return cv2.addWeighted(x, .75, y, .25, 0)


_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.clip(((_xx - W / 2) / (W * .80)) ** 2 + ((_yy - H * .48) / (H * .66)) ** 2, 0, 1)


def make_vig(strength):
    return (1 - strength * _r ** 1.5)[..., None].astype(np.float32)


def grade(img, vig, grain, f):
    """Linear float picture -> finished uint8 frame."""
    bright = min(1.0, max(0.0, (float(cv2.mean(img)[1]) - .16) / .3))                            # 0 = night scene, 1 = white room: no extra light needed
    small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_LINEAR)                    # bloom
    lum = small.max(2, keepdims=True)
    b = cv2.GaussianBlur(small * np.clip((lum - .55) / .35, 0, 1), (0, 0), 14)
    b = cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR)
    if numba:
        _k_grade1(img, b, np.float32(.45 - .37 * bright), vig)
        out = np.empty((H, W, 3), np.uint8)
        _k_grade2(cv2.pow(img, .84 + .22 * bright), grain, np.float32(f), out)
        return out
    img += b * (.45 - .37 * bright)
    img *= vig
    np.clip(img, 0, 1, out=img)
    img = cv2.pow(img, .84 + .22 * bright)                                                    # lift the dark scenes for phone screens
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img = g[..., None] + (img - g[..., None]) * 1.14                                              # a bit more colour
    s = np.clip(1 - g * 2.2, 0, 1)[..., None]; h = np.clip(g * 1.8 - .8, 0, 1)[..., None]
    img += s * np.float32([.022, .008, -.006]) + h * np.float32([-.03, .006, .02])                # cool shadows, warm lights (BGR)
    img = (_curve(np.clip(img, 0, 1)) + grain) * f
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)


def soft_dot(r):
    n = int(r * 3) | 1; y, x = np.mgrid[-n:n + 1, -n:n + 1]
    return np.exp(-(x ** 2 + y ** 2) / (r * r)).astype(np.float32)


def add_dot(img, x, y, dot, col):
    n = dot.shape[0] // 2; x, y = int(x), int(y)
    if x - n < 0 or y - n < 0 or x + n >= W or y + n >= H: return
    img[y - n:y + n + 1, x - n:x + n + 1] += dot[..., None] * col


# ---------------- camera ----------------
def camera(sc, k, p, t):
    """Crop window (cx, cy, zoom) for shot k of a scene at eased progress p. Frames the character, not the empty sky."""
    dx, dy, z0, z1 = sc.get("move", [0, 0, 1.08, 1.16]); fx, fy = sc.get("focus", (.5, .6))
    dx, dy = float(dx), float(dy)
    if k == 0:                                                      # establishing shot
        a, b = z0 * 1.10, z1 * 1.14; cx, cy = CW * (.5 + (fx - .5) * .4), CH * (.5 + (fy - .5) * .8)
    elif k % 2:                                                     # close-up
        a, b = 1.50, 1.66; cx, cy = fx * CW, (fy - .035) * CH; dx, dy = 34, 0
    else:                                                           # pull back
        a, b = 1.42, 1.20; cx, cy = CW * (.5 + fx) / 2, CH * (.35 * .5 + .65 * fy); dx, dy = -(dx or 30), 0
    cx += 5 * np.sin(t * .9) + 3 * np.sin(t * 2.1 + 1); cy += 5 * np.sin(t * .7 + 2) + 2 * np.sin(t * 1.9)      # handheld drift
    return cx, cy, a + (b - a) * p, dx, dy


# ---------------- captions ----------------
_NL1 = {"nul": 0, "een": 1, "één": 1, "twee": 2, "drie": 3, "vier": 4, "vijf": 5, "zes": 6, "zeven": 7, "acht": 8, "negen": 9, "tien": 10, "elf": 11,
        "twaalf": 12, "dertien": 13, "veertien": 14, "vijftien": 15, "zestien": 16, "zeventien": 17, "achttien": 18, "negentien": 19}
_NL10 = {"twintig": 20, "dertig": 30, "veertig": 40, "vijftig": 50, "zestig": 60, "zeventig": 70, "tachtig": 80, "negentig": 90}


def _nl_small(w):
    if w == "": return 0
    if w in _NL1: return _NL1[w]
    if w in _NL10: return _NL10[w]
    for tens, v in _NL10.items():
        if w.endswith(tens):
            u = w[:-len(tens)]
            for e in ("en", "ën"):
                if u.endswith(e) and 0 < _NL1.get(u[:-2], 0) < 10: return v + _NL1[u[:-2]]
    return None


def nl_number(word):
    """'negentienhonderdnegenenzeventig' -> '1979'. Only long compounds (honderd / duizend); other words stay as they are."""
    w = word.lower()
    m = re.fullmatch(r"(.*?)(honderd|duizend)(?:en)?(.*)", w)
    if not m or not (m[1] or m[3]): return word
    a = _nl_small(m[1]) if m[1] else 1
    if m[2] == "duizend" and "honderd" in m[3]:
        r = nl_number(m[3]) if m[3] != "honderd" else "100"; b = int(r) if r.isdigit() else None
    else: b = _nl_small(m[3])
    if a is None or b is None: return word
    return str(a * (100 if m[2] == "honderd" else 1000) + b)


def phrases(words, maxw=3, maxc=17):
    """Group [(start, end, text, accent, ends_phrase)] into short captions shown together."""
    out, cur = [], []
    for w in words:
        if cur and (len(cur) == maxw or sum(len(c[2]) + 1 for c in cur) + len(w[2]) > maxc): out.append(cur); cur = []
        cur.append(w)
        if w[4]: out.append(cur); cur = []
    return out + ([cur] if cur else [])


_cc = {}
def caption(group, active, accent_col):
    """RGBA uint8 image with the whole phrase; the spoken word is coloured."""
    key = (tuple(w[2] for w in group), active, accent_col)
    if key in _cc: return _cc[key]
    text = [w[2] for w in group]; size = 92
    while True:
        f = ImageFont.truetype(CAP_FONT, size); sp = f.getlength(" ") * 1.15
        ws = [f.getlength(x) for x in text]; tot = sum(ws) + sp * (len(ws) - 1)
        if tot <= W - 130 or size < 40: break
        size -= 4
    im = Image.new("RGBA", (int(tot) + 60, int(size * 1.7)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def row(dy, stroke, sf_, fill):
        x = 30
        for i, w in enumerate(text):
            d.text((x, im.height * .72 + dy), w, font=f, anchor="ls", stroke_width=stroke, stroke_fill=sf_,
                   fill=fill or (accent_col if i == active else (255, 255, 255))); x += ws[i] + sp
    row(6, 11, (0, 0, 0, 150), (0, 0, 0, 150)); row(0, 9, (8, 8, 14), None)
    _cc[key] = im
    return im


def paste(arr, im, cx, cy):
    """Alpha-paste a PIL RGBA image on a uint8 BGR frame, centred at (cx, cy)."""
    a = np.asarray(im, np.float32); x, y = int(cx - a.shape[1] / 2), int(cy - a.shape[0] / 2)
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + a.shape[1]), min(H, y + a.shape[0])
    a = a[y0 - y:y1 - y, x0 - x:x1 - x]; al = a[..., 3:] / 255
    arr[y0:y1, x0:x1] = (arr[y0:y1, x0:x1] * (1 - al) + a[..., 2::-1] * al).astype(np.uint8)


# ---------------- the frame ----------------
class Renderer:
    """rng-seeded, picklable-by-fork state for one video. frame(t) -> uint8 BGR array."""
    def __init__(self, scenes, plan, static, starts, ends, D, words, flashes, seed, rain, fog, sport=False, accent=set(), draw_caps=True):
        self.__dict__.update(scenes=scenes, plan=plan, static=static, starts=starts, ends=ends, D=D, flashes=flashes, sport=sport, draw_caps=draw_caps)
        self.groups = phrases(words); self.actor = None; self.caps = {}
        r = np.random.default_rng(seed + 5)
        self.motes = [(r.random() * W, r.random() * H, r.uniform(-12, 12), r.uniform(-24, -6), soft_dot(r.choice([1.6, 2.2, 3, 7])), r.random() * 6.28) for _ in range(26)]
        self.grain = [cv2.resize(r.standard_normal((H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * np.float32(.004) for _ in range(4)]
        self.vig = make_vig(.30 if sport else .62)
        self.rain = None if rain is None else np.asarray(rain, np.float32) / 255
        f, self.fogP = fog; self.fog = np.asarray(f, np.float32) / 255
        self.light = {}
        for sc in plan:                                              # light direction + colour come from the scene's glow layer
            g = static[sc["name"]]["glow"]; lx, col = -.7, np.float32([.95, .85, .75])
            if g is not None and g[..., 3].max() > .05 * 65535:
                s = unpack(cv2.resize(g, (54, 96), interpolation=cv2.INTER_AREA)); m = s[..., 3]
                cxg = (m * np.arange(54)).sum() / m.sum() / 54; lx = np.clip((cxg - sc.get("focus", (.5, .6))[0]) * 5, -.8, .8)
                if abs(lx) < .3: lx = -.45 if lx <= 0 else .45
                c = s[..., :3].sum((0, 1)) / m.sum(); col = .45 * col + .55 * c / max(c.max(), .01)
            ln = np.hypot(lx, .6); light = (lx / ln, -.6 / ln)
            if sc["name"] in self.light: continue
            self.light[sc["name"]] = (light, col)
            L = static[sc["name"]]                                      # everything that never changes is prepared once, not per frame
            if L["mid"] is not None: L["mid"] = pack(shade(unpack(L["mid"]), SS, light, col * .5, .7))
            if scenes[sc["name"]].get("actor"):                          # depth of field for the close-ups
                for n, sg in (("bg", 2.4), ("mid", 1.0), ("fg", 3.0)):
                    if L[n] is not None: L[n + "_soft"] = soften(L[n], sg)

    def shot(self, t, si):
        a, b = self.starts[si], self.ends[si]; dur = max(.01, b - a)
        n = max(1, int(round(dur / 2.6))); ln = dur / n; k = min(n - 1, int((t - a) / ln))
        return k, (t - a - k * ln) / ln

    def flash(self, t):
        v = 0.0
        for ft in self.flashes:
            d = t - ft
            if 0 <= d < .6: v = max(v, np.exp(-d / .12) * (1 if d < .07 or d > .14 else .35))
        return v

    def window(self, si, k, p, t):
        """Crop window of the camera: (cx0, cy0, cw, ch, ddx, ddy)."""
        sc = self.plan[si]; L = self.static[sc["name"]]
        cxn, cyn, z, ddx, ddy = camera(sc, k, p, t); cw, ch = CW / z, CH / z
        cx0 = min(max(cxn - cw / 2, 0), CW - cw); cy0 = min(max(cyn - ch / 2, 0), CH - ch)
        if L.get("top") is not None:                                                             # keep the head between 20% and 46% of the picture
            hd = (L["top"] + min(.2 * L["height"], 300) - cy0) / ch
            cy0 = min(max(cy0 + (max(0, hd - .46) + max(-.10, min(0, hd - .20))) * ch, 0), CH - ch)
        return cx0, cy0, cw, ch, ddx, ddy

    def cap_y(self, si, k):
        """Caption height for a whole shot: moves up when a small or low figure has its face behind the usual spot."""
        if (si, k) not in self.caps:
            sc = self.plan[si]; L = self.static[sc["name"]]; y = sc.get("cap", CAP_Y)
            if "cap" not in sc and L.get("top") is not None:
                _, cy0, _, ch, _, _ = self.window(si, k, .5, 0)
                face = (L["top"] + min(.15 * L["height"], 230) - cy0) / ch
                if .61 < face < .80: y = min(.50, (L["top"] - cy0) / ch - .06)
            self.caps[si, k] = y
        return self.caps[si, k]

    def frame(self, t):
        si = max(i for i, s in enumerate(self.starts) if s <= t); sc = self.plan[si]; nm = sc["name"]; L = self.static[nm]
        k, p = self.shot(t, si); p = p * p * (3 - 2 * p)
        cx0, cy0, cw, ch, ddx, ddy = self.window(si, k, p, t); pan = (p - .5) * 2
        def crop(name):
            dp = DEPTH[name]
            return (min(max(cx0 + ddx * pan * dp, 0), CW - cw), min(max(cy0 + ddy * pan * dp, 0), CH - ch), cw, ch)
        light, rim = self.light[nm]; act = self.scenes[nm].get("actor"); zz = W / cw; soft = "_soft" if act and k % 2 else ""
        fa = self.flash(t); fl = .8 + .14 * np.sin(t * 9) + .06 * np.sin(t * 23 + 1)
        glow = None if L["glow"] is None else crop_layer(L["glow"], crop("glow")) * np.float32(fl)
        lit = None if glow is None else 1 + blur(glow[..., :3], 60, 8) * np.float32(.6)                       # lamps light what stands near them
        img = np.zeros((H, W, 3), np.float32) if L["bg"] is None else crop_layer(L["bg" + soft], crop("bg"))
        if L["mid"] is not None:
            m = crop_layer(L["mid" + soft], crop("mid"))
            over(img, m, lit)
        if act:
            if self.actor is None: self.actor = Actor()
            a = shade(self.actor.draw(act, t - self.starts[si], t, crop("mid")), zz, light, rim * (1 + 2 * fa))
            over(img, a, lit, blur(a[..., 3], 34, 8))                                             # the halo lifts the figure off the background
        if glow is not None and numba: _k_glow(img, glow)
        elif glow is not None: img = img * (1 - glow[..., 3:] * .6) + glow[..., :3] * .85
        if L["fg"] is not None:
            f = crop_layer(L["fg" + soft], crop("fg"))
            over(img, f)
        if sc.get("fog", True):
            for fy, spd in ((.52, 34), (.74, -22)):
                o = int(t * spd) % self.fogP; b = self.fog[:, o:o + W]; y = int(H * fy) - 260; al = b[..., 3:] * .75
                y1 = min(H, y + 520); img[y:y1] = img[y:y1] * (1 - al[:y1 - y]) + b[:y1 - y, :, 2::-1] * al[:y1 - y]
        for mx, my, vx, vy, dot, ph in self.motes:
            big = dot.shape[0] > 30
            add_dot(img, (mx + vx * t) % W, (my + vy * t) % H, dot, np.float32(rim) * (.10 if big else .32) * (.6 + .4 * np.sin(t * 1.3 + ph)))
        if sc.get("rain") and self.rain is not None:
            ry = H - int(t * 1700) % H; r = self.rain[ry:ry + H]; al = r[..., 3:] * .8
            img = img * (1 - al) + r[..., 2::-1] * al
        if fa > .02: img = img + (np.float32([1, .93, .92]) - img) * min(.5, fa)
        f = max(0, min(1, (self.D - t) / .6))                                                              # no fade-in: the first frame has to catch the eye
        out = grade(img.astype(np.float32), self.vig, self.grain[int(t * 15) % 4], f)
        if self.draw_caps:
            for g in self.groups:
                if g[0][0] <= t < g[-1][1]:
                    i = max(j for j, w in enumerate(g) if w[0] <= t)
                    im = caption(g, i, ((255, 214, 0) if self.sport else (255, 82, 60)) if g[i][3] else (255, 214, 70))
                    age = t - g[0][0]
                    if age < .1:
                        q = .86 + .14 * age / .1; im = im.resize((int(im.width * q), int(im.height * q)), Image.BILINEAR)
                    paste(out, im, W / 2, H * self.cap_y(si, k)); break
        return out
