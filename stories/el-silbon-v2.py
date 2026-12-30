"""Scenes for el-silbon-v2 (El Silbon, the Whistler, Venezuelan llanos; second, fully redrawn version of 124).
Animated: El Silbon (new detailed rig), his grandfather and lone walkers (human rig), dogs (new rig). SFX: his rising whistle, near and far."""
import math, random
import numpy as np
from toon import *

SCENES = {}
sn = math.sin
ND = 'stroke="none"'
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: cl(v) ** 2 * (3 - 2 * cl(v))


# ------------------------------------------------------------------ El Silbon
def seg(L, w0, w1, col, w=5):
    """One tapered limb part from (0,0) down to (0,L), with a dark side and a light streak."""
    return (f'<path d="M{-w0},0 Q{-w0 * 1.08},{L * .5:.0f} {-w1},{L} Q0,{L + w1 * 1.3:.0f} {w1},{L} Q{w0 * 1.08},{L * .5:.0f} {w0},0 Q0,{-w0 * 1.4:.0f} {-w0},0Z" fill="{col}" stroke-width="{w}"/>'
            f'<path d="M{w0 * .2:.1f},{-w0 * .6:.1f} Q{w0 * .5:.1f},{L * .5:.0f} {w1 * .2:.1f},{L + w1 * .6:.0f} Q{w1 * .8:.1f},{L + w1 * .3:.0f} {w1 * .85:.1f},{L} Q{w0 * .95:.1f},{L * .5:.0f} {w0 * .85:.1f},0Z" fill="{tint(col, -.36)}" {ND} opacity=".75"/>'
            f'<path d="M{-w0 * .6:.1f},{L * .12:.0f} Q{-w0 * .72:.1f},{L * .4:.0f} {-w1 * .6:.1f},{L * .75:.0f}" fill="none" stroke="{tint(col, .25)}" stroke-width="3.5" opacity=".7"/>')


def bone(x, y, rot, L=70, col="#e9e1c8"):
    h = L / 2
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})"><path d="M-5,{-h + 8} Q-3,0 -5,{h - 8} Q-18,{h - 6} -13,{h + 7} Q-5,{h + 13} 0,{h + 4} Q5,{h + 13} 13,{h + 7} Q18,{h - 6} 5,{h - 8} Q3,0 5,{-h + 8} '
            f'Q18,{-h + 6} 13,{-h - 7} Q5,{-h - 13} 0,{-h - 4} Q-5,{-h - 13} -13,{-h - 7} Q-18,{-h + 6} -5,{-h + 8}Z" fill="{col}" stroke-width="4"/><path d="M2,{-h + 10} Q4,0 2,{h - 10}" fill="none" stroke="{tint(col, -.35)}" stroke-width="3"/></g>')


def skull(x, y, s=1.0, rot=0.0, col="#e9e1c8"):
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s})"><path d="M-34,-6 Q-38,-48 0,-50 Q38,-48 34,-6 Q32,8 20,12 L18,32 Q0,40 -18,32 L-20,12 Q-32,8 -34,-6Z" fill="{col}" stroke-width="5"/>'
            f'<path d="M14,-46 Q30,-10 12,34 L18,31 L20,12 Q31,8 33,-6 Q36,-40 14,-46Z" fill="{tint(col, -.35)}" {ND} opacity=".6"/>'
            '<path d="M-24,-12 Q-14,-24 -5,-10 Q-8,4 -18,2 Q-26,0 -24,-12Z M24,-12 Q14,-24 5,-10 Q8,4 18,2 Q26,0 24,-12Z M0,2 l-5,11 h10Z" fill="#17120e" stroke-width="2"/><path d="M-9,22 v12 M0,23 v13 M9,22 v12" fill="none" stroke-width="3"/></g>')


def sack(sw=0.0):
    c = "#8a6e46"; d = tint(c, -.45)
    return (f'<g transform="rotate({sw:.1f})">' + bone(-58, -26, -28, 96) + bone(34, -34, 24, 90) + bone(2, -44, -4, 100) + skull(-20, -34, .95, -14)
            + f'<path d="M-52,0 Q-118,54 -122,150 Q-122,262 -34,276 Q70,286 96,214 Q116,110 44,0 Q0,22 -52,0Z" fill="{c}"/>'
              f'<path d="M26,12 Q82,120 40,276 Q84,262 95,212 Q112,110 44,2Z" fill="{d}" {ND} opacity=".6"/>'
              f'<path d="M-52,-2 Q0,24 46,0 M-50,12 Q0,38 52,14" fill="none" stroke="#cdb680" stroke-width="8"/>'
              f'<path d="M-40,34 Q-74,90 -76,150 M-8,40 Q-22,110 -10,170 M24,36 Q50,90 50,150 M-96,190 q34,30 78,22 M-60,236 q50,14 90,-8" fill="none" stroke="{d}" stroke-width="4"/>'
              f'<path d="M-66,120 l52,-12 l10,54 l-54,10Z" fill="{tint(c, .14)}" stroke-width="4"/><path d="M-72,130 l12,-3 M-70,148 l12,-3 M-40,106 l4,12 M-22,102 l4,12 M-8,122 l12,-4 M-6,142 l12,-3 M-46,160 l3,13 M-26,156 l3,13" fill="none" stroke="#2c2012" stroke-width="4"/>'
              f'<path d="M-96,104 Q-92,70 -70,48" fill="none" stroke="{tint(c, .35)}" stroke-width="6" opacity=".8"/></g>')


