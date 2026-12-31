"""Check the upload order and linked PDF against the Story PNGs."""

from io import BytesIO
from zipfile import ZipFile

import pymupdf
from artwork import ROOT
from lxml import etree as ET
from lxml import html
from PIL import Image
from resvg_py import svg_to_bytes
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
    "06-community-black-on-paper": ("MEET MHHC", "worktable", "/"),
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


def distribution(folder):
    names = [slug + ".png" for slug in STORIES]
    links = ["https://myhardwarehacking.org" + path for _, _, path in STORIES.values()]
    check(
        sorted(p.name for p in folder.glob("*.png", case_sensitive=False)) == names
        and all(name.startswith(f"{i:02}-") for i, name in enumerate(names, 1)),
        folder,
        "incorrect Story PNG set or order",
    )
    with (
        ZipFile(folder / "up-or-down-mhhc-stories.zip") as archive,
        pymupdf.open(folder / "up-or-down-mhhc-stories.pdf") as pdf,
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


def validate(root):
    folder = root / "posts/website/stories"
    distribution(folder)
    check(
        {p.stem for p in (folder / "src").glob("*.svg")} == set(STORIES),
        folder,
        "incorrect Story sources",
    )
    gallery = html.fromstring((folder / "README.md").read_text())
    check(
        gallery.xpath("//img[normalize-space(@alt)]/@src") == [slug + ".png" for slug in STORIES],
        folder,
        "Story gallery order or alt text",
    )
    artwork = {drawing.stem for drawing in (folder / "artwork").glob("*.svg")}
    check(artwork == {"mouse", "wheel", "dial"}, folder, "incorrect Story artwork")
    for name in sorted(artwork):
        read_svg(folder / f"artwork/{name}.svg")
    for i, (slug, (headline, still, _)) in enumerate(STORIES.items(), 1):
        svg = post(folder, slug, still, (1080, 1920))
        check(
            svg.xpath('//*[@id="series"]/text()') == [f"{i:02} / {len(STORIES):02}"],
            slug,
            "wrong sequence number",
        )
        if i == len(STORIES):
            check(
                svg.xpath('//*[@id="topic"]/text()') == ["JOIN DISCORD"],
                slug,
                "wrong Story closing invitation",
            )
        title = " ".join(svg.xpath('//*[starts-with(@id,"headline") and @stroke]/text()'))
        check(title == headline, slug, "wrong Story headline")
        clearance(svg, slug)
    return "six ordered Stories, mobile margins, linked PDF pages and matching upload ZIP"


if __name__ == "__main__":
    print("PASS", validate(ROOT))
