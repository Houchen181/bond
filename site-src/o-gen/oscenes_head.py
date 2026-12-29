"""Scenes and props for version O. Each builder draws into a Panel (art layer = crayon filtered,
text layer = crisp lettering)."""
import math
import random

from olib import (INK, WHITE, PAPER, MAGENTA, SKY, SKY_L, SUN, SUN_L, GRASS, NAVY, TOMATO, ORANGE, PINK, CREAM,
                  TEAL, CORAL, FONT_HAND, FONT_SFX, Xf, f, tp, path, shape, ell, circ, line, tube, catmull,
                  text_lines, bubble, sfx, confetti, flecks, vstripes, rays, sparkle, marks)
from ocast import CAST, AG_TEAL, person, agent, double_bond, tint

LW = 3.3      # figure outline at page scale
ALW = 2.9     # agent outline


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


