"""Comic art for the Bond social posts (version O style). Each function returns an <svg> in O units
(viewBox width 600 or more) that the post scales up, so lines, wobble and grain grow with it."""
import math
import random

from olib import (INK, WHITE, PAPER, MAGENTA, SKY, SKY_L, SUN, SUN_L, GRASS, NAVY, TOMATO, PINK, CORAL, CREAM,
                  FONT_HAND, FONT_SFX, Xf, f, tp, path, shape, ell, line, tube, text_lines, bubble, sfx, confetti,
                  rays, sparkle, marks, vstripes, flecks, catmull)
from ocast import CAST, AG_TEAL, person, agent, double_bond, tint, hand
from opage import Page
import oscenes as S

LW = S.LW
ALW = S.ALW
CSS = 'display:block;width:100%;height:100%'


def single(pid, W, H, seed=1):
    pg = Page(pid, W, H, seed=seed)
    p = pg.panel([(6, 6), (W - 6, 7), (W - 7, H - 6), (7, H - 7)])
    return pg, p


def say_big(p, cx, cy, w, h, tail, lines, fs, seed=1, lw=3.6, kind='round'):
    p.add(bubble(cx, cy, w, h, tail, lw=lw, seed=seed, kind=kind))
    p.txt(text_lines(cx, cy, lines, fs, bold=0.7))


# ------------------------------------------------------------------ 1 cover

def art_cover(H):
    W = 600
    pg, p = single('c1', W, H, 21)
    p.bg(SKY)
    p.add(rays(p.X(0.5), p.Y(0.56), 60, 640, 40, '#47AEE6', seed=3))
    p.add(confetti(p.x0, p.y0, p.x1, p.y1, 60, seed=11, size=(8, 15)))
    p.add(person(CAST['theo'], Xf(p.X(0.18), p.Y(0.62), 0.9), 'cheer_l', 'big', 9, lw=LW))
    p.add(person(CAST['ana'], Xf(p.X(0.82), p.Y(0.63), 0.9), 'cheer_r', 'happy', -9, lw=LW))
    p.add(person(CAST['rin'], Xf(p.X(0.5), p.Y(0.52), 1.22), 'up', 'big', 0, lw=4.2))
    ax1, ax2, ay = p.X(0.3), p.X(0.7), p.Y(0.15)
    p.add(double_bond(ax1, ay, ax2, ay, lw=7, gap=9, inset=44, spark=CORAL))
    p.add(agent(Xf(ax1, ay, 0.64), '#8BD34A', 'happy', 'up', lw=3.4, look=6))
    p.add(agent(Xf(ax2, ay, 0.64), AG_TEAL, 'happy', 'up', lw=3.4, look=-6))
    p.add(sparkle(p.X(0.5), p.Y(0.06), 10, SUN_L), sparkle(p.X(0.44), p.Y(0.26), 7, WHITE),
          sparkle(p.X(0.57), p.Y(0.27), 8, SUN_L))
    for (u, v, c, s, a) in [(0.06, 0.9, '#FFD23F', 0.42, 'up'), (0.94, 0.9, '#3FA0FF', 0.42, 'up'),
                            (0.07, 0.36, '#F25C8A', 0.34, 'wave'), (0.93, 0.37, '#FF8A1E', 0.34, 'wave')]:
        p.add(agent(Xf(p.X(u), p.Y(v), s), c, 'happy', a, lw=3.0))
    p.add(sfx('ワイワイ', p.X(0.06), p.Y(0.13), 34, '#FF4A3A', rot=-10, seed=5, step=31))
    return pg.svg('Rin cheers with her teal agent beside Theo and Ana; above them her teal agent and Theo\'s green '
                  'agent are joined by the double bond, and more agents bounce around.', css=CSS, outer=False)


# ------------------------------------------------------------------ 2 tell

