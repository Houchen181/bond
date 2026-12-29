"""Drawings for the Home page of version O: the hero comic page, the featured panel, the three steps and
the trust icons."""
import math

from olib import (INK, WHITE, PAPER, MAGENTA, SKY, SKY_L, SUN, SUN_L, GRASS, NAVY, TOMATO, PINK, CORAL, FONT_HAND,
                  FONT_SFX, Xf, f, tp, path, shape, ell, line, tube, text_lines, bubble, sfx, confetti, rays, sparkle,
                  marks, vstripes)
from ocast import CAST, AG_TEAL, person, agent, double_bond, tint
from opage import Page
import oscenes as S

LW = S.LW


def hero_page():
    pg = Page('hero', 540, 700, seed=7)
    m, g = 17, 12
    p1 = pg.panel([(m, m), (540 - m, m + 1), (540 - m - 1, 404), (m + 1, 400)])
    p2 = pg.panel([(m + 1, 412), (262, 416), (258, 700 - m), (m, 700 - m - 1)])
    p3 = pg.panel([(274, 416), (540 - m, 412), (540 - m + 1, 700 - m), (270, 700 - m)])

    # 1: everyone celebrates; your agent meets theirs
    p = p1
    p.bg(SKY)
    p.add(rays(p.X(0.5), p.Y(0.5), 60, 520, 36, '#47AEE6', seed=3))
    p.add(confetti(p.x0, p.y0, p.x1, p.y1, 46, seed=11, size=(7, 13)))
    p.add(person(CAST['theo'], Xf(p.X(0.17), p.Y(0.56), 0.7), 'cheer_l', 'big', 8, lw=LW))
    p.add(person(CAST['ana'], Xf(p.X(0.83), p.Y(0.57), 0.7), 'cheer_r', 'happy', -8, lw=LW))
    p.add(person(CAST['rin'], Xf(p.X(0.5), p.Y(0.44), 1.0), 'up', 'big', 0, lw=3.6))
    # agents meeting overhead with the double bond
    ax1, ax2, ay = p.X(0.31), p.X(0.69), p.Y(0.15)
    p.add(double_bond(ax1, ay, ax2, ay, lw=6, gap=8, inset=40, spark=CORAL))
    p.add(agent(Xf(ax1, ay, 0.56), '#8BD34A', 'happy', 'up', lw=3.0, look=6))
    p.add(agent(Xf(ax2, ay, 0.56), AG_TEAL, 'happy', 'up', lw=3.0, look=-6))
    p.add(sparkle(p.X(0.5), p.Y(0.05) + 2, 9, SUN_L), sparkle(p.X(0.44), p.Y(0.24), 6, WHITE),
          sparkle(p.X(0.56), p.Y(0.25), 7, SUN_L))
    p.add(agent(Xf(p.X(0.06), p.Y(0.9), 0.3), '#8BD34A', 'happy', 'none', lw=2.6), )
    p.add(sfx('ワイワイ', p.X(0.05), p.Y(0.36), 30, '#FF4A3A', rot=-10, seed=5, step=27))
    p.add(agent(Xf(p.X(0.95), p.Y(0.9), 0.3), '#FFD23F', 'happy', 'none', lw=2.6))

    # 2: the two agents shake on it
    p = p2
    p.bg(SUN)
    p.add(rays(p.X(0.5), p.Y(0.55), 30, 300, 26, SUN_L, seed=6))
    p.add(double_bond(p.X(0.28), p.Y(0.6), p.X(0.72), p.Y(0.6), lw=6, gap=8, inset=36, spark=CORAL))
    p.add(agent(Xf(p.X(0.27), p.Y(0.6), 0.62), AG_TEAL, 'happy', 'wave', lw=3.0, look=6))
    p.add(agent(Xf(p.X(0.73), p.Y(0.6), 0.62), '#8BD34A', 'grin', 'wave', lw=3.0, look=-6))
    p.add(sfx('ガシッ', p.X(0.18), p.Y(0.2), 30, '#FF4A3A', rot=-8, seed=2, step=28))
    p.add(marks(p.X(0.5), p.Y(0.42), 'ticks', 1.0))

    # 3: you say yes: a close-up of Rin's finger on Yes
    p = p3
    p.bg(MAGENTA)
    p.add(rays(p.X(0.5), p.Y(0.4), 30, 300, 26, '#E04E86', seed=9))
    cw, ch = 218, 126
    cx0, cy0 = p.x0 + 15, p.y0 + 30
    yx, yy = S.qcard(p, cx0, cy0, cw, ch, ['Go?'], fs=14, qfs=30, rot=-2.5, left=True)
    tipx, tipy = yx - 19, yy + 9
    sx_, sy_ = p.x0 - 6, p.y1 + 34
    L = math.hypot(tipx - sx_, tipy - sy_)
    ux, uy = (tipx - sx_) / L, (tipy - sy_) / L
    hx_, hy_ = tipx - ux * 23, tipy - uy * 23
    from ocast import hand, CAST as _C
    p.add(tube(Xf(), [(sx_, sy_), (hx_ - ux * 8, hy_ - uy * 8)], 30, '#FF6A45', LW))
    p.add(line(Xf(), [(hx_ - ux * 30 - uy * 15, hy_ - uy * 30 + ux * 15), (hx_ - ux * 30 + uy * 15, hy_ - uy * 30 - ux * 15)],
               LW * 0.8))
    p.add(''.join(hand(Xf(), hx_, hy_, 'point', _C['rin'].skin, LW, math.degrees(math.atan2(uy, ux)), 1.15)))
    p.add(sfx('ポチッ', yx + 34, yy + 44, 22, SUN_L, rot=-8, seed=3, step=21))
    p.add(marks(tipx + 6, tipy - 22, 'ticks', 0.7, color=WHITE))
    p.add(agent(Xf(p.X(0.8), p.Y(0.83), 0.44), AG_TEAL, 'happy', 'up', lw=2.9))
    p.add(marks(p.X(0.93), p.Y(0.64), 'heart', 0.7))
    return pg.svg('A comic page: Rin and her teal agent celebrate with Theo and Ana while their agents join with the '
                  'double bond; the two agents shake on it; Rin presses Yes on the one question her agent brings back.',
                  css='display:block;width:100%;height:auto')


