#!/usr/bin/env python3
"""Screenshot built pages so they can be checked the way a visitor sees them.

Usage: python3 build/shoot.py <file.html> [...] [--width 1440] [--mobile]
Writes PNGs to /tmp/shots/.
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/tmp/shots")
OUT.mkdir(exist_ok=True)


def main(argv):
    width = 1440
    mobile = False
    files = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--width":
            i += 1
            width = int(argv[i])
        elif a == "--mobile":
            mobile = True
            width = 390
        else:
            files.append(a)
        i += 1
    with sync_playwright() as p:
        br = p.chromium.launch(args=["--force-color-profile=srgb", "--font-render-hinting=none"])
        pg = br.new_page(viewport={"width": width, "height": 900}, device_scale_factor=1)
        for f in files:
            path = pathlib.Path(f).resolve()
            pg.goto(path.as_uri())
            pg.wait_for_timeout(900)
            # let every reveal finish, whatever the scroll position
            pg.evaluate("document.querySelectorAll('.reveal,.diagram').forEach(e=>e.classList.add('in'))")
            pg.wait_for_timeout(1400)
            name = path.stem + ("-m" if mobile else "")
            pg.screenshot(path=str(OUT / (name + ".png")), full_page=True)
            print(OUT / (name + ".png"))
        br.close()


if __name__ == "__main__":
    main(sys.argv[1:])
