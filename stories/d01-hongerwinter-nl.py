"""Scenes for d01-hongerwinter-nl (Hongerwinter, Amsterdam 1944-45). Canvas 1350x2400; visible area ~ x 62-1288, y 109-2291.
Key action sits at y 450-1300 so the captions (y ~ 1490) stay clear."""
import math, random
from docu_style import *

SCENES = {}
FULL = (0, 0, CW, CH)


def S(name, bg="", mid="", glow="", fg="", actor=None, focus=None):
    d = dict(bg=wrap(bg), mid=wrap(mid) if mid else "", glow=glow, fg=wrap(fg) if fg else "")
    if actor: d["actor"] = actor
    if focus: d["focus"] = focus
    SCENES[name] = d


def smooth(p): p = max(0.0, min(1.0, p)); return p * p * (3 - 2 * p)


# ------------------------------------------------------------------ shared backgrounds
def kitchen(seed=1, win_x=100, lamp=False, floor=1750, tone="#3b4047"):
    b = wall_plaster(seed, 0, floor, tone, "#474d55")
    b += window(win_x, 330, 360, 520, frost=0.9, light="#9fb0c0")
    b += vlight(win_x + 180, 850, win_x + 700, floor, 150, 480, "#b9c8d6", 0.17)
    b += planks(floor, "#2a2520")
    b += rect(-30, floor - 20, CW + 60, 30, "#1d1a18", "none")
    return b


def head_actor(who, expr, x, y, s, look=(0.3, 0.0), phase=0.0, tremble=False, flip=False, tilt=0.0):
    ex = expr if callable(expr) else (lambda ts: expr)
    lk = look if callable(look) else (lambda ts: look)
    hw, top, bot = 205 * s, 150 * s, 240 * s
    box = (int(max(0, x - hw)), int(max(0, y - top)), int(min(CW, x + hw)), int(min(CH, y + bot)))
    return dict(box=box, fn=lambda ts, t: wrap(head(who, ex(ts), t, lk(ts), x, y, s, tremble, phase, flip, tilt)))


def portrait(name, who, expr, bg, x=675, y=860, s=3.0, look=(0.3, 0.0), phase=0.0, tremble=False, flip=False, fg="", glow="", tilt=0.0, focus=None):
    S(name, bg=bg, mid=torso(who, x, y, s, flip), glow=glow, fg=fg,
      actor=head_actor(who, expr, x, y, s, look, phase, tremble, flip, tilt), focus=focus or (0.5, 0.36))


def flame(x, y, s, t):
    k = 1 + 0.07 * math.sin(t * 23) + 0.05 * math.sin(t * 37 + 1); sk = 5 * math.sin(t * 17) + 3 * math.sin(t * 29)
    d = "M0,40 C-52,40 -64,-26 -22,-96 C-14,-124 -2,-150 0,-186 C20,-146 24,-126 30,-98 C64,-44 56,40 0,40 Z"
    inner = "M0,40 C-26,40 -32,0 -10,-44 C-4,-62 0,-76 2,-92 C14,-66 16,-52 22,-40 C38,-8 28,40 0,40 Z"
    return g(path(d, "#ff8a1c", "#7a2c0a", 5) + path(inner, "#ffe39a", "none", 0) + ell(0, 24, 16, 18, "#fff7d8", "none"),
             f"translate({x} {y}) skewX({sk:.1f}) scale({s * k} {s * (2 - k)})")


# ================================================================== 1. OPENING: THE MATCH
def match_stick(x, y, rot, s=1.0, burnt=False, burn=0.0):
    stick = rect(-10, 0, 20, 560, "#b58a52", sw=7, rx=4)
    head_ = ell(0, -8, 24, 34, "#3a1a14" if burnt else "#7a2a1c", INK, 6)
    return g(stick + head_, f"translate({x} {y}) rotate({rot}) scale({s})")


S("match_close", bg=rect(-20, -20, CW + 40, CH + 40, "#08070a", "none", 0) + radial(675, 900, 800, "#ff8a1c", 0.16, 0.2),
  mid=match_stick(660, 960, 3, 1.5),
  glow=radial(675, 800, 620, AMBER, 0.85, 0.3) + radial(675, 800, 240, "#fff0b0", 0.8, 0.3),
  actor=dict(box=(375, 440, 975, 1000), fn=lambda ts, t: flame(675, 940, 2.0, t)),
  focus=(0.5, 0.36))

S("match_hand", bg=rect(-20, -20, CW + 40, CH + 40, "#09080b", "none", 0) + radial(675, 700, 900, "#ff8a1c", 0.14, 0.2),
  mid=match_stick(640, 760, 12, 1.2) + hand(560, 1850, 6, "closed", 2.6, "#6f7457") + hand(900, 1950, -8, "open", 2.4, "#6f7457", flip=True, curl=0.4),
  glow=radial(740, 600, 600, AMBER, 0.8, 0.3),
  actor=dict(box=(400, 300, 1100, 800), fn=lambda ts, t: flame(758, 750, 1.6, t)),
  focus=(0.55, 0.3))

S("city_night", bg=rect(-20, -20, CW + 40, CH + 40, "#0f141a", "none", 0) + radial(675, 500, 900, "#31404d", 0.5, 0.2)
   + gable_row(1360, -40, 1400, 5, ("#2d3036", "#262a30", "#33322f"), 0.12) + bare_tree(1130, 1380, 1.5, 4)
   + rect(-30, 1360, CW + 60, 1100, "#161c22", INK, 8)
   + "".join(rect(60 + k * 210, 1480 + (k % 2) * 80, 120, 14, "#3a4752", "none", op=0.6) for k in range(7))
   + snow_ground(1820) + speckle(5, 90, 0, 0, CW, 1300, "#c9d3dc", 0.5, 2, 5),
  focus=(0.5, 0.5))

S("match_out", bg=rect(-20, -20, CW + 40, CH + 40, "#08090b", "none", 0) + radial(645, 1180, 400, AMBER, 0.12, 0.2),
  mid=match_stick(640, 1180, 78, 1.1, burnt=True) + path("M650,1170 C580,1020 740,930 670,770 C620,660 730,590 690,470", "none", "#8b9097", 22, 0.22)
      + path("M690,1170 C630,1030 770,930 710,790 C660,690 760,610 730,510", "none", "#aab0b6", 12, 0.3),
  glow=radial(645, 1180, 130, "#ff6a1c", 0.8, 0.3), focus=(0.5, 0.5))

