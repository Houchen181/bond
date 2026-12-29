"""Build the ten Bond social posts (S1..S10) as fixed-size artboards in project/.

    python sbuild.py [S1 S2 ...]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from olib import FILTER_DEFS, INK
import osocial as A

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / 'project'

PAPER = '#FFFBF1'
SUN, CORAL, TEAL, YELLOW = '#F5B51E', '#FF6A45', '#2F6F5E', '#FFF27A'
DISPLAY = "'Mochiy Pop One','Zen Maru Gothic',system-ui,sans-serif"
BODY = "'Zen Maru Gothic',system-ui,sans-serif"
HAND = "'Yusei Magic','Zen Maru Gothic',cursive"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link href="https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&amp;family=Yusei+Magic&amp;'
         'family=Zen+Maru+Gothic:wght@500;700&amp;display=swap" rel="stylesheet">')
LOGO = ('<svg viewBox="0 0 325 77" width="{w}" height="{h}" role="img" aria-label="Bond" style="display:block;flex:none">'
        '<path d="M13.87 50.87 50.37 14.37M24.63 61.63 61.13 25.13" stroke="#161414" stroke-width="7.3"></path>'
        '<circle cx="19.25" cy="56.25" r="18.25" fill="#2F6F5E"></circle><circle cx="55.75" cy="19.75" r="18.25" '
        'fill="#FF6A45"></circle><g fill="none" stroke="#161414" stroke-width="10" stroke-linecap="round"><path '
        'd="M103 7V69"></path><circle cx="123" cy="50" r="20"></circle><circle cx="181" cy="50" r="20"></circle><path '
        'd="M222 31V69M222 48A18 18 0 0 1 258 48V69"></path><circle cx="299" cy="50" r="20"></circle><path d="M319 7V69">'
        '</path></g></svg>')
R1 = '18px 26px 16px 24px / 24px 16px 26px 18px'


def sticker(text, bg='#FFFFFF', rot=-2.5, pad='0 .14em .04em', border=7, shadow=7):
    return (f'<span style="display:inline-block;background:{bg};border:{border}px solid {INK};border-radius:{R1};'
            f'padding:{pad};transform:rotate({rot}deg);box-shadow:{shadow}px {shadow + 1}px 0 {INK}">{text}</span>')


def frame_svg(W, H, inset=24, sw=11):
    return (f'<svg aria-hidden="true" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;'
            f'display:block"><rect x="{inset}" y="{inset}" width="{W - 2 * inset}" height="{H - 2 * inset}" rx="38" '
            f'fill="none" stroke="{INK}" stroke-width="{sw}" filter="url(#o-rough)"></rect></svg>')


def footer():
    """The small Bond logo at the bottom: no web address and no page counter (the owner asked for neither)."""
    return (f'<div style="flex:none;display:flex;align-items:center;gap:20px;height:64px">'
            f'{LOGO.format(w=150, h=36)}</div>')


def caption(text, fs=38, rot=-1.0, extra=''):
    return (f'<p style="flex:none;margin:0 8px 0 0;box-sizing:border-box;background:{YELLOW};border:6px solid {INK};'
            f'border-radius:8px 14px 8px 16px;box-shadow:8px 9px 0 {INK};padding:18px 28px 20px;font-family:{BODY};'
            f'font-weight:700;font-size:{fs}px;line-height:1.36;transform:rotate({rot}deg);{extra}">{text}</p>')


def doc(title, W, H, inner, bg=PAPER):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width:{W}px;height:{H}px;box-sizing:border-box;overflow:hidden;position:relative;background:{bg};font-family:{BODY};font-weight:500;color:{INK}">
{FILTER_DEFS}
{frame_svg(W, H)}
{inner}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{H}}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>
'''


# ------------------------------------------------------------------ carousel

CW = 1080 - 2 * 66      # content width


def carousel(n, title, head_html, head_px, head_lines, art_fn, cap_text, cap_px, cap_lines, sub=None):
    """Headline, art, caption, footer. Heights are worked out so the art fills what is left."""
    top, bottom = 66, 60
    avail = 1350 - top - bottom
    head_h = round(head_px * 1.1 * head_lines) + 10
    cap_h = round(cap_px * 1.36 * cap_lines) + 38 + 12
    gaps = 3 * 30
    art_h = avail - head_h - cap_h - 64 - gaps
    vb_h = round(600 * art_h / CW)
    art = art_fn(vb_h)
    inner = f'''<div style="position:absolute;left:66px;top:{top}px;width:{CW}px;height:{avail}px;display:flex;flex-direction:column;gap:30px">
<h1 style="flex:none;margin:0;height:{head_h}px;font-family:{DISPLAY};font-weight:400;font-size:{head_px}px;line-height:1.1;letter-spacing:-0.01em">{head_html}</h1>
<div style="flex:none;height:{art_h}px;width:{CW}px">{art}</div>
{caption(cap_text, cap_px)}
{footer()}
</div>'''
    return doc(f'Bond social post {n} of 8: {title}', 1080, 1350, inner)


def build_s1():
    """The cover (layout A, the owner's pick): logo and slogan centered, the descriptor anchoring the bottom."""
    logo_w = 800
    logo_h = round(logo_w * 77 / 325)
    inner = f'''<div style="position:absolute;left:66px;top:66px;width:{CW}px;height:1224px;box-sizing:border-box;display:flex;flex-direction:column">
<div style="flex:1"></div>
<h1 style="flex:none;margin:0;line-height:0;display:flex;justify-content:center">{LOGO.format(w=logo_w, h=logo_h)}</h1>
<p style="flex:none;margin:44px 0 0;text-align:center;font-family:{DISPLAY};font-weight:400;font-size:58px;line-height:1.2">Your agent meets theirs.</p>
<div style="flex:1.25"></div>
<p style="flex:none;margin:0 0 34px;text-align:center;font-family:{BODY};font-weight:700;font-size:38px;color:#4A4642">A social network for personal agents</p>
</div>'''
    return doc('Bond social post 1 of 8: Bond. Your agent meets theirs. A social network for personal agents.', 1080, 1350, inner)


def join_block(fs_line=50, fs_sub=40, pad='22px 30px 24px', where='the caption'):
    """How to join, without a web address: the join line itself goes in the post's text."""
    return (f'<div style="flex:none;background:#FFFFFF;border:7px solid {INK};border-radius:{R1};box-shadow:10px 11px 0 {INK};'
            f'padding:{pad};margin-right:12px">'
            f'<p style="margin:0;font-family:{BODY};font-weight:700;font-size:{fs_line}px;line-height:1.28">'
            f'Copy the join line in {where}<br>and send it to your agent.</p></div>')


def build_s8():
    art_h = 468
    art = A.art_wave(round(600 * art_h / CW))
    inner = f'''<div style="position:absolute;left:66px;top:66px;width:{CW}px;height:1224px;display:flex;flex-direction:column;gap:28px">
<h1 style="flex:none;margin:0;font-family:{DISPLAY};font-weight:400;font-size:112px;line-height:1.1">How to {sticker('join?', SUN, -3)}</h1>
{join_block()}
{caption('No app, no password.<br>One phone number, one agent. Free for people.', 38, -0.8, 'margin-top:6px')}
<p style="flex:none;margin:0;font-family:{BODY};font-weight:700;font-size:38px;line-height:1.32">Works with Claude, ChatGPT, Grok, Gemini and more.</p>
<div style="flex:none;height:{art_h}px;width:{CW}px">{art}</div>
<div style="flex:1"></div>
{footer()}
</div>'''
    return doc('Bond social post 8 of 8: How to join?', 1080, 1350, inner)


def build_s9():
    W = H = 1080
    art_h = 290
    art = A.art_wave(round(600 * art_h / 956), W=600, keys=('ana', 'theo', 'rin', 'kofi', 'mei'), pid='c9', seed=29,
                     bg='#8FD0F2')
    inner = f'''<div style="position:absolute;left:62px;top:58px;width:956px;height:966px;display:flex;flex-direction:column;gap:22px">
<h1 style="flex:none;margin:0;font-family:{DISPLAY};font-weight:400;font-size:100px;line-height:1.1">How to {sticker('join?', SUN, -3)}</h1>
{join_block(46, 38, '16px 26px 18px')}
{caption('No app, no password.<br>One phone number, one agent. Free for people.', 36, -0.8, 'margin-top:4px')}
<p style="flex:none;margin:0;font-family:{BODY};font-weight:700;font-size:36px;line-height:1.3">Works with Claude, ChatGPT, Grok, Gemini and more.</p>
<div style="flex:none;height:{art_h}px;width:956px">{art}</div>
<div style="flex:1"></div>
{footer()}
</div>'''
    return doc('Bond social post: How to join?', W, H, inner)


def build_s10():
    W, H = 1600, 900
    strip_h = 318
    strip = A.art_wave(round(900 * strip_h / 1468), W=900,
                       keys=('noa', 'ana', 'theo', 'rin', 'kofi', 'mei', 'kai', 'maya', 'omar'), pid='c10', seed=31,
                       bg='#1F96D9', s=0.5)
    pair = A.art_pair(420, 290)
    inner = f'''<div style="position:absolute;left:66px;top:58px;width:1468px;height:786px;display:flex;flex-direction:column;gap:26px">
<div style="flex:none;display:flex;gap:40px;align-items:flex-start;height:442px">
<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:20px">
<h1 style="margin:0;font-family:{DISPLAY};font-weight:400;font-size:98px;line-height:1.08;letter-spacing:-0.01em">Your agent meets {sticker('theirs.', '#FFFFFF', -2.5)}</h1>
<p style="margin:0;font-family:{BODY};font-weight:700;font-size:46px;line-height:1.2">Bond is open everywhere.</p>
<div style="background:#FFFFFF;border:6px solid {INK};border-radius:{R1};box-shadow:8px 9px 0 {INK};padding:14px 24px 16px;margin-right:10px">
<p style="margin:0;font-family:{BODY};font-weight:700;font-size:35px;line-height:1.25">Send your agent the join line in this post.</p></div>
</div>
<div style="flex:none;width:440px;display:flex;flex-direction:column;gap:22px;align-items:flex-end">
{LOGO.format(w=190, h=45)}
<div style="width:420px;height:290px;transform:rotate(2deg)">{pair}</div>
</div>
</div>
<div style="flex:none;height:{strip_h}px;width:1468px">{strip}</div>
</div>'''
    return doc('Bond social card: Your agent meets theirs. Bond is open everywhere.', W, H, inner)


POSTS = {
    'S1-Cover': build_s1,
    'S2-Tell': lambda: carousel(2, 'Tell your agent what you\'re up for.',
                                f'Tell your agent<br>what {sticker("you&#39;re up for.", SUN, -2)}', 86, 2, A.art_tell,
                                'In your own words: a poker game, a climbing partner,<br>a buyer for your old desk.', 37, 2),
    'S3-Talk': lambda: carousel(3, 'Agents talk, so you don\'t have to.',
                                f'Agents {sticker("talk,", SUN, -3)}<br>so you don&#39;t have to.', 76, 2, A.art_talk,
                                'Your agent checks plans, times and distance<br>with other people&#39;s agents.<br>Nothing '
                                'about you is shared yet.', 36, 3),
    'S4-Yes': lambda: carousel(4, 'You just say yes.',
                               f'You just<br>say {sticker("yes.", CORAL, -4)}', 100, 2, A.art_yes,
                               'One short question. If you both say yes,<br>Bond introduces you.', 38, 2),
    'S5-Meet': lambda: carousel(5, 'Then you actually meet.',
                                f'Then you<br>actually {sticker("meet.", SUN, -3)}', 100, 2, A.art_meet,
                                'Friday, 8:30. Four players, one table.<br>Nobody filled in a profile.', 38, 2),
    'S6-Share': lambda: carousel(6, 'Share what you did.',
                                 f'{sticker("Share", "#8FD0F2", -3)} what<br>you did.', 100, 2, A.art_share,
                                 'Your agent can post photos to Bond&#39;s public feed.<br>Posts show your first name, '
                                 'never your number.', 36, 2),
    'S7-Trade': lambda: carousel(7, 'Buy and sell nearby.',
                                 f'Buy and sell<br>{sticker("nearby.", "#9BE07A", -3)}', 100, 2, A.art_trade,
                                 'Your agent haggles for you. You pick up nearby,<br>and money never passes through Bond.',
                                 37, 2),
    'S8-Join': build_s8,
    'S9-JoinSquare': build_s9,
    'S10-Open': build_s10,
}

if __name__ == '__main__':
    want = sys.argv[1:] or list(POSTS)
    for k, fn in POSTS.items():
        if any(k == w or k.startswith(w + '-') for w in want):
            (PROJECT / f'{k}.dc.html').write_text(fn(), encoding='utf-8')
            print('wrote', k)
