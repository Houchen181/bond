"""Version O, Cases page: six comic pages that each have their own layout, colour world and camera.

Built only on top of the shared drawing modules (olib, ocast, opage, oscenes), which stay untouched.
Every page is 600 x 800 units so the slide stage keeps the same size.

    1 Poker night        three panels over a round bird's-eye table, a small round gag   warm lamp, night room
    2 Watch party        one dark full-page splash lit by the screen, tilted insets      screen glow
    3 Language exchange  a column of three panels beside one tall over-the-shoulder panel bright cafe
    4 Climbing partner   a page cut by a diagonal gutter, low angle up the wall          daylight, many holds
    5 Moving out         a four-panel strip read top to bottom, round gag sticker        sunny street
    6 New in town        tilted scrapbook panels on a dusk background, table in perspective  evening glow
"""
import math
import random

from olib import (INK, WHITE, PAPER, MAGENTA, SKY, SKY_L, SUN, SUN_L, GRASS, NAVY, TOMATO, PINK, CORAL, CREAM,
                  FONT_HAND, FONT_SFX, Xf, f, tp, path, shape, ell, circ, line, tube, catmull, text_lines, bubble,
                  sfx, confetti, flecks, vstripes, rays, sparkle, marks)
from ocast import (CAST, AG_TEAL, TORSO, person, agent, double_bond, tint, hand, hair_parts)
from opage import Page
import oscenes as S

LW = 3.8
ALW = 3.2


# ------------------------------------------------------------------ geometry helpers

def circle_pts(cx, cy, r, n=80):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def rrect(cx, cy, w, h, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    pts = []
    for (x, y) in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    return pts


def ring(p, width=18, color='#FFFFFF'):
    """white gutter round an inset panel"""
    d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in p.poly) + ' Z'
    p.pre.append(f'<path d="{d}" fill="{color}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"></path>')


def badge(p, k, X, Y, r=13.5):
    """beat number, matching the numbered beats in the text column"""
    p.txt(f'<circle cx="{f(X)}" cy="{f(Y)}" r="{f(r)}" fill="#FFFFFF" stroke="{INK}" stroke-width="3.2"></circle>'
          f'<text x="{f(X)}" y="{f(Y + 5.6)}" text-anchor="middle" font-family="{FONT_SFX}" font-size="16" '
          f'fill="{INK}">{k}</text>')


def say(p, X, Y, w, h, tail, lines, fs=14, seed=1, lw=3.0, kind='round'):
    p.add(bubble(X, Y, w, h, tail, lw=lw, seed=seed, kind=kind))
    p.txt(text_lines(X, Y, lines, fs))


def caption(p, x, y, lines, fs=15, rot=-2.0, fill='#FFF27A', w=None):
    w = w or (max(len(t) for t in lines) * fs * 0.56 + 26)
    h = len(lines) * fs * 1.2 + 14
    S.caption(p, x, y, w, h, lines, fs=fs, fill=fill, rot=rot)


def page_caption(pg, x, y, text, fs=15, rot=-2.0):
    """a yellow narration box sitting on the page itself (outside the panels)"""
    w = len(text) * fs * 0.56 + 26
    h = fs * 1.2 + 14
    cx, cy = x + w / 2, y + h / 2
    d = f'M {f(x)} {f(y + 2)} L {f(x + w - 1)} {f(y)} L {f(x + w)} {f(y + h - 1)} L {f(x + 1)} {f(y + h)} Z'
    pg.over.append(f'<g transform="rotate({f(rot)} {f(cx)} {f(cy)})">{path(d, "#FFF27A", INK, 3.0)}</g>')
    pg.over_text.append(text_lines(cx, cy, [text], fs, rot=rot))


def poke(p, tip, start, sleeve, skin, s=1.0, lw=LW):
    """an arm coming in from outside the panel, finger on a button"""
    tx, ty = tip
    sx, sy = start
    L = math.hypot(tx - sx, ty - sy)
    ux, uy = (tx - sx) / L, (ty - sy) / L
    hx, hy = tx - ux * 24 * s, ty - uy * 24 * s
    p.add(tube(Xf(), [(sx, sy), (hx - ux * 8 * s, hy - uy * 8 * s)], 28 * s, sleeve, lw))
    p.add(''.join(hand(Xf(), hx, hy, 'point', skin, lw, math.degrees(math.atan2(uy, ux)), s)))


def phone_q(p, x0, y0, w, h, lines, fs=13.0, rot=0.0, body='#2B2B33', yes='Yes'):
    """A phone showing the question, with Yes and Not this time stacked. Returns the Yes button's left-centre."""
    out, txt = [], []
    r = 16
    out.append(path(f'M {f(x0 + r)} {f(y0)} L {f(x0 + w - r)} {f(y0)} Q {f(x0 + w)} {f(y0)} {f(x0 + w)} {f(y0 + r)} '
                    f'L {f(x0 + w)} {f(y0 + h - r)} Q {f(x0 + w)} {f(y0 + h)} {f(x0 + w - r)} {f(y0 + h)} L {f(x0 + r)} {f(y0 + h)} '
                    f'Q {f(x0)} {f(y0 + h)} {f(x0)} {f(y0 + h - r)} L {f(x0)} {f(y0 + r)} Q {f(x0)} {f(y0)} {f(x0 + r)} {f(y0)} Z',
                    body, INK, 3.6))
    sx0, sx1, sy0, sy1 = x0 + 9, x0 + w - 9, y0 + 20, y0 + h - 18
    out.append(path(f'M {f(sx0)} {f(sy0)} L {f(sx1)} {f(sy0)} L {f(sx1)} {f(sy1)} L {f(sx0)} {f(sy1)} Z', WHITE, INK, 2.2))
    out.append(line(Xf(), [(x0 + w / 2 - 14, y0 + 10), (x0 + w / 2 + 14, y0 + 10)], 3, '#55555F'))
    bh = 24
    no_cy = sy1 - 10 - bh / 2
    yes_cy = no_cy - bh - 8
    bw = sx1 - sx0 - 16
    out.append(path(f'M {f(sx0 + 8)} {f(yes_cy - bh / 2)} L {f(sx0 + 8 + bw)} {f(yes_cy - bh / 2)} L {f(sx0 + 8 + bw)} '
                    f'{f(yes_cy + bh / 2)} L {f(sx0 + 8)} {f(yes_cy + bh / 2)} Z', CORAL, INK, 2.8))
    out.append(path(f'M {f(sx0 + 8)} {f(no_cy - bh / 2)} L {f(sx0 + 8 + bw)} {f(no_cy - bh / 2)} L {f(sx0 + 8 + bw)} '
                    f'{f(no_cy + bh / 2)} L {f(sx0 + 8)} {f(no_cy + bh / 2)} Z', WHITE, INK, 2.8))
    out.append(agent(Xf(sx0 + 15, sy0 + 15, 0.15), AG_TEAL, 'happy', 'none', lw=1.6, antenna=False, feet=False))
    qy = (sy0 + 30 + yes_cy - bh / 2 - 6) / 2
    txt.append(text_lines((sx0 + sx1) / 2, qy, lines, fs, bold=0.4))
    txt.append(text_lines((sx0 + sx1) / 2, yes_cy, [yes], fs + 1.5, bold=0.8))
    txt.append(text_lines((sx0 + sx1) / 2, no_cy, ['Not this time'], fs - 0.5, bold=0.4))
    cx, cy = x0 + w / 2, y0 + h / 2
    tr = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ''
    p.add(f'<g{tr}>{"".join(out)}</g>')
    p.txt(f'<g{tr}>{"".join(txt)}</g>')
    # (approximately) where the Yes button's left part is after the rotation
    a = math.radians(rot)
    bx, by = sx0 + 22 - cx, yes_cy - cy
    return (cx + bx * math.cos(a) - by * math.sin(a), cy + bx * math.sin(a) + by * math.cos(a))