# ================================================================== 2. THE CHILD AND THE BULB
portrait("child_front", "child", lambda ts: "calm", kitchen(2), look=(0.2, 0.1))
portrait("child_smile", "child", lambda ts: "smile" if ts > 0.5 else "calm", kitchen(3, 800), look=(-0.5, 0.2), flip=True)
portrait("mom_smile", "mom", lambda ts: "smile", kitchen(4, 880), look=(0.6, 0.2), flip=True)
portrait("mom_eyes", "mom", lambda ts: "calm", kitchen(6, 480), s=4.4, y=900, look=(0.0, 0.1), focus=(0.5, 0.4))
portrait("mom_sad", "mom", lambda ts: "sad", kitchen(7, 100), y=880, look=(-0.2, 0.5), phase=1.0)
portrait("mom_weak", "mom", lambda ts: "weak" if ts > 0.7 else "sad", kitchen(8, 900, tone="#33383e"), look=(0.4, 0.3), phase=0.5, tilt=4)
portrait("mom_whisper", "mom", lambda ts: "whisper", kitchen(9, 120, tone="#30353b"), s=3.6, y=880, look=(0.1, 0.2), tilt=-5)
portrait("child_scared", "child", lambda ts: "scared", kitchen(10, 880), look=(0.0, 0.3), tremble=True, flip=True)
# child looking up: dedicated (look-up eyes)
S("child_up", bg=wall_plaster(12, 0, 2400, "#2d343b", "#394149") + vlight(675, 0, 675, 1100, 200, 600, "#c9d6e2", 0.2),
  mid=torso("child", 675, 1000, 3.0), actor=head_actor("child", lambda ts: "scared" if ts < 0.9 else "ask", 675, 1000, 3.0, (0.1, -1.0), tilt=-6), focus=(0.5, 0.42))
portrait("grown_front", "grown", lambda ts: "calm", kitchen(13, 100, tone="#3a4045"), look=(0.6, 0.1))
portrait("grown_whisper", "grown", lambda ts: "whisper", kitchen(14, 880, tone="#3a4045"), s=3.4, look=(-0.4, 0.4), flip=True)
portrait("daughter_front", "daughter", lambda ts: "calm", wall_plaster(15, 0, 1750, "#40464d", "#4a5159") + window(880, 300, 360, 520, 0.0, "#c3ced6") + planks(1750, "#2c2722"), look=(-0.3, 0.2), flip=True)
portrait("daughter_ask", "daughter", lambda ts: "ask", wall_plaster(15, 0, 1750, "#40464d", "#4a5159") + window(880, 300, 360, 520, 0.0, "#c3ced6") + planks(1750, "#2c2722"), s=3.4, look=(0.0, 0.3), tilt=7)


# ------------------------------------------------------------------ hands + bulb from above
def table_top(color="#3c2f25", seed=1):
    out = rect(-20, -20, CW + 40, CH + 40, color, "none", 0)
    for k in range(0, 9):
        out += line(-20, 250 * k, CW + 20, 250 * k + 20, INK, 5, 0.6)
    out += speckle(seed, 70, 0, 0, CW, CH, INK, 0.28, 3, 10) + ell(675, 950, 780, 900, "#000", "none", op=0.0)
    return out


S("hands_bulb1", bg=table_top(),
  mid=hand(520, 420, 182, "cup", 2.1, "#7a6048", flip=True) + hand(830, 420, 178, "cup", 2.1, "#7a6048") + bulb(675, 860, 1.6)
      + hand(560, 1750, 3, "cup", 2.1, "#6f7457") + hand(790, 1750, -3, "cup", 2.1, "#6f7457", flip=True),
  glow=bulb_glow(675, 860, 520), focus=(0.5, 0.4))
S("hands_bulb2", bg=table_top("#33281f", 4),
  mid=hand(520, 1900, 4, "weak", 2.3, "#6f7457") + hand(830, 1900, -4, "weak", 2.3, "#6f7457", flip=True) + bulb(675, 1060, 1.7, rot=-8)
      + hand(700, 380, 176, "weak", 2.0, "#7a6048"),
  glow=bulb_glow(675, 1060, 560), focus=(0.5, 0.48))

# fingers closing around the bulb: actor
S("fingers_close", bg=table_top("#30261e", 6), mid="", glow=bulb_glow(675, 1000, 540),
  actor=dict(box=(0, 0, CW, 2300), fn=lambda ts, t: (lambda k: wrap(
      hand(675, 1850 - 120 * k, 0, "cup", 3.0, "#6f7457", curl=k * 0.95) + bulb(675, 1010 - 40 * k, 1.55 * (1 - 0.15 * k), rot=-6) +
      hand(675, 330, 180, "weak", 2.5, "#7a6048", curl=k * 0.6)))(smooth((ts - 0.4) / 1.5))),
  focus=(0.5, 0.42))
S("fingers_close2", bg=table_top("#38312a", 8), mid="", glow=bulb_glow(675, 1010, 460),
  actor=dict(box=(0, 0, CW, 2300), fn=lambda ts, t: (lambda k: wrap(
      hand(675, 1850 - 100 * k, 0, "cup", 2.6, "#7a869b", curl=k * 0.95) + bulb(675, 1020 - 30 * k, 1.35 * (1 - 0.15 * k), dry=True) +
      hand(675, 300, 180, "weak", 2.8, "#5f6670", curl=k * 0.55)))(smooth((ts - 0.3) / 1.3))),
  focus=(0.5, 0.42))
S("hands_bulb3", bg=table_top("#38312a", 9),
  mid=hand(675, 1820, 0, "cup", 2.6, "#7a869b") + bulb(675, 1000, 1.45, dry=True) + hand(400, 330, 168, "weak", 2.3, "#5f6670"),
  glow=bulb_glow(675, 1000, 420, 0.7), focus=(0.5, 0.42))
S("bulb_table", bg=table_top("#3a2d22", 11),
  mid=ell(675, 980, 420, 420, "#8f8d83", INK, 9) + ell(675, 980, 330, 330, "#6c6b63", INK, 6) + bulb(675, 960, 1.6, rot=14)
      + g(path("M0,0 L0,-30 L40,-30 L40,0 Z", "#9ea0a2", sw=0) + rect(-8, 0, 48, 12, "#3b2a1c", INK, 5) + path("M-8,-6 L-420,-40 L-420,34 L-8,24 Z", "#b9bbbc", INK, 7), "translate(1020 1480) rotate(-12) scale(1)"),
  glow=bulb_glow(675, 960, 480, 0.75), focus=(0.5, 0.4))

