"""Scenes for 150-lustig-eiffel. Animated: Victor Lustig the con man and the scrap dealer (human rig)."""
import math
from toon import *

SCENES = {}
sn = math.sin
LUS = dict(coat="#2c3a5c", pants="#1c1e28", hat=True, mustache="#241a12", shirt="#eee6d4")
DEAL = dict(coat="#6a5a44", pants="#2a2622", hat=True, beard="#5a4a3a")
DEAL2 = dict(coat="#4a5a4a", pants="#262a2a", skin="#d8b48c", mustache="#3a2c20")
DUSK = lambda: sky("#1a2250", "#e0906a") + stars(2, 14, 500)
COBBLE = lambda y: ground(y, "#3a3640", 4)


# 1. the tower, Lustig proudly pointing at it
def _tower(ts, t):
    return human(1020, 2330, 1.5, t, "point", flip=True, expr="grin", look=(-1, 0), **LUS)


SCENES["tower"] = dict(bg=DUSK() + parisline(1650, "#222640", 4) + eiffel(520, 1700, 1700), mid=COBBLE(1900) + gaslamp(130, 1950, 1.5),
                       fg=fog(1850, 250, "#d0a090", .2), glow=glow(520, 800, 700, "#ffd890", .18), actor=dict(box=(500, 1500, 1350, 2400), fn=_tower))


# 2. strolling through Paris with a newspaper
def _street(ts, t):
    return human(120 + ts * 100, 2330, 1.5, t, "walk", hold="paper", expr="calm", look=(1, 0), **LUS)


SCENES["street"] = dict(bg=DUSK() + eiffel(1000, 1700, 1200, "#3a3e56") + parisline(1700, "#1d2234", 6), mid=COBBLE(1950) + gaslamp(300, 2000, 1.6) + gaslamp(1100, 2000, 1.6),
                        fg=fog(1950, 250, "#d0a090", .2), glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_street))


# 3. fancy hotel room, six dealers (two shown) listen
def _room_wall():
    s = '<rect width="1350" height="2400" fill="#4a2c34"/>'
    for x in range(0, 1350, 150):
        s += f'<rect x="{x}" y="0" width="75" height="2400" fill="#56323c"/>'
    s += '<rect y="2100" width="1350" height="300" fill="#2a1c1c"/><rect y="2090" width="1350" height="20" fill="#7a5a3a"/>'
    s += window(160, 500, 300, 520, "#2a3a6a") + '<path d="M310,500 v520 M160,760 h300" stroke="#14100c" stroke-width="10"/>'
    s += '<path d="M120,470 Q160,800 120,1060 M500,470 Q460,800 500,1060" stroke="#8a2a3a" stroke-width="60" fill="none"/>'
    s += f'<g {OUT}><rect x="880" y="330" width="320" height="420" fill="#7a5a3a"/><rect x="905" y="355" width="270" height="370" fill="#2a3a4a"/><path d="M930,700 L1040,520 L1100,640 L1150,590 L1150,700Z" fill="#3a5a4a"/></g>'
    return s


def _hotel(ts, t):
    o = human(300, 2330, 1.55, t, "point", expr="grin", look=(1, 0), **LUS)
    o += human(850, 2330, 1.5, t, "stand", flip=True, expr="shocked", look=(-1, 0), **DEAL)
    o += human(1130, 2330, 1.4, t + 1.3, "stand", flip=True, expr="calm", look=(-1, 0), **DEAL2)
    return o


SCENES["hotel"] = dict(bg=_room_wall(), mid=f'<g {OUT}><rect x="470" y="2000" width="300" height="130" fill="#6a4a2c"/><rect x="500" y="2130" width="30" height="270" fill="#5a3a22"/><rect x="710" y="2130" width="30" height="270" fill="#5a3a22"/></g>',
                       fg="", glow=glow(1000, 600, 600, "#ffd890", .12), actor=dict(box=(0, 1500, 1350, 2400), fn=_hotel))


# 4. the dealer hands over cash
def _deal(ts, t):
    o = human(330, 2330, 1.6, t, "reach", flip=False, expr="grin", look=(1, 0), **LUS)
    o += human(1000, 2330, 1.6, t, "reach", flip=True, expr="calm", look=(-1, 0), **DEAL)
    for k in range(4):
        o += cash(660 + sn(t * 2 + k) * 14, 1790 - k * 56, .9, sn(t + k) * 12)
    return o


SCENES["deal"] = dict(bg=_room_wall(), mid="", fg="", glow=glow(675, 1750, 500, "#cfe8a8", .18), actor=dict(box=(0, 1400, 1350, 2400), fn=_deal))


# 5. Lustig runs for the train to Vienna with a full suitcase
def _flee(ts, t):
    return human(80 + ts * 190, 2335, 1.55, t, "run", hold="case", expr="grin", look=(1, 0), **LUS)


SCENES["flee"] = dict(bg=sky("#1a1e3a", "#a06a7a") + stars(4, 10, 400) + parisline(1700, "#1d2234", 9), mid=COBBLE(2000) + signpost(1080, 2020, "VIENNA", 1.4),
                      fg=fog(1950, 250, "#c090a0", .2), glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_flee))


# 6. the embarrassed dealer walks away from the police station
def _shame(ts, t):
    return human(1100 - ts * 70, 2330, 1.55, t, "walk", flip=True, expr="shocked", look=(-1, 0), **DEAL)


SCENES["shame"] = dict(bg=DUSK() + parisline(1700, "#1d2234", 12),
                       mid=COBBLE(1950) + f'<g {OUT}><rect x="60" y="1300" width="620" height="650" fill="#4a4a5a"/><rect x="40" y="1250" width="660" height="60" fill="#2a2a38"/>'
                           f'<rect x="300" y="1560" width="150" height="390" fill="#2a1a12"/><rect x="150" y="1400" width="100" height="130" fill="#e8c870"/><rect x="500" y="1400" width="100" height="130" fill="#e8c870"/></g>'
                           + signpost(375, 1480, "POLICE", 1.0),
                       fg=fog(1950, 250, "#d0a090", .2), glow="", actor=dict(box=(0, 1500, 1350, 2400), fn=_shame))


# 7. Lustig is back, tipping his hat at the tower
def _again(ts, t):
    return human(1000, 2330, 1.55, t, "wave", flip=True, expr="grin", look=(-1, 0), **LUS)


SCENES["again"] = dict(bg=sky("#2a2a5a", "#f0a870") + eiffel(450, 1750, 1800, "#2c2e3e") + parisline(1700, "#262a44", 5), mid=COBBLE(1950) + signpost(300, 2050, "FOR SALE", 1.3),
                       fg=fog(1950, 250, "#e0b090", .2), glow=glow(450, 900, 700, "#ffd890", .18), actor=dict(box=(500, 1500, 1350, 2400), fn=_again))
