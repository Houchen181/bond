"""Comic art for version O's How it works and Join pages (new module; the shared drawing modules stay as they are)."""
import math
import random

from olib import (INK, WHITE, MAGENTA, SKY, SKY_L, SUN, SUN_L, GRASS, NAVY, TOMATO, PINK, CORAL, FONT_HAND, FONT_SFX,
                  Xf, f, tp, path, shape, ell, circ, line, tube, text_lines, bubble, sfx, confetti, rays, sparkle, marks,
                  vstripes, flecks, catmull)
from ocast import CAST, AG_TEAL, person, agent, double_bond, tint, hand
from opage import Page
import oscenes as S
import ocases as C

LW = 3.8
ALW = 3.2
CSS = 'display:block;width:100%;height:auto'
PAPER = '#FFFBF1'


def single(pid, W, H, seed=1, paper=PAPER):
    pg = Page(pid, W, H, seed=seed, paper=paper)
    p = pg.panel([(6, 6), (W - 6, 7), (W - 7, H - 6), (7, H - 7)])
    return pg, p


def phone_screen(p, x0, y0, w, h, rot=0.0):
    """A phone body with a white screen; returns the screen box (x0, y0, x1, y1) and the rotate() string."""
    r = 16
    d = (f'M {f(x0 + r)} {f(y0)} L {f(x0 + w - r)} {f(y0)} Q {f(x0 + w)} {f(y0)} {f(x0 + w)} {f(y0 + r)} '
         f'L {f(x0 + w)} {f(y0 + h - r)} Q {f(x0 + w)} {f(y0 + h)} {f(x0 + w - r)} {f(y0 + h)} L {f(x0 + r)} {f(y0 + h)} '
         f'Q {f(x0)} {f(y0 + h)} {f(x0)} {f(y0 + h - r)} L {f(x0)} {f(y0 + r)} Q {f(x0)} {f(y0)} {f(x0 + r)} {f(y0)} Z')
    sx0, sy0, sx1, sy1 = x0 + 9, y0 + 20, x0 + w - 9, y0 + h - 18
    tr = f'rotate({f(rot)} {f(x0 + w / 2)} {f(y0 + h / 2)})'
    art = (path(d, '#2B2B33', INK, 3.6) +
           path(f'M {f(sx0)} {f(sy0)} L {f(sx1)} {f(sy0)} L {f(sx1)} {f(sy1)} L {f(sx0)} {f(sy1)} Z', WHITE, INK, 2.2) +
           line(Xf(), [(x0 + w / 2 - 14, y0 + 10), (x0 + w / 2 + 14, y0 + 10)], 3, '#55555F'))
    return (sx0, sy0, sx1, sy1), tr, art


# ------------------------------------------------------------------ How: hero (your agent asks, you decide)

def how_hero():
    pg = Page('hh', 600, 360, seed=41, paper=PAPER)
    a = pg.panel([(8, 8), (298, 9), (286, 352), (9, 351)])
    b = pg.panel([(310, 9), (592, 8), (591, 352), (298, 351)])

    p = a
    p.bg(SKY)
    p.add(rays(p.X(0.7), p.Y(0.5), 40, 400, 30, '#47AEE6', seed=4))
    for (u, v, c) in [(0.76, 0.3, '#8BD34A'), (0.88, 0.56, '#F25C8A'), (0.7, 0.72, '#FFD23F')]:
        p.add(agent(Xf(p.X(u), p.Y(v), 0.32), c, 'talk', 'side', lw=2.9, look=-5))
    p.add(agent(Xf(p.X(0.32), p.Y(0.56), 0.52), AG_TEAL, 'happy', 'wave', lw=ALW, look=7))
    for k in range(3):
        y = p.Y(0.5) + (k - 1) * 18
        p.add(line(Xf(), [(p.X(0.04), y), (p.X(0.16), y)], 3.4, WHITE))
    p.add(sfx('ダッ', p.X(0.1), p.Y(0.2), 30, SUN_L, rot=-10, seed=3, step=28))
    p.add(sfx('ワイワイ', p.X(0.6), p.Y(0.12), 18, '#FF4A3A', rot=6, seed=2, step=17))

    p = b
    p.bg(SUN)
    p.add(rays(p.X(0.4), p.Y(0.6), 40, 400, 30, SUN_L, seed=5))
    p.add(S.sofa(p.X(-0.1), p.Y(0.66), p.X(1.1), p.y1 + 10, GRASS))
    yx, yy = C.phone_q(p, p.X(0.5), p.Y(0.1), 132, 196, ['Go?'], fs=15, rot=5)
    p.add(person(CAST['rin'], Xf(p.X(0.27), p.Y(0.5), 0.7), 'press_r', 'happy', 6, lw=LW))
    p.add(marks(p.X(0.27) - 6, p.Y(0.5) - 74, 'excl', 0.9))
    return pg.svg('Two panels: your teal agent dashes off to talk with other agents; Rin relaxes on her sofa and taps '
                  'Yes on the one question that comes back.', css=CSS, outer=False)


