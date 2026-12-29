# ------------------------------------------------------------------ generic beat panels

def panel_ask(p, d):
    """1 You ask: you tell your agent, in your own words."""
    bgc = d['bg'][0]
    p.bg(bgc)
    deco = d.get('ask_deco')
    if deco:
        p.add(deco(p))
    if bgc == SKY:
        p.add(confetti(p.x0, p.y0, p.x1, p.y1, 22, seed=d['n'] * 7, size=(7, 12)))
    s = 0.84
    hu, hv = d.get('ask_at', (0.29, 0.44))
    HX, HY = p.X(hu), p.Y(hv)
    pose = d.get('ask_pose', 'phone_r')
    prop = None
    if pose == 'phone_r':
        def prop(xf):
            return phone(xf.sub(36, 82, 0.95, False, -10))
    p.add(person(CAST[d['you']], Xf(HX, HY, s), pose, d.get('ask_expr', 'talk'), 6, lw=LW, prop=prop))
    if d.get('ask_front'):
        p.add(d['ask_front'](p))
    px, py = HX + 36 * s, HY + 70 * s
    au = d.get('ask_agent_u', 0.68)
    ax, ay = p.X(au), p.Y(0.7)
    for k in (-1, 0, 1):
        p.add(line(Xf(), [(px + 18 + k * 2, py - 16 + k * 10), (px + 33 + k * 4, py - 24 + k * 14)], 2.8))
    ag(p, AG_TEAL, au, 0.7, 0.48, 'happy', 'up', look=-6)
    p.add(sfx('ポン', ax + 34, ay + 34, 15, SUN_L, rot=12, seed=4, step=16))
    b = d['ask']
    say(p, b.get('x', 0.73), b.get('y', 0.21), b.get('w', 160), b.get('h', 98), b.get('tail', (0.45, 0.42)), b['lines'],
        fs=b.get('fs', 15.5), seed=d['n'] * 3 + 1, lw=3.4)


def panel_talk(p, d):
    """2 Agents talk: the agents chatter (ワイワイ), and two of them find a match (the double bond)."""
    bgc = d['bg'][1]
    p.bg(bgc)
    if bgc == SKY:
        p.add(confetti(p.x0, p.y0, p.x1, p.y1, 22, seed=d['n'] * 5, size=(7, 12)))
    p.add(rays(p.X(0.5), p.Y(0.62), 40, 260, 28, tint(bgc, 0.25), seed=d['n']))
    sx, sy = d.get('talk_sfx_at', (0.12, 0.15))
    p.add(sfx(d.get('talk_sfx', 'ワイワイ'), p.X(sx), p.Y(sy), 24, '#FF4A3A' if bgc not in (TOMATO, MAGENTA) else SUN_L,
              rot=-8, seed=d['n'], step=21))
    L = d['talk']
    for (i, j) in d.get('bonds', [(0, 1)]):
        A, B = L[i], L[j]
        p.add(double_bond(p.X(A['u']), p.Y(A['v']), p.X(B['u']), p.Y(B['v']), lw=5, gap=6.5,
                          inset=50 * min(A.get('s', 0.5), B.get('s', 0.5)) + 9, spark=CORAL))
    for i, A in enumerate(L):
        ag(p, A['c'], A['u'], A['v'], A.get('s', 0.5), A.get('expr', 'talk'), A.get('arms', 'side'),
           look=A.get('look', 0))
        if A.get('mark'):
            p.add(marks(p.X(A['u']) + 26, p.Y(A['v']) - 30, A['mark'], 0.62, color=WHITE))
    for i, A in enumerate(L):
        bb = A.get('b')
        if bb:
            x, y, w, h, lines = bb
            tail = A.get('tail', (A['u'], A['v'] - 0.09))
            say(p, x, y, w, h, tail, lines, fs=13, seed=d['n'] * 11 + i, lw=2.9)


