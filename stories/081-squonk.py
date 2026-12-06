"""Scenes for 081-squonk. Animated: the hunter (human rig), the squonk (squonk() rig: sobbing, walking, dissolving), the sack."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
HUNT = dict(coat="#6a4a2a", pants="#3a3a2a", hair="#3a2418", hat=True, beard="#3a2418")


def night(seed):
    return sky("#0c1428", "#2f4048") + stars(seed, 50, 900) + moon(200, 300, 85)


def hemlocks(seed, base=1800, n=7, col="#0f1f1a"):
    s = ''
    for i in range(n):
        x = 80 + i * 190 + (seed + i * 37) % 60
        s += pine(x, base, 900 + (seed * (i + 3)) % 500, col, seed + i)
    return s


def drops(t, x0, x1, y, n=9):
    s = ''
    for i in range(n):
        u = (t * .6 + i * .13) % 1
        s += f'<ellipse cx="{x0 + (x1 - x0) * i / (n - 1):.0f}" cy="{y + 10 * sn(i * 2):.0f}" rx="{14 - u * 4:.0f}" ry="{7 - u * 2:.0f}" fill="#9fd4ff" opacity=".8" stroke="#2a5a80" stroke-width="3"/>'
    return s


def forest_bg(seed, base=1850):
    return night(seed) + hemlocks(seed, base - 120, 7, "#0b1814") + ground(base, "#2a3a2c", seed + 1) + hemlocks(seed + 5, base + 80, 4, "#14271e")


# 0 trail: hunter follows wet drops
def _trail(ts, t):
    x = 120 + cl(ts / 5) * 600
    return (drops(t, 200, 1150, 2290) + human(x, 2200, 1.55, t, "walk", hold="lantern", look=(1, 1), **HUNT))


SCENES["trail"] = dict(bg=forest_bg(8101), mid='', fg=grass(2340, "#1a2e22", 8102, 30), glow=glow(700, 2000, 500, "#ffd98a", .15),
                       actor=dict(box=(0, 1300, 1350, 2400), fn=_trail))


# 1 woods: the squonk shuffles between the trees
def _woods(ts, t):
    x = 1250 - cl(ts / 5) * 520
    return squonk(x, 2000, .9, t, "walk", look=(-1, 0))


SCENES["woods"] = dict(bg=forest_bg(8103, 1750), mid='', fg=f'<g {OUT}>' + trunk(980, 220, "#1c2a22", 12) + '</g>',
                       glow='', actor=dict(box=(300, 1400, 1350, 2300), fn=_woods))


# 2-3 sob: close-up of the sobbing squonk, tears and wet trail
def _sob(ts, t):
    return squonk(700, 2150, 1.9, t, "stand", look=(sn(t), 0)) + drops(t, 150, 1200, 2290, 8)


SCENES["sob"] = dict(bg=night(8104) + ground(1900, "#2a3a2c", 8105) + hemlocks(8104, 1800, 5, "#0b1814"), mid='', fg='',
                     glow=glow(600, 1800, 600, "#9fd4ff", .15), actor=dict(box=(0, 1300, 1350, 2400), fn=_sob))


def sack(x, y, s, shake, flat):
    sy = 1 - .55 * flat
    return (f'<g transform="translate({x + shake:.0f},{y}) scale({s},{s * sy:.3f})" {OUT}><path d="M-120,0 Q-160,-200 -60,-330 L-40,-350 H40 L60,-330 Q160,-200 120,0Z" fill="#b89a6a"/>'
            '<path d="M-48,-350 q48,-34 96,0" fill="none" stroke-width="6"/><path d="M-30,-310 l60,0 M-90,-120 q60,30 130,-10" fill="none" stroke-width="4" opacity=".5"/></g>'
            f'<path d="M{x - 40 + shake:.0f},{y - 340 * s * sy:.0f} q40,-40 80,0" fill="none" stroke="#3a2a18" stroke-width="12"/>')


# 4-5 sack: the sack jumps and sobs, then goes slack
def _sack(ts, t):
    flat = cl((ts - 3) / 2.5)
    sh = sn(t * 30) * 14 * (1 - flat)
    return (sack(800, 2160, 1.6, sh, flat)
            + human(300, 2200, 1.65, t, "reach" if ts < 3 else "stand", expr="grin" if ts < 3 else "shocked", look=(1, 1), **HUNT))


SCENES["sack"] = dict(bg=forest_bg(8106, 1800) , mid='', fg='', glow='', actor=dict(box=(0, 1300, 1350, 2400), fn=_sack))


# 6 puddle: only a puddle and bubbles; the squonk melts
def _puddle(ts, t):
    k = cl((ts - .3) / 3.5)
    pud = f'<ellipse cx="760" cy="2250" rx="{120 + 260 * k:.0f}" ry="{26 + 40 * k:.0f}" fill="#7ab4e0" {OUT}/>'
    return (pud + squonk(760, 2230, 1.5, t, "stand", k=k) + sack(1130, 2230, 1.0, 0, .9)
            + human(260, 2200, 1.65, t, "scared", expr="shocked", look=(1, 1), **HUNT))


SCENES["puddle"] = dict(bg=forest_bg(8107, 1850), mid='', fg='', glow='', actor=dict(box=(0, 1300, 1350, 2400), fn=_puddle))


# 7-8 end: a new squonk sobs among the trees while the hunter looks back
def _end(ts, t):
    return (squonk(1000, 2050, 1.0, t, "stand", look=(-1, 0)) + drops(t, 250, 900, 2130, 6)
            + human(260, 2160, 1.5, t, "stand", hold="lantern", look=(1, 0), expr="calm", **HUNT))


SCENES["end"] = dict(bg=forest_bg(8108, 1800), mid='', fg=f'<g {OUT}>' + trunk(1230, 160, "#1c2a22", -10) + '</g>', glow=glow(300, 1900, 500, "#ffd98a", .15),
                     actor=dict(box=(0, 1300, 1350, 2400), fn=_end))
