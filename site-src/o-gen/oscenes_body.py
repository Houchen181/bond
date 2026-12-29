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


# ------------------------------------------------------------------ generic beat panels

def panel_ask(p, d):
    """1 You ask: you tell your agent, in your own words."""
    bgc = d['bg'][0]
    p.bg(bgc)
    deco = d.get('ask_deco')
    if deco:
        p.add(deco(p))
    if bgc == SKY:
        p.add(confetti(p.x0, p.y0, p.x1, p.y1, 22, seed=d['n'] * 7))
    s = 0.72
    hu, hv = d.get('ask_at', (0.29, 0.45))
    HX, HY = p.X(hu), p.Y(hv)
    pose = d.get('ask_pose', 'phone_r')
    prop = None
    if pose == 'phone_r':
        def prop(xf):
            return phone(xf.sub(36, 82, 0.95, False, -10))
    p.add(person(CAST[d['you']], Xf(HX, HY, s), pose, d.get('ask_expr', 'talk'), 6, lw=LW, prop=prop))
    if d.get('ask_front'):
        p.add(d['ask_front'](p))
    # your agent pops out of the phone
    px, py = HX + 36 * s, HY + 70 * s
    ax, ay = p.X(d.get('ask_agent_u', 0.62)), p.Y(0.66)
    for k in (-1, 0, 1):
        p.add(line(Xf(), [(px + 16 + k * 2, py - 14 + k * 9), (px + 30 + k * 4, py - 22 + k * 13)], 2.6))
    ag(p, AG_TEAL, d.get('ask_agent_u', 0.62), 0.66, 0.42, 'happy', 'up', look=-6)
    p.add(sfx('ポン', ax + 22, ay - 40, 16, SUN_L, rot=12, seed=4, step=17))
    b = d['ask']
    say(p, b.get('x', 0.71), b.get('y', 0.25), b.get('w', 158), b.get('h', 92), b.get('tail', (0.47, 0.42)), b['lines'],
        fs=b.get('fs', 15), seed=d['n'] * 3 + 1)


def panel_talk(p, d):
    """2 Agents talk: the agents chatter (ワイワイ), and two of them find a match (the double bond)."""
    bgc = d['bg'][1]
    p.bg(bgc)
    if bgc == SKY:
        p.add(confetti(p.x0, p.y0, p.x1, p.y1, 22, seed=d['n'] * 5))
    p.add(rays(p.X(0.5), p.Y(0.62), 40, 260, 28, tint(bgc, 0.25), seed=d['n']))
    sx, sy = d.get('talk_sfx_at', (0.07, 0.14))
    p.add(sfx(d.get('talk_sfx', 'ワイワイ'), p.X(sx), p.Y(sy), 24, '#FF4A3A' if bgc not in (TOMATO, MAGENTA) else SUN_L,
              rot=-8, seed=d['n'], step=21))
    L = d['talk']   # list of dict(c, u, v, s, expr, arms, b=(x, y, w, h, lines) or None)
    for (i, j) in d.get('bonds', [(0, 1)]):
        A, B = L[i], L[j]
        p.add(double_bond(p.X(A['u']), p.Y(A['v']), p.X(B['u']), p.Y(B['v']), lw=4.6, gap=6,
                          inset=50 * min(A.get('s', 0.44), B.get('s', 0.44)) + 8, spark=CORAL))
    for i, A in enumerate(L):
        ag(p, A['c'], A['u'], A['v'], A.get('s', 0.44), A.get('expr', 'talk'), A.get('arms', 'side'),
           look=A.get('look', 0))
        if A.get('mark'):
            p.add(marks(p.X(A['u']) + 24, p.Y(A['v']) - 28, A['mark'], 0.6, color=WHITE))
    for i, A in enumerate(L):
        bb = A.get('b')
        if bb:
            x, y, w, h, lines = bb
            tail = A.get('tail', (A['u'], A['v'] - 0.08))
            say(p, x, y, w, h, tail, lines, fs=12.5, seed=d['n'] * 11 + i, lw=2.6)


