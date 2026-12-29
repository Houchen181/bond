"""Scenes and props for version O. Each builder draws into a Panel (art layer = crayon filtered,
text layer = crisp lettering)."""
import math
import random

from olib import (INK, WHITE, PAPER, MAGENTA, SKY, SKY_L, SUN, SUN_L, GRASS, NAVY, TOMATO, ORANGE, PINK, CREAM,
                  TEAL, CORAL, FONT_HAND, FONT_SFX, Xf, f, tp, path, shape, ell, circ, line, tube, catmull,
                  text_lines, bubble, sfx, confetti, flecks, vstripes, rays, sparkle, marks)
from ocast import CAST, AG_TEAL, person, agent, double_bond, tint

LW = 3.8      # figure outline at page scale
ALW = 3.2     # agent outline


def who(p, key, u, v, s, pose='down', expr='happy', look=0.0, **kw):
    p.add(person(CAST[key], Xf(p.X(u), p.Y(v), s, kw.pop('flip', False)), pose, expr, look, lw=kw.pop('lw', LW), **kw))


def ag(p, color, u, v, s, expr='happy', arms='side', **kw):
    p.add(agent(Xf(p.X(u), p.Y(v), s, kw.pop('flip', False), kw.pop('rot', 0.0)), color, expr, arms,
                lw=kw.pop('lw', ALW), **kw))


def say(p, cx, cy, w, h, tail, lines, fs=15, kind='round', seed=1, lw=3.0):
    """Bubble at panel-relative position (u, v fractions or absolute when > 1)."""
    X = p.X(cx) if cx <= 1.5 else cx
    Y = p.Y(cy) if cy <= 1.5 else cy
    T = None
    if tail:
        T = (p.X(tail[0]) if tail[0] <= 1.5 else tail[0], p.Y(tail[1]) if tail[1] <= 1.5 else tail[1])
    p.add(bubble(X, Y, w, h, T, lw=lw, seed=seed, kind=kind))
    p.txt(text_lines(X, Y, lines, fs))


def caption(p, x, y, w, h, lines, fs=14, fill='#FFF27A', rot=-2.0):
    """Narration box (a hand-drawn yellow caption)."""
    cx, cy = x + w / 2, y + h / 2
    d = (f'M {f(x)} {f(y + 2)} L {f(x + w - 1)} {f(y)} L {f(x + w)} {f(y + h - 1)} L {f(x + 1)} {f(y + h)} Z')
    p.add(f'<g transform="rotate({f(rot)} {f(cx)} {f(cy)})">{path(d, fill, INK, 3.0)}</g>')
    p.txt(text_lines(cx, cy, lines, fs, rot=rot))


# ------------------------------------------------------------------ props

def poker_table(p, x0, y0, x1, y1, seed=2):
    rng = random.Random(seed)
    out = []
    out.append(path(f'M {f(x0 - 30)} {f(y0 + 10)} Q {f((x0 + x1) / 2)} {f(y0 - 14)} {f(x1 + 30)} {f(y0 + 10)} '
                    f'L {f(x1 + 30)} {f(y1 + 30)} L {f(x0 - 30)} {f(y1 + 30)} Z', '#8A4B2A', INK, LW))
    out.append(path(f'M {f(x0 - 30)} {f(y0 + 22)} Q {f((x0 + x1) / 2)} {f(y0 - 2)} {f(x1 + 30)} {f(y0 + 22)} '
                    f'L {f(x1 + 30)} {f(y1 + 30)} L {f(x0 - 30)} {f(y1 + 30)} Z', '#2FA35B', INK, LW))
    return ''.join(out)


