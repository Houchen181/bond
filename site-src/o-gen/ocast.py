"""Bond's cast for version O, drawn like a rough-marker gag manga.

A person is drawn in local units (face about 96 wide, head centre at 0,0) and placed with an Xf.
Line weights are absolute page units so a small figure keeps the same marker line.
"""
import math
import random
from dataclasses import dataclass, field

from olib import (INK, WHITE, MOUTH, TONGUE, BLUSH, Xf, f, tp, path, shape, ell, line, tube, catmull, marks)

SK1 = '#FBC795'   # light peach (the reference's warm skin)
SK2 = '#EDB07A'
SK3 = '#C98A58'
SK4 = '#8E5A3B'

GREY_SHEEN = '#707070'


@dataclass
class Char:
    name: str
    skin: str
    hair: str            # style key
    hair_c: str
    top: str             # clothes key
    top_c: str
    inner_c: str = '#FFFFFF'
    sleeve: str = 'long'     # long / short / none
    pants_c: str = '#3A3F5C'
    glasses: str = ''        # '' / round / rect
    beard: bool = False
    acc_c: str = ''          # beret / headband / scarf / hair tie colour
    agent_c: str = '#2F6F5E'
    sheen: str = ''          # highlight colour on hair


def _rng(seed):
    return random.Random(seed)


# ------------------------------------------------------------------ hair

def _spikes(n, cx, cy, r_in, r_out, a0, a1, rng, jag=0.0):
    pts = []
    for i in range(2 * n + 1):
        t = math.radians(a0 + (a1 - a0) * i / (2 * n))
        r = r_out if i % 2 == 1 else r_in
        r *= 1 + rng.uniform(-jag, jag)
        pts.append((cx + math.cos(t) * r, cy + math.sin(t) * r))
    return pts


def _poly(pts):
    return 'M ' + ' L '.join(f'{f(a)} {f(b)}' for a, b in pts) + ' Z'


def _scallop(pts, bulge, closed=True):
    """Quadratic bumps between consecutive points, bulging outward from the centroid."""
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    n = len(pts)
    d = [f'M {f(pts[0][0])} {f(pts[0][1])}']
    rng_ = range(n) if closed else range(n - 1)
    for i in rng_:
        a, b = pts[i], pts[(i + 1) % n]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        nx, ny = mx - cx, my - cy
        L = math.hypot(nx, ny) or 1
        k = bulge * math.hypot(b[0] - a[0], b[1] - a[1])
        d.append(f'Q {f(mx + nx / L * k)} {f(my + ny / L * k)} {f(b[0])} {f(b[1])}')
    if closed:
        d.append('Z')
    return ' '.join(d)


def _local_path_from_pts(xf, pts):
    return ' '.join([])