def silbon2(x, y, s=1.0, t=0.0, mode="stand", flip=False, look=(0.0, 0.0), whistle=False, tilt=0.0, bag=True, k=1.0, alpha=1.0):
    """Rigged El Silbon (~800 units tall, feet at (x, y)): starved giant in a torn llanero shirt, wide ragged straw hat, sack of bones on his shoulder.
    mode: stand | walk (long slow strides) | loom (bends forward, long arm reaching, k = 0..1 how far) | recoil (arm in front of his face, leaning back). whistle=True purses his lips."""
    f = -1 if flip else 1; lx, ly = look
    skin, shirt, pants, hatc = "#a9b5a2", "#b3a88c", "#3c3a44", "#a08450"
    sd, dk = tint(skin, -.35), tint(skin, -.62)
    ph = t * 2.5; walk = mode == "walk"
    bob = -abs(sn(ph)) * 12 if walk else sn(t * 1.3) * 4
    lean = {"walk": 7, "loom": 7 + 15 * k, "recoil": -13}.get(mode, 2) + sn(t * .9) * 1.2
    la, ra, lk, rk = -5, 5, 4, -3
    if walk: la, ra, lk, rk = -sn(ph) * 25, sn(ph) * 25, max(0, sn(ph + 1.3 + math.pi)) * 40, max(0, sn(ph + 1.3)) * 40
    if mode == "recoil": la, ra = 12, -16
    blink = .08 if (t % 4.7) < .13 else 1.0
    FL = f'fill="none" stroke="{tint(shirt, -.6)}" stroke-width="3.5"'

    def leg(a, kk):
        g = f'<g transform="rotate({a:.1f})"><g transform="translate(0,168) rotate({kk:.1f})">' + seg(150, 13, 9, skin)
        g += (f'<path d="M-12,138 Q-18,158 -14,166 H46 Q58,164 52,156 Q34,146 12,138Z" fill="{skin}" stroke-width="5"/><path d="M26,152 v10 M36,154 v9 M45,157 v7" fill="none" stroke-width="3"/><path d="M-12,164 H50" stroke="{dk}" stroke-width="3"/>')
        g += (f'<path d="M-22,-6 Q-25,50 -21,92 l8,-10 l5,18 l9,-15 l6,20 l6,-18 l9,8 Q26,50 22,-6 Q0,-20 -22,-6Z" fill="{pants}"/><path d="M5,-8 Q9,46 5,96 l3,8 l6,-18 l7,6 Q24,48 20,-4Z" fill="{tint(pants, -.4)}" {ND} opacity=".8"/>'
              f'<path d="M-14,14 l22,8 l-4,12 l-20,-6Z" fill="{sd}" stroke-width="3.5"/></g>')
        g += (f'<path d="M-29,-10 Q-30,90 -23,170 Q0,186 23,170 Q30,90 29,-10Z" fill="{pants}"/><path d="M8,-8 Q12,90 5,180 Q18,178 22,168 Q28,90 27,-8Z" fill="{tint(pants, -.4)}" {ND} opacity=".8"/>'
              f'<path d="M-19,20 Q-22,80 -17,130" fill="none" stroke="{tint(pants, .22)}" stroke-width="5"/><path d="M-18,150 q12,10 24,4 M-16,136 q8,6 16,4" fill="none" stroke="{tint(pants, -.6)}" stroke-width="3.5"/></g>')
        return g

    def hand(curl, sc=1.0):
        """Long bony fingers; curl 0 = stretched, 1 = closed."""
        g = f'<g transform="scale({sc})"><path d="M-12,-6 Q-20,18 -14,36 Q0,46 15,36 Q19,14 11,-6Z" fill="{skin}" stroke-width="4.5"/>'
        for i, (hx, a0, L) in enumerate(((-13, 14, 40), (-4, 4, 50), (5, -5, 48), (13, -15, 40))):
            a = a0 * (1 - curl * .5) + sn(t * 2.2 + i) * 3
            g += (f'<g transform="translate({hx},32) rotate({a:.1f})"><g transform="translate(0,{L * .5:.0f}) rotate({-60 * curl:.0f})"><path d="M-5,-3 L-4,{L * .52:.0f} L0,{L * .52 + 15:.0f} L5,{L * .5:.0f} L5,-3Z" fill="{skin}" stroke-width="3.5"/><path d="M-3,{L * .5:.0f} L0,{L * .52 + 15:.0f} L4,{L * .5:.0f}Z" fill="#4a4434" {ND}/></g>'
                  f'<path d="M-6,-6 L-5,{L * .54:.0f} Q0,{L * .54 + 6:.0f} 6,{L * .54:.0f} L6,-6Z" fill="{skin}" stroke-width="3.5"/></g>')
        return g + f'<path d="M-8,6 L-9,26 M0,6 V28 M8,6 L9,26" fill="none" stroke="{sd}" stroke-width="3"/><path d="M12,2 Q30,14 26,40 Q22,50 16,42 L12,26Z" fill="{skin}" stroke-width="4"/></g>'

    def arm(a, e, curl):
        return (f'<g transform="rotate({a:.1f})"><g transform="translate(0,156) rotate({e:.1f})"><g transform="translate(0,140)">{hand(curl)}</g>{seg(142, 13, 9, skin)}'
                f'<path d="M-19,-8 Q-21,24 -20,46 l8,-7 l6,14 l7,-12 l6,13 l5,-13 l8,6 Q22,20 18,-8 Q0,-20 -19,-8Z" fill="{shirt}" stroke-width="5"/><path d="M4,-10 Q8,20 6,52 l3,2 l4,-12 l6,5 Q20,20 17,-6Z" fill="{tint(shirt, -.38)}" {ND} opacity=".75"/></g>'
                f'<path d="M-25,4 Q-24,-22 0,-22 Q24,-22 25,4 Q26,80 19,156 Q0,176 -19,156 Q-26,80 -25,4Z" fill="{shirt}"/><path d="M6,-18 Q12,70 4,170 Q15,166 17,154 Q24,80 22,2 Q20,-14 6,-18Z" fill="{tint(shirt, -.38)}" {ND} opacity=".75"/>'
                f'<path d="M-17,8 Q-19,60 -14,110" fill="none" stroke="{tint(shirt, .28)}" stroke-width="5" opacity=".8"/><path d="M-16,134 q12,9 26,5 M-15,146 q8,5 16,4 M-2,40 l14,22 l-16,10Z" {FL}/></g>')

    o = (f'<g transform="translate({x:.1f},{y:.1f}) scale({f * s:.4f},{s:.4f})" {OUT} opacity="{alpha:.2f}"><ellipse cx="0" cy="4" rx="140" ry="18" fill="#000" opacity=".36" {ND}/><g transform="translate(0,{bob:.1f})">')
    o += f'<g transform="translate(26,-338)">{leg(ra, rk)}</g><g transform="translate(-26,-338)">{leg(la, lk)}</g>'
    o += f'<g transform="translate(0,-338) rotate({lean:.1f})">'
    rat = sn(t * 5) * 1.5 + (sn(ph * 2) * 4 if walk else 0)
    if bag: o += f'<g transform="translate(-92,-214)">{sack(rat + 6)}</g>'
    # far arm hangs, reaches or shields the face
    ar, er, cu = -9 + sn(t * 1.2) * 3, -10, .25
    if walk: ar, er = sn(ph) * 20 - 6, -16
    if mode == "loom": ar, er, cu = -20 - 58 * k + sn(t * 1.7) * 3, -16 - 6 * k, .12
    if mode == "recoil": ar, er, cu = -66 + sn(t * 13) * 2, -150, .05
    # torn shirt, ribs showing through
    sw = sn(t * 1.6) * 5 + (sn(ph) * 9 if walk else 0)
    o += (f'<path d="M-46,-232 Q-76,-226 -70,-180 Q-58,-90 -50,-20 L{-60 + sw:.0f},44 l16,-14 l10,30 l15,-26 l13,34 l14,-32 l14,24 l10,-28 l17,18 L50,-20 Q58,-90 70,-180 Q76,-226 46,-232 Q0,-250 -46,-232Z" fill="{shirt}"/>'
          f'<path d="M22,-238 Q40,-120 20,-10 L{16 + sw:.0f},40 l12,20 l10,-28 l12,12 L48,-20 Q56,-90 67,-180 Q72,-220 44,-229Z" fill="{tint(shirt, -.38)}" {ND} opacity=".7"/>'
          f'<path d="M-20,-236 L-6,-150 L16,-236 Q0,-244 -20,-236Z" fill="{sd}" stroke-width="4"/><path d="M-13,-214 q10,8 20,0 M-9,-194 q7,6 14,0 M-3,-236 V-170" fill="none" stroke="{dk}" stroke-width="3.5"/>'
          f'<path d="M-46,-140 Q-20,-152 -6,-128 Q-2,-84 -16,-66 Q-36,-62 -44,-84 L-36,-96 L-48,-112Z" fill="{sd}" stroke-width="4"/><path d="M-42,-126 Q-24,-134 -8,-118 M-38,-106 Q-22,-114 -6,-98 M-40,-86 Q-24,-94 -9,-80" fill="none" stroke="{tint(skin, .12)}" stroke-width="6"/>'
          f'<path d="M-58,-200 Q-60,-170 -54,-146 M-46,-50 Q-48,-20 -50,8" fill="none" stroke="{tint(shirt, .3)}" stroke-width="6" opacity=".8"/><path d="M30,-190 q-10,40 6,80 M12,-60 q14,18 32,10 M-30,-46 q10,14 28,12 M36,-150 l12,18" {FL}/>'
          '<path d="M-52,-26 Q0,-10 52,-26 L52,-12 Q0,6 -52,-12Z" fill="#6a5230" stroke-width="4"/><path d="M-6,-14 q-12,30 -4,62 M4,-14 q14,26 8,54" fill="none" stroke="#6a5230" stroke-width="8"/><path d="M-40,-22 l6,12 M-24,-18 l6,12 M12,-17 l6,-0 M28,-20 l5,11" fill="none" stroke="#2c2012" stroke-width="3"/>')
    neck = f'<path d="M-15,-292 Q-11,-256 -22,-232 Q0,-214 22,-232 Q11,-256 15,-292Z" fill="{sd}"/><path d="M-6,-280 L-9,-236 M7,-280 L9,-236" fill="none" stroke="{dk}" stroke-width="4"/>'
    if mode != "recoil": o += neck + f'<g transform="translate(56,-212)">{arm(ar, er, cu)}</g>'
    else: o += neck
    # head
    hr = sn(t * .8) * 3 + lx * 6 + tilt - lean * .5
    o += f'<g transform="translate({lx * 5:.1f},-306) rotate({hr:.1f}) scale(1.2)">'
    for i, (hx, L) in enumerate(((-46, 88), (-38, 116), (-30, 74), (32, 80), (40, 118), (47, 84))):          # lank hair
        q = sn(t * 1.4 + i) * 5
        o += f'<path d="M{hx - 7},-56 Q{hx - 9 + q * .4:.1f},{L * .3:.0f} {hx + q:.1f},{L - 36} Q{hx + 9 + q * .4:.1f},{L * .3:.0f} {hx + 7},-56Z" fill="#23241f" stroke-width="3.5"/>'
    o += (f'<path d="M-41,-20 q-15,-6 -13,12 q3,17 15,13Z M41,-20 q15,-6 13,12 q-3,17 -15,13Z" fill="{sd}" stroke-width="4"/>'
          f'<path d="M-43,-46 Q-44,-92 0,-94 Q44,-92 43,-46 Q46,-12 33,8 Q30,38 14,58 Q0,68 -14,58 Q-30,38 -33,8 Q-46,-12 -43,-46Z" fill="{skin}" stroke-width="5"/>'
          f'<path d="M18,-90 Q36,-30 20,8 Q18,40 4,63 Q10,62 14,57 Q28,38 32,8 Q44,-12 41,-46 Q42,-80 18,-90Z" fill="{sd}" {ND} opacity=".7"/>'
          f'<path d="M-37,4 Q-20,8 -17,40 Q-29,32 -32,10Z M37,4 Q20,8 17,40 Q29,32 32,10Z" fill="{dk}" {ND} opacity=".6"/>'                     # hollow cheeks
          f'<path d="M-40,-54 Q0,-64 40,-54 Q42,-40 38,-34 Q0,-46 -38,-34Z" fill="#0c0e0c" {ND} opacity=".5"/>')                                       # shadow of the hat
    for ex in (-19, 19):
        px, py = ex + lx * 5, -17 + ly * 4
        o += f'<path d="M{ex - 19},-20 Q{ex - 12},-38 {ex + 4},-35 Q{ex + 20},-32 {ex + 18},-14 Q{ex + 10},3 {ex - 4},2 Q{ex - 18},0 {ex - 19},-20Z" fill="#14160f" {ND} opacity=".9"/>'
        if blink < .5: o += f'<path d="M{ex - 13},-17 Q{ex},-11 {ex + 13},-17" fill="none" stroke="{sd}" stroke-width="5"/>'; continue
        o += (f'<circle cx="{ex}" cy="-17" r="22" fill="#e6f08a" opacity=".16" {ND}/><path d="M{ex - 13},-17 Q{ex},-31 {ex + 13},-18 Q{ex},-6 {ex - 13},-17Z" fill="#e9e6b4" stroke-width="3"/>'
              f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="#c98a1c" {ND}/><circle cx="{px:.1f}" cy="{py:.1f}" r="2.7" fill="#0a0806" {ND}/><circle cx="{px - 2.2:.1f}" cy="{py - 2.4:.1f}" r="1.7" fill="#fff" {ND}/>'
              f'<path d="M{ex - 15},-16 Q{ex},-34 {ex + 15},-18" fill="none" stroke-width="5"/><path d="M{ex - 11},-3 Q{ex},4 {ex + 11},-3" fill="none" stroke="{dk}" stroke-width="3"/>')
    o += (f'<path d="M-3,-18 Q-13,8 -10,14 Q-4,17 0,20 Q5,17 11,13 Q12,6 4,-18" fill="{tint(skin, .1)}" stroke-width="3.5"/><path d="M-6,14 q3,-4 5,0 M3,14 q3,-4 5,0" fill="#14160f" stroke-width="2.5"/>')
    if whistle:
        r_ = 5.5 + sn(t * 6) * 1.3
        o += (f'<path d="M-13,38 Q-9,25 0,27 Q9,25 13,38 Q9,52 0,51 Q-9,52 -13,38Z" fill="#8a6a62" stroke-width="3.5"/><ellipse cx="0" cy="38.5" rx="{r_ * .85:.1f}" ry="{r_:.1f}" fill="#160a0a" stroke-width="2.5"/>'
              f'<path d="M-18,30 l-7,-5 M-19,39 h-8 M-17,47 l-6,5 M18,30 l7,-5 M19,39 h8 M17,47 l6,5" fill="none" stroke="{dk}" stroke-width="3"/>')
    else:
        o += ('<path d="M-23,30 Q0,40 23,29 Q17,50 0,50 Q-17,50 -23,30Z" fill="#1c0c0c" stroke-width="3.5"/>' + "".join(f'<path d="M{tx - 3},{34.5 - abs(tx) * .1:.1f} l1,8 h4 l1,-8Z" fill="#cfc59a" stroke-width="1.5"/>' for tx in (-15, -8, -1, 6, 13))
              + f'<path d="M-27,24 q2,7 5,8 M27,23 q-2,7 -5,8" fill="none" stroke="{dk}" stroke-width="3.5"/>')
    o += f'<path d="M-34,-32 l8,3 M-30,48 l4,-10 M30,48 l-4,-10 M-5,58 q5,3 10,0" fill="none" stroke="{dk}" stroke-width="3"/>'
    # ragged straw hat
    hd, hh = tint(hatc, -.4), tint(hatc, .28)
    o += (f'<path d="M-128,-50 Q-140,-66 -100,-74 L-86,-66 L-78,-78 Q0,-92 78,-78 Q138,-72 132,-54 Q126,-44 104,-44 L96,-54 L86,-42 Q0,-66 -80,-40 L-92,-50 L-100,-38 Q-122,-40 -128,-50Z" fill="{hatc}"/>'
          f'<path d="M-118,-46 Q-60,-58 0,-60 Q70,-58 120,-48 L104,-44 L96,-54 L86,-42 Q0,-66 -80,-40 L-92,-50 L-100,-38Z" fill="{hd}" {ND} opacity=".8"/>'
          f'<path d="M-48,-76 Q-56,-128 -26,-134 Q-6,-122 8,-126 Q26,-142 42,-126 Q54,-112 48,-76 Q0,-62 -48,-76Z" fill="{hatc}"/><path d="M14,-128 Q34,-110 20,-70 Q36,-70 47,-76 Q52,-110 41,-125 Q28,-138 14,-128Z" fill="{hd}" {ND} opacity=".75"/>'
          f'<path d="M-49,-90 Q0,-76 49,-90 L48,-76 Q0,-62 -48,-76Z" fill="#4a2420" stroke-width="4"/>'
          f'<path d="M-40,-118 q8,12 6,22 M-24,-126 q8,16 6,32 M-4,-120 q4,14 2,28 M-112,-60 l22,4 M-70,-70 l16,8 M-40,-66 l10,8 M50,-70 l-8,10 M84,-68 l-10,12 M112,-62 l-14,8" fill="none" stroke="{hd}" stroke-width="3"/>'
          f'<path d="M-110,-70 Q-60,-84 -50,-84 M-40,-108 Q-40,-124 -28,-128" fill="none" stroke="{hh}" stroke-width="5"/><path d="M-128,-52 l-14,8 M-104,-40 l-6,14 M100,-44 l4,16 M130,-56 l16,4 M64,-48 l2,12" fill="none" stroke="{hatc}" stroke-width="4"/></g>')
    if mode == "recoil": o += f'<g transform="translate(56,-212)">{arm(ar, er, cu)}</g>'
    # near arm holds the rope of the sack over his shoulder
    if bag:
        o += '<path d="M-92,-214 Q-76,-248 -44,-236 Q-20,-214 -26,-170" fill="none" stroke-width="17"/><path d="M-92,-214 Q-76,-248 -44,-236 Q-20,-214 -26,-170" fill="none" stroke="#cdb680" stroke-width="9"/>'
        o += f'<g transform="translate(-58,-206)">{arm(32 + rat, -188, .9)}</g>'
    else: o += f'<g transform="translate(-58,-206)">{arm(10 + sn(t * 1.2) * 3, -10, .2)}</g>'
    return o + '</g></g></g>'