def panel_yes(p, d):
    """3 You say yes: the one question, with Yes / Not this time; you press Yes."""
    bgc = d['bg'][2]
    p.bg(bgc)
    if bgc == SKY:
        p.add(confetti(p.x0, p.y0, p.x1, p.y1, 30, seed=d['n'] * 13))
    else:
        p.add(rays(p.X(0.42), p.Y(0.5), 60, 420, 34, tint(bgc, 0.22), seed=d['n'] + 4))
    q = d['q']
    cw = q.get('w', 300)
    ch = q.get('h', 100)
    hx, hy = p.X(0.115), p.Y(0.47)
    cx0 = hx + 44
    cy0 = hy + 55 - ch
    yx, yy = qcard(p, cx0, cy0, cw, ch, q['lines'], yes=q.get('yes', 'Yes'), fs=q.get('fs', 14), rot=-1.2, left=True)
    p.add(person(CAST[d['you']], Xf(hx, hy, 0.5), 'press_r', d.get('yes_expr', 'happy'), 5, lw=LW))
    p.add(marks(hx - 4, hy - 50, 'excl', 0.8))
    p.add(sfx('ポチッ', yx - 10, yy + 40, 18, SUN_L if bgc != SUN else WHITE, rot=-10, seed=3, step=17))
    ag(p, AG_TEAL, 0.89, 0.62, 0.44, 'happy', 'up')
    p.add(marks(p.X(0.89) + 32, p.Y(0.62) - 38, 'heart', 0.7))
    p.add(sfx(d.get('yes_sfx', 'ドキドキ'), cx0 + cw + 22, p.Y(0.22), 18, PINK if bgc != MAGENTA else SUN_L, rot=8,
              seed=5, step=17))


# ------------------------------------------------------------------ case 1: poker

def poker_then(p, d):
    p.bg(TOMATO)
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1 - 40, seed=4, color='#F06A4A', gap=26))
    p.add(frame(p.X(0.83), p.Y(0.08), 50, 56, '#2E7FD9', '#FFE9A8'))
    p.add(lamp(p.X(0.5), p.Y(0.06)))
    p.add(f'<path d="M {f(p.X(0.47))} {f(p.Y(0.15))} L {f(p.X(0.35))} {f(p.Y(0.7))} L {f(p.X(0.65))} {f(p.Y(0.7))} '
          f'L {f(p.X(0.53))} {f(p.Y(0.15))} Z" fill="#FFF3A8" opacity="0.4"></path>')
    s = 0.52
    hy = 0.36
    who(p, 'ana', 0.15, hy + 0.03, s, 'cards', 'grin', look=6)
    who(p, 'theo', 0.38, hy - 0.01, s, 'up', 'big', look=3)
    who(p, 'rin', 0.62, hy + 0.01, s, 'pump', 'happy', look=-3)
    who(p, 'kofi', 0.86, hy + 0.03, s, 'thumb', 'happy', look=-6)
    p.add(poker_table(p, p.x0, p.Y(0.7), p.x1, p.y1))
    p.add(card(p.X(0.14), p.Y(0.86), -14, 'heart'), card(p.X(0.175), p.Y(0.85), 8, 'spade'),
          card(p.X(0.47), p.Y(0.84), -6, 'back'), card(p.X(0.5), p.Y(0.85), 6, 'back'), card(p.X(0.53), p.Y(0.84), 14, 'heart'),
          card(p.X(0.88), p.Y(0.87), 12, 'spade'))
    p.add(chips(p.X(0.3), p.Y(0.92), 4, '#E8402E'), chips(p.X(0.33), p.Y(0.95), 3, WHITE),
          chips(p.X(0.72), p.Y(0.92), 5, '#2E6FD0'), chips(p.X(0.75), p.Y(0.95), 2, SUN))
    ay = 0.88
    ag(p, '#FFD23F', 0.035, ay, 0.24, 'happy', 'up')
    ag(p, '#3FA0FF', 0.965, ay, 0.24, 'happy', 'up')
    ag(p, AG_TEAL, 0.56, ay + 0.02, 0.26, 'happy', 'wave')
    ag(p, '#8BD34A', 0.41, ay + 0.02, 0.26, 'grin', 'wave')
    p.add(double_bond(p.X(0.41), p.Y(ay + 0.02), p.X(0.56), p.Y(ay + 0.02), lw=4, gap=5, inset=18))
    p.add(sfx('ワイワイ', p.X(0.235), p.Y(0.12), 24, SUN_L, rot=-6, seed=8, step=22))
    caption(p, p.X(0.02), p.Y(0.05), 120, 28, ['Friday, 8:30.'], fs=15, rot=-2)


