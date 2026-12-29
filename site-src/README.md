# Site source

Bond's website (index.html, cases.html, how.html, join.html and assets/site.js at the root of this repository)
is built from four artboards of the design canvas, in the hand-drawn marker manga style ("version O").

- `pages/`: the artboards as the canvas holds them (`O-Home`, `O-Stories`, `O-How`, `O-Join` `.dc.html`).
  `O-Home` is the canvas's "Cleaner home A: calm" (`O-Home-Clean.dc.html`), live since 2026-12-29.
- `build_site.py`: turns them into the site. The canvas runtime's holes (Copy buttons, the cases slideshow)
  become data attributes that `assets/site.js` handles.

```sh
python site-src/build_site.py                                                # this site
python site-src/build_site.py --server-dir ../mutuals/apps/server/src/pages/site   # and the live server's copy
```

The live server (private repository) serves the same pages at /, /cases, /how and /join with its own address
filled in; /join also shows invite codes. Rebuild both after changing a page.

- `o-gen/`: the Python that draws the artboards and the social images (`oclean.py` for the home page,
  `obuild.py` for the other pages, `sbuild.py` for `kit/social`). They were run in the canvas workspace, where `project/` sits two folders up
  from them; copy them there, or adjust `ROOT`, to run them again.
- `r3check.py`: renders an artboard in headless Edge, measures it and saves PNGs (also one per slide).
- `render_social.py`: renders the social-post artboards to the PNGs in `kit/social`.