def hair_parts(c, xf, lw, seed=1):
    """Returns (back, front) svg lists for the character's hair, drawn in page units."""
    rng = _rng(seed)
    H = c.hair_c
    back, front = [], []
    sh = c.sheen or ('#6E6E6E' if H in ('#1E1D22', '#222024', '#1F1C1C') else '')
    k = c.hair

    def S(d, fill=H, w=lw):
        return shape(xf, d, fill, w)

    if k == 'bob':  # Rin: short black bob, straight bangs
        back.append(S('M -60 -14 C -64 -54 -34 -74 0 -74 C 34 -74 64 -54 60 -14 L 64 34 L 57 27 L 53 39 L 46 30 '
                      'L 40 35 L -40 35 L -46 30 L -53 39 L -57 27 L -64 34 Z'))
        front.append(S('M -58 -18 C -60 -55 -32 -72 0 -72 C 32 -72 60 -55 58 -18 L 59 35 L 53 27 L 49 38 L 43 29 '
                       'L 42 -6 L 31 -10 L 22 -5 L 13 -11 L 3 -5 L -7 -11 L -17 -5 L -27 -11 L -36 -5 L -42 -6 '
                       'L -43 29 L -49 38 L -53 27 L -59 35 Z'))
        front.append(path(tp('M -22 -66 Q -27 -40 -25 -10', xf), 'none', INK, lw * 0.5))
        front.append(path(tp('M 16 -67 Q 21 -42 19 -9', xf), 'none', INK, lw * 0.5))
    elif k == 'curly':  # Theo
        pts = _spikes(7, 0, -16, 56, 64, 165, 375, rng, 0.03)
        pts = [(x, y) for x, y in pts]
        back.append(shape(xf, _scallop(pts[::2] + [(52, 20), (-52, 20)], 0.42), H, lw))
        fr = [(-54, -6), (-50, -36), (-34, -56), (-10, -64), (14, -62), (36, -54), (52, -36), (54, -6)]
        d = _scallop(fr, 0.38, closed=False)
        d += ' L 44 -10 Q 36 -24 26 -16 Q 18 -28 8 -18 Q -2 -30 -12 -18 Q -22 -28 -30 -16 Q -40 -24 -46 -8 Z'
        front.append(S(d))
        for (x, y) in [(-30, -44), (4, -50), (32, -40)]:
            front.append(path(tp(f'M {x - 5} {y} Q {x} {y - 7} {x + 5} {y} Q {x} {y + 4} {x - 2} {y + 1}', xf),
                              'none', INK, lw * 0.6))
    elif k == 'ponytail':  # Ana
        back.append(S('M 28 -58 C 72 -70 98 -26 90 22 C 86 50 78 74 66 100 L 64 86 L 56 102 C 60 66 64 28 52 -4 Z'))
        back.append(path(tp('M 60 -50 Q 84 -10 70 64', xf), 'none', INK, lw * 0.5))
        back.append(S('M -58 -14 C -62 -54 -32 -74 0 -74 C 32 -74 62 -54 58 -14 L 56 12 L -56 12 Z'))
        front.append(S('M -58 -12 C -61 -54 -32 -73 2 -73 C 34 -73 60 -54 57 -14 C 52 -30 40 -40 26 -42 '
                       'C 10 -30 -14 -20 -40 -12 L -44 16 C -49 19 -54 18 -57 12 Z'))
        front.append(ell(xf, 50, -52, 8, 8, c.acc_c or '#FF6A45', lw * 0.8))
    elif k == 'crop':  # Kofi
        front.append(S('M -51 -18 C -53 -58 -28 -72 0 -72 C 28 -72 53 -58 51 -18 C 46 -32 30 -42 0 -42 '
                       'C -30 -42 -46 -32 -51 -18 Z'))
    elif k == 'buns':  # Mei
        back.append(ell(xf, -44, -64, 21, 20, H, lw))
        back.append(ell(xf, 44, -64, 21, 20, H, lw))
        back.append(S('M -58 -14 C -62 -54 -32 -72 0 -72 C 32 -72 62 -54 58 -14 L 58 22 C 52 28 46 28 40 24 '
                      'L -40 24 C -46 28 -52 28 -58 22 Z'))
        front.append(S('M -57 -16 C -59 -54 -30 -70 0 -70 C 30 -70 59 -54 57 -16 L 54 20 C 50 24 45 23 42 18 '
                       'L 41 -8 C 32 -14 22 -10 13 -15 C 4 -9 -6 -11 -13 -15 C -22 -9 -33 -13 -41 -8 '
                       'L -42 18 C -45 23 -50 24 -54 20 Z'))
        for sx in (-1, 1):
            back.append(path(tp(f'M {sx * 32} -70 Q {sx * 44} -78 {sx * 56} -66', xf), 'none', INK, lw * 0.55))
    elif k in ('spiky', 'spiky2'):  # Jo (big orange spikes) / Ken (black)
        big = k == 'spiky'
        n = 7 if big else 8
        pts = _spikes(n, 0, -12, 52 if big else 54, 84 if big else 72, 168, 372, rng, 0.06)
        back.append(shape(xf, _poly(pts + [(50, 18), (-50, 18)]), H, lw))
        fr = [(-56, -12)]
        xs = [-46, -36, -26, -16, -6, 4, 14, 24, 34, 44]
        for i, x in enumerate(xs):
            fr.append((x, -4 if i % 2 == 0 else -24) if big else (x, -8 if i % 2 == 0 else -22))
        fr += [(56, -12), (56, -40), (30, -62), (0, -66), (-30, -62), (-56, -40)]
        front.append(shape(xf, _poly(fr), H, lw))
    elif k == 'beret':  # Kim: bob + beret
        back.append(S('M -60 -14 C -64 -54 -34 -74 0 -74 C 34 -74 64 -54 60 -14 L 63 30 L 56 24 L 51 34 L 45 26 '
                      'L 40 30 L -40 30 L -45 26 L -51 34 L -56 24 L -63 30 Z'))
        front.append(S('M -58 -16 C -60 -55 -32 -72 0 -72 C 32 -72 60 -55 58 -16 L 56 26 C 52 30 47 30 43 26 '
                       'L 42 -4 C 30 -14 14 -22 -4 -24 C -16 -18 -30 -10 -42 -4 L -43 26 C -47 30 -53 30 -56 26 Z'))
        front.append(shape(xf, 'M -64 -58 C -64 -84 36 -96 62 -70 C 58 -58 -54 -50 -64 -58 Z', c.acc_c or '#D93A3A', lw))
        front.append(shape(xf, 'M -4 -86 L -2 -96 L 6 -95 L 6 -86 Z', c.acc_c or '#D93A3A', lw * 0.8))
    elif k == 'wavy':  # Lucas: medium wavy, side part
        pts = [(-58, 18), (-62, -10), (-58, -42), (-40, -66), (-12, -76), (18, -74), (44, -62), (60, -38),
               (62, -8), (58, 18)]
        back.append(shape(xf, _scallop(pts, 0.32, closed=False) + ' L 40 20 L -40 20 Z', H, lw))
        fr = [(-58, 4), (-60, -28), (-46, -56), (-20, -72), (12, -72), (40, -60), (58, -36), (58, -6)]
        d = _scallop(fr, 0.3, closed=False)
        d += ' L 48 -16 Q 40 -34 22 -40 Q 6 -26 -12 -20 Q -30 -16 -40 -4 Q -48 6 -46 16 Z'
        front.append(S(d))
        front.append(path(tp('M -20 -62 Q -8 -48 -12 -24', xf), 'none', INK, lw * 0.55))
    elif k == 'wavyshort':  # Noa: short wavy hair
        pts = [(-56, 24), (-62, -4), (-58, -40), (-36, -66), (-4, -76), (28, -70), (52, -52), (62, -22), (58, 24)]
        back.append(shape(xf, _scallop(pts, 0.34, closed=False) + ' L 40 26 L -40 26 Z', H, lw))
        fr = [(-56, 10), (-58, -24), (-44, -54), (-14, -70), (20, -68), (46, -54), (58, -26), (56, 10)]
        d = _scallop(fr, 0.3, closed=False)
        d += ' L 44 -4 Q 38 -18 26 -14 Q 18 -26 6 -18 Q -6 -28 -16 -16 Q -28 -24 -36 -10 Q -44 -6 -44 8 Z'
        front.append(S(d))
    elif k == 'headband':  # Kai: short messy dark hair + headband
        pts = _spikes(6, 0, -16, 52, 64, 175, 365, rng, 0.05)
        back.append(shape(xf, _poly(pts + [(50, 8), (-50, 8)]), H, lw))
        front.append(S('M -54 -18 C -56 -54 -28 -70 0 -70 C 28 -70 56 -54 54 -18 L 46 -18 L 40 -10 L 30 -20 '
                       'L 18 -10 L 8 -20 L -4 -10 L -14 -20 L -26 -10 L -36 -20 L -46 -12 Z'))
        front.append(shape(xf, 'M -56 -38 C -24 -52 24 -52 56 -38 L 56 -24 C 24 -38 -24 -38 -56 -24 Z',
                           c.acc_c or '#E23B3B', lw))
    elif k == 'braids':  # Maya: box braids
        cap = ('M -56 -12 C -60 -54 -32 -74 0 -74 C 32 -74 60 -54 56 -12 C 50 -30 36 -42 14 -46 '
               'C -6 -42 -30 -36 -50 -16 Z')
        for sx in (-1, 1):
            for j, (x0, x1, y1) in enumerate([(50, 60, 118), (42, 50, 128), (56, 70, 104)]):
                back.append(tube(xf, [(sx * x0, -20), (sx * (x0 + 6), 40), (sx * x1, y1)], 12, H, lw * 0.75, True))
        back.append(S('M -60 -10 C -64 -56 -32 -76 0 -76 C 32 -76 64 -56 60 -10 L 56 30 L -56 30 Z'))
        front.append(S(cap))
        for sx in (-1, 1):
            front.append(tube(xf, [(sx * 46, -12), (sx * 52, 40), (sx * 48, 96)], 12, H, lw * 0.75, True))
            for yy in (6, 26, 46, 66, 84):
                X = sx * (47 + (yy + 12) / 108 * 5)
                front.append(line(xf, [(X - 5, yy), (X + 5, yy + 3)], lw * 0.45, '#6B4C3F'))
    elif k == 'neat':  # Omar: short neat side-part
        front.append(S('M -53 -14 C -56 -58 -26 -74 6 -72 C 36 -70 56 -52 53 -14 L 47 -18 C 44 -34 32 -44 14 -48 '
                       'C -4 -38 -26 -30 -48 -22 Z'))
        back.append(S('M -56 -8 C -58 -50 -30 -72 0 -72 C 30 -72 58 -50 56 -8 L 52 8 L -52 8 Z'))
    elif k == 'topbun':  # Lee
        back.append(ell(xf, 4, -80, 22, 17, H, lw))
        back.append(S('M -58 -10 C -62 -54 -32 -74 0 -74 C 32 -74 62 -54 58 -10 L 54 14 L -54 14 Z'))
        front.append(S('M -56 -12 C -58 -54 -30 -72 2 -72 C 34 -72 58 -54 56 -12 C 46 -30 30 -40 10 -42 '
                       'C -12 -38 -34 -28 -50 -10 Z'))
    elif k == 'messy':  # Sam: messy short ginger
        pts = _spikes(6, 0, -18, 52, 68, 180, 360, rng, 0.06)
        back.append(shape(xf, _poly(pts + [(52, 6), (-52, 6)]), H, lw))
        front.append(S('M -54 -16 C -56 -56 -28 -72 0 -72 C 28 -72 56 -56 54 -16 L 44 -14 L 36 -26 L 26 -12 '
                       'L 14 -24 L 4 -10 L -8 -24 L -20 -12 L -32 -24 L -44 -12 Z'))
    elif k == 'long':  # Priya: long straight, centre part
        back.append(S('M -62 -14 C -66 -56 -34 -76 0 -76 C 34 -76 66 -56 62 -14 L 72 140 L 62 132 L 56 146 L 48 134 '
                      'L 40 140 L -40 140 L -48 134 L -56 146 L -62 132 L -72 140 Z'))
        front.append(S('M -59 -16 C -61 -54 -34 -74 0 -74 C 34 -74 61 -54 59 -16 L 63 90 L 57 82 L 52 94 L 47 83 L 43 88 '
                       'L 41 -2 C 34 -30 18 -48 2 -58 C -14 -48 -32 -30 -41 -2 L -43 88 L -47 83 L -52 94 L -57 82 '
                       'L -63 90 Z'))
        front.append(path(tp('M -30 -50 Q -50 -10 -52 60', xf), 'none', INK, lw * 0.5))
        front.append(path(tp('M 30 -50 Q 50 -10 52 60', xf), 'none', INK, lw * 0.5))
    elif k == 'afro':
        pts = _spikes(9, 0, -22, 70, 78, 150, 390, rng, 0.04)
        back.append(shape(xf, _scallop(pts[::2], 0.42), H, lw))
        fr = [(-52, -10), (-48, -40), (-26, -60), (0, -66), (26, -60), (48, -40), (52, -10)]
        front.append(shape(xf, _scallop(fr, 0.4, closed=False) + ' Q 30 -40 0 -38 Q -30 -40 -52 -10 Z', H, lw))
    elif k == 'buzz':
        front.append(S('M -50 -16 C -52 -56 -28 -70 0 -70 C 28 -70 52 -56 50 -16 C 44 -36 26 -46 0 -46 '
                       'C -26 -46 -44 -36 -50 -16 Z'))
    if sh and k not in ('crop', 'buzz'):
        front.append(path(tp('M -36 -52 C -24 -62 6 -66 26 -60', xf), 'none', sh, lw * 1.5))
    elif sh:
        front.append(path(tp('M -30 -58 C -16 -66 10 -66 24 -60', xf), 'none', sh, lw * 1.2))
    return back, front


