"""Comic page assembly for version O: panels with thick wobbly borders, art under one crayon filter,
lettering on a crisp layer on top."""
import random

from olib import INK, PAPER, WHITE, f, path


class Panel:
    def __init__(self, page, idx, poly):
        self.page = page
        self.idx = idx
        self.poly = poly
        self.art = []
        self.text = []
        self.pre = []
        xs = [p[0] for p in poly]
        ys = [p[1] for p in poly]
        self.x0, self.x1, self.y0, self.y1 = min(xs), max(xs), min(ys), max(ys)
        self.w = self.x1 - self.x0
        self.h = self.y1 - self.y0
        self.cid = f'o-{page.pid}-c{idx}'

    def add(self, *s):
        self.art.extend(s)
        return self

    def txt(self, *s):
        self.text.extend(s)
        return self

    def X(self, u):
        return self.x0 + u * self.w

    def Y(self, v):
        return self.y0 + v * self.h

    def bg(self, color):
        self.art.insert(0, f'<rect x="{f(self.x0 - 6)}" y="{f(self.y0 - 6)}" width="{f(self.w + 12)}" '
                           f'height="{f(self.h + 12)}" fill="{color}"></rect>')
        return self


def wobbly_poly(poly, seed, amp=1.3, steps=3):
    rng = random.Random(seed)
    pts = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        for k in range(steps):
            t = k / steps
            x = a[0] + (b[0] - a[0]) * t
            y = a[1] + (b[1] - a[1]) * t
            if k:
                x += rng.uniform(-amp, amp)
                y += rng.uniform(-amp, amp)
            pts.append((x, y))
    return 'M ' + ' L '.join(f'{f(x)} {f(y)}' for x, y in pts) + ' Z'


class Page:
    def __init__(self, pid, W, H, border=9.0, panel_lw=7.5, paper=PAPER, seed=1):
        self.pid = pid
        self.W, self.H = W, H
        self.border = border
        self.panel_lw = panel_lw
        self.paper = paper
        self.panels = []
        self.seed = seed
        self.over = []        # art drawn over panel borders (characters breaking out), filtered
        self.over_text = []

    def panel(self, poly):
        p = Panel(self, len(self.panels) + 1, poly)
        self.panels.append(p)
        return p

    def svg(self, label, css='display:block;width:100%;height:auto', outer=True, rounded=10):
        defs = []
        for p in self.panels:
            d = 'M ' + ' L '.join(f'{f(x)} {f(y)}' for x, y in p.poly) + ' Z'
            defs.append(f'<clipPath id="{p.cid}"><path d="{d}"></path></clipPath>')
        g = []
        bw = self.border
        if outer:
            g.append(f'<rect x="{f(bw / 2)}" y="{f(bw / 2)}" width="{f(self.W - bw)}" height="{f(self.H - bw)}" '
                     f'rx="{rounded}" fill="{self.paper}" stroke="{INK}" stroke-width="{f(bw)}"></rect>')
        else:
            g.append(f'<rect x="0" y="0" width="{self.W}" height="{self.H}" fill="{self.paper}"></rect>')
        for p in self.panels:
            g.extend(p.pre)
            g.append(f'<g clip-path="url(#{p.cid})">{"".join(p.art)}</g>')
        for i, p in enumerate(self.panels):
            g.append(path(wobbly_poly(p.poly, self.seed * 31 + i), 'none', INK, self.panel_lw))
        g.extend(self.over)
        t = []
        for p in self.panels:
            if p.text:
                t.append(f'<g clip-path="url(#{p.cid})">{"".join(p.text)}</g>')
        t.extend(self.over_text)
        return (f'<svg viewBox="0 0 {self.W} {self.H}" role="img" aria-label="{label}" style="{css}">'
                f'<defs>{"".join(defs)}</defs><g filter="url(#o-crayon)">{"".join(g)}</g>{"".join(t)}</svg>')


def grid_case(page, seed=3):
    """The case-slide layout: You ask | Agents talk, a wide 'You say yes' strip, the big wide 'Then' panel,
    and a small closing panel inset in its bottom-right corner (like the reference's corner cat)."""
    rng = random.Random(seed)
    W, H = page.W, page.H
    m, g = 17, 12
    j = lambda: rng.uniform(-2.5, 2.5)
    rows = [252, 152, 336]
    ys = [m]
    for h in rows:
        ys.append(ys[-1] + h + g)
    x1, x2 = m, W - m
    split_t, split_b = 336 + j(), 322 + j()
    r = [(ys[i], ys[i] + rows[i]) for i in range(3)]
    P = []
    t0, b0 = r[0]
    P.append([(x1 + j(), t0 + j()), (split_t, t0 + j()), (split_b, b0 + 2), (x1 + j(), b0 - 1)])
    P.append([(split_t + g, t0 + j()), (x2 + j(), t0 + j()), (x2 + j(), b0 - 2), (split_b + g, b0 + 1)])
    for i in (1, 2):
        t, b = r[i]
        P.append([(x1 + j(), t + j() + (1 if i == 1 else 0)), (x2 + j(), t + j()), (x2 + j(), b + j()), (x1 + j(), b + j())])
    t, b = r[2]
    ix0, iy0 = x1 + (x2 - x1) * 0.62, b - 120
    ix1, iy1 = x2 - 12, b - 12
    inset = [(ix0 + 2, iy0), (ix1, iy0 + 2), (ix1 + 1, iy1), (ix0, iy1 - 1)]
    P.append(inset)
    panels = [page.panel(q) for q in P]
    d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in inset) + ' Z'
    panels[4].pre.append(f'<path d="{d}" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="18" stroke-linejoin="round"></path>')
    return panels
