"""Scenes for 160-pukwudgie (the Pukwudgies of the Hockomock Swamp, Massachusetts, Wampanoag folklore). Top style: see pukwudgie_rig.py."""
from toon import *
from silbon_rig import *
from pukwudgie_rig import *

SCENES = {}
HIKER = dict(coat="#9a3a2c", pants="#2a3040", hat=False, skin="#d8b08a", hair="#3a2a20")


def earth(y, top, bot, lit, seed=1):
    """Leaf-littered forest floor, darker toward the viewer."""
    r = random.Random(seed); o = ground(y, top, bot)
    o += "".join(f'<ellipse cx="{r.randint(0, 1350)}" cy="{r.randint(y + 20, 2400)}" rx="{(q := r.randint(8, 28))}" ry="{q * .4:.0f}" fill="{r.choice((lit, "#a8482a", "#c8802a", "#6a3a22"))}" opacity="{r.uniform(.25, .6):.2f}" transform="rotate({r.randint(-30, 30)})"/>' for _ in range(140))
    return o


def ferns(y, col, n, seed, h=150, x0=-30, x1=1380):
    r = random.Random(seed); d = ""
    for _ in range(n):
        x = r.uniform(x0, x1); L = h * r.uniform(.6, 1.1); a0 = r.uniform(-.5, .5)
        for j in range(-2, 3):
            a = a0 + j * .42 - 1.57; X, Y = x + cs(a) * L, y + sn(a) * L * .9
            d += f"M{x:.0f},{y} Q{(x + X) / 2 + j * 6:.0f},{y + (Y - y) * .4 - 14:.0f} {X:.0f},{Y:.0f} Q{(x + X) / 2 + j * 6 + 9:.0f},{y + (Y - y) * .4:.0f} {x + 7:.0f},{y}Z "
    return f'<path d="{d}" fill="{col}"/>'