SKULL = ('M -49 -14 C -50 -52 -26 -66 0 -66 C 26 -66 50 -52 49 -14 C 49 16 34 42 0 46 C -34 42 -49 16 -49 -14 Z')


def back_view(key, xf, lw=LW, arms=None, hands_kind='fist', arms_over=False):
    """A cast member seen from behind (over-the-shoulder and high-angle shots)."""
    c = CAST[key]
    out = []
    sleeve = c.top_c if c.sleeve != 'none' else c.skin
    arm_parts = []
    if arms:
        for pts in arms:
            if c.sleeve == 'short':
                arm_parts.append(tube(xf, pts, 20, c.skin, lw))
                (x0, y0), (x1, y1) = pts[0], pts[1]
                arm_parts.append(tube(xf, [pts[0], (x0 + (x1 - x0) * 0.6, y0 + (y1 - y0) * 0.6)], 26, c.top_c, lw))
            else:
                arm_parts.append(tube(xf, pts, 22, sleeve, lw))
            (ex, ey), (hx, hy) = pts[-2], pts[-1]
            arm_parts += hand(xf, hx, hy, hands_kind, c.skin, lw, math.degrees(math.atan2(hy - ey, hx - ex)))
    out.append(shape(xf, 'M -12 34 L -12 62 L 12 62 L 12 34 Z', c.skin, lw))
    if c.top == 'tank':
        out.append(shape(xf, TORSO, c.skin, lw))
        out.append(shape(xf, 'M -30 64 L -20 60 C -10 76 10 76 20 60 L 30 64 C 40 80 44 90 44 100 L 44 176 L -44 176 '
                             'L -44 100 C -44 90 -40 80 -30 64 Z', c.top_c, lw))
    else:
        out.append(shape(xf, TORSO, c.top_c, lw))
    if c.top == 'hoodie':
        out.append(shape(xf, 'M -34 62 C -30 50 30 50 34 62 C 32 98 -32 98 -34 62 Z', c.top_c, lw))
    if not arms_over:
        out += arm_parts
    out.append(shape(xf, 'M -42 -6 C -58 -12 -62 20 -42 22 Z', c.skin, lw))
    out.append(shape(xf, 'M 42 -6 C 58 -12 62 20 42 22 Z', c.skin, lw))
    out.append(shape(xf, SKULL, c.hair_c, lw))
    back, front = hair_parts(c, xf, lw)
    if c.hair == 'ponytail':
        out.append(shape(xf, 'M -50 -14 C -52 -54 -28 -70 0 -70 C 28 -70 52 -54 50 -14 C 40 0 -40 0 -50 -14 Z', c.hair_c, lw))
        out.append(shape(xf, 'M -13 -40 C -22 20 -16 74 0 116 C 16 74 22 20 13 -40 Z', c.hair_c, lw))
        out.append(ell(xf, 0, -40, 9, 8, c.acc_c or CORAL, lw * 0.8))
    else:
        out += back
    sheen = '#6E6E6E' if c.hair_c in ('#1E1D22', '#1F1C1C') else tint(c.hair_c, 0.35)
    out.append(path(tp('M -30 -48 C -18 -58 12 -60 28 -52', xf), 'none', sheen, lw * 1.3))
    if arms_over:
        out += arm_parts
    return ''.join(out)


def new_page(n, paper=PAPER, seed=1):
    return Page(f'k{n}', 600, 800, seed=seed, paper=paper)


# ------------------------------------------------------------------ 1 Poker night: round table from above

NIGHT = '#2C1B30'
LAMP = '#FFC24A'


def round_table(p, cx, cy):
    """The poker night from above: a round table under the lamp, Theo and Rin leaning in on the far side,
    Ana and Kofi seen from behind on the near side, the agents on the felt."""
    p.bg('#3A2230')
    p.add(f'<ellipse cx="{f(cx)}" cy="{f(cy + 4)}" rx="215" ry="205" fill="#4A2C3A"></ellipse>')
    # far side: Theo and Rin lean in, faces up to the lamp
    p.add(person(CAST['theo'], Xf(cx - 70, cy - 150, 0.58), 'up', 'big', 4, lw=LW))
    p.add(person(CAST['rin'], Xf(cx + 72, cy - 146, 0.58), 'pump', 'happy', -4, lw=LW))
    # the table
    p.add(ell(Xf(), cx, cy + 22, 196, 142, '#8A4B2A', LW))
    p.add(ell(Xf(), cx, cy + 16, 180, 128, '#2FA35B', LW))
    p.add(f'<ellipse cx="{f(cx)}" cy="{f(cy + 10)}" rx="120" ry="84" fill="{LAMP}" opacity="0.22"></ellipse>')
    for (x, y, r_, s_) in [(-70, -30, -16, 'heart'), (-48, -34, 8, 'spade'), (60, -40, 14, 'back'), (82, -36, 24, 'back'),
                           (-10, 70, -8, 'heart'), (14, 72, 10, 'spade')]:
        p.add(S.card(cx + x, cy + y, r_, s_, 1.1))
    p.add(S.chips(cx - 120, cy + 40, 4, '#E8402E', 1.1), S.chips(cx + 124, cy + 30, 5, '#2E6FD0', 1.1),
          S.chips(cx - 96, cy + 70, 2, WHITE, 1.1), S.chips(cx + 100, cy + 76, 3, SUN, 1.1))
    # the agents on the felt, two of them bonded
    p.add(double_bond(cx - 40, cy + 8, cx + 40, cy + 8, lw=4.4, gap=5.5, inset=22, spark=LAMP))
    p.add(agent(Xf(cx - 40, cy + 8, 0.36), '#8BD34A', 'grin', 'up', lw=ALW, look=5))
    p.add(agent(Xf(cx + 40, cy + 8, 0.36), AG_TEAL, 'happy', 'up', lw=ALW, look=-5))
    p.add(agent(Xf(cx - 150, cy - 10, 0.26), '#FFD23F', 'happy', 'wave', lw=2.8))
    p.add(agent(Xf(cx + 152, cy - 14, 0.26), '#3FA0FF', 'happy', 'wave', lw=2.8))
    # near side: Ana and Kofi from behind, reaching for the cards
    p.add(back_view('ana', Xf(cx - 96, cy + 150, 0.74), arms_over=True,
                    arms=[[(-44, 74), (-74, 14), (-58, -58)], [(44, 74), (70, 12), (52, -62)]]))
    p.add(back_view('kofi', Xf(cx + 98, cy + 152, 0.74), arms_over=True,
                    arms=[[(-44, 74), (-72, 12), (-54, -60)], [(44, 74), (74, 16), (60, -56)]]))


