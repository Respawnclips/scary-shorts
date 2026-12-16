"""Scenes for 112-flying-canoe (La Chasse-galerie, Quebec). Animated: the flying canoe with paddlers,
the homesick lumberjack, the devil, dancers and a fiddler, the drunk steersman."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))

JACK = dict(coat="#8a3030", pants="#2a2a34", hair="#6a3a1a", beard="#6a3a1a")


def night(seed, mx=1050, my=420, r=110):
    return sky("#0a1030", "#3a4a7a") + stars(seed, 100, 1500) + moon(mx, my, r)


def forest(y=1650, seed=4):
    return pineline(y, "#1c2c3c", seed, 260, 520) + snow(y - 30) + pineline(y + 120, "#122028", seed + 1, 240, 420, 290)


def _camp(ts, t):
    o = flying_canoe(40 + 170 * ts, 1210 - 22 * ts, .72, t, tilt=-6)
    o += campfire(720, 2130, 1.5, t) + glow(720, 2030, 420, "#ff9a3a", .4)
    o += human(420, 2200, 1.45, t, "point" if ts > 1.5 else "stand", look=(1, -1), expr="shocked" if ts > 1.5 else "calm", **JACK)
    o += human(1020, 2200, 1.4, t + 1, "stand", flip=True, coat="#2c5a4a", hat=True, look=(1, -1))
    return o + snow_particles(t, 60, 3)


SCENES["camp"] = dict(bg=night(11, 700, 1060, 170) + pineline(1750, "#1c2c3c", 4, 200, 380) + snow(1720),
                      mid=cabin(1120, 1900, 1.0), glow="", fg=pine(70, 2420, 900, "#0e1a1e") + pine(1300, 2440, 760, "#0e1a1e"),
                      actor=dict(box=(0, 750, 1350, 2400), fn=_camp), focus=[.45, .67])


def _longing(ts, t):
    o = campfire(860, 2150, 1.4, t) + glow(860, 2050, 460, "#ff9a3a", .42)
    o += human(420, 2230, 2.0, t, "stand", look=(.8, -1), expr="sad", **JACK)
    u = ease((ts - .5) / .9)
    if u > 0:
        o += f'<g opacity="{u:.2f}"><g fill="#e8eef8" stroke="#0d0f15" stroke-width="6"><circle cx="520" cy="1400" r="26"/><circle cx="590" cy="1320" r="42"/><ellipse cx="820" cy="1010" rx="330" ry="270"/></g>'
        o += farmhouse(960, 1180, .42) + human(720, 1220, .95, t, "wave", coat="#4a6aa8", skirt="#4a6aa8", longhair=True, hair="#c89a4a", look=(-1, 0), expr="grin")
        for i in range(3):
            v = (t * .4 + i / 3) % 1
            hx, hy = 850 + sn(v * 6 + i) * 40, 1000 - v * 180
            o += f'<path d="M{hx:.0f},{hy + 26:.0f} q-52,-32 -26,-56 q18,-14 26,8 q8,-22 26,-8 q26,24 -26,56Z" fill="#e0485a" opacity="{1 - v:.2f}" stroke="#0d0f15" stroke-width="4"/>'
        o += '</g>'
    return o + snow_particles(t, 60, 8)


SCENES["longing"] = dict(bg=night(21, 160, 380, 80) + forest(1700, 6), mid="", glow="", fg=pine(1320, 2440, 1000, "#0e1a1e"),
                         actor=dict(box=(0, 600, 1350, 2350), fn=_longing), focus=[.55, .5])


def _devil(ts, t):
    o = campfire(640, 2160, 1.6, t) + glow(640, 2000, 520, "#ff5a2a", .5)
    for i in range(10):
        v = (t * .7 + i / 10) % 1
        o += f'<circle cx="{930 + sn(i * 2.1 + t) * 190:.0f}" cy="{2150 - v * 800:.0f}" r="{40 * (1 - v) + 8:.0f}" fill="#8a2a3a" opacity="{.5 * (1 - v) * cl(2.2 - ts * .4):.2f}"/>'
    a = ease(ts / .7)
    o += f'<g opacity="{a:.2f}">' + devilman(960, 2200, 2.0, t, "point" if 1.2 < ts < 6 else "reach", flip=True, look=(1, 0)) + '</g>'
    o += human(290, 2230, 1.8, t, "scared" if ts < 1.6 else ("reach" if ts < 4 else "stand"), look=(1, 0), expr="scared" if ts < 4 else "calm", **JACK)
    if ts > 3.2:
        u = ease((ts - 3.2) / 1.8)
        o += flying_canoe(560, 1520 - 520 * u, .62, t, tilt=-4 * u, empty=True, trail=u > .2)
    return o + snow_particles(t, 50, 14)


SCENES["devil"] = dict(bg=night(31, 180, 380, 80) + church(1020, 1800, .7) + forest(1850, 9), mid="", glow="", fg="",
                       actor=dict(box=(0, 700, 1350, 2400), fn=_devil), focus=[.55, .66])


def _town():
    o = f'<path d="M-20,1900 Q340,1840 675,1900 T1370,1880 V2420 H-20Z" fill="#cfd9e6" {OUT}/>'
    o += f'<path d="M-20,2260 Q300,2080 700,2180 T1370,2040 L1370,2180 Q900,2240 700,2310 T-20,2420Z" fill="#6a8ab8" {OUT}/>'
    o += church(980, 2010, .65) + farmhouse(240, 2020, .42) + farmhouse(520, 1970, .34) + farmhouse(680, 2100, .4) + farmhouse(1240, 2040, .34)
    return o


def _flight(ts, t):
    o = clouds(7, "#46548a", 5, 1500, .5)
    o += flying_canoe(260 + 135 * ts, 1090 - 190 * sn(cl(ts / 5) * math.pi), 1.0, t, tilt=-10 * math.cos(cl(ts / 5) * math.pi))
    return o + snow_particles(t, 60, 23, 200, -900)


SCENES["flight"] = dict(bg=night(41, 700, 620, 250) + pineline(1900, "#1c2c3c", 12, 160, 320) + _town(), mid="", glow="", fg="",
                        actor=dict(box=(0, 0, 1350, 1800), fn=_flight), focus=[.55, .42])


def _fiddle(x, y, t):
    a = sn(t * 9) * 26
    return (human(x, y, 1.6, t, "stand", coat="#34507a", hat=True, mustache="#2a1c14", look=(-1, 0), expr="grin")
            + f'<g transform="translate({x - 30},{y - 470}) rotate(18)" {OUT}><ellipse cx="0" cy="0" rx="44" ry="62" fill="#a85a24"/><rect x="-9" y="-150" width="18" height="96" fill="#3a2418"/>'
            f'<path d="M-100,{-20 + a:.0f} L100,{30 + a:.0f}" stroke="#e8dcc0" stroke-width="9"/></g>')


def _party(ts, t):
    o = _fiddle(1130, 2060, t)
    drunk = ts > 2.6
    o += human(330 + sn(t * 2.2) * 80, 2210, 1.85, t, "dance", look=(1, 0), **JACK)
    o += human(700 - sn(t * 2.2) * 60, 2200, 1.75, t + .45, "dance", coat="#4a6aa8", skirt="#4a6aa8", longhair=True, hair="#c89a4a", look=(-1, 0))
    if drunk:
        x = 1000
        o += f'<g transform="rotate({sn(t * 2.6) * 11:.1f},{x},2290)">' + human(x, 2290, 1.55, t, "wave", coat="#2c5a4a", hair="#2a1c14", beard="#2a1c14", skin="#e0a890", look=(sn(t * 3), .6), expr="grin")
        o += f'<g transform="translate({x + 160},1820) rotate({sn(t * 8) * 18:.0f})" {OUT}><path d="M-20,-10 h40 v100 h-40Z M-9,-52 h18 v44 h-18Z" fill="#3a6a3a"/></g></g>'
    for i, (nx, ny) in enumerate(((180, 1100), (520, 900), (900, 1050), (1180, 870))):
        yy = ny + sn(t * 3 + i) * 40
        o += f'<g {OUT}><ellipse cx="{nx}" cy="{yy:.0f}" rx="28" ry="21" fill="#ffe29a"/><path d="M{nx + 24},{yy:.0f} v-90 q34,8 34,40" fill="none" stroke="#ffe29a" stroke-width="10"/></g>'
    return o


def _hall():
    o = '<rect width="1350" height="2400" fill="#6a4428"/>'
    for y in range(120, 1750, 110):
        o += f'<path d="M-20,{y} H1370" stroke="#3a2414" stroke-width="8"/>'
    o += window(120, 560, 280, 340, "#22345e") + window(950, 560, 280, 340, "#22345e")
    o += glow(675, 700, 800, "#ffc060", .45)
    o += '<path d="M-20,380 Q340,520 675,380 Q1010,520 1370,380" fill="none" stroke="#2a5a3a" stroke-width="34"/>'
    o += f'<rect x="-20" y="1750" width="1390" height="670" fill="#8a5c34" {OUT}/>'
    for x in range(-300, 1800, 180):
        o += f'<path d="M{675 + (x - 675) * .5:.0f},1750 L{x},2420" stroke="#4a2e18" stroke-width="6"/>'
    return o


SCENES["party"] = dict(bg=_hall(), mid="", glow="", fg="", actor=dict(box=(0, 750, 1350, 2400), fn=_party), focus=[.55, .65], fog=False)


def _crash(ts, t):
    u = ease(ts / 2.4)
    hit = ts > 2.4
    if not hit:
        o = flying_canoe(120 + 640 * u, 600 + 620 * u * u, .72, t, tilt=360 * ease(ts / 2.2) + 20 * u, drunk=True, scared=ts > .8, speed=2.0)
    else:
        o = flying_canoe(770, 1300 + 60 * ease((ts - 2.4) / 1.5), .72, t * .15, tilt=42, scared=True, trail=False)
        a = ease((ts - 2.4) / .3)
        o += f'<g transform="translate(1040,1230) scale({a:.2f})"><path d="M0,-190 L46,-60 L170,-110 L90,10 L200,80 L60,72 L60,190 L-14,90 L-120,150 L-80,30 L-190,-20 L-60,-44 L-90,-160Z" fill="#fff0a0" stroke="#0d0f15" stroke-width="8"/></g>'
        for i in range(30):
            v = ((ts - 2.4) * .45 + i / 30) % 1
            o += f'<circle cx="{1040 + sn(i * 3.7) * (80 + 260 * v):.0f}" cy="{1100 + i * 17 + 700 * v:.0f}" r="{10 + i % 4 * 5}" fill="#eef4ff" opacity="{1 - v:.2f}"/>'
    return o + snow_particles(t, 70, 27, 300, -300)


SCENES["crash"] = dict(bg=night(51, 200, 420, 90) + forest(1900, 14), mid=pine(1090, 2150, 1750, "#173a34"), glow="", fg="",
                       actor=dict(box=(0, 0, 1350, 2100), fn=_crash), focus=[.62, .52])


def _end(ts, t):
    o = flying_canoe(250 + 105 * ts, 900 - 30 * ts, .55, t, tilt=-7)
    o += flying_canoe(880, 2030 + 0, .8, 0, empty=True, trail=False)
    o += human(420, 2250, 2.0, t, "wave" if ts > 2.4 else "stand", look=(sn(t * .8), -1 if ts < 2.4 else 0), expr="calm" if ts < 2.4 else "grin", **JACK)
    return o + snow_particles(t, 60, 33)


SCENES["end"] = dict(bg=night(61, 675, 720, 230) + forest(1780, 17), mid="", glow="", fg="",
                     actor=dict(box=(0, 500, 1350, 2350), fn=_end), focus=[.5, .6])
