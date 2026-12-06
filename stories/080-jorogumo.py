"""Scenes for 080-jorogumo. Animated: the woodcutter (human rig), the jorogumo (jorogumo() rig: woman -> spider), thread and stump."""
import math
from toon import *

SCENES = {}
sn = math.sin
cl = lambda v: max(0.0, min(1.0, v))
WOOD = dict(coat="#3a5a6a", pants="#2a2a3a", hair="#17181d", hat=True)
WATER = "#a8cce0"


def night(seed):
    return sky("#0a1228", "#3a4a6a") + stars(seed, 70, 1000) + moon(1100, 280, 80)


def cliffs():
    return (f'<path d="M-20,350 L430,640 L350,2000 L-20,2000Z" fill="#202a38" {OUT}/><path d="M1370,300 L930,620 L1010,2000 L1370,2000Z" fill="#1c2634" {OUT}/>')


def fall(t, x0=450, x1=900, y0=560, y1=1750, seed=0):
    s = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{WATER}" {OUT}/>'
    for i in range(9):
        x = x0 + 25 + i * (x1 - x0 - 50) / 8
        off = (t * 420 + i * 137) % (y1 - y0)
        s += f'<path d="M{x:.0f},{y0 + off:.0f} v{min(260, y1 - y0 - off):.0f}" stroke="#eaf6ff" stroke-width="12" stroke-linecap="round"/>'
    s += f'<ellipse cx="{(x0 + x1) / 2}" cy="{y1}" rx="{(x1 - x0) / 1.6:.0f}" ry="50" fill="#e8f4ff" opacity=".7" stroke="none"/>'
    return s


def pool(y):
    return waves(y, "#1f3a56", 8001, 7, 30)


def thread(x0, y0, x1, y1, t, w=7):
    mx, my = (x0 + x1) / 2, max(y0, y1) + 40 + sn(t * 3) * 14
    return (f'<path d="M{x0:.0f},{y0:.0f} Q{mx:.0f},{my:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="#0d0f15" stroke-width="{w + 6}"/>'
            f'<path d="M{x0:.0f},{y0:.0f} Q{mx:.0f},{my:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="#f2f2ff" stroke-width="{w}"/>')


def stump(x, y, s=1.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({s})" {OUT}><path d="M-110,0 L-90,-170 H90 L110,0Z" fill="#6a4a30"/>'
            '<ellipse cx="0" cy="-170" rx="90" ry="28" fill="#b08a58"/><ellipse cx="0" cy="-170" rx="50" ry="14" fill="none" stroke-width="3"/></g>')


def gorge_bg(seed):
    return night(seed) + pineline(1250, "#101c1a", seed) + cliffs() + ground(1900, "#26332e", seed + 1)


# 0 falls: woodcutter at the waterfall feels the tug
def _falls(ts, t):
    return (fall(t) + human(260, 2200, 1.45, t, "stand", look=(1, 1), expr="calm", **WOOD)
            + thread(330, 2190, 700 + sn(t * 2) * 20, 1990, t))


SCENES["falls"] = dict(bg=night(8002) + pineline(1250, "#101c1a", 8002) + cliffs() + ground(1850, "#26332e", 8003) + pool(1760),
                       mid='', fg='', glow=glow(675, 1200, 700, "#aee0ff", .15),
                       actor=dict(box=(0, 500, 1350, 2400), fn=_falls))


# 1-2 gorge: the woodcutter walks in, sits to rest
def _gorge(ts, t):
    x = 120 + cl(ts / 3.5) * 520
    m = "walk" if ts < 3.5 else "stand"
    return fall(t, 520, 830, 640, 1700) + human(x, 2150, 1.3, t, m, hold="lantern", look=(1, 0), **WOOD)


SCENES["gorge"] = dict(bg=gorge_bg(8004) + pool(1700), mid='', fg=bush(1000, 2330, 1.6) + bush(150, 2360, 1.4), glow='',
                       actor=dict(box=(0, 560, 1350, 2400), fn=_gorge))