def featured_panel():
    """Home's cases teaser: the poker night from the round page of the Cases slideshow."""
    import ocases
    return ocases.teaser_round()


def step_panel(k):
    pg = Page(f'step{k}', 380, 300, seed=10 + k, border=6.5, panel_lw=6)
    p = pg.panel([(14, 14), (366, 15), (365, 286), (15, 285)])
    if k == 1:
        p.bg(SKY)
        p.add(confetti(p.x0, p.y0, p.x1, p.y1, 24, seed=21))
        p.add(S.sofa(p.X(-0.05), p.Y(0.62), p.X(0.7), p.y1 + 10, GRASS))
        s = 0.8
        HX, HY = p.X(0.3), p.Y(0.46)
        p.add(person(CAST['rin'], Xf(HX, HY, s), 'phone_r', 'talk', 6, lw=LW,
                     prop=lambda xf: S.phone(xf.sub(36, 82, 0.95, False, -10))))
        p.add(agent(Xf(p.X(0.74), p.Y(0.72), 0.46), AG_TEAL, 'happy', 'up', lw=2.9, look=-6))
        # a picture bubble: cards and a question mark
        bx, by = p.X(0.7), p.Y(0.24)
        p.add(bubble(bx, by, 150, 92, (p.X(0.45), p.Y(0.42)), lw=3.0, seed=31))
        p.add(S.card(bx - 34, by - 2, -12, 'heart', 1.15), S.card(bx - 8, by - 4, 8, 'spade', 1.15))
        p.txt(f'<text x="{f(bx + 34)}" y="{f(by + 13)}" text-anchor="middle" font-family="{FONT_SFX}" font-size="34" '
              f'fill="{INK}">?</text>')
    elif k == 2:
        p.bg(SUN)
        p.add(rays(p.X(0.5), p.Y(0.6), 40, 360, 30, SUN_L, seed=22))
        p.add(sfx('ワイワイ', p.X(0.08), p.Y(0.14), 26, '#FF4A3A', rot=-8, seed=4, step=24))
        pos = [(0.22, 0.74, AG_TEAL, 'talk', 'side'), (0.52, 0.48, '#F25C8A', 'talk', 'wave'),
               (0.82, 0.72, '#3FA0FF', 'happy', 'side'), (0.78, 0.3, '#FFD23F', 'talk', 'side')]
        p.add(double_bond(p.X(0.22), p.Y(0.74), p.X(0.52), p.Y(0.48), lw=4.6, gap=6, inset=30, spark=CORAL))
        for (u, v, c, e, a) in pos:
            p.add(agent(Xf(p.X(u), p.Y(v), 0.48), c, e, a, lw=2.9, look=(5 if u < 0.5 else -5)))
        for (u, v, t) in [(0.1, 0.48, '?'), (0.68, 0.16, '!'), (0.93, 0.5, 'note')]:
            X, Y = p.X(u), p.Y(v)
            p.add(bubble(X, Y, 40, 36, None, lw=2.6, seed=int(u * 100)))
            if t == 'note':
                p.add(marks(X + 1, Y - 1, 'note', 0.62))
            else:
                p.txt(f'<text x="{f(X)}" y="{f(Y + 8)}" text-anchor="middle" font-family="{FONT_SFX}" font-size="21" '
                      f'fill="{INK}">{t}</text>')
    else:
        p.bg(MAGENTA)
        p.add(rays(p.X(0.4), p.Y(0.45), 40, 380, 30, '#E04E86', seed=23))
        cw, ch = 214, 112
        hx, hy = p.X(0.15), p.Y(0.52)
        cx0 = hx + 140 * 0.5 - 16
        cy0 = hy + 66 * 0.5 + 22 - ch
        S.qcard(p, cx0, cy0, cw, ch, ['Go?'], fs=14, qfs=28, rot=-1.5, left=True)
        p.add(person(CAST['rin'], Xf(hx, hy, 0.5), 'press_r', 'happy', 5, lw=LW))
        p.add(marks(hx - 4, hy - 50, 'excl', 0.8))
        p.add(sfx('ポチッ', cx0 + 30, hy + 74, 20, SUN_L, rot=-8, seed=3, step=19))
        p.add(double_bond(p.X(0.66), p.Y(0.84), p.X(0.86), p.Y(0.84), lw=4.4, gap=5.5, inset=22, spark=SUN_L))
        p.add(agent(Xf(p.X(0.66), p.Y(0.84), 0.36), AG_TEAL, 'happy', 'up', lw=2.8, look=4))
        p.add(agent(Xf(p.X(0.86), p.Y(0.84), 0.36), '#8BD34A', 'happy', 'up', lw=2.8, look=-4))
    labels = {1: 'Rin tells her teal agent what she is up for, holding her phone.',
              2: 'Agents chatter together; two of them join with the double bond.',
              3: 'Rin presses Yes on the question card; two agents join with the double bond.'}
    return pg.svg(labels[k], css='display:block;width:100%;height:auto', rounded=8)


