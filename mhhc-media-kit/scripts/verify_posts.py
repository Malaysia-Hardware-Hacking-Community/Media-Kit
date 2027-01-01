"""Validate the offline website capture set, editable posts and carousel PDF."""

import json
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile

import pymupdf
from artwork import LOCALES, ROOT, locale_png
from build_posts import SIZES
from lxml import etree as ET
from PIL import Image
from resvg_py import svg_to_bytes
from verify_artwork import FACES, check, read_svg, template

TOUR = {
    "01-home-black-on-paper": "home",
    "02-library-white-on-ink": "library",
    "03-learning-paths-white-on-ink": "roadmaps",
    "04-signals-black-on-paper": "signals-mobile",
    "05-languages-black-on-paper": "languages",
    "06-community-white-on-ink": "home-mobile",
}
SINGLES = {
    "home-1080x1080-black-on-paper": "home",
    "library-1200x627-white-on-ink": "library",
    "mobile-1080x1920-white-on-ink": "home-mobile",
    "signals-1080x1350-white-on-ink": "signals",
}
VOLUNTEER = "volunteer-disclaimer-white-on-ink"
COMMUNITY = {
    VOLUNTEER: None,
    "bench-notes-black-on-paper": None,
    "show-your-build-white-on-ink": None,
    "first-project-white-on-ink": None,
}


def captures(folder):
    source = folder / "sources.json"
    check(
        sha256(source.read_bytes()).hexdigest()
        == "9116748bfcda51537394f435366a3ad51a1ff8cea9d272c4c94967fb8329913d",
        source,
        "unreviewed website capture manifest",
    )
    records = json.loads(source.read_text())["stills"]
    check(
        len(records) == 16 and {p.name for p in folder.glob("*.png")} == {r["file"] for r in records},
        folder,
        "capture set",
    )
    for r in records:
        file = folder / r["file"]
        check(sha256(file.read_bytes()).hexdigest() == r["sha256"], file, "capture changed")
        with Image.open(file) as im:
            check(
                im.format == "PNG" and im.size == (r["width"], r["height"]),
                file,
                "wrong capture dimensions",
            )
            im.verify()


def backgrounds(folder):
    expected = {
        f"{kind}-{w}x{h}-{tone}-neutral": (w, h, tone)
        for kind, (w, h) in SIZES.items()
        for tone in ("ink", "paper")
    }
    check(
        {p.stem for p in folder.glob("*.png")}
        == {p.stem for p in (folder / "src").glob("*.svg")}
        == set(expected),
        folder,
        "incorrect blank background set",
    )
    with ZipFile(folder / "mhhc-backgrounds-neutral.zip") as archive:
        check(
            archive.namelist() == sorted(s + ".png" for s in expected), folder, "background ZIP contents"
        )
        for slug, (w, h, tone) in expected.items():
            source = folder / f"src/{slug}.svg"
            svg = read_svg(source)
            check(
                svg.get("viewBox") == f"0 0 {w} {h}"
                and [ET.QName(el).localname for el in svg] == ["title", "rect", "g"]
                and svg[1].get("id") == "background"
                and svg[1].get("fill") == ("#101010" if tone == "ink" else "#f4f4f4")
                and svg[2].get("opacity")
                == ("0.19" if tone == "paper" else "0.4" if h == 1920 else "0.38")
                and len(svg[2]) == 1
                and svg[2][0].get("id") == "halftone"
                and len(svg[2][0]) > 0
                and all(ET.QName(el).localname == "path" for el in svg[2][0].iterdescendants()),
                source,
                "expected only a blank canvas and halftone",
            )
            png = folder / (slug + ".png")
            with Image.open(png) as image:
                check(
                    image.size == (w, h) and image.convert("RGBA").getextrema()[3] == (255, 255),
                    png,
                    "background size or transparency",
                )
            check(
                archive.read(png.name) == png.read_bytes() == locale_png(source, "en", w),
                png,
                "background mismatch",
            )