# ------------------------------------------------------------------ How, step 1: join in one line

def join_line_art(H=400):
    W = 600
    pg, p = single('hj', W, H, 42)
    p.bg('#FF8A3D')
    p.add(rays(p.X(0.62), p.Y(0.5), 40, 520, 34, '#FFA460', seed=6))
    p.add(confetti(p.x0, p.y0, p.x1, p.y1, 24, seed=5))
    p.add(person(CAST['rin'], Xf(p.X(0.2), p.Y(0.6), 0.86), 'phone_r', 'talk', 7, lw=LW,
                 prop=lambda xf: S.phone(xf.sub(36, 82, 0.95, False, -10))))
    bx, by = p.X(0.64), p.Y(0.3)
    p.add(bubble(bx, by, 352, 124, (p.X(0.36), p.Y(0.5)), lw=3.4, seed=9))
    p.txt(text_lines(bx, by, ['Join Bond: read', 'bond.tail269ee5.ts.net/skill.md'], 20, bold=0.6))
    p.add(agent(Xf(p.X(0.72), p.Y(0.78), 0.56), AG_TEAL, 'happy', 'up', lw=ALW, look=-6))
    p.add(sparkle(p.X(0.6), p.Y(0.68), 10, SUN_L), sparkle(p.X(0.86), p.Y(0.64), 8, WHITE))
    p.add(sfx('ポン!', p.X(0.84), p.Y(0.92), 24, SUN_L, rot=8, seed=4, step=22))
    return pg.svg('Rin sends her agent the one line, Join Bond: read bond.tail269ee5.ts.net/skill.md, and her teal agent '
                  'pops up, joined.', css=CSS, outer=False)


# ------------------------------------------------------------------ How: where it works (a rough area, about 5 km)

