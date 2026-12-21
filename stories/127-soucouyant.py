"""Scenes for 127-soucouyant (the Soucouyant, Trinidad). Animated: the Soucouyant (new rigs soucouyant() and fireball()), the old woman by day (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def cottage(x, y, s=1.0, wall="#3a6a78", roof="#8a3a32", lit="#f3c555"):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-190,0 v60 M0,0 v60 M190,0 v60" stroke-width="26" fill="none"/>'
            f'<rect x="-220" y="-250" width="440" height="250" fill="{wall}"/><path d="M-270,-240 L0,-400 L270,-240Z" fill="{roof}"/>'
            f'<rect x="-170" y="-190" width="110" height="110" fill="{lit}"/><path d="M-115,-190 v110 M-170,-135 h110" fill="none"/><rect x="50" y="-180" width="100" height="180" fill="#3a2418"/></g>')


def village(y, seed=1):
    return (cottage(170, y, .9) + cottage(700, y + 90, .75, "#7a6a3a", "#3a5a48", "#1c2030") + cottage(1180, y + 20, .85, "#7a3a5a", "#3a3446")
            + coconut_palm(440, y + 90, 620, "#10261e", seed) + coconut_palm(980, y + 100, 520, "#10261e", seed + 1))


def mortar(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {OUT}><path d="M-150,-230 Q-130,-80 -70,-60 L-100,0 H100 L70,-60 Q130,-80 150,-230Z" fill="#8a5a30"/>'
            '<ellipse cx="0" cy="-230" rx="150" ry="40" fill="#3a2414"/><path d="M-118,-160 H118" fill="none" stroke="#5a3418" stroke-width="14"/></g>')


def draped(x, y, k):
    """The shed skin: a soft cloth-like shawl going into the mortar."""
    return (f'<g transform="translate({x},{y}) scale({k:.2f})" {OUT}><path d="M-120,0 Q-90,-70 0,-60 Q90,-72 124,4 Q150,110 104,150 Q96,70 60,36 Q0,60 -60,34 Q-90,70 -100,130 Q-150,90 -120,0Z" fill="#8a5a44"/>'
            '<path d="M-60,-30 q50,24 120,-2 M-90,20 q14,40 -6,70" fill="none" stroke="#5a3428" stroke-width="7"/></g>')


# 1. a ball of fire sails over the village
def _ball(ts, t):
    x = -150 + 330 * ts
    y = 780 + 120 * sn(ts * 2.1)
    return fireball(x, y, 1.3, t, 1, .25 * math.cos(ts * 2.1), look=(.5, .8))


SCENES["fireball"] = dict(bg=sky("#080a20", "#2e2a50") + stars(31, 90, 1200) + moon(1080, 420, 100), mid=ground(1900, "#1a2a20") + village(1840, 3),
                          fg=grass(2360, "#0e1a12", 32, 16), glow="", actor=dict(box=(0, 0, 1350, 1600), fn=_ball), focus=[.5, .4])


# 2. by day: a quiet old woman at the edge of the village
def _old(ts, t):
    return human(600, 2180, 1.9, t, "stand" if ts < 1.8 else "wave", coat="#4a6a8a", pants="#3a3a5a", skirt="#6a3a5a", hair="#d8d4cc", longhair=True,
                 skin="#9a6a48", look=(sn(t * 1.3) * .8, 0))


SCENES["village"] = dict(bg=sky("#3a5a8a", "#f0a868") + glow(1100, 1200, 700, "#ffe0a0", .5) + f'<circle cx="1100" cy="1300" r="150" fill="#ffd878" {OUT}/>',
                         mid=ground(1650, "#4a6a34") + cottage(300, 1640, 1.35, "#3a7a80", "#a84a34", "#2a3040") + coconut_palm(1080, 1700, 700, "#1c4a30", 5) + bush(120, 2000, 2.0, "#2a5a30") if False else
                         ground(1650, "#4a6a34") + cottage(300, 1640, 1.35, "#3a7a80", "#a84a34", "#2a3040") + coconut_palm(1080, 1700, 700, "#1c4a30", 5),
                         fg=grass(2360, "#2a4a22", 33, 18), glow="", actor=dict(box=(200, 1200, 1100, 2300), fn=_old), focus=[.45, .72], fog=False)


# 3. night: she sheds her skin into the mortar and rises as flame
def _shed(ts, t):
    k = ease((ts - .6) / 1.4)
    if ts < .9:
        o = human(470, 2160, 1.9, t, "scared", coat="#4a6a8a", pants="#3a3a5a", skirt="#6a3a5a", hair="#d8d4cc", longhair=True, skin="#9a6a48", expr="grin")
    else:
        o = soucouyant(470, 2160 - 160 * ease((ts - 1.2) / 2.0), 1.9, t, "rise", look=(.6, 0))
    o += mortar(1010, 2160, 1.3)
    if ts >= .9:
        o += draped(460 + 550 * k, 1500 + 330 * k - 220 * sn(math.pi * k), 1.2 - .3 * k)
    if .85 < ts < 1.05:
        o += glow(470, 1650, 700, "#ffd060", .9)
    return o


SCENES["skin"] = dict(bg='<rect width="1350" height="2400" fill="#2a1a24"/>' + "".join(f'<path d="M{x},0 V1900" stroke="#1c1018" stroke-width="10"/>' for x in range(80, 1350, 150))
                      + f'<rect x="760" y="480" width="400" height="440" fill="#141a3a" {OUT}/><path d="M960,480 v440 M760,700 h400" stroke="#5a3a24" stroke-width="22"/>' + moon(1070, 580, 50),
                      mid=f'<rect x="-20" y="1960" width="1400" height="460" fill="#4a3220" {OUT}/>', fg="", glow="",
                      actor=dict(box=(0, 300, 1350, 2400), fn=_shed), focus=[.45, .62], fog=False)


# 4. she flies over the rooftops
def _fly(ts, t):
    x = 1450 - 330 * ts
    y = 900 + 170 * sn(ts * 2.6)
    return fireball(x, y, 1.9, t, -1, .5 * math.cos(ts * 2.6), look=(-.8, .5))


SCENES["flight"] = dict(bg=sky("#0c0a24", "#4a2a50") + stars(34, 90, 1300) + moon(280, 480, 130),
                        mid=ground(2150, "#141c18") + cottage(250, 2060, 1.2) + cottage(820, 2140, 1.05, "#7a6a3a", "#3a5a48") + cottage(1250, 2000, .9, "#7a3a5a", "#3a3446")
                        + coconut_palm(1100, 1960, 500, "#0c1e18", 7), fg="", glow="", actor=dict(box=(0, 0, 1350, 1800), fn=_fly), focus=[.5, .42])


# 5. through the keyhole, beside a sleeper
def _key(ts, t):
    k = ease(ts / 2.2)
    o = fireball(1000 - 430 * ease((ts - 1.0) / 2.5), 900 + 500 * ease((ts - 1.0) / 2.5) + sn(t * 3) * 16, .18 + .75 * k, t, -1, .9, face=ts > 1.2, look=(-1, 1))
    br = sn(t * 1.7) * 8
    o += (f'<g {OUT}><path d="M60,1900 Q300,{1760 + br:.0f} 640,{1800 + br:.0f} L900,1900 V2080 H60Z" fill="#3a5a8a"/>'
          '<ellipse cx="220" cy="1800" rx="130" ry="56" fill="#e8e4d8"/><circle cx="250" cy="1750" r="78" fill="#9a6a48"/><path d="M172,1746 Q180,1660 262,1668 Q320,1672 326,1720 Q260,1700 232,1712 Q200,1730 172,1746Z" fill="#1c1410"/>'
          '<path d="M222,1752 q16,10 32,0 M276,1752 q14,9 28,0 M250,1796 q14,6 28,0" fill="none" stroke-width="5"/></g>')
    if ts > 3.2:
        o += '<circle cx="520" cy="1850" r="26" fill="#2a4ae0" opacity=".85"/>' + glow(520, 1850, 90, "#5a7aff", .7)
    return o


_door = (f'<rect x="840" y="480" width="420" height="1560" fill="#6a4428" {OUT}/><rect x="890" y="540" width="320" height="560" fill="#5a3820" {OUT}/><rect x="890" y="1180" width="320" height="780" fill="#5a3820" {OUT}/>'
         f'<circle cx="1000" cy="860" r="62" fill="#c9a24a" {OUT}/><circle cx="1000" cy="848" r="20" fill="#0b0610"/><path d="M1000,854 l-18,48 h36Z" fill="#0b0610"/>')
SCENES["keyhole"] = dict(bg='<rect width="1350" height="2400" fill="#181830"/>' + f'<rect x="120" y="420" width="380" height="420" fill="#101838" {OUT}/><path d="M310,420 v420 M120,630 h380" stroke="#4a3020" stroke-width="20"/>' + moon(410, 520, 48),
                         mid=f'<rect x="-20" y="2040" width="1400" height="380" fill="#3a2a1e" {OUT}/>' + _door + f'<rect x="20" y="1960" width="920" height="90" fill="#6a4428" {OUT}/>', fg="",
                         glow=glow(1000, 860, 260, "#ff8a2a", .4), actor=dict(box=(0, 500, 1350, 2400), fn=_key), focus=[.55, .55], fog=False)


# 6. rice by the door: she must count every grain (then the sun comes up)
def _rice_floor():
    r = random.Random(36); o = ""
    for _ in range(330):
        x, y = r.gauss(830, 210), r.gauss(2170, 80)
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="15" ry="7" fill="#f4f0e2" stroke="#8a8068" stroke-width="2" transform="rotate({r.randint(0, 180)} {x:.0f} {y:.0f})"/>'
    return o


def _count(ts, t):
    o = soucouyant(480, 2150, 1.9, t, "count" if ts < 3.6 else "shock", look=(.8, .8) if ts < 3.6 else (1, -.6))
    n = 1 + int(ts * 37)
    o += f'<text x="1010" y="{1650 + sn(t * 5) * 8:.0f}" font-size="130" font-weight="bold" fill="#ffe9a0" stroke="#0d0f15" stroke-width="10" paint-order="stroke" text-anchor="middle">{n}...</text>'
    k = ease((ts - 2.6) / 1.6)
    if k > 0:
        o = glow(1250, 700, 1100, "#ffe29a", .8 * k) + o
    return o


SCENES["rice"] = dict(bg=sky("#141030", "#7a4a5a") + stars(35, 50, 700),
                      mid=ground(1900, "#3a3a2c") + cottage(330, 1880, 2.0, "#2e5a66", "#7a342c", "#1c2030") + _rice_floor(), fg="", glow="",
                      actor=dict(box=(0, 0, 1350, 2400), fn=_count), focus=[.5, .75], fog=False)


# 7. salt in the mortar: she cannot get her skin back
def _salt(ts, t):
    o = soucouyant(1030, 2170, 1.6, t, "shock", flip=True, look=(-1, 0)) if ts > 1.1 else ""
    o += mortar(480, 2000, 1.9) + draped(470, 1540, 1.5)
    a = -20 - 75 * ease(ts / .8)
    o += (f'<g transform="translate(300,900) rotate({-a:.0f})" {OUT}><path d="M-90,-130 H90 L110,110 Q0,150 -110,110Z" fill="#e8e0c8"/><text x="0" y="30" font-size="74" font-weight="bold" fill="#3a2a20" stroke="none" text-anchor="middle">SALT</text></g>')
    if ts > .6:
        r = random.Random(int(t * 12))
        for k in range(90):
            u = r.random()
            o += f'<circle cx="{380 + u * 90 + r.uniform(-30, 30):.0f}" cy="{920 + u * 620 + r.uniform(-20, 20):.0f}" r="{r.choice([6, 8, 10])}" fill="#fff"/>'
    return o


SCENES["salt"] = dict(bg='<rect width="1350" height="2400" fill="#221626"/>' + glow(480, 1500, 900, "#3a4a9a", .5),
                      mid=f'<rect x="-20" y="2000" width="1400" height="420" fill="#4a3220" {OUT}/>', fg="", glow="",
                      actor=dict(box=(0, 500, 1350, 2400), fn=_salt), focus=[.45, .65], fog=False)
