"""Scenes for 153-princess-caraboo. Animated: Mary/"Princess Caraboo" (human rig with feather turban), Mrs Worrall, the sailor, the landlady."""
import math
from toon import *

SCENES = {}
sn = math.sin
MARY = dict(coat="#2f6f78", pants="#7a3a5a", skirt="#7a3a5a", skin="#d8b48c", hair="#1a1410", feather="#d4a82a", longhair=True)
NIGHT = lambda sd=5: sky("#0a0e24", "#2c3a5a") + stars(sd, 60, 900)

# 1. a girl wanders a dark English lane at night
def _lane(ts, t):
    return human(260 + ts * 85, 2330, 1.5, t, "walk", expr="calm", look=(1, 0), **MARY)


SCENES["lane"] = dict(bg=NIGHT(3) + moon(1000, 520, 140) + treeline(1600, "#10151f", 4, 260, 520), mid=ground(1850, "#1e241c", 5) + road(1850, "#3a3428", 675, 90, 760) + hoofprints(500, 2100, 760, 2300, 0),
                      fg=trunk(60, 210, 20) + fog(1950, 300, "#8aa0c0", .25), glow=glow(1000, 520, 700, "#ebe6d0", .12), actor=dict(box=(0, 1450, 1350, 2400), fn=_lane))


# 2. Mrs Worrall welcomes her into the grand house
def _hall(ts, t):
    o = human(980, 2330, 1.5, t, "wave" if ts > 1 else "stand", flip=True, coat="#6a3a5a", pants="#6a3a5a", skirt="#6a3a5a", skin="#e2c29a", hair="#5a4a3a", expr="grin", look=(-1, 0), longhair=True)
    o += human(360, 2330, 1.5, t, "stand", expr="calm", look=(1, 0), **MARY)
    return o


SCENES["hall"] = dict(bg='<rect width="1350" height="2400" fill="#3a2a2c"/><rect y="1700" width="1350" height="700" fill="#5a3f2c"/>' + window(150, 700, 240, 480, "#2a3a6a") + window(960, 700, 240, 480, "#2a3a6a")
                      + '<rect x="560" y="800" width="230" height="300" fill="#6a4a2c" stroke="#0d0f15" stroke-width="8"/><rect x="590" y="830" width="170" height="240" fill="#9a8a6a"/>',
                      mid='<rect y="1700" width="1350" height="30" fill="#2a1c14"/>', fg="", glow=glow(675, 1300, 800, "#ffcf80", .2), actor=dict(box=(0, 1500, 1350, 2400), fn=_hall))


# 3. her "island": a storybook map with a palm island
def _island(ts, t):
    o = human(675, 2330, 1.9, t, "point" if ts > .8 else "stand", expr="calm", look=(0, 0), **MARY)
    return o


SCENES["island"] = dict(bg=sky("#2a4a6a", "#6aa0b8") + '<path d="M-20,1300 Q300,1240 675,1300 T1370,1280 L1370,2400 L-20,2400Z" fill="#2a5a78" stroke="#0d0f15" stroke-width="6"/>'
                        + '<path d="M300,1250 Q520,1090 760,1180 Q900,1120 1000,1250Z" fill="#c8b070" stroke="#0d0f15" stroke-width="6"/>' + coconut_palm(560, 1220, 420, "#264a3a", 3) + coconut_palm(820, 1220, 360, "#264a3a", 5)
                        + signpost(240, 1500, "JAVASU", 0.8),
                        mid="", fg="", glow=glow(675, 1000, 600, "#ffe9a8", .15), actor=dict(box=(200, 1250, 1150, 2400), fn=_island))


# 4. dawn on the roof: she prays / dances arms raised
def _roof(ts, t):
    return human(675, 1850, 1.7, t, "sing", expr="calm", look=(0, -.3), **MARY)


