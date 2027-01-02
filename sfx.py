"""Sound effects for the Shorts, all synthesized here (no samples, so no rights problem).

Story JSON: "sfx": [event, ...]. Every event has "s" (name of the sound) and a moment:
  "line": i      at the start of spoken line i        "after": i   at the end of line i
  "scene": name  at the start of that scene           "at": seconds added to that moment (default 0)
Optional: "vol" (1 = clearly present, 0.3 = background), "pan" -1..1 or [from, to], "far" 0-1 (dull, quiet, more echo), "dur" (loops; default: to the end of the scene),
  "grid": g, "phase": p   repeat on every multiple of g seconds of the video clock (+ p) inside the scene: for steps that follow a rig's walk cycle; "stop": seconds after the scene start
  "every": e              repeat every e seconds from the first moment to the end of the scene
Also in the story JSON: "lead": seconds of sound before the first word (default 0.4), "pauses": {"line index": extra seconds after that line}, "tail": seconds after the last word (default 0.9).
"""
import numpy as np

SR = 24000


def _t(d): return np.arange(int(d * SR)) / SR


def _band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1e-3)) ** 6) / (1 + (f / hi) ** 6)
    return np.fft.irfft(X * g, len(x))


def _norm(x, p=1.0): return x / (np.max(np.abs(x)) + 1e-9) * p


def _space(x, size, wet, rng):
    """Outdoor / indoor tail."""
    if wet <= 0: return x
    n = int(size * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR / (size / 5)); ir = _band(ir, 250, 5200); ir[:int(.012 * SR)] = 0
    for d, g in ((.19, 14), (.37, 9), (.61, 5)):
        if int(d * SR) < n: ir[int(d * SR)] += g
    m = len(x) + n; N = 1 << (m - 1).bit_length(); w = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:m]
    o = np.zeros(m); o[:len(x)] = x; return o + wet * w / (np.max(np.abs(w)) + 1e-9) * np.max(np.abs(x))


# ---- the sounds: f(rng, dur) -> mono array, peak about 1
def _blow(notes, rng):
    """Human-like whistle through notes [(Hz, seconds)]: glides, growing vibrato, breath on the tone."""
    D = sum(d for _, d in notes) + .25; t = _t(D); f = np.zeros(len(t)); a = np.zeros(len(t)); vib = np.zeros(len(t)); p = 0.0
    for k, (hz, d) in enumerate(notes):
        i, j = int(p * SR), int((p + d) * SR) if k < len(notes) - 1 else len(t); x = np.arange(j - i) / SR; f[i:j] = hz * 2 ** (-.7 / 12 * np.exp(-x / .035))
        q = np.clip(x / .045, 0, 1) * np.clip((d - x) / .07, 0, 1) if k < len(notes) - 1 else np.clip(x / .045, 0, 1) * np.clip((len(x) / SR - x) / .45, 0, 1)
        a[i:j] = (.35 + .65 * q) if 0 < k < len(notes) - 1 else q; vib[i:j] = np.clip((x - .16) / .35, 0, 1); p += d
    a[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))
    k = int(.03 * SR); ker = np.hanning(k); ker /= ker.sum(); f = np.convolve(np.pad(f, k, "edge"), ker, "same")[k:-k]
    f = f * (1 + .011 * vib * np.sin(2 * np.pi * 5.3 * t) + .0035 * np.convolve(rng.standard_normal(len(t)), np.ones(900) / 30, "same"))
    ph = 2 * np.pi * np.cumsum(f) / SR; slow = np.convolve(rng.standard_normal(len(t)), np.ones(60) / 8, "same")
    tone = np.sin(ph) + .05 * np.sin(2 * ph) + .02 * np.sin(3 * ph) + .16 * slow * np.sin(ph + 1)
    air = _band(rng.standard_normal(len(t)), 1800, 6500) * .05
    return _norm((tone * (1 + .10 * vib * np.sin(2 * np.pi * 5.3 * t + 1)) + air) * a)


