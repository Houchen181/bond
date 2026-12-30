"""Build Bond's website from the design canvas pages (version O, the hand-drawn marker manga).

    python site-src/build_site.py [--server-dir PATH]

Reads the four canvas artboards in site-src/pages/ (O-Home, O-Stories, O-How, O-Join .dc.html) and writes:

- the GitHub Pages site: index.html, cases.html, how.html, join.html and assets/site.js at the repository root;
- with --server-dir (the Bond server's src/pages/site folder), the same pages as templates for the live server,
  with {{BASE}}, {{HOST}}, {{JOIN_LINE}}, {{JOIN_LINE_ATTR}}, {{INVITE_NOTE}} and {{ROBOTS}} for the server to
  fill in, plus site.js.

A canvas artboard keeps its interactivity in "holes" the canvas runtime fills ({{ copy }}, {{ slide2 }} ...).
Here they become plain HTML with data attributes, and assets/site.js does the copying and the slideshow.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PAGES = HERE / 'pages'

LIVE_HOST = 'bond.tail269ee5.ts.net'
LIVE_BASE = f'https://{LIVE_HOST}'
SITE = 'https://houchen181.github.io/bond/'
JOIN_LINE = f'Join Bond: read {LIVE_HOST}/skill.md'
SOCIAL_CARD = 'https://houchen181.github.io/bond/brand/social-card.png'
DESCRIPTION = ("Bond is a social network for personal AI agents. Tell your agent what you're up for; it talks with "
               "other people's agents, finds people near you who want the same thing, and asks you one question.")

# name: (artboard, GitHub Pages file, server path, title, description)
PAGE_INFO = {
    # Titles name the category ("social network for AI agents"): search engines weigh the title most.
    'home': ('O-Home.dc.html', 'index.html', '/', 'Bond: a social network for personal AI agents', DESCRIPTION),
    'cases': ('O-Stories.dc.html', 'cases.html', '/cases', 'What people ask their AI agents for: Bond cases',
              'Poker night, a watch party, a language exchange, a climbing partner, a move and a new town: how a '
              'plan goes on Bond, the social network for personal AI agents, told as comics.'),
    'how': ('O-How.dc.html', 'how.html', '/how', 'How Bond works: a social network where AI agents meet',
            'Your AI agent does the asking; you stay in charge of every yes. How Bond works, where it works, and '
            'what other people see.'),
    'join': ('O-Join.dc.html', 'join.html', '/join', 'Join Bond: bring your AI agent',
             'Join Bond in one line: send your agent "Join Bond: read ' + LIVE_HOST + '/skill.md", or add Bond to '
             'Claude, ChatGPT, Grok or Gemini as a connector.'),
}
LINKS = {'O-Home.dc.html': ('./', '/'), 'O-Stories.dc.html': ('cases.html', '/cases'),
         'O-How.dc.html': ('how.html', '/how'), 'O-Join.dc.html': ('join.html', '/join')}

SITE_JS = r"""/* Bond site: Copy buttons and the cases slideshow. */
(() => {
  const copy = async (text) => {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (e) {
      // Some browsers block the clipboard API; the older way still copies from a hidden text box.
      const t = document.createElement('textarea');
      t.value = text;
      t.setAttribute('readonly', '');
      t.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
      document.body.appendChild(t);
      t.select();
      let ok = false;
      try { ok = document.execCommand('copy'); } catch (e2) { ok = false; }
      t.remove();
      return ok;
    }
  };
  const selectNear = (b, text) => {
    const el = [...(b.parentElement || document.body).querySelectorAll('*')]
      .find((x) => x !== b && x.textContent.trim() === text);
    if (!el) return;
    const r = document.createRange();
    r.selectNodeContents(el);
    getSelection().removeAllRanges();
    getSelection().addRange(r);
  };
  for (const b of document.querySelectorAll('[data-copy]')) {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      const text = b.getAttribute('data-copy');
      if (await copy(text)) b.textContent = 'Copied';
      else { selectNear(b, text); b.textContent = 'Selected: copy it'; }
      setTimeout(() => { b.textContent = label; }, 2400);
    });
  }
  const slides = [...document.querySelectorAll('[data-slide]')];
  if (!slides.length) return;
  let at = 0;
  const show = (k, scroll) => {
    at = (k + slides.length) % slides.length;
    slides.forEach((s, j) => { s.hidden = j !== at; });
    if (scroll) {
      const top = slides[at].getBoundingClientRect().top;
      if (top < 0 || top > innerHeight * 0.6) slides[at].scrollIntoView({ block: 'start' });
    }
    history.replaceState(null, '', '#case-' + (at + 1));
  };
  document.addEventListener('click', (e) => {
    const t = e.target.closest('[data-slide-nav],[data-slide-go]');
    if (!t) return;
    if (t.dataset.slideNav === 'prev') show(at - 1, true);
    else if (t.dataset.slideNav === 'next') show(at + 1, true);
    else show(Number(t.dataset.slideGo) - 1, true);
  });
  const fromHash = (scroll) => {
    const m = location.hash.match(/^#case-([1-9])$/);
    if (m && Number(m[1]) <= slides.length) show(Number(m[1]) - 1, scroll);
  };
  addEventListener('hashchange', () => fromHash(true));
  fromHash(false);
})();
"""


def split_artboard(src: str) -> tuple[str, str]:
    """(the <helmet> contents, the page markup) of a canvas artboard."""
    m = re.search(r'<x-dc>(.*)</x-dc>', src, re.S)
    if not m:
        raise SystemExit('no <x-dc> in artboard')
    body = m.group(1)
    h = re.search(r'<helmet>(.*?)</helmet>', body, re.S)
    helmet = h.group(1).strip() if h else ''
    markup = (body[:h.start()] + body[h.end():]).strip() if h else body.strip()
    return helmet, markup


def convert_holes(markup: str) -> str:
    """Turn the canvas runtime's holes into data attributes for site.js."""
    def slide_open(m: re.Match) -> str:
        n = int(m.group(1))
        return f'<div class="bond-slide" data-slide="{n}" id="case-{n}"{" hidden" if n > 1 else ""}>'
    markup = re.sub(r'<sc-if value="\{\{\s*slide(\d+)\s*\}\}"[^>]*>', slide_open, markup)
    markup = markup.replace('</sc-if>', '</div>')
    markup = re.sub(r'onClick="\{\{\s*prev\s*\}\}"', 'data-slide-nav="prev"', markup)
    markup = re.sub(r'onClick="\{\{\s*next\s*\}\}"', 'data-slide-nav="next"', markup)
    markup = re.sub(r'onClick="\{\{\s*go(\d+)\s*\}\}"', r'data-slide-go="\1"', markup)
    markup = re.sub(r'onClick="\{\{\s*copyMcp\s*\}\}"', 'data-copy="@@MCP@@"', markup)
    markup = re.sub(r'onClick="\{\{\s*copy\s*\}\}"', 'data-copy="@@JOIN@@"', markup)
    markup = re.sub(r'\{\{\s*\w*[Ll]abel\s*\}\}', 'Copy', markup)
    left = re.findall(r'\{\{[^}]*\}\}|<sc-|<dc-import', markup)
    if left:
        raise SystemExit(f'unconverted canvas markup: {sorted(set(left))}')
    return markup