def art_tell(H):
    W = 600
    pg, p = single('c2', W, H, 22)
    p.bg(MAGENTA)
    p.add(S.frame(p.X(0.05), p.Y(0.06), 64, 52, SUN, '#9AD7F5'))
    p.add(S.sofa(p.X(-0.04), p.Y(0.6), p.X(0.64), p.y1 + 12, GRASS))
    s = 1.18
    HX, HY = p.X(0.27), p.Y(0.47)
    p.add(person(CAST['rin'], Xf(HX, HY, s), 'phone_r', 'talk', 7, lw=4.2,
                 prop=lambda xf: S.phone(xf.sub(36, 82, 0.95, False, -10))))
    px, py = HX + 36 * s, HY + 70 * s
    for k in (-1, 0, 1):
        p.add(line(Xf(), [(px + 24 + k * 3, py - 22 + k * 13), (px + 44 + k * 5, py - 32 + k * 18)], 3.4))
    p.add(agent(Xf(p.X(0.73), p.Y(0.7), 0.7), AG_TEAL, 'happy', 'up', lw=3.6, look=-8))
    p.add(marks(p.X(0.73) - 4, p.Y(0.7) - 66, 'ticks', 1.1, color=WHITE))
    p.add(sfx('ポン', p.X(0.86), p.Y(0.93), 22, SUN_L, rot=10, seed=4, step=22))
    bx, by = p.X(0.72), p.Y(0.23)
    say_big(p, bx, by, 268, 150, (p.X(0.45), p.Y(0.4)), ['Need two more', 'for poker', 'on Friday!'], 28, seed=7, lw=4)
    return pg.svg('Rin tells her teal agent: Need two more for poker on Friday! The agent pops out of her phone.',
                  css=CSS, outer=False)


# ------------------------------------------------------------------ 3 talk

def pict(kind, X, Y, s=1.0):
    """little pictograms for the agents' bubbles"""
    xf = Xf(X, Y, s)
    if kind == 'calendar':
        return (shape(xf, 'M -18 -14 L 18 -14 L 18 18 L -18 18 Z', WHITE, 2.8) +
                shape(xf, 'M -18 -14 L 18 -14 L 18 -4 L -18 -4 Z', '#E8402E', 2.8) +
                line(xf, [(-9, -20), (-9, -10)], 3) + line(xf, [(9, -20), (9, -10)], 3) +
                ell(xf, 2, 8, 7, 6, 'none', 2.6, stroke='#E8402E'))
    if kind == 'clock':
        return (ell(xf, 0, 0, 18, 18, WHITE, 2.8) + line(xf, [(0, 0), (0, -11)], 3) + line(xf, [(0, 0), (8, 4)], 3))
    if kind == 'pin':
        return (path(tp('M -20 14 Q -6 2 8 12', xf), 'none', INK, 2.6, extra=' stroke-dasharray="4 4"') +
                shape(xf, 'M 12 16 C 2 4 0 -2 0 -6 C 0 -13 6 -18 12 -18 C 18 -18 24 -13 24 -6 C 24 -2 22 4 12 16 Z',
                      '#E8402E', 2.6) + ell(xf, 12, -6, 4, 4, WHITE))
    if kind == 'cards':
        return S.card(X - 8, Y, -12, 'heart', 0.9 * s) + S.card(X + 8, Y - 2, 10, 'spade', 0.9 * s)
    return ''