def poker_gag(p, d):
    p.bg(NAVY)
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=2, color='#3D4FA8', gap=12))
    p.add(spotlight(p.X(0.4), p.y0, p.y1, 18, 46, '#BFD4FF', 0.26))
    p.add(sfx('ズーン…', p.X(0.06), p.Y(0.42), 28, '#3FD0F5', rot=-3, seed=2, step=26))
    ag(p, AG_TEAL, 0.4, 0.6, 0.36, 'gloom', 'side')
    p.add(chips(p.X(0.47), p.Y(0.9), 1, WHITE))
    p.add(chips(p.X(0.8), p.Y(0.92), 7, '#E8402E'), chips(p.X(0.85), p.Y(0.94), 5, SUN))
    ag(p, '#8BD34A', 0.68, 0.62, 0.34, 'grin', 'up')
    p.add(marks(p.X(0.68) + 28, p.Y(0.62) - 30, 'note', 0.7, color=WHITE))
    say(p, 0.93, 0.36, 66, 44, (0.87, 0.6), ['Just', 'chips!'], fs=12, seed=9, lw=2.6)


def poker_deco(p):
    return (frame(p.X(0.05), p.Y(0.08), 46, 38, SUN, '#9AD7F5') +
            sofa(p.X(-0.04), p.Y(0.6), p.X(0.62), p.y1 + 10, '#6DB83F'))


# ------------------------------------------------------------------ case 2: watch party

def watch_deco(p):
    return (window(p.X(0.05), p.Y(0.07), 60, 50, '#27357F') + ell(Xf(p.X(0.05) + 42, p.Y(0.07) + 14), 0, 0, 6, 6, SUN_L) +
            sofa(p.X(-0.04), p.Y(0.6), p.X(0.62), p.y1 + 10, '#F5B51E'))


def watch_then(p, d):
    p.bg(NAVY)
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=7, color='#33449A', gap=16))
    # the glow of the screen (the screen is where we stand)
    p.add(f'<path d="M {f(p.X(0.1))} {f(p.y1 + 5)} L {f(p.X(0.3))} {f(p.Y(0.05))} L {f(p.X(0.7))} {f(p.Y(0.05))} '
          f'L {f(p.X(0.9))} {f(p.y1 + 5)} Z" fill="#9FE3FF" opacity="0.18"></path>')
    p.add(sofa(p.X(0.02), p.Y(0.5), p.X(0.98), p.y1 + 10, '#B85CE0'))
    s = 0.46
    hy = 0.38
    who(p, 'x_afro', 0.1, hy + 0.04, s * 0.95, 'down', 'o', look=4)
    who(p, 'jo', 0.29, hy, s, 'point', 'big', look=4)
    who(p, 'mei', 0.5, hy - 0.02, s * 1.04, 'up', 'big', look=0)
    who(p, 'kim', 0.71, hy, s, 'hold', 'happy', look=-4, prop=lambda xf: popcorn(*xf.p(0, 112), xf.s * 1.3))
    who(p, 'x_buzz', 0.9, hy + 0.04, s * 0.95, 'down', 'wow', look=-4)
    p.add(sofa_arm(p.X(0.02), p.Y(0.7), 90, '#B85CE0', 1), sofa_arm(p.X(0.98), p.Y(0.7), 90, '#B85CE0', -1))
    ag(p, '#FF8A1E', 0.39, 0.13, 0.22, 'happy', 'up')
    ag(p, AG_TEAL, 0.61, 0.13, 0.22, 'happy', 'up')
    p.add(double_bond(p.X(0.39), p.Y(0.13), p.X(0.61), p.Y(0.13), lw=4, gap=5, inset=16))
    p.add(sfx('ドキドキ', p.X(0.69), p.Y(0.2), 22, PINK, rot=8, seed=4, step=21))
    caption(p, p.X(0.02), p.Y(0.05), 140, 28, ['Saturday, 7:00.'], fs=15, rot=-2)


