"""Scenes for 115-vikram-vetala (India). Animated: King Vikram and the Vetala (hanging, riding his shoulder, flying)."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) * cl(v) * (3 - 2 * cl(v))


def king(x, y, s, t, mode="stand", flip=False, expr="calm", look=(1, 0)):
    return human(x, y, s, t, mode, coat="#b02a3a", pants="#efe2c0", skin="#b87a4e", hair="#14101a", crown=True, mustache="#14101a",
                 cape="#e0a030", flip=flip, expr=expr, look=look)


def carrying(x, y, s, t, mode="walk", talk=0.0, expr="calm", look=(1, 0), flip=False):
    """King with the Vetala clinging to his back, peering over his shoulder."""
    f = -1 if flip else 1
    bob = -abs(sn(t * 5.0)) * 10 * s if mode == "walk" else 0
    return (king(x, y, s, t, mode, flip=flip, expr=expr, look=look)
            + vetala(x - 74 * s * f, y - 268 * s + bob, .6 * s, t, "sit", flip=flip, talk=talk, look=(1, .3), alpha=.93))


def night(seed, mx=260, my=430, r=110):
    return sky("#0a0c2c", "#3a3a6a") + stars(seed, 100, 1500) + moon(mx, my, r)


def land(y=1750, col="#2a2438"):
    return f'<path d="M-20,{y} Q340,{y - 60} 675,{y} T1370,{y - 30} V2420 H-20Z" fill="{col}" {OUT}/>'


def temple(x, y, s=1.0, col="#1c1a34"):
    o = f'<g transform="translate({x},{y}) scale({s})" fill="{col}" {OUT}><rect x="-230" y="-200" width="460" height="200"/>'
    for i, w in enumerate((170, 135, 100, 66)):
        o += f'<path d="M{-w},{-200 - i * 110} Q{-w * .7:.0f},{-330 - i * 110} 0,{-340 - i * 110} Q{w * .7:.0f},{-330 - i * 110} {w},{-200 - i * 110}Z"/>'
    o += '<path d="M0,-670 v-70" stroke-width="12"/><path d="M-60,0 v-110 a60,60 0 0 1 120,0 v110Z" fill="#f0a840"/>'
    return o + '</g>'


def deadtree(bx=1150, by=1000, col="#3a2c34"):
    """Gnarled tree with one long branch at height by, reaching left."""
    return (f'<g {OUT} fill="{col}"><path d="M1080,2200 Q1180,1700 1130,1300 Q1100,900 1210,500 L1300,520 Q1240,900 1300,1300 Q1360,1800 1420,2200Z"/>'
            f'<path d="M1180,{by - 30} Q960,{by - 130} 720,{by - 40} Q520,{by + 10} 380,{by - 70} L388,{by - 44} Q520,{by + 50} 730,{by + 16} Q960,{by - 56} 1170,{by + 70}Z"/>'
            f'<path d="M620,{by - 26} q-60,-120 -30,-220 M960,{by - 86} q-20,-150 -130,-230 M1240,700 q-120,-70 -130,-230 M1270,640 q80,-90 90,-250" fill="none" stroke="{col}" stroke-width="30"/></g>')


def _tree(ts, t):
    o = vetala(740, 760, 1.25, t, "hang", look=(-1, .3))
    stop = ts > 2.6
    o += king(60 + 165 * min(ts, 2.6), 2150, 1.4, t, "point" if stop else "walk", look=(1, -1), expr="shocked" if stop else "calm")
    return o


SCENES["tree"] = dict(bg=night(151) + temple(230, 1760, .6) + land(1740), mid=deadtree(by=760) + bare_tree(120, 1800, 520, "#1c1a30") + fog(1700, 420, op=.4),
                      fg=grass(2370, "#1a1c2c", 152, 16), glow=glow(740, 1090, 420, "#8fffe0", .28),
                      actor=dict(box=(0, 550, 1350, 2250), fn=_tree), focus=[.55, .55])


def _rule(ts, t):
    o = vetala(720, 420, 2.0, t, "hang", look=(-.9, .5), talk=1.0 if 1.4 < ts < 3.4 else 0.0)
    shh = ts > 3.4
    o += king(440, 2330, 2.1, t, "stand", look=(1, -1), expr="scared" if shh else "calm")
    if shh:
        a = ease((ts - 3.4) / .3)
        o += (f'<g transform="translate(400,1150) scale({a:.2f})" {OUT}><ellipse rx="190" ry="130" fill="#efe8dc"/><path d="M40,110 L90,210 L110,90Z" fill="#efe8dc"/>'
              '<text x="0" y="36" font-size="100" font-weight="bold" fill="#8a1a22" stroke="none" text-anchor="middle">SHH!</text></g>')
    return o


SCENES["rule"] = dict(bg=night(153, 1140, 1150, 130) + land(2050), mid=deadtree(by=420), fg="", glow=glow(720, 960, 560, "#8fffe0", .3),
                      actor=dict(box=(0, 200, 1350, 2400), fn=_rule), focus=[.52, .55])


def _carry(ts, t):
    o = carrying(120 + 135 * ts, 2180, 1.6, t, "walk")
    for i in range(6):
        fx, fy = 140 + 230 * i + 40 * sn(t + i), 1150 + 190 * sn(t * 1.3 + i * 2)
        o += glow(fx, fy, 46, "#e8ff9a", .8)
    return o


SCENES["carry"] = dict(bg=night(155, 900, 900, 210) + temple(1100, 1780, .8) + temple(180, 1760, .5) + land(1750),
                       mid=bare_tree(80, 1950, 720, "#14122a") + bare_tree(520, 1800, 380, "#1c1a34") + fog(1750, 420, op=.45),
                       fg=grass(2370, "#1a1c2c", 156, 18), glow="", actor=dict(box=(0, 880, 1350, 2300), fn=_carry), focus=[.5, .66])


def _story(ts, t):
    talking = ts < 4.6
    o = carrying(480, 2760, 3.0, t, "stand", talk=1.0 if talking else 0.0, look=(-1, -.2), expr="scared" if ts > 4.6 else "calm")
    a = ease(ts / .6)
    o += f'<g opacity="{a:.2f}" transform="translate(760,720)"><g fill="#efe8dc" {OUT}><circle cx="-290" cy="310" r="24"/><circle cx="-230" cy="250" r="40"/><ellipse rx="380" ry="240"/></g>'
    if ts < 4.0:
        for i, c in enumerate(("#2f6aa3", "#3d8a5a", "#8a3a6a")):
            o += human(-200 + i * 200, 150, .72, t + i, "wave" if int(t) % 3 == i else "stand", coat=c, skin="#b87a4e", look=(0, 0))
        o += '</g>'
    else:
        o += f'<text x="0" y="90" font-size="260" font-weight="bold" fill="#8a1a22" text-anchor="middle" transform="rotate({sn(t * 5) * 7:.0f})">?</text></g>'
    if ts > 4.6:
        for i in range(5):
            v = (t * .9 + i / 5) % 1
            o += f'<path d="M{150 + i * 260},{1350 - 120 * v:.0f} l30,70 l-34,6 l36,90" fill="none" stroke="#ff4a3a" stroke-width="16" opacity="{1 - v:.2f}"/>'
    return o


SCENES["story"] = dict(bg=night(157, 180, 330, 80) + temple(1150, 1900, .7) + land(1880), mid=fog(1750, 500, op=.4), fg="", glow="",
                       actor=dict(box=(0, 250, 1350, 2400), fn=_story), focus=[.5, .55])


def _fly(ts, t):
    speak = ts < 1.3
    u = ease((ts - 1.2) / 2.2)
    o = ""
    if ts < 1.2:
        o += carrying(460, 2200, 1.6, t, "stand", expr="sing", look=(1, 0))
    else:
        o += king(460, 2200, 1.6, t, "reach", look=(1, -1), expr="shocked")
        if u < 1:
            o += vetala(300 + 520 * u, 1500 - 780 * u - 200 * sn(u * math.pi), .9, t, "fly")
        else:
            o += vetala(760, 700, 1.05, t, "hang", look=(-1, .5), talk=1.0)
    if speak:
        o += (f'<g transform="translate(520,1000)" {OUT}><ellipse rx="210" ry="120" fill="#efe8dc"/><path d="M-50,100 L-80,200 L30,115Z" fill="#efe8dc"/>'
              '<text x="0" y="50" font-size="150" font-weight="bold" fill="#17120d" stroke="none" text-anchor="middle">!</text></g>')
    return o


SCENES["fly"] = dict(bg=night(159, 200, 520) + land(1800), mid=deadtree(by=700), fg=grass(2370, "#1a1c2c", 160, 14),
                     glow="", actor=dict(box=(0, 450, 1350, 2300), fn=_fly), focus=[.52, .55])


def _again(ts, t):
    o = ""
    n = int(ts / .42)
    for i in range(min(n, 24)):
        x, y = 150 + (i % 8) * 150, 560 + (i // 8) * 130
        o += f'<path d="M{x},{y - 40} v80 M{x + 28},{y - 40} v80" stroke="#e8e0c8" stroke-width="14"/>' if i % 4 != 3 else f'<path d="M{x - 340},{y + 26} L{x + 30},{y - 26}" stroke="#ff5a3a" stroke-width="14"/><path d="M{x},{y - 40} v80" stroke="#e8e0c8" stroke-width="14"/>'
    u = (ts % 3.0) / 3.0
    o += vetala(990, 900, .7, t, "hang", look=(-1, .4)) if u < .45 else ""
    if u < .45:
        o += king(200 + 1300 * u, 2180, 1.45, t, "walk", look=(1, -1))
    else:
        o += carrying(785 - 1100 * (u - .45), 2180, 1.45, t, "walk", flip=True, talk=1.0, expr="sad")
    return o


SCENES["again"] = dict(bg=sky("#140c2c", "#6a3a5a") + stars(161, 60, 900) + land(1780), mid=deadtree(by=900) + temple(180, 1800, .55),
                       fg=grass(2370, "#1a1c2c", 162, 14), glow="", actor=dict(box=(0, 450, 1350, 2300), fn=_again), focus=[.5, .6])


def _warn(ts, t):
    a = ease((ts - 2.0) / 1.2)
    o = campfire(1030, 2080, 1.6, t) + glow(1030, 1980, 520, "#ff8a3a", .45)
    o += (f'<g opacity="{a:.2f}" transform="translate(1040,1980)"><path d="M-170,0 Q-190,-420 -60,-540 Q-90,-680 10,-700 Q110,-690 90,-540 Q210,-430 180,0Z" fill="#14101e" {OUT}/>'
          f'<ellipse cx="-24" cy="-620" rx="16" ry="{9 if (t % 2.6) > .15 else 2}" fill="#ff4a2a"/><ellipse cx="44" cy="-620" rx="16" ry="{9 if (t % 2.6) > .15 else 2}" fill="#ff4a2a"/></g>')
    stop = ts > 3.0
    o += carrying(200 + 70 * min(ts, 3.0), 2250, 1.75, t, "stand" if stop else "walk", talk=1.0 if stop else 0.0,
                  expr="shocked" if stop else "calm", look=(1, 0))
    return o


SCENES["warn"] = dict(bg=night(163, 250, 500, 100) + temple(720, 1800, 1.0) + land(1780), mid=bare_tree(1290, 1950, 760, "#14122a") + fog(1650, 400, op=.35),
                      fg="", glow="", actor=dict(box=(0, 900, 1350, 2400), fn=_warn), focus=[.52, .62])