def text_bounds(svg, file, w, h):
    # Render the glyphs separately so the bounds include tracking and the Michroma outline.
    boxes = {}
    for node in svg.xpath('.//*[local-name()="text" and text() or local-name()="svg"]'):
        body = ET.tostring(node, encoding="unicode")
        raw = svg_to_bytes(
            svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>',
            font_files=FACES,
            skip_system_fonts=True,
            width=w // 2,
        )
        box = Image.open(BytesIO(raw)).getbbox()
        check(
            box and min(box[0], box[1], w // 2 - box[2], h // 2 - box[3]) >= 16,
            file,
            "cropped text " + node.get("id"),
        )
        # At half size a six-pixel margin reserves 12 px around the illustrations.
        pad = 6 if ET.QName(node).localname == "svg" else 0
        boxes[node.get("id")] = pymupdf.Rect(box) + (-pad, -pad, pad, pad)
    for img in svg.findall(".//{*}image"):
        x, y, width, height = (float(img.get(k)) / 2 for k in ("x", "y", "width", "height"))
        boxes["still"] = pymupdf.Rect(x, y, x + width, y + height)
        check(boxes["still"] in pymupdf.Rect(0, 0, w / 2, h / 2), file, "clipped screenshot")
    for (a, one), (b, two) in combinations(boxes.items(), 2):
        check(not one.intersects(two), file, f"{a} overlaps {b}")


def post(folder, slug, still, size=(1080, 1350), lang="en"):
    file = folder / "src" / (slug + ".svg")
    svg = read_svg(file)
    text_only = slug == VOLUNTEER
    template(file, svg, text_only=text_only)
    w, h = map(int, slug.split("-")[1].split("x")) if slug in SINGLES else size
    check(svg.get("viewBox") == f"0 0 {w} {h}", file, "post dimensions")
    headlines = svg.xpath('//*[local-name()="text" and starts-with(@id, "headline")]')
    if text_only:
        blank = read_svg(folder.parent / "backgrounds/src/post-1080x1350-ink-neutral.svg")
        check(
            len(svg) > 3
            and svg[0].tag == blank[0].tag
            and len(svg[0]) == 0
            and all(ET.tostring(svg[i]) == ET.tostring(blank[i]) for i in (1, 2))
            and all(ET.QName(n).localname == "text" and len(n) == 0 and n.text for n in svg[3:]),
            file,
            "expected only text on the ink post background",
        )
        check(
            len(headlines) >= 2
            and " ".join(n.text for n in svg[3:])
            == "DISCLAIMER : WE ARE A VOLUNTEER BASED COMMUNITY! THAT MEANS THERE ARE NO SALARIES "
            "AND NO PAYMENTS! ALL OF US ARE DOING THIS FOR FREE! Thank you for understanding.",
            file,
            "volunteer disclaimer copy or headlines",
        )
    else:
        check(
            svg.xpath('//*[@id="website"]/text()') == ["myhardwarehacking.org"], file, "website missing"
        )
    check(
        svg.xpath('//*[@id="halftone"]/*')
        and headlines
        and all(
            n.get("font-family") == LOCALES[lang]["family"]
            and n.get("font-weight") == str(LOCALES[lang]["displayWeight"])
            and not n.get("stroke")
            if lang in ("zh", "ta")
            else n.get("stroke")
            for n in headlines
        ),
        file,
        "texture or display type missing",
    )
    check(svg.xpath("//@data-still") == ([still] if still else []), file, "unexpected screenshot")
    if slug in TOUR:
        check(svg.xpath('//*[@id="series"]/text()') == [slug[:2] + " / 06"], file, "tour order")
    text_bounds(svg, file, w, h)
    png = folder / (slug + ".png")
    check(png.stat().st_size < 5_000_000, png, "post exceeds 5 MB")
    with Image.open(png) as image:
        check(image.format == "PNG" and image.size == (w, h), png, "post export dimensions")
    check(png.read_bytes() == locale_png(file, lang, w), png, "PNG does not match source")
    return svg


def validate(root):
    posts = root / "posts"
    captures(posts / "stills")
    backgrounds(posts / "backgrounds")
    for path, items in [
        ("website/carousel", TOUR),
        ("website/singles", SINGLES),
        ("community", COMMUNITY),
    ]:
        folder = posts / path
        check(
            {p.stem for p in folder.glob("*.png")}
            == {p.stem for p in (folder / "src").glob("*.svg")}
            == set(items),
            folder,
            "missing or extra post",
        )
        for slug, still in items.items():
            post(folder, slug, still)
    base = posts / "website/carousel"
    records = json.loads((posts / "stills/sources.json").read_text())["stills"]
    links = {Path(item["file"]).stem: item["url"] for item in records}
    with pymupdf.open(base / "website-tour.pdf") as pdf:
        check(len(pdf) == len(TOUR), pdf.name, "carousel length")
        for page, slug in zip(pdf, TOUR, strict=True):
            check(page.rect == pymupdf.Rect(0, 0, 810, 1012.5), pdf.name, "carousel aspect ratio")
            check(
                [a.get("uri") for a in page.get_links()] == [links[TOUR[slug]]],
                pdf.name,
                "wrong tour link " + slug,
            )
            with Image.open(base / (slug + ".png")) as image:
                rendered = page.get_pixmap(matrix=pymupdf.Matrix(4 / 3, 4 / 3))
                check(
                    rendered.samples == image.convert("RGB").tobytes(), pdf.name, "page mismatch " + slug
                )
    return "16 website captures, eight blank backgrounds, 14 editable posts, 14 PNGs and six carousel PDF pages"


if __name__ == "__main__":
    print("PASS", validate(ROOT))