# ------------------------------------------------------------------ the world
S("street_wide", bg=rect(-20, -20, CW + 40, CH + 40, "#161c22", "none", 0) + rect(0, 0, CW, 1100, "#2a323a", "none", 0, 0.9) + radial(675, 380, 900, "#52606c", 0.35, 0.2)
   + gable_row(1480, -40, 1400, 21, ("#33363c", "#2c2f35", "#3a3835", "#30343b"), 0.0, (620, 980)) + snow_ground(1500, 6) + speckle(9, 120, 0, 0, CW, 1400, "#c9d3dc", 0.5, 2, 5),
  mid=person_sil(420, 1880, 1.6, "#17161a", bag=True) + person_sil(960, 1920, 1.7, "#17161a", cap=True) + person_sil(720, 1700, 0.9, "#1b1b20")
      + bare_tree(1180, 1560, 1.5, 3) + bare_tree(110, 1580, 1.3, 7), focus=(0.5, 0.5))
S("checkpoint", bg=rect(-20, -20, CW + 40, CH + 40, "#1a2027", "none", 0) + radial(675, 450, 900, "#4a5864", 0.4, 0.2) + gable_row(1360, -40, 1400, 33, ("#2d3036", "#2a2c33", "#343230"), 0.0, (600, 900)) + snow_ground(1380, 4),
  mid=path("M120,1760 L1230,1700", "none", "#c9c4b0", 28) + path("M120,1760 L560,1740", "none", "#7a2a2a", 28) + path("M840,1716 L1230,1700", "none", "#7a2a2a", 28)
      + rect(80, 1620, 60, 420, "#3a3834", INK, 8) + rect(1200, 1590, 60, 420, "#3a3834", INK, 8)
      + person_sil(420, 1560, 1.5, "#14141a", helmet=True, rifle=True) + person_sil(900, 1540, 1.5, "#14141a", helmet=True, rifle=True), focus=(0.5, 0.6))
S("market_empty", bg=rect(-20, -20, CW + 40, CH + 40, "#1b2229", "none", 0) + radial(675, 420, 900, "#48555f", 0.35, 0.2) + gable_row(1220, -40, 1400, 41, ("#2f3238", "#2b2d33", "#363330"), 0.0, (560, 860)) + snow_ground(1240, 2),
  mid="".join(rect(110 + k * 400, 1520, 300, 24, "#4b3b2b", INK, 7) + line(130 + k * 400, 1544, 130 + k * 400, 1900, INK, 14) + line(390 + k * 400, 1544, 390 + k * 400, 1900, INK, 14) +
              path(f"M{100 + k * 400},1470 L{320 + k * 400},1470 L{340 + k * 400},1520 L{80 + k * 400},1520 Z", "#6d6a58", INK, 7) for k in range(3))
      + person_sil(1100, 1800, 1.0, "#17161a") + path("M300,1790 q30,-18 60,0", "none", INK, 5, 0.6), focus=(0.5, 0.55))
S("stove_cold", bg=kitchen(50, 880, tone="#33383e"),
  mid=rect(380, 1000, 560, 640, "#27272b", INK, 10) + rect(470, 1130, 380, 300, "#111114", INK, 9) + ell(660, 1300, 120, 70, "#3a3a3e", "none", op=0.9) + speckle(8, 30, 500, 1230, 820, 1400, "#5a5a5e", 0.5, 3, 7)
      + rect(330, 960, 660, 60, "#34343a", INK, 9) + rect(610, 220, 100, 760, "#2e2e33", INK, 9) + rect(560, 190, 200, 50, "#34343a", INK, 8)
      + rect(520, 1630, 280, 40, "#34343a", INK, 8), focus=(0.5, 0.55))
S("lamp_dark", bg=wall_plaster(52, 0, 2400, "#2a3037", "#353c44") + vlight(1000, 0, 700, 1900, 40, 300, "#aebdcc", 0.1),
  mid=line(675, -20, 675, 760, INK, 10) + rect(640, 720, 70, 70, "#3a3a3e", INK, 8) + ell(675, 900, 105, 130, "#2c2e34", INK, 9) + ell(650, 870, 26, 40, "#585b63", "none", op=0.6)
      + path("M560,700 L790,700 L740,640 L610,640 Z", "#3b3b40", INK, 8), focus=(0.5, 0.4))
S("frost_window", bg=rect(-20, -20, CW + 40, CH + 40, "#2c333a", "none", 0), mid=window(260, 330, 830, 1100, 1.6, "#a9bac9", panes=(2, 3)) + vlight(675, 1100, 900, 2300, 300, 500, "#b9c8d6", 0.14)
   + speckle(3, 120, 260, 330, 1090, 1430, "#ffffff", 0.4, 2, 6), focus=(0.5, 0.45))
S("ration_card", bg=table_top("#2c241d", 14),
  mid=paper_sheet(675, 980, 900, 1200, -4, PAPER, 0)
      + text(660, 520, "DISTRIBUTIEKAART", 82, INK, extra='transform="rotate(-4 660 520)"')
      + "".join(rect(250 + c * 160, 640 + r * 150 - (c * 6), 120, 110, "#e5dfc9", INK, 5) + (line(255 + c * 160, 645 + r * 150 - c * 6, 365 + c * 160, 745 + r * 150 - c * 6, "#7a2a2a", 9) + line(365 + c * 160, 645 + r * 150 - c * 6, 255 + c * 160, 745 + r * 150 - c * 6, "#7a2a2a", 9) if (r + c) % 4 != 0 else "") for r in range(5) for c in range(5)),
  focus=(0.5, 0.45))
S("plate_slice", bg=table_top("#33281f", 15),
  mid=ell(675, 960, 430, 430, "#8f8d83", INK, 9) + ell(675, 960, 340, 340, "#6c6b63", INK, 6) + path("M600,900 Q675,860 760,910 Q780,960 700,990 Q620,990 600,900 Z", "#a88a5a", INK, 6) + path("M640,925 Q700,905 730,930", "none", "#5a4630", 4, 0.7),
  glow=radial(680, 940, 260, AMBER, 0.22, 0.3), focus=(0.5, 0.4))