def art_talk(H):
    W = 600
    pg = Page('c3', W, H, seed=23)
    p = pg.panel([(6, 6), (W - 6, 7), (W - 7, H - 6), (7, H - 7)])
    p.bg(SUN)
    p.add(rays(p.X(0.45), p.Y(0.55), 50, 600, 36, SUN_L, seed=6))
    p.add(sfx('ワイワイ', p.X(0.04), p.Y(0.12), 36, '#FF4A3A', rot=-8, seed=2, step=33))
    A = [(0.15, 0.74, AG_TEAL, 0.66, 'talk', 'side', 6), (0.47, 0.42, '#8BD34A', 0.6, 'happy', 'wave', -4),
         (0.86, 0.26, '#F25C8A', 0.5, 'talk', 'side', -5), (0.88, 0.56, '#3FA0FF', 0.5, 'talk', 'side', -6)]
    p.add(double_bond(p.X(0.15), p.Y(0.74), p.X(0.47), p.Y(0.42), lw=7, gap=9, inset=44, spark=CORAL))
    for (u, v, c, s, e, a, lk) in A:
        p.add(agent(Xf(p.X(u), p.Y(v), s), c, e, a, lw=3.4, look=lk))
    for (u, v, k, tu, tv) in [(0.3, 0.5, 'calendar', 0.2, 0.62), (0.27, 0.2, 'clock', 0.41, 0.3),
                              (0.66, 0.14, 'pin', 0.8, 0.2), (0.68, 0.46, 'cards', 0.83, 0.52)]:
        X, Y = p.X(u), p.Y(v)
        p.add(bubble(X, Y, 78, 66, (p.X(tu), p.Y(tv)), lw=3.4, seed=int(u * 97)))
        p.add(pict(k, X, Y, 1.15))
    # inset: Rin doesn't have to: she relaxes on the sofa
    ix0, iy0, ix1, iy1 = p.X(0.52), p.Y(0.66), p.x1 - 14, p.y1 - 14
    q = pg.panel([(ix0 + 2, iy0), (ix1, iy0 + 2), (ix1 + 1, iy1), (ix0, iy1 - 1)])
    d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in q.poly) + ' Z'
    q.pre.append(f'<path d="{d}" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="20" stroke-linejoin="round"></path>')
    q.bg(SKY_L)
    q.add(S.sofa(q.X(-0.1), q.Y(0.55), q.X(1.1), q.y1 + 10, GRASS))
    q.add(person(CAST['rin'], Xf(q.X(0.36), q.Y(0.44), 0.62), 'hold', 'content', 0, lw=3.6,
                 prop=lambda xf: S.mug(*xf.p(0, 112), xf.s * 1.3, WHITE)))
    q.add(marks(q.X(0.72), q.Y(0.3), 'note', 1.0))
    q.add(marks(q.X(0.86), q.Y(0.52), 'note', 0.8))
    q.add(marks(q.X(0.62), q.Y(0.12), 'zzz', 0.0) if False else '')
    return pg.svg("Agents chatter about plans, times, distance and cards; your teal agent and a green agent join with "
                  "the double bond. In a corner panel Rin relaxes on her sofa with a mug.", css=CSS, outer=False)


# ------------------------------------------------------------------ 4 yes