def card(X, Y, rot, suit='heart', s=1.0):
    xf = Xf(X, Y, s, False, rot)
    out = [shape(xf, 'M -10 -14 L 10 -14 L 10 14 L -10 14 Z', WHITE, 2.4)]
    if suit == 'heart':
        out.append(shape(xf.sub(0, 0, 0.42), 'M 0 14 C -16 2 -18 -8 -10 -12 C -5 -14 -1 -11 0 -7 C 1 -11 5 -14 10 -12 '
                         'C 18 -8 16 2 0 14 Z', '#E8402E', 0))
    elif suit == 'spade':
        out.append(shape(xf.sub(0, 0, 0.42), 'M 0 -14 C 16 -2 18 8 10 12 C 5 14 1 11 0 7 C -1 11 -5 14 -10 12 '
                         'C -18 8 -16 -2 0 -14 Z', INK, 0))
    elif suit == 'back':
        out.append(shape(xf, 'M -6 -10 L 6 -10 L 6 10 L -6 10 Z', '#2E6FD0', 1.6))
    return ''.join(out)


def chips(X, Y, n, color, s=1.0):
    out = []
    for i in range(n):
        out.append(ell(Xf(X, Y - i * 4.2 * s, s), 0, 0, 10, 4.2, color, 2.2))
    return ''.join(out)


def phone(xf, screen=WHITE):
    return (shape(xf, 'M -17 -30 C -17 -34 -14 -36 -10 -36 L 10 -36 C 14 -36 17 -34 17 -30 L 17 30 C 17 34 14 36 10 36 '
                      'L -10 36 C -14 36 -17 34 -17 30 Z', '#2B2B33', LW) +
            shape(xf, 'M -12 -28 L 12 -28 L 12 26 L -12 26 Z', screen, 0))


def qcard(p, x, y, w, h, lines, yes='Yes', no='Not this time', fs=14.5, rot=-2.0, by=None, left=False):
    """The one question your agent brings back, with Yes / Not this time drawn as buttons."""
    cx, cy = x + w / 2, y + h / 2
    art, txt = [], []
    art.append(path(f'M {f(x + 12)} {f(y)} L {f(x + w - 12)} {f(y + 1)} Q {f(x + w)} {f(y)} {f(x + w)} {f(y + 12)} '
                    f'L {f(x + w + 1)} {f(y + h - 12)} Q {f(x + w)} {f(y + h)} {f(x + w - 12)} {f(y + h)} L {f(x + 12)} {f(y + h - 1)} '
                    f'Q {f(x)} {f(y + h)} {f(x)} {f(y + h - 12)} L {f(x + 1)} {f(y + 12)} Q {f(x)} {f(y)} {f(x + 12)} {f(y)} Z',
                    WHITE, INK, 3.4))
    by = by if by is not None else y + h - 22
    n = len(lines)
    ty = y + 8 + (by - 14 - y - 8) / 2
    txt.append(text_lines(cx, ty, lines, fs))
    # buttons
    yw = max(54, len(yes) * 9 + 26)
    nw = len(no) * 7.6 + 26
    gap = 10
    total = yw + gap + nw
    bx = x + 22 if left else cx - total / 2
    art.append(path(f'M {f(bx)} {f(by - 13)} L {f(bx + yw)} {f(by - 13)} L {f(bx + yw)} {f(by + 13)} L {f(bx)} {f(by + 13)} Z',
                    CORAL, INK, 3.0, extra=' rx="12"'))
    art.append(path(f'M {f(bx + yw + gap)} {f(by - 13)} L {f(bx + total)} {f(by - 13)} L {f(bx + total)} {f(by + 13)} '
                    f'L {f(bx + yw + gap)} {f(by + 13)} Z', WHITE, INK, 3.0))
    txt.append(f'<text x="{f(bx + yw / 2)}" y="{f(by + 5.5)}" text-anchor="middle" font-family="{FONT_HAND}" '
               f'font-size="{f(fs + 1)}" fill="{INK}" stroke="{INK}" stroke-width="0.7">{yes}</text>')
    txt.append(f'<text x="{f(bx + yw + gap + nw / 2)}" y="{f(by + 5)}" text-anchor="middle" font-family="{FONT_HAND}" '
               f'font-size="{f(fs - 0.5)}" fill="{INK}" stroke="{INK}" stroke-width="0.4">{no}</text>')
    tr = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"'
    p.add(f'<g{tr}>{"".join(art)}</g>')
    p.txt(f'<g{tr}>{"".join(txt)}</g>')
    # where the Yes button is (page coords, unrotated approximation)
    return (bx + yw / 2, by)