# ------------------------------------------------------------------ dog
def dog(x, y, s=1.0, t=0.0, mode="run", flip=False, fur="#6a4a30", ph=0.0):
    """Side view farm dog, faces RIGHT, feet at (x, y), ~230 tall. mode: run | bark."""
    f = -1 if flip else 1; d, h = tint(fur, -.4), tint(fur, .25); run = mode == "run"
    p = t * 13 + ph
    bk = max(0, sn(t * 11 + ph)) if not run else .35 + .3 * sn(t * 9 + ph)
    by = -abs(sn(p)) * 16 if run else -bk * 9
    def leg(lx, a, k, hind, c):
        th = 'M-24,-20 Q-32,30 -12,64 L10,62 Q28,20 22,-18Z' if hind else 'M-16,-20 Q-20,24 -11,62 L10,62 Q18,24 16,-20Z'
        return (f'<g transform="translate({lx},-112) rotate({a:.1f})"><g transform="translate(0,58) rotate({k:.1f})"><path d="M-10,-6 L-8,44 Q-12,54 -6,56 H20 Q24,46 9,42 L10,-6Z" fill="{c}" stroke-width="5"/><path d="M6,48 v7 M13,49 v6" fill="none" stroke-width="2.5"/></g><path d="{th}" fill="{c}" stroke-width="5"/></g>')
    A = [sn(p) * 44, sn(p + .5) * 44, sn(p + 2.6) * 44, sn(p + 3.1) * 44] if run else [6, -4, 4, -8]
    K = [max(0, sn(p + 1.4 + o_)) * 60 for o_ in (0, .5)] + [max(0, sn(p + 4 + o_)) * 50 for o_ in (0, .5)] if run else [-6, 4, -2, 6]
    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({f * s},{s})" {OUT}><ellipse cx="10" cy="3" rx="150" ry="13" fill="#000" opacity=".34" {ND}/><g transform="translate(0,{by:.1f}) rotate({sn(p) * 4 if run else -5 * bk:.1f})">'
    o += leg(-78, A[0], K[0], True, d) + leg(74, A[2], K[2], False, d)
    o += f'<g transform="translate(-112,-150) rotate({sn(t * 9) * 12 - (10 if run else 35):.1f})"><path d="M8,-12 Q-50,-40 -92,-22 L-78,-14 L-90,-4 Q-46,-10 4,14Z" fill="{fur}" stroke-width="5"/></g>'
    o += (f'<path d="M-122,-150 Q-120,-186 -70,-186 Q0,-176 60,-198 Q104,-206 112,-160 Q112,-116 84,-94 Q40,-88 10,-108 Q-40,-124 -70,-98 Q-118,-96 -122,-150Z" fill="{fur}"/>'
          f'<path d="M-116,-130 Q-60,-132 -10,-128 Q50,-104 108,-136 Q104,-108 84,-95 Q40,-89 10,-109 Q-40,-125 -70,-99 Q-104,-98 -116,-130Z" fill="{d}" {ND} opacity=".75"/>'
          f'<path d="M-90,-176 Q-40,-172 0,-178 M20,-184 Q50,-194 72,-194" fill="none" stroke="{h}" stroke-width="6"/><path d="M18,-166 q6,22 -2,42 M34,-168 q7,24 0,46 M50,-170 q7,26 2,48 M-70,-150 q14,14 8,36" fill="none" stroke="{d}" stroke-width="4"/>')
    o += leg(-92, A[1], K[1], True, fur) + leg(88, A[3], K[3], False, fur)
    jaw = 6 + 26 * bk
    o += (f'<g transform="translate(108,-186) rotate({-14 * bk if not run else -4:.1f})"><path d="M-34,34 Q-40,-20 -6,-40 L30,-6 L10,40Z" fill="{fur}"/><path d="M-30,30 l10,-8 l4,12 l10,-10 l6,12" fill="none" stroke="{d}" stroke-width="4"/>'
          f'<g transform="translate(26,-6) rotate({jaw:.1f})"><path d="M0,0 L66,2 Q74,10 62,16 L6,22Z" fill="{d}" stroke-width="5"/><path d="M10,2 L64,4 L58,10 L12,12Z" fill="#a8303a" stroke-width="2.5"/><path d="M34,3 l4,-12 l5,12Z M52,4 l4,-11 l5,11Z" fill="#f4efe0" stroke-width="2"/></g>'
          f'<path d="M-24,-20 Q-20,-58 20,-58 Q44,-54 54,-36 L98,-24 Q108,-12 96,-2 L30,6 Q-14,14 -24,-20Z" fill="{fur}"/><path d="M-16,-4 Q30,-4 98,-8 Q98,-2 92,0 L30,6 Q0,10 -16,-4Z" fill="{d}" {ND} opacity=".7"/><path d="M88,-28 Q108,-28 106,-14 Q98,-10 90,-16Z" fill="#14100e" stroke-width="3"/>'
          f'<path d="M56,2 l4,12 l5,-13Z M76,0 l4,13 l5,-14Z" fill="#f4efe0" stroke-width="2"/><path d="M28,-40 Q38,-50 50,-36 Q40,-28 28,-34Z" fill="#f0c84a" stroke-width="3"/><circle cx="41" cy="-38" r="4" fill="#0a0806" {ND}/><path d="M24,-46 L52,-40" fill="none" stroke-width="5"/>'
          f'<path d="M-4,-52 Q-36,-86 -44,-54 Q-40,-28 -12,-28 Q2,-38 -4,-52Z" fill="{d}" stroke-width="5"/></g>')
    return o + '</g></g>'