# ------------------------------------------------------------------ face

FACE = ('M -47 -16 C -49 -48 -26 -58 0 -58 C 26 -58 49 -48 47 -16 C 46 14 37 34 19 45 '
        'C 10 50 4 52 0 52 C -4 52 -10 50 -19 45 C -37 34 -46 14 -47 -16 Z')


def face(c, xf, lw, expr='happy', look=0.0, blush=True):
    """Face, ears and features. expr: happy, big, smile, talk, o, wobble, flat, gloom, cry, sleep, grin, cat, wow"""
    out = []
    out.append(shape(xf, 'M -42 -6 C -58 -12 -62 20 -42 22 Z', c.skin, lw))
    out.append(shape(xf, 'M 42 -6 C 58 -12 62 20 42 22 Z', c.skin, lw))
    out.append(shape(xf, FACE, c.skin, lw))
    L = look
    ey = 2
    if expr == 'gloom':
        out.append(shape(xf, 'M -46 -20 C -44 -46 44 -46 46 -20 L 45 12 C 20 18 -20 18 -45 12 Z', '#8D7FB8', 0,
                         extra=' opacity="0.55"'))
        for sx in (-1, 1):
            out.append(shape(xf, f'M {sx * 19 + L - 8} -4 L {sx * 19 + L + 8} -4 L {sx * 19 + L + 7} 9 L {sx * 19 + L - 7} 9 Z',
                             WHITE, lw * 0.8))
        for i, x in enumerate((-34, -24, -14, 14, 24, 34)):
            out.append(line(xf, [(x + L, -40 + (i % 2) * 6), (x + L, -14 + (i % 3) * 4)], lw * 0.7, '#3B4FB5'))
        out.append(line(xf, [(-7 + L, 30), (7 + L, 30)], lw * 0.9))
        return out
    # eyes
    if expr in ('sleep', 'content'):
        for sx in (-1, 1):
            out.append(path(tp(f'M {sx * 19 + L - 7} {ey + 1} Q {sx * 19 + L} {ey + 6} {sx * 19 + L + 7} {ey + 1}', xf),
                            'none', INK, lw))
    elif expr == 'grin':
        for sx in (-1, 1):
            out.append(path(tp(f'M {sx * 19 + L - 7} {ey + 3} Q {sx * 19 + L} {ey - 7} {sx * 19 + L + 7} {ey + 3}', xf),
                            'none', INK, lw))
    else:
        big = 1.25 if expr in ('wow', 'o') else 1.0
        for sx in (-1, 1):
            out.append(ell(xf, sx * 19 + L, ey, 4.3 * big, 7.0 * big, INK))
    if expr == 'cry':
        for sx in (-1, 1):
            out.append(shape(xf, f'M {sx * 19 + L - 4} {ey + 6} L {sx * 19 + L + 4} {ey + 6} L {sx * 19 + L + 5} 44 '
                                 f'L {sx * 19 + L - 5} 44 Z', '#3FB2F5', lw * 0.7))
    if blush and expr not in ('gloom',):
        for sx in (-1, 1):
            out.append(ell(xf, sx * 31 + L * 0.6, 17, 7.5, 3.6, BLUSH, extra=' opacity="0.75"'))
    # mouth
    my = 18
    m = L
    if expr in ('happy', 'wow', 'grin'):
        out.append(shape(xf, f'M {m - 12} {my} L {m + 12} {my} C {m + 12} {my + 12} {m + 7} {my + 20} {m} {my + 20} '
                             f'C {m - 7} {my + 20} {m - 12} {my + 12} {m - 12} {my} Z', MOUTH, lw * 0.85))
        out.append(ell(xf, m, my + 14.5, 6.2, 3.6, TONGUE))
    elif expr == 'big':
        out.append(shape(xf, f'M {m - 16} {my - 2} L {m + 16} {my - 2} C {m + 16} {my + 16} {m + 9} {my + 25} {m} {my + 25} '
                             f'C {m - 9} {my + 25} {m - 16} {my + 16} {m - 16} {my - 2} Z', MOUTH, lw * 0.85))
        out.append(ell(xf, m, my + 18, 8, 4.4, TONGUE))
    elif expr == 'talk':
        out.append(shape(xf, f'M {m - 8} {my + 2} L {m + 8} {my + 2} C {m + 8} {my + 10} {m + 4} {my + 13} {m} {my + 13} '
                             f'C {m - 4} {my + 13} {m - 8} {my + 10} {m - 8} {my + 2} Z', MOUTH, lw * 0.8))
    elif expr in ('smile', 'sleep', 'content'):
        out.append(path(tp(f'M {m - 8} {my + 4} Q {m} {my + 11} {m + 8} {my + 4}', xf), 'none', INK, lw * 0.9))
    elif expr == 'cat':
        out.append(path(tp(f'M {m - 10} {my + 3} Q {m - 5} {my + 10} {m} {my + 4} Q {m + 5} {my + 10} {m + 10} {my + 3}', xf),
                        'none', INK, lw * 0.9))
    elif expr == 'o':
        out.append(ell(xf, m, my + 8, 4.6, 5.6, MOUTH, lw * 0.8))
    elif expr == 'wobble':
        out.append(path(tp(f'M {m - 10} {my + 8} Q {m - 5} {my + 3} {m} {my + 8} Q {m + 5} {my + 13} {m + 10} {my + 8}', xf),
                        'none', INK, lw * 0.9))
    elif expr in ('flat', 'cry'):
        out.append(path(tp(f'M {m - 7} {my + 9} Q {m} {my + 5} {m + 7} {my + 9}', xf), 'none', INK, lw * 0.9))
    return out