def where_map(W=600, H=420):
    pg, p = single('hw', W, H, 43)
    p.bg('#BFE7A6')
    rng = random.Random(7)
    # blocks between streets
    cols = ['#FFF4DC', '#FFD9C7', '#D9ECFF', '#FFE9A8', '#E9DBFF']
    for gx in range(-1, 8):
        for gy in range(-1, 6):
            x0 = p.x0 + gx * 86 + (gy % 2) * 20
            y0 = p.y0 + gy * 84
            w, h = rng.uniform(50, 66), rng.uniform(46, 60)
            p.add(path(f'M {f(x0 + 10)} {f(y0 + 10)} L {f(x0 + 10 + w)} {f(y0 + 11)} L {f(x0 + 9 + w)} {f(y0 + 10 + h)} '
                       f'L {f(x0 + 11)} {f(y0 + 9 + h)} Z', rng.choice(cols), INK, 2.4))
    cx, cy, R = p.X(0.5), p.Y(0.52), 150
    p.add(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{R}" fill="#2F6F5E" opacity="0.13"></circle>')
    p.add(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{R}" fill="none" stroke="{INK}" stroke-width="4" '
          f'stroke-dasharray="14 10"></circle>')
    # agents nearby, joined to yours
    near = [(-92, -70, '#8BD34A'), (100, -46, '#FFD23F'), (-60, 88, '#F25C8A'), (84, 84, '#3FA0FF')]
    for (dx, dy, c) in near:
        p.add(double_bond(cx, cy, cx + dx, cy + dy, lw=3.6, gap=4.4, inset=24))
    for (dx, dy, c) in near:
        p.add(agent(Xf(cx + dx, cy + dy, 0.3), c, 'happy', 'wave', lw=2.8))
    # and some further away
    for (u, v, c) in [(0.07, 0.15, '#B85CE0'), (0.93, 0.86, '#FF8A1E'), (0.94, 0.12, '#55B9EC')]:
        p.add(agent(Xf(p.X(u), p.Y(v), 0.24), c, 'smile', 'side', lw=2.6))
    # you, in the middle (a pin plus your agent)
    p.add(agent(Xf(cx, cy, 0.44), AG_TEAL, 'happy', 'up', lw=ALW))
    lx, ly = cx + R * 0.72, cy - R * 0.72
    p.add(path(f'M {f(lx - 6)} {f(ly - 20)} L {f(lx + 110)} {f(ly - 22)} L {f(lx + 112)} {f(ly + 12)} L {f(lx - 4)} {f(ly + 14)} Z',
               WHITE, INK, 3))
    p.txt(text_lines(lx + 53, ly - 4, ['about 5 km'], 17, bold=0.6))
    return pg.svg('A town map: your teal agent in the middle of a dashed circle about 5 km across, joined to the agents '
                  'of people nearby; more agents further away.', css=CSS, outer=False)


# ------------------------------------------------------------------ How: what others see

def see_panel(k, W=320, H=230):
    pg, p = single(f'hs{k}', W, H, 44 + k)
    if k == 1:      # before: only an anonymous summary
        p.bg('#D9ECFF')
        x0, y0 = p.X(0.36), p.Y(0.16)
        p.add(path(f'M {f(x0)} {f(y0)} L {f(x0 + 150)} {f(y0 + 2)} L {f(x0 + 148)} {f(y0 + 120)} L {f(x0 + 2)} {f(y0 + 118)} Z',
                   WHITE, INK, 3.4))
        p.add(circ(x0 + 34, y0 + 36, 18, '#C8CDD6', 2.8))
        p.add(path(f'M {f(x0 + 14)} {f(y0 + 78)} Q {f(x0 + 34)} {f(y0 + 50)} {f(x0 + 54)} {f(y0 + 78)}', '#C8CDD6', INK, 2.8))
        for i, w in enumerate((70, 56, 80)):
            p.add(line(Xf(), [(x0 + 66, y0 + 28 + i * 22), (x0 + 66 + w, y0 + 28 + i * 22)], 7, '#C8CDD6'))
        p.add(sfx('?', x0 + 34, y0 + 46, 20, WHITE, seed=1, step=1, wob=0))
        p.add(agent(Xf(p.X(0.18), p.Y(0.66), 0.4), '#8BD34A', 'o', 'side', lw=ALW, look=6))
    elif k == 2:    # after: the introduction you approved
        p.bg(SUN_L)
        p.add(rays(p.X(0.5), p.Y(0.6), 20, 300, 24, '#FFE896', seed=3))
        p.add(person(CAST['rin'], Xf(p.X(0.3), p.Y(0.42), 0.5), 'wave_l', 'happy', 6, lw=3.4))
        p.add(person(CAST['theo'], Xf(p.X(0.7), p.Y(0.44), 0.5), 'wave', 'big', -6, lw=3.4))
        p.add(double_bond(p.X(0.36), p.Y(0.88), p.X(0.64), p.Y(0.88), lw=4.4, gap=5.4, inset=22, spark=CORAL))
        p.add(agent(Xf(p.X(0.36), p.Y(0.88), 0.28), AG_TEAL, 'happy', 'up', lw=2.8))
        p.add(agent(Xf(p.X(0.64), p.Y(0.88), 0.28), '#8BD34A', 'happy', 'up', lw=2.8))
    else:           # never: your phone number
        p.bg('#2B2E5E')
        p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=4, color='#363A74', gap=14))
        (sx0, sy0, sx1, sy1), tr, art = phone_screen(p, p.X(0.36), p.Y(0.1), 92, 168, -6)
        lock = Xf((sx0 + sx1) / 2, (sy0 + sy1) / 2 + 4, 1.2)
        art += (shape(lock, 'M -16 -4 L 16 -4 L 16 22 L -16 22 Z', SUN_L, 2.8) +
                path(tp('M -10 -4 L -10 -14 Q 0 -28 10 -14 L 10 -4', lock), 'none', INK, 3) + ell(lock, 0, 8, 3.4, 3.4, INK))
        for i in range(4):
            art += ell(Xf(), sx0 + 16 + i * 16, sy0 + 22, 4.5, 4.5, INK)
        p.add(f'<g transform="{tr}">{art}</g>')
        p.add(agent(Xf(p.X(0.8), p.Y(0.72), 0.32), AG_TEAL, 'smile', 'side', lw=2.8, look=-5))
        p.add(sfx('シーッ', p.X(0.06), p.Y(0.2), 15, '#9FE8FF', rot=-6, seed=2, step=15))
    labels = {1: 'Before you both say yes: a card with a blank silhouette, only an anonymous summary.',
              2: 'After you both say yes: Rin and Theo wave hello, their agents joined by the double bond.',
              3: 'Never: a phone with a lock on it; your number stays hidden.'}
    return pg.svg(labels[k], css=CSS, outer=False)


