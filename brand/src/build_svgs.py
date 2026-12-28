"""Write Bond's vector brand files from one set of measurements.

    python brand/src/build_svgs.py

Writes brand/mark.svg, brand/mark-dark.svg, brand/mark-mono.svg, brand/logo.svg,
brand/logo-dark.svg and favicon.svg (site root). Everything is circles and
straight or round strokes, so nothing depends on an installed font.

The mark: two atoms (two people, two agents) joined by a double bond.
The wordmark: a geometric lowercase "bond" drawn from circles and lines.
"""
from __future__ import annotations

import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRAND = HERE.parent
SITE = BRAND.parent

# Colours. Keep in sync with brand/README.md and styles.css.
TEAL = "#2f6f5e"        # primary, on light backgrounds
TEAL_LIGHT = "#6fb8a3"  # primary, on dark backgrounds
CORAL = "#e2684a"       # warm companion, on light backgrounds
CORAL_LIGHT = "#f0876a" # warm companion, on dark backgrounds
INK = "#1d1b19"         # bond lines and wordmark, on light backgrounds
CREAM = "#f1ede7"       # bond lines and wordmark, on dark backgrounds

# Mark, in a 64 x 64 box: atoms of radius 15 on the rising diagonal,
# two bond lines 6 wide, 6.25 either side of the axis (gap = line width + 0.5).
M_SIZE = 64
M_R = 15.0
M_A = (17.0, 47.0)  # teal atom, lower left ("yours")
M_B = (47.0, 17.0)  # coral atom, upper right ("theirs")
M_T = 6.0
M_D = 6.25

# Wordmark, in font units: x-height 48, ascenders 24 above it, stroke 10,
# round terminals, 1 unit overshoot on round shapes.
W_STROKE = 10.0
W_X = 48.0
W_ASC = 24.0
W_OV = 1.0
W_RN = 18.0          # radius of the n's arch (narrower than the bowls)
GAP_ROUND_ROUND = 8.0
GAP_ROUND_STRAIGHT = 11.0
LOCKUP_GAP = 24.0    # from the mark's right edge to the b's stem


def f(v: float) -> str:
    """Compact number formatting for SVG coordinates."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def bond_lines(a, b, d):
    """Two lines parallel to the a-b axis, d either side of it (centre to centre)."""
    ux, uy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(ux, uy)
    ux, uy = ux / length, uy / length
    nx, ny = -uy, ux
    out = []
    for sign in (-1, 1):
        out.append(((a[0] + nx * d * sign, a[1] + ny * d * sign), (b[0] + nx * d * sign, b[1] + ny * d * sign)))
    return out


def mark_shapes(teal, coral, bond, scale=1.0, dx=0.0, dy=0.0, classes=False):
    """The mark's SVG elements, optionally scaled and moved."""
    T = lambda p: (p[0] * scale + dx, p[1] * scale + dy)
    a, b = T(M_A), T(M_B)
    lines = bond_lines(a, b, M_D * scale)
    d = "".join(f"M{f(p[0])} {f(p[1])} {f(q[0])} {f(q[1])}" for p, q in lines)
    r = f(M_R * scale)
    if classes:
        return (
            f'<path class="k" d="{d}" stroke-width="{f(M_T * scale)}"/>'
            f'<circle class="a" cx="{f(a[0])}" cy="{f(a[1])}" r="{r}"/>'
            f'<circle class="b" cx="{f(b[0])}" cy="{f(b[1])}" r="{r}"/>'
        )
    return (
        f'<path d="{d}" stroke="{bond}" stroke-width="{f(M_T * scale)}"/>'
        f'<circle cx="{f(a[0])}" cy="{f(a[1])}" r="{r}" fill="{teal}"/>'
        f'<circle cx="{f(b[0])}" cy="{f(b[1])}" r="{r}" fill="{coral}"/>'
    )