def watch_gag(p, d):
    p.bg(PINK)
    p.add(rays(p.X(0.5), p.Y(0.6), 30, 400, 30, '#F7B3C9', seed=3))
    ag(p, AG_TEAL, 0.44, 0.6, 0.36, 'mmph', 'side', look=4)
    # the orange agent's arms over the teal agent's mouth
    ag(p, '#FF8A1E', 0.6, 0.6, 0.36, 'grin', 'none', look=-4)
    X0, Y0 = p.X(0.6), p.Y(0.6)
    p.add(tube(Xf(), [(X0 - 14, Y0 + 2), (X0 - 34, Y0 + 4), (p.X(0.44) + 6, p.Y(0.6) + 6)], 9, '#FF8A1E', 2.6))
    p.add(sfx('ムグッ', p.X(0.12), p.Y(0.5), 26, '#FF4A3A', rot=-6, seed=6, step=25))
    p.add(marks(p.X(0.44) - 24, p.Y(0.6) - 26, 'sweat', 0.6))
    say(p, 0.84, 0.4, 104, 46, (0.68, 0.5), ['No', 'spoilers!'], fs=12.5, seed=12, lw=2.6)


# ------------------------------------------------------------------ case 3: language exchange

def lang_deco(p):
    return (frame(p.X(0.06), p.Y(0.08), 42, 50, MAGENTA, '#FFF4DC') +
            f'<text x="{f(p.X(0.06) + 21)}" y="{f(p.Y(0.08) + 33)}" text-anchor="middle" font-family="{FONT_SFX}" '
            f'font-size="18" fill="{INK}">あ</text>' +
            sofa(p.X(-0.04), p.Y(0.6), p.X(0.62), p.y1 + 10, '#2E7FD9'))


def lang_then(p, d):
    p.bg(SUN)
    p.add(vstripes(p.x0, p.y0, p.x1, p.Y(0.7), seed=9, color='#F8C64A', gap=22))
    p.add(window(p.X(0.4), p.Y(0.08), 110, 70, SKY_L))
    p.add(path(f'M {f(p.X(0.4) - 8)} {f(p.Y(0.08) - 6)} L {f(p.X(0.4) + 118)} {f(p.Y(0.08) - 6)}', 'none', INK, 5))
    s = 0.6
    who(p, 'lucas', 0.25, 0.4, s, 'table', 'talk', look=9)
    who(p, 'ken', 0.75, 0.4, s, 'table', 'happy', look=-9)
    # café table
    p.add(path(f'M {f(p.X(0.08))} {f(p.Y(0.74))} L {f(p.X(0.92))} {f(p.Y(0.74))} L {f(p.X(0.92))} {f(p.Y(0.82))} '
               f'L {f(p.X(0.08))} {f(p.Y(0.82))} Z', '#C98A4A', INK, LW))
    p.add(path(f'M {f(p.X(0.47))} {f(p.Y(0.82))} L {f(p.X(0.53))} {f(p.Y(0.82))} L {f(p.X(0.55))} {f(p.y1 + 5)} '
               f'L {f(p.X(0.45))} {f(p.y1 + 5)} Z', '#A86E36', INK, 3))
    p.add(mug(p.X(0.4), p.Y(0.66), 0.9, WHITE), mug(p.X(0.6), p.Y(0.66), 0.9, '#55B9EC'))
    ag(p, AG_TEAL, 0.07, 0.88, 0.22, 'happy', 'wave')
    ag(p, '#55B9EC', 0.93, 0.88, 0.22, 'happy', 'wave')
    say(p, 0.38, 0.2, 82, 44, (0.31, 0.36), ['日本語'], fs=17, seed=21)
    say(p, 0.62, 0.2, 84, 44, (0.69, 0.36), ['English'], fs=16, seed=22)
    p.add(sfx('ペラペラ', p.X(0.73), p.Y(0.13), 18, '#FF4A3A', rot=6, seed=7, step=17))
    caption(p, p.X(0.02), p.Y(0.05), 140, 28, ['Thursday, 7:00.'], fs=15, rot=-2)


