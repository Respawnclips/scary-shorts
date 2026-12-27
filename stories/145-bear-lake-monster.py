"""Scenes for 145-bear-lake-monster (Utah/Idaho lake serpent legend). Animated: the lake serpent (new rig: rolling humps, rising neck, roaring head) and settlers (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
SET = dict(coat="#7a5a3c", pants="#2e2e3a", hat=True)
NIGHT = lambda sd=9: sky("#07102a", "#2c4468") + stars(sd, 70, 900)
PEAKS = lambda y=1300, c="#16223c": dunes(y, c, 5, 520, 520)
WATER = lambda y: lakewater(y, "#0f2238", "#1c3c58")


# 1. the dark lake with the serpent far away
def _lake(ts, t):
    return bearlake(250 + ts * 90, 1780, .6, t, "swim", look=(1, 0))


SCENES["lake"] = dict(bg=NIGHT() + moon(950, 480, 120, "#f0ecd8") + PEAKS(), mid=WATER(1620) + reeds(1700, 3, 5, "#0c1a1c", 900, 1350),
                      fg=reeds(2420, 5, 8, "#08120f") + fog(1750, 250, "#9fb4d8", .25), glow=glow(950, 480, 700, "#f0ecd8", .15),
                      actor=dict(box=(0, 1150, 1350, 1900), fn=_lake))


# 2. settlers on the shore point at the serpent
def _settlers(ts, t):
    o = bearlake(950 - ts * 30, 1880, .7, t, "swim", flip=True, look=(-1, 0))
    o += human(300, 2330, 1.5, t, "point", look=(1, 0), expr="shocked", **SET)
    o += human(560, 2330, 1.5, t + 1, "scared", look=(1, 0), flip=False, **dict(SET, coat="#5a6a4a"))
    return o


SCENES["settlers"] = dict(bg=NIGHT(4) + moon(250, 450, 110, "#f0ecd8") + PEAKS(1350), mid=WATER(1760) + ground(2100, "#2a2a20"),
                          fg=fog(2050, 300, "#9fb4d8", .25), glow="", actor=dict(box=(0, 1150, 1350, 2400), fn=_settlers))


# 3. close-up: the head rises, ears and all
def _head(ts, t):
    return bearlake(300, 2150, 1.35, t, "rise", look=(0, 0))


SCENES["head"] = dict(bg=sky("#060a20", "#1a2c52") + stars(2, 40, 900) + moon(1000, 450, 100, "#dfe6f5"), mid=WATER(2150),
                      fg="", glow=glow(675, 1500, 900, "#ffe27a", .08), actor=dict(box=(0, 900, 1350, 2400), fn=_head))


# 4. serpent versus galloping horse
def _race(ts, t):
    o = bearlake(-200 + ts * 330, 1900, .62, t + 3, "swim", look=(1, 0))
    o += f'<g transform="translate({-200 + ts * 330},0)">' + _horse_rider(t) + '</g>'
    return o


def _horse_rider(t):
    return rider(300, 2300, 0.95, t, 2.6)


SCENES["race"] = dict(bg=NIGHT(8) + moon(1000, 430, 110, "#f0ecd8") + PEAKS(1350), mid=WATER(1780) + ground(2050, "#2a2a20"),
                      fg=fog(2100, 250, "#9fb4d8", .25), glow="", actor=dict(box=(0, 1150, 1350, 2400), fn=_race))


# 5. a man writes down what people saw
def _paper(ts, t):
    return human(500, 2330, 1.7, t, "stand", look=(1, 0), hold="paper", **dict(SET, coat="#3a3a4a"))


SCENES["paper"] = dict(bg=sky("#1a1224", "#4a3a3a") + f'<rect x="0" y="1300" width="1350" height="700" fill="#4a3322"/>' + window(850, 1000, 300, 360, "#f3c555") + glow(1000, 1180, 500, "#f3c555", .35),
                       mid=f'<rect x="0" y="2000" width="1350" height="420" fill="#2a1c14" {OUT}/><rect x="700" y="1780" width="520" height="40" fill="#6a4a30" {OUT}/><rect x="760" y="1820" width="40" height="200" fill="#4a3322" {OUT}/>',
                       fg="", glow="", actor=dict(box=(100, 1400, 900, 2400), fn=_paper))


# 6. fishermen tell the story by the fire
def _fire(ts, t):
    o = human(330, 2330, 1.5, t, "stand", look=(1, 0), expr="calm", **SET)
    o += human(1020, 2330, 1.5, t + 1, "point", look=(-1, 0), flip=True, expr="shocked", **dict(SET, coat="#5a6a4a"))
    fl = sn(t * 11) * 14
    o += (f'<g {OUT}><path d="M560,2380 L790,2380 L690,2320 Z" fill="#3a2a1c"/><path d="M600,2340 Q640,{2150 + fl:.0f} 675,{1990 - fl:.0f} Q730,{2150 + fl:.0f} 760,2340Z" fill="#e8892a"/>'
          f'<path d="M640,2340 Q665,{2220 + fl:.0f} 680,{2120 - fl:.0f} Q710,{2220 + fl:.0f} 730,2340Z" fill="#f6d36a" stroke="none"/></g>')
    return o


SCENES["fire"] = dict(bg=NIGHT(14) + PEAKS(1500, "#141e36") + pineline(1850, "#0e1a1c", 7, 300, 600, 100), mid=WATER(1950) + ground(2150, "#242018"),
                      fg="", glow=glow(675, 2200, 800, "#e8892a", .3), actor=dict(box=(100, 1700, 1350, 2400), fn=_fire))


# 7. final shot: only eyes and ears above the black water
def _end(ts, t):
    return bearlake(520 - ts * 20, 1950, 1.4, t, "dive", look=(1, 0))


SCENES["end"] = dict(bg=NIGHT(33) + moon(280, 440, 130, "#f0ecd8") + PEAKS(1500), mid=WATER(1900), fg=fog(1900, 300, "#9fb4d8", .3), glow=glow(675, 1900, 800, "#bfe8ff", .1),
                     actor=dict(box=(0, 1300, 1350, 2100), fn=_end))