def trust_icon(k):
    """Small marker drawings for the four trust lines."""
    W, H = 120, 104
    a = []
    c = [AG_TEAL, '#FF8A1E', '#3FA0FF', '#F25C8A'][k]
    if k == 0:   # nothing without your yes
        a.append(path('M 60 14 L 104 16 L 102 46 L 60 44 Z', CORAL, INK, 3))
        a.append(f'<text x="81" y="37" text-anchor="middle" font-family="{FONT_HAND}" font-size="16" fill="{INK}" '
                 f'stroke="{INK}" stroke-width="0.5">Yes</text>')
        a.append(agent(Xf(42, 64, 0.5), c, 'happy', 'hold', lw=2.8))
    elif k == 1:  # number never shown: a phone with a closed lock
        a.append(S.phone(Xf(84, 54, 0.95, False, 8), '#E6EEF8'))
        a.append(shape(Xf(84, 54, 0.95, False, 8), 'M -7 -2 L 7 -2 L 7 12 L -7 12 Z', SUN_L, 2.4))
        a.append(path(tp('M -4 -2 L -4 -8 Q 0 -14 4 -8 L 4 -2', Xf(84, 54, 0.95, False, 8)), 'none', INK, 2.4))
        a.append(agent(Xf(38, 66, 0.48), c, 'smile', 'side', lw=2.8))
    elif k == 2:  # one phone number, one agent
        a.append(S.phone(Xf(76, 56, 1.05, False, -6), '#E6F6EE'))
        a.append(agent(Xf(76, 54, 0.3), AG_TEAL, 'happy', 'up', lw=2.4, antenna=False, feet=False))
        a.append(f'<text x="22" y="46" text-anchor="middle" font-family="{FONT_SFX}" font-size="30" fill="{SUN_L}" '
                 f'stroke="{INK}" stroke-width="5" paint-order="stroke" stroke-linejoin="round">1</text>')
    else:  # pause or delete any time
        a.append(path('M 72 20 L 106 20 L 106 54 L 72 54 Z', WHITE, INK, 3))
        a.append(path('M 82 28 L 82 46 M 96 28 L 96 46', 'none', INK, 5))
        a.append(agent(Xf(40, 64, 0.48), c, 'content', 'side', lw=2.8))
        a.append(marks(64, 82, 'zzz', 0.6))
    return (f'<svg viewBox="0 0 {W} {H}" aria-hidden="true" style="display:block;width:96px;height:auto;flex:none">'
            f'<g filter="url(#o-rough)">{"".join(a)}</g></svg>')


def mini_agent(color, expr='happy', arms='side', size=34):
    return (f'<svg viewBox="-60 -90 120 150" aria-hidden="true" style="display:block;width:{size}px;height:auto;flex:none">'
            f'{agent(Xf(0, 0, 1), color, expr, arms, lw=6)}</svg>')