def panel_yes(p, d):
    """3 You say yes: the one question, with Yes / Not this time; you press Yes."""
    bgc = d['bg'][2]
    p.bg(bgc)
    if bgc == SKY:
        p.add(confetti(p.x0, p.y0, p.x1, p.y1, 30, seed=d['n'] * 13, size=(7, 12)))
    else:
        p.add(rays(p.X(0.42), p.Y(0.5), 60, 420, 34, tint(bgc, 0.22), seed=d['n'] + 4))
    q = d['q']
    cw = q.get('w', 300)
    ch = q.get('h', 102)
    ps = 0.56
    hx, hy = p.X(0.105), p.Y(0.47)
    by = hy + 66 * ps
    cx0 = hx + 140 * ps - 34
    cy0 = by + 22 - ch
    yx, yy = qcard(p, cx0, cy0, cw, ch, q['lines'], yes=q.get('yes', 'Yes'), fs=q.get('fs', 14), rot=-1.2, left=True)
    p.add(person(CAST[d['you']], Xf(hx, hy, ps), 'press_r', d.get('yes_expr', 'happy'), 5, lw=LW))
    p.add(marks(hx - 4, hy - 56, 'excl', 0.85))
    p.add(sfx('ポチッ', yx - 12, yy + 38, 18, SUN_L if bgc != SUN else WHITE, rot=-10, seed=3, step=17))
    ag(p, AG_TEAL, 0.895, 0.6, 0.5, 'happy', 'up')
    p.add(marks(p.X(0.895) + 34, p.Y(0.6) - 40, 'heart', 0.75))
    p.add(sfx(d.get('yes_sfx', 'ドキドキ'), cx0 + cw + 20, p.Y(0.2), 18, PINK if bgc != MAGENTA else SUN_L, rot=8,
              seed=5, step=17))


# ------------------------------------------------------------------ case 1: poker

def poker_then(p, d):
    p.bg(TOMATO)
    p.add(vstripes(p.x0, p.y0, p.x1, p.Y(0.62), seed=4, color='#F06A4A', gap=26))
    p.add(frame(p.X(0.82), p.Y(0.06), 54, 60, '#2E7FD9', '#FFE9A8'))
    p.add(lamp(p.X(0.5), p.Y(0.04)))
    p.add(f'<path d="M {f(p.X(0.47))} {f(p.Y(0.12))} L {f(p.X(0.33))} {f(p.Y(0.62))} L {f(p.X(0.67))} {f(p.Y(0.62))} '
          f'L {f(p.X(0.53))} {f(p.Y(0.12))} Z" fill="#FFF3A8" opacity="0.4"></path>')
    s = 0.62
    who(p, 'ana', 0.14, 0.34, s, 'cards', 'grin', look=6)
    who(p, 'theo', 0.38, 0.3, s, 'up', 'big', look=3)
    who(p, 'rin', 0.62, 0.32, s, 'pump', 'happy', look=-3)
    who(p, 'kofi', 0.87, 0.34, s, 'thumb', 'happy', look=-6)
    p.add(poker_table(p, p.x0, p.Y(0.6), p.x1, p.y1))
    p.add(card(p.X(0.1), p.Y(0.8), -14, 'heart', 1.2), card(p.X(0.14), p.Y(0.79), 8, 'spade', 1.2),
          card(p.X(0.3), p.Y(0.73), -4, 'back', 1.1), card(p.X(0.34), p.Y(0.73), 4, 'back', 1.1),
          card(p.X(0.38), p.Y(0.73), 10, 'heart', 1.1))
    p.add(chips(p.X(0.21), p.Y(0.92), 4, '#E8402E', 1.1), chips(p.X(0.245), p.Y(0.95), 3, WHITE, 1.1),
          chips(p.X(0.55), p.Y(0.9), 5, '#2E6FD0', 1.1))
    ay = 0.88
    ag(p, '#FFD23F', 0.05, 0.92, 0.3, 'happy', 'up')
    ag(p, '#8BD34A', 0.34, ay, 0.34, 'grin', 'wave', look=4)
    ag(p, AG_TEAL, 0.47, ay, 0.34, 'happy', 'wave', look=-4)
    p.add(double_bond(p.X(0.34), p.Y(ay), p.X(0.47), p.Y(ay), lw=4.4, gap=5.5, inset=22))
    p.add(sfx('ワイワイ', p.X(0.25), p.Y(0.11), 26, SUN_L, rot=-6, seed=8, step=24))
    caption(p, p.X(0.015), p.Y(0.035), 122, 30, ['Friday, 8:30.'], fs=15.5, rot=-2)


def poker_gag(p, d):
    p.bg(NAVY)
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=2, color='#3D4FA8', gap=11))
    p.add(spotlight(p.X(0.3), p.y0, p.y1, 12, 34, '#BFD4FF', 0.28))
    p.add(sfx('ズーン…', p.X(0.07), p.Y(0.2), 19, '#3FD0F5', rot=-3, seed=2, step=18))
    ag(p, AG_TEAL, 0.3, 0.68, 0.34, 'gloom', 'side')
    p.add(chips(p.X(0.88), p.Y(0.92), 6, '#E8402E', 0.8), chips(p.X(0.95), p.Y(0.95), 4, SUN, 0.8))
    ag(p, '#8BD34A', 0.72, 0.62, 0.3, 'grin', 'up')
    p.add(marks(p.X(0.72) + 22, p.Y(0.62) - 26, 'note', 0.55, color=WHITE))


