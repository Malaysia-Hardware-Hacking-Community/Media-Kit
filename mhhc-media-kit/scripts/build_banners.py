"""Generate roll-up and wide banner SVGs. Horizontal sizes are placeholders in mm."""

import argparse
from math import isfinite

from artwork import LINK, LOCALES, ROOT, Page

BANNERS = ROOT / "templates/banners"
PRIMARY = (2131 * 25.4 / 72, 5962 * 25.4 / 72)
SIZES = {"2131x5962pt": PRIMARY, "800x2000mm": (800, 2000), "850x2000mm": (850, 2000)}


def classic():
    w, h = PRIMARY
    p = Page(w, h, "black-on-white", "MHHC / Classic roll-up")
    p.guides(0, 50, 100)
    width = w - 100
    p.logo("logo-horizontal", 50, 20, width)
    p.logo("logo-full", w / 2 - 0.52 * width, 360, width, "stacked")
    p.qr(w / 2 - 120, 1255, 240)
    p.logo("logo-horizontal", 50, h - 295, width, "logo-footer")
    p.save(BANNERS / "src/mhhc-rollup-2131x5962pt-classic-black-on-white.svg")


def rollup(size, theme):
    w, h = SIZES[size]
    p = Page(w, h, theme, "MHHC / Event roll-up")
    p.guides(0, 50, 100)
    p.logo("logo-horizontal", 55, 32, w - 110)
    p.rule(56, 250, w - 112, 1.25)
    p.logo("logo-full", w / 2 - 0.52 * w, h * 0.314, w, "stacked")
    p.rule(56, h - 504, w - 112, 1.25)
    p.qr(w - 258, h - 407, 180)

    def content():
        p.text("language", 56, 323, LOCALES[p.lang]["name"], 26, color="dim")
        p.text("text-title", 54, 460, "[EVENT]", 79 if p.lang == "en" else 57, "canva")
        p.text("text-date-venue", 56, 568, "[Date / Venue]", 34, "mono")
        p.text("text-cta", 56, h - 336, "[Join us]", 46, "heading")
        p.text("text-links", 56, h - 259, LINK, 17, "mono", "dim")

    p.languages(content)
    p.save(BANNERS / f"src/mhhc-rollup-{size}-event-{theme}.svg")


def horizontal(width, height, theme):
    if not (isfinite(width) and isfinite(height) and width >= height * 2 and height >= 500):
        raise ValueError(
            "Use a wide page (at least 2:1, height at least 500 mm) or recompose the design."
        )
    p = Page(width, height, theme, "MHHC / Horizontal banner / PLACEHOLDER SIZE")
    p.guides(0, 50)
    scale = min(width / 3000, height / 1000, (width - 100) / 2800)
    p.parts.append(
        f'<g transform="translate({width / 2 - 1500 * scale} {height / 2 - 500 * scale}) scale({scale})">'
    )
    p.logo("logo-horizontal", 100, 334, 1040)
    p.rule(1260, 550, 1210, 2)
    size = min(200, 240 / scale)
    p.qr(2740 - size / 2, 500 - size / 2, size)

    def content():
        p.text("language", 1260, 300, LOCALES[p.lang]["name"], 39, color="dim")
        p.text("text-title", 1250, 480, "[EVENT TITLE]", 108 if p.lang == "en" else 86, "canva")
        p.text("text-date-venue", 1260, 686, "[Date / Venue]", 62, "mono")

    p.languages(content)
    p.parts.append("</g>")
    p.save(BANNERS / f"src/mhhc-banner-horizontal-placeholder-size-{theme}.svg")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=float, default=3000)
    parser.add_argument("--height", type=float, default=1000)
    args = parser.parse_args()
    for colorway in ("black-on-paper", "white-on-ink"):
        horizontal(args.width, args.height, colorway)
        for key in SIZES:
            rollup(key, colorway)
    classic()