def wordmark(x0: float, y0: float):
    """Paths and circles for 'bond'; returns (elements, right edge)."""
    w, e = W_STROKE, W_STROKE / 2
    ro = W_X / 2 + W_OV          # outer radius of a bowl
    r = ro - e                   # centre-line radius of a bowl
    base = y0 + W_ASC + W_X      # baseline
    top = y0                     # ascender top
    xh = y0 + W_ASC              # x-height
    cy = xh + W_X / 2            # bowl centre
    parts = []
    # b: stem plus bowl; the bowl's left side runs along the stem
    sx = x0 + e
    parts.append(f'<path d="M{f(sx)} {f(top + e)}V{f(base - e)}"/>')
    parts.append(f'<circle cx="{f(sx + r)}" cy="{f(cy)}" r="{f(r)}"/>')
    x = sx + r + ro
    # o
    ox = x + GAP_ROUND_ROUND + ro
    parts.append(f'<circle cx="{f(ox)}" cy="{f(cy)}" r="{f(r)}"/>')
    x = ox + ro
    # n: stem, then an arch that overshoots the x-height like the bowls do
    nx = x + GAP_ROUND_STRAIGHT + e
    ny = xh - W_OV + W_RN + e
    parts.append(f'<path d="M{f(nx)} {f(xh + e)}V{f(base - e)}M{f(nx)} {f(ny)}A{f(W_RN)} {f(W_RN)} 0 0 1 {f(nx + 2 * W_RN)} {f(ny)}V{f(base - e)}"/>')
    x = nx + 2 * W_RN + e
    # d: bowl plus stem, the b mirrored
    dx = x + GAP_ROUND_STRAIGHT + ro
    parts.append(f'<circle cx="{f(dx)}" cy="{f(cy)}" r="{f(r)}"/>')
    parts.append(f'<path d="M{f(dx + r)} {f(top + e)}V{f(base - e)}"/>')
    return "".join(parts), dx + r + e


def svg(viewbox: str, body: str, title: str, extra: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{extra}{body}</svg>\n"
    )


def mark_svg(teal, coral, bond) -> str:
    return svg(f"0 0 {M_SIZE} {M_SIZE}", mark_shapes(teal, coral, bond), "Bond")


def logo_svg(teal, coral, bond, ink) -> str:
    # Scale the mark so its atoms span the wordmark's full height plus overshoot
    # (73 units: half a unit above the ascenders, half below the baseline).
    pad_x, pad_y = 1.0, 2.0
    atoms_span = (M_SIZE - 2 * (M_A[0] - M_R))  # 60 units in the 64 box
    s = 73.0 / atoms_span
    dx = pad_x - (M_A[0] - M_R) * s
    dy = pad_y - 0.5 - (M_B[1] - M_R) * s
    mark = mark_shapes(teal, coral, bond, scale=s, dx=dx, dy=dy)
    words, right = wordmark(pad_x + 73.0 + LOCKUP_GAP, pad_y)
    width = math.ceil(right + pad_x)
    height = math.ceil(pad_y + W_ASC + W_X + W_OV + pad_y)
    body = mark + (
        f'<g fill="none" stroke="{ink}" stroke-width="{f(W_STROKE)}" stroke-linecap="round">{words}</g>'
    )
    return svg(f"0 0 {width} {height}", body, "Bond")


def favicon_svg() -> str:
    style = (
        "<style>.a{fill:%s}.b{fill:%s}.k{stroke:%s}"
        "@media (prefers-color-scheme:dark){.a{fill:%s}.b{fill:%s}.k{stroke:%s}}</style>"
        % (TEAL, CORAL, INK, TEAL_LIGHT, CORAL_LIGHT, CREAM)
    )
    return svg(f"0 0 {M_SIZE} {M_SIZE}", mark_shapes(None, None, None, classes=True), "Bond", extra=style)


def main() -> None:
    files = {
        BRAND / "mark.svg": mark_svg(TEAL, CORAL, INK),
        BRAND / "mark-dark.svg": mark_svg(TEAL_LIGHT, CORAL_LIGHT, CREAM),
        BRAND / "mark-mono.svg": mark_svg("currentColor", "currentColor", "currentColor"),
        BRAND / "logo.svg": logo_svg(TEAL, CORAL, INK, INK),
        BRAND / "logo-dark.svg": logo_svg(TEAL_LIGHT, CORAL_LIGHT, CREAM, CREAM),
        SITE / "favicon.svg": favicon_svg(),
    }
    for path, text in files.items():
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(SITE)} ({len(text)} bytes)")


if __name__ == "__main__":
    main()