S("road_wide", bg=rect(-20, -20, CW + 40, CH + 40, "#161c22", "none", 0) + rect(0, 0, CW, 1100, "#2d353d", "none", 0, 0.9) + radial(675, 500, 1000, "#56646f", 0.35, 0.2)
   + path("M-20,1300 L1370,1300 L1370,1330 L-20,1330 Z", "#1c2228", "none", 0) + speckle(2, 80, 0, 0, CW, 1100, "#c9d3dc", 0.4, 2, 5),
  mid=snow_ground(1280, 8) + path("M560,1290 Q640,1500 420,1800 T260,2420 L1100,2420 Q860,2000 790,1780 Q700,1520 760,1290 Z", "#7d868e", INK, 8, 0.9)
      + g(poly([(-40, 0), (40, 0), (22, -330), (-22, -330)], "#2a2a2e", INK, 7) + path("M-24,-330 L24,-330 L0,-380 Z", "#2a2a2e", INK, 7) + "".join(g(rect(-8, -26, 16, 340, "#3a3a40", INK, 6), f"translate(0 -300) rotate({a})") for a in (20, 110)), "translate(250 1290) scale(1.2)")
      + bare_tree(1130, 1310, 1.3, 9) + bare_tree(1010, 1305, 0.9, 10) + person_sil(700, 1520, 0.62, "#17161a", cap=True, bag=True, walk=0.6), focus=(0.5, 0.55))
S("father_back", bg=rect(-20, -20, CW + 40, CH + 40, "#1b2229", "none", 0) + rect(0, 0, CW, 1200, "#35404a", "none", 0, 0.8) + radial(675, 600, 900, "#5d6c78", 0.3, 0.2) + speckle(4, 100, 0, 0, CW, 1500, "#c9d3dc", 0.5, 2, 5),
  mid=snow_ground(1200, 5) + person_sil(675, 1500, 3.0, "#16151a", cap=True, bag=True, walk=0.5) + bare_tree(150, 1220, 1.4, 12), focus=(0.5, 0.45))
S("door_silhouette", bg=wall_plaster(60, 0, 2400, "#2c3238", "#373e45"),
  mid=rect(300, 480, 750, 1500, "#aebbc8", INK, 12) + person_sil(675, 1780, 3.1, "#121216", cap=True, bag=True) + rect(300, 480, 750, 1500, "none", INK, 16) + rect(260, 440, 830, 60, "#4b3d31", INK, 9),
  glow=vlight(675, 1980, 675, 2400, 360, 700, "#b9c8d6", 0.3), focus=(0.5, 0.5))
S("sack_beets", bg=table_top("#2f261e", 16),
  mid=path("M300,1500 Q250,1040 420,860 Q560,800 700,860 Q860,780 960,900 Q1130,1060 1050,1500 Z", "#8b7d5e", INK, 9)
      + path("M420,860 Q500,800 560,870 M700,860 L740,800 L800,870", "none", INK, 7) + speckle(3, 60, 330, 900, 1030, 1480, INK, 0.3, 3, 9)
      + "".join(g(path("M0,-70 C40,-60 50,60 0,110 C-50,60 -40,-60 0,-70 Z", "#cfc3a6", INK, 7) + path("M0,-70 Q8,-100 -4,-120", "none", INK, 6), f"translate({x} {y}) rotate({r}) scale(1.35)")
                for x, y, r in ((520, 1620, 80), (700, 1680, 100), (880, 1610, 70))),
  focus=(0.5, 0.5))
S("mom_back_pot", bg=kitchen(61, 880, tone="#30363c"),
  mid=g(path("M-160,300 Q-170,150 -60,128 L60,128 Q170,150 160,300 L160,700 L-160,700 Z", "#7a6048") + ell(0, 0, 112, 120, "#5d6350", INK, 8) + ell(0, 140, 40, 60, "#5d6350", "none", sw=0) + path("M-100,60 Q0,170 100,60 L110,140 L-110,140 Z", "#5d6350", INK, 7), "translate(480 1050) scale(2.2)")
      + rect(760, 1180, 420, 460, "#27272b", INK, 10) + ell(970, 1180, 230, 60, "#33333a", INK, 9) + rect(740, 1050, 460, 130, "#3b3b42", INK, 9)
      + path("M830,1050 C790,950 880,900 840,780 M960,1050 C920,950 1010,900 970,760", "none", "#b4bac0", 20, 0.22),
  glow=radial(980, 1180, 260, AMBER, 0.16, 0.3), focus=(0.55, 0.55))
S("pot_top", bg=table_top("#2f261e", 17),
  mid=ell(675, 980, 520, 520, "#38383e", INK, 12) + ell(675, 980, 440, 440, "#1f1f23", INK, 8) + ell(675, 985, 400, 400, "#7d6d44", INK, 6) + ell(560, 900, 160, 60, "#9a8a58", "none", op=0.5)
      + "".join(g(path("M0,-30 C20,-28 30,20 0,40 C-30,20 -20,-28 0,-30 Z", "#d9c38e", INK, 5), f"translate({x} {y}) rotate({r}) scale(1.4)") for x, y, r in ((560, 960, 20), (700, 1040, -30), (780, 900, 60), (620, 1080, 100)))
      + path("M200,980 L90,980 L90,1050 L200,1050", "none", "#38383e", 30) + path("M1150,980 L1260,980", "none", "#38383e", 30),
  glow=radial(700, 980, 360, AMBER, 0.18, 0.3), focus=(0.5, 0.42))
S("bowls_top", bg=table_top("#33281f", 18),
  mid=bowl(430, 1000, 1.15, 0.12) + bowl(930, 1000, 1.15, 0.92) + spoon(430, 760, -22, 0.9) + spoon(990, 720, 18, 0.9),
  actor=None, focus=(0.5, 0.42))
S("bed_wide", bg=wall_plaster(70, 0, 1800, "#2b3137", "#353b42") + window(900, 300, 300, 440, 1.0, "#8fa0b0") + planks(1800, "#26211c") + vlight(1050, 740, 700, 1800, 120, 400, "#a9b8c6", 0.14),
  mid=rect(120, 1130, 900, 420, "#51555a", INK, 10) + rect(100, 1080, 120, 560, "#3b2e24", INK, 9) + rect(990, 1180, 120, 460, "#3b2e24", INK, 9)
      + ell(260, 1090, 130, 70, "#8f8d83", INK, 8) + path("M180,1130 L1010,1130 Q1050,1300 1010,1540 L180,1540 Z", "#6a6e67", INK, 9)
      + ell(250, 1080, 70, 84, SKIN, INK, 8) + path("M180,1040 Q250,980 320,1040 Q330,1000 250,990 Q170,1000 180,1040 Z", "#5d6350", INK, 7)
      + rect(240, 1630, 360, 200, "#3b2e24", INK, 9),
  actor=dict(box=(300, 1000, 1150, 2400), fn=lambda ts, t: wrap(torso("child", 760, 1560, 1.7) + head("child", "sad", t, (-0.8, 0.2), 760, 1560, 1.7, tilt=-3))), focus=(0.5, 0.55))
