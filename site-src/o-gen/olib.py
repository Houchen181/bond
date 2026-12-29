"""Drawing primitives for version O (rough-marker color manga).

Everything is computed in page units in Python (no SVG scale transforms), so the marker
line weight stays the same whatever size a figure is drawn at.
"""
import math
import random
import re

INK = '#161414'
WHITE = '#FFFFFF'
PAPER = '#FFFDF7'

# Panel colors taken from the reference page (flat, saturated)
MAGENTA = '#D7276A'
SKY = '#1F96D9'
SKY_L = '#55B9EC'
SUN = '#F5B51E'
SUN_L = '#FFD84A'
GRASS = '#6DB83F'
NAVY = '#27357F'
TOMATO = '#E8452C'
ORANGE = '#F7931E'
PINK = '#F59AB5'
CREAM = '#FFF4DC'
TEAL = '#2F6F5E'
CORAL = '#FF6A45'
MOUTH = '#E2336B'
TONGUE = '#FF8FA6'
BLUSH = '#FF8FA0'

FONT_HAND = "'Yusei Magic',cursive"
FONT_SFX = "'Mochiy Pop One','Yusei Magic',sans-serif"


def f(v):
    s = f'{v:.1f}'
    if s.endswith('.0'):
        s = s[:-2]
    if s in ('-0', '-0.0'):
        s = '0'
    return s


class Xf:
    """local -> page: page = (x, y) + s * R(rot) * F(local) (F flips x)."""

    def __init__(self, x=0.0, y=0.0, s=1.0, flip=False, rot=0.0):
        self.x, self.y, self.s, self.flip, self.rot = x, y, s, flip, rot
        self.c = math.cos(math.radians(rot))
        self.sn = math.sin(math.radians(rot))

    def p(self, x, y):
        if self.flip:
            x = -x
        return self.x + self.s * (x * self.c - y * self.sn), self.y + self.s * (x * self.sn + y * self.c)

    def sub(self, x, y, s=1.0, flip=False, rot=0.0):
        X, Y = self.p(x, y)
        r = self.rot + (-rot if self.flip else rot)
        return Xf(X, Y, self.s * s, self.flip != flip, r)

    def ang(self, a):
        """a local angle (deg) -> page angle"""
        return self.rot + (-a if self.flip else a)


TOK = re.compile(r'[MLCQZ]|-?(?:\d+\.?\d*|\.\d+)')


def tp(d, xf, jit=0.0, rng=None):
    """Transform an absolute path (M L C Q Z only)."""
    out = []
    nums = []
    for t in TOK.findall(d):
        if t in 'MLCQZ':
            out.append(t)
        else:
            nums.append(float(t))
            if len(nums) == 2:
                X, Y = xf.p(*nums)
                if jit and rng:
                    X += rng.uniform(-jit, jit)
                    Y += rng.uniform(-jit, jit)
                out.append(f'{f(X)} {f(Y)}')
                nums = []
    return ' '.join(out)


def path(d, fill='none', stroke=INK, lw=3.0, extra=''):
    st = f' stroke="{stroke}" stroke-width="{f(lw)}" stroke-linejoin="round" stroke-linecap="round"' if lw else ''
    return f'<path d="{d}" fill="{fill}"{st}{extra}></path>'


def shape(xf, d, fill, lw=3.0, stroke=INK, jit=0.0, rng=None, extra=''):
    return path(tp(d, xf, jit, rng), fill, stroke, lw, extra)


def ell(xf, cx, cy, rx, ry, fill, lw=0.0, stroke=INK, rot=0.0, extra=''):
    X, Y = xf.p(cx, cy)
    a = xf.ang(rot)
    tr = f' transform="rotate({f(a)} {f(X)} {f(Y)})"' if abs(a) > 0.05 else ''
    st = f' stroke="{stroke}" stroke-width="{f(lw)}"' if lw else ''
    return f'<ellipse cx="{f(X)}" cy="{f(Y)}" rx="{f(rx * xf.s)}" ry="{f(ry * xf.s)}" fill="{fill}"{st}{tr}{extra}></ellipse>'