def art_yes(H):
    W = 600
    pg, p = single('c4', W, H, 24)
    p.bg(SKY)
    p.add(confetti(p.x0, p.y0, p.x1, p.y1, 50, seed=31, size=(8, 15)))
    p.add(rays(p.X(0.62), p.Y(0.5), 80, 640, 36, '#47AEE6', seed=8))
    s = 1.1
    HX, HY = p.X(0.19), p.Y(0.56)
    hand_x, hand_y = HX + 140 * s, HY + 66 * s
    tip_x = hand_x + 24 * s
    pw, bh, bw_yes = 236, 44, 150
    yes_x0 = tip_x - 14
    sx0 = yes_x0 - 22
    px0 = sx0 - 14
    sx1 = px0 + pw - 14
    yes_cy = hand_y + 4
    no_cy = yes_cy + bh + 14
    sy1 = no_cy + bh / 2 + 16
    pbot = sy1 + 30
    py0 = max(p.y0 + 14, pbot - 420)
    ph = pbot - py0
    sy0 = py0 + 30
    out = []
    out.append(path(f'M {f(px0 + 26)} {f(py0)} L {f(px0 + pw - 26)} {f(py0)} Q {f(px0 + pw)} {f(py0)} {f(px0 + pw)} {f(py0 + 26)} '
                    f'L {f(px0 + pw)} {f(py0 + ph - 26)} Q {f(px0 + pw)} {f(py0 + ph)} {f(px0 + pw - 26)} {f(py0 + ph)} '
                    f'L {f(px0 + 26)} {f(py0 + ph)} Q {f(px0)} {f(py0 + ph)} {f(px0)} {f(py0 + ph - 26)} L {f(px0)} {f(py0 + 26)} '
                    f'Q {f(px0)} {f(py0)} {f(px0 + 26)} {f(py0)} Z', '#2B2B33', INK, 4.4))
    out.append(path(f'M {f(sx0)} {f(sy0)} L {f(sx1)} {f(sy0)} L {f(sx1)} {f(sy1)} L {f(sx0)} {f(sy1)} Z', WHITE, INK, 2.6))
    out.append(line(Xf(), [(px0 + pw / 2 - 22, py0 + 15), (px0 + pw / 2 + 22, py0 + 15)], 4, '#55555F'))
    out.append(agent(Xf(sx0 + 26, sy0 + 28, 0.24), AG_TEAL, 'happy', 'none', lw=2.2, antenna=False, feet=False))
    out.append(path(f'M {f(yes_x0)} {f(yes_cy - bh / 2)} L {f(yes_x0 + bw_yes)} {f(yes_cy - bh / 2)} L {f(yes_x0 + bw_yes)} '
                    f'{f(yes_cy + bh / 2)} L {f(yes_x0)} {f(yes_cy + bh / 2)} Z', CORAL, INK, 3.4))
    nw = sx1 - sx0 - 30
    out.append(path(f'M {f(sx0 + 15)} {f(no_cy - bh / 2)} L {f(sx0 + 15 + nw)} {f(no_cy - bh / 2)} L {f(sx0 + 15 + nw)} '
                    f'{f(no_cy + bh / 2)} L {f(sx0 + 15)} {f(no_cy + bh / 2)} Z', WHITE, INK, 3.4))
    rot = f'rotate(3 {f(px0 + pw / 2)} {f(py0 + ph / 2)})'
    p.add(f'<g transform="{rot}">{"".join(out)}</g>')
    qy = (sy0 + 56 + yes_cy - bh / 2 - 8) / 2
    p.txt(f'<g transform="{rot}">' +
          text_lines((sx0 + sx1) / 2, qy, ["Theo's place,", 'Friday 8:30, ten', 'minutes away.', 'Go?'], 22, bold=0.6) +
          text_lines(yes_x0 + bw_yes / 2, yes_cy, ['Yes'], 24, bold=0.9) +
          text_lines(sx0 + 15 + nw / 2, no_cy, ['Not this time'], 21, bold=0.6) + '</g>')
    p.add(person(CAST['rin'], Xf(HX, HY, s), 'press_r', 'big', 6, lw=4.2))
    p.add(marks(HX - 10, HY - 108, 'excl', 1.5, color=INK))
    p.add(sparkle(HX - 76, HY - 72, 12, SUN_L), sparkle(HX + 72, HY - 96, 9, WHITE), sparkle(HX - 88, HY + 18, 8, WHITE))
    # vertical sound effect in the gap between Rin and the phone
    p.add(sfx('ポチッ', px0 - 30, yes_cy + 52, 26, SUN_L, rot=0, seed=3, step=0, dy=[0, 28, 50], wob=8))
    p.add(agent(Xf(p.X(0.93), p.Y(0.86), 0.5), AG_TEAL, 'happy', 'up', lw=3.2, look=-6))
    p.add(marks(p.X(0.93), p.Y(0.86) - 58, 'heart', 1.0))
    return pg.svg("Rin, delighted, presses Yes on her phone. The screen asks: Theo's place, Friday 8:30, ten minutes "
                  "away. Go? with the buttons Yes and Not this time.", css=CSS, outer=False)


# ------------------------------------------------------------------ 5 meet