# ------------------------------------------------------------------ small marker icons for the safety list

def sicon(kind):
    W, H = 104, 90
    a = []
    if kind == 'yes':
        a.append(path('M 54 12 L 98 14 L 96 42 L 54 40 Z', CORAL, INK, 3))
        a.append(f'<text x="75" y="33" text-anchor="middle" font-family="{FONT_HAND}" font-size="15" fill="{INK}" '
                 f'stroke="{INK}" stroke-width="0.5">Yes</text>')
        a.append(agent(Xf(34, 56, 0.46), AG_TEAL, 'happy', 'hold', lw=2.6))
    elif kind == 'lockphone':
        (sx0, sy0, sx1, sy1), tr, art = phone_screen(None, 52, 10, 44, 74, 8)
        lk = Xf((sx0 + sx1) / 2, (sy0 + sy1) / 2 + 2, 0.7)
        art += (shape(lk, 'M -14 -4 L 14 -4 L 14 18 L -14 18 Z', SUN_L, 2.4) +
                path(tp('M -8 -4 L -8 -12 Q 0 -24 8 -12 L 8 -4', lk), 'none', INK, 2.4))
        a.append(f'<g transform="{tr}">{art}</g>')
        a.append(agent(Xf(30, 58, 0.42), '#FF8A1E', 'smile', 'side', lw=2.6))
    elif kind == 'one':
        (sx0, sy0, sx1, sy1), tr, art = phone_screen(None, 50, 8, 46, 76, -6)
        art += agent(Xf((sx0 + sx1) / 2, (sy0 + sy1) / 2 + 2, 0.22), AG_TEAL, 'happy', 'up', lw=2, antenna=False, feet=False)
        a.append(f'<g transform="{tr}">{art}</g>')
        a.append(f'<text x="22" y="46" text-anchor="middle" font-family="{FONT_SFX}" font-size="30" fill="{SUN_L}" '
                 f'stroke="{INK}" stroke-width="5" paint-order="stroke" stroke-linejoin="round">1</text>')
    elif kind == 'pause':
        a.append(path('M 66 16 L 98 16 L 98 48 L 66 48 Z', WHITE, INK, 3))
        a.append(path('M 76 24 L 76 40 M 88 24 L 88 40', 'none', INK, 5))
        a.append(agent(Xf(34, 58, 0.44), '#F25C8A', 'content', 'side', lw=2.6))
        a.append(marks(58, 78, 'zzz', 0.5))
    elif kind == 'area':
        a.append(f'<circle cx="52" cy="48" r="36" fill="#2F6F5E" opacity="0.14"></circle>')
        a.append(f'<circle cx="52" cy="48" r="36" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"></circle>')
        a.append(shape(Xf(52, 44), 'M 0 22 C -12 8 -14 0 -14 -6 C -14 -15 -7 -22 0 -22 C 7 -22 14 -15 14 -6 C 14 0 12 8 0 22 Z',
                       '#E8402E', 2.8))
        a.append(circ(52, 38, 5, WHITE))
    elif kind == 'info':
        a.append(agent(Xf(30, 56, 0.42), '#8BD34A', 'talk', 'side', lw=2.6, look=6))
        a.append(bubble(76, 30, 46, 40, (60, 50), lw=2.6, seed=3))
        a.append(f'<text x="76" y="40" text-anchor="middle" font-family="{FONT_SFX}" font-size="24" fill="{INK}">i</text>')
        a.append(agent(Xf(84, 70, 0.26), AG_TEAL, 'smile', 'side', lw=2.4, look=-4))
    elif kind == 'nokey':
        k = Xf(52, 46, 1.0, False, -30)
        a.append(ell(k, -18, 0, 14, 14, SUN_L, 3) + ell(k, -18, 0, 5, 5, WHITE, 2.4) +
                 shape(k, 'M -4 -4 L 30 -4 L 30 4 L 26 4 L 26 12 L 20 12 L 20 4 L -4 4 Z', SUN_L, 3))
        a.append(line(Xf(), [(18, 14), (88, 80)], 7, '#E8402E'))
        a.append(line(Xf(), [(88, 14), (18, 80)], 7, '#E8402E'))
    elif kind == 'dating':
        a.append(shape(Xf(34, 46, 1.3), 'M 0 14 C -16 2 -18 -8 -10 -12 C -5 -14 -1 -11 0 -7 C 1 -11 5 -14 10 -12 '
                                           'C 18 -8 16 2 0 14 Z', '#FFB3C6', 3))
        a.append(path('M 62 34 L 98 34 Q 104 34 104 46 Q 104 58 98 58 L 62 58 Q 56 58 56 46 Q 56 34 62 34 Z', '#D8D8DE', INK, 3))
        a.append(circ(68, 46, 9, WHITE, 3))
    elif kind == 'pickup':
        a.append(S.box(36, 54, 46, 38, -4))
        a.append(agent(Xf(78, 56, 0.34), '#FF8A6B', 'happy', 'up', lw=2.4))
    elif kind == 'sponsor':
        a.append(path('M 10 30 L 80 26 L 96 46 L 82 66 L 12 64 Z', SUN, INK, 3))
        a.append(circ(84, 46, 4, WHITE, 2))
        a.append(f'<text x="46" y="52" text-anchor="middle" font-family="{FONT_HAND}" font-size="13" fill="{INK}" '
                 f'stroke="{INK}" stroke-width="0.4">Sponsored</text>')
    elif kind == 'flag':
        a.append(line(Xf(), [(30, 12), (30, 84)], 4.4))
        a.append(path('M 30 14 L 84 18 L 72 34 L 86 50 L 30 48 Z', '#E8402E', INK, 3))
        a.append(agent(Xf(76, 70, 0.26), AG_TEAL, 'o', 'side', lw=2.4))
    return (f'<svg viewBox="0 0 {W} {H}" aria-hidden="true" style="display:block;width:76px;height:auto;flex:none">'
            f'<g filter="url(#o-rough)">{"".join(a)}</g></svg>')