def page_poker():
    pg = new_page(1, seed=11)
    cx, cy, R = 300, 528, 226
    p1 = pg.panel([(17, 17), (196, 18), (195, 318), (18, 316)])
    p2 = pg.panel([(208, 17), (392, 18), (391, 316), (209, 318)])
    p3 = pg.panel([(404, 18), (583, 17), (582, 318), (405, 316)])
    p4 = pg.panel(circle_pts(cx, cy, R))
    ring(p4, 20)
    g = pg.panel(circle_pts(522, 724, 56, 48))
    ring(g, 18)

    # 1 You ask: close on Rin under the lamp
    p = p1
    p.bg(NIGHT)
    p.add(circ(p.X(0.5), p.Y(0.6), 95, LAMP, extra=' opacity="0.28"'), circ(p.X(0.5), p.Y(0.6), 58, LAMP, extra=' opacity="0.3"'))
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=3, color='#3A2440', gap=18))
    p.add(person(CAST['rin'], Xf(p.X(0.47), p.Y(0.64), 0.84), 'phone_r', 'talk', 7, lw=LW,
                 prop=lambda xf: S.phone(xf.sub(36, 82, 0.95, False, -10))))
    p.add(agent(Xf(p.X(0.86), p.Y(0.93), 0.3), AG_TEAL, 'happy', 'up', lw=2.8, look=-6))
    say(p, p.X(0.5), p.Y(0.2), 160, 100, (p.X(0.5), p.Y(0.42)), ['Need two more', 'for poker on', 'Friday!'], 15, seed=3)
    badge(p, 1, p.x0 + 20, p.y0 + 20)

    # 2 Agents talk: chatter in the warm light
    p = p2
    p.bg('#F2A23A')
    p.add(rays(p.X(0.5), p.Y(0.7), 40, 330, 30, '#F8C063', seed=5))
    p.add(sfx('ワイワイ', p.X(0.34), p.Y(0.1), 21, '#FF4A3A', rot=-8, seed=1, step=19))
    p.add(double_bond(p.X(0.24), p.Y(0.8), p.X(0.76), p.Y(0.6), lw=4.6, gap=6, inset=30, spark=WHITE))
    p.add(agent(Xf(p.X(0.24), p.Y(0.8), 0.42), AG_TEAL, 'talk', 'side', lw=ALW, look=5))
    p.add(agent(Xf(p.X(0.76), p.Y(0.6), 0.42), '#8BD34A', 'happy', 'wave', lw=ALW, look=-5))
    p.add(agent(Xf(p.X(0.78), p.Y(0.9), 0.3), '#FFD23F', 'talk', 'side', lw=2.8, look=-4))
    say(p, p.X(0.37), p.Y(0.52), 118, 46, (p.X(0.26), p.Y(0.68)), ['Poker', 'Friday night?'], 12.5, seed=7, lw=2.7)
    say(p, p.X(0.62), p.Y(0.27), 108, 46, (p.X(0.74), p.Y(0.46)), ['Two seats', 'open!'], 12.5, seed=8, lw=2.7)
    badge(p, 2, p.x0 + 20, p.y0 + 20)

    # 3 You say yes: the phone glows in the dark
    p = p3
    p.bg('#241838')
    for k in range(6):
        a = math.radians(-60 + k * 24)
        p.add(line(Xf(), [(p.X(0.5) + math.cos(a) * 90, p.Y(0.45) + math.sin(a) * 120),
                          (p.X(0.5) + math.cos(a) * 112, p.Y(0.45) + math.sin(a) * 146)], 3, LAMP))
    yx, yy = phone_q(p, p.X(0.14), p.Y(0.1), 128, 236, ["Theo's place,", 'Friday 8:30,', 'ten minutes', 'away. Ana\'s', 'coming too. Go?'],
                     fs=12, rot=4)
    poke(p, (yx - 4, yy + 4), (p.x0 - 20, p.y1 + 30), CORAL, CAST['rin'].skin, 0.9)
    p.add(sfx('ポチッ', p.X(0.62), p.Y(0.86), 17, LAMP, rot=-8, seed=2, step=16))
    badge(p, 3, p.x0 + 20, p.y0 + 20)

    # 4 Then: the table from above, under the lamp
    p = p4
    round_table(p, cx, cy)
    badge(p, 4, cx - 168, cy - 120)
    page_caption(pg, 24, 742, 'Friday, 8:30.')

    # gag: the last chip is a pillow
    p = g
    p.bg('#1B1F4A')
    p.add(circ(p.X(0.74), p.Y(0.26), 9, SUN_L, 2.2))
    p.add(S.chips(p.X(0.42), p.Y(0.86), 3, '#E8402E', 0.9))
    p.add(agent(Xf(p.X(0.44), p.Y(0.6), 0.3), AG_TEAL, 'sleep', 'none', lw=2.6, feet=False))
    p.add(marks(p.X(0.6), p.Y(0.42), 'zzz', 0.55))
    return pg.svg('Case 1, Poker night, as a comic page: Rin asks her teal agent for two more players under the lamp; '
                  'the agents chatter; she presses Yes on her glowing phone; then the poker table seen from above with '
                  'Theo, Rin, Ana and Kofi round it; her agent falls asleep on a chip.', css='display:block;width:100%;height:auto')


# ------------------------------------------------------------------ 2 Watch party: dark splash lit by the screen

ROOM = '#171A40'
GLOW = '#8FEAFF'