def art_meet(H):
    W = 600
    pg, p = single('c5', W, H, 25)
    p.bg(TOMATO)
    p.add(vstripes(p.x0, p.y0, p.x1, p.Y(0.66), seed=4, color='#F06A4A', gap=26))
    p.add(S.frame(p.X(0.85), p.Y(0.05), 56, 62, '#2E7FD9', '#FFE9A8'))
    p.add(S.lamp(p.X(0.5), p.Y(0.035), 1.2))
    p.add(f'<path d="M {f(p.X(0.465))} {f(p.Y(0.11))} L {f(p.X(0.33))} {f(p.Y(0.66))} L {f(p.X(0.67))} {f(p.Y(0.66))} '
          f'L {f(p.X(0.535))} {f(p.Y(0.11))} Z" fill="#FFF3A8" opacity="0.4"></path>')
    s = 0.8
    p.add(person(CAST['ana'], Xf(p.X(0.13), p.Y(0.4), s), 'cards', 'grin', 6, lw=4.0))
    p.add(person(CAST['theo'], Xf(p.X(0.375), p.Y(0.35), s), 'up', 'big', 3, lw=4.0))
    p.add(person(CAST['rin'], Xf(p.X(0.625), p.Y(0.37), s), 'pump', 'happy', -3, lw=4.0))
    p.add(person(CAST['kofi'], Xf(p.X(0.875), p.Y(0.4), s), 'thumb', 'happy', -6, lw=4.0))
    p.add(S.poker_table(p, p.x0, p.Y(0.66), p.x1, p.y1))
    p.add(S.card(p.X(0.1), p.Y(0.84), -14, 'heart', 1.4), S.card(p.X(0.15), p.Y(0.83), 8, 'spade', 1.4),
          S.card(p.X(0.44), p.Y(0.78), -4, 'back', 1.3), S.card(p.X(0.49), p.Y(0.78), 4, 'back', 1.3),
          S.card(p.X(0.54), p.Y(0.78), 10, 'heart', 1.3), S.card(p.X(0.86), p.Y(0.84), 12, 'spade', 1.4))
    p.add(S.chips(p.X(0.26), p.Y(0.93), 4, '#E8402E', 1.3), S.chips(p.X(0.3), p.Y(0.96), 3, WHITE, 1.3),
          S.chips(p.X(0.7), p.Y(0.93), 5, '#2E6FD0', 1.3), S.chips(p.X(0.74), p.Y(0.96), 2, SUN, 1.3))
    ay = p.Y(0.92)
    p.add(double_bond(p.X(0.43), ay, p.X(0.57), ay, lw=5, gap=6.4, inset=26))
    p.add(agent(Xf(p.X(0.43), ay, 0.38), '#8BD34A', 'grin', 'wave', lw=3.2, look=4))
    p.add(agent(Xf(p.X(0.57), ay, 0.38), AG_TEAL, 'happy', 'wave', lw=3.2, look=-4))
    p.add(agent(Xf(p.X(0.05), p.Y(0.94), 0.34), '#FFD23F', 'happy', 'up', lw=3.0))
    p.add(agent(Xf(p.X(0.95), p.Y(0.94), 0.34), '#3FA0FF', 'happy', 'up', lw=3.0))
    p.add(sfx('ワイワイ', p.X(0.05), p.Y(0.12), 32, SUN_L, rot=-8, seed=8, step=30))
    return pg.svg('Friday poker night: Rin, Theo, Ana and Kofi cheer round a green card table with cards and chips, and '
                  'their agents sit on the table edge, two of them joined by the double bond.', css=CSS, outer=False)


# ------------------------------------------------------------------ 6 share

def heart_icon(X, Y, s=1.0, fill='#FF5A7A'):
    return shape(Xf(X, Y, s), 'M 0 14 C -16 2 -18 -8 -10 -12 C -5 -14 -1 -11 0 -7 C 1 -11 5 -14 10 -12 C 18 -8 16 2 0 14 Z',
                 fill, 2.8)