def brows(xf, lw, kind='up', look=0.0):
    out = []
    for sx in (-1, 1):
        x = sx * 19 + look
        if kind == 'up':
            d = f'M {x - 7} -15 Q {x} -20 {x + 7} -15'
        elif kind == 'worried':
            d = f'M {x - 7 * sx} -20 L {x + 7 * sx} -14'
        elif kind == 'angry':
            d = f'M {x - 7 * sx} -14 L {x + 7 * sx} -20'
        else:
            d = f'M {x - 6} -16 L {x + 6} -16'
        out.append(path(tp(d, xf), 'none', INK, lw * 0.85))
    return out


def glasses(c, xf, lw, look=0.0):
    out = []
    if c.glasses == 'round':
        for sx in (-1, 1):
            out.append(ell(xf, sx * 19 + look, 3, 13, 12, 'none', lw * 0.85))
        out.append(line(xf, [(-6 + look, 1), (6 + look, 1)], lw * 0.8))
    elif c.glasses == 'rect':
        for sx in (-1, 1):
            x = sx * 19 + look
            out.append(shape(xf, f'M {x - 13} -6 L {x + 13} -6 L {x + 12} 11 L {x - 12} 11 Z', 'none', lw * 0.85))
        out.append(line(xf, [(-6 + look, -1), (6 + look, -1)], lw * 0.8))
    return out


def beard(c, xf, lw):
    return [shape(xf, 'M -46 -2 C -47 28 -30 52 0 54 C 30 52 47 28 46 -2 L 40 2 C 40 24 26 36 0 36 '
                      'C -26 36 -40 24 -40 2 Z', c.hair_c, lw),
            shape(xf, 'M -15 15 C -9 10 -3 12 0 14 C 3 12 9 10 15 15 C 9 19 -9 19 -15 15 Z', c.hair_c, lw * 0.7)]