def circ(X, Y, r, fill, lw=0.0, stroke=INK, extra=''):
    st = f' stroke="{stroke}" stroke-width="{f(lw)}"' if lw else ''
    return f'<circle cx="{f(X)}" cy="{f(Y)}" r="{f(r)}" fill="{fill}"{st}{extra}></circle>'


def line(xf, pts, lw=3.0, stroke=INK, extra=''):
    d = 'M ' + ' L '.join(f'{f(a)} {f(b)}' for a, b in (xf.p(*q) for q in pts))
    return path(d, 'none', stroke, lw, extra)


def tube(xf, pts, width, color, lw, smooth=False):
    """A marker 'tube' (arm, leg, strap): black outline stroke under a colored stroke."""
    P = [xf.p(*q) for q in pts]
    if smooth and len(P) == 3:
        d = f'M {f(P[0][0])} {f(P[0][1])} Q {f(P[1][0])} {f(P[1][1])} {f(P[2][0])} {f(P[2][1])}'
    else:
        d = 'M ' + ' L '.join(f'{f(a)} {f(b)}' for a, b in P)
    w = width * xf.s
    return path(d, 'none', INK, w + 2 * lw) + path(d, 'none', color, w)


def catmull(points, closed=True, tension=1.0):
    """Smooth path through page points (Catmull-Rom -> cubic Bezier)."""
    n = len(points)
    if n < 3:
        return ''
    P = points
    d = [f'M {f(P[0][0])} {f(P[0][1])}']
    rng_ = range(n) if closed else range(n - 1)
    for i in rng_:
        p0 = P[(i - 1) % n] if closed or i > 0 else P[0]
        p1 = P[i]
        p2 = P[(i + 1) % n]
        p3 = P[(i + 2) % n] if closed or i + 2 < n else P[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * tension, p1[1] + (p2[1] - p0[1]) / 6 * tension)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * tension, p2[1] - (p3[1] - p1[1]) / 6 * tension)
        d.append(f'C {f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}')
    if closed:
        d.append('Z')
    return ' '.join(d)


def blob_points(cx, cy, w, h, n=18, jit=0.035, rng=None, squircle=3.2):
    """Points round a rounded-rectangle-ish blob (superellipse) with a little hand jitter."""
    rng = rng or random.Random(1)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        x = math.copysign(abs(c) ** (2 / squircle), c) * w / 2
        y = math.copysign(abs(s) ** (2 / squircle), s) * h / 2
        k = 1 + rng.uniform(-jit, jit)
        pts.append((cx + x * k, cy + y * k))
    return pts


# ---------------------------------------------------------------- text, bubbles, sfx

def text_lines(cx, cy, lines, size, font=FONT_HAND, fill=INK, lh=1.18, weight=None, anchor='middle', bold=0.45,
               rot=0.0, extra=''):
    """Centered multi-line text. A hairline stroke in the same color thickens the marker letters."""
    n = len(lines)
    y0 = cy - (n - 1) * size * lh / 2 + size * 0.36
    fw = f' font-weight="{weight}"' if weight else ''
    st = f' stroke="{fill}" stroke-width="{f(bold)}" stroke-linejoin="round"' if bold else ''
    tr = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ''
    out = [f'<g font-family="{font}" font-size="{f(size)}" fill="{fill}" text-anchor="{anchor}"{fw}{st}{tr}{extra}>']
    for i, t in enumerate(lines):
        out.append(f'<text x="{f(cx)}" y="{f(y0 + i * size * lh)}">{t}</text>')
    out.append('</g>')
    return ''.join(out)