SCENES["roof"] = dict(bg=sky("#2a1a40", "#e8905a") + stars(6, 10, 400) + glow(675, 1650, 700, "#ffb060", .5),
                      mid='<path d="M-40,2150 L675,1850 L1390,2150 L1390,2420 L-40,2420Z" fill="#3a2c34" stroke="#0d0f15" stroke-width="8"/>' + ''.join(f'<path d="M{-40 + i * 120},{2150 - (i * 120) * .42 if i < 6 else 2150 - (1410 - i * 120) * .42:.0f} l60,40" stroke="#241a20" stroke-width="5"/>' for i in range(12)),
                      fg="", glow="", actor=dict(box=(150, 850, 1200, 1950), fn=_roof))


# 5. the sailor "translates"
def _sailor(ts, t):
    o = human(300, 2330, 1.5, t, "point" if int(ts * 1.2) % 2 else "wave", coat="#2a3a6a", pants="#d8d0b8", skin="#c89a72", hair="#4a3a2a", beard="#4a3a2a", hat=True, expr="grin", look=(1, 0))
    o += human(1000, 2330, 1.5, t, "stand", flip=True, expr="calm", look=(-1, 0), **MARY)
    return o


SCENES["sailor"] = dict(bg='<rect width="1350" height="2400" fill="#3a2a22"/><rect y="1750" width="1350" height="650" fill="#4a3322"/>' + window(500, 760, 340, 520, "#2a3a6a") + ship(675, 1160, .18),
                        mid="", fg="", glow=glow(675, 1100, 700, "#ffcf80", .2), actor=dict(box=(0, 1500, 1350, 2400), fn=_sailor))


# 6. the landlady holds up a newspaper
def _news(ts, t):
    o = human(675, 2330, 1.6, t, "reach" if ts > .6 else "stand", coat="#7a4a3a", pants="#7a4a3a", skirt="#7a4a3a", skin="#e2c29a", hair="#aaa", expr="shocked", look=(0, 0), longhair=True)
    o += (f'<g transform="translate(330,{1650 + sn(t * 3) * 6:.0f}) scale(.7) rotate({sn(t * 1.2) * 3:.1f})" {OUT}><rect x="-300" y="-230" width="600" height="440" fill="#e8dfc8"/>'
          '<rect x="-260" y="-190" width="520" height="40" fill="#2a2a2a"/><rect x="-260" y="-110" width="220" height="260" fill="#9a8a70"/>'
          '<path d="M-250,150 q50,-80 100,-20 t100,-10" fill="#2f6f78"/><circle cx="-150" cy="-40" r="46" fill="#d8b48c"/><rect x="-50" y="-100" width="300" height="20" fill="#2a2a2a"/><rect x="-50" y="-50" width="300" height="20" fill="#2a2a2a"/><rect x="-50" y="0" width="300" height="20" fill="#2a2a2a"/></g>')
    return o


SCENES["news"] = dict(bg='<rect width="1350" height="2400" fill="#2c2420"/><rect y="1750" width="1350" height="650" fill="#4a3322"/>' + window(80, 760, 260, 420, "#f3c555") + window(1010, 760, 260, 420, "#f3c555"),
                      mid="", fg="", glow=glow(675, 1400, 700, "#ffcf80", .2), actor=dict(box=(0, 1100, 1350, 2400), fn=_news))


# 7. the "princess" sails away across the sea
def _ship(ts, t):
    return human(500, 1990 + sn(t * 1.3) * 8, 1.0, t, "wave", expr="calm", look=(-1, 0), **MARY)


SCENES["ship"] = dict(bg=sky("#1a2240", "#e8905a") + stars(7, 10, 400), mid=waves(1850, "#1d3552") + ship(675, 2000, 1.6, "#4a3a2e", "#e8dfc8", 2), fg=waves(2150, "#14283e"),
                      glow=glow(675, 1400, 700, "#ffb060", .3), actor=dict(box=(300, 1500, 800, 2100), fn=_ship))