def page_watch():
    pg = new_page(2, seed=12)
    sp = pg.panel([(17, 17), (583, 18), (582, 783), (18, 782)])
    i1 = pg.panel(rrect(158, 146, 272, 226, -3))
    i2 = pg.panel(rrect(446, 138, 238, 212, 3.2))
    i3 = pg.panel(rrect(300, 352, 380, 150, -1.6))
    gg = pg.panel(rrect(500, 718, 140, 108, 4))
    for q in (i1, i2, i3, gg):
        ring(q, 18)

    # 4 Then (the splash): five friends on the sofa, faces lit by the screen
    p = sp
    p.bg(ROOM)
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=2, color='#20255A', gap=15))
    p.add(f'<path d="M {f(p.X(0.02))} {f(p.y1 + 8)} L {f(p.X(0.24))} {f(p.Y(0.36))} L {f(p.X(0.76))} {f(p.Y(0.36))} '
          f'L {f(p.X(0.98))} {f(p.y1 + 8)} Z" fill="{GLOW}" opacity="0.16"></path>')
    p.add(f'<path d="M {f(p.X(0.16))} {f(p.y1 + 8)} L {f(p.X(0.34))} {f(p.Y(0.46))} L {f(p.X(0.66))} {f(p.Y(0.46))} '
          f'L {f(p.X(0.84))} {f(p.y1 + 8)} Z" fill="{GLOW}" opacity="0.14"></path>')
    p.add(S.sofa(p.X(0.0), p.Y(0.58), p.X(1.0), p.y1 + 10, '#3E2672'))
    s = 0.7
    hy = 0.66
    p.add(person(CAST['x_afro'], Xf(p.X(0.1), p.Y(hy + 0.03), s * 0.92), 'down', 'o', 5, lw=LW))
    p.add(person(CAST['jo'], Xf(p.X(0.3), p.Y(hy), s), 'point', 'big', 4, lw=LW))
    p.add(person(CAST['mei'], Xf(p.X(0.5), p.Y(hy - 0.02), s * 1.05), 'up', 'big', 0, lw=LW))
    p.add(person(CAST['kim'], Xf(p.X(0.7), p.Y(hy), s), 'hold', 'happy', -4, lw=LW,
                 prop=lambda xf: S.popcorn(*xf.p(0, 112), xf.s * 1.3)))
    p.add(person(CAST['x_buzz'], Xf(p.X(0.9), p.Y(hy + 0.03), s * 0.92), 'down', 'wow', -5, lw=LW))
    # popcorn in the air and a cool rim of light
    rng = random.Random(4)
    for _ in range(9):
        p.add(ell(Xf(), p.X(rng.uniform(0.55, 0.85)), p.Y(rng.uniform(0.5, 0.6)), 6, 5, '#FFF4C8', 2.2))
    for u in (0.3, 0.5, 0.7):
        p.add(line(Xf(), [(p.X(u) - 30, p.Y(hy - 0.1)), (p.X(u) - 40, p.Y(hy - 0.13))], 3, GLOW))
    p.add(double_bond(p.X(0.08), p.Y(0.9), p.X(0.2), p.Y(0.9), lw=4.2, gap=5.2, inset=17, spark=GLOW))
    p.add(agent(Xf(p.X(0.08), p.Y(0.9), 0.3), '#FF8A1E', 'happy', 'up', lw=ALW))
    p.add(agent(Xf(p.X(0.2), p.Y(0.9), 0.3), AG_TEAL, 'happy', 'up', lw=ALW))
    p.add(sfx('ドキドキ', p.X(0.64), p.Y(0.565), 24, '#FF6FA8', rot=-6, seed=4, step=22))
    caption(p, p.X(0.03), p.Y(0.955), ['Saturday, 7:00.'], fs=15)
    badge(p, 4, p.X(0.04) + 4, p.Y(0.5))

    # 1 You ask (daylight, before the party)
    p = i1
    p.bg(SKY)
    p.add(confetti(p.x0, p.y0, p.x1, p.y1, 14, seed=3))
    p.add(S.sofa(p.X(-0.1), p.Y(0.64), p.X(0.66), p.y1 + 10, SUN))
    p.add(person(CAST['mei'], Xf(p.X(0.3), p.Y(0.56), 0.66), 'phone_r', 'talk', 6, lw=LW,
                 prop=lambda xf: S.phone(xf.sub(36, 82, 0.95, False, -10))))
    say(p, p.X(0.71), p.Y(0.3), 140, 92, (p.X(0.45), p.Y(0.46)), ['Anyone near me', 'watching the', 'new season?'], 13.5, seed=5)
    p.add(agent(Xf(p.X(0.82), p.Y(0.82), 0.28), AG_TEAL, 'happy', 'up', lw=2.8))
    badge(p, 1, p.x0 + 24, p.y0 + 26)

    # 2 Agents talk
    p = i2
    p.bg(MAGENTA)
    p.add(rays(p.X(0.5), p.Y(0.6), 30, 300, 26, '#E04E86', seed=6))
    p.add(double_bond(p.X(0.22), p.Y(0.78), p.X(0.76), p.Y(0.6), lw=4.4, gap=5.6, inset=26, spark=SUN_L))
    p.add(agent(Xf(p.X(0.22), p.Y(0.78), 0.36), AG_TEAL, 'talk', 'side', lw=ALW, look=5))
    p.add(agent(Xf(p.X(0.76), p.Y(0.6), 0.36), '#FF8A1E', 'happy', 'wave', lw=ALW, look=-5))
    p.add(agent(Xf(p.X(0.56), p.Y(0.9), 0.26), '#F25C8A', 'talk', 'side', lw=2.6))
    say(p, p.X(0.38), p.Y(0.48), 112, 44, (p.X(0.25), p.Y(0.66)), ["Mine's", 'caught up!'], 12.5, seed=9, lw=2.6)
    say(p, p.X(0.6), p.Y(0.2), 132, 44, (p.X(0.72), p.Y(0.46)), ["Jo's hosting,", 'has a projector!'], 12.5, seed=10, lw=2.6)
    badge(p, 2, p.x0 + 22, p.y0 + 22)

    # 3 You say yes
    p = i3
    p.bg(SUN)
    p.add(rays(p.X(0.4), p.Y(0.5), 40, 400, 30, SUN_L, seed=7))
    yx, yy = S.qcard(p, p.X(0.2), p.Y(0.17), 250, 98, ["Finale party Saturday at 7 at", "Jo's, fifteen minutes away.",
                                                          'Three others are going. Go?'], fs=12, rot=-1, left=True)
    p.add(person(CAST['mei'], Xf(p.X(0.09), p.Y(0.52), 0.42), 'press_r', 'happy', 5, lw=3.4))
    p.add(agent(Xf(p.X(0.92), p.Y(0.6), 0.32), AG_TEAL, 'happy', 'up', lw=2.8))
    p.add(marks(p.X(0.92), p.Y(0.6) - 34, 'heart', 0.6))
    badge(p, 3, p.x0 + 22, p.y0 + 22)

    # gag: the agents can't take the finale
    p = gg
    p.bg('#F59AB5')
    p.add(agent(Xf(p.X(0.36), p.Y(0.62), 0.32), AG_TEAL, 'cry', 'side', lw=2.8, look=4))
    p.add(agent(Xf(p.X(0.66), p.Y(0.62), 0.32), '#FF8A1E', 'cry', 'side', lw=2.8, look=-4))
    p.add(sfx('ジーン', p.X(0.12), p.Y(0.24), 15, WHITE, rot=-6, seed=3, step=15))
    return pg.svg('Case 2, Finale watch party, as a comic page: Mei asks in the daytime; the agents talk; she presses '
                  'Yes; then a dark room lit only by the screen, five friends on the sofa; the agents weep at the finale.',
                  css='display:block;width:100%;height:auto')


# ------------------------------------------------------------------ 3 Language exchange: tall over-the-shoulder cafe

CAFE = '#FFF1D6'
LATTE = '#E9C9A0'
MINT = '#9FDCC8'