def lang_gag(p, d):
    p.bg(TOMATO)
    p.add(rays(p.X(0.5), p.Y(0.55), 30, 400, 30, '#F06A4A', seed=8))
    ag(p, AG_TEAL, 0.43, 0.66, 0.34, 'x', 'side', rot=38)
    ag(p, '#55B9EC', 0.57, 0.66, 0.34, 'x', 'side', rot=-38)
    for k, (x, y) in enumerate([(0.47, 0.18), (0.53, 0.22), (0.5, 0.1)]):
        p.add(sparkle(p.X(x), p.Y(y), 7, SUN_L, 2.2))
    p.add(sfx('ゴツン', p.X(0.12), p.Y(0.5), 28, SUN_L, rot=-6, seed=6, step=26))
    say(p, 0.85, 0.4, 112, 46, (0.68, 0.56), ['After', 'you!'], fs=12.5, seed=13, lw=2.6)


# ------------------------------------------------------------------ case 4: climbing

def climb_deco(p):
    return (holds(p.X(0.02), p.Y(0.05), p.X(0.98), p.Y(0.9), 14, seed=31))


def climb_then(p, d):
    p.bg('#8FD0F2')
    # wall panels
    for k in range(1, 5):
        x = p.X(k / 5)
        p.add(line(Xf(), [(x, p.y0), (x + 6, p.y1)], 2.2, '#5FA9D6'))
    p.add(holds(p.X(0.02), p.Y(0.04), p.X(0.98), p.Y(0.84), 26, seed=12))
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.9))} L {f(p.x1 + 5)} {f(p.Y(0.9))} L {f(p.x1 + 5)} {f(p.y1 + 5)} '
               f'L {f(p.x0 - 5)} {f(p.y1 + 5)} Z', '#2E6FD0', INK, LW))
    s = 0.4
    p.add(person(CAST['kai'], Xf(p.X(0.33), p.Y(0.26), s), 'climb', 'big', 6, lw=LW, full=True, legs_kind='climb'))
    p.add(person(CAST['maya'], Xf(p.X(0.66), p.Y(0.3), s), 'climb2', 'happy', -6, lw=LW, full=True,
                 legs_kind='climb2'))
    ag(p, AG_TEAL, 0.12, 0.8, 0.24, 'happy', 'up')
    ag(p, '#F25C8A', 0.88, 0.8, 0.24, 'happy', 'up')
    p.add(sfx('ガシッ', p.X(0.45), p.Y(0.12), 22, '#FF4A3A', rot=-8, seed=9, step=21))
    caption(p, p.X(0.02), p.Y(0.05), 140, 28, ['Saturday, 9:00.'], fs=15, rot=-2)


def climb_gag(p, d):
    p.bg(GRASS)
    p.add(flecks(p.x0, p.y0, p.x1, p.y1, 40, seed=4))
    # a hold at the top and the teal agent hanging on
    p.add(holds(p.X(0.32), p.Y(0.06), p.X(0.34), p.Y(0.08), 1, seed=5))
    X, Y = p.X(0.33), p.Y(0.1)
    p.add(tube(Xf(), [(X, Y + 2), (X + 2, Y + 30)], 8, AG_TEAL, 2.6))
    ag(p, AG_TEAL, 0.335, 0.6, 0.3, 'wobble', 'side', sweat=True)
    p.add(path(f'M {f(p.X(0.55))} {f(p.Y(0.92))} L {f(p.X(0.85))} {f(p.Y(0.92))} L {f(p.X(0.85))} {f(p.y1 + 5)} '
               f'L {f(p.X(0.55))} {f(p.y1 + 5)} Z', '#2E6FD0', INK, 3))
    ag(p, '#F25C8A', 0.7, 0.56, 0.32, 'happy', 'up')
    p.add(marks(p.X(0.7) - 30, p.Y(0.82), 'motion', 0.6, rot=-90))
    p.add(sfx('ぽよん', p.X(0.83), p.Y(0.42), 22, SUN_L, rot=8, seed=3, step=21))
    p.add(sfx('プルプル', p.X(0.05), p.Y(0.5), 18, WHITE, rot=-6, seed=2, step=17))


# ------------------------------------------------------------------ case 5: moving out

def moving_deco(p):
    return (box(p.X(0.08), p.Y(0.74), 52, 40, -4) + box(p.X(0.14), p.Y(0.5), 44, 34, 6) +
            box(p.X(0.88), p.Y(0.86), 56, 44, 3))


