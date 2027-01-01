"""Build editable MHHC website and community posts from the checked local stills."""

import argparse
import base64
import json
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZipInfo

import pymupdf
from artwork import ROOT, Page, locale_png
from export_designs import URL, halftone, stable_resources

POSTS = ROOT / "posts"
TOUR = POSTS / "website/carousel"
SINGLES = POSTS / "website/singles"
COMMUNITY = POSTS / "community"
BACKGROUNDS = POSTS / "backgrounds"
SIZES = {"story": (1080, 1920), "post": (1080, 1350), "square": (1080, 1080), "wide": (1200, 627)}
PAPER, INK = "black-on-paper", "white-on-ink"


def canvas(name, theme, kind):
    w, h = SIZES[kind]
    p = Page(w, h, theme, "MHHC / " + name, "px")
    ink_opacity = 0.4 if kind == "story" else 0.38
    p.parts.append(f'<g opacity="{ink_opacity if theme == INK else 0.19}">')
    halftone(p, h)
    p.parts.append("</g>")
    return p


def backgrounds():
    for kind, (w, h) in SIZES.items():
        for color, theme in (("ink", INK), ("paper", PAPER)):
            p = canvas(f"{kind.title()} background / {color}", theme, kind)
            p.save(BACKGROUNDS / f"src/{kind}-{w}x{h}-{color}-neutral.svg")


def masthead(name, label, theme, kind="post", margin=56):
    p = canvas(name, theme, kind)
    p.logo("logo-horizontal", margin - 2, 12, 333)
    p.text("series", p.w - margin, 76, label, 25, "mono", anchor="end")
    p.rule(margin, 121, p.w - 2 * margin, 2)
    return p


def footer(p, tag="", y=None):
    y = p.h - 57 if y is None else y
    p.rule(56, y - 59, p.w - 112, 2)
    p.text("website", 56, y, URL, 29, "mono")
    if tag:
        p.text("topic", p.w - 56, y, tag, 25, "mono", anchor="end")


def still(p, key, x, y, width):
    sources = json.loads((POSTS / "stills/sources.json").read_text())["stills"]
    info = next(s for s in sources if s["file"] == key + ".png")
    height = width * info["height"] / info["width"]
    raw = (POSTS / "stills" / info["file"]).read_bytes()
    png = base64.b64encode(raw).decode("ascii")
    p.parts.append(
        f'<g id="screenshot-{key}" inkscape:groupmode="layer" inkscape:label="Website / {key}">'
        f"<title>{escape(info['label'])}</title>"
        f'<rect x="{x - 2}" y="{y - 2}" width="{width + 4}" height="{height + 4}" fill="{p.colors["rule"]}"/>'
        f'<image data-still="{key}" x="{x}" y="{y}" width="{width}" height="{height}" '
        f'xlink:href="data:image/png;base64,{png}"/></g>'
    )


def lines(p, name, x, y, values, size, leading, role="heading"):
    for i, line in enumerate(values, 1):
        p.text(f"{name}-{i}", x, y + leading * (i - 1), line, size, role)


def save(p, folder, slug):
    theme = INK if p.ink == "white" else PAPER
    p.save(folder / f"src/{slug}-{theme}.svg")