def poker_deco(p):
    return (frame(p.X(0.05), p.Y(0.07), 46, 38, SUN, '#9AD7F5') +
            sofa(p.X(-0.04), p.Y(0.62), p.X(0.62), p.y1 + 10, '#6DB83F'))


# ------------------------------------------------------------------ case 2: watch party

def watch_deco(p):
    return (window(p.X(0.05), p.Y(0.06), 60, 50, '#27357F') + ell(Xf(p.X(0.05) + 42, p.Y(0.06) + 14), 0, 0, 6, 6, SUN_L) +
            sofa(p.X(-0.04), p.Y(0.62), p.X(0.62), p.y1 + 10, '#F5B51E'))


def watch_then(p, d):
    p.bg(NAVY)
    p.add(vstripes(p.x0, p.y0, p.x1, p.y1, seed=7, color='#33449A', gap=16))
    p.add(f'<path d="M {f(p.X(0.06))} {f(p.y1 + 5)} L {f(p.X(0.3))} {f(p.Y(0.02))} L {f(p.X(0.7))} {f(p.Y(0.02))} '
          f'L {f(p.X(0.94))} {f(p.y1 + 5)} Z" fill="#9FE3FF" opacity="0.16"></path>')
    p.add(sofa(p.X(0.02), p.Y(0.42), p.X(0.98), p.y1 + 10, '#B85CE0'))
    s = 0.55
    who(p, 'x_afro', 0.1, 0.35, s * 0.95, 'down', 'o', look=4)
    who(p, 'jo', 0.29, 0.31, s, 'point', 'big', look=4)
    who(p, 'mei', 0.5, 0.28, s * 1.05, 'up', 'big', look=0)
    who(p, 'kim', 0.71, 0.31, s, 'hold', 'happy', look=-4, prop=lambda xf: popcorn(*xf.p(0, 112), xf.s * 1.3))
    who(p, 'x_buzz', 0.9, 0.35, s * 0.95, 'down', 'wow', look=-4)
    p.add(path(f'M {f(p.X(0.01))} {f(p.Y(0.64))} Q {f(p.X(0.5))} {f(p.Y(0.61))} {f(p.X(0.99))} {f(p.Y(0.64))} '
               f'L {f(p.X(0.99))} {f(p.y1 + 6)} L {f(p.X(0.01))} {f(p.y1 + 6)} Z', '#A04CC8', INK, LW))
    for u in (0.2, 0.4, 0.6, 0.8):
        p.add(line(Xf(), [(p.X(u), p.Y(0.65)), (p.X(u) + 2, p.y1)], 2.2))
    p.add(sofa_arm(p.X(0.02), p.Y(0.55), 140, '#B85CE0', 1), sofa_arm(p.X(0.98), p.Y(0.55), 140, '#B85CE0', -1))
    ag(p, '#FF8A1E', 0.3, 0.84, 0.34, 'happy', 'up', look=4)
    ag(p, AG_TEAL, 0.46, 0.84, 0.34, 'happy', 'up', look=-4)
    p.add(double_bond(p.X(0.3), p.Y(0.84), p.X(0.46), p.Y(0.84), lw=4.4, gap=5.5, inset=22))
    p.add(sfx('ドキドキ', p.X(0.76), p.Y(0.09), 22, PINK, rot=8, seed=4, step=21))
    caption(p, p.X(0.015), p.Y(0.035), 146, 30, ['Saturday, 7:00.'], fs=15.5, rot=-2)


def watch_gag(p, d):
    p.bg(PINK)
    p.add(rays(p.X(0.5), p.Y(0.6), 20, 260, 24, '#F7B3C9', seed=3))
    ag(p, AG_TEAL, 0.4, 0.64, 0.4, 'mmph', 'up', look=5)
    ag(p, '#FF8A1E', 0.7, 0.64, 0.4, 'grin', 'none', look=-6)
    X0, Y0 = p.X(0.7), p.Y(0.64)
    tx, ty = p.X(0.4) + 3, p.Y(0.64) + 8
    p.add(tube(Xf(), [(X0 - 17, Y0 + 6), (tx + 9, ty + 1)], 9, '#FF8A1E', 2.8))
    p.add(ell(Xf(tx, ty), 0, 0, 9, 8, '#FF8A1E', 2.8))
    p.add(sfx('ムグッ', p.X(0.08), p.Y(0.22), 19, '#FF4A3A', rot=-6, seed=6, step=18))
    p.add(marks(p.X(0.4) - 26, p.Y(0.64) - 22, 'sweat', 0.6))