def moving_then(p, d):
    p.bg(SKY)
    p.add(confetti(p.x0, p.y0, p.x1, p.Y(0.6), 18, seed=41))
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.78))} L {f(p.x1 + 5)} {f(p.Y(0.74))} L {f(p.x1 + 5)} {f(p.y1 + 5)} '
               f'L {f(p.x0 - 5)} {f(p.y1 + 5)} Z', GRASS, INK, LW))
    p.add(flecks(p.x0, p.Y(0.8), p.x1, p.y1, 30, seed=9))
    # house front with the door
    p.add(path(f'M {f(p.X(0.36))} {f(p.Y(0.02))} L {f(p.X(0.64))} {f(p.Y(0.02))} L {f(p.X(0.64))} {f(p.Y(0.78))} '
               f'L {f(p.X(0.36))} {f(p.Y(0.78))} Z', '#FFF4DC', INK, LW))
    p.add(door(p.X(0.42), p.Y(0.14), p.w * 0.16, p.h * 0.64))
    s = 0.42
    p.add(person(CAST['omar'], Xf(p.X(0.5), p.Y(0.3), s), 'wave', 'happy', 0, lw=LW, full=True))
    # Sam rides off with the bike, Lee carries the desk
    p.add(bike(p.X(0.17), p.Y(0.84), 0.62, True))
    p.add(person(CAST['sam'], Xf(p.X(0.19), p.Y(0.33), s), 'wave_l', 'happy', -6, lw=LW, full=True, legs_kind='walk'))
    p.add(person(CAST['lee'], Xf(p.X(0.82), p.Y(0.34), s), 'hold_up', 'big', 6, lw=LW, full=True, legs_kind='walk',
                 prop_over=lambda xf: desk(*xf.p(0, -6), 0.62, -4)))
    ag(p, AG_TEAL, 0.62, 0.9, 0.2, 'happy', 'wave')
    ag(p, '#8BD34A', 0.3, 0.92, 0.2, 'happy', 'up')
    ag(p, '#FF8A6B', 0.95, 0.9, 0.2, 'happy', 'up')
    p.add(sfx('バイバイ', p.X(0.67), p.Y(0.12), 20, SUN_L, rot=6, seed=4, step=19))
    caption(p, p.X(0.02), p.Y(0.05), 132, 28, ['Sunday, 11:00.'], fs=15, rot=-2)


def moving_gag(p, d):
    p.bg('#FFFFFF')
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.78))} L {f(p.x1 + 5)} {f(p.Y(0.76))}', 'none', INK, 3))
    ag(p, AG_TEAL, 0.52, 0.58, 0.34, 'smile', 'side')
    # dust bunny
    p.add(path(catmull([(p.X(0.74) + math.cos(t) * 12, p.Y(0.82) + math.sin(t) * 7) for t in
                        [i * math.pi / 4 for i in range(8)]]), '#C8C8D0', INK, 2.2))
    p.add(sfx('シーン…', p.X(0.1), p.Y(0.46), 26, '#9FC4F2', rot=0, seed=1, step=26, wob=1))
    p.add(path(f'M {f(p.X(0.86))} {f(p.Y(0.2))} L {f(p.X(0.98))} {f(p.Y(0.2))} L {f(p.X(0.98))} {f(p.Y(0.6))} '
               f'L {f(p.X(0.86))} {f(p.Y(0.6))} Z', '#F4F1EA', INK, 2.6))


# ------------------------------------------------------------------ case 6: new in town

def newtown_deco(p):
    return (window(p.X(0.04), p.Y(0.07), 56, 46, SKY_L) +
            box(p.X(0.9), p.Y(0.88), 50, 40, 4))


def newtown_front(p):
    return suitcase(p.X(0.1), p.Y(0.86), 0.62, '#E8402E')


