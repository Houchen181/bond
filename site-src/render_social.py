"""Render fixed-size social-post artboards (.dc.html) to PNG at twice their size.

    python render_social.py OUT_DIR project/S1-Cover.dc.html [more.dc.html ...]

Each artboard's size comes from its "$preview" (for example 1080 x 1350). The artboard is turned into a plain
page the same way r3check.py does it, rendered in headless Microsoft Edge with its Google fonts at device scale 2,
cropped to exactly 2 x width by 2 x height, and saved as OUT_DIR/<name>.png (the name without ".dc.html").
A PROBLEM line is printed when the content is bigger than the frame or a hole is left.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r3check as rc  # noqa: E402

PROBE = """<script>
window.addEventListener('load', async () => {
  try { await document.fonts.ready; } catch (e) {}
  await new Promise(r => setTimeout(r, 300));
  const d = document.documentElement;
  document.title = 'S=' + d.scrollWidth + 'x' + d.scrollHeight + ';V=' + innerWidth + 'x' + innerHeight;
});
</script>"""


def frame_size(src: str) -> tuple[int, int]:
    m = re.search(r'"\$preview":\{"width":(\d+),"height":(\d+)\}', src)
    if not m:
        sys.exit("no $preview size")
    return int(m.group(1)), int(m.group(2))


def edge_run(browser: str, html: Path, w: int, h: int, extra: list[str]) -> str:
    args = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
            f"--user-data-dir={rc.PROFILE}", f"--window-size={w},{h}", "--virtual-time-budget=12000", *extra,
            html.as_uri()]
    for _ in range(2):
        try:
            return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                  timeout=60).stdout
        except subprocess.TimeoutExpired:
            continue
    return ""


def probe(browser: str, html: Path, w: int, h: int) -> tuple[int, int, int, int]:
    dom = edge_run(browser, html, w, h, ["--dump-dom"])
    m = re.search(r"<title>S=(\d+)x(\d+);V=(\d+)x(\d+)</title>", dom)
    if not m:
        sys.exit(f"could not measure {html.name}")
    return tuple(int(g) for g in m.groups())  # type: ignore[return-value]


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out_dir = Path(sys.argv[1]).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    browser = rc.edge()
    for f in sys.argv[2:]:
        path = Path(f).resolve()
        src = path.read_text(encoding="utf-8")
        w, h = frame_size(src)
        static, problems = rc.to_static(src)
        static = static.replace(rc.PROBE, PROBE)
        name = path.name.replace(".dc.html", "")
        html = rc.OUT / f"{name}.html"
        rc.OUT.mkdir(exist_ok=True)
        html.write_text(static, encoding="utf-8")
        for p in problems:
            print(f"PROBLEM ({name}):", p)
        sw, sh, vw, vh = probe(browser, html, w, h)
        win_w, win_h = w + (w - vw), h + (h - vh)
        if (vw, vh) != (w, h):
            sw, sh, vw, vh = probe(browser, html, win_w, win_h)
        if sw > w or sh > h:
            print(f"PROBLEM ({name}): content is {sw}x{sh}, bigger than the {w}x{h} frame")
        shot = rc.OUT / f"{name}-raw.png"
        edge_run(browser, html, win_w, win_h, ["--force-device-scale-factor=2", f"--screenshot={shot}"])
        im = Image.open(shot).convert("RGB").crop((0, 0, 2 * w, 2 * h))
        dest = out_dir / f"{name}.png"
        im.save(dest, optimize=True)
        shot.unlink(missing_ok=True)
        print(f"{name}: {w}x{h} frame, viewport {vw}x{vh} -> {dest} ({im.size[0]}x{im.size[1]})")


if __name__ == "__main__":
    main()