def head(c, xf, lw, expr='happy', look=0.0, brow=None, seed=1, blush=True):
    back, front = hair_parts(c, xf, lw, seed)
    out_f = face(c, xf, lw, expr, look, blush)
    if c.beard:
        out_f = out_f[:3] + beard(c, xf, lw) + out_f[3:]
    out_f += glasses(c, xf, lw, look)
    out_f += front
    if brow:
        out_f += brows(xf, lw, brow, look)
    return back, out_f


# ------------------------------------------------------------------ body

TORSO = 'M -47 80 C -48 64 -34 57 -16 56 L 16 56 C 34 57 48 64 47 80 L 44 176 L -44 176 Z'
TORSO_FULL = 'M -45 80 C -46 64 -33 57 -16 56 L 16 56 C 33 57 46 64 45 80 L 42 160 C 20 166 -20 166 -42 160 Z'

POSES = {
    #        screen-left arm                      screen-right arm                    hands (L, R)
    'down': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 76), (57, 132), (60, 184)], ('fist', 'fist')),
    'up': ([(-42, 74), (-80, 28), (-88, -30)], [(42, 74), (80, 28), (88, -30)], ('fist', 'fist')),
    'wave': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 74), (86, 44), (96, -10)], ('fist', 'open')),
    'cheer_r': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 74), (80, 28), (88, -30)], ('fist', 'fist')),
    'cheer_l': ([(-42, 74), (-80, 28), (-88, -30)], [(42, 76), (57, 132), (60, 184)], ('fist', 'fist')),
    'point': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 76), (94, 100), (146, 84)], ('fist', 'point')),
    'point_up': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 74), (86, 50), (116, 4)], ('fist', 'point')),
    'phone': ([(-42, 76), (-60, 132), (-19, 124)], [(42, 76), (60, 132), (19, 124)], ('fist', 'fist')),
    'phone_r': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 76), (68, 130), (36, 98)], ('fist', 'fist')),
    'table': ([(-42, 76), (-66, 134), (-30, 150)], [(42, 76), (66, 134), (30, 150)], ('fist', 'fist')),
    'hold': ([(-42, 76), (-60, 132), (-23, 128)], [(42, 76), (60, 132), (23, 128)], ('fist', 'fist')),
    'hold_up': ([(-42, 76), (-78, 56), (-46, 10)], [(42, 76), (78, 56), (46, 10)], ('fist', 'fist')),
    'think': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 76), (66, 132), (24, 56)], ('fist', 'fist')),
    'shrug': ([(-42, 76), (-86, 108), (-98, 66)], [(42, 76), (86, 108), (98, 66)], ('open', 'open')),
    'thumb': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 76), (74, 126), (76, 84)], ('fist', 'thumb')),
    'pump': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 74), (82, 66), (74, 16)], ('fist', 'fist')),
    'climb': ([(-42, 74), (-62, 16), (-70, -44)], [(42, 76), (84, 110), (106, 142)], ('fist', 'fist')),
    'climb2': ([(-42, 76), (-84, 110), (-106, 142)], [(42, 74), (62, 16), (70, -44)], ('fist', 'fist')),
    'reach_r': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 74), (92, 70), (144, 56)], ('fist', 'open')),
    'hips': ([(-42, 76), (-80, 114), (-48, 150)], [(42, 76), (80, 114), (48, 150)], ('fist', 'fist')),
    'wave_l': ([(-42, 74), (-86, 44), (-96, -10)], [(42, 76), (57, 132), (60, 184)], ('open', 'fist')),
    'cards': ([(-42, 76), (-64, 134), (-30, 124)], [(42, 76), (64, 134), (30, 124)], ('fist', 'fist')),
    'box': ([(-42, 76), (-70, 120), (-52, 150)], [(42, 76), (70, 120), (52, 150)], ('fist', 'fist')),
    'press_r': ([(-42, 76), (-57, 132), (-60, 184)], [(42, 76), (94, 84), (140, 66)], ('fist', 'point')),
    'overhead': ([(-42, 74), (-78, 14), (-52, -84)], [(42, 74), (78, 14), (52, -84)], ('fist', 'fist')),
    'bike': ([(-42, 76), (-70, 116), (-96, 132)], [(42, 74), (82, 46), (92, -6)], ('fist', 'open')),
}


def hand(xf, X, Y, kind, skin, lw, ang=0.0, s=1.0):
    """Hand at local point (X, Y); ang = direction (deg, local) the hand points."""
    out = []
    hx = xf.sub(X, Y, s, False, ang)
    if kind == 'point':
        out.append(tube(hx, [(4, -2), (24, -2)], 8, skin, lw * 0.8))
    if kind == 'thumb':
        out.append(tube(hx, [(-2, -4), (-4, -22)], 9, skin, lw * 0.8))
    if kind == 'open':
        for a in (-50, -20, 10, 40):
            r = math.radians(a)
            out.append(tube(hx, [(2, 0), (2 + math.cos(r) * 16, math.sin(r) * 16)], 8, skin, lw * 0.75))
    out.append(ell(hx, 0, 0, 12.5, 12, skin, lw))
    if kind in ('fist', 'thumb', 'point'):
        out.append(path(tp('M -3 -5 Q 4 -7 7 0', hx), 'none', INK, lw * 0.55))
    return out


def legs(c, xf, lw, kind='stand'):
    out = []
    P = {
        'stand': ([(-18, 156), (-20, 208), (-22, 256)], [(18, 156), (20, 208), (22, 256)]),
        'walk': ([(-18, 156), (-30, 206), (-40, 252)], [(18, 156), (24, 206), (34, 254)]),
        'climb': ([(-18, 156), (-50, 176), (-52, 226)], [(18, 156), (34, 206), (28, 254)]),
        'climb2': ([(-18, 156), (-34, 206), (-28, 254)], [(18, 156), (50, 176), (52, 226)]),
        'jump': ([(-18, 156), (-40, 190), (-24, 222)], [(18, 156), (40, 190), (24, 222)]),
    }[kind]
    for leg in P:
        out.append(tube(xf, leg, 26, c.pants_c, lw))
        fx, fy = leg[-1]
        out.append(ell(xf, fx + (6 if fx > 0 else -6), fy + 6, 16, 9, '#2B2B33', lw))
    return out