def newtown_then(p, d):
    p.bg(TOMATO)
    p.add(vstripes(p.x0, p.y0, p.x1, p.Y(0.7), seed=13, color='#F0613F', gap=24))
    p.add(string_lights(p.x0 - 4, p.x1 + 4, p.Y(0.06), sag=16, n=12))
    s = 0.44
    hy = 0.4
    xs = [0.09, 0.255, 0.42, 0.58, 0.745, 0.91]
    ppl = [('x_red', 'smile', 'table'), ('priya', 'big', 'up'), ('noa', 'happy', 'hold_up'),
           ('x_cap', 'grin', 'table'), ('x_afro', 'happy', 'thumb'), ('x_buzz', 'talk', 'table')]
    looks = [6, 4, 0, -2, -4, -6]
    for i, (k, e, pose) in enumerate(ppl):
        prop = None
        if pose == 'hold_up':
            prop = None
        who(p, k, xs[i], hy + (0.03 if i % 2 else 0), s, pose, e, look=looks[i],
            prop_over=(lambda xf: dish(*xf.p(0, -4), xf.s * 1.7, '#FF8A1E', 3)) if pose == 'hold_up' else None)
    # long table with dishes
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.72))} L {f(p.x1 + 5)} {f(p.Y(0.72))} L {f(p.x1 + 5)} {f(p.y1 + 5)} '
               f'L {f(p.x0 - 5)} {f(p.y1 + 5)} Z', WHITE, INK, LW))
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.8))} L {f(p.x1 + 5)} {f(p.Y(0.8))}', 'none', '#E8402E', 3))
    foods = ['#8BD34A', '#E8402E', '#FFD23F', '#B85CE0', '#FF8A1E']
    for i, u in enumerate([0.13, 0.3, 0.62, 0.79, 0.95]):
        p.add(dish(p.X(u), p.Y(0.84), 0.9, foods[i], i + 5))
    ag(p, AG_TEAL, 0.47, 0.9, 0.2, 'happy', 'wave')
    ag(p, '#B85CE0', 0.37, 0.9, 0.2, 'happy', 'wave')
    p.add(double_bond(p.X(0.37), p.Y(0.9), p.X(0.47), p.Y(0.9), lw=3.6, gap=4.5, inset=13))
    p.add(sfx('ワイワイ', p.X(0.68), p.Y(0.2), 20, SUN_L, rot=6, seed=11, step=19))
    caption(p, p.X(0.02), p.Y(0.12), 124, 28, ['Sunday, 6:00.'], fs=15, rot=-2)


def newtown_gag(p, d):
    p.bg(SKY_L)
    p.add(mountain(p.X(0.55), p.X(0.95), p.Y(0.8), p.Y(0.08), '#4FA83A'))
    p.add(mountain(p.X(0.72), p.X(1.08), p.Y(0.8), p.Y(0.26), '#6DB83F', snow=False))
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.8))} L {f(p.x1 + 5)} {f(p.Y(0.78))} L {f(p.x1 + 5)} {f(p.y1 + 5)} '
               f'L {f(p.x0 - 5)} {f(p.y1 + 5)} Z', GRASS, INK, 3))
    for k, (u, c) in enumerate([(0.3, AG_TEAL), (0.44, '#B85CE0')]):
        X, Y = p.X(u), p.Y(0.62)
        xf = Xf(X, Y, 0.32)
        p.add(backpack(xf, '#E8402E' if k == 0 else SUN))
        p.add(agent(xf, c, 'happy', 'up' if k == 0 else 'wave', lw=ALW, antenna=False))
        p.add(hiking_hat(xf))
    p.add(sfx('ザッザッ', p.X(0.04), p.Y(0.4), 20, WHITE, rot=-6, seed=8, step=19))
    p.add(marks(p.X(0.2), p.Y(0.64), 'motion', 0.6))


# ------------------------------------------------------------------ the six cases

