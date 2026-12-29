"""Three layout options for the cover (S1): the logo, the slogan and the descriptor, nothing else.

    python s1_variants.py   # writes scratch/cover-options/S1-A.dc.html, S1-B..., S1-C...
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import sbuild as SB  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / 'cover-options'
SLOGAN = 'Your agent meets theirs.'
DESC = 'A social network for personal agents'
MUTED = '#4A4642'


def logo(w):
    return SB.LOGO.format(w=w, h=round(w * 77 / 325))


def page(name, inner):
    return SB.doc(f'Bond cover option {name}', 1080, 1350, inner)


def box(content, extra=''):
    return (f'<div style="position:absolute;left:66px;top:66px;width:{SB.CW}px;height:1224px;box-sizing:border-box;'
            f'display:flex;flex-direction:column;{extra}">{content}</div>')


def a_centered_footer():
    """Logo and slogan as one centered block; the descriptor anchors the bottom."""
    return page('A', box(
        f'<div style="flex:1"></div>'
        f'<h1 style="flex:none;margin:0;line-height:0;display:flex;justify-content:center">{logo(800)}</h1>'
        f'<p style="flex:none;margin:44px 0 0;text-align:center;font-family:{SB.DISPLAY};font-size:58px;line-height:1.2">{SLOGAN}</p>'
        f'<div style="flex:1.25"></div>'
        f'<p style="flex:none;margin:0 0 34px;text-align:center;font-family:{SB.BODY};font-weight:700;font-size:38px;color:{MUTED}">{DESC}</p>'))


def b_kicker_top():
    """The descriptor as a small kicker at the top, then the logo and slogan in the middle."""
    return page('B', box(
        f'<p style="flex:none;margin:36px 0 0;text-align:center;font-family:{SB.BODY};font-weight:700;font-size:38px;color:{MUTED}">{DESC}</p>'
        f'<div style="flex:1"></div>'
        f'<h1 style="flex:none;margin:0;line-height:0;display:flex;justify-content:center">{logo(800)}</h1>'
        f'<p style="flex:none;margin:44px 0 0;text-align:center;font-family:{SB.DISPLAY};font-size:58px;line-height:1.2">{SLOGAN}</p>'
        f'<div style="flex:1.2"></div>'))


def c_editorial_left():
    """A poster grid: logo and descriptor at the top left, the slogan big at the bottom left."""
    return page('C', box(
        f'<h1 style="flex:none;margin:30px 0 0 10px;line-height:0">{logo(600)}</h1>'
        f'<p style="flex:none;margin:30px 0 0 14px;font-family:{SB.BODY};font-weight:700;font-size:40px;color:{MUTED}">{DESC}</p>'
        f'<div style="flex:1"></div>'
        f'<p style="flex:none;margin:0 0 30px 10px;font-family:{SB.DISPLAY};font-size:118px;line-height:1.06;letter-spacing:-0.015em">'
        f'Your agent<br>meets theirs.</p>'))


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for name, fn in (('S1-A', a_centered_footer), ('S1-B', b_kicker_top), ('S1-C', c_editorial_left)):
        (OUT / f'{name}.dc.html').write_text(fn(), encoding='utf-8')
        print('wrote', OUT / f'{name}.dc.html')