def page_language():
    pg = new_page(3, seed=13)
    p1 = pg.panel([(17, 17), (231, 18), (230, 266), (18, 265)])
    p2 = pg.panel([(18, 278), (230, 277), (231, 520), (17, 521)])
    p3 = pg.panel([(17, 533), (231, 532), (230, 783), (18, 782)])
    p4 = pg.panel([(243, 17), (583, 18), (582, 783), (244, 782)])
    gg = pg.panel(rrect(512, 712, 118, 104, -3))
    ring(gg, 18)

    # 1 You ask: close on Lucas
    p = p1
    p.bg(MINT)
    p.add(S.frame(p.X(0.08), p.Y(0.5), 36, 46, MAGENTA, CAFE))
    p.txt(f'<text x="{f(p.X(0.08) + 18)}" y="{f(p.Y(0.5) + 30)}" text-anchor="middle" font-family="{FONT_SFX}" '
          f'font-size="16" fill="{INK}">あ</text>')
    p.add(person(CAST['lucas'], Xf(p.X(0.6), p.Y(0.73), 0.98), 'down', 'talk', -5, lw=LW))
    say(p, p.X(0.5), p.Y(0.2), 170, 84, (p.X(0.6), p.Y(0.42)), ['I want to', 'practise Japanese!'], 14, seed=11)
    badge(p, 1, p.x0 + 20, p.y0 + 20)

    # 2 Agents talk, fluently
    p = p2
    p.bg(LATTE)
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=5, color='#E0BC8C', gap=20))
    p.add(sfx('ペラペラ', p.X(0.32), p.Y(0.1), 17, '#E8402E', rot=-6, seed=3, step=16))
    p.add(double_bond(p.X(0.25), p.Y(0.82), p.X(0.75), p.Y(0.6), lw=4.4, gap=5.6, inset=28, spark=CORAL))
    p.add(agent(Xf(p.X(0.25), p.Y(0.82), 0.4), AG_TEAL, 'talk', 'side', lw=ALW, look=5))
    p.add(agent(Xf(p.X(0.75), p.Y(0.6), 0.4), '#55B9EC', 'happy', 'wave', lw=ALW, look=-5))
    say(p, p.X(0.42), p.Y(0.55), 140, 44, (p.X(0.28), p.Y(0.7)), ['Japanese practice,', 'offers English!'], 12, seed=12,
        lw=2.6)
    say(p, p.X(0.5), p.Y(0.27), 124, 44, (p.X(0.72), p.Y(0.46)), ['Ken: a native', 'speaker!'], 12, seed=13, lw=2.6)
    badge(p, 2, p.x0 + 20, p.y0 + 20)

    # 3 You say yes: the phone in the sun
    p = p3
    p.bg(SUN_L)
    p.add(rays(p.X(0.5), p.Y(0.45), 30, 300, 24, '#FFE896', seed=8))
    yx, yy = phone_q(p, p.X(0.2), p.Y(0.06), 132, 222, ['Ken, Thursday', 'evenings, a café', 'halfway between', 'you. Half an hour',
                                                            'in each language.', 'Go?'], fs=11.5, rot=-3)
    poke(p, (yx - 4, yy + 4), (p.x1 + 24, p.y1 + 30), CAST['lucas'].skin, CAST['lucas'].skin, 0.9)
    p.add(sfx('ポチッ', p.X(0.06), p.Y(0.9), 16, CORAL, rot=-6, seed=4, step=15))
    badge(p, 3, p.x0 + 20, p.y0 + 20)

    # 4 Then: over Lucas's shoulder, Ken across the table, the cafe window behind
    p = p4
    p.bg(CAFE)
    wx0, wy0, wx1, wy1 = p.X(0.08), p.Y(0.06), p.X(0.92), p.Y(0.38)
    p.add(path(f'M {f(wx0)} {f(wy0)} L {f(wx1)} {f(wy0)} L {f(wx1)} {f(wy1)} L {f(wx0)} {f(wy1)} Z', '#9AD7F5', INK, LW))
    for k in range(1, 3):
        x = wx0 + (wx1 - wx0) * k / 3
        p.add(line(Xf(), [(x, wy0), (x, wy1)], 3.4))
    p.add(line(Xf(), [(wx0, (wy0 + wy1) / 2), (wx1, (wy0 + wy1) / 2)], 3.4))
    for k in range(5):
        a = math.radians(30 + k * 7)
        p.add(line(Xf(), [(wx0 + 20, wy0 + 10), (wx0 + 20 + math.cos(a) * 160, wy0 + 10 + math.sin(a) * 160)], 3, '#FFFFFF'))
    p.add(S.sofa(p.X(-0.02), p.Y(0.38), p.X(1.02), p.Y(0.46), MINT))
    p.add(path(f'M {f(p.X(0.78))} {f(p.Y(0.06))} L {f(p.X(0.78))} {f(p.Y(0.12))}', 'none', INK, 2.4))
    p.add(shape(Xf(p.X(0.78), p.Y(0.15)), 'M -16 -6 L 16 -6 L 12 12 L -12 12 Z', '#E8743B', 2.8))
    for (dx, dy, a) in [(-20, -12, -30), (0, -18, 0), (20, -12, 30), (-26, 0, -60), (26, 0, 60)]:
        p.add(ell(Xf(p.X(0.78) + dx, p.Y(0.15) + dy), 0, 0, 9, 5, GRASS, 2.2, rot=a))
    p.add(person(CAST['ken'], Xf(p.X(0.6), p.Y(0.5), 0.92), 'table', 'happy', -6, lw=LW))
    # the table and cups
    p.add(path(f'M {f(p.x0 - 6)} {f(p.Y(0.66))} L {f(p.x1 + 6)} {f(p.Y(0.645))} L {f(p.x1 + 6)} {f(p.Y(0.71))} '
               f'L {f(p.x0 - 6)} {f(p.Y(0.725))} Z', '#E2A866', INK, LW))
    p.add(path(f'M {f(p.x0 - 6)} {f(p.Y(0.725))} L {f(p.x1 + 6)} {f(p.Y(0.71))} L {f(p.x1 + 6)} {f(p.Y(0.79))} '
               f'L {f(p.x0 - 6)} {f(p.Y(0.8))} Z', '#B87A3E', INK, LW))
    p.add(S.mug(p.X(0.24), p.Y(0.655), 1.1, WHITE), S.mug(p.X(0.86), p.Y(0.645), 1.1, '#55B9EC'))
    p.add(double_bond(p.X(0.44), p.Y(0.665), p.X(0.66), p.Y(0.66), lw=4, gap=5, inset=18, spark=CORAL))
    p.add(agent(Xf(p.X(0.44), p.Y(0.665), 0.27), AG_TEAL, 'happy', 'wave', lw=ALW, look=4))
    p.add(agent(Xf(p.X(0.66), p.Y(0.66), 0.27), '#55B9EC', 'happy', 'wave', lw=ALW, look=-4))
    # Lucas from behind, big in the foreground
    p.add(back_view('lucas', Xf(p.X(0.3), p.Y(0.86), 1.12)))
    say(p, p.X(0.72), p.Y(0.27), 112, 50, (p.X(0.64), p.Y(0.42)), ['English'], 18, seed=21)
    say(p, p.X(0.2), p.Y(0.53), 104, 50, (p.X(0.26), p.Y(0.74)), ['日本語'], 19, seed=22)
    caption(p, p.X(0.04), p.Y(0.395), ['Thursday, 7:00.'], fs=15, rot=-2)
    badge(p, 4, p.x0 + 20, p.y0 + 20)

    # gag: both agents bow at the same time
    p = gg
    p.bg('#FFE27A')
    p.add(agent(Xf(p.X(0.32), p.Y(0.66), 0.28, False, 36), AG_TEAL, 'sleep', 'side', lw=2.6))
    p.add(agent(Xf(p.X(0.68), p.Y(0.66), 0.28, False, -36), '#55B9EC', 'sleep', 'side', lw=2.6))
    p.add(sfx('ペコッ', p.X(0.18), p.Y(0.24), 14, '#E8402E', rot=-6, seed=3, step=14))
    return pg.svg('Case 3, Language exchange, as a comic page: Lucas asks in close-up; the agents chatter fluently; '
                  'he presses Yes on his phone in the sun; then a tall view over his shoulder at Ken across a cafe '
                  'table; the agents bow to each other.', css='display:block;width:100%;height:auto')


# ------------------------------------------------------------------ 4 Climbing partner: diagonal page, low angle

WALL = '#F6F2EA'
HOLD_COLS = ['#E8402E', '#FFD23F', '#8BD34A', '#B85CE0', '#FF8A1E', '#3FA0FF', '#F25C8A']


def xd(y):
    return 583 - 0.6044 * (y - 17)