# ------------------------------------------------------------------ places in the llanos
def moriche(x, y, h, col="#16241f", seed=1, lean=0):
    """Moriche palm of the llanos: straight trunk, crown of round fans."""
    r = random.Random(seed); tx, ty = x + lean, y - h; li = tint(col, .16)
    o = f'<path d="M{x - h * .022:.0f},{y} Q{x},{y - h * .5:.0f} {tx - h * .014:.0f},{ty} H{tx + h * .014:.0f} Q{x + h * .03:.0f},{y - h * .5:.0f} {x + h * .028:.0f},{y}Z" fill="{tint(col, .1)}" stroke="#0a0d12" stroke-width="4"/>'
    for k in range(6): o += f'<path d="M{x + (tx - x) * k / 6 - h * .016:.0f},{y - h * (.1 + k * .14):.0f} q{h * .016:.0f},{h * .008:.0f} {h * .032:.0f},0" stroke="#0a0d12" stroke-width="3" fill="none"/>'
    for a in (200, 340, 165, 15, 225, 315, 250, 290, 270):
        a += r.uniform(-8, 8); L = h * r.uniform(.2, .27); ar = math.radians(a); ex, ey = tx + math.cos(ar) * L * .62, ty + math.sin(ar) * L * .62
        d = f'M{tx:.0f},{ty:.0f} '
        for j in range(9):
            b = math.radians(a - 62 + j * 15.5); q = L * (.62 if j % 1 == 0 else .4)
            d += f'M{ex:.0f},{ey:.0f} L{ex + math.cos(b - .09) * q * .7:.0f},{ey + math.sin(b - .09) * q * .7:.0f} L{ex + math.cos(b) * q:.0f},{ey + math.sin(b) * q + q * .12:.0f} L{ex + math.cos(b + .09) * q * .7:.0f},{ey + math.sin(b + .09) * q * .7:.0f}Z '
        o += f'<path d="M{tx:.0f},{ty:.0f} L{ex:.0f},{ey:.0f}" stroke="{col}" stroke-width="{h * .012:.0f}"/><path d="{d}" fill="{li if a % 2 > 1 else col}" stroke="{col}" stroke-width="3"/>'
    return o