_C = [1046.5 * 2 ** (s / 12) for s in (0, 2, 4, 5, 7, 9, 11)]
def whistle(rng, d=None): return _blow([(f, .27) for f in _C[:6]] + [(_C[6], .95)], rng)                     # do re mi fa sol la si, as the legend describes
def whistle_slow(rng, d=None): return _blow([(_C[0], .5), (_C[1], .42), (_C[2], .42), (_C[3], .42), (_C[2] * 2 ** (-1 / 12), .5), (_C[0], 1.1)], rng)
def whistle_call(rng, d=None): return _blow([(_C[4], .34), (_C[5], .34), (_C[6], 1.15)], rng)


def step_grass(rng, d=None):
    t = _t(.42); n = rng.standard_normal(len(t)); c = np.zeros(len(t))
    for _ in range(26): i = int(rng.uniform(.0, .3) * SR); c[i:i + 90] += rng.uniform(.2, 1) * np.hanning(90)[:len(c[i:i + 90])]
    return _norm(_band(n, 900, 6500) * (np.exp(-t / .09) * (1 - np.exp(-t / .012)) * .5 + c * .55 * np.exp(-t / .2)) + np.sin(2 * np.pi * (74 - 60 * t) * t) * np.exp(-t / .055) * 1.3)


def step_wood(rng, d=None):
    t = _t(.4); return _norm(sum(np.sin(2 * np.pi * f * t + f) * np.exp(-t / q) * g for f, q, g in ((92, .07, 1), (187, .05, .6), (410, .025, .35))) + _band(rng.standard_normal(len(t)), 500, 4000) * np.exp(-t / .012) * .5)


def _knock(rng, f):
    t = _t(.16); return sum(np.sin(2 * np.pi * f * m * t + m) * np.exp(-t / (.028 / m ** .5)) * g for m, g in ((1, 1), (2.32, .6), (4.25, .35))) + rng.standard_normal(len(t)) * np.exp(-t / .002) * .5


def bones(rng, d=None):
    o = np.zeros(int(.75 * SR)); p = 0.0
    for k in range(rng.integers(5, 9)):
        x = _knock(rng, rng.uniform(620, 1500)) * rng.uniform(.35, 1) * (.86 ** k); i = int(p * SR); o[i:i + len(x)] += x[:len(o) - i]; p += rng.uniform(.03, .1)
    return _norm(o)


def bone_drop(rng, d=None):
    o = np.zeros(int(.6 * SR))
    for p, g in ((0, 1), (.13, .5), (.21, .28), (.26, .15)): x = _knock(rng, 880) * g; i = int(p * SR); o[i:i + len(x)] += x
    return _norm(o)


def fire(rng, d=6.0):
    n = int(d * SR); b = _band(rng.standard_normal(n), 60, 420); b /= np.std(b) * 9; c = np.zeros(n)
    for _ in range(int(d * 13)):
        i = rng.integers(0, max(1, n - 400)); L = rng.integers(40, 260); c[i:i + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(.1, 1) ** 2.2
    return _norm(b * .5 + _band(c, 900, 9000) * 1.1)


def crickets(rng, d=6.0):
    t = _t(d); o = np.zeros(len(t))
    for f, r, p, g in ((4300, 1.25, 0, 1), (4720, 1.02, .4, .6), (3900, .8, .7, .45)):
        u = (t * r + p) % 1; o += np.sin(2 * np.pi * f * t) * (u < .42) * np.abs(np.sin(np.pi * u / .14)) ** 1.5 * g
    return _norm(o)


def wind(rng, d=6.0):
    t = _t(d); g = .5 + .5 * np.sin(2 * np.pi * .19 * t + rng.uniform(0, 6)); a, b = _band(rng.standard_normal(len(t)), 180, 520), _band(rng.standard_normal(len(t)), 500, 1100)
    return _norm(a * (.4 + .6 * g) + b * g ** 3 * .9)


def owl(rng, d=None):
    o = np.zeros(int(2.0 * SR))
    for p, L, f in ((0, .22, 392), (.42, .16, 392), (.66, .62, 370)):
        x = _t(L); s = np.sin(2 * np.pi * (f * x + 5 * np.sin(np.pi * x / L) / np.pi)) * np.sin(np.pi * x / L) ** .8; i = int(p * SR); o[i:i + len(x)] += s + .12 * np.sin(4 * np.pi * f * x) * np.sin(np.pi * x / L)
    return _norm(o)


def creak(rng, d=None):
    t = _t(1.1); r = 34 + 26 * np.sin(np.pi * t / 1.1) + 9 * np.sin(2 * np.pi * 2.3 * t); ph = np.cumsum(r) / SR; p = (np.diff(np.floor(ph), prepend=0) > 0).astype(float); x = np.arange(500) / SR
    k = sum(np.sin(2 * np.pi * f * x) * np.exp(-x / .004) * g for f, g in ((640, 1), (1180, .8), (2050, .5))); return _norm(np.convolve(p, k)[:len(t)] * np.sin(np.pi * t / 1.1) ** .6)


def door_bar(rng, d=None):
    a, b = step_wood(rng), step_wood(rng); o = np.zeros(int(.9 * SR)); o[:len(a)] += a; i = int(.34 * SR); o[i:i + len(b)] += b * .8; return _norm(o)


def gasp(rng, d=None):
    t = _t(.5); n = rng.standard_normal(len(t)); e = (t / .5) ** 1.4 * np.clip((.5 - t) / .05, 0, 1); return _norm((_band(n, 700, 1500) + .6 * _band(n, 2300, 3600)) * e)


def riser(rng, d=1.8):
    t = _t(d); e = (t / d) ** 2.6 * np.clip((d - t) / .03, 0, 1); return _norm((_band(rng.standard_normal(len(t)), 300, 2600) * .8 + sum(np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * (t / d) ** 2)) / SR) for f in (220, 233, 311)) * .5) * e)