def bubble(cx, cy, w, h, tail=None, lw=3.2, fill=WHITE, seed=1, kind='round', n=None):
    """Hand-drawn speech bubble shape (art layer). tail = (tx, ty) tip in page coords.
    Returns svg string; text goes on the text layer."""
    rng = random.Random(seed)
    if kind == 'cloud':
        # bumpy thought/feeling bubble
        k = n or max(8, int((w + h) / 26))
        base = blob_points(cx, cy, w * 0.9, h * 0.86, k, 0.02, rng, squircle=2.4)
        d = [f'M {f(base[0][0])} {f(base[0][1])}']
        for i in range(k):
            a, b = base[i], base[(i + 1) % k]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            nx, ny = mx - cx, my - cy
            L = math.hypot(nx, ny) or 1
            bump = 0.34 * math.hypot(b[0] - a[0], b[1] - a[1])
            d.append(f'Q {f(mx + nx / L * bump)} {f(my + ny / L * bump)} {f(b[0])} {f(b[1])}')
        d.append('Z')
        body = ' '.join(d)
    elif kind == 'burst':
        k = n or 16
        d = []
        for i in range(2 * k):
            t = math.pi * i / k
            r = 1.0 if i % 2 == 0 else 0.78 + rng.uniform(-0.04, 0.04)
            x = cx + math.cos(t) * w / 2 * r
            y = cy + math.sin(t) * h / 2 * r
            d.append(('M ' if i == 0 else 'L ') + f'{f(x)} {f(y)}')
        body = ' '.join(d) + ' Z'
    else:
        body = catmull(blob_points(cx, cy, w, h, 16, 0.025, rng, squircle=3.0 if kind == 'round' else 4.5))
    parts_o, parts_f = [], []
    if tail:
        tx, ty = tail
        ang = math.atan2(ty - cy, tx - cx)
        # base of the tail on the bubble edge
        bw = min(w, h) * 0.16
        ex = cx + math.cos(ang) * w * 0.36
        ey = cy + math.sin(ang) * h * 0.36
        px, py = -math.sin(ang), math.cos(ang)
        a = (ex + px * bw, ey + py * bw)
        b = (ex - px * bw, ey - py * bw)
        bend = rng.uniform(0.1, 0.25)
        mx, my = (a[0] + tx) / 2 + px * bw * bend * 2, (a[1] + ty) / 2 + py * bw * bend * 2
        td = (f'M {f(a[0])} {f(a[1])} Q {f(mx)} {f(my)} {f(tx)} {f(ty)} '
              f'Q {f((b[0] + tx) / 2 + px * bw * 0.2)} {f((b[1] + ty) / 2 + py * bw * 0.2)} {f(b[0])} {f(b[1])} Z')
        parts_o.append(path(td, INK, INK, 2 * lw))
        parts_f.append(path(td, fill, None, 0))
    out = path(body, INK, INK, 2 * lw) + ''.join(parts_o) + path(body, fill, None, 0) + ''.join(parts_f)
    return out


def sfx(text, x, y, size, fill, rot=0.0, step=None, dy=None, outline=INK, ow=None, seed=3, wob=6, font=FONT_SFX,
        shadow=False):
    """Big outlined sound effect, one glyph at a time with a little bounce."""
    rng = random.Random(seed)
    step = step if step is not None else size * 0.92
    ow = ow if ow is not None else max(3.0, size * 0.16)
    out = [f'<g font-family="{font}" font-size="{f(size)}" text-anchor="middle" '
           f'transform="rotate({f(rot)} {f(x)} {f(y)})">']
    for i, ch in enumerate(text):
        cx = x + i * step
        cy = y + (dy[i] if dy else rng.uniform(-size * 0.08, size * 0.08))
        r = rng.uniform(-wob, wob)
        if shadow:
            out.append(f'<text x="{f(cx + 3)}" y="{f(cy + 4)}" fill="{outline}" stroke="{outline}" stroke-width="{f(ow * 2)}" '
                       f'stroke-linejoin="round" transform="rotate({f(r)} {f(cx)} {f(cy)})">{ch}</text>')
        out.append(f'<text x="{f(cx)}" y="{f(cy)}" fill="{fill}" stroke="{outline}" stroke-width="{f(ow * 2)}" '
                   f'stroke-linejoin="round" paint-order="stroke" transform="rotate({f(r)} {f(cx)} {f(cy)})">{ch}</text>')
    out.append('</g>')
    return ''.join(out)