# 3-4 thread: thread around ankle, tied to stump
def _thread(ts, t):
    k = cl((ts - 1.8) / 1.5)
    return (stump(1050, 2230, 1.3)
            + human(500, 2260, 1.8, t, "scared" if ts < 1.8 else "reach", expr="shocked", look=(1, 1), **WOOD)
            + thread(560, 2240, 1050 - 90 * k, 2090 + 40 * k, t, 10))


SCENES["thread"] = dict(bg=night(8005) + hill_night(1500, "#16241f", 8005) + ground(1880, "#26332e", 8006), mid='', fg='', glow='',
                        actor=dict(box=(0, 900, 1350, 2400), fn=_thread))


# 5 stump: taut thread drags the stump into the water
def _stump(ts, t):
    k = cl((ts - .6) / 3)
    sx = 900 + k * 330
    spl = ''
    if k > .5:
        for i in range(6):
            u = (t * 1.5 + i / 6) % 1
            spl += f'<circle cx="{1180 + sn(i * 2.1) * 100:.0f}" cy="{1900 - u * 220:.0f}" r="{12 - u * 6:.0f}" fill="#eaf6ff" opacity="{1 - u:.2f}" stroke="none"/>'
    return (stump(sx, 2000 + k * 120, 1.2) + spl + thread(380, 2160, sx - 40, 1950 + k * 100, t, 10)
            + human(300 + k * 40, 2240, 1.7, t, "scared", expr="shocked", look=(1, 0), **WOOD))


SCENES["stump"] = dict(bg=night(8007) + pineline(1300, "#101c1a", 8007) + ground(1800, "#26332e", 8008) + waves(1900, "#1f3a56", 8009, 8, 30),
                       mid='', fg='', glow='', actor=dict(box=(0, 1200, 1350, 2400), fn=_stump))


# 6 woman: a beautiful woman in the mist
def _woman(ts, t):
    return jorogumo(675, 2240, 1.65, t, "woman", reveal=cl((ts - 2) / 3) * .35, look=(sn(t), 0))


SCENES["woman"] = dict(bg=night(8010) + pineline(1250, "#101c1a", 8010) + cliffs() + ground(1900, "#26332e", 8011) + fall(0, 520, 830, 640, 1700),
                       mid=fog(1700, 500, "#b8c8e0", .5), fg='', glow=glow(675, 1650, 650, "#c8a8ff", .25),
                       actor=dict(box=(0, 1050, 1350, 2400), fn=_woman))


# 7 spider: the woman is a giant spider
def _spider(ts, t):
    return jorogumo(675, 2230, 1.55, t, "spider", look=(sn(t * .7), 0))


SCENES["spider"] = dict(bg=night(8012) + pineline(1250, "#101c1a", 8012) + ground(1900, "#26332e", 8013)
                        + "".join(f'<path d="M{x},0 L{x - 80 + (x % 3) * 30},1500 M{x},0 L{x + 90},1300" stroke="#e8e8f0" stroke-width="5" opacity=".6"/>' for x in (120, 400, 960, 1230)),
                        mid='', fg='', glow=glow(675, 1700, 700, "#ff3a4a", .22), actor=dict(box=(0, 1000, 1350, 2400), fn=_spider))


# 8-9 run: he flees, a tiny spider glows far behind
def _run(ts, t):
    x = 220 + cl(ts / 5.5) * 760
    sp = jorogumo(1050 - cl(ts / 8) * 80, 1580, .5, t, "spider", flip=True) if ts < 6 else ''
    return sp + human(x, 2250, 1.5, t, "run" if ts < 5.8 else "stand", expr="scared" if ts < 5.8 else "calm", look=(1, 0), **WOOD)


SCENES["run"] = dict(bg=night(8014) + pineline(1300, "#101c1a", 8014) + ground(1700, "#26332e", 8015) + road(1900) if False else
                     night(8014) + pineline(1300, "#101c1a", 8014) + ground(1700, "#26332e", 8015),
                     mid='', fg=grass(2330, "#1a2a22", 8016, 30), glow='', actor=dict(box=(0, 1000, 1350, 2400), fn=_run))