# ------------------------------------------------------------------ case 3: language exchange

def lang_deco(p):
    return (frame(p.X(0.06), p.Y(0.07), 42, 50, MAGENTA, '#FFF4DC') +
            f'<text x="{f(p.X(0.06) + 21)}" y="{f(p.Y(0.07) + 33)}" text-anchor="middle" font-family="{FONT_SFX}" '
            f'font-size="18" fill="{INK}">あ</text>' +
            sofa(p.X(-0.04), p.Y(0.62), p.X(0.62), p.y1 + 10, '#2E7FD9'))


def lang_then(p, d):
    p.bg(SUN)
    p.add(vstripes(p.x0, p.y0, p.x1, p.Y(0.66), seed=9, color='#F8C64A', gap=22))
    p.add(frame(p.X(0.44), p.Y(0.05), 64, 52, '#2E7FD9', '#9AD7F5'))
    s = 0.72
    who(p, 'lucas', 0.22, 0.36, s, 'table', 'talk', look=9)
    who(p, 'ken', 0.76, 0.36, s, 'table', 'happy', look=-9)
    p.add(path(f'M {f(p.X(0.47))} {f(p.Y(0.84))} L {f(p.X(0.53))} {f(p.Y(0.84))} L {f(p.X(0.55))} {f(p.y1 + 5)} '
               f'L {f(p.X(0.45))} {f(p.y1 + 5)} Z', '#A86E36', INK, 3))
    p.add(path(f'M {f(p.X(0.02))} {f(p.Y(0.66))} L {f(p.X(0.98))} {f(p.Y(0.66))} L {f(p.X(0.98))} {f(p.Y(0.84))} '
               f'L {f(p.X(0.02))} {f(p.Y(0.84))} Z', '#C98A4A', INK, LW))
    p.add(line(Xf(), [(p.X(0.03), p.Y(0.73)), (p.X(0.97), p.Y(0.73))], 2.2, '#8A5526'))
    p.add(mug(p.X(0.32), p.Y(0.59), 1.0, WHITE), mug(p.X(0.58), p.Y(0.59), 1.0, '#55B9EC'))
    ag(p, AG_TEAL, 0.405, 0.58, 0.27, 'happy', 'wave')
    ag(p, '#55B9EC', 0.495, 0.58, 0.27, 'happy', 'wave')
    p.add(double_bond(p.X(0.405), p.Y(0.58), p.X(0.495), p.Y(0.58), lw=3.8, gap=4.6, inset=16))
    say(p, 0.39, 0.25, 86, 46, (0.31, 0.4), ['日本語'], fs=18, seed=21)
    say(p, 0.62, 0.3, 90, 46, (0.69, 0.42), ['English'], fs=17, seed=22)
    p.add(sfx('ペラペラ', p.X(0.74), p.Y(0.1), 20, '#FF4A3A', rot=6, seed=7, step=19))
    caption(p, p.X(0.015), p.Y(0.035), 150, 30, ['Thursday, 7:00.'], fs=15.5, rot=-2)


def lang_gag(p, d):
    p.bg(TOMATO)
    p.add(rays(p.X(0.5), p.Y(0.55), 20, 260, 24, '#F06A4A', seed=8))
    ag(p, AG_TEAL, 0.41, 0.7, 0.38, 'x', 'side', rot=42)
    ag(p, '#55B9EC', 0.59, 0.7, 0.38, 'x', 'side', rot=-42)
    for (x, y, r) in [(0.46, 0.2, 6), (0.54, 0.24, 7), (0.5, 0.1, 5)]:
        p.add(sparkle(p.X(x), p.Y(y), r, SUN_L, 2.2))
    p.add(sfx('ゴツン', p.X(0.08), p.Y(0.22), 18, SUN_L, rot=-6, seed=6, step=17))


# ------------------------------------------------------------------ case 4: climbing

def climb_deco(p):
    return holds(p.X(0.02), p.Y(0.05), p.X(0.98), p.Y(0.9), 14, seed=31)


def hold(X, Y, r, color, seed=1):
    rng = random.Random(seed)
    pts = []
    for i in range(7):
        t = 2 * math.pi * i / 7
        rr = r * rng.uniform(0.8, 1.15)
        pts.append((X + math.cos(t) * rr, Y + math.sin(t) * rr * 0.85))
    return path(catmull(pts), color, INK, 2.8)