S("bed_hand", bg=table_top("#4c5156", 21) + path("M-20,800 Q675,740 1370,820 L1370,2420 L-20,2420Z", "#5b5f58", "none", 0),
  mid=path("M-20,850 Q675,800 1370,880 L1370,2420 L-20,2420Z", "#5d6159", INK, 10) + path("M80,1200 Q675,1160 1300,1240", "none", INK, 6, 0.4)
      + hand(480, 1650, 18, "weak", 2.2, "#7a6048") + hand(880, 1960, -10, "open", 1.9, "#6f7457", flip=True, curl=0.3), focus=(0.5, 0.5))
S("window_snow", bg=rect(-20, -20, CW + 40, CH + 40, "#242b31", "none", 0),
  mid=window(250, 360, 850, 1150, 0.5, "#8d9fb0", panes=(2, 3), view=speckle(5, 160, 250, 360, 1100, 1510, "#ffffff", 0.8, 2, 7) + "".join(rect(260 + k * 190, 1250 - (k % 3) * 80, 160, 260 + (k % 3) * 80, "#2c313a", "none", 0, 0.8) for k in range(4))),
  focus=(0.5, 0.45))

# ------------------------------------------------------------------ liberation
def _plane(x, y, s, flip=False):
    b = ell(0, 0, 150, 30, "#17171c", INK, 6) + path("M-30,0 L-80,-30 L40,-30 L60,0 Z", "#17171c", INK, 6) + path("M-140,0 L-170,-60 L-110,-60 L-100,0 Z", "#17171c", INK, 6) + ell(156, 0, 6, 54, "#555", "none", op=0.6)
    return g(b, f"translate({x} {y}) scale({-s if flip else s} {s})")


S("rooftops_sky", bg=rect(-20, -20, CW + 40, CH + 40, "#3a4550", "none", 0) + radial(675, 700, 1000, "#8a9aa8", 0.5, 0.2) + path("M-20,0 H1370 V500 Q675,380 -20,520Z", "#2a323a", "none", 0, 0.7),
  mid=gable_row(2000, -40, 1400, 77, ("#1e2127", "#1a1c21", "#23252b"), 0.0, (500, 900)),
  actor=dict(box=(0, 100, CW, 1300), fn=lambda ts, t: wrap(_plane(1500 - ts * 500, 560 + ts * 20, 1.6) + _plane(1800 - ts * 520, 880, 1.2) + _plane(2300 - ts * 540, 380, 0.9))),
  focus=(0.5, 0.3))


def _fall(ts, t):
    items = ""
    for i, (x, v, rot, kind) in enumerate(((330, 380, 20, "b"), (560, 300, -30, "s"), (780, 420, 50, "b"), (990, 340, -10, "s"), (450, 260, 80, "b"), (880, 250, -60, "b"))):
        y = -250 + (ts * v + i * 140) % 1700
        if kind == "b":
            it = g(ell(0, 0, 90, 46, "#c9a56a", INK, 7) + "".join(path(f"M{k * 28 - 8},-30 l16,40", "none", "#7a5a2e", 5) for k in (-2, -1, 0, 1)), f"translate({x} {y}) rotate({rot + ts * 40})")
        else:
            it = g(rect(-60, -70, 120, 140, "#9a8a64", INK, 8, 14) + path("M-40,-70 L40,-70", "none", INK, 7), f"translate({x} {y}) rotate({rot - ts * 25})")
        items += it
    return wrap(items)


S("bread_fall", bg=rect(-20, -20, CW + 40, CH + 40, "#3b4651", "none", 0) + radial(675, 500, 1000, "#9eb0be", 0.45, 0.2) + gable_row(2150, -40, 1400, 78, ("#1e2127", "#1a1c21", "#23252b"), 0.0, (480, 760)),
  mid="", glow=radial(675, 700, 600, "#ffe3a0", 0.15, 0.3), actor=dict(box=(0, 0, CW, 1700), fn=_fall), focus=(0.5, 0.4))
S("bed_still", bg=wall_plaster(71, 0, 1800, "#292f35", "#32383f") + window(900, 300, 300, 440, 0.4, "#b3c2d0") + planks(1800, "#26211c") + vlight(1050, 740, 600, 1800, 140, 500, "#c3d1de", 0.2),
  mid=rect(120, 1130, 900, 420, "#51555a", INK, 10) + path("M180,1130 L1010,1130 Q1050,1300 1010,1540 L180,1540 Z", "#6a6e67", INK, 9) + ell(250, 1080, 70, 84, SKIN, INK, 8)
      + path("M180,1040 Q250,980 320,1040 Q330,1000 250,990 Q170,1000 180,1040 Z", "#5d6350", INK, 7) + ell(236, 1086, 18, 4, INK, "none") + ell(272, 1086, 18, 4, INK, "none")
      + hand(760, 1500, -80, "weak", 1.2, "#7a6048"), focus=(0.45, 0.52))

# ------------------------------------------------------------------ years later
def _years(ts, t):
    ph = (ts * 0.9) % 1.0
    sx = 700 - ph * 1400
    beam = poly([(420 + sx, 1750), (940 + sx, 1750), (1100 + sx, 2400), (260 + sx, 2400)], "#d7e0e8", "none", 0, 0.13)
    dark = rect(0, 0, CW, 1750, "#0a0c10", "none", 0, op=0.28 * (0.5 - 0.5 * math.cos(ts * 5.6)))
    return wrap(beam + dark)


S("years", bg=wall_plaster(80, 0, 1750, "#383e45", "#434a52") + window(420, 330, 520, 700, 0.0, "#b3c2d0", panes=(2, 3)) + planks(1750, "#2a2520"),
  mid=rect(380, 1060, 600, 44, "#5a4a3c", INK, 8) + bulb(680, 1010, 0.55, dry=True),
  actor=dict(box=(0, 0, CW, 2400), fn=lambda ts, t: _years(ts, t)), focus=(0.5, 0.45))


def back_view(x, y, s, who="grown", head_col="#2e2622"):
    c = WHO[who]
    b = path("M-170,300 Q-176,150 -70,120 L70,120 Q176,150 170,300 L170,760 L-170,760 Z", c["cloth"], INK, 8) + rect(-40, 40, 80, 100, SKIN_S, INK, 7) + ell(0, -10, 100, 112, head_col, INK, 8) + ell(0, -128, 46, 40, head_col, INK, 8) + path("M-60,-60 Q0,-30 60,-60", "none", "#5a4a40", 6, 0.6)
    return g(b, f"translate({x} {y}) scale({s})")