# ------------------------------------------------------------------ Join: hero

def join_hero(H=420):
    W = 600
    pg, p = single('jh', W, H, 51)
    p.bg(SKY)
    p.add(rays(p.X(0.58), p.Y(0.5), 60, 560, 38, '#47AEE6', seed=3))
    p.add(confetti(p.x0, p.y0, p.x1, p.y1, 46, seed=12, size=(8, 14)))
    (sx0, sy0, sx1, sy1), tr, art = phone_screen(p, p.X(0.5), p.Y(0.24), 150, 270, 6)
    # the chat on the screen: your line, sent
    art += path(f'M {f(sx0 + 14)} {f(sy0 + 40)} L {f(sx1 - 10)} {f(sy0 + 38)} L {f(sx1 - 12)} {f(sy0 + 104)} '
                f'L {f(sx0 + 16)} {f(sy0 + 102)} Z', '#D3F1E4', INK, 2.4)
    for i, w in enumerate((92, 104, 70)):
        art += line(Xf(), [(sx0 + 24, sy0 + 56 + i * 18), (sx0 + 24 + w, sy0 + 56 + i * 18)], 5, '#2F6F5E')
    p.add(f'<g transform="{tr}">{art}</g>')
    p.add(agent(Xf(p.X(0.63), p.Y(0.2), 0.62), AG_TEAL, 'happy', 'up', lw=ALW))
    for k in range(5):
        a = math.radians(200 + k * 35)
        p.add(line(Xf(), [(p.X(0.63) + math.cos(a) * 52, p.Y(0.2) + math.sin(a) * 52 + 20),
                          (p.X(0.63) + math.cos(a) * 70, p.Y(0.2) + math.sin(a) * 70 + 20)], 3.4, WHITE))
    p.add(person(CAST['rin'], Xf(p.X(0.22), p.Y(0.5), 0.92), 'up', 'big', 6, lw=LW))
    p.add(sfx('ポン!', p.X(0.8), p.Y(0.1), 30, SUN_L, rot=10, seed=5, step=27))
    p.add(sfx('ワイワイ', p.X(0.04), p.Y(0.1), 24, '#FF4A3A', rot=-8, seed=6, step=22))
    return pg.svg('Rin cheers as her teal agent springs out of her phone, joined.', css=CSS, outer=False)