def lamp(X, Y, r=1.0):
    xf = Xf(X, Y, r)
    return (line(xf, [(0, -200), (0, 0)], 2.6) +
            shape(xf, 'M -26 22 L -12 0 L 12 0 L 26 22 Z', SUN_L, LW) +
            ell(xf, 0, 24, 8, 4, WHITE, 2.2))


def frame(x, y, w, h, fill, inner):
    return (path(f'M {f(x)} {f(y)} L {f(x + w)} {f(y + 1)} L {f(x + w - 1)} {f(y + h)} L {f(x)} {f(y + h - 1)} Z', fill, INK, 3.2) +
            path(f'M {f(x + 7)} {f(y + 7)} L {f(x + w - 7)} {f(y + 7)} L {f(x + w - 7)} {f(y + h - 7)} L {f(x + 7)} {f(y + h - 7)} Z',
                 inner, INK, 2.2))


# ------------------------------------------------------------------ more props

def sofa(x0, y0, x1, y1, color, dark=None):
    dark = dark or tint(color, -0.0)
    w = x1 - x0
    out = [path(f'M {f(x0 + 6)} {f(y0 + 14)} Q {f(x0 + 4)} {f(y0)} {f(x0 + 22)} {f(y0 + 1)} L {f(x1 - 22)} {f(y0 - 1)} '
                f'Q {f(x1 - 4)} {f(y0)} {f(x1 - 6)} {f(y0 + 14)} L {f(x1 - 4)} {f(y1)} L {f(x0 + 4)} {f(y1)} Z', color, INK, LW)]
    for k in (1, 2):
        xx = x0 + w * k / 3
        out.append(path(f'M {f(xx)} {f(y0 + 8)} Q {f(xx + 3)} {f(y0 + (y1 - y0) * 0.5)} {f(xx - 1)} {f(y1 - 6)}', 'none', INK, 2.0))
    return ''.join(out)


def sofa_arm(x, y, h, color, side=1):
    return path(f'M {f(x)} {f(y)} Q {f(x + 26 * side)} {f(y - 10)} {f(x + 34 * side)} {f(y + 8)} L {f(x + 32 * side)} {f(y + h)} '
                f'L {f(x)} {f(y + h)} Z', color, INK, LW)


def window(x, y, w, h, sky=SKY_L, frame_c=WHITE):
    return (path(f'M {f(x)} {f(y)} L {f(x + w)} {f(y + 1)} L {f(x + w)} {f(y + h)} L {f(x + 1)} {f(y + h)} Z', sky, INK, 3.0) +
            line(Xf(), [(x + w / 2, y), (x + w / 2, y + h)], 3.0) + line(Xf(), [(x, y + h / 2), (x + w, y + h / 2)], 3.0) +
            ell(Xf(x + w * 0.28, y + h * 0.28), 0, 0, 9, 5, WHITE))


def box(X, Y, w, h, rot=0.0, label=False):
    xf = Xf(X, Y, 1, False, rot)
    out = [shape(xf, f'M {-w / 2} {-h / 2} L {w / 2} {-h / 2} L {w / 2} {h / 2} L {-w / 2} {h / 2} Z', '#D9964F', 3.0),
           shape(xf, f'M {-w / 2} {-h / 2} L {-w / 2 + 8} {-h / 2 - 9} L {w / 2 + 8} {-h / 2 - 9} L {w / 2} {-h / 2} Z',
                 '#E9B070', 3.0),
           line(xf, [(-6, -h / 2), (-6, -h / 2 + h * 0.38)], 2.4, '#8A5526')]
    return ''.join(out)


def suitcase(X, Y, s=1.0, color='#2E7FD9'):
    xf = Xf(X, Y, s)
    return (shape(xf, 'M -10 -44 L -10 -54 L 10 -54 L 10 -44', 'none', 3.0) +
            shape(xf, 'M -26 -44 L 26 -44 Q 30 -44 30 -40 L 30 30 Q 30 34 26 34 L -26 34 Q -30 34 -30 30 L -30 -40 '
                      'Q -30 -44 -26 -44 Z', color, LW) +
            line(xf, [(-14, -40), (-14, 30)], 2.4) + line(xf, [(14, -40), (14, 30)], 2.4) +
            ell(xf, -18, 40, 5, 5, INK) + ell(xf, 18, 40, 5, 5, INK))