def gallery(y, col, seed=1, hi=130):
    """Far gallery forest along a river: soft lumpy silhouette with palms sticking out."""
    r = random.Random(seed); d = f'M-20,{y + 60} L-20,{y - 40} '; x = -20
    while x < 1370:
        w = r.randint(50, 120); d += f'Q{x + w / 2:.0f},{y - r.randint(hi // 2, hi)} {x + w},{y - r.randint(20, 50)} '; x += w
    return "".join(moriche(px, y, r.randint(int(hi * 1.6), int(hi * 2.6)), col, seed + px) for px in range(r.randint(40, 160), 1350, 260)) + f'<path d="{d} L1400,{y + 60}Z" fill="{col}"/>'


def savanna(y, col="#3a4430", seed=4, water=None):
    """Flat wet plain: near grass bigger than far grass, optional pools that mirror the sky."""
    r = random.Random(seed); o = ground(y, col, seed, pebbles=False)
    if water:
        for _ in range(4):
            wy = y + r.randint(40, 420); wx = r.randint(100, 1250); w = 90 + (wy - y) * .7
            o += f'<ellipse cx="{wx}" cy="{wy}" rx="{w:.0f}" ry="{w * .13:.0f}" fill="{water}" stroke="{tint(col, -.5)}" stroke-width="4"/><path d="M{wx - w * .5:.0f},{wy} h{w * .6:.0f}" stroke="{tint(water, .4)}" stroke-width="4" opacity=".7"/>'
    for _ in range(170):
        gy = y + (r.random() ** 1.4) * (2400 - y); q = .25 + (gy - y) / (2400 - y); gx = r.randint(-10, 1360); c = r.choice((tint(col, .22), tint(col, -.45), tint(col, .1), "#7a7040"))
        o += f'<path d="M{gx},{gy:.0f} q{-6 * q:.0f},{-40 * q:.0f} {-22 * q:.0f},{-66 * q:.0f} M{gx},{gy:.0f} q0,{-50 * q:.0f} {4 * q:.0f},{-92 * q:.0f} M{gx},{gy:.0f} q{6 * q:.0f},{-36 * q:.0f} {24 * q:.0f},{-60 * q:.0f}" stroke="{c}" stroke-width="{max(2, 7 * q):.1f}" fill="none"/>'
    return o