def page_climbing():
    pg = new_page(4, seed=14)
    p1 = pg.panel([(17, 17), (575, 17), (xd(222) - 8, 222), (17, 222)])
    p2 = pg.panel([(17, 234), (xd(234) - 8, 234), (xd(440) - 8, 440), (17, 440)])
    p3 = pg.panel([(17, 452), (xd(452) - 8, 452), (xd(783) - 8, 783), (17, 783)])
    p4 = pg.panel([(583, 30), (583, 783), (xd(783) + 10, 783)])
    gg = pg.panel(rrect(522, 600, 100, 96, 5))
    ring(gg, 18)

    # 1 You ask: Kai, close and determined
    p = p1
    p.bg(SUN_L)
    p.add(rays(p.X(0.2), p.Y(0.7), 40, 520, 32, '#FFE896', seed=2))
    p.add(person(CAST['kai'], Xf(p.X(0.17), p.Y(0.66), 0.95), 'pump', 'big', 7, lw=LW))
    say(p, p.X(0.52), p.Y(0.4), 196, 96, (p.X(0.3), p.Y(0.55)), ['Climbing partner,', 'Saturday mornings,', 'around V3!'], 14.5,
        seed=31)
    badge(p, 1, p.x0 + 20, p.y0 + 20)

    # 2 Agents talk
    p = p2
    p.bg(SKY)
    p.add(confetti(p.x0, p.y0, p.x1, p.y1, 16, seed=8))
    p.add(double_bond(p.X(0.16), p.Y(0.76), p.X(0.56), p.Y(0.42), lw=4.6, gap=6, inset=30, spark=SUN_L))
    p.add(agent(Xf(p.X(0.16), p.Y(0.76), 0.42), AG_TEAL, 'talk', 'side', lw=ALW, look=5))
    p.add(agent(Xf(p.X(0.56), p.Y(0.42), 0.42), '#F25C8A', 'happy', 'wave', lw=ALW, look=-5))
    say(p, p.X(0.4), p.Y(0.82), 150, 44, (p.X(0.24), p.Y(0.72)), ['Around V3,', 'Saturday mornings?'], 12.5, seed=32, lw=2.6)
    say(p, p.X(0.3), p.Y(0.2), 128, 44, (p.X(0.5), p.Y(0.3)), ['Maya climbs', 'V3 to V4!'], 12.5, seed=33, lw=2.6)
    p.add(sfx('ワイワイ', p.X(0.62), p.Y(0.82), 18, SUN_L, rot=-10, seed=5, step=17))
    badge(p, 2, p.x0 + 20, p.y0 + 20)

    # 3 You say yes
    p = p3
    p.bg('#B6E36A')
    S.qcard(p, p.x0 + 14, p.y0 + 20, 212, 104, ['Maya, Saturday at 9,', 'at the gym 2 km', 'from you. Go?'], fs=12.5, rot=-2,
            left=True)
    poke(p, (p.x0 + 40, p.y0 + 116), (p.x0 - 10, p.y0 + 260), '#FF8A1E', CAST['kai'].skin, 0.95)
    p.add(sfx('ポチッ', p.x0 + 92, p.y0 + 160, 17, WHITE, rot=-8, seed=2, step=16))
    p.add(agent(Xf(p.x0 + 52, p.Y(0.86), 0.36), AG_TEAL, 'happy', 'up', lw=ALW))
    p.add(marks(p.x0 + 52, p.Y(0.86) - 40, 'heart', 0.62))
    badge(p, 3, p.x0 + 20, p.y0 + 20)

    # 4 Then: low angle up the wall, the climbers high above, the agents close on the mat
    p = p4
    p.bg(WALL)
    vx, vy = 640, -260
    for k in range(9):
        bx = p.x0 + k * 70
        p.add(line(Xf(), [(bx, 790), (vx + (bx - vx) * 0.04, vy)], 2.2, '#D8D2C6'))
    rng = random.Random(9)
    for _ in range(34):
        y = rng.uniform(60, 700)
        x0 = xd(y) + 20
        if x0 > 575:
            continue
        x = rng.uniform(x0, 575)
        size = 6 + (y - 60) / 640 * 14
        p.add(S.hold(x, y, size, rng.choice(HOLD_COLS), seed=rng.randint(0, 999)) if hasattr(S, 'hold') else '')
    # the climbers above
    from ocast import POSES
    for k, (key, X, Y, s_, pose, e, lk) in enumerate([('maya', 522, 262, 0.36, 'climb2', 'happy', -8),
                                                       ('kai', 446, 396, 0.4, 'climb', 'big', -6)]):
        La, Ra, _ = POSES[pose]
        for j, (hx, hy) in enumerate((La[-1], Ra[-1])):
            p.add(S.hold(X + hx * s_, Y + hy * s_, 9, HOLD_COLS[(j + 2 * k) % 7], seed=k * 3 + j))
        p.add(person(CAST[key], Xf(X, Y, s_), pose, e, lk, lw=3.4, full=True, legs_kind=pose))
    p.add(sfx('ガシッ', 500, 482, 20, '#E8402E', rot=-10, seed=9, step=19))
    # the mat and the agents, close to the camera
    p.add(path(f'M {f(xd(700) + 4)} 700 L 590 690 L 590 790 L {f(xd(790))} 790 Z', '#2E6FD0', INK, LW))
    p.add(double_bond(330, 712, 448, 712, lw=5, gap=6.4, inset=40, spark=SUN_L))
    p.add(agent(Xf(330, 712, 0.62), AG_TEAL, 'happy', 'up', lw=3.4, look=4))
    p.add(agent(Xf(448, 712, 0.62), '#F25C8A', 'happy', 'up', lw=3.4, look=-4))
    caption(p, xd(760) + 34, 750, ['Saturday, 9:00.'], fs=14, rot=-2)
    badge(p, 4, 560, 124)

    # gag: chalk up
    p = gg
    p.bg('#8FD0F2')
    for (dx, dy, r_) in [(-14, -10, 16), (8, -16, 14), (18, 2, 13), (-4, 6, 15)]:
        p.add(circ(p.X(0.5) + dx, p.Y(0.42) + dy, r_, WHITE, 2.2))
    p.add(agent(Xf(p.X(0.5), p.Y(0.72), 0.26), AG_TEAL, 'x', 'up', lw=2.6))
    p.add(sfx('モクモク', p.X(0.3), p.Y(0.2), 11, '#2E6FD0', rot=-6, seed=3, step=11))
    return pg.svg('Case 4, Climbing partner, as a comic page cut by a diagonal gutter: Kai asks in close-up; the '
                  'agents talk; he presses Yes; then a low angle up the climbing wall, Kai and Maya high above and the '
                  'agents close on the mat; an agent vanishes in chalk.', css='display:block;width:100%;height:auto')


# ------------------------------------------------------------------ 5 Moving out: a four-panel strip on a sunny street

SUNNY = '#FFE27A'