def boom(rng, d=None):
    t = _t(1.8); return _norm(np.sin(2 * np.pi * (38 * t + 5 * (1 - np.exp(-t / .06)))) * np.exp(-t / .5) + .5 * np.sin(2 * np.pi * 116 * t) * np.exp(-t / .22) + _band(rng.standard_normal(len(t)), 60, 700) * np.exp(-t / .09) * .7)


def heart(rng, d=None):
    t = _t(.6); f = lambda p, g: np.where(t >= p, np.sin(2 * np.pi * 56 * (t - p)) * np.exp(-(t - p) / .06) * g + .35 * np.sin(2 * np.pi * 112 * (t - p)) * np.exp(-(t - p) / .04) * g, 0); return _norm(f(0, 1) + f(.2, .7))


def howl(rng, d=None):
    t = _t(2.6); f = 330 + 240 * np.clip(t / .5, 0, 1) - 130 * np.clip((t - 1.7) / .9, 0, 1) + 7 * np.sin(2 * np.pi * 5 * t); ph = 2 * np.pi * np.cumsum(f) / SR
    return _norm((np.sin(ph) + .4 * np.sin(2 * ph) + .15 * np.sin(3 * ph)) * np.clip(t / .3, 0, 1) * np.clip((2.6 - t) / .8, 0, 1))


def drip(rng, d=None):
    t = _t(.3); return _norm(np.sin(2 * np.pi * (900 * t + 1500 * t * t)) * np.exp(-t / .035))


def bell(rng, d=None):
    t = _t(3.5); return _norm(sum(np.sin(2 * np.pi * 220 * m * t) * np.exp(-t / q) * g for m, q, g in ((.5, 1.6, .7), (1, 1.3, 1), (1.19, .9, .6), (1.5, .7, .4), (2, .6, .5), (2.74, .35, .3))))


def splash(rng, d=None):
    t = _t(.9); return _norm(_band(rng.standard_normal(len(t)), 350, 5000) * np.exp(-t / .2) * (1 - np.exp(-t / .01)))


def hooves(rng, d=None):
    o = np.zeros(int(.6 * SR))
    for p in (0, .13, .27): x = step_wood(rng); i = int(p * SR); o[i:i + len(x)] += x[:len(o) - i]
    return _norm(o)


def chitter(rng, d=None):
    """Pukwudgie laugh: tiny fast clicking giggle, pitched up and down."""
    o = np.zeros(int(1.3 * SR))
    for i in range(9):
        p = i * .085 + rng.uniform(0, .01); L = .06; x = _t(L); f = 1500 + 500 * np.sin(i * 1.3) + 90 * i
        s_ = np.sin(2 * np.pi * (f * x + 2500 * x * x)) * np.sin(np.pi * x / L) ** 1.5; j = int(p * SR); o[j:j + len(x)] += s_ * (1 - i * .06)
    return _norm(_band(o, 700, 5000))


