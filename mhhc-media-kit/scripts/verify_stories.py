"""Check the upload order and linked PDF against the Story PNGs."""

from functools import cache
from io import BytesIO
from zipfile import ZipFile

import pymupdf
from artwork import FONT, LOCALES, ROOT
from fontTools.ttLib import TTFont
from lxml import etree as ET
from lxml import html
from PIL import Image
from resvg_py import svg_to_bytes
from story_copy import COPY
from verify_artwork import FACES, check, read_svg
from verify_posts import post

MOUSE = "/resources/repair/salvage/mice-keyboards/"
ENCODER = "/resources/builds/#rotary-encoder-input"
STORIES = {
    "01-up-or-down-white-on-ink": ("UP OR DOWN?", None, MOUSE),
    "02-encoder-black-on-paper": ("MEET THE ENCODER", None, MOUSE),
    "03-signals-white-on-ink": ("A OR B?", None, ENCODER),
    "04-volume-black-on-paper": ("TURN IT UP", None, ENCODER),
    "05-sandbox-white-on-ink": ("TRY IT OUT", "workbench", "/sandbox/#build-rotary-encoder-input"),
    "06-community-black-on-paper": ("MEET MHHC", "booth", "/"),
}


def clearance(svg, file):
    # Measure the actual foreground, including the logo and artwork, without the full-bleed texture.
    for node in svg.xpath('//*[@id="background" or @id="halftone"]'):
        node.getparent().remove(node)
    raw = svg_to_bytes(
        svg_string=ET.tostring(svg, encoding="unicode"), font_files=FACES, skip_system_fonts=True
    )
    bounds = Image.open(BytesIO(raw)).getbbox()
    check(bounds and bounds in pymupdf.Rect(48, 250, 1032, 1640), file, "content under Story controls")


def distribution(folder, lang="en"):
    suffix = "" if lang == "en" else "-" + lang
    home = "https://myhardwarehacking.org" + ("" if lang == "en" else "/" + lang)
    names = [slug + suffix + ".png" for slug in STORIES]
    links = [home + path for _, _, path in STORIES.values()]
    check(
        sorted(p.name for p in folder.glob("*.png", case_sensitive=False)) == names
        and all(name.startswith(f"{i:02}-") for i, name in enumerate(names, 1)),
        folder,
        "incorrect Story PNG set or order",
    )
    with (
        ZipFile(folder / f"up-or-down-mhhc-stories{suffix}.zip") as archive,
        pymupdf.open(folder / f"up-or-down-mhhc-stories{suffix}.pdf") as pdf,
    ):
        check(archive.namelist() == names, archive.filename, "incorrect ZIP contents or order")
        check(len(pdf) == len(names), pdf.name, "incorrect Story page count")
        for page, name, url in zip(pdf, names, links, strict=True):
            png = folder / name
            check(archive.read(name) == png.read_bytes(), archive.filename, "ZIP mismatch " + name)
            check(page.rect == pymupdf.Rect(0, 0, 810, 1440), pdf.name, "wrong page size " + name)
            targets = page.get_links()
            check(
                url.startswith("https://")
                and len(targets) == 1
                and targets[0].get("uri") == url
                and targets[0]["from"] == page.rect,
                pdf.name,
                "wrong full-page link " + name,
            )
            with Image.open(png) as image:
                check(image.format == "PNG" and image.size == (1080, 1920), png, "wrong Story dimensions")
                rendered = page.get_pixmap(matrix=pymupdf.Matrix(4 / 3, 4 / 3))
                check(
                    rendered.samples == image.convert("RGB").tobytes(), pdf.name, "page mismatch " + name
                )


@cache
def glyphs(family, weight):
    key = family.replace(" ", "")
    path = next((FONT / "static").glob(f"*/{key}-{weight}.ttf"))
    with TTFont(path) as font:
        return set(font.getBestCmap())


def native_text(svg, slug, lang):
    family = LOCALES[lang]["family"]
    for node in svg.findall(".//{*}text"):
        if node.get("font-family") == "Martian Mono, monospace" and node.text.isascii():
            continue
        check(
            node.get("font-family") == family
            and node.get("font-weight") in ("400", str(LOCALES[lang]["displayWeight"]))
            and set(map(ord, node.text)) <= glyphs(family, node.get("font-weight")),
            slug,
            "wrong font or missing glyph in " + node.get("id"),
        )


def sequence(folder, lang):
    distribution(folder, lang)
    suffix = "" if lang == "en" else "-" + lang
    stems = [slug + suffix for slug in STORIES]
    check(
        {p.stem for p in (folder / "src").glob("*.svg")} == set(stems),
        folder,
        "incorrect Story sources",
    )
    gallery = html.fromstring((folder / "README.md").read_text())
    check(
        gallery.xpath("//img[normalize-space(@alt)]/@src") == [slug + ".png" for slug in stems],
        folder,
        "Story gallery order or alt text",
    )
    for i, (slug, (headline, still, _), copy) in enumerate(
        zip(stems, STORIES.values(), COPY[lang], strict=True), 1
    ):
        svg = post(folder, slug, still + suffix if still else None, (1080, 1920), lang)
        check(
            svg.xpath('//*[@id="series"]/text()') == [f"{i:02} / {len(STORIES):02}"],
            slug,
            "wrong sequence number",
        )
        if lang != "en":
            check(
                svg.xpath('//*[starts-with(@id, "locale-")]/@xml:lang') == [lang],
                slug,
                "wrong Story language",
            )
        if lang in ("zh", "ta"):
            native_text(svg, slug, lang)
        title = svg.xpath('//*[starts-with(@id,"headline")]/text()')
        check(
            title == copy.headline.splitlines() and (lang != "en" or " ".join(title) == headline),
            slug,
            "wrong Story headline",
        )
        check(
            svg.xpath('//*[starts-with(@id,"caption")]/text()') == copy.caption.splitlines(),
            slug,
            "wrong Story caption",
        )
        check(svg.xpath(f'//*[@id="topic{suffix}"]/text()') == [copy.cue], slug, "wrong Story cue")
        if i == len(STORIES):
            check("discord" in copy.cue.lower(), slug, "wrong Story closing invitation")
        clearance(svg, slug)


def validate(root):
    folder = root / "posts/website/stories"
    artwork = {drawing.stem for drawing in (folder / "artwork").glob("*.svg")}
    check(artwork == {"mouse", "wheel", "dial"}, folder, "incorrect Story artwork")
    for name in sorted(artwork):
        read_svg(folder / f"artwork/{name}.svg")
    check(COPY.keys() == LOCALES.keys(), folder, "missing Story language")
    for lang in LOCALES:
        sequence(folder if lang == "en" else folder / lang, lang)
    return "six ordered Stories in four languages, glyphs, mobile margins, linked PDFs and matching upload ZIPs"


if __name__ == "__main__":
    print("PASS", validate(ROOT))