def page_moving():
    pg = new_page(5, seed=15)
    ys = [(17, 196), (208, 386), (398, 576), (588, 783)]
    P = [pg.panel([(17, a + 1), (583, a), (582, b), (18, b + 1)]) for a, b in ys]
    gg = pg.panel(circle_pts(540, 740, 46, 48))
    ring(gg, 16)

    # 1 You ask: an extreme close-up, boxes everywhere
    p = P[0]
    p.bg(SUNNY)
    p.add(S.box(p.X(0.05), p.Y(0.78), 70, 58, -4), S.box(p.X(0.2), p.Y(0.86), 64, 50, 5),
          S.box(p.X(0.58), p.Y(0.88), 60, 50, -3))
    p.add(person(CAST['omar'], Xf(p.X(0.84), p.Y(0.62), 1.15), 'down', 'talk', -9, lw=4.0))
    say(p, p.X(0.44), p.Y(0.44), 270, 104, (p.X(0.7), p.Y(0.6)), ['Sell my desk and my bike,', 'at least $150 for both.'], 16,
        seed=41)
    badge(p, 1, p.x0 + 20, p.y0 + 20)

    # 2 Agents talk: they haggle, side by side
    p = P[1]
    p.bg('#8FD0F2')
    p.add(confetti(p.x0, p.y0, p.x1, p.y1, 16, seed=9))
    ay = p.Y(0.74)
    xs = [p.X(0.14), p.X(0.5), p.X(0.86)]
    p.add(double_bond(xs[0], ay, xs[1], ay, lw=4.6, gap=6, inset=26, spark=SUN_L))
    p.add(double_bond(xs[1], ay, xs[2], ay, lw=4.6, gap=6, inset=26, spark=SUN_L))
    p.add(agent(Xf(xs[0], ay, 0.4), '#8BD34A', 'happy', 'wave', lw=ALW, look=5))
    p.add(agent(Xf(xs[1], ay, 0.4), AG_TEAL, 'talk', 'side', lw=ALW))
    p.add(agent(Xf(xs[2], ay, 0.4), '#FF8A6B', 'happy', 'wave', lw=ALW, look=-5))
    say(p, p.X(0.2), p.Y(0.3), 120, 46, (xs[0] + 10, p.Y(0.56)), ['$90 for', 'the bike!'], 13, seed=42, lw=2.6)
    say(p, p.X(0.5), p.Y(0.3), 148, 46, (xs[1], p.Y(0.56)), ['Desk and bike,', 'pickup nearby!'], 13, seed=43, lw=2.6)
    say(p, p.X(0.8), p.Y(0.3), 120, 46, (xs[2] - 10, p.Y(0.56)), ['$70 for', 'the desk!'], 13, seed=44, lw=2.6)
    badge(p, 2, p.x0 + 20, p.y0 + 20)

    # 3 You say yes: over Omar's shoulder
    p = P[2]
    p.bg('#FFF8EC')
    p.add(S.window(p.X(0.82), p.Y(0.1), 84, 72, '#8FD0F2'))
    yx, yy = S.qcard(p, p.X(0.3), p.Y(0.1), 290, 108, ['$160 for both, two buyers', 'within 3 km, pickups',
                                                       'Sunday at 11. Accept?'], fs=13.5, rot=-1.5, left=True)
    ox, oy, os_ = p.X(0.17), p.Y(0.74), 0.82
    p.add(back_view('omar', Xf(ox, oy, os_)))
    poke(p, (yx - 18, yy + 6), (ox + 42 * os_, oy + 74 * os_), '#9AA0A8', CAST['omar'].skin, 0.82)
    p.add(sfx('ポチッ', yx + 4, yy + 46, 17, CORAL, rot=-8, seed=2, step=16))
    p.add(agent(Xf(p.X(0.9), p.Y(0.8), 0.34), AG_TEAL, 'happy', 'up', lw=ALW))
    badge(p, 3, p.x0 + 20, p.y0 + 20)

    # 4 Then: the sunny street
    p = P[3]
    p.bg('#8FD0F2')
    p.add(circ(p.X(0.92), p.Y(0.16), 22, SUN_L, 3))
    for k in range(10):
        a = math.radians(k * 36)
        p.add(line(Xf(), [(p.X(0.92) + math.cos(a) * 30, p.Y(0.16) + math.sin(a) * 30),
                          (p.X(0.92) + math.cos(a) * 40, p.Y(0.16) + math.sin(a) * 40)], 3, SUN_L))
    p.add(path(f'M {f(p.x0 - 6)} {f(p.Y(0.8))} L {f(p.x1 + 6)} {f(p.Y(0.78))} L {f(p.x1 + 6)} {f(p.y1 + 6)} '
               f'L {f(p.x0 - 6)} {f(p.y1 + 6)} Z', '#7CCB4A', INK, LW))
    p.add(path(f'M {f(p.X(0.33))} {f(p.Y(0.8))} L {f(p.X(0.33))} {f(p.Y(0.2))} L {f(p.X(0.5))} {f(p.Y(0.02))} '
               f'L {f(p.X(0.67))} {f(p.Y(0.2))} L {f(p.X(0.67))} {f(p.Y(0.8))} Z', '#FFFDF5', INK, LW))
    p.add(path(f'M {f(p.X(0.3))} {f(p.Y(0.22))} L {f(p.X(0.5))} {f(p.Y(-0.02))} L {f(p.X(0.7))} {f(p.Y(0.22))}', 'none',
               '#E8743B', 9))
    p.add(S.door(p.X(0.44), p.Y(0.3), p.w * 0.12, p.h * 0.5))
    s = 0.34
    p.add(person(CAST['omar'], Xf(p.X(0.5), p.Y(0.33), s * 0.95), 'wave', 'happy', 0, lw=3.2, full=True))
    sam_x, sam_y = p.X(0.16), p.Y(0.27)
    p.add(person(CAST['sam'], Xf(sam_x, sam_y, s), 'bike', 'happy', -6, lw=3.2, full=True, legs_kind='walk'))
    hx, hy = sam_x - 96 * s, sam_y + 132 * s
    p.add(S.bike(hx - 18 * 0.55, hy + 54 * 0.55, 0.55, False))
    p.add(person(CAST['lee'], Xf(p.X(0.76), p.Y(0.36), s), 'overhead', 'big', 6, lw=3.2, full=True, legs_kind='walk',
                 prop_over=lambda xf: S.desk(*xf.p(0, -96), 0.45, 180)))
    p.add(sfx('バイバイ', p.X(0.31), p.Y(0.1), 17, SUN_L, rot=-6, seed=4, step=16))
    caption(p, p.X(0.06), p.Y(0.05), ['Sunday, 11:00.'], fs=14, rot=-2)
    badge(p, 4, p.x0 + 20, p.y0 + 20)

    # gag: a hanky for the bike
    p = gg
    p.bg('#FFD0DF')
    p.add(agent(Xf(p.X(0.46), p.Y(0.66), 0.32), AG_TEAL, 'cry', 'wave', lw=2.6))
    p.add(shape(Xf(p.X(0.72), p.Y(0.28)), 'M -10 -10 L 12 -12 L 10 10 L -12 8 Z', WHITE, 2.4))
    p.add(sfx('ヒラヒラ', p.X(0.16), p.Y(0.2), 10, '#E8402E', rot=-8, seed=5, step=10))
    return pg.svg('Case 5, Moving out, as a four-panel strip: Omar asks in close-up among his boxes; the agents '
                  'haggle; over his shoulder he presses Yes; then the sunny street as the bike and the desk leave; his '
                  'agent waves a hanky.', css='display:block;width:100%;height:auto')


# ------------------------------------------------------------------ 6 New in town: scrapbook at dusk

DUSK = '#3B2650'
GLOW_W = '#FFC85A'