def mug(X, Y, s=1.0, color=WHITE, steam=True):
    xf = Xf(X, Y, s)
    out = [shape(xf, 'M 12 -6 C 24 -8 24 10 12 8', 'none', 3.0),
           shape(xf, 'M -14 -12 L 14 -12 L 12 14 Q 0 18 -12 14 Z', color, 3.0),
           ell(xf, 0, -12, 14, 4, '#7A4A26', 2.4)]
    if steam:
        out.append(path(tp('M -4 -20 Q -9 -28 -4 -34 Q 1 -40 -4 -46', xf), 'none', WHITE, 2.6))
        out.append(path(tp('M 6 -20 Q 1 -28 6 -34', xf), 'none', WHITE, 2.6))
    return ''.join(out)


def bike(X, Y, s=1.0, flip=False, color='#E8402E'):
    xf = Xf(X, Y, s, flip)
    out = []
    for cx in (-38, 38):
        out.append(ell(xf, cx, 0, 24, 24, 'none', 4.2))
        out.append(ell(xf, cx, 0, 24, 24, 'none', 2.0, stroke='#8A8A92'))
        out.append(ell(xf, cx, 0, 4, 4, INK))
    out.append(path(tp('M -38 0 L -8 -2 L 22 -34 L -18 -34 L -8 -2 M 22 -34 L 38 0 M -18 -34 L -22 -42 M 22 -34 L 18 -52', xf),
                    'none', INK, 7.6))
    out.append(path(tp('M -38 0 L -8 -2 L 22 -34 L -18 -34 L -8 -2 M 22 -34 L 38 0 M -18 -34 L -22 -42 M 22 -34 L 18 -52', xf),
                    'none', color, 3.8))
    out.append(shape(xf, 'M -32 -46 L -12 -46 Q -12 -40 -20 -40 L -30 -40 Q -34 -42 -32 -46 Z', '#2B2B33', 2.4))
    out.append(path(tp('M 8 -54 L 28 -52', xf), 'none', INK, 4.4))
    return ''.join(out)


def desk(X, Y, s=1.0, rot=0.0):
    xf = Xf(X, Y, s, False, rot)
    return (shape(xf, 'M -50 -8 L 50 -8 L 50 4 L -50 4 Z', '#C98A4A', LW) +
            shape(xf, 'M -44 4 L -36 4 L -36 52 L -44 52 Z', '#A86E36', 2.8) +
            shape(xf, 'M 36 4 L 44 4 L 44 52 L 36 52 Z', '#A86E36', 2.8) +
            shape(xf, 'M -4 4 L 34 4 L 34 26 L -4 26 Z', '#B87A3E', 2.6) +
            ell(xf, 15, 15, 3, 3, INK))


def holds(x0, y0, x1, y1, n, seed=3):
    rng = random.Random(seed)
    cols = ['#E8402E', SUN_L, '#8BD34A', '#B85CE0', '#FF8A1E', WHITE]
    out = []
    for _ in range(n):
        X, Y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        r = rng.uniform(6, 12)
        pts = []
        k = 7
        for i in range(k):
            t = 2 * math.pi * i / k
            rr = r * rng.uniform(0.75, 1.2)
            pts.append((X + math.cos(t) * rr, Y + math.sin(t) * rr * 0.85))
        out.append(path(catmull(pts), rng.choice(cols), INK, 2.6))
    return ''.join(out)


def string_lights(x0, x1, y, sag=14, n=9, seed=4):
    rng = random.Random(seed)
    out = [path(f'M {f(x0)} {f(y)} Q {f((x0 + x1) / 4)} {f(y + sag)} {f((x0 + x1) / 2)} {f(y)} '
                f'Q {f((x0 + x1) * 3 / 4)} {f(y + sag)} {f(x1)} {f(y)}', 'none', INK, 2.4)]
    cols = [SUN_L, '#8BD34A', '#55B9EC', WHITE, '#FF8FB0']
    for i in range(n):
        t = (i + 0.5) / n
        X = x0 + (x1 - x0) * t
        local = (t * 2) % 1
        Y = y + 4 * sag / 2 * local * (1 - local) * 2 + 6
        out.append(ell(Xf(X, Y), 0, 0, 5, 6.5, cols[i % len(cols)], 2.2))
    return ''.join(out)