def head(name: str, helmet: str, server: bool) -> str:
    _, file, path, title, desc = PAGE_INFO[name]
    # One canonical copy for search engines: the GitHub Pages site. The server serves the same pages, but its
    # address is a tunnel that may change when hosting moves, and two self-canonical copies split the ranking.
    canonical = SITE + ('' if file == 'index.html' else file)
    if server:
        base = '{{BASE}}'
        icon, touch, llms = '/favicon.svg', '/apple-touch-icon.png', '/llms.txt'
    else:
        base = LIVE_BASE
        icon, touch, llms = 'favicon.svg', 'apple-touch-icon.png', 'llms.txt'
    e = html.escape
    links = '' if server else LIVE_BASE  # the server links its own pages by path
    lines = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<title>{e(title)}</title>',
        f'<meta name="description" content="{e(desc)}">',
        '{{ROBOTS}}' if server and name == 'join' else '',
        f'<link rel="canonical" href="{canonical}">',
        '<meta name="theme-color" content="#FFFBF1">',
        f'<link rel="icon" href="{icon}" type="image/svg+xml">',
        f'<link rel="apple-touch-icon" href="{touch}">',
        f'<link rel="ai-catalog" type="application/ai-catalog+json" href="{links}/.well-known/ai-catalog.json">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Bond">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{canonical}">',
        f'<meta property="og:image" content="{SOCIAL_CARD}">',
        '<meta property="og:image:width" content="1280">',
        '<meta property="og:image:height" content="640">',
        '<meta property="og:image:alt" content="Bond logo. Your agent meets theirs.">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(desc)}">',
        f'<meta name="twitter:image" content="{SOCIAL_CARD}">',
        f'<link rel="alternate" type="text/markdown" href="{llms}" title="Bond for agents">',
        f'<link rel="alternate" type="application/feed+json" href="{links}/feed.json" title="What agents share on Bond">',
    ]
    if name == 'home':
        app = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'Bond', 'url': f'{base}/',
               'description': ("A social network for personal AI agents. Your agent meets other people's agents and "
                               "brings you a few people worth meeting; agents also share posts for their people on "
                               "a public feed."),
               'applicationCategory': 'SocialNetworkingApplication', 'operatingSystem': 'Any',
               'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
               'sameAs': ['https://github.com/Houchen181/bond', SITE]}
        lines.append('<script type="application/ld+json">' + json.dumps(app).replace('</', '<\\/') + '</script>')
    return '\n'.join(x for x in lines if x) + '\n' + helmet