def climb_then(p, d):
    p.bg('#8FD0F2')
    for k in range(1, 5):
        x = p.X(k / 5)
        p.add(line(Xf(), [(x, p.y0), (x + 6, p.y1)], 2.4, '#5FA9D6'))
    p.add(holds(p.X(0.02), p.Y(0.04), p.X(0.98), p.Y(0.8), 16, seed=12))
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.84))} L {f(p.x1 + 5)} {f(p.Y(0.84))} L {f(p.x1 + 5)} {f(p.y1 + 5)} '
               f'L {f(p.x0 - 5)} {f(p.y1 + 5)} Z', '#2E6FD0', INK, LW))
    s = 0.5
    figs = [('kai', 0.25, 0.22, 'climb', 'climb', 'big', 7), ('maya', 0.53, 0.25, 'climb2', 'climb2', 'happy', -7)]
    from ocast import POSES
    cols = ['#E8402E', SUN_L, '#B85CE0', '#8BD34A']
    for k, (key, u, v, pose, lk, e, look) in enumerate(figs):
        X, Y = p.X(u), p.Y(v)
        La, Ra, _ = POSES[pose]
        for j, (hx, hy) in enumerate((La[-1], Ra[-1])):
            p.add(hold(X + hx * s, Y + hy * s, 12, cols[(j + k) % 4], seed=k * 3 + j))
        feet = {'climb': [(-58, 232), (34, 260)], 'climb2': [(-34, 260), (58, 232)]}[lk]
        for j, (fx, fy) in enumerate(feet):
            p.add(hold(X + fx * s, Y + fy * s + 7, 10, cols[(j + k + 2) % 4], seed=k * 5 + j + 7))
        p.add(person(CAST[key], Xf(X, Y, s), pose, e, look, lw=LW, full=True, legs_kind=lk))
    p.add(path(f'M {f(p.X(0.2))} {f(p.Y(0.06))} L {f(p.X(0.2) + 34)} {f(p.Y(0.06) + 2)} L {f(p.X(0.2) + 33)} {f(p.Y(0.06) + 22)} '
               f'L {f(p.X(0.2) - 1)} {f(p.Y(0.06) + 20)} Z', WHITE, INK, 2.4))
    p.txt(f'<text x="{f(p.X(0.2) + 16.5)}" y="{f(p.Y(0.06) + 16.5)}" text-anchor="middle" font-family="{FONT_HAND}" '
          f'font-size="13" fill="{INK}" stroke="{INK}" stroke-width="0.4">V3</text>')
    ag(p, AG_TEAL, 0.12, 0.88, 0.32, 'happy', 'up', look=4)
    ag(p, '#F25C8A', 0.27, 0.88, 0.32, 'happy', 'up', look=-4)
    p.add(double_bond(p.X(0.12), p.Y(0.88), p.X(0.27), p.Y(0.88), lw=4.2, gap=5.2, inset=20))
    p.add(sfx('ガシッ', p.X(0.74), p.Y(0.12), 24, '#FF4A3A', rot=8, seed=9, step=23))
    caption(p, p.X(0.015), p.Y(0.035), 150, 30, ['Saturday, 9:00.'], fs=15.5, rot=-2)


def climb_gag(p, d):
    p.bg(GRASS)
    p.add(flecks(p.x0, p.y0, p.x1, p.y1, 26, seed=4))
    X, Y = p.X(0.42), p.Y(0.58)
    p.add(hold(X + 14, p.Y(0.1), 9, SUN_L, 5))
    p.add(tube(Xf(), [(X + 10, Y - 12), (X + 14, p.Y(0.14))], 8, AG_TEAL, 2.6))
    ag(p, AG_TEAL, 0.42, 0.58, 0.32, 'wobble', 'side', sweat=True)
    p.add(line(Xf(), [(X - 24, Y - 8), (X - 32, Y - 2)], 2.4), line(Xf(), [(X - 24, Y + 6), (X - 32, Y + 10)], 2.4))
    p.add(sfx('プルプル', p.X(0.05), p.Y(0.9), 14, WHITE, rot=-6, seed=2, step=14))
    ag(p, '#F25C8A', 0.8, 0.66, 0.28, 'happy', 'up')
    p.add(marks(p.X(0.8), p.Y(0.66) - 30, 'excl', 0.5, color=WHITE))


# ------------------------------------------------------------------ case 5: moving out