def dish(X, Y, s=1.0, food='#E8402E', seed=1):
    rng = random.Random(seed)
    xf = Xf(X, Y, s)
    out = [ell(xf, 0, 0, 24, 8, WHITE, 2.6), ell(xf, 0, -4, 15, 8, food, 2.4)]
    for i in range(3):
        out.append(ell(xf, rng.uniform(-8, 8), rng.uniform(-9, -3), 3, 2.4, rng.choice([SUN_L, '#8BD34A', WHITE])))
    return ''.join(out)


def popcorn(X, Y, s=1.0):
    xf = Xf(X, Y, s)
    out = []
    for (x, y) in [(-12, -14), (-2, -18), (9, -15), (-7, -8), (5, -9), (14, -8), (-15, -6)]:
        out.append(ell(xf, x, y, 7, 6, '#FFF4C8', 2.2))
    out.append(shape(xf, 'M -22 -8 L 22 -8 L 16 16 L -16 16 Z', '#E8402E', 2.8))
    out.append(line(xf, [(-8, -8), (-6, 16)], 2.6, WHITE))
    out.append(line(xf, [(6, -8), (5, 16)], 2.6, WHITE))
    return ''.join(out)


def mountain(x0, x1, ybase, peak, color='#4FA83A', snow=True):
    mx = (x0 + x1) / 2
    out = [path(f'M {f(x0)} {f(ybase)} L {f(mx)} {f(peak)} L {f(x1)} {f(ybase)} Z', color, INK, 3.0)]
    if snow:
        k = 0.28
        ax, ay = mx - (mx - x0) * k, peak + (ybase - peak) * k
        bx = mx + (x1 - mx) * k
        out.append(path(f'M {f(mx)} {f(peak)} L {f(ax)} {f(ay)} L {f(mx - 6)} {f(ay - 6)} L {f(mx + 4)} {f(ay + 2)} '
                        f'L {f(bx)} {f(ay)} Z', WHITE, INK, 2.4))
    return ''.join(out)


def door(x, y, w, h, color='#3E8E5A'):
    return (path(f'M {f(x)} {f(y)} L {f(x + w)} {f(y)} L {f(x + w)} {f(y + h)} L {f(x)} {f(y + h)} Z', '#FFF4DC', INK, 3.4) +
            path(f'M {f(x + 6)} {f(y + 6)} L {f(x + w - 6)} {f(y + 6)} L {f(x + w - 6)} {f(y + h)} L {f(x + 6)} {f(y + h)} Z',
                 '#5A3A2A', INK, 2.6))


def hiking_hat(xf, color='#E9B070'):
    return (shape(xf, 'M -46 -34 Q 0 -52 46 -34 Q 0 -24 -46 -34 Z', color, 2.6) +
            shape(xf, 'M -26 -40 Q -24 -74 0 -74 Q 24 -74 26 -40 Z', color, 2.6) +
            shape(xf, 'M -26 -46 Q 0 -52 26 -46 L 26 -40 Q 0 -46 -26 -40 Z', '#E8402E', 2.2))


def backpack(xf, color='#E8402E'):
    return shape(xf, 'M 34 -20 Q 62 -24 62 4 L 60 30 Q 46 38 34 30 Z', color, 2.6)


def spotlight(X, y0, y1, w0, w1, color='#FFFFFF', op=0.22):
    return (f'<path d="M {f(X - w0)} {f(y0)} L {f(X - w1)} {f(y1)} L {f(X + w1)} {f(y1)} L {f(X + w0)} {f(y0)} Z" '
            f'fill="{color}" opacity="{op}"></path>' +
            f'<ellipse cx="{f(X)}" cy="{f(y1 - 4)}" rx="{f(w1)}" ry="{f(w1 * 0.22)}" fill="{color}" opacity="{op + 0.12}"></ellipse>')


