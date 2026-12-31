"""Create the standard editable sheets with --build. Export existing edits by default."""

import argparse
from itertools import product

from artwork import LINK, LOCALES, ROOT, Page, export_print, locale_png

POSTERS = ROOT / "templates/posters"
SIZES = {"a4": (210, 297), "a3": (297, 420), "a2": (420, 594)}
CONTENT = {
    "event": ("[Event title]", "[Short description]", ["[Date]", "[Time]", "[Venue]"], "[Event link]"),
    "recruitment": ("[Headline]", "[Short pitch]", ["[Who can join]", "[How to join]"], "[Join link]"),
    "workshop": (
        "[Workshop]",
        "[Prerequisites]",
        ["[Topic one]", "[Topic two]", "[Topic three]"],
        "[Sign-up link]",
    ),
}


def poster(size, orientation, kind, theme):
    wide = orientation == "landscape"
    w, h = SIZES[size]
    scale = w / 210
    if wide:
        w, h = h, w
    p = Page(w + 6, h + 6, theme, f"MHHC / {size.upper()} / {kind}")
    p.guides(3, 13)
    p.parts.append(f'<g transform="translate(3 3) scale({scale})">')
    right = w / scale - 14
    p.logo("logo-horizontal", 13.4, 8.4, 98)
    p.rule(14, 39, right - 14, 0.32)
    p.logo("mark", 167 if wide else 0, 35 if wide else 102, 125 if wide else 133, "globe")
    end = 150 if wide else 236
    p.rule(14, end, right - 14, 0.32)
    p.qr(right - 36, end + 8, 32)
    title, sub, rows, link = CONTENT[kind]

    def content():
        p.text("text-type", right, 21, kind.upper(), 3.55, "mono", "dim", "end")
        p.text("language", right, 29, LOCALES[p.lang]["name"], 4.1, anchor="end")
        p.text(
            "text-title",
            13,
            69 if wide else 77,
            title.upper(),
            (11 if wide else 15) * (1 if p.lang == "en" else 0.82),
            "canva",
        )
        p.text("text-subtitle", 14, 85 if wide else 96, sub, 7.6, "heading", "dim")
        for i, item in enumerate(rows):
            x, y = (14, 107 + 15 * i) if wide else (125, 139 + 31 * i)
            if kind == "workshop":
                p.text(f"number-{i}", x, y, f"0{i + 1}", 3.55, "mono", "dim")
                x += 11
            p.text(
                "text-details" if i == 0 else f"detail-{i}",
                x,
                y,
                item,
                5.6 if wide else 6.1,
                "mono" if kind == "event" and i < 2 else "heading",
            )
        p.text("text-footer", 14, end + 22, link, 7, "heading")
        p.text("text-links", 14, end + 37, LINK, 3.85, "mono", "dim")
        p.text("qr-label", right - 20, end + 48, "MHHC", 3.35, "brand", anchor="middle")

    p.languages(content)
    p.parts.append("</g>")
    p.save(POSTERS / f"src/mhhc-poster-{size}-{orientation}-{kind}-{theme}.svg")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true")
    if parser.parse_args().build:
        for spec in product(
            SIZES, ("portrait", "landscape"), CONTENT, ("black-on-paper", "white-on-ink")
        ):
            poster(*spec)
    export_print(POSTERS)
    for code in ("ms", "zh", "ta"):
        example = POSTERS / "src/mhhc-poster-a4-portrait-event-white-on-ink.svg"
        (POSTERS / f"previews/{example.stem}-{code}.png").write_bytes(locale_png(example, code, 816))