def twang(rng, d=None):
    """Bowstring release and arrow whoosh."""
    t = _t(1.4); w = np.sin(2 * np.pi * (190 * t + 3 * np.sin(2 * np.pi * 9 * t))) * np.exp(-t / .22) + .5 * np.sin(2 * np.pi * 380 * t) * np.exp(-t / .12)
    n = _band(rng.standard_normal(len(t)), 1500, 6500) * np.clip((t - .08) / .1, 0, 1) * np.exp(-(t - .08) / .22) * .6
    return _norm(w + n)


def poof(rng, d=None):
    """Vanishing: soft whoosh and a sparkle of tiny bells."""
    t = _t(1.6); n = _band(rng.standard_normal(len(t)), 300, 3000) * np.exp(-t / .16) * (1 - np.exp(-t / .01))
    sp = sum(np.sin(2 * np.pi * f * t) * np.exp(-np.maximum(t - p, 0) / .2) * (t >= p) * .3 for f, p in ((2637, .02), (3136, .09), (3951, .16), (3520, .24), (4699, .33)))
    return _norm(n + sp)


def whisper(rng, d=None):
    """Breathy whisper of a name, far in the reeds."""
    t = _t(1.8); n = rng.standard_normal(len(t)); e = np.sin(np.pi * np.clip(t / 1.8, 0, 1)) ** 1.5 * (.6 + .4 * np.sin(2 * np.pi * 3.1 * t))
    return _norm((_band(n, 1400, 2600) * 1.0 + _band(n, 2900, 4800) * .5) * e)


def lap(rng, d=6.0):
    """Water lapping against a hull / the shore: slow swells of soft filtered noise with little slaps."""
    t = _t(d); g = .5 + .5 * np.sin(2 * np.pi * .23 * t + rng.uniform(0, 6)); n = rng.standard_normal(len(t)); o = _band(n, 120, 700) * (.3 + .7 * g)
    for _ in range(int(d * 1.4)):
        i = int(rng.uniform(0, d - .3) * SR); x = _t(.22); o[i:i + len(x)] += _band(rng.standard_normal(len(x)), 300, 1800) * np.exp(-x / .05) * rng.uniform(.3, 1) * 1.5
    return _norm(o)


def oar(rng, d=None):
    """Oar dipping in, a knock of the oarlock, drips."""
    o = np.zeros(int(1.3 * SR)); x = _t(.7); o[:len(x)] += _band(rng.standard_normal(len(x)), 300, 3500) * np.exp(-x / .14) * (1 - np.exp(-x / .02)) * .8
    k = _t(.09); i = int(.05 * SR); o[i:i + len(k)] += np.sin(2 * np.pi * 210 * k) * np.exp(-k / .02) * .9
    for p in (.62, .78, .9): y = drip(rng); j = int(p * SR); o[j:j + len(y)] += y[:len(o) - j] * .35
    return _norm(o)


def champ_call(rng, d=None):
    """A very low, slow, wobbling moan, like something huge breathing out under water."""
    t = _t(3.4); f = 78 - 22 * (t / 3.4) ** 1.2 + 2.5 * np.sin(2 * np.pi * 4.6 * t); ph = 2 * np.pi * np.cumsum(f) / SR
    e = np.sin(np.pi * np.clip(t / 3.4, 0, 1)) ** 1.4; v = sum(np.sin(ph * m) * g for m, g in ((1, 1), (2, .6), (3, .4), (4, .22), (6, .1)))
    return _norm((v + .25 * _band(rng.standard_normal(len(t)), 150, 600)) * e)


def horn(rng, d=None):
    """Steamboat horn from far away: two stacked low notes."""
    t = _t(2.2); e = np.clip(t / .08, 0, 1) * np.exp(-np.maximum(t - 1.3, 0) / .3)
    return _norm((np.sin(2 * np.pi * 116 * t) + .6 * np.sin(2 * np.pi * 174 * t) + .4 * np.sin(2 * np.pi * 232 * t) + .25 * np.sin(2 * np.pi * 348 * t)) * e)


