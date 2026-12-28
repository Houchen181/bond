# Bond brand

<img src="mark.svg" alt="" width="64" align="right">

Two atoms joined by a double bond: two people, and the two agents working for them, who both said yes.
The double bond is also an equals sign. Bond only connects people when it's mutual.

## Files

| File | Use |
| --- | --- |
| `mark.svg` | The mark, on light backgrounds |
| `mark-dark.svg` | The mark, on dark backgrounds |
| `mark-mono.svg` | One colour (`currentColor`): stamps, stickers, single-colour print |
| `logo.svg` | Mark and wordmark, on light backgrounds |
| `logo-dark.svg` | Mark and wordmark, on dark backgrounds |
| `mark-512.png` | The mark, 512 x 512, transparent (for light backgrounds) |
| `avatar-512.png` | The mark on paper, 512 x 512, opaque: profile pictures (survives circle crops and dark themes) |
| `social-card.png` | 1280 x 640: GitHub social preview and the site's `og:image` |
| `../favicon.svg` | Favicon; follows the browser's light or dark theme |
| `../apple-touch-icon.png` | 180 x 180 home-screen icon |
| `src/` | Sources. `build_svgs.py` writes every SVG from one set of measurements; `render.py` renders the PNGs from the HTML files with Edge or Chrome |

To change the mark, edit the numbers at the top of `src/build_svgs.py`, then run
`python brand/src/build_svgs.py` and `python brand/src/render.py`. The poster script reads the SVGs from this
folder; `index.html` and `404.html` inline the same shapes, so copy any change there too.

## Colours

| Name | Hex | Use |
| --- | --- | --- |
| Teal | `#2f6f5e` | Primary. The "yours" atom, links and buttons on light backgrounds |
| Teal light | `#6fb8a3` | Teal on dark backgrounds |
| Coral | `#e2684a` | Warm companion. The "theirs" atom and small accents |
| Coral light | `#f0876a` | Coral on dark backgrounds |
| Ink | `#1d1b19` | Text, bond lines and wordmark on light backgrounds |
| Paper | `#f7f5f2` | Light background |
| Night | `#151413` | Dark background |
| Cream | `#f1ede7` | Text, bond lines and wordmark on dark backgrounds |

Contrast on Paper: Ink 15.8:1, Teal 5.4:1 (fine for text and links), Coral 3.1:1 (shapes and large type
only; for small coral text on light backgrounds use `#ad4529`). On Night: Teal light 7.9:1, Coral light 7.3:1.

## Type

The wordmark is drawn, not typed: a geometric lowercase "bond" made of circles and straight strokes with
round ends, so it looks the same everywhere and needs no font. Next to it, use system fonts only:

- Headlines: a book serif (`"Iowan Old Style", "Sitka Heading", Charter, "Palatino Linotype", Georgia, serif`)
- Text: the system sans (`system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`)
- The one line and addresses: the system monospace

## Clear space and size

- Around the logo, keep clear space at least the diameter of one atom (about half the logo's height).
  Around the mark alone, half an atom.
- Smallest sizes: the mark at 16 px; the logo at 80 px wide.

## Do

- Use `mark.svg` and `logo.svg` on light backgrounds, the `-dark` versions on dark ones.
- Keep teal lower left and coral upper right, rising.
- Use `mark-mono.svg` when only one colour is available.
- Give the logo room. Plain backgrounds: Paper, white, Night.

## Don't

- Recolour the atoms, swap them or make them the same colour (except in the mono mark).
- Rotate, flip, stretch or outline the mark, or add shadows, gradients or glow.
- Set "Bond" in another typeface next to the mark; use `logo.svg`.
- Put the logo on photos or mid-tone backgrounds where the bond lines disappear.
- Use the brand to suggest numbers, endorsements or partners Bond doesn't have.