def carousel():
    p = masthead("MHHC online", "01 / 06", PAPER)
    lines(p, "headline", 49, 276, ["MHHC", "ONLINE"], 137, 137, "canva")
    still(p, "home", 56, 475, 968)
    p.text("caption", 56, 1168, "A tour of our hardware community in Malaysia.", 39, "heading")
    footer(p, "SITE TOUR")
    save(p, TOUR, "01-home")

    p = masthead("Find a guide", "02 / 06", INK)
    still(p, "library", 56, 181, 968)
    p.text("headline", 51, 937, "FIND A GUIDE", 87, "canva")
    lines(
        p,
        "caption",
        56,
        1059,
        ["Search the library for a topic, then filter", "the results by level or language."],
        43,
        55,
    )
    footer(p, "LIBRARY")
    save(p, TOUR, "02-library")

    p = masthead("Learning paths", "03 / 06", INK)
    lines(p, "headline", 50, 264, ["LEARNING", "PATHS"], 108, 112, "canva")
    still(p, "roadmaps", 56, 449, 968)
    lines(
        p,
        "caption",
        56,
        1130,
        ["Pick a topic. Each stage pairs a reading", "with a task you can show someone else."],
        41,
        51,
    )
    footer(p, "LEARNING PATHS")
    save(p, TOUR, "03-learning-paths")

    p = masthead("Try the signal demo", "04 / 06", PAPER)
    still(p, "signals-mobile", 578, 207, 446)
    p.text("subject", 56, 299, "PULSE WIDTH", 26, "mono")
    lines(p, "headline", 51, 425, ["TRY THE", "DEMO"], 70, 82, "canva")
    lines(
        p,
        "caption",
        56,
        654,
        ["Move the duty cycle", "slider. Watch the", "average voltage", "change as you go."],
        41,
        53,
    )
    p.parts.append(
        f'<path id="pulse" stroke="{p.colors["ink"]}" fill="none" stroke-width="6" d="M56 1041h58v-105h95v105h95v-105h95v105h71"/>'
    )
    footer(p, "SIGNALS")
    save(p, TOUR, "04-signals")

    p = masthead("Read in four languages", "05 / 06", PAPER)
    lines(p, "headline", 50, 253, ["FOUR", "LANGUAGES"], 92, 102, "canva")
    still(p, "languages", 56, 426, 968)
    lines(
        p,
        "caption",
        56,
        1118,
        ["Open the menu to switch between English,", "Bahasa Melayu, Simplified Chinese and Tamil."],
        40,
        53,
    )
    footer(p, "LANGUAGES")
    save(p, TOUR, "05-languages")

    p = masthead("Join the community", "06 / 06", INK)
    still(p, "home-mobile", 56, 198, 456)
    lines(p, "headline", 575, 421, ["JOIN", "MHHC"], 86, 102, "canva")
    lines(p, "caption", 580, 671, ["Bring a build or", "a question to", "our Discord."], 45, 58)
    lines(p, "action", 580, 998, ["Choose Join Discord", "on our homepage."], 35, 46)
    footer(p, "COMMUNITY")
    save(p, TOUR, "06-community")


def singles():
    p = masthead("Visit the MHHC website", "ON THE WEB", PAPER, "square")
    p.text("headline", 50, 260, "OUR WEBSITE", 83, "canva")
    still(p, "home", 56, 323, 968)
    footer(p)
    save(p, SINGLES, "home-1080x1080")

    p = masthead("Explore MHHC online", "", INK, "wide")
    lines(p, "headline", 51, 236, ["MHHC", "ONLINE"], 69, 80, "canva")
    lines(p, "caption", 56, 396, ["Find a guide, try a demo", "or meet the community."], 30, 41)
    p.text("website", 56, 545, URL, 23, "mono")
    still(p, "library", 504, 160, 640)
    save(p, SINGLES, "library-1200x627")

    p = Page(1080, 1920, INK, "MHHC / Mobile website", "px")
    halftone(p, p.h)
    p.parts.insert(3, '<g opacity="0.42">')
    p.parts.append("</g>")
    p.logo("logo-horizontal", 54, 114, 371)
    p.text("series", 1024, 185, "ON MOBILE", 26, "mono", anchor="end")
    p.rule(56, 241, 968, 2)
    p.text("headline", 50, 385, "MHHC ONLINE", 83, "canva")
    still(p, "home-mobile", 279, 470, 522)
    p.text("website", 540, 1720, URL, 39, "mono", anchor="middle")
    save(p, SINGLES, "mobile-1080x1920")

    p = masthead("A live pulse-width demo", "BENCH NOTES", INK)
    p.text("headline", 50, 299, "PULSE WIDTH", 84, "canva")
    still(p, "signals", 56, 379, 968)
    lines(
        p,
        "caption",
        56,
        1092,
        ["Try the slider in the Signals chapter.", "How does the average voltage change?"],
        43,
        56,
    )
    footer(p, "LIBRARY")
    save(p, SINGLES, "signals-1080x1350")


