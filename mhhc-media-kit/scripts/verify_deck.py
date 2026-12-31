"""Check the actual PowerPoint package, layouts, deck PDF and all previews."""

from xml.etree import ElementTree as ET
from zipfile import ZipFile

import pymupdf
from PIL import Image
from pptx import Presentation
from verify_artwork import check

DECK, GOOGLE = "mhhc-slides-16x9.pptx", "mhhc-slides-16x9-google-slides.pptx"
TOKENS = {
    "101010",
    "f4f4f4",
    "e6e6e6",
    "444444",
    "aaaaaa",
    "ececec",
    "bcbcbc",
    "787878",
    "202020",
    "000000",
    "ffffff",
    "686868",
    "3b3b3b",
    "222222",
}
URLS = (
    "https://linktr.ee/myhardwarehacking",
    "https://discord.gg/MngQ7NM4b2",
    "https://www.linkedin.com/company/myhardwarehacking/",
    "https://github.com/Malaysia-Hardware-Hacking-Community",
    "https://www.youtube.com/@mhhc-org",
)
FONTS = ("Michroma", "Archivo", "Noto Sans SC", "Noto Sans Tamil", "Martian Mono")
IDEAS = (
    "title slide",
    "section divider",
    "title and content",
    "two columns",
    "image with caption",
    "agenda",
    "quote",
    "code or terminal",
    "closing",
)
LOCALES = ("English", "Bahasa Melayu", "简体中文", "தமிழ்")


def validate(root):
    folder = root / "templates/slides"
    main = folder / DECK
    check(main.read_bytes() == (folder / GOOGLE).read_bytes(), main, "different import copy")
    prs = Presentation(main)
    check((prs.slide_width, prs.slide_height) == (12192000, 6858000), main, "16:9 size")
    check(
        len(prs.slide_masters) == 1 and len(prs.slide_layouts) == 18 and len(prs.slides) == 22,
        main,
        "master, layout or slide count",
    )
    for i, slide in enumerate(prs.slides):
        layout = slide.slide_layout
        if i < 18:
            name = layout.name.lower()
            check(
                IDEAS[i % 9] in name
                and ("light" if i < 9 else "dark") in name
                and layout == prs.slide_layouts[i]
                and len(layout.placeholders) >= 2,
                main,
                f"layout {i + 1}",
            )
        else:
            check(LOCALES[i - 18] in slide.shapes.title.text, main, f"locale {i + 1}")
        preview = folder / f"previews/slide-{i + 1:02d}.png"
        with Image.open(preview) as img:
            check(img.size == (1280, 720) and img.format == "PNG", preview, "dimensions")
    with ZipFile(main) as archive:
        check(archive.testzip() is None, main, "PPTX integrity")
        media = {archive.read(n) for n in archive.namelist() if n.startswith("ppt/media/")}
        correct = {
            (root / f"brand/logo/png/mhhc-logo-horizontal-{ink}-on-transparent-2048w.png").read_bytes()
            for ink in ("black", "white")
        }
        check(media == correct, main, "wrong logo assets")
        fonts = set()
        for name in archive.namelist():
            if not name.endswith(".xml"):
                continue
            xml = ET.fromstring(archive.read(name))
            for c in xml.iter():
                if c.tag.endswith("}srgbClr"):
                    check(c.get("val").lower() in TOKENS, main, "unexpected theme colour")
                if "typeface" in c.attrib:
                    fonts.add(c.get("typeface"))
        check(set(FONTS) <= fonts, main, "missing family")
    with pymupdf.open(folder / "mhhc-slides-16x9.pdf") as doc:
        check(len(doc) == 22, doc.name, "page count")
        for index in (8, 17):
            check(
                {link.get("uri") for link in doc[index].get_links()} == set(URLS),
                doc.name,
                "contact links",
            )
        for i, label in enumerate(LOCALES):
            check(label in doc[i + 18].get_text(), doc.name, label)
    return "18 native layouts, 22 slides, 22 previews, both deck copies and ten PDF links"
