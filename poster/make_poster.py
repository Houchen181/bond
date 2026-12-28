"""Make Bond's notice-board poster and a square card for social posts.

    python poster/make_poster.py [--url URL] [--out DIR] [--no-tabs] [--browser PATH]

Writes, into DIR (default: this folder):
  poster.pdf   US Letter, vector, ready to print
  poster.png   the same page at 192 dpi (1632 x 2112)
  card.png     1080 x 1080, for social posts

The QR code points to URL (default https://houchen181.github.io/bond/).
--no-tabs drops the tear-off tabs along the bottom (for shop windows).

Needs Python 3.9+, segno (pip install segno) and Microsoft Edge or Google
Chrome for rendering (found automatically; or pass --browser PATH).
Templates live in poster/src/; the logo comes from brand/.
"""
from __future__ import annotations

import argparse
import html
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import segno
except ImportError:  # pragma: no cover
    sys.exit("This script needs segno for the QR code: pip install segno")

HERE = Path(__file__).resolve().parent
SITE = HERE.parent
SRC = HERE / "src"
BRAND = SITE / "brand"

DEFAULT_URL = "https://houchen181.github.io/bond/"
INK = "#1d1b19"
TAB_COUNT = 8

CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_browser(given: str | None) -> str:
    if given:
        if not Path(given).exists() and not shutil.which(given):
            sys.exit(f"Browser not found: {given}")
        return given
    for c in CANDIDATES:
        if Path(c).exists():
            return c
    for name in ("msedge", "microsoft-edge", "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        found = shutil.which(name)
        if found:
            return found
    sys.exit("No Edge or Chrome found; pass --browser PATH")


def inline_svg(path: Path) -> str:
    """An SVG file's markup, ready to paste into HTML."""
    text = path.read_text(encoding="utf-8").strip()
    if text.startswith("<?xml"):
        text = text[text.index("?>") + 2:].strip()
    return text


def url_text(url: str) -> str:
    """The URL as people would type it: no scheme, no trailing slash."""
    text = url.split("://", 1)[-1]
    return text[:-1] if text.endswith("/") else text


def tab_html(mark: str) -> str:
    one = (
        f'<div class="tab">{mark}<div class="tab-in">'
        "<small>Tell your agent</small>"
        "<code>Join Bond: read</code><code>bond.tail269ee5</code><code>.ts.net/skill.md</code>"
        "</div></div>"
    )
    return one * TAB_COUNT


def fill(template: Path, values: dict[str, str]) -> str:
    text = template.read_text(encoding="utf-8")
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    leftover = [part.split("}}")[0] for part in text.split("{{")[1:]]
    if leftover:
        sys.exit(f"Unfilled placeholders in {template.name}: {', '.join(leftover)}")
    return text


def run(browser: str, args: list[str], page: Path, out: Path) -> None:
    for attempt in (1, 2):
        # A fresh profile each time, so a browser that is still closing can't swallow the next job.
        with tempfile.TemporaryDirectory() as profile:
            cmd = [
                browser, "--headless=new", "--disable-gpu", "--disable-lcd-text", "--hide-scrollbars",
                "--no-first-run", "--no-default-browser-check", f"--user-data-dir={profile}", *args, page.as_uri(),
            ]
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
            except subprocess.TimeoutExpired:
                result = None
            if result is not None and result.returncode == 0 and out.exists():
                return
            if attempt == 2:
                detail = "timed out" if result is None else f"exit {result.returncode}: {result.stderr[-800:]}"
                sys.exit(f"Rendering {out.name} failed ({detail})")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", default=DEFAULT_URL, help=f"where the QR code points (default {DEFAULT_URL})")
    ap.add_argument("--out", default=str(HERE), help="output folder (default: this script's folder)")
    ap.add_argument("--no-tabs", action="store_true", help="leave out the tear-off tabs")
    ap.add_argument("--browser", help="path to msedge or chrome")
    a = ap.parse_args()

    if not a.url.startswith(("https://", "http://")):
        sys.exit("--url must start with https:// or http://")
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    browser = find_browser(a.browser)

    qr = segno.make(a.url, error="m")
    qr_svg = qr.svg_inline(dark=INK, light="#ffffff", border=4, omitsize=True)
    mark = inline_svg(BRAND / "mark.svg")
    values = {
        "LOGO": inline_svg(BRAND / "logo.svg"),
        "MARK": mark,
        "QR": qr_svg,
        "URL": html.escape(a.url, quote=True),
        "URL_TEXT": html.escape(url_text(a.url)),
        "TABS": "" if a.no_tabs else tab_html(mark),
        "TABS_CLASS": "no-tabs" if a.no_tabs else "has-tabs",
    }

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        poster = tmp_dir / "poster.html"
        card = tmp_dir / "card.html"
        poster.write_text(fill(SRC / "poster.html", values), encoding="utf-8")
        card.write_text(fill(SRC / "card.html", values), encoding="utf-8")

        pdf = out / "poster.pdf"
        png = out / "poster.png"
        square = out / "card.png"
        for f in (pdf, png, square):
            f.unlink(missing_ok=True)
        run(browser, [f"--print-to-pdf={pdf}", "--no-pdf-header-footer", "--print-to-pdf-no-header"], poster, pdf)
        run(browser, ["--window-size=816,1056", "--force-device-scale-factor=2", f"--screenshot={png}"], poster, png)
        run(browser, ["--window-size=1080,1080", "--force-device-scale-factor=1", f"--screenshot={square}"], card, square)

    for f in (pdf, png, square):
        if not f.exists():
            sys.exit(f"Missing output: {f}")
        print(f"wrote {f}")
    print(f"QR code: {a.url} (version {qr.version}, error correction {qr.error})")


if __name__ == "__main__":
    main()