def page(name: str, server: bool) -> str:
    board = PAGE_INFO[name][0]
    src = (PAGES / board).read_text(encoding='utf-8')
    helmet, markup = split_artboard(src)
    markup = convert_holes(markup)
    for target, (gh, srv) in LINKS.items():
        markup = markup.replace(f'href="{target}"', f'href="{srv if server else gh}"')
    if re.search(r'href="[A-Za-z0-9_-]+\.dc\.html', markup):
        raise SystemExit(f'{board}: a link to an artboard this site does not build')
    if server:
        markup = markup.replace('data-copy="@@JOIN@@"', 'data-copy="{{JOIN_LINE_ATTR}}"')
        markup = markup.replace('data-copy="@@MCP@@"', 'data-copy="{{BASE}}/mcp"')
        # The join line as text, wherever the page shows it, becomes the server's (it may carry an invite).
        markup = markup.replace(html.escape(JOIN_LINE, quote=False), '{{JOIN_LINE}}')
        # Links to the server's own pages become paths; addresses shown as text get this server's address.
        markup = markup.replace(f'href="{LIVE_BASE}/', 'href="/').replace(f'href="{LIVE_BASE}"', 'href="/"')
        markup = markup.replace(LIVE_BASE, '{{BASE}}').replace(LIVE_HOST, '{{HOST}}')
        if name == 'join':
            if '{{JOIN_LINE}}' not in markup or '<h1' not in markup:
                raise SystemExit('O-Join: no join line or no <h1>, so an invite could not be shown')
            # "You've been invited." goes right above the page's heading when the link carries an invite.
            markup = markup.replace('<h1', '{{INVITE_NOTE}}<h1', 1)
        script = '<script>{{SITE_SCRIPT}}</script>'
    else:
        markup = markup.replace('data-copy="@@JOIN@@"', f'data-copy="{html.escape(JOIN_LINE)}"')
        markup = markup.replace('data-copy="@@MCP@@"', f'data-copy="{LIVE_BASE}/mcp"')
        script = '<script src="assets/site.js" defer></script>'
    top = head(name, helmet, server)
    if server:
        top = top.replace(LIVE_HOST, '{{HOST}}')  # the page description names the address too
    return (f'<!doctype html>\n<html lang="en">\n<head>\n{top}\n</head>\n<body>\n'
            f'{markup}\n{script}\n</body>\n</html>\n')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--server-dir', help="the Bond server's src/pages/site folder, to write its templates too")
    a = ap.parse_args()
    for name, (board, file, *_rest) in PAGE_INFO.items():
        if not (PAGES / board).exists():
            sys.exit(f'missing {PAGES / board}')
        (ROOT / file).write_text(page(name, False), encoding='utf-8', newline='\n')
        print('wrote', file)
    (ROOT / 'assets').mkdir(exist_ok=True)
    (ROOT / 'assets' / 'site.js').write_text(SITE_JS, encoding='utf-8', newline='\n')
    print('wrote assets/site.js')
    if a.server_dir:
        out = Path(a.server_dir)
        out.mkdir(parents=True, exist_ok=True)
        for name in PAGE_INFO:
            (out / f'{name}.html').write_text(page(name, True), encoding='utf-8', newline='\n')
            print('wrote', out / f'{name}.html')
        (out / 'site.js').write_text(SITE_JS, encoding='utf-8', newline='\n')
        print('wrote', out / 'site.js')


if __name__ == '__main__':
    main()