def torso(c, xf, lw, full=False):
    out = []
    T = TORSO_FULL if full else TORSO
    top = c.top
    if top == 'tank':
        out.append(shape(xf, T, c.skin, lw))
        out.append(shape(xf, 'M -30 58 L -20 58 C -16 74 16 74 20 58 L 30 58 C 34 72 44 80 44 92 L 44 176 L -44 176 '
                             'L -44 92 C -44 80 -34 72 -30 58 Z' if not full else
                             'M -30 58 L -20 58 C -16 74 16 74 20 58 L 30 58 C 34 72 43 80 43 92 L 42 160 '
                             'C 20 166 -20 166 -42 160 L -43 92 C -43 80 -34 72 -30 58 Z', c.top_c, lw))
        return out
    out.append(shape(xf, T, c.top_c, lw))
    if top == 'hoodie':
        out.append(shape(xf, 'M -30 62 C -36 44 -20 38 0 40 C 20 38 36 44 30 62 C 20 54 -20 54 -30 62 Z', c.top_c, lw))
        out.append(line(xf, [(-9, 62), (-10, 96)], lw * 0.7))
        out.append(line(xf, [(9, 62), (10, 96)], lw * 0.7))
        out.append(shape(xf, 'M -26 124 L 26 124 L 32 156 L -32 156 Z', c.top_c, lw * 0.8))
    elif top in ('cardigan', 'jacket'):
        out.append(shape(xf, 'M -16 56 L 16 56 C 14 92 12 130 12 176 L -12 176 C -12 130 -14 92 -16 56 Z', c.inner_c, lw * 0.8))
        out.append(path(tp('M -14 58 Q 0 68 14 58', xf), 'none', INK, lw * 0.7))
        if top == 'jacket':
            out.append(shape(xf, 'M -18 54 L -6 74 L -26 72 Z', c.top_c, lw * 0.8))
            out.append(shape(xf, 'M 18 54 L 6 74 L 26 72 Z', c.top_c, lw * 0.8))
        else:
            for y in (92, 118, 144):
                out.append(ell(xf, -15, y, 2.6, 2.6, INK))
    elif top == 'tee':
        out.append(path(tp('M -15 57 Q 0 70 15 57', xf), 'none', INK, lw * 0.8))
    elif top == 'stripes':
        for y in range(82, 176, 13):
            w = 46 - (y - 80) * 0.03 - 2
            out.append(line(xf, [(-w, y), (w, y)], lw * 1.1, c.inner_c))
        out.append(path(tp('M -15 57 Q 0 70 15 57', xf), 'none', INK, lw * 0.8))
    elif top == 'shirt':
        out.append(shape(xf, 'M -18 54 L -2 72 L -24 74 Z', c.top_c, lw * 0.8))
        out.append(shape(xf, 'M 18 54 L 2 72 L 24 74 Z', c.top_c, lw * 0.8))
        out.append(line(xf, [(0, 72), (0, 176)], lw * 0.6))
        for y in (94, 120, 146):
            out.append(ell(xf, 5, y, 2.4, 2.4, WHITE, lw * 0.4))
    elif top == 'sweater':
        out.append(shape(xf, 'M -20 52 C -10 48 10 48 20 52 L 20 64 C 10 60 -10 60 -20 64 Z', c.top_c, lw * 0.8))
        out.append(line(xf, [(-34, 100), (-30, 120)], lw * 0.5))
        out.append(line(xf, [(32, 112), (28, 132)], lw * 0.5))
    if c.acc_c and c.hair == 'wavyshort':  # Noa's scarf
        out.append(shape(xf, 'M -30 50 C -12 62 12 62 30 50 L 32 68 C 12 80 -12 80 -32 68 Z', c.acc_c, lw))
        out.append(shape(xf, 'M 8 68 L 2 118 L 20 116 L 24 66 Z', c.acc_c, lw))
        out.append(line(xf, [(6, 110), (18, 108)], lw * 0.5))
    return out


def arms(c, xf, lw, pose, which='both'):
    La, Ra, (hl, hr) = POSES[pose]
    out_t, out_h = [], []
    sleeve_c = c.top_c if c.sleeve != 'none' else c.skin
    for side, pts, hk in (('L', La, hl), ('R', Ra, hr)):
        if which not in ('both', side):
            continue
        if c.sleeve == 'short':
            out_t.append(tube(xf, pts, 20, c.skin, lw))
            (x0, y0), (x1, y1) = pts[0], pts[1]
            mid = (x0 + (x1 - x0) * 0.62, y0 + (y1 - y0) * 0.62)
            out_t.append(tube(xf, [pts[0], mid], 26, c.top_c, lw))
        else:
            out_t.append(tube(xf, pts, 22, sleeve_c, lw))
        (ex, ey), (hx, hy) = pts[1], pts[2]
        ang = math.degrees(math.atan2(hy - ey, hx - ex))
        out_h += hand(xf, hx, hy, hk, c.skin, lw, ang)
    return out_t, out_h


def neck(c, xf, lw):
    return [shape(xf, 'M -12 34 L -12 62 L 12 62 L 12 34 Z', c.skin, lw)]


def person(c, xf, pose='down', expr='happy', look=0.0, lw=3.4, brow=None, full=False, legs_kind='stand',
           prop=None, prop_over=None, seed=1, blush=True, head_rot=0.0, arms_front=True):
    """Draw a whole character. prop(xf) is drawn between arm tubes and hands (things held);
    prop_over(xf) after everything."""
    out = []
    hx = xf.sub(0, 0, 1, False, head_rot) if head_rot else xf
    hb, hf = head(c, hx, lw, expr, look, brow, seed, blush)
    out += hb
    if full:
        out += legs(c, xf, lw, legs_kind)
    at, ah = arms(c, xf, lw, pose)
    if not arms_front:
        out += at + ah
    out += neck(c, xf, lw)
    out += torso(c, xf, lw, full)
    if c.top == 'hoodie' or (c.acc_c and c.hair == 'wavyshort'):
        pass
    if arms_front:
        out += at
        if prop:
            out.append(prop(xf))
        out += ah
    out += hf
    if prop_over:
        out.append(prop_over(xf))
    return ''.join(out)