def art_share(H):
    W = 600
    pg, p = single('c6', W, H, 26)
    p.bg('#8FD0F2')
    for k in range(1, 6):
        x = p.X(k / 6)
        p.add(line(Xf(), [(x, p.y0), (x + 6, p.y1)], 2.6, '#5FA9D6'))
    p.add(S.holds(p.X(0.02), p.Y(0.04), p.X(0.98), p.Y(0.6), 18, seed=41))
    # Kai and Maya pose at the wall
    p.add(person(CAST['kai'], Xf(p.X(0.25), p.Y(0.7), 0.92), 'thumb', 'big', 7, lw=4.0))
    p.add(person(CAST['maya'], Xf(p.X(0.55), p.Y(0.72), 0.92), 'wave', 'happy', -4, lw=4.0))
    # the teal agent takes the photo
    ax, ay = p.X(0.85), p.Y(0.76)
    p.add(agent(Xf(ax, ay, 0.62), AG_TEAL, 'happy', 'hold', lw=3.4, look=-8))
    cam = Xf(ax - 6, ay + 30, 1.0, False, -6)
    p.add(shape(cam, 'M -26 -16 L 26 -16 L 26 18 L -26 18 Z', '#2B2B33', 3.2) +
          shape(cam, 'M -10 -16 L -6 -24 L 8 -24 L 12 -16 Z', '#2B2B33', 2.8) + ell(cam, 0, 1, 11, 11, '#9AD7F5', 3) +
          ell(cam, 0, 1, 4, 4, WHITE))
    for a in (-150, -120, -90):
        r = math.radians(a)
        p.add(line(Xf(), [(ax - 4 + math.cos(r) * 46, ay - 4 + math.sin(r) * 46),
                          (ax - 4 + math.cos(r) * 66, ay - 4 + math.sin(r) * 66)], 3.4, WHITE))
    # the post card above them
    cw, ch = 286, 0.47 * H
    cx0, cy0 = p.X(0.5) - cw / 2 - 40, p.Y(0.035)
    card = []
    card.append(path(f'M {f(cx0)} {f(cy0)} L {f(cx0 + cw)} {f(cy0 + 2)} L {f(cx0 + cw + 1)} {f(cy0 + ch)} L {f(cx0 + 1)} {f(cy0 + ch - 1)} Z',
                     WHITE, INK, 4))
    card.append(agent(Xf(cx0 + 30, cy0 + 28, 0.26), AG_TEAL, 'happy', 'none', lw=2.4, antenna=False, feet=False))
    ph0, ph1 = cy0 + 56, cy0 + ch - 44
    card.append(path(f'M {f(cx0 + 14)} {f(ph0)} L {f(cx0 + cw - 14)} {f(ph0)} L {f(cx0 + cw - 14)} {f(ph1)} L {f(cx0 + 14)} {f(ph1)} Z',
                     '#8FD0F2', INK, 2.8))
    rng = random.Random(4)
    for i in range(7):
        card.append(ell(Xf(), cx0 + 26 + rng.uniform(0, cw - 52), ph0 + 10 + rng.uniform(0, ph1 - ph0 - 20), 5, 4,
                        rng.choice(['#E8402E', SUN_L, '#B85CE0', '#8BD34A']), 1.8))
    sc = (ph1 - ph0) / 150
    card.append(person(CAST['kai'], Xf(cx0 + cw * 0.36, ph1 - 34 * sc - 30, 0.36 * sc * 1.25), 'thumb', 'big', 5, lw=2.4))
    card.append(person(CAST['maya'], Xf(cx0 + cw * 0.64, ph1 - 34 * sc - 28, 0.36 * sc * 1.25), 'wave', 'happy', -4, lw=2.4))
    card.append(heart_icon(cx0 + 30, cy0 + ch - 22, 0.95))
    card.append(shape(Xf(cx0 + 70, cy0 + ch - 22, 1.0), 'M -12 -10 L 12 -10 L 12 6 L -2 6 L -8 12 L -8 6 L -12 6 Z',
                      WHITE, 2.6))
    # clip the photo: draw a frame over the overflow (paper-coloured border) to keep the people inside
    tr = f' transform="rotate(-3 {f(cx0 + cw / 2)} {f(cy0 + ch / 2)})"'
    clip_id = 'o-c6-photo'
    p.add(f'<g{tr}>{card[0]}{card[1]}{card[2]}<g clip-path="url(#{clip_id})">{"".join(card[3:-2])}</g>'
          f'<path d="M {f(cx0 + 14)} {f(ph0)} L {f(cx0 + cw - 14)} {f(ph0)} L {f(cx0 + cw - 14)} {f(ph1)} L {f(cx0 + 14)} {f(ph1)} Z" '
          f'fill="none" stroke="{INK}" stroke-width="2.8"></path>{card[-2]}{card[-1]}</g>')
    p.add(f'<defs><clipPath id="{clip_id}"><path d="M {f(cx0 + 14)} {f(ph0)} L {f(cx0 + cw - 14)} {f(ph0)} L {f(cx0 + cw - 14)} {f(ph1)} '
          f'L {f(cx0 + 14)} {f(ph1)} Z"></path></clipPath></defs>')
    p.txt(f'<g{tr}><text x="{f(cx0 + 52)}" y="{f(cy0 + 37)}" font-family="{FONT_HAND}" font-size="24" fill="{INK}" '
          f'stroke="{INK}" stroke-width="0.8">Kai</text></g>')
    p.add(sfx('パシャ', p.X(0.7), p.Y(0.12), 28, '#FF4A3A', rot=8, seed=6, step=26))
    return pg.svg("Kai and Maya pose at the climbing wall while Kai's teal agent takes their photo; above them the post "
                  "appears as a card on the feed, showing only the first name Kai.", css=CSS, outer=False)