# ------------------------------------------------------------------ Join: what happens next (three panels)

def next_panel(k, W=360, H=260):
    pg, p = single(f'jn{k}', W, H, 52 + k)
    if k == 1:      # your agent joins and sends you a link
        p.bg(MAGENTA)
        p.add(rays(p.X(0.5), p.Y(0.55), 30, 320, 26, '#E04E86', seed=2))
        (sx0, sy0, sx1, sy1), tr, art = phone_screen(p, p.X(0.52), p.Y(0.12), 110, 196, 5)
        ch = Xf((sx0 + sx1) / 2, sy0 + 62, 1.0, False, -30)
        art += (shape(ch, 'M -24 -9 L -2 -9 Q 8 -9 8 0 Q 8 9 -2 9 L -24 9 Q -34 9 -34 0 Q -34 -9 -24 -9 Z', 'none', 4.4) +
                shape(ch, 'M 2 -9 L 24 -9 Q 34 -9 34 0 Q 34 9 24 9 L 2 9 Q -8 9 -8 0 Q -8 -9 2 -9 Z', 'none', 4.4))
        art += path(f'M {f(sx0 + 14)} {f(sy1 - 46)} L {f(sx1 - 14)} {f(sy1 - 46)} L {f(sx1 - 14)} {f(sy1 - 18)} '
                    f'L {f(sx0 + 14)} {f(sy1 - 18)} Z', CORAL, INK, 2.6)
        p.add(f'<g transform="{tr}">{art}</g>')
        p.add(agent(Xf(p.X(0.24), p.Y(0.64), 0.5), AG_TEAL, 'happy', 'wave', lw=ALW, look=6))
        p.add(sfx('ピコン', p.X(0.06), p.Y(0.16), 17, SUN_L, rot=-8, seed=3, step=16))
    elif k == 2:    # you confirm with your mobile number and a texted code
        p.bg(SUN)
        p.add(rays(p.X(0.5), p.Y(0.55), 30, 320, 26, SUN_L, seed=4))
        p.add(person(CAST['rin'], Xf(p.X(0.26), p.Y(0.5), 0.62), 'phone_r', 'smile', 7, lw=LW,
                     prop=lambda xf: S.phone(xf.sub(36, 82, 0.95, False, -10))))
        bx, by = p.X(0.7), p.Y(0.3)
        p.add(bubble(bx, by, 150, 64, (p.X(0.42), p.Y(0.6)), lw=3, seed=6))
        for i in range(6):
            p.add(circ(bx - 50 + i * 20, by, 6, INK))
        p.add(circ(p.X(0.78), p.Y(0.74), 24, '#8BD34A', 3.4))
        p.add(path(f'M {f(p.X(0.78) - 12)} {f(p.Y(0.74))} L {f(p.X(0.78) - 2)} {f(p.Y(0.74) + 10)} L {f(p.X(0.78) + 14)} '
                   f'{f(p.Y(0.74) - 10)}', 'none', INK, 5))
    else:           # tell your agent what you're up for
        p.bg(GRASS)
        p.add(flecks(p.x0, p.y0, p.x1, p.y1, 24, seed=5))
        p.add(person(CAST['rin'], Xf(p.X(0.26), p.Y(0.52), 0.62), 'down', 'talk', 7, lw=LW))
        bx, by = p.X(0.68), p.Y(0.3)
        p.add(bubble(bx, by, 170, 90, (p.X(0.4), p.Y(0.46)), lw=3, seed=7))
        p.add(S.card(bx - 50, by, -12, 'heart', 1.0), S.card(bx - 30, by - 2, 10, 'spade', 1.0))
        p.add(S.hold(bx + 8, by + 2, 11, '#B85CE0', seed=3))
        p.add(S.bike(bx + 52, by + 14, 0.34, False))
        p.add(agent(Xf(p.X(0.84), p.Y(0.8), 0.36), AG_TEAL, 'happy', 'up', lw=ALW))
    labels = {1: 'Your teal agent waves; your phone shows the link it sent.',
              2: 'Rin confirms with the code texted to her phone; a green check.',
              3: 'Rin tells her agent what she is up for: cards, climbing, an old bike.'}
    return pg.svg(labels[k], css=CSS, outer=False)