S("grown_back", bg=rect(-20, -20, CW + 40, CH + 40, "#2b3138", "none", 0) + window(150, 260, 1050, 1250, 0.0, "#c3d0dc", panes=(3, 4), view="") + vlight(675, 1500, 675, 2300, 320, 500, "#dbe5ee", 0.2),
  mid=back_view(675, 1120, 2.4), glow="", focus=(0.5, 0.45))
S("street_spring", bg=rect(-20, -20, CW + 40, CH + 40, "#6a7782", "none", 0) + radial(675, 400, 1000, "#c7d2db", 0.6, 0.2) + gable_row(1450, -40, 1400, 91, ("#5b5f66", "#51545b", "#636058", "#585d66"), 0.0, (600, 900))
   + rect(-30, 1450, CW + 60, 1100, "#5a6670", INK, 8) + "".join(path(f"M{40 + k * 230},1520 q60,-12 120,0", "none", "#aab6c0", 5, 0.6) for k in range(6)),
  mid="".join(g(line(0, 0, 0, -280, INK, 22) + line(0, 0, 0, -280, "#3a302a", 14) + "".join(ell(dx, -300 + dy, 70, 56, "#76904f", INK, 6) for dx, dy in ((-50, 40), (40, 10), (0, -50), (-20, 70), (60, 60))), f"translate({x} 1700) scale(1.2)") for x in (170, 1190))
      + person_sil(700, 1900, 1.1, "#2a2a30", bag=False), focus=(0.5, 0.55))
S("door_daughter", bg=wall_plaster(95, 0, 2400, "#363c43", "#40474f"),
  mid=rect(300, 420, 750, 1550, "#cfd8e0", INK, 12) + g(path("M0,-10 Q-30,40 -50,200 L50,200 Q30,40 0,-10 Z", "#121216", INK, 6), "translate(675 1280) scale(2.4)") * 0
      + g(ell(0, -170, 70, 76, "#121216", INK, 7) + path("M-90,-120 Q-150,0 -140,150 Q-110,100 -90,-60Z M90,-120 Q150,0 140,150 Q110,100 90,-60Z", "#121216", INK, 6) + path("M-78,-90 Q0,-120 78,-90 L110,420 L-110,420 Z", "#121216", INK, 7), "translate(675 1480) scale(2.4)")
      + rect(300, 420, 750, 1550, "none", INK, 16), focus=(0.5, 0.5))
S("drawer", bg=table_top("#33291f", 30) + rect(100, 300, 1150, 1300, "#4b3b2c", INK, 12) + rect(160, 380, 1030, 1140, "#1d1712", INK, 10),
  mid=g(path("M0,0 L240,-30 L260,40 L10,70 Z", "#9a9275", INK, 6), "translate(250 700) rotate(-8)") + g(rect(0, 0, 70, 70, "#7a7a72", INK, 6) + rect(10, 10, 18, 18, INK, "none", 0), "translate(900 560) rotate(22)")
      + g(path("M0,0 L90,0 L90,18 L0,18 Z", "#c9c3a5", INK, 5), "translate(300 1260) rotate(-20)") + bulb(700, 960, 1.35, rot=-32, dry=True) + speckle(31, 40, 180, 420, 1160, 1480, "#000", 0.35, 3, 8),
  glow=bulb_glow(700, 960, 440, 0.8), focus=(0.5, 0.42))

# ------------------------------------------------------------------ the last facts
def _windows_grid(lit=(13,)):
    out = rect(-20, -20, CW + 40, CH + 40, "#171d23", "none", 0) + radial(675, 500, 900, "#2b3743", 0.5, 0.2)
    k = 0
    for r in range(8):
        for c in range(5):
            x = 120 + c * 240; y = 200 + r * 230
            out += rect(x, y, 150, 170, "#caa660" if k in lit else "#202730", INK, 7) + line(x + 75, y, x + 75, y + 170, INK, 6) + line(x, y + 80, x + 150, y + 80, INK, 6)
            k += 1
    return out


S("winter_wide", bg=rect(-20, -20, CW + 40, CH + 40, "#12171d", "none", 0) + radial(675, 420, 900, "#33414d", 0.45, 0.2) + gable_row(1700, -40, 1400, 101, ("#262a30", "#22262c", "#2c2b29"), 0.0, (900, 1300)) + snow_ground(1700, 9) + speckle(19, 150, 0, 0, CW, 1700, "#c9d3dc", 0.5, 2, 5),
  mid="", focus=(0.5, 0.5))
S("windows_grid", bg=_windows_grid((13, 31)), glow=radial(915, 745, 260, "#ffcf6a", 0.35, 0.3) + radial(435, 1625, 260, "#ffcf6a", 0.3, 0.3), focus=(0.5, 0.45))
S("belly_bulb", bg=rect(-20, -20, CW + 40, CH + 40, "#1a2027", "none", 0) + radial(675, 1000, 800, "#33404c", 0.4, 0.2),
  mid=ell(470, 600, 120, 130, "#2e2622", INK, 9) + ell(430, 520, 60, 56, "#2e2622", INK, 8)
      + path("M520,700 C470,760 470,880 460,1000 C450,1250 470,1500 500,1700 C500,1900 520,2100 530,2400 L800,2400 C790,2100 790,1900 800,1740 C940,1700 1090,1560 1100,1330 C1110,1130 1000,1010 860,990 C800,960 770,900 740,830 C720,770 700,720 700,690 Z", "#706f72", INK, 10)
      + path("M520,700 C560,640 660,640 700,690", "none", INK, 8) + ell(655, 560, 112, 128, "#8d8c8b", INK, 9) + path("M545,480 Q600,430 700,470 Q730,540 700,560 Q640,520 545,540 Z", "#2e2622", INK, 8),
  glow=radial(950, 1330, 340, AMBER, 0.55, 0.3) + radial(950, 1330, 130, "#ffe3a0", 0.6, 0.3), actor=None, focus=(0.62, 0.55))
SCENES["belly_bulb"]["fg"] = wrap(bulb(950, 1330, 0.55))
S("sugar_bowl", bg=table_top("#33281f", 40),
  mid=bowl(675, 1000, 1.7, 0.0) + "".join(g(rect(-28, -28, 56, 56, "#e5e4dc", INK, 5, 6) + line(-28, -8, 28, -20, "#b0afa6", 3), f"translate({x} {y}) rotate({r})") for x, y, r in ((600, 940, 12), (690, 990, -20), (740, 900, 30), (640, 1050, 50), (780, 1010, 8), (560, 1020, -12), (700, 850, -40))),
  focus=(0.5, 0.42))