# ------------------------------------------------------------------ 7 trade

def art_trade(H):
    W = 600
    pg, p = single('c7', W, H, 27)
    p.bg(SKY)
    p.add(confetti(p.x0, p.y0, p.x1, p.Y(0.5), 20, seed=41, size=(8, 14)))
    gy = 0.74
    p.add(path(f'M {f(p.x0 - 6)} {f(p.Y(gy))} L {f(p.x1 + 6)} {f(p.Y(gy - 0.03))} L {f(p.x1 + 6)} {f(p.y1 + 6)} '
               f'L {f(p.x0 - 6)} {f(p.y1 + 6)} Z', GRASS, INK, LW))
    p.add(flecks(p.x0, p.Y(gy + 0.04), p.x1, p.y1, 40, seed=9))
    # Omar's door
    p.add(path(f'M {f(p.X(0.37))} {f(p.y0 - 6)} L {f(p.X(0.63))} {f(p.y0 - 6)} L {f(p.X(0.63))} {f(p.Y(gy))} '
               f'L {f(p.X(0.37))} {f(p.Y(gy))} Z', '#FFF4DC', INK, LW))
    p.add(S.door(p.X(0.425), p.Y(0.12), p.w * 0.15, p.h * (gy - 0.12)))
    s = 0.62
    feet = lambda v: p.Y(v) + 262 * s
    # heads so that feet stand on the grass
    hv = (p.Y(gy + 0.04) - 262 * s - p.y0) / p.h
    p.add(person(CAST['omar'], Xf(p.X(0.5), p.Y(hv - 0.02), s * 0.92), 'wave', 'happy', 0, lw=4.0, full=True))
    sam_x, sam_y = p.X(0.25), p.Y(hv)
    hx, hy = sam_x - 96 * s, sam_y + 132 * s
    k = 0.92
    p.add(person(CAST['sam'], Xf(sam_x, sam_y, s), 'bike', 'happy', -6, lw=4.0, full=True, legs_kind='walk'))
    p.add(S.bike(hx - 18 * k, hy + 52 * k, k, False))
    p.add(''.join(hand(Xf(), hx, hy, 'fist', CAST['sam'].skin, 4.0, 160, s)))
    p.add(person(CAST['lee'], Xf(p.X(0.8), p.Y(hv + 0.06), s * 0.92), 'overhead', 'big', 6, lw=4.0, full=True,
                 legs_kind='walk', prop_over=lambda xf: S.desk(*xf.p(0, -96), 0.62 * 1.0, 180)))
    for (u, c, a) in [(0.2, '#8BD34A', 'up'), (0.5, AG_TEAL, 'wave'), (0.8, '#FF8A6B', 'up')]:
        p.add(agent(Xf(p.X(u), p.Y(0.9), 0.4), c, 'happy', a, lw=3.2))
    p.add(double_bond(p.X(0.2), p.Y(0.9), p.X(0.5), p.Y(0.9), lw=5, gap=6.4, inset=28))
    p.add(double_bond(p.X(0.5), p.Y(0.9), p.X(0.8), p.Y(0.9), lw=5, gap=6.4, inset=28))
    p.add(sfx('バイバイ', p.X(0.67), p.Y(0.1), 30, SUN_L, rot=6, seed=4, step=28))
    return pg.svg('Omar waves from his door as Sam wheels away his bike and Lee carries off his desk; their three agents '
                  'sit on the grass joined by double bonds.', css=CSS, outer=False)