# ---------------------------------------------------------------- backgrounds

def confetti(x0, y0, x1, y1, n, seed=5, colors=None, size=(5, 11), lw=0.0):
    rng = random.Random(seed)
    colors = colors or ['#FFE04A', '#FF5A5A', '#FFFFFF', '#FF9F1C', '#8BE04E', '#FF7EB6']
    out = []
    for _ in range(n):
        x = rng.uniform(x0, x1)
        y = rng.uniform(y0, y1)
        w = rng.uniform(*size)
        h = w * rng.uniform(0.45, 0.9)
        a = rng.uniform(0, 180)
        c = rng.choice(colors)
        st = f' stroke="{INK}" stroke-width="{f(lw)}"' if lw else ''
        out.append(f'<rect x="{f(x - w / 2)}" y="{f(y - h / 2)}" width="{f(w)}" height="{f(h)}" fill="{c}"{st} '
                   f'transform="rotate({f(a)} {f(x)} {f(y)})"></rect>')
    return ''.join(out)


def flecks(x0, y0, x1, y1, n, seed=7, colors=None):
    """little dashes like the crayon flecks on the grass in the reference"""
    rng = random.Random(seed)
    colors = colors or ['#3E8E2A', '#9AD45A', '#FFE04A', '#FF7A59']
    out = []
    for _ in range(n):
        x = rng.uniform(x0, x1)
        y = rng.uniform(y0, y1)
        L = rng.uniform(4, 9)
        a = math.radians(rng.uniform(-30, 30))
        out.append(f'<path d="M {f(x)} {f(y)} L {f(x + math.cos(a) * L)} {f(y + math.sin(a) * L)}" '
                   f'stroke="{rng.choice(colors)}" stroke-width="3" stroke-linecap="round" fill="none"></path>')
    return ''.join(out)


def vstripes(x0, y0, x1, y1, seed=9, color='#3E4FA8', gap=11):
    rng = random.Random(seed)
    out = []
    x = x0 + rng.uniform(0, gap)
    while x < x1:
        w = rng.uniform(2.5, 6)
        top = y0 + rng.uniform(-10, (y1 - y0) * 0.25)
        bot = y1 - rng.uniform(0, (y1 - y0) * 0.35)
        out.append(f'<path d="M {f(x)} {f(top)} L {f(x + rng.uniform(-2, 2))} {f(bot)}" stroke="{color}" '
                   f'stroke-width="{f(w)}" stroke-linecap="round" fill="none"></path>')
        x += gap + rng.uniform(-4, 6)
    return ''.join(out)


def rays(cx, cy, r0, r1, n, color, seed=11, width=(3, 9), a0=0, a1=360):
    """speed lines / sunburst wedges"""
    rng = random.Random(seed)
    out = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * (i + rng.uniform(-0.3, 0.3)) / n)
        w = math.radians(rng.uniform(*width) / 10)
        ra = r0 * rng.uniform(0.85, 1.15)
        p1 = (cx + math.cos(a - w) * r1, cy + math.sin(a - w) * r1)
        p2 = (cx + math.cos(a + w) * r1, cy + math.sin(a + w) * r1)
        p0 = (cx + math.cos(a) * ra, cy + math.sin(a) * ra)
        out.append(f'<path d="M {f(p0[0])} {f(p0[1])} L {f(p1[0])} {f(p1[1])} L {f(p2[0])} {f(p2[1])} Z" '
                   f'fill="{color}"></path>')
    return ''.join(out)