def moving_deco(p):
    return (box(p.X(0.08), p.Y(0.76), 52, 40, -4) + box(p.X(0.14), p.Y(0.52), 44, 34, 6) +
            box(p.X(0.9), p.Y(0.88), 56, 44, 3))


def moving_then(p, d):
    p.bg(SKY)
    p.add(confetti(p.x0, p.y0, p.x1, p.Y(0.56), 18, seed=41, size=(7, 12)))
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.6))} L {f(p.x1 + 5)} {f(p.Y(0.57))} L {f(p.x1 + 5)} {f(p.y1 + 5)} '
               f'L {f(p.x0 - 5)} {f(p.y1 + 5)} Z', GRASS, INK, LW))
    p.add(flecks(p.x0, p.Y(0.64), p.x1, p.y1, 34, seed=9))
    p.add(path(f'M {f(p.X(0.36))} {f(p.Y(0.0) - 5)} L {f(p.X(0.62))} {f(p.Y(0.0) - 5)} L {f(p.X(0.62))} {f(p.Y(0.6))} '
               f'L {f(p.X(0.36))} {f(p.Y(0.6))} Z', '#FFF4DC', INK, LW))
    p.add(door(p.X(0.42), p.Y(0.1), p.w * 0.14, p.h * 0.5))
    s = 0.44
    p.add(person(CAST['omar'], Xf(p.X(0.49), p.Y(0.24), s * 0.86), 'wave', 'happy', 0, lw=LW, full=True))
    p.add(person(CAST['sam'], Xf(p.X(0.23), p.Y(0.27), s), 'bike', 'happy', -6, lw=LW, full=True, legs_kind='walk'))
    p.add(bike(p.X(0.08), p.Y(0.6), 0.62, True))
    p.add(person(CAST['lee'], Xf(p.X(0.8), p.Y(0.33), s * 0.86), 'overhead', 'big', 6, lw=LW, full=True, legs_kind='walk',
                 prop_over=lambda xf: desk(*xf.p(0, -96), 0.62, 180)))
    ag(p, '#8BD34A', 0.12, 0.84, 0.3, 'happy', 'up')
    ag(p, AG_TEAL, 0.3, 0.84, 0.3, 'happy', 'wave')
    ag(p, '#FF8A6B', 0.48, 0.84, 0.3, 'happy', 'up')
    p.add(double_bond(p.X(0.12), p.Y(0.84), p.X(0.3), p.Y(0.84), lw=4, gap=5, inset=19))
    p.add(double_bond(p.X(0.3), p.Y(0.84), p.X(0.48), p.Y(0.84), lw=4, gap=5, inset=19))
    p.add(sfx('バイバイ', p.X(0.66), p.Y(0.1), 22, SUN_L, rot=6, seed=4, step=21))
    caption(p, p.X(0.015), p.Y(0.035), 140, 30, ['Sunday, 11:00.'], fs=15.5, rot=-2)


def moving_gag(p, d):
    p.bg('#FFFFFF')
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.8))} L {f(p.x1 + 5)} {f(p.Y(0.78))}', 'none', INK, 3))
    ag(p, AG_TEAL, 0.38, 0.62, 0.36, 'smile', 'side')
    p.add(path(f'M {f(p.X(0.6))} {f(p.Y(0.84))} L {f(p.X(0.94))} {f(p.Y(0.84))} L {f(p.X(0.94))} {f(p.Y(0.96))} '
               f'L {f(p.X(0.6))} {f(p.Y(0.96))} Z', 'none', '#9AA0A8', 2.6, extra=' stroke-dasharray="7 6"'))
    p.add(path(catmull([(p.X(0.76) + math.cos(t) * 10, p.Y(0.88) + math.sin(t) * 6) for t in
                        [i * math.pi / 4 for i in range(8)]]), '#C8C8D0', INK, 2.2))
    p.add(sfx('シーン…', p.X(0.08), p.Y(0.22), 18, '#9FC4F2', rot=0, seed=1, step=18, wob=1))


# ------------------------------------------------------------------ case 6: new in town

def newtown_deco(p):
    return (window(p.X(0.04), p.Y(0.06), 56, 46, SKY_L) +
            box(p.X(0.9), p.Y(0.9), 50, 40, 4))


def newtown_front(p):
    return suitcase(p.X(0.1), p.Y(0.88), 0.66, '#E8402E')