S("folder", bg=table_top("#2c241d", 41),
  mid=g(rect(-420, -560, 840, 1120, "#a89a72", INK, 10) + rect(-420, -560, 300, 70, "#a89a72", INK, 10) + paper_sheet(0, 40, 700, 900, 3, PAPER, 9)
        + text(0, -250, "HONGERWINTER", 70, INK) + text(0, -170, "STUDIE", 70, INK)
        + path("M-250,150 L-130,40 L-30,110 L90,-40 L220,60", "none", "#7a2a2a", 10) + line(-260, 250, 240, 250, "#6a5d44", 6), "translate(675 1000) rotate(-3)"),
  focus=(0.5, 0.42))
S("final_bulb", bg=wall_plaster(110, 0, 1500, "#262c32", "#303740") + rect(-20, 1500, CW + 40, 1000, "#2a2018", INK, 8) + speckle(7, 150, 0, 1500, CW, 2400, "#0a0806", 0.4, 3, 11),
  mid=ell(675, 1500, 420, 90, "#3a2c20", INK, 8) + bulb(675, 1400, 1.05),
  glow=bulb_glow(675, 1300, 560, 0.9),
  actor=dict(box=(250, 200, 1100, 1550), fn=lambda ts, t: wrap(sprout(675, 1330, smooth((ts - 0.3) / 3.0) * 1.05) + bulb(675, 1400, 1.05) if ts > 0.0 else "")), focus=(0.5, 0.45))


# ================================================================== OPENING v3: roulette globe (blue, green land), stops on the Netherlands, drains to grey
_LAND = {
 "eurasia": [(-10,36),(-9,43),(-4,48),(2,51),(5,53),(8,55),(10,58),(5,62),(15,69),(30,71),(60,69),(80,73),(110,77),(140,72),(170,69),(180,65),(160,58),(142,52),(135,43),(122,38),(122,30),(110,20),(105,10),(100,2),(98,15),(92,22),(80,15),(77,8),(72,20),(60,25),(57,26),(50,30),(48,28),(44,13),(35,30),(30,36),(27,40),(24,38),(20,40),(15,38),(12,44),(3,43),(-2,37)],
 "africa": [(-17,21),(-10,35),(10,37),(32,31),(43,12),(51,12),(40,-5),(40,-16),(33,-27),(20,-35),(12,-18),(9,4),(-8,5),(-17,14)],
 "namerica": [(-168,66),(-140,70),(-95,72),(-65,60),(-55,50),(-67,44),(-76,35),(-81,25),(-97,26),(-95,17),(-87,14),(-80,8),(-90,14),(-105,20),(-118,32),(-124,40),(-125,49),(-140,60),(-165,60)],
 "samerica": [(-80,8),(-62,10),(-50,0),(-35,-6),(-40,-22),(-58,-38),(-66,-55),(-74,-50),(-72,-30),(-70,-18),(-81,-5)],
 "australia": [(114,-22),(131,-12),(142,-11),(153,-27),(146,-39),(135,-34),(115,-34)],
 "greenland": [(-55,60),(-20,70),(-20,82),(-60,82),(-72,76)],
}



def _dense(pts, step=3.0):
    out = []
    for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
        n = max(1, int(max(abs(c - a), abs(d - b)) / step))
        out += [(a + (c - a) * k / n, b + (d - b) * k / n) for k in range(n)]
    return out


def _proj(lon, lat, lon0, lat0, R, cx, cy):
    l, p, l0, p0 = map(math.radians, (lon, lat, lon0, lat0))
    x = math.cos(p) * math.sin(l - l0)
    y = math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l - l0)
    vis = math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l - l0)
    if vis < 0:
        n = math.hypot(x, y) or 1.0; x, y = x / n, y / n
    return cx + R * x, cy - R * y, vis > 0


import json as _json, os as _os
import numpy as np
_HERE = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) if "__file__" in globals() else "."


def _densify_np(ring, step=2.0):
    ring = [tuple(q) for q in ring]
    lons = np.degrees(np.unwrap(np.radians([q[0] for q in ring])))      # remove +-180 jumps so no edge sweeps across the globe
    ring = [(lo, q[1]) for lo, q in zip(lons, ring)]
    out = []
    for (a, b), (c, d) in zip(ring[:-1], ring[1:]):
        n = max(1, int(max(abs(c - a), abs(d - b)) / step))
        out += [(a + (c - a) * k / n, b + (d - b) * k / n) for k in range(n)]
    out.append(ring[-1])
    return np.array(out, float)


def _load_geo():
    land = _json.load(open(f"{_HERE}/geo_land.json"))
    rings = []
    for f in land["features"]:
        g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly_ in polys:
            r = np.array(poly_[0], float)
            if r[:, 1].min() < -60 or len(r) < 4: continue            # skip Antarctica and specks
            rings.append(_densify_np(poly_[0]))
    bor = _json.load(open(f"{_HERE}/geo_borders.json"))["coordinates"]
    lines = [_densify_np(l, 3.0) for l in bor if len(l) > 1]
    return rings, lines


_RINGS, _BLINES = _load_geo()


def _proj_np(arr, lon0, lat0, R, cx, cy):
    l = np.radians(arr[:, 0]); p = np.radians(arr[:, 1]); l0 = math.radians(lon0); p0 = math.radians(lat0)
    x = np.cos(p) * np.sin(l - l0)
    y = math.cos(p0) * np.sin(p) - math.sin(p0) * np.cos(p) * np.cos(l - l0)
    vis = math.sin(p0) * np.sin(p) + math.cos(p0) * np.cos(p) * np.cos(l - l0)
    back = vis < 0
    n = np.hypot(x, y); n[n == 0] = 1.0
    x = np.where(back, x / n, x); y = np.where(back, y / n, y)
    return cx + R * x, cy - R * y, ~back
_STOPS = [(0.75, -98, 38), (1.45, 78, 22), (2.1, 112, 32), (2.75, 8, 8), (3.4, -52, -12), (4.0, 150, -25), (4.7, 5.5, 52.0)]   # (time, lon, lat)
_TICKS = [t for t, _, _ in _STOPS]