def tallgrass(y=2420, col="#0f1a14", seed=2, h=300):
    r = random.Random(seed); o = ''
    for i in range(46):
        x = i * 30 + r.randint(-14, 14); hh = h * r.uniform(.4, 1) * (1.25 - .7 * math.sin(math.pi * x / 1350)); b = r.randint(-50, 50)
        o += f'<path d="M{x - 9},{y} Q{x},{y - hh * .6:.0f} {x + b},{y - hh:.0f} Q{x + 10},{y - hh * .5:.0f} {x + 9},{y}Z" fill="{col}"/>'
    return o


def rancho(x, y, s=1.0, lit="#f6c25a", sign=None):
    """Llanero house: mud wall, thatched palm roof, porch posts, hammock."""
    o = f'<g transform="translate({x},{y}) scale({s})" {OUT}><rect x="-250" y="-250" width="500" height="250" fill="#9a7650"/><path d="M60,-250 H250 V0 H100Z" fill="#6e5238" {ND} opacity=".6"/>'
    o += '<path d="M-230,-120 q40,20 70,0 M-60,-60 q30,14 60,0 M190,-90 l30,20 l-10,24 M-220,-30 h60" fill="none" stroke="#5a402a" stroke-width="4"/>'
    o += f'<rect x="-180" y="-190" width="120" height="110" fill="{lit}"/><path d="M-120,-190 v110 M-180,-136 h120" fill="none"/><path d="M-196,-196 h-34 v122 h34Z M-44,-196 h34 v122 h-34Z" fill="#4a5a44"/><rect x="60" y="-200" width="104" height="200" fill="{lit}"/><path d="M60,-200 h50 v200 h-50Z" fill="#4a3220"/><path d="M76,-190 v180 M94,-190 v180" fill="none" stroke-width="3"/>'
    o += '<path d="M-340,-226 Q-180,-330 -120,-450 Q0,-470 120,-450 Q180,-330 340,-226 l-22,20 l-16,-14 l-20,18 l-22,-16 l-24,18 l-24,-16 l-26,16 l-24,-14 l-26,16 l-24,-14 l-26,14 l-24,-14 l-26,16 l-24,-16 l-26,16 l-24,-16 l-24,16 l-22,-18 l-20,16 l-18,-18Z" fill="#8a7440"/>'
    r = random.Random(5)
    for _ in range(46):
        gx, gy = r.randint(-250, 250), r.randint(-430, -250)
        if abs(gx) < 120 + (gy + 450) * .9: o += f'<path d="M{gx},{gy} l{gx * .09:.0f},44" stroke="{r.choice(("#5c4c28", "#b09a5a"))}" stroke-width="4"/>'
    o += '<path d="M-300,-214 V0 M300,-214 V0" stroke="#0d0f15" stroke-width="24"/><path d="M-300,-214 V0 M300,-214 V0" stroke="#5a4028" stroke-width="14"/>'
    if sign: o += f'<rect x="-110" y="-282" width="220" height="56" fill="#3a2416"/><text x="0" y="-240" font-size="40" font-weight="bold" fill="#f0d08a" stroke="none" text-anchor="middle">{sign}</text>'
    return o + '</g>'


def wirefence(y, col="#2a221a", seed=3):
    r = random.Random(seed); o = ''
    for yy in (-150, -105, -60): o += f'<path d="M-20,{y + yy} ' + "".join(f'q85,{r.randint(8, 22)} 170,{r.randint(-4, 4)} ' for _ in range(9)) + f'" fill="none" stroke="#0d0f15" stroke-width="5"/>'
    for x in range(40, 1400, 170):
        q = r.randint(-14, 14); o += f'<path d="M{x - 13},{y} L{x - 11 + q},{y - 180} l12,-12 l12,10 L{x + 13},{y}Z" fill="{col}" {OUT}/><path d="M{x - 4},{y - 20} L{x - 2 + q},{y - 160}" stroke="{tint(col, .25)}" stroke-width="4"/>'
    return o