def newtown_then(p, d):
    p.bg(TOMATO)
    p.add(vstripes(p.x0, p.y0, p.x1, p.Y(0.6), seed=13, color='#F0613F', gap=24))
    p.add(string_lights(p.x0 - 4, p.x1 + 4, p.Y(0.04), sag=18, n=12))
    s = 0.54
    xs = [0.085, 0.25, 0.415, 0.585, 0.75, 0.915]
    ppl = [('x_red', 'smile', 'table'), ('priya', 'big', 'up'), ('noa', 'happy', 'overhead'),
           ('x_cap', 'grin', 'table'), ('x_afro', 'happy', 'thumb'), ('x_buzz', 'talk', 'table')]
    looks = [6, 4, 0, -2, -4, -6]
    for i, (k, e, pose) in enumerate(ppl):
        who(p, k, xs[i], 0.33 + (0.03 if i % 2 else 0), s, pose, e, look=looks[i],
            prop_over=(lambda xf: dish(*xf.p(0, -98), xf.s * 1.9, '#FF8A1E', 3)) if pose == 'overhead' else None)
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.6))} L {f(p.x1 + 5)} {f(p.Y(0.6))} L {f(p.x1 + 5)} {f(p.y1 + 5)} '
               f'L {f(p.x0 - 5)} {f(p.y1 + 5)} Z', WHITE, INK, LW))
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.66))} L {f(p.x1 + 5)} {f(p.Y(0.66))}', 'none', '#E8402E', 3.4))
    foods = ['#8BD34A', '#E8402E', '#FFD23F', '#B85CE0', '#FF8A1E']
    for i, u in enumerate([0.08, 0.2, 0.32, 0.44, 0.56]):
        p.add(dish(p.X(u), p.Y(0.74 + (0.03 if i % 2 else 0)), 0.95, foods[i], i + 5))
    ag(p, '#B85CE0', 0.16, 0.9, 0.3, 'happy', 'wave', look=4)
    ag(p, AG_TEAL, 0.32, 0.9, 0.3, 'happy', 'wave', look=-4)
    p.add(double_bond(p.X(0.16), p.Y(0.9), p.X(0.32), p.Y(0.9), lw=4.2, gap=5.2, inset=19))
    p.add(sfx('ワイワイ', p.X(0.66), p.Y(0.14), 22, SUN_L, rot=6, seed=11, step=21))
    caption(p, p.X(0.015), p.Y(0.1), 132, 30, ['Sunday, 6:00.'], fs=15.5, rot=-2)


def newtown_gag(p, d):
    p.bg(SKY_L)
    p.add(mountain(p.X(0.52), p.X(1.02), p.Y(0.78), p.Y(0.1), '#4FA83A'))
    p.add(mountain(p.X(0.78), p.X(1.2), p.Y(0.78), p.Y(0.34), '#6DB83F', snow=False))
    p.add(path(f'M {f(p.x0 - 5)} {f(p.Y(0.78))} L {f(p.x1 + 5)} {f(p.Y(0.76))} L {f(p.x1 + 5)} {f(p.y1 + 5)} '
               f'L {f(p.x0 - 5)} {f(p.y1 + 5)} Z', GRASS, INK, 3))
    for k, (u, c) in enumerate([(0.24, AG_TEAL), (0.5, '#B85CE0')]):
        xf = Xf(p.X(u), p.Y(0.64), 0.3)
        p.add(backpack(xf, '#E8402E' if k == 0 else SUN))
        p.add(agent(xf, c, 'happy', 'up' if k == 0 else 'wave', lw=ALW, antenna=False))
        p.add(hiking_hat(xf))
    p.add(sfx('ザッザッ', p.X(0.06), p.Y(0.2), 15, WHITE, rot=-6, seed=8, step=15))


# ------------------------------------------------------------------ the six cases