def page_newtown():
    pg = new_page(6, paper=DUSK, seed=16)
    p1 = pg.panel(rrect(168, 150, 300, 252, -3.5))
    p2 = pg.panel(rrect(452, 146, 226, 226, 4))
    p3 = pg.panel(rrect(298, 386, 548, 164, 1.6))
    p4 = pg.panel(rrect(296, 632, 556, 276, -1.4))
    gg = pg.panel(rrect(510, 736, 140, 108, 7))
    ring(gg, 12)
    # string lights across the page, behind the panels
    p1.pre.insert(0, S.string_lights(0, 600, 470, sag=20, n=12, seed=6))

    # 1 You ask: arriving in town at sunset
    p = p1
    p.bg('#FF9A4D')
    p.add(f'<rect x="{f(p.x0 - 10)}" y="{f(p.Y(0.28))}" width="{f(p.w + 20)}" height="{f(p.h)}" fill="#FF7EA8"></rect>')
    p.add(f'<rect x="{f(p.x0 - 10)}" y="{f(p.Y(0.48))}" width="{f(p.w + 20)}" height="{f(p.h)}" fill="#9B5BC4"></rect>')
    rng = random.Random(3)
    x = p.x0 - 6
    while x < p.x1:
        w = rng.uniform(34, 60)
        top = p.Y(rng.uniform(0.38, 0.56))
        p.add(path(f'M {f(x)} {f(p.y1 + 6)} L {f(x)} {f(top)} L {f(x + w / 2)} {f(top - 14)} L {f(x + w)} {f(top)} '
                   f'L {f(x + w)} {f(p.y1 + 6)} Z', '#3B2650', INK, 2.8))
        for k in range(2):
            p.add(f'<rect x="{f(x + 8 + k * (w / 2 - 4))}" y="{f(top + 12)}" width="9" height="11" fill="{GLOW_W}"></rect>')
        x += w + 2
    p.add(path(f'M {f(p.x0 - 6)} {f(p.Y(0.86))} L {f(p.x1 + 6)} {f(p.Y(0.84))} L {f(p.x1 + 6)} {f(p.y1 + 6)} '
               f'L {f(p.x0 - 6)} {f(p.y1 + 6)} Z', '#5A4366', INK, 2.8))
    p.add(person(CAST['noa'], Xf(p.X(0.24), p.Y(0.42), 0.42), 'phone_r', 'talk', 5, lw=3.2, full=True,
                 prop=lambda xf: S.phone(xf.sub(36, 82, 0.95, False, -10))))
    p.add(S.suitcase(p.X(0.42), p.Y(0.86), 0.52, '#E8402E'))
    say(p, p.X(0.68), p.Y(0.24), 170, 98, (p.X(0.38), p.Y(0.36)), ['I just moved here.', 'Find me people who', 'like cooking and',
                                                                  'hiking.'], 12.5, seed=51)
    badge(p, 1, p.x0 + 26, p.y0 + 28)

    # 2 Agents talk
    p = p2
    p.bg('#FF7EA8')
    p.add(rays(p.X(0.5), p.Y(0.62), 30, 300, 26, '#FF9EC0', seed=7))
    p.add(double_bond(p.X(0.24), p.Y(0.8), p.X(0.74), p.Y(0.58), lw=4.4, gap=5.6, inset=26, spark=SUN_L))
    p.add(agent(Xf(p.X(0.24), p.Y(0.8), 0.36), AG_TEAL, 'talk', 'side', lw=ALW, look=5))
    p.add(agent(Xf(p.X(0.74), p.Y(0.58), 0.36), '#B85CE0', 'happy', 'wave', lw=ALW, look=-5))
    say(p, p.X(0.44), p.Y(0.47), 130, 44, (p.X(0.27), p.Y(0.66)), ['New here, likes', 'cooking and hiking!'], 11.5, seed=52,
        lw=2.6)
    say(p, p.X(0.5), p.Y(0.18), 150, 44, (p.X(0.7), p.Y(0.44)), ["Priya's supper club:", 'one spot open!'], 11.5, seed=53,
        lw=2.6)
    badge(p, 2, p.x0 + 26, p.y0 + 26)

    # 3 You say yes
    p = p3
    p.bg('#FF9A4D')
    p.add(rays(p.X(0.4), p.Y(0.5), 40, 420, 32, '#FFB36B', seed=8))
    yx, yy = S.qcard(p, p.X(0.2), p.Y(0.12), 270, 102, ['Supper club, Sunday at 6,', 'six people, bring a dish.', 'Go?'],
                     fs=13, rot=-1.2, left=True)
    p.add(person(CAST['noa'], Xf(p.X(0.08), p.Y(0.5), 0.46), 'press_r', 'happy', 5, lw=3.4))
    p.add(agent(Xf(p.X(0.88), p.Y(0.62), 0.36), AG_TEAL, 'happy', 'up', lw=ALW))
    p.add(marks(p.X(0.88) + 26, p.Y(0.62) - 34, 'heart', 0.6))
    badge(p, 3, p.x0 + 26, p.y0 + 24)

    # 4 Then: down the long table, in the evening glow
    p = p4
    p.bg('#E8743B')
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=11, color='#EE8550', gap=22))
    p.add(path(f'M {f(p.X(0.36))} {f(p.Y(0.06))} L {f(p.X(0.64))} {f(p.Y(0.06))} L {f(p.X(0.64))} {f(p.Y(0.3))} '
               f'L {f(p.X(0.36))} {f(p.Y(0.3))} Z', '#6E4A9E', INK, 3))
    p.add(circ(p.X(0.58), p.Y(0.13), 6, SUN_L, 2))
    p.add(S.string_lights(p.x0 - 6, p.x1 + 6, p.Y(0.05), sag=14, n=11, seed=9))
    # far end: Priya; sides: two of the club each side, nearest biggest
    p.add(person(CAST['priya'], Xf(p.X(0.5), p.Y(0.33), 0.34), 'up', 'big', 0, lw=3.0))
    p.add(person(CAST['x_cap'], Xf(p.X(0.33), p.Y(0.42), 0.4), 'table', 'grin', 6, lw=3.2))
    p.add(person(CAST['x_buzz'], Xf(p.X(0.67), p.Y(0.42), 0.4), 'table', 'talk', -6, lw=3.2))
    # the table, in perspective
    tx = [(p.X(0.43), p.Y(0.42)), (p.X(0.57), p.Y(0.42)), (p.X(0.9), p.y1 + 6), (p.X(0.1), p.y1 + 6)]
    p.add(path('M ' + ' L '.join(f'{f(x)} {f(y)}' for x, y in tx) + ' Z', '#FFFDF5', INK, LW))
    p.add(path(f'M {f(p.X(0.5))} {f(p.Y(0.42))} L {f(p.X(0.5))} {f(p.y1 + 6)}', 'none', '#E8402E', 3))
    foods = ['#8BD34A', '#E8402E', '#FFD23F', '#B85CE0', '#FF8A1E']
    for i, (u, v, k) in enumerate([(0.46, 0.5, 0.5), (0.55, 0.5, 0.5), (0.42, 0.66, 0.72), (0.6, 0.68, 0.72),
                                   (0.36, 0.9, 1.0)]):
        p.add(S.dish(p.X(u), p.Y(v), k, foods[i], i + 3))
    p.add(person(CAST['x_red'], Xf(p.X(0.18), p.Y(0.56), 0.5), 'table', 'smile', 8, lw=3.4))
    p.add(person(CAST['x_afro'], Xf(p.X(0.83), p.Y(0.56), 0.5), 'thumb', 'happy', -8, lw=3.4))
    # Noa, nearest, holding up her dish
    p.add(person(CAST['noa'], Xf(p.X(0.13), p.Y(0.79), 0.56), 'overhead', 'big', 8, lw=3.6,
                 prop_over=lambda xf: S.dish(*xf.p(0, -98), xf.s * 1.7, '#FF8A1E', 3)))
    p.add(double_bond(p.X(0.56), p.Y(0.86), p.X(0.72), p.Y(0.86), lw=4.2, gap=5.2, inset=20, spark=SUN_L))
    p.add(agent(Xf(p.X(0.56), p.Y(0.86), 0.32), AG_TEAL, 'happy', 'wave', lw=ALW, look=4))
    p.add(agent(Xf(p.X(0.72), p.Y(0.86), 0.32), '#B85CE0', 'happy', 'wave', lw=ALW, look=-4))
    p.add(sfx('ワイワイ', p.X(0.72), p.Y(0.2), 20, SUN_L, rot=6, seed=11, step=19))
    caption(p, p.X(0.04), p.Y(0.1), ['Sunday, 6:00.'], fs=14, rot=-2)
    badge(p, 4, p.x0 + 28, p.y0 + 70)

    # gag: already dressed for the hike
    p = gg
    p.bg('#8FD0F2')
    p.add(S.mountain(p.X(0.45), p.X(1.1), p.Y(0.85), p.Y(0.12), '#4FA83A'))
    for k, (u, c) in enumerate([(0.26, AG_TEAL), (0.5, '#B85CE0')]):
        xf = Xf(p.X(u), p.Y(0.7), 0.27)
        p.add(S.backpack(xf, '#E8402E' if k == 0 else SUN))
        p.add(agent(xf, c, 'happy', 'up', lw=2.4, antenna=False))
        p.add(S.hiking_hat(xf))
    return pg.svg('Case 6, New in town, as a scrapbook page at dusk: Noa arrives in town with her suitcase and asks; '
                  'the agents talk; she presses Yes; then the long supper-club table in the evening glow, Noa holding up '
                  'her dish; the agents are already dressed for a hike.', css='display:block;width:100%;height:auto')


def teaser_round(paper='#FFFBF1'):
    """Home's cases teaser: the poker night 'Then' panel from the round page, on its own."""
    pg = Page('tz', 600, 520, seed=21, paper=paper)
    cx, cy, R = 300, 262, 246
    p = pg.panel(circle_pts(cx, cy, R))
    round_table(p, cx, cy - 6)
    page_caption(pg, 20, 470, 'Friday, 8:30.')
    return pg.svg('Friday poker night seen from above: Rin, Theo, Ana and Kofi round a green table under the lamp, '
                  'cards and chips on the felt, their agents in the middle, two of them joined by the double bond.',
                  css='display:block;width:100%;height:auto', outer=False)


PAGES = {1: page_poker, 2: page_watch, 3: page_language, 4: page_climbing, 5: page_moving, 6: page_newtown}


def comic(n):
    return PAGES[n]()