MAN = dict(coat="#c9b48c", pants="#3e4660", hair="#1c1512", skin="#b9835a", cowboy="#8a6c3c", mustache="#1c1512")
BOY = dict(coat="#8a3a34", pants="#34343e", hair="#1a1210", skin="#b9835a")

# 1. hook: a lone man on the plain; the thing that whistles stands right behind him
def _hook(ts, t):
    k = ease((ts - 1.0) / 2.6)
    o = silbon2(945 - 45 * k, 2130, 1.4, t, "loom", True, (-.8, .9), whistle=True, k=k)
    return o + human(570 - ts * 9, 2440, 1.85, t, "walk" if ts < 2.6 else "stand", flip=ts < 3.2, hold="lantern", expr="calm" if ts < 2.6 else "shocked", look=(.2, 0) if ts < 2.6 else (1, -.6), **MAN)


SCENES["hook"] = dict(bg=sky("#0c1230", "#46608a") + stars(41, 90, 1200) + moon(1060, 560, 120, "#f3ead0") + gallery(1660, "#1c2c40", 3, 120),
                      mid=savanna(1690, "#33422f", 4, "#5a7898") + moriche(140, 1790, 800, "#14221e", 7, -30),
                      fg=tallgrass(2420, "#0c1512", 2, 260) + fog(1700, 320, "#9ab0d0", .22), glow=glow(330, 2010, 520, "#ffbe5c", .42),
                      actor=dict(box=(0, 900, 1350, 2400), fn=_hook))

# 2. his name: the giant under the full moon, whistling
SCENES["name"] = dict(bg=sky("#0a0d28", "#3c4a80") + stars(42, 100, 1300) + moon(700, 1180, 330, "#f4ecd2") + gallery(1960, "#18233a", 9, 110),
                      mid=savanna(2050, "#222e2c", 11, "#48608a") + moriche(1190, 2110, 1000, "#10191c", 5, 40) + moriche(90, 2090, 760, "#10191c", 6, -20),
                      fg=tallgrass(2420, "#080d10", 5, 230), glow=glow(400, 1100, 900, "#f0e6c0", .24),
                      actor=dict(box=(100, 900, 1300, 2400), fn=lambda ts, t: silbon2(690, 2280, 1.42, t, "stand", False, (sn(t * .8) * .6, .1), whistle=True)))

# 3. the crime: the spoiled son and his father, seen in the doorway light (no violence shown)
def _son(ts, t):
    k = ease(ts / 3.5)
    o = human(1010 + 20 * k, 2300, 1.5, t, "stand", True, look=(-1, 0), expr="sad", beard="#8a8478", **{**MAN, "hair": "#8a8478", "mustache": None})
    return o + human(330 + 90 * k, 2320, 1.62, t, "stand", look=(.9, 0), expr="grin", **BOY)


human_ = human
def human(x, y, s=1.0, t=0.0, mode="stand", flip=False, **kw): return human_(x, y, s, t, mode, flip=flip, **kw)


SCENES["son"] = dict(bg=sky("#2c1430", "#d0683c") + stars(43, 30, 700) + gallery(1620, "#4a2636", 13, 130),
                     mid=savanna(1650, "#5a4030", 15) + rancho(720, 1880, 1.35) + wirefence(1790, "#3a281c"),
                     fg=tallgrass(2420, "#1a0f12", 8, 200), glow=glow(860, 1720, 620, "#ff9a4a", .34),
                     actor=dict(box=(0, 1250, 1350, 2400), fn=_son))

# 4. grandfather's punishment: the whip and two starving dogs
def _whip(ts, t):
    u = (ts * .8) % 1; q = sn(u * math.pi * 2)
    px, py = 330 + 60 * q, 1580 + 40 * q
    w = f'<path d="M{px - 20:.0f},{py + 60:.0f} L{px:.0f},{py:.0f} Q{px + 180:.0f},{py - 260 + 120 * q:.0f} {px + 330:.0f},{py - 40 - 170 * q:.0f} T{px + 610:.0f},{py - 60 + 150 * q:.0f}" fill="none" '
    o = w + 'stroke="#0d0f15" stroke-width="15"/>' + w + 'stroke="#7a4a2a" stroke-width="8"/>'
    o = human(260, 2200, 1.62, t, "point", look=(1, 0), expr="sad", coat="#5a5a68", pants="#2c2a30", hair="#dcd8cc", skin="#a87650", beard="#dcd8cc", cowboy="#5a4630") + o
    o += human(900 + ts * 18, 2250, 1.45, t, "run", look=(-.6, 0), expr="shocked", **BOY)
    return o + dog(590 + ts * 34, 2330, 1.15, t, "run", fur="#6a4a30") + dog(330 + ts * 40, 2385, 1.25, t, "run", fur="#4a4a52", ph=2)


SCENES["whip"] = dict(bg=sky("#160c20", "#7a3034") + stars(44, 40, 800) + gallery(1640, "#2c1826", 17, 150),
                      mid=savanna(1680, "#3e3028", 19) + moriche(1240, 1780, 900, "#1c1418", 4, 30) + wirefence(1760, "#2e2018"),
                      fg=tallgrass(2420, "#120a0c", 12, 150), glow=glow(120, 1500, 800, "#ff6a3a", .3),
                      actor=dict(box=(0, 1150, 1350, 2400), fn=_whip))

# 5. the curse: the sack of his father's bones, by a dying fire
def _curse(ts, t):
    o = "".join(bone(bx, by, r_, 120) for bx, by, r_ in ((300, 2290, 70), (430, 2330, 100), (980, 2330, 60)))
    o += silbon2(650, 2560, 1.72, t, "stand", False, (.5, .7), tilt=sn(t * .7) * 3)
    return o + campfire(1120, 2350, 1.7, t) + skull(330, 2210, 1.5, sn(t) * 2 - 8)


SCENES["curse"] = dict(bg=sky("#08081a", "#2c2440") + stars(45, 70, 1100) + gallery(1780, "#141424", 21, 160),
                       mid=savanna(1840, "#2c2a28", 23) + moriche(180, 1960, 1050, "#0e1216", 9, 20), fg=tallgrass(2420, "#07090c", 15, 130),
                       glow=glow(1120, 2150, 900, "#ff8a34", .42), actor=dict(box=(0, 900, 1350, 2400), fn=_curse))