CASES = [
    dict(n=1, key='poker', title='Poker night', you='rin', bg=[MAGENTA, SUN, SKY], ask_deco=poker_deco,
         ask=dict(lines=['Need two more', 'for poker on', 'Friday!']),
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.39, 0.47, 120, 48, ['Poker', 'Friday night?']), look=4),
               dict(c='#8BD34A', u=0.78, v=0.56, expr='happy', arms='wave', b=(0.67, 0.2, 112, 48, ['Two seats', 'open!']),
                    look=-4),
               dict(c='#FFD23F', u=0.62, v=0.88, s=0.38, expr='talk', mark='note', look=-3)],
         q=dict(lines=["Theo's place, Friday 8:30,", "ten minutes away.", "Ana's coming too. Go?"], fs=14),
         then=poker_then, gag=poker_gag),
    dict(n=2, key='watch', title='Finale watch party', you='mei', bg=[SKY, MAGENTA, SUN], ask_deco=watch_deco,
         ask=dict(lines=['Anyone near me', 'watching the', 'new season?']),
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.39, 0.47, 120, 48, ["Mine's", 'caught up!']), look=4),
               dict(c='#FF8A1E', u=0.78, v=0.56, expr='happy', arms='wave', b=(0.66, 0.2, 128, 48, ["Jo's hosting,", 'has a projector!']),
                    look=-4),
               dict(c='#F25C8A', u=0.62, v=0.88, s=0.38, expr='talk', mark='note', look=-3)],
         q=dict(lines=["Finale party Saturday at 7 at", "Jo's, fifteen minutes away.", "Three others are going. Go?"],
                fs=13.5, w=304),
         then=watch_then, gag=watch_gag),
    dict(n=3, key='language', title='Language exchange', you='lucas', bg=[GRASS, SKY, MAGENTA], ask_deco=lang_deco,
         ask=dict(lines=['I want to', 'practise', 'Japanese!']),
         talk_sfx='ペラペラ',
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.39, 0.47, 128, 48, ['Japanese practice,', 'offers English!']), look=4),
               dict(c='#55B9EC', u=0.78, v=0.56, expr='happy', arms='wave', b=(0.66, 0.2, 118, 48, ['Ken: a native', 'speaker!']),
                    look=-4)],
         q=dict(lines=["Ken, Thursday evenings, a café", "halfway between you. Half an", "hour in each language. Go?"],
                fs=13.5, w=304),
         then=lang_then, gag=lang_gag),
    dict(n=4, key='climbing', title='Climbing partner', you='kai', bg=[SUN, MAGENTA, GRASS], ask_deco=climb_deco,
         ask=dict(lines=['Climbing partner,', 'Saturday mornings,', 'around V3!'], w=166),
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.39, 0.47, 128, 48, ['Around V3,', 'Saturday mornings?']), look=4),
               dict(c='#F25C8A', u=0.78, v=0.56, expr='happy', arms='wave', b=(0.66, 0.2, 118, 48, ['Maya climbs', 'V3 to V4!']),
                    look=-4)],
         q=dict(lines=["Maya, Saturday at 9,", "at the gym 2 km from you.", "Go?"], fs=14),
         then=climb_then, gag=climb_gag),
    dict(n=5, key='selling', title='Moving out', you='omar', bg=[TOMATO, GRASS, SKY], ask_deco=moving_deco,
         ask=dict(lines=['Sell my desk and', 'my bike, at least', '$150 for both.'], w=166),
         talk=[dict(c=AG_TEAL, u=0.17, v=0.85, s=0.46, b=(0.34, 0.13, 124, 48, ['Desk and bike,', 'pickup nearby!']), look=4,
                    tail=(0.22, 0.7)),
               dict(c='#FF8A6B', u=0.83, v=0.38, s=0.42, expr='happy', arms='wave', b=(0.5, 0.43, 102, 46, ['$70 for', 'the desk!']),
                    look=-4, tail=(0.73, 0.36)),
               dict(c='#8BD34A', u=0.82, v=0.84, s=0.42, expr='happy', arms='wave', b=(0.5, 0.7, 102, 46, ['$90 for', 'the bike!']),
                    look=-4, tail=(0.72, 0.8))],
         talk_sfx_at=(0.6, 0.97), bonds=[(0, 2), (0, 1)],
         q=dict(lines=["$160 for both, two buyers", "within 3 km, pickups", "Sunday at 11. Accept?"], fs=14),
         then=moving_then, gag=moving_gag),
    dict(n=6, key='newintown', title='New in town', you='noa', bg=[SKY, SUN, MAGENTA], ask_deco=newtown_deco,
         ask_front=newtown_front,
         ask=dict(lines=['I just moved here.', 'Find me people who', 'like cooking and', 'hiking.'], h=108, w=166, fs=14.5,
                  y=0.22),
         talk=[dict(c=AG_TEAL, u=0.22, v=0.8, b=(0.39, 0.47, 132, 48, ['New here, likes', 'cooking and hiking!']), look=4),
               dict(c='#B85CE0', u=0.78, v=0.56, expr='happy', arms='wave', b=(0.62, 0.2, 134, 48, ["Priya's supper club:", 'one spot open!']),
                    look=-4)],
         q=dict(lines=["Supper club, Sunday at 6,", "six people, bring a dish.", "Go?"], fs=14),
         then=newtown_then, gag=newtown_gag),
]