# ------------------------------------------------------------------ agent companions

AGENT_ARMS = {
    'side': ((-44, 20), (-64, 40), (44, 20), (64, 40)),
    'up': ((-42, 6), (-62, -30), (42, 6), (62, -30)),
    'wave': ((-44, 20), (-64, 40), (42, 6), (62, -30)),
    'hold': ((-40, 22), (-20, 40), (40, 22), (20, 40)),
    'point': ((-44, 20), (-64, 40), (44, 14), (76, 4)),
    'cover': ((-40, 14), (-14, 12), (40, 14), (14, 12)),
    'none': None,
}


def tint(color, k):
    c = color.lstrip('#')
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return '#%02X%02X%02X' % (round(r + (255 - r) * k), round(g + (255 - g) * k), round(b + (255 - b) * k))


FACE_PATCH = {'#2F6F5E': '#D3F1E4'}


def agent(xf, color, expr='happy', arms_kind='side', lw=3.2, antenna=True, feet=True, shine=True, blush=True,
          look=0.0, sweat=False, light=None, patch=True):
    """A Bond agent companion: a round atom-creature with dot eyes and an open pink mouth.
    Local radius 50; scale with xf.s."""
    out = []
    light = light or '#FFFFFF'
    if antenna:
        out.append(path(tp('M 4 -46 Q 10 -64 2 -76', xf), 'none', INK, lw * 0.9))
        out.append(ell(xf, 2, -80, 8, 8, light if color in ('#2F6F5E',) else color, lw * 0.85))
    if feet:
        for sx in (-1, 1):
            out.append(ell(xf, sx * 20, 48, 13, 8, color, lw * 0.9))
    arms = AGENT_ARMS.get(arms_kind)
    if arms and arms_kind not in ('hold', 'cover'):
        (a0, a1, b0, b1) = arms
        out.append(tube(xf, [a0, a1], 13, color, lw * 0.85))
        out.append(tube(xf, [b0, b1], 13, color, lw * 0.85))
    out.append(ell(xf, 0, 0, 50, 48, color, lw))
    if shine:
        out.append(path(tp('M -32 -22 Q -28 -34 -16 -38', xf), 'none', '#FFFFFF', lw * 1.1, extra=' opacity="0.85"'))
    L = look
    if patch and expr != 'gloom':
        out.append(ell(xf, L * 0.7, 9, 33, 25, FACE_PATCH.get(color, tint(color, 0.72))))
    if expr == 'gloom':
        out.append(shape(xf, 'M -44 -24 C -30 -44 30 -44 44 -24 L 46 4 C 20 10 -20 10 -46 4 Z', '#3A3F7A', 0,
                         extra=' opacity="0.45"'))
        for x in (-26, -14, 14, 26):
            out.append(line(xf, [(x + L, -34), (x + L, -8)], lw * 0.6, '#3B4FB5'))
        for sx in (-1, 1):
            out.append(line(xf, [(sx * 16 + L - 6, 2), (sx * 16 + L + 6, 2)], lw * 0.9))
        out.append(line(xf, [(L - 6, 20), (L + 6, 20)], lw * 0.8))
    else:
        if expr in ('sleep', 'grin', 'content'):
            for sx in (-1, 1):
                if expr == 'grin':
                    d = f'M {sx * 16 + L - 7} 2 Q {sx * 16 + L} -8 {sx * 16 + L + 7} 2'
                else:
                    d = f'M {sx * 16 + L - 7} -1 Q {sx * 16 + L} 6 {sx * 16 + L + 7} -1'
                out.append(path(tp(d, xf), 'none', INK, lw * 0.85))
        elif expr == 'x':
            for sx in (-1, 1):
                x = sx * 16 + L
                out.append(line(xf, [(x - 6, -6), (x + 6, 6)], lw * 0.8))
                out.append(line(xf, [(x - 6, 6), (x + 6, -6)], lw * 0.8))
        else:
            for sx in (-1, 1):
                out.append(ell(xf, sx * 16 + L, -2, 4.6, 7.4, INK))
        if blush:
            for sx in (-1, 1):
                out.append(ell(xf, sx * 30 + L * 0.6, 12, 7, 3.4, BLUSH, extra=' opacity="0.8"'))
        m = L
        if expr in ('happy', 'grin', 'wow'):
            out.append(shape(xf, f'M {m - 11} 10 L {m + 11} 10 C {m + 11} 21 {m + 6} 28 {m} 28 C {m - 6} 28 {m - 11} 21 {m - 11} 10 Z',
                             MOUTH, lw * 0.8))
            out.append(ell(xf, m, 23.5, 5.6, 3.2, TONGUE))
        elif expr == 'talk':
            out.append(shape(xf, f'M {m - 7} 11 L {m + 7} 11 C {m + 7} 18 {m + 3} 21 {m} 21 C {m - 3} 21 {m - 7} 18 {m - 7} 11 Z',
                             MOUTH, lw * 0.75))
        elif expr in ('smile', 'sleep', 'content'):
            out.append(path(tp(f'M {m - 8} 12 Q {m} 19 {m + 8} 12', xf), 'none', INK, lw * 0.8))
        elif expr == 'cat':
            out.append(path(tp(f'M {m - 10} 12 Q {m - 5} 19 {m} 13 Q {m + 5} 19 {m + 10} 12', xf), 'none', INK, lw * 0.8))
        elif expr == 'o':
            out.append(ell(xf, m, 17, 4.6, 5.6, MOUTH, lw * 0.75))
        elif expr in ('wobble', 'x'):
            out.append(path(tp(f'M {m - 10} 16 Q {m - 5} 11 {m} 16 Q {m + 5} 21 {m + 10} 16', xf), 'none', INK, lw * 0.8))
        elif expr == 'cry':
            for sx in (-1, 1):
                out.append(shape(xf, f'M {sx * 16 + L - 4} 4 L {sx * 16 + L + 4} 4 L {sx * 16 + L + 5} 44 L {sx * 16 + L - 5} 44 Z',
                                 '#3FB2F5', lw * 0.6))
            out.append(path(tp(f'M {m - 9} 20 Q {m} 12 {m + 9} 20', xf), 'none', INK, lw * 0.8))
        elif expr == 'mmph':
            pass
    if arms and arms_kind in ('hold', 'cover'):
        (a0, a1, b0, b1) = arms
        out.append(tube(xf, [a0, a1], 13, color, lw * 0.85))
        out.append(tube(xf, [b0, b1], 13, color, lw * 0.85))
    if sweat:
        X, Y = xf.p(46, -34)
        out.append(marks(X, Y, 'sweat', xf.s * 1.3, lw=lw))
    return ''.join(out)