# 6. he wanders, tall as the palms
SCENES["wander"] = dict(bg=sky("#0a1a2a", "#4c8088") + stars(46, 70, 1000) + moon(300, 620, 130, "#eaf0dc") + gallery(1800, "#1c3a40", 25, 90),
                        mid=savanna(1830, "#28403a", 27, "#7ab0b0") + moriche(1130, 1960, 820, "#0f2024", 3, 30) + moriche(980, 1900, 620, "#143034", 8, -10) + moriche(110, 1980, 880, "#0f2024", 2, -30),
                        fg=tallgrass(2420, "#081214", 18, 230) + fog(1900, 340, "#a8d0d0", .3), glow=glow(300, 900, 900, "#d8f0d8", .2),
                        actor=dict(box=(0, 900, 1350, 2400), fn=lambda ts, t: silbon2(420 + 85 * ts, 2300, 1.36, t, "walk", look=(1, .1), whistle=True)))

# 7. the drunk outside the cantina
def _drunk(ts, t):
    k = ease((ts - .6) / 2.4)
    o = silbon2(300, 2160, 1.42, t, "loom", False, (1, .8), k=k * .8)
    wob = sn(t * 2.1) * 7
    return o + f'<g transform="rotate({wob:.1f} 840 2440)">' + human(840 + sn(t * 1.05) * 30, 2440, 1.85, t, "walk", look=(.4, 0), expr="grin", hold="bottle_", **{**MAN, "coat": "#7a94a8", "cowboy": None}) + '</g>'


SCENES["drunk"] = dict(bg=sky("#10102c", "#4a3a6a") + stars(47, 60, 900) + gallery(1640, "#221e38", 29, 130),
                       mid=savanna(1680, "#35332e", 31) + rancho(1010, 1850, 1.15, "#ffc65a", "CANTINA") + road(1850, "#5a4a3a", 760, 180, 560),
                       fg=fog(1850, 300, "#a098c8", .22) + tallgrass(2420, "#0b0a12", 22, 130), glow=glow(1080, 1700, 640, "#ffb450", .4),
                       actor=dict(box=(0, 900, 1350, 2400), fn=_drunk))

# 8. a barking dog drives him off
def _bark(ts, t):
    k = ease((ts - .5) / 2.5)
    return silbon2(880 + 60 * k, 2220, 1.36, t, "recoil", True, (-1, .8)) + dog(370 + 30 * k + max(0, sn(t * 11)) * 12, 2350, 1.75, t, "bark", fur="#b08a54")


SCENES["bark"] = dict(bg=sky("#0c1430", "#5a6a9a") + stars(48, 60, 900) + gallery(1640, "#202c48", 33, 120),
                      mid=savanna(1680, "#33402f", 35) + rancho(180, 1850, 1.1) + wirefence(1800, "#2c241c"),
                      fg=tallgrass(2420, "#0a1012", 25, 150), glow=glow(140, 1740, 700, "#ffb858", .4),
                      actor=dict(box=(0, 900, 1350, 2400), fn=_bark))

# 9. face to face
SCENES["face"] = dict(bg=sky("#05060e", "#1c2a38") + stars(49, 40, 1100) + gallery(1500, "#0c141e", 37, 240), mid=fog(1300, 700, "#5a7a8a", .3), fg=fog(1900, 500, "#8aa8b8", .25),
                      glow=glow(260, 1100, 800, "#d8e8a0", .2),
                      actor=dict(box=(0, 300, 1350, 2400), fn=lambda ts, t: silbon2(690, 3130 - 40 * ease(ts / 4), 2.6 + .16 * ease(ts / 4), t, "stand", False, (sn(t * .9) * .35, .1), whistle=True, tilt=sn(t * .6) * 4)))
SCENES["face"]["fog"] = False


# ------------------------------------------------------------------ sound: his whistle climbs do-re-mi-fa-sol-la-si
def _whistle(sr, step=.34, root=880.0):
    notes_ = [0, 2, 4, 5, 7, 9, 11]; f = []
    for i, m in enumerate(notes_):
        L = int(sr * step * (2.6 if i == 6 else 1)); hz = root * 2 ** (m / 12); f.append(np.full(L, hz))
    f = np.concatenate(f); k = int(.05 * sr); f = np.convolve(np.pad(f, k, "edge"), np.ones(k) / k, "same")[k:-k]           # slide between notes
    n = len(f); t = np.arange(n) / sr; f = f * (1 + .006 * np.sin(2 * np.pi * 5.6 * t))
    env = np.minimum(1, np.minimum(t / .06, (t[-1] - t) / .5)); gate = .72 + .28 * np.abs(np.sin(np.pi * t / step)) ** .5
    air = np.random.default_rng(3).standard_normal(n); air = (air - np.convolve(air, np.ones(5) / 5, "same")) * .035
    ph = 2 * np.pi * np.cumsum(f) / sr
    return (np.sin(ph) + .07 * np.sin(2 * ph) + air) * env * gate


def _far(w, sr):
    """Same whistle with a lot of echo and hardly any direct sound."""
    n = int(2.2 * sr); ir = np.random.default_rng(8).standard_normal(n) * np.exp(-np.arange(n) / sr / .7)
    m = len(w) + n; wet = np.fft.irfft(np.fft.rfft(w, m) * np.fft.rfft(ir, m), m)
    wet = wet / np.abs(wet).max(); wet[:len(w)] += .25 * w
    return wet


def SFX(n, sr, starts, times):
    out = np.zeros(n); w = _whistle(sr); fa = _far(w, sr)
    def put(a, at, g):
        i = int(max(0, at) * sr); q = out[i:i + len(a)]; q += a[:len(q)] * g
    put(w, 0.05, .17); put(fa, times[1][0] + .1, .13); put(fa, times[2][0] + .6, .10); put(fa, times[6][0], .09)
    put(fa, times[7][0] + .4, .07); put(w, times[-1][1] - .1, .30)
    bark = np.zeros(int(.2 * sr)); tt = np.arange(len(bark)) / sr                                                             # dog
    bark = (np.sin(2 * np.pi * np.cumsum(420 - 900 * tt) / sr) + .6 * np.sign(np.sin(2 * np.pi * np.cumsum(210 - 400 * tt) / sr)) + .5 * np.random.default_rng(4).standard_normal(len(tt))) * np.exp(-tt / .05) * np.minimum(1, tt / .008)
    for d in (0, .32, 1.0, 1.35, 2.2, 2.5): put(bark, times[8][0] + d, .12)
    return out.astype(np.float32)