def _aim(ts):
    """Roulette: spin to a place, pause briefly, spin on; the last stop is the Netherlands."""
    lon, lat, t0 = 20.0, 10.0, 0.0
    for k, (t1, lo, la) in enumerate(_STOPS):
        hold = 0.14 if k < len(_STOPS) - 1 else 0.0
        if ts < t1 - hold:
            u = smooth((ts - t0) / max(0.01, (t1 - hold) - t0)) if k < len(_STOPS) - 1 else 1 - (1 - min(1.0, (ts - t0) / max(0.01, t1 - t0))) ** 3
            d = ((lo - lon + 180) % 360) - 180 - 360 * (1 if k < 3 else 0)
            return lon + d * u, lat + (la - lat) * u
        if ts < t1:
            return lo, la
        lon, lat, t0 = lo, la, t1
    return _STOPS[-1][1], _STOPS[-1][2]


def _globe(ts, t, cx=675, cy=1090, R=520):
    lon0, lat0 = _aim(ts)
    gray = smooth((ts - 5.6) / 1.2)
    out = ""
    # night sky with stars (drawn here so the whole frame can drain to grey)
    out += rect(-20, -20, CW + 40, CH + 40, "#1c2a4d", "none", 0) + speckle(77, 90, 0, 0, CW, CH, "#aeb9d6", 0.6, 2, 4)
    out += ell(cx, cy, R + 60, R + 60, "#2a3d6b", "none", op=0.9)
    out += ell(cx, cy, R, R, "#4a8fd0", INK, 10)
    land = ""
    for ring in _RINGS:
        xs, ys, vis = _proj_np(ring, lon0, lat0, R, cx, cy)
        if vis.any():
            land += '<path d="M' + " L".join(f"{x:.0f},{y:.0f}" for x, y in zip(xs, ys)) + 'Z" fill="#92a96a" stroke="#0d0c10" stroke-width="4"/>'
    bord = ""
    for ln in _BLINES:
        xs, ys, vis = _proj_np(ln, lon0, lat0, R, cx, cy)
        if not vis.any(): continue
        seg = []
        for x, y, v in zip(xs, ys, vis):
            if v: seg.append(f"{x:.0f},{y:.0f}")
            elif seg:
                bord += '<path d="M' + " L".join(seg) + '" fill="none" stroke="#5f7442" stroke-width="2"/>'; seg = []
        if len(seg) > 1: bord += '<path d="M' + " L".join(seg) + '" fill="none" stroke="#5f7442" stroke-width="2"/>'
    land += bord
    cid = uid()
    shade = (f'<defs><radialGradient id="{cid}" cx="0.35" cy="0.3" r="0.8"><stop offset="0.5" stop-color="#001030" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#001030" stop-opacity="0.45"/></radialGradient></defs><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#{cid})"/>')
    out += clipped(ell(cx, cy, R, R, "#000", "none"), land) + shade + ell(cx, cy, R, R, "none", INK, 10)
    # needle: white pin at the top, red-orange pointer down to the centre
    py = cy - R - 40
    out += poly([(cx - 20, py + 10), (cx + 20, py + 10), (cx, cy - 20)], "#e8552a", INK, 6) + ell(cx, py, 26, 26, "#f1ede2", INK, 7) + ell(cx, py, 8, 8, INK, "none")
    # burst on the last stop
    if ts > 4.7:
        a = ts - 4.7
        if a < 0.8:
            for k in range(12):
                ang = k * math.pi / 6; r0 = 60 + 150 * smooth(a / 0.5); r1 = r0 + 70 * (1 - a / 0.8)
                out += line(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * r1, cy + math.sin(ang) * r1, "#f1ede2", 7, 1 - a / 0.8)
        out += ell(cx, cy, 36, 36, "none", "#f1ede2", 7, op=min(1, a * 3)) + (ell(cx, cy, 11, 11, AMBER, INK, 4) if a > 0.1 else "")
    # titles
    def T(txt, y, col, size, a): return text(CW / 2, y, txt, size, col, extra=f'opacity="{a:.2f}" stroke="{INK}" stroke-width="10" paint-order="stroke"') if a > 0.01 else ""
    if ts < 4.6:
        out += T("Waar word je", 280, "#f4efe2", 118, 1) + T("deze keer geboren?", 405, "#ffb02e", 118, 1)
    else:
        out += T("NEDERLAND", 300, "#f4efe2", 128, smooth((ts - 4.6) / 0.25)) + T("Amsterdam", 425, "#ffb02e", 112, smooth((ts - 5.0) / 0.3))
    fid = uid(); sat = 1 - gray; dim = 1 - 0.35 * gray
    return (f'<defs><filter id="{fid}"><feColorMatrix type="saturate" values="{sat:.3f}"/><feComponentTransfer><feFuncR type="linear" slope="{dim:.3f}"/>'
            f'<feFuncG type="linear" slope="{dim:.3f}"/><feFuncB type="linear" slope="{dim:.3f}"/></feComponentTransfer></filter></defs>'
            f'<g filter="url(#{fid})">{wrap(out)}</g>')


S("globe", bg=rect(-20, -20, CW + 40, CH + 40, "#1c2a4d", "none", 0),
  actor=dict(box=(0, 0, CW, CH), fn=_globe), focus=(0.5, 0.45))


# ================================================================== optional image backgrounds (drop files in backgrounds/<key>.png)
BG_MAP = {
    "kitchen_a": ["child_front", "mom_sad", "grown_front", "mom_eyes", "mom_whisper"],
    "kitchen_b": ["child_smile", "mom_smile", "mom_weak", "child_scared", "grown_whisper"],
    "wall_plain": ["child_up", "lamp_dark"],
    "living_room": ["daughter_front", "daughter_ask"],
    "street_night": ["city_night"], "street_snow": ["street_wide"], "checkpoint": ["checkpoint"], "market": ["market_empty"],
    "stove": ["stove_cold", "mom_back_pot"], "road_polder": ["road_wide"], "snow_field": ["father_back"],
    "door_light": ["door_silhouette", "door_daughter"], "bedroom": ["bed_wide", "bed_still"],
    "rooftops": ["rooftops_sky"], "sky_bread": ["bread_fall"], "years_room": ["years"], "window_back": ["grown_back"],
    "street_spring": ["street_spring"], "drawer": ["drawer"], "street_night_wide": ["winter_wide"], "wood_table": [],
}
for _key, _names in BG_MAP.items():
    for _ext in ("png", "jpg", "jpeg", "webp"):
        _f = f"{_HERE}/backgrounds/{_key}.{_ext}"
        if _os.path.exists(_f):
            _layer = wrap(img_layer(_f), wob=False)
            for _n in _names:
                if _n in SCENES: SCENES[_n]["bg"] = _layer
            break