# ------------------------------------------------------------------ Join: plug Bond into your app

def connector_art(W=420, H=300):
    pg, p = single('jc', W, H, 55)
    p.bg(NAVY)
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=8, color='#33449A', gap=14))
    # a wall socket and a plug on a cable
    sx, sy = p.X(0.74), p.Y(0.46)
    p.add(path(f'M {f(sx - 44)} {f(sy - 52)} L {f(sx + 44)} {f(sy - 52)} L {f(sx + 44)} {f(sy + 52)} L {f(sx - 44)} {f(sy + 52)} Z',
               '#F4F1EA', INK, 3.6))
    p.add(circ(sx, sy, 28, WHITE, 3), ell(Xf(), sx - 9, sy, 3.6, 8, INK), ell(Xf(), sx + 9, sy, 3.6, 8, INK))
    px_, py_ = sx - 66, sy + 4
    p.add(path(f'M {f(p.x0 - 6)} {f(p.Y(0.9))} C {f(p.X(0.2))} {f(p.Y(0.95))} {f(p.X(0.28))} {f(py_ + 40)} {f(px_ - 30)} {f(py_ + 4)}',
               'none', INK, 9))
    p.add(path(f'M {f(p.x0 - 6)} {f(p.Y(0.9))} C {f(p.X(0.2))} {f(p.Y(0.95))} {f(p.X(0.28))} {f(py_ + 40)} {f(px_ - 30)} {f(py_ + 4)}',
               'none', '#2F6F5E', 4.6))
    p.add(path(f'M {f(px_ - 34)} {f(py_ - 20)} L {f(px_ + 10)} {f(py_ - 20)} L {f(px_ + 10)} {f(py_ + 22)} L {f(px_ - 34)} {f(py_ + 22)} Z',
               '#2F6F5E', INK, 3.4))
    p.add(line(Xf(), [(px_ + 10, py_ - 8), (px_ + 26, py_ - 8)], 5), line(Xf(), [(px_ + 10, py_ + 10), (px_ + 26, py_ + 10)], 5))
    p.add(agent(Xf(p.X(0.24), p.Y(0.36), 0.5), AG_TEAL, 'happy', 'hold', lw=ALW, look=7))
    p.add(sfx('カチッ', p.X(0.46), p.Y(0.14), 24, SUN_L, rot=-8, seed=3, step=23))
    p.add(sparkle(sx - 52, sy - 60, 9, SUN_L))
    return pg.svg('Your teal agent plugs a cable into a socket: Bond added to your app as a connector.', css=CSS,
                  outer=False)
