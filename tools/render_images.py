#!/usr/bin/env python3
"""Render the images of this repository from their HTML sources.

    python3 tools/render_images.py                 all diagrams and the social card
    python3 tools/render_images.py timeline        only the diagrams named (file name without .html)
    python3 tools/render_images.py --page SRC.html OUT.png WIDTH HEIGHT [SCALE]
                                                   any other page, at an exact size

Diagrams:    assets/src/<name>.html -> assets/<name>.png, 1200 px wide at 2x, empty space below trimmed.
Social card: assets/social-card.html -> assets/social-card.png, 1280 x 640 at 1x.

Needs a Chromium-based browser and the Pillow package (pip install pillow).
If the browser is not found, set the CHROME environment variable to its path.
After rendering, look at every image: overflowing or overlapping text is not detected here.
"""
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets", "src")
OUT = os.path.join(ROOT, "assets")

CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
]


def find_browser():
    env = os.environ.get("CHROME")
    if env:
        return env
    for path in CANDIDATES:
        if os.path.exists(path):
            return path
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return found
    sys.exit("No Chromium-based browser found. Set the CHROME environment variable to its path.")


def screenshot(browser, src, out, width, height, scale):
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run(
            [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
             "--user-data-dir=" + profile, "--window-size=%d,%d" % (width, height),
             "--force-device-scale-factor=%g" % scale, "--virtual-time-budget=3000",
             "--screenshot=" + out, "file://" + os.path.abspath(src)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180, check=False)
    if not os.path.exists(out):
        sys.exit("The browser did not write " + out)


def render_diagram(browser, name):
    src = os.path.join(SRC, name + ".html")
    out = os.path.join(OUT, name + ".png")
    if not os.path.exists(src):
        sys.exit("No such source: " + src)
    screenshot(browser, src, out, 1200, 2400, 2)
    image = Image.open(out).convert("RGB")
    box = ImageChops.difference(image, Image.new("RGB", image.size, (255, 255, 255))).getbbox()
    if box:
        image = image.crop((0, 0, image.size[0], box[3]))
    image.save(out, optimize=True)
    return out, image.size


def render_page(browser, src, out, width, height, scale):
    screenshot(browser, src, out, width, height, scale)
    image = Image.open(out).convert("RGB")
    wanted = (int(round(width * scale)), int(round(height * scale)))
    if image.size != wanted:
        image = image.crop((0, 0, wanted[0], wanted[1]))
    image.save(out, optimize=True)
    return out, image.size


def report(out, size):
    print("%-44s %5d x %-5d %7.0f KB" % (os.path.relpath(out, ROOT) if out.startswith(ROOT) else out,
                                        size[0], size[1], os.path.getsize(out) / 1024))


def main(argv):
    browser = find_browser()
    if argv and argv[0] == "--page":
        if len(argv) not in (5, 6):
            sys.exit(__doc__)
        scale = float(argv[5]) if len(argv) == 6 else 1
        report(*render_page(browser, argv[1], argv[2], int(argv[3]), int(argv[4]), scale))
        return
    names = argv or sorted(f[:-5] for f in os.listdir(SRC) if f.endswith(".html"))
    for name in names:
        report(*render_diagram(browser, name))
    if not argv:
        card = os.path.join(OUT, "social-card.html")
        report(*render_page(browser, card, os.path.join(OUT, "social-card.png"), 1280, 640, 1))


if __name__ == "__main__":
    main(sys.argv[1:])