CASES = [
    dict(n=1, key='poker', title='Poker night', you='rin', bg=[MAGENTA, SUN, SKY], ask_deco=poker_deco,
         ask=dict(lines=['Need two more', 'for poker on', 'Friday!']),
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.4, 0.48, 118, 46, ['Poker', 'Friday night?']), look=4),
               dict(c='#8BD34A', u=0.8, v=0.56, expr='happy', arms='wave', b=(0.66, 0.22, 112, 46, ['Two seats', 'open!']),
                    look=-4),
               dict(c='#FFD23F', u=0.64, v=0.87, s=0.34, expr='talk', mark='note', look=-3)],
         q=dict(lines=["Theo's place, Friday 8:30,", "ten minutes away.", "Ana's coming too. Go?"], fs=14),
         then=poker_then, gag=poker_gag),
    dict(n=2, key='watch', title='Finale watch party', you='mei', bg=[SKY, MAGENTA, SUN], ask_deco=watch_deco,
         ask=dict(lines=['Anyone near me', 'watching the', 'new season?']),
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.4, 0.48, 120, 46, ["Mine's", 'caught up!']), look=4),
               dict(c='#FF8A1E', u=0.8, v=0.56, expr='happy', arms='wave', b=(0.64, 0.22, 122, 46, ["Jo's hosting,", 'has a projector!']),
                    look=-4),
               dict(c='#F25C8A', u=0.64, v=0.87, s=0.34, expr='talk', mark='note', look=-3)],
         q=dict(lines=["Finale party Saturday at 7 at", "Jo's, fifteen minutes away.", "Three others are going. Go?"],
                fs=13.5, w=304),
         then=watch_then, gag=watch_gag),
    dict(n=3, key='language', title='Language exchange', you='lucas', bg=[GRASS, SKY, MAGENTA], ask_deco=lang_deco,
         ask=dict(lines=['I want to', 'practise', 'Japanese!']),
         talk_sfx='ペラペラ',
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.4, 0.48, 124, 46, ['Japanese practice,', 'offers English!']), look=4),
               dict(c='#55B9EC', u=0.8, v=0.56, expr='happy', arms='wave', b=(0.64, 0.22, 116, 46, ['Ken: a native', 'speaker!']),
                    look=-4)],
         q=dict(lines=["Ken, Thursday evenings, a café", "halfway between you. Half an", "hour in each language. Go?"],
                fs=13.5, w=304),
         then=lang_then, gag=lang_gag),
    dict(n=4, key='climbing', title='Climbing partner', you='kai', bg=[SUN, MAGENTA, GRASS], ask_deco=climb_deco,
         ask=dict(lines=['Climbing partner,', 'Saturday mornings,', 'around V3!'], w=164),
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.4, 0.48, 124, 46, ['Around V3,', 'Saturday mornings?']), look=4),
               dict(c='#F25C8A', u=0.8, v=0.56, expr='happy', arms='wave', b=(0.64, 0.22, 116, 46, ['Maya climbs', 'V3 to V4!']),
                    look=-4)],
         q=dict(lines=["Maya, Saturday at 9,", "at the gym 2 km from you.", "Go?"], fs=14),
         then=climb_then, gag=climb_gag),
    dict(n=5, key='selling', title='Moving out', you='omar', bg=[TOMATO, GRASS, SKY], ask_deco=moving_deco,
         ask=dict(lines=['Sell my desk and', 'my bike, at least', '$150 for both.'], w=164),
         talk=[dict(c=AG_TEAL, u=0.2, v=0.82, b=(0.36, 0.52, 112, 46, ['Desk and bike,', 'pickup nearby!']), look=4),
               dict(c='#8BD34A', u=0.82, v=0.86, expr='happy', arms='wave', b=(0.72, 0.6, 104, 46, ['$90 for', 'the bike!']),
                    look=-4, tail=(0.8, 0.76)),
               dict(c='#FF8A6B', u=0.8, v=0.4, expr='happy', arms='wave', b=(0.52, 0.2, 104, 46, ['$70 for', 'the desk!']),
                    look=-4, tail=(0.74, 0.32))],
         talk_sfx_at=(0.05, 0.08), bonds=[(0, 1), (0, 2)],
         q=dict(lines=["$160 for both, two buyers", "within 3 km, pickups", "Sunday at 11. Accept?"], fs=14),
         then=moving_then, gag=moving_gag),
    dict(n=6, key='newintown', title='New in town', you='noa', bg=[SKY, SUN, MAGENTA], ask_deco=newtown_deco,
         ask_front=newtown_front,
         ask=dict(lines=['I just moved here.', 'Find me people who', 'like cooking and', 'hiking.'], h=104, w=164, fs=14.5),
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.4, 0.48, 124, 46, ['New here, likes', 'cooking and hiking!']), look=4),
               dict(c='#B85CE0', u=0.8, v=0.56, expr='happy', arms='wave', b=(0.62, 0.2, 128, 46, ["Priya's supper club:", 'one spot open!']),
                    look=-4)],
         q=dict(lines=["Supper club, Sunday at 6,", "six people, bring a dish.", "Go?"], fs=14),
         then=newtown_then, gag=newtown_gag),
]
