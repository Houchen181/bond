"""Render Bond's PNG brand files from the HTML sources next to this script.

    python brand/src/build_svgs.py   # first, if the measurements changed
    python brand/src/render.py

Writes brand/social-card.png (1280 x 640), brand/mark-512.png (transparent),
brand/avatar-512.png (opaque, for profile pictures) and apple-touch-icon.png
(180 x 180, site root). Needs Microsoft Edge or
Google Chrome; pass --browser PATH if neither is found.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRAND = HERE.parent
SITE = BRAND.parent

JOBS = [
    # source html, output png, width, height, transparent
    ("social-card.html", BRAND / "social-card.png", 1280, 640, False),
    ("mark-512.html", BRAND / "mark-512.png", 512, 512, True),
    ("avatar-512.html", BRAND / "avatar-512.png", 512, 512, False),
    ("apple-touch-icon.html", SITE / "apple-touch-icon.png", 180, 180, False),
]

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
        return given
    for c in CANDIDATES:
        if Path(c).exists():
            return c
    for name in ("msedge", "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        found = shutil.which(name)
        if found:
            return found
    sys.exit("No Edge or Chrome found; pass --browser PATH")


def screenshot(browser: str, src: Path, out: Path, w: int, h: int, transparent: bool) -> None:
    for attempt in (1, 2):
        # A fresh profile each time, so a browser that is still closing can't swallow the next job.
        with tempfile.TemporaryDirectory() as profile:
            args = [
                browser, "--headless=new", "--disable-gpu", "--disable-lcd-text", "--hide-scrollbars",
                "--no-first-run", "--no-default-browser-check", f"--user-data-dir={profile}",
                f"--window-size={w},{h}", f"--screenshot={out}",
            ]
            if transparent:
                args.append("--default-background-color=00000000")
            args.append(src.as_uri())
            try:
                subprocess.run(args, check=True, capture_output=True, timeout=60)
                if out.exists():
                    return
            except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as err:
                if attempt == 2:
                    sys.exit(f"Rendering failed for {out.name}: {err}")
    sys.exit(f"Rendering failed: {out}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--browser", help="path to msedge or chrome")
    a = ap.parse_args()
    browser = find_browser(a.browser)
    for name, out, w, h, transparent in JOBS:
        screenshot(browser, HERE / name, out, w, h, transparent)
        print(f"wrote {out.relative_to(SITE)} ({w}x{h})")


if __name__ == "__main__":
    main()