def double_bond(x1, y1, x2, y2, lw=5.0, gap=7.0, inset=0.0, color=INK, spark=None):
    """The brand's double bond: two short parallel marker lines between two agents."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    a = (x1 + ux * inset, y1 + uy * inset)
    b = (x2 - ux * inset, y2 - uy * inset)
    out = []
    for s in (-1, 1):
        out.append(f'<path d="M {f(a[0] + px * gap * s)} {f(a[1] + py * gap * s)} L {f(b[0] + px * gap * s)} '
                   f'{f(b[1] + py * gap * s)}" stroke="{color}" stroke-width="{f(lw)}" stroke-linecap="round" fill="none"></path>')
    if spark:
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        for k in (-1, 1):
            out.append(f'<path d="M {f(mx + px * (gap + 8) * k)} {f(my + py * (gap + 8) * k)} L '
                       f'{f(mx + px * (gap + 20) * k)} {f(my + py * (gap + 20) * k)}" stroke="{spark}" stroke-width="{f(lw * 0.8)}" '
                       f'stroke-linecap="round" fill="none"></path>')
    return ''.join(out)


# ------------------------------------------------------------------ the cast

AG_TEAL = '#2F6F5E'

CAST = {
    'rin': Char('Rin', SK1, 'bob', '#1E1D22', 'hoodie', '#FF6A45', agent_c=AG_TEAL),
    'theo': Char('Theo', SK2, 'curly', '#7A4A26', 'cardigan', '#4FA83A', inner_c='#FFF6E0', glasses='round',
                 agent_c='#8BD34A'),
    'ana': Char('Ana', SK2, 'ponytail', '#2A1F1D', 'jacket', '#FFC928', inner_c='#2B2B33', acc_c='#E8452C',
                agent_c='#FFD23F', sheen='#5E524C'),
    'kofi': Char('Kofi', SK4, 'crop', '#1F1C1C', 'tee', '#2E7FD9', sleeve='short', beard=True, agent_c='#3FA0FF'),
    'mei': Char('Mei', SK1, 'buns', '#3A2621', 'cardigan', '#8E5BD0', inner_c='#FFFFFF', agent_c=AG_TEAL,
                sheen='#6B4D44'),
    'jo': Char('Jo', SK1, 'spiky', '#F28A1E', 'tee', '#2B2B33', sleeve='short', agent_c='#FF8A1E', sheen='#FFC266'),
    'kim': Char('Kim', SK2, 'beret', '#5A3A2A', 'sweater', '#F4E3C8', acc_c='#D93A3A', agent_c='#F25C8A',
                sheen='#86604C'),
    'lucas': Char('Lucas', SK1, 'wavy', '#7A4A26', 'stripes', '#FFFFFF', inner_c='#2E6FD0', sleeve='short',
                  agent_c=AG_TEAL, sheen='#A8744A'),
    'ken': Char('Ken', SK2, 'spiky2', '#1E1D22', 'shirt', '#24346E', agent_c='#55B9EC'),
    'kai': Char('Kai', SK2, 'headband', '#2A1F1D', 'tee', '#FF8A1E', sleeve='short', acc_c='#E23B3B',
                agent_c=AG_TEAL, pants_c='#3A3F5C'),
    'maya': Char('Maya', SK4, 'braids', '#2B1D18', 'tank', '#2BB3A0', sleeve='none', agent_c='#F25C8A',
                 pants_c='#2B2B44'),
    'omar': Char('Omar', SK3, 'neat', '#1E1D22', 'sweater', '#9AA0A8', glasses='rect', agent_c=AG_TEAL),
    'sam': Char('Sam', SK1, 'messy', '#D9822B', 'tee', '#4FA83A', sleeve='short', agent_c='#8BD34A',
                sheen='#F2AE60'),
    'lee': Char('Lee', SK2, 'topbun', '#1E1D22', 'jacket', '#E8452C', inner_c='#FFFFFF', agent_c='#FF8A6B'),
    'noa': Char('Noa', SK2, 'wavyshort', '#8A5A35', 'sweater', '#5D7FD6', acc_c='#E0A21B', agent_c=AG_TEAL,
                sheen='#B98552'),
    'priya': Char('Priya', SK3, 'long', '#211A1A', 'tee', '#C2306B', sleeve='short', agent_c='#B85CE0',
                  sheen='#5A4A48'),
    # extras (watch party guests, supper club)
    'x_afro': Char('Guest', SK4, 'afro', '#2A1D18', 'tee', '#FFC928', sleeve='short', agent_c='#FFD23F'),
    'x_buzz': Char('Guest', SK2, 'buzz', '#3A2A22', 'cardigan', '#2E7FD9', inner_c='#FFFFFF', glasses='round',
                   agent_c='#3FA0FF'),
    'x_red': Char('Guest', SK1, 'long', '#C2482A', 'tee', '#4FA83A', sleeve='short', agent_c='#8BD34A',
                  sheen='#E07850'),
    'x_cap': Char('Guest', SK3, 'messy', '#1E1D22', 'hoodie', '#8E5BD0', agent_c='#B85CE0'),
}
