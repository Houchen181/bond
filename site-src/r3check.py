"""Check a Design canvas artboard (.dc.html) without the canvas runtime.

    python r3check.py project/H-Home.dc.html            # height at 1440 + full-page PNG
    python r3check.py project/H-Home.dc.html --phone    # also a 500-wide PNG (Edge minimum; phone-ish)

It turns the artboard into a plain page (drops the support.js line, the x-dc
wrappers and the x-dc script, fills {{ copyLabel }} with "Copy", removes
onClick holes), renders it in headless Microsoft Edge with the Google fonts,
prints the page height at 1440 px wide and writes PNGs into out/ next to this
script. Any other {{ hole }}, <sc-for> or <sc-if> is reported, because a plain
page can't show them.
"""
from __future__ import annotations

import argparse
import atexit
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
EDGE = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

PROBE = """<script>
window.addEventListener('load', async () => {
  try { await document.fonts.ready; } catch (e) {}
  await new Promise(r => setTimeout(r, 300));
  const h = document.documentElement.scrollHeight;
  const w = document.documentElement.scrollWidth;
  document.title = 'H=' + h + ';W=' + w + ';VW=' + innerWidth;
});
</script>"""


def edge() -> str:
    for p in EDGE:
        if Path(p).exists():
            return p
    sys.exit("Microsoft Edge not found")


SLIDE_RE = re.compile(r'<sc-if value="\{\{\s*slide(\d+)\s*\}\}"[^>]*>(.*?)</sc-if>', re.S)


def slide_count(src: str) -> int:
    return max((int(n) for n, _ in SLIDE_RE.findall(src)), default=0)


def to_static(src: str, slide: int = 0) -> tuple[str, list[str]]:
    """A plain page; with `slide`, only that slide's <sc-if value="{{ slideN }}"> block is kept."""
    problems = []
    if slide:
        s0 = SLIDE_RE.sub(lambda m: m.group(2) if int(m.group(1)) == slide else "", src)
        if "<sc-if" in s0.split("</x-dc>")[0] and SLIDE_RE.search(src):
            problems.append("a nested <sc-if> inside a slide, or one that isn't a slideN block")
        src = s0
    s = src.replace('<script src="./support.js"></script>', "")
    s = re.sub(r'<script type="text/x-dc".*?</script>', "", s, flags=re.S)
    for t in ("<x-dc>", "</x-dc>", "<helmet>", "</helmet>"):
        s = s.replace(t, "")
    s = re.sub(r'\s+onClick="\{\{[^}]*\}\}"', "", s)
    s = re.sub(r"\{\{\s*\w*[Ll]abel\s*\}\}", "Copy", s)
    for m in sorted(set(re.findall(r"\{\{[^}]*\}\}", s))):
        problems.append(f"hole left: {m}")
    for tag in ("<sc-for", "<sc-if", "<dc-import"):
        if tag in s:
            problems.append(f"{tag}> used: a plain page renders it wrongly")
    if "data:" in re.sub(r"<script.*?</script>", "", s, flags=re.S):
        problems.append("a data: URI appears (not allowed on the canvas)")
    s = s.replace('<meta charset="utf-8">',
                  '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">', 1)
    s = s.replace("</body>", PROBE + "\n</body>", 1)
    return s, problems


# One private Edge profile per checker run, so several designers can check pages at the same time.
PROFILE = tempfile.mkdtemp(prefix="r3edge-")
atexit.register(shutil.rmtree, PROFILE, True)


def run(browser: str, html: Path, width: int, height: int, shot: Path | None) -> str:
    args = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
            f"--user-data-dir={PROFILE}",
            f"--window-size={width},{height}", "--virtual-time-budget=12000"]
    if shot:
        args.append(f"--screenshot={shot}")
    else:
        args.append("--dump-dom")
    args.append(html.as_uri())
    for _ in range(2):
        try:
            r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
            return r.stdout
        except subprocess.TimeoutExpired:
            continue
    return ""


def measure_once(browser: str, html: Path, window: int) -> tuple[int, int, int] | None:
    # A short window, so a page shorter than the window still reports its own height.
    dom = run(browser, html, window, 200, None)
    m = re.search(r"<title>H=(\d+);W=(\d+);VW=(\d+)</title>", dom)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def measure(browser: str, html: Path, width: int) -> tuple[int, int, int, int]:
    """Height, content width and viewport width with the viewport at `width` (the window is widened to
    make up for any window chrome headless Edge reserves). Returns the window width used last."""
    window = width
    got = measure_once(browser, html, window)
    if got and got[2] != width:
        window = width + (width - got[2])
        got = measure_once(browser, html, window)
    if not got:
        sys.exit(f"could not measure {html.name} at {width}px (Edge timed out or no H= title)")
    return got[0], got[1], got[2], window


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--phone", action="store_true", help="also render at 500 px wide (headless Edge cannot go narrower)")
    a = ap.parse_args()
    src_path = Path(a.file).resolve()
    OUT.mkdir(exist_ok=True)
    src = src_path.read_text(encoding="utf-8")
    stem = src_path.name.replace(".dc.html", "")
    b = edge()
    widths = [1440] + ([500] if a.phone else [])
    # A slideshow page (<sc-if value="{{ slide1 }}"> ... {{ slideN }}) is rendered once per slide.
    slides = slide_count(src)
    variants = [(k, f"{stem}-s{k}") for k in range(1, slides + 1)] if slides else [(0, stem)]
    heights: dict[int, list[int]] = {w: [] for w in widths}
    for slide, name in variants:
        static, problems = to_static(src, slide)
        html = OUT / f"{name}.html"
        html.write_text(static, encoding="utf-8")
        for p in problems:
            print(f"PROBLEM ({name}):", p)
        for w in widths:
            h, sw, vw, window = measure(b, html, w)
            heights[w].append(h)
            png = OUT / f"{name}-{w}.png"
            run(b, html, window, min(h, 16000), png)
            over = f"  OVERFLOWS sideways: content {sw}px wide in a {vw}px window" if sw > vw else ""
            print(f"{name} at {w}px (window {vw}px): height {h}px -> {png}{over}")
    if slides:
        hs = heights[1440]
        print(f"{stem}: {slides} slides; heights at 1440: {hs}; frame height = {max(hs)}")
        if max(hs) - min(hs) > 4:
            print("PROBLEM: slides differ in height at 1440, so the page jumps and the frame clips the tallest. "
                  "Give the slide stage a min-height that fits the tallest slide.")


if __name__ == "__main__":
    main()