def deep(rng, d=6.0):
    """Under the surface: a dull pressure hum with slow bubbling."""
    t = _t(d); o = _band(rng.standard_normal(len(t)), 40, 260) * (.6 + .4 * np.sin(2 * np.pi * .13 * t)) + .35 * np.sin(2 * np.pi * 54 * t)
    for _ in range(int(d * 1.2)):
        i = int(rng.uniform(0, d - .3) * SR); x = _t(.16); f0 = rng.uniform(260, 620); o[i:i + len(x)] += np.sin(2 * np.pi * (f0 * x + 2200 * x * x)) * np.exp(-x / .04) * .5
    return _norm(o)


LOOPS = {"fire", "crickets", "wind", "lap", "deep"}
WET = {"champ_call": .6, "horn": .5, "oar": .2, "lap": 0, "chitter": .35, "twang": .25, "poof": .3, "whisper": .55, "whistle": .5, "whistle_slow": .5, "whistle_call": .5, "owl": .5, "howl": .55, "bell": .3, "drip": .5, "bones": .12, "bone_drop": .15, "door_bar": .2, "creak": .2, "boom": .25}
GAIN = {"lap": .4, "oar": .4, "champ_call": .42, "horn": .3, "deep": .5, "whistle": .27, "whistle_slow": .27, "whistle_call": .27, "step_grass": .62, "step_wood": .4, "bones": .42, "bone_drop": .5, "fire": .8, "crickets": .1, "wind": .3, "owl": .3, "creak": .28, "door_bar": .5, "gasp": .24, "riser": .3, "boom": .6, "heart": .5, "howl": .3, "drip": .3, "bell": .3, "splash": .35, "hooves": .4, "chitter": .3, "twang": .55, "poof": .4, "whisper": .28}


def mix(events, n, starts, ends, names, times, seed):
    """Returns (stereo array n x 2, gain curve for the music): the music steps aside for the loud, melodic effects."""
    out = np.zeros((n, 2)); duck = np.ones(n); rng = np.random.default_rng(seed + 99)
    for e in events:
        s = e["s"]; fn = globals()[s]; at = e.get("at", 0.0)
        if "scene" in e: k = names.index(e["scene"]); t0 = starts[k] + at
        else: t0 = (times[e["line"]][0] if "line" in e else times[e["after"]][1]) + at; k = max(i for i, q in enumerate(starts) if q <= max(0, t0) + 1e-6)
        end = min(ends[k], starts[k] + e["stop"]) if "stop" in e else ends[k]
        if "grid" in e: g = e["grid"]; p = e.get("phase", 0); T = [x for x in (i * g + p for i in range(int(end / g) + 2)) if t0 <= x < end - .05]
        elif "every" in e: T = list(np.arange(t0, end - .1, e["every"]))
        else: T = [t0]
        for x in T:
            d = e.get("dur", max(.5, end - x + .3)) if s in LOOPS else e.get("dur"); w = fn(rng, d) if d else fn(rng); far = e.get("far", 0.0)
            if s in LOOPS: L = len(w); r = min(L // 2, int(.35 * SR)); w[:r] *= np.linspace(0, 1, r); w[-r:] *= np.linspace(1, 0, r)
            if far: w = _norm(_band(w, 120, 7000 - 4600 * far))
            w = _space(w, 1.2 + 1.8 * far, WET.get(s, 0) * (1 + far) + .25 * far, rng); v = GAIN[s] * e.get("vol", 1.0) * (1 - .55 * far)
            pan = e.get("pan", 0.0); a, b = pan if isinstance(pan, (list, tuple)) else (pan, pan); q = (np.linspace(a, b, len(w)) + 1) * np.pi / 4
            i = max(0, int(x * SR)); m = min(len(w), n - i)
            if m <= 0: continue
            out[i:i + m, 0] += w[:m] * np.cos(q[:m]) * v * 1.2; out[i:i + m, 1] += w[:m] * np.sin(q[:m]) * v * 1.2
            if s.startswith("whistle") or s in ("howl", "bell", "owl", "champ_call", "horn"): duck[i:min(n, i + int(2.9 * SR))] = np.minimum(duck[i:min(n, i + int(2.9 * SR))], 1 - .62 * min(1, e.get("vol", 1)) * (1 - .5 * far))
    k = int(.25 * SR); duck = np.convolve(np.pad(duck, k, "edge"), np.ones(k) / k, "same")[k:-k]
    f = np.clip((n - np.arange(n)) / (.25 * SR), 0, 1); return (out * f[:, None]).astype(np.float32), duck.astype(np.float32)