def log(x, y, L, col, lit):
    return sh(f"M{x - L / 2},{y} Q{x - L / 2 - 30},{y - 60} {x - L / 2 + 20},{y - 110} Q{x},{y - 135} {x + L / 2 - 20},{y - 110} Q{x + L / 2 + 30},{y - 60} {x + L / 2},{y}Z", col, "bark", (x - L / 2, y - 130, x + L / 2, y), 4, 6, sx=14, sy=5) + f'<path d="M{x - L / 2 + 40},{y - 108} Q{x},{y - 128} {x + L / 2 - 40},{y - 108}" stroke="{lit}" stroke-width="7" fill="none" opacity=".6"/>' + "".join(f'<ellipse cx="{x - L / 2 + 120 + i * 190}" cy="{y - 112}" rx="{60 + i * 8}" ry="16" fill="#3a5a30" opacity=".85"/>' for i in range(int(L // 250)))

def trunk_oak(x, y):
    return (sh(f"M{x - 130},{y} Q{x - 100},{y - 500} {x - 80},{y - 1200} Q{x - 70},{y - 1700} {x - 30},{y - 2200} L{x + 60},{y - 2200} Q{x + 90},{y - 1600} {x + 90},{y - 1100} Q{x + 100},{y - 500} {x + 160},{y}Z", "#1e1a16", "bark", (x - 160, y - 2200, x + 170, y), 11, 6, sx=22, sy=4)
            + sh(f"M{x - 60},{y - 1250} Q{x - 400},{y - 1300} {x - 700},{y - 1700} L{x - 660},{y - 1740} Q{x - 380},{y - 1380} {x - 50},{y - 1360}Z", "#1e1a16", "bark", (x - 720, y - 1750, x, y - 1240), 12, 4))


def cattails_static():
    return cattails(0, 2440, 380, 16, "#05080a", 9, -40, 780)


# ---------------------------------------------------------------- 1. swamp at dusk, a hiker, something small and wrong on the stone wall
def _swamp(ts, t):
    o = stonewall_pk(t)
    o += human(330, 2270, 1.3, t, "stand", hold="lantern", look=(.9, -.1), **HIKER)
    return o + cattails(t, 2440, 420, 20, "#07080a", 4)


def stonewall_pk(t):
    return (pukwudgie(1010, 1690, .3, t, "stand", flip=True, look=(-.6, 0), feet=False, grin=.1) + eyes_in_dark(955, 1568, t, .5) + wisp(790 + 60 * sn(t * .5), 1810 + 24 * sn(t * .9), t, .8))


SCENES["swamp"] = dict(
    bg=sky("#17153a", "#e58a50") + stars(61, 70, 850) + bigmoon(1000, 1250, 200, "#ffd9a0", .5) + streaks(800, 1400, "#4a2a52", 10, 3, .7) + streaks(1250, 1560, "#ffb070", 6, 4, .4)
       + pines(1560, "#2a2036", 7, 260, 520, 100, sd=6) + maple(200, 1600, 760, "#2a1a26", "#a83a22", 3, 5) + maple(1150, 1590, 620, "#2a1a26", "#c8702a", 4, 6),
    mid=swamp(1580, "#4a3040", "#0a090e", "#f0a068", 3) + mist(1600, "#d88a64", .3, 40) + stonewall(1700, "#231f2a", "#8a6a6a", 560, 1400, 5, 90) + maple(90, 2100, 1500, "#120d14", "#7a2a1a", 5, 0)
        + earth(2180, "#1a121a", "#0b080c", "#c8802a", 2) + birch(1240, 2180, 900, "#b0aca8", 6),
    fg="", glow=glow(1000, 1250, 800, "#ffa060", .26) + glow(330, 2000, 420, "#ffb050", .18),
    actor=dict(box=(0, 1250, 1350, 2400), fn=_swamp), focus=[.5, .72], cap=.84)


# ---------------------------------------------------------------- 2. reveal: cold moon, mossy log, the Pukwudgie looks straight at us
def _reveal(ts, t):
    k = ease(ts / .8)
    o = pukwudgie(690, 2060, 2.35, t, "stand", look=(.15 * sn(t * .8), .1), grin=.3 + .3 * k, flip=False)
    o += wisp(1130 + 30 * sn(t * .7), 1500 + 40 * sn(t * .9), t, 1.2, "#9ff0c0", 1)
    return o


SCENES["reveal"] = dict(
    bg=sky("#07132a", "#2a5a6a") + stars(62, 110, 1200) + bigmoon(260, 620, 200, "#e6f0e0", .4) + streaks(500, 1400, "#0a1e38", 10, 6, .8) + pines(1400, "#0a1c24", 9, 420, 820, 120, sd=5) + pines(1560, "#0e2a2c", 10, 300, 600, 90, sd=2),
    mid=earth(1700, "#1e3c34", "#0a1614", "#7ab0a0", 4) + mist(1720, "#6a9aa8", .35, 70) + maple(1180, 2000, 1800, "#0a100f", "#3a5a2a", 7, 0) + log(400, 2190, 900, "#2a2a24", "#7a9a8a") + ferns(2210, "#0e2418", 16, 3, 170),
    fg=ferns(2430, "#05100c", 14, 8, 300), glow=glow(260, 620, 900, "#cfe8ff", .2) + glow(1130, 1500, 500, "#7fffb0", .16),
    actor=dict(box=(0, 700, 1350, 2400), fn=_reveal), focus=[.5, .52], cap=.84)


# ---------------------------------------------------------------- 3. turn: he walks away from the warm wetu fire into the cold dark, and smiles
def _turn(ts, t):
    sp = 1.75; x = 150 + STEP * sp * .75 * ts
    return pukwudgie(x, 1990, sp, t, "walk", speed=.75, grin=min(1, ts / 3.0) * .9, look=(.3, 0))


def wetu(x, y, s):
    """Round-topped Wampanoag house (wetu) with bark and mat cover, glowing door."""
    return (f'<g transform="translate({x},{y}) scale({s})">' + sh("M-220,0 Q-230,-130 -120,-230 Q0,-300 120,-230 Q230,-130 220,0Z", "#4a3422", "bark", (-220, -290, 220, 0), 5, 6, sx=16, sy=6, extra=ln("M-200,-60 Q0,-110 200,-60 M-170,-120 Q0,-180 170,-120 M-110,-190 Q0,-230 110,-190", "#2a1c10", 5, .8))
            + f'<path d="M-40,0 Q-46,-90 0,-110 Q46,-90 40,0Z" fill="#ffb050"/>' + '</g>')


SCENES["turn"] = dict(
    bg=sky("#120d2a", "#e0703a") + stars(63, 40, 600) + bigmoon(1080, 1100, 160, "#ffc890", .45) + streaks(900, 1600, "#4a1c3a", 12, 8, .8) + pines(1640, "#221430", 11, 300, 560, 90, sd=5) + maple(1220, 1680, 680, "#1c1020", "#8a2a1a", 8, 5),
    mid=swamp(1640, "#3a2438", "#0a080c", "#f08a50", 5) + mist(1660, "#c8704a", .3, 40) + wetu(230, 1990, 1.3) + earth(1960, "#221418", "#0a070a", "#c8802a", 6) + maple(1320, 2100, 1400, "#0e090f", "#5a1c18", 9, 0),
    fg=ferns(2440, "#0a060a", 12, 5, 260), glow=glow(230, 1900, 800, "#ff9a40", .42) + glow(1080, 1100, 700, "#ff9060", .18),
    actor=dict(box=(0, 1000, 1350, 2400), fn=_turn), focus=[.55, .66], cap=.86)


# ---------------------------------------------------------------- 4. bow: he draws, poison-green tip, shoots at a lantern hanging from a branch (hits the trunk beside it)
def _bow(ts, t):
    k = ease((ts - .2) / 1.5); rel = 2.3
    fire_ = ts >= rel
    kk = k if not fire_ else 1 - ease((ts - rel) / .1)
    o = pukwudgie(330, 2080, 2.05, t, "aim", k=kk, arrow_=not fire_, look=(.7, 0), grin=.3 + .5 * k)
    tipx, tipy = 330 + (36 + 168 - 0) * 2.05 - 98 * k * 2.05 + 150 * 2.05 + 34 * 2.05, 2080 - (132 - 6) * 2.05 * 1.0     # rough nock-to-tip, only for the glow
    if not fire_: o += glow(330 + 2.05 * (36 + 168 - 98 * k + 184 + 8), 2080 - 2.05 * 126, 120, "#8fff5a", .45 * k)
    else:
        u = cl((ts - rel) / .28); ax = mix(330 + 2.05 * 200, 1090, ease(u)); ay = mix(2080 - 2.05 * 126 - 2, 1520, ease(u))
        o += arrow(ax - 150 * .5, ay, 0, 150, t=t, drip=False) + glow(ax + 70, ay, 110, "#8fff5a", .4 * (1 - u * .6))
        if u >= 1: o += f'<g transform="translate({1090 + 6 * sn((ts - rel) * 40) * max(0, 1 - (ts - rel - .28) * 3):.1f},{1520})">' + arrow(-110, 0, 0, 150, drip=False) + '</g>'
    sway = sn((ts - rel) * 9) * 14 * max(0, 1 - (ts - rel) * .7) if fire_ else 0
    o += f'<g transform="rotate({sway * .4:.1f},1180,1130)">' + ln("M1180,1130 V1380", INK, 9) + ln("M1180,1130 V1380", "#7a5a30", 4) + lantern(1180, 1560, 1.5) + '</g>' + glow(1180, 1560 + sway, 380, "#ffb050", .38)
    return o


SCENES["bow"] = dict(
    bg=sky("#060d1a", "#1e4a40") + stars(64, 90, 900) + moon(1040, 520, 120, "#dfeee0") + streaks(400, 1100, "#0a1e28", 8, 12, .8) + pines(1500, "#071a18", 12, 420, 820, 110, sd=5),
    mid=earth(1640, "#16342a", "#070f0c", "#6a9a70", 7) + mist(1660, "#5a8a80", .32, 60) + trunk_oak(1090, 2180) + ferns(2200, "#0c2418", 16, 7, 190) + stonewall(1700, "#1c2426", "#6a8a86", -40, 700, 8, 80),
    fg=ferns(2440, "#040a08", 12, 9, 320), glow=glow(1040, 520, 700, "#cfe8ff", .16) + glow(330, 1500, 700, "#6aff9a", .08),
    actor=dict(box=(0, 900, 1350, 2400), fn=_bow), focus=[.5, .66], cap=.86)




# ---------------------------------------------------------------- 5. vanish: flash of sparks, a small fire flares where he stood
VAN = 1.1


def _vanish(ts, t):
    a = 1 - ease((ts - VAN) / .22) if ts > VAN else 1.0
    o = ""
    if a > 0: o += pukwudgie(640, 1890, 2.1, t, "laugh" if ts > VAN - .5 else "stand", alpha=a, grin=.8, look=(.2, 0), feet=False)
    if ts > VAN - .05:
        k = cl((ts - VAN) / 1.2); o += sparks_vanish(640, 1890, 2.1, k, t) + glow(640, 1700, 520 * (1 - k * .5), "#baffd8", .5 * (1 - k))
        o += fire(640, 1900, .55 * ease((ts - VAN - .3) / .5), t) if ts > VAN + .3 else ""
    return o


def stump(x, y):
    return sh(f"M{x - 150},{y} Q{x - 130},{y - 40} {x - 120},{y - 120} L{x + 120},{y - 120} Q{x + 135},{y - 40} {x + 160},{y}Z", "#2a2218", "bark", (x - 160, y - 120, x + 160, y), 9, 6, sx=16, sy=5) + f'<ellipse cx="{x}" cy="{y - 120}" rx="120" ry="26" fill="#7a5a36" stroke="{INK}" stroke-width="5"/>' + ln(f"M{x - 70},{y - 120} a70,16 0 1,0 140,0 M{x - 36},{y - 120} a36,8 0 1,0 72,0", "#4a3620", 3)


SCENES["vanish"] = dict(
    bg=sky("#0a1226", "#3a5a78") + stars(65, 100, 1100) + bigmoon(1000, 700, 170, "#e8eedc", .4) + streaks(600, 1500, "#101e3a", 10, 15, .8) + pines(1500, "#0c1a26", 13, 380, 760, 100, sd=5) + pines(1700, "#0a1620", 14, 300, 560, 80, sd=2),
    mid=earth(1780, "#1a2e32", "#080e10", "#7aa0a8", 9) + mist(1800, "#7a9ab8", .32, 60) + stump(640, 1950) + ferns(1990, "#0c2020", 14, 11, 170),
    fg=ferns(2440, "#050a0e", 12, 13, 320), glow=glow(1000, 700, 800, "#dfe8ff", .16),
    actor=dict(box=(0, 900, 1350, 2400), fn=_vanish), focus=[.5, .6], cap=.86)


# ---------------------------------------------------------------- 6. lights: wisps lead the hiker in circles; a big Pukwudgie peeks from behind the trunk
def _lights(ts, t):
    o = ""
    cx, cy = 820, 1640
    for i in range(3):
        a = t * .9 + i * 2.09; o += wisp(cx + cs(a) * 330, cy + sn(a) * 70 - 24 * i + 20 * sn(t * 1.7 + i), t, 1.8 - .2 * i, ("#9ff0c0", "#c8ffd8", "#7fe8b0")[i], i)
    k = ease((ts - 3.2) / 1.4)
    o += pukwudgie(955, 2330, 2.3, t, "peek", flip=True, look=(-.7, .1), grin=.9 * k, feet=False) + eyes_in_dark(1010, 1720 + 6 * sn(t), t, 1.0) * 0
    o += human(300, 2200, 1.22, t, "walk" if False else "stand", hold="lantern", look=(.7 * sn(t * .7 + 1) + .3, -.1), **HIKER)
    return o


SCENES["lights"] = dict(
    bg=sky("#0a0e1e", "#244a50") + stars(66, 90, 800) + streaks(700, 1500, "#0e2230", 9, 17, .7) + pines(1560, "#08161c", 15, 380, 700, 100, sd=6) + maple(140, 1600, 700, "#0a1216", "#6a7a2a", 10, 7),
    mid=swamp(1600, "#1a3a40", "#060c0e", "#5aa0a0", 11) + mist(1640, "#6aa8a0", .38, 60) + earth(2040, "#12201c", "#060a0a", "#7a9a6a", 12) + ferns(2080, "#0a1c16", 16, 14, 200),
    fg=sh("M830,2440 Q880,1600 900,900 L960,-40 L1260,-40 Q1300,1000 1330,1800 Q1360,2200 1400,2440Z", "#0c0e0c", "bark", (800, -40, 1400, 2440), 21, 6, sx=30, sy=5) + cattails_static() + ferns(2440, "#040808", 10, 16, 280),
    glow=glow(820, 1640, 700, "#7fffc0", .2) + glow(300, 2000, 420, "#ffb050", .14),
    actor=dict(box=(0, 1000, 1350, 2400), fn=_lights), focus=[.55, .68], cap=.13)




# ---------------------------------------------------------------- 7. watch: the Pukwudgie beckons us, eyes all around in the fog
def _watch(ts, t):
    o = "".join(eyes_in_dark(x, y, t + i * 1.3, s_) for i, (x, y, s_) in enumerate(((180, 1560, 1.4), (1190, 1480, 1.6), (120, 1180, .9), (1250, 1250, 1.0), (60, 1760, 1.8))))
    k = ease(ts / 1.0)
    o += pukwudgie(675, 2110, 2.2, t, "beckon", look=(0, 0), grin=.6 + .3 * sn(t * 1.3), k=k)
    o += wisp(1020 + 20 * sn(t * .8), 1480 + 20 * sn(t * 1.1), t, 1.5, "#9ff0c0")
    return o


SCENES["watch"] = dict(
    bg=sky("#060a16", "#1a3a44") + stars(67, 100, 900) + streaks(600, 1300, "#0c1c2c", 10, 18, .8) + pines(1460, "#071418", 16, 420, 800, 110, sd=6) + pines(1660, "#06101a", 17, 320, 620, 90, sd=3) + maple(1250, 1700, 800, "#0a1014", "#4a5a2a", 13, 6),
    mid=swamp(1700, "#163038", "#050a0c", "#4a8a90", 14) + mist(1720, "#5a98a0", .42, 70) + earth(2060, "#0e1a18", "#050808", "#6a8a6a", 15) + ferns(2100, "#081814", 14, 18, 200),
    fg=cattails_static() + cattails(0, 2440, 380, 14, "#04070a", 11, 600, 1400) + ferns(2440, "#030708", 10, 19, 300), glow=glow(1020, 1480, 700, "#7fffc0", .22) + glow(675, 1500, 600, "#a0ffd0", .08),
    actor=dict(box=(0, 900, 1350, 2400), fn=_watch), focus=[.5, .6], cap=.86)