def community():
    for slug, theme, series, headline, art, angle, copy, tag in [
        (
            "show-your-build",
            INK,
            "COMMUNITY",
            ["SHOW YOUR", "BUILD"],
            "arduino-uno-r3",
            -9,
            ["Share a photo, what you tried and one thing", "you learned along the way."],
            "DISCORD",
        ),
        (
            "bench-notes",
            PAPER,
            "BENCH NOTES",
            ["READ THE", "METER"],
            "digital-multimeter",
            10,
            ["Check the unit beside the number.", "Does the display show volts or millivolts?"],
            "ELECTRONICS",
        ),
        (
            "first-project",
            INK,
            "GET STARTED",
            ["YOUR FIRST", "PROJECT"],
            "breadboard",
            -8,
            ["Start with one LED. Explore a learning path", "and try the first task at your bench."],
            "LEARNING PATHS",
        ),
    ]:
        p = masthead(series.title(), series, theme)
        lines(p, "headline", 50, 258, headline, 89, 102, "canva")
        path = ROOT / f"slides/artwork/{art}.svg"
        if not path.exists():
            path = ROOT / f"templates/social/artwork/{art}.svg"
        svg = path.read_text()
        group = svg[svg.index("fill=") :].replace("</svg>", "</g>")
        if theme == INK:
            group = group.replace("#101010", "#ececec").replace("#ffffff", "#101010")
        p.parts.append(
            f'<g id="{art}" transform="translate(540 701) rotate({angle}) scale(5.6) translate(-80 -56)" {group}'
        )
        lines(p, "caption", 56, 1101, copy, 41, 55)
        footer(p, tag)
        save(p, COMMUNITY, slug)

    p = canvas("Volunteer disclaimer", INK, "post")
    p.text("disclaimer", 540, 189, "DISCLAIMER :", 45, "canva", anchor="middle")
    p.text("intro-1", 540, 335, "WE ARE A VOLUNTEER", 70, "heading", anchor="middle")
    p.text("intro-2", 540, 415, "BASED COMMUNITY!", 70, "heading", anchor="middle")
    p.text("lead-in", 540, 556, "THAT MEANS THERE ARE", 46, "heading", anchor="middle")
    p.text("headline-1", 540, 676, "NO SALARIES", 86, "canva", anchor="middle")
    p.text("conjunction", 540, 759, "AND", 41, "mono", anchor="middle")
    p.text("headline-2", 540, 872, "NO PAYMENTS!", 75, "canva", anchor="middle")
    p.text("caption-1", 540, 1019, "ALL OF US ARE DOING THIS", 59, "heading", anchor="middle")
    p.text("caption-2", 540, 1087, "FOR FREE!", 59, "heading", anchor="middle")
    p.text("thanks", 540, 1190, "Thank you for understanding.", 48, anchor="middle")
    save(p, COMMUNITY, "volunteer-disclaimer")


def export_pngs(folder, bundle=None, lang="en"):
    images = []
    for src in sorted((folder / "src").glob("*.svg")):
        width = 1200 if "1200x627" in src.stem else 1080
        png = folder / (src.stem + ".png")
        png.write_bytes(locale_png(src, lang, width))
        images.append(png)
    if bundle:
        with ZipFile(folder / bundle, "w") as archive:
            for png in images:
                archive.writestr(ZipInfo(png.name), png.read_bytes())


def export():
    for folder in (TOUR, SINGLES, COMMUNITY):
        export_pngs(folder)
    export_pngs(BACKGROUNDS, "mhhc-backgrounds-neutral.zip")
    tour_pdf()


def tour_pdf():
    records = json.loads((POSTS / "stills/sources.json").read_text())["stills"]
    urls = {Path(record["file"]).stem: record["url"] for record in records}
    order = ("home", "library", "roadmaps", "signals-mobile", "languages", "home-mobile")
    linked_pdf(TOUR / "website-tour.pdf", "MHHC online", 1012.5, [urls[key] for key in order])


def linked_pdf(path, title, height, urls):
    with pymupdf.open() as doc:
        for png, url in zip(sorted(path.parent.glob("*.png")), urls, strict=True):
            page = doc.new_page(width=810, height=height)
            page.insert_image(page.rect, stream=png.read_bytes())
            stable_resources(page)
            page.insert_link({"kind": pymupdf.LINK_URI, "from": page.rect, "uri": url})
        doc.set_metadata({"title": title, "author": "Malaysia Hardware Hacking Community"})
        doc.save(path, garbage=4, deflate=True, no_new_id=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Restore original SVGs before export")
    if parser.parse_args().build:
        carousel()
        singles()
        community()
        backgrounds()
    export()
