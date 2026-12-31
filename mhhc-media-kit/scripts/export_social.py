"""Export LinkedIn and Discord. Pass --build to restore standard editable sources."""

import argparse
from itertools import product

from artwork import LOCALES, ROOT, Page, locale_png

SOCIAL = ROOT / "templates/social"
CONTENT = {
    "announcement": ("[Headline]", "[Message]", "[Read more]"),
    "event": ("[Event]", "[Date / Time]", "[Venue]"),
    "recruitment": ("[Join us]", "[Short pitch]", "[How to join]"),
    "workshop": ("[Workshop]", "[Topic]", "[Date / Time]"),
}


def post(service, w, h, kind, theme):
    wide = w > h
    p = Page(w, h, theme, f"MHHC / {kind}", "px")
    p.logo("logo-horizontal", 49, -3, 575)
    p.rule(56, 171, w - 112, 2)
    size = 382 if wide else h * 0.47
    p.logo("mark", w - size - 8, h - size - 66 if not wide else 156, size, "globe")
    p.rule(56, h - 98, w - 112, 2)
    title, detail, second = CONTENT[kind]

    def content():
        p.text("text-type", w - 56, 74, kind.upper(), 24, "mono", anchor="end")
        p.text("language", w - 56, 124, LOCALES[p.lang]["name"], 25, color="dim", anchor="end")
        headline = 66 if wide else 93
        p.text(
            "text-title",
            49,
            310 if wide else 381,
            title.upper(),
            headline * (1 if p.lang == "en" else 0.77),
            "canva",
        )
        y = 404 if wide else 0.60 * h
        p.text("text-details", 56, y, detail, 33 if wide else 36, "heading")
        p.text("text-subtitle", 56, y + 68, second, 29, "body", "dim")
        p.text("text-footer", 56, h - 40, "myhardwarehacking.org", 24, "mono")
        p.text("text-link", w - 56, h - 40, "[Link]", 24, "mono", anchor="end")

    p.languages(content)
    p.save(SOCIAL / f"src/mhhc-{service}-{w}x{h}-{kind}-{theme}.svg")


def identity():
    for w, h, kind, logo, x, y, width in (
        (1512, 256, "cover", "logo-horizontal", 486, 11, 780),
        (2000, 600, "legacy-ratio", "logo-horizontal", 0, 0, 2000),
        (400, 400, "page-logo", "logo-full", 19, 27, 350),
    ):
        p = Page(w, h, "black-on-white", f"MHHC / LinkedIn / {kind}", "px")
        p.logo(logo, x, y, width)
        p.save(SOCIAL / f"src/mhhc-linkedin-{w}x{h}-{kind}-black-on-white.svg")


def discord():
    for kind, parts in {
        "server": [("arduino-uno-r3", 1070, 753, 12, -13), ("arduino-nano", 65, 810, 8, 19)],
        "invite": [("esp32-devkit", -180, 233, 10, -22), ("usb-uart-adapter", 2040, 810, 10, 29)],
    }.items():
        p = Page(1920, 1080, "white-on-ink", "MHHC / Discord / " + kind, "px")
        for name, x, y, scale, angle in parts:
            svg = (SOCIAL / f"artwork/{name}.svg").read_text()
            group = svg[svg.index("fill=") :] if svg.index("fill=") < svg.index(">") else None
            if not group:
                raise ValueError(name)
            group = (
                group.replace("</svg>", "</g>")
                .replace("#101010", "#444444")
                .replace("#ffffff", "#202020")
            )
            p.parts.append(
                f'<g id="{name}" transform="translate({x} {y}) rotate({angle}) '
                f'scale({scale}) translate(-80 -56)" {group}'
            )
        p.save(SOCIAL / f"src/mhhc-discord-1920x1080-{kind}-neutral.svg")


def export():
    out = SOCIAL / "png"
    out.mkdir(exist_ok=True)
    rows = ["file,width,height,bytes"]
    for svg in sorted((SOCIAL / "src").glob("*.svg")):
        w, h = map(int, svg.stem.split("-")[2].split("x"))
        for code in LOCALES if "locale-en" in svg.read_text() else ("",):
            path = out / (svg.stem + ("-" + code if code else "") + ".png")
            png = locale_png(svg, code, w)
            if svg.name.startswith("mhhc-linkedin") and len(png) > (3000000 if not code else 5000000):
                raise ValueError(f"{path} exceeds LinkedIn upload size")
            path.write_bytes(png)
            rows.append(f"{path.name},{w},{h},{len(png)}")
    (SOCIAL / "sizes.csv").write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true")
    if parser.parse_args().build:
        identity()
        discord()
        for theme in ("black-on-paper", "white-on-ink"):
            for (w, h), kind in product(((1080, 1080), (1080, 1350), (1200, 627)), CONTENT):
                post("linkedin", w, h, kind, theme)
            post("discord", 1080, 1080, "announcement", theme)
    export()