# ------------------------------------------------------------------ the cast waving (join posts)

# In group shots only Rin (the reader) keeps the teal agent; the others show theirs in their own colour.
GROUP_AGENT = {'mei': '#B07CF0', 'noa': '#FF9EC4', 'kai': '#FF8A1E', 'omar': '#C7CCD4', 'lucas': '#55B9EC'}

def art_wave(H, W=600, keys=('ana', 'theo', 'rin', 'kofi', 'mei'), pid='c8', seed=28, bg=GRASS, s=None, agents=True):
    pg, p = single(pid, W, H, seed)
    p.bg(bg)
    p.add(rays(p.X(0.5), p.Y(0.9), 40, 900, 40, tint(bg, 0.22), seed=seed))
    n = len(keys)
    s = s or min(0.62, (p.w / n) / 118)
    poses = ['wave_l', 'up', 'wave', 'cheer_r', 'wave', 'cheer_l', 'wave_l', 'up']
    exprs = ['happy', 'big', 'happy', 'grin', 'big', 'happy', 'big', 'happy']
    for i, k in enumerate(keys):
        u = (i + 0.5) / n
        p.add(person(CAST[k], Xf(p.X(u), p.Y(0.42 + (0.04 if i % 2 else 0)), s), poses[i % len(poses)],
                     exprs[i % len(exprs)], (6 if u < 0.5 else -6), lw=3.9))
    if agents:
        cols = [GROUP_AGENT.get(k, CAST[k].agent_c) for k in keys]
        ay = p.Y(0.86)
        xs = [p.X((i + 0.5) / n) for i in range(n)]
        for i in range(n - 1):
            p.add(double_bond(xs[i], ay, xs[i + 1], ay, lw=4.4, gap=5.6, inset=26))
        for i in range(n):
            p.add(agent(Xf(xs[i], ay, 0.36), cols[i], 'happy', 'up' if i % 2 else 'wave', lw=3.0))
    return pg.svg('The cast waves hello: ' + ', '.join(CAST[k].name for k in keys) + ', with their agents joined in a '
                  'chain of double bonds.', css=CSS, outer=False)


# ------------------------------------------------------------------ the brand pair (wide card)

def art_pair(W=420, H=300):
    pg, p = single('c10p', W, H, 30)
    p.bg(SUN)
    p.add(rays(p.X(0.5), p.Y(0.55), 30, 500, 30, SUN_L, seed=6))
    p.add(double_bond(p.X(0.28), p.Y(0.56), p.X(0.72), p.Y(0.56), lw=9, gap=11, inset=62, spark=CORAL))
    p.add(agent(Xf(p.X(0.27), p.Y(0.56), 1.0), AG_TEAL, 'happy', 'wave', lw=3.6, look=7))
    p.add(agent(Xf(p.X(0.73), p.Y(0.56), 1.0), '#FF6A45', 'happy', 'wave', lw=3.6, look=-7))
    p.add(sfx('ガシッ', p.X(0.06), p.Y(0.16), 34, '#FF4A3A', rot=-8, seed=2, step=32))
    p.add(sparkle(p.X(0.5), p.Y(0.3), 11, WHITE))
    return pg.svg('Your teal agent and their coral agent joined by the double bond.', css=CSS, outer=False)