def sparkle(x, y, r, color='#FFFFFF', lw=2.6):
    d = (f'M {f(x)} {f(y - r)} Q {f(x + r * 0.18)} {f(y - r * 0.18)} {f(x + r)} {f(y)} '
         f'Q {f(x + r * 0.18)} {f(y + r * 0.18)} {f(x)} {f(y + r)} Q {f(x - r * 0.18)} {f(y + r * 0.18)} {f(x - r)} {f(y)} '
         f'Q {f(x - r * 0.18)} {f(y - r * 0.18)} {f(x)} {f(y - r)} Z')
    return path(d, color, INK, lw)


def marks(x, y, kind, s=1.0, color=INK, lw=3.0, rot=0.0):
    """Little manga marks: '!' lines, sweat drop, surprise ticks, motion arcs, music note, heart."""
    xf = Xf(x, y, s, False, rot)
    if kind == 'excl':  # two short strokes like the reference's "!" ticks
        return (line(xf, [(-8, -14), (-5, 6)], lw * 1.3, color) + ell(xf, -4, 14, 3, 3, color) +
                line(xf, [(8, -10), (2, 8)], lw * 1.3, color))
    if kind == 'ticks':  # surprise lines radiating
        return (line(xf, [(-14, -6), (-24, -14)], lw, color) + line(xf, [(0, -12), (0, -24)], lw, color) +
                line(xf, [(14, -6), (24, -14)], lw, color))
    if kind == 'sweat':
        return shape(xf, 'M 0 -12 C 6 -2 9 4 9 8 C 9 14 4 17 0 17 C -4 17 -9 14 -9 8 C -9 4 -6 -2 0 -12 Z',
                     '#8FD3FF', lw * 0.85)
    if kind == 'note':
        return (ell(xf, -6, 10, 7, 5.5, color, rot=-20) + line(xf, [(0, 9), (0, -16), (10, -10)], lw, color))
    if kind == 'heart':
        return shape(xf, 'M 0 14 C -16 2 -18 -8 -10 -12 C -5 -14 -1 -11 0 -7 C 1 -11 5 -14 10 -12 C 18 -8 16 2 0 14 Z',
                     '#FF5A7A', lw * 0.85)
    if kind == 'zzz':
        return (f'<g font-family="{FONT_SFX}" fill="{WHITE}" stroke="{INK}" stroke-width="5" paint-order="stroke" '
                f'stroke-linejoin="round"><text x="{f(x)}" y="{f(y)}" font-size="{f(16 * s)}">z</text>'
                f'<text x="{f(x + 12 * s)}" y="{f(y - 12 * s)}" font-size="{f(21 * s)}">z</text>'
                f'<text x="{f(x + 27 * s)}" y="{f(y - 27 * s)}" font-size="{f(26 * s)}">Z</text></g>')
    if kind == 'motion':  # two arcs
        return (path(tp('M -12 -10 Q -18 0 -12 10', xf), 'none', color, lw) +
                path(tp('M -22 -14 Q -30 0 -22 14', xf), 'none', color, lw))
    return ''


def _patterns():
    rng = random.Random(77)
    cols = ['#FFE04A', '#FF5A5A', '#FFFFFF', '#FF9F1C', '#8BE04E', '#FF7EB6']
    out = ['<pattern id="o-confetti" width="240" height="200" patternUnits="userSpaceOnUse">']
    pts = [(24, 30), (96, 18), (170, 44), (214, 120), (138, 98), (58, 112), (20, 172), (110, 170), (186, 186), (230, 30)]
    for i, (x, y) in enumerate(pts):
        w = rng.uniform(8, 14)
        h = w * rng.uniform(0.45, 0.8)
        a = rng.uniform(0, 180)
        out.append(f'<rect x="{f(x - w / 2)}" y="{f(y - h / 2)}" width="{f(w)}" height="{f(h)}" fill="{cols[i % 6]}" '
                   f'transform="rotate({f(a)} {f(x)} {f(y)})"></rect>')
    out.append('</pattern>')
    out.append('<pattern id="o-stripes" width="34" height="400" patternUnits="userSpaceOnUse">'
               '<path d="M 8 -10 L 9 300" stroke="#3E4FA8" stroke-width="5" stroke-linecap="round" fill="none"></path>'
               '<path d="M 24 60 L 23 410" stroke="#34459C" stroke-width="3" stroke-linecap="round" fill="none"></path>'
               '</pattern>')
    out.append('<pattern id="o-dots" width="18" height="18" patternUnits="userSpaceOnUse">'
               '<circle cx="5" cy="5" r="2.2" fill="#161414" opacity="0.13"></circle>'
               '<circle cx="14" cy="14" r="2.2" fill="#161414" opacity="0.13"></circle></pattern>')
    return ''.join(out)


PATTERNS = _patterns()

# ---------------------------------------------------------------- filters (defined once per page)

FILTER_DEFS = (
    '<svg width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute;width:0;height:0;overflow:hidden">'
    '<defs>'
    # wobble + crayon grain for whole comic pages
    '<filter id="o-crayon" x="-1%" y="-1%" width="102%" height="102%" color-interpolation-filters="sRGB">'
    '<feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="4" result="warp"></feTurbulence>'
    '<feDisplacementMap in="SourceGraphic" in2="warp" scale="3.6" xChannelSelector="R" yChannelSelector="G" result="ink"></feDisplacementMap>'
    '<feTurbulence type="fractalNoise" baseFrequency="0.7 0.28" numOctaves="3" seed="11" result="tex"></feTurbulence>'
    '<feColorMatrix in="tex" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  -2.3 0 0 0 1.12" result="lite"></feColorMatrix>'
    '<feColorMatrix in="ink" type="luminanceToAlpha" result="lum"></feColorMatrix>'
    '<feComposite in="lite" in2="lum" operator="in" result="lite2"></feComposite>'
    '<feComposite in="lite2" in2="ink" operator="in" result="lite3"></feComposite>'
    '<feColorMatrix in="tex" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 1.9 0 0 -1.12" result="dark"></feColorMatrix>'
    '<feColorMatrix in="ink" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -0.2126 -0.7152 -0.0722 0 1" result="dmask"></feColorMatrix>'
    '<feComposite in="dark" in2="dmask" operator="in" result="dark2"></feComposite>'
    '<feComposite in="dark2" in2="ink" operator="in" result="dark3"></feComposite>'
    '<feMerge><feMergeNode in="ink"></feMergeNode><feMergeNode in="dark3"></feMergeNode><feMergeNode in="lite3"></feMergeNode></feMerge>'
    '</filter>'
    # wobble only (UI shapes, logo-free drawings)
    '<filter id="o-rough" x="-2%" y="-2%" width="104%" height="104%">'
    '<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"></feTurbulence>'
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" xChannelSelector="R" yChannelSelector="G"></feDisplacementMap>'
    '</filter>'
    # grain only, for big flat UI color fields
    '<filter id="o-grain" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
    '<feTurbulence type="fractalNoise" baseFrequency="0.85 0.2" numOctaves="3" seed="21" result="tex"></feTurbulence>'
    '<feColorMatrix in="tex" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  -2.2 0 0 0 0.98" result="lite"></feColorMatrix>'
    '<feComposite in="lite" in2="SourceGraphic" operator="in" result="lite2"></feComposite>'
    '<feColorMatrix in="tex" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 2.2 0 0 -1.38" result="dark"></feColorMatrix>'
    '<feComposite in="dark" in2="SourceGraphic" operator="in" result="dark2"></feComposite>'
    '<feMerge><feMergeNode in="SourceGraphic"></feMergeNode><feMergeNode in="dark2"></feMergeNode><feMergeNode in="lite2"></feMergeNode></feMerge>'
    '</filter>'
    + PATTERNS +
    '</defs></svg>'
)
