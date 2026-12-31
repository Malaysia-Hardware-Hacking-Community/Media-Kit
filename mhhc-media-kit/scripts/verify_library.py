"""Check the widescreen slide library and optionally render every individual download."""

import argparse
import posixpath
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import pymupdf
from artwork import ROOT
from build_slides import impress_pdfs
from PIL import Image
from pptx import Presentation
from pptx.enum.action import PP_ACTION
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from verify_artwork import check
from verify_deck import FONTS, TOKENS, URLS

ROLES = [
    "main-slide",
    "table-of-contents",
    "agenda",
    "speaker-introduction",
    "team",
    "learning-objectives",
    "section-divider",
    "title-and-content",
    "two-columns",
    "three-columns",
    "problem-and-solution",
    "key-message",
    "quotation",
    "image-with-caption",
    "image-and-text",
    "gallery",
    "before-and-after",
    "website-showcase",
    "full-image",
    "annotated-hardware",
    "executive-summary",
    "project-overview",
    "case-study",
    "process-diagram",
    "timeline",
    "roadmap",
    "decision-matrix",
    "status-report",
    "decision-request",
    "big-number",
    "metrics-dashboard",
    "data-table",
    "comparison-table",
    "bill-of-materials",
    "budget",
    "risk-register",
    "column-chart",
    "bar-chart",
    "line-chart",
    "doughnut-chart",
    "scatter-plot",
    "gantt-chart",
    "system-architecture",
    "equipment-checklist",
    "demonstration",
    "code-sample",
    "terminal-output",
    "lab-instructions",
    "troubleshooting",
    "experiment-results",
    "break",
    "quiz",
    "answer-reveal",
    "group-discussion",
    "questions-and-answers",
    "key-takeaways",
    "next-steps",
    "call-to-action",
    "partners-and-credits",
    "resources",
    "references",
    "community-contact",
    "thank-you",
    "appendix",
    "blank",
]
STEMS = [f"{i:02}-{role}" for i, role in enumerate(ROLES, 1)]
CONTENTS = [1, 7, 14, 21, 30, 43, 52, 58]
CHARTS = range(37, 42)
TABLES = {32, 33, 34, 35, 36, 42}
WEB = "https://myhardwarehacking.org"


def workbook(shape, path):
    chart = shape.chart
    with ZipFile(BytesIO(chart.part.chart_workbook.xlsx_part.blob)) as xlsx:
        check(xlsx.testzip() is None, path, "damaged workbook")
        sheet = ET.fromstring(xlsx.read("xl/worksheets/sheet1.xml"))
        cells = sheet.findall(".//{*}row")[1:]
        values = tuple(float(row[1].findtext("{*}v")) for row in cells)
    check(
        values == tuple(chart.series[0].values) and len(values) >= 4, path, "chart and worksheet disagree"
    )
    if shape.name == "Doughnut chart":
        check(sum(values) == 600, path, "budget total")
    if shape.name == "Bar chart":
        check(sum(values) == 70, path, "vote total")


def deck(path, count):
    with ZipFile(path) as archive:
        check(archive.testzip() is None, path, "damaged Office package")
        names = set(archive.namelist())
        faces = set()
        for entry in sorted(names):
            if not entry.endswith(".xml"):
                continue
            xml = ET.fromstring(archive.read(entry))
            for color in xml.findall(".//{*}srgbClr"):
                check(color.get("val").lower() in TOKENS, path, "off-palette colour")
            faces.update(e.get("typeface") for e in xml.iter() if e.get("typeface"))
            folder, filename = posixpath.split(entry)
            rels = posixpath.join(folder, "_rels", filename + ".rels")
            ids = set()
            if rels in names:
                for rel in ET.fromstring(archive.read(rels)):
                    check(rel.get("Id") not in ids, path, "duplicate relationship")
                    ids.add(rel.get("Id"))
                    if rel.get("TargetMode") != "External":
                        target = posixpath.normpath(posixpath.join(folder, rel.get("Target"))).lstrip("/")
                        check(target in names, path, "missing Office part " + target)
            references = {
                v
                for node in xml.iter()
                for k, v in node.items()
                if v
                and k.startswith("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}")
            }
            check(references <= ids, path, "dangling Office relationship in " + entry)
        if count > 1:
            check(set(FONTS) <= faces, path, "missing theme font")
    result = Presentation(path)
    check((result.slide_width, result.slide_height) == (12192000, 6858000), path, "wrong slide size")
    check(
        len(result.slide_masters) == 1 and len(result.slides) == len(result.slide_layouts) == count,
        path,
        "slide or master count",
    )
    return result


def single(path, slide):
    p = deck(path, 1)
    item = p.slides[0]
    check(
        item.name == slide.name and item.slide_layout.name == slide.slide_layout.name,
        path,
        "wrong individual layout",
    )
    check(len(item.placeholders) == len(slide.placeholders), path, "missing editable fields")
    check(
        not any(r.reltype == RT.SLIDE for r in item.part.rels.values()),
        path,
        "jump to another slide in a single file",
    )
    check(
        {r.target_ref for r in slide.part.rels.values() if r.is_external}
        == {r.target_ref for r in item.part.rels.values() if r.is_external},
        path,
        "external links changed",
    )
    for a, b in zip(slide.shapes, item.shapes, strict=True):
        check(a.name == b.name and a.shape_type == b.shape_type, path, "changed individual shape")
        if a.has_text_frame:
            check(a.text == b.text, path, "changed text")
        if a.has_chart:
            check(b.has_chart, path, "flattened chart")
            workbook(b, path)
        if a.has_table:
            check(
                b.has_table
                and [x.text for x in a.table.iter_cells()] == [x.text for x in b.table.iter_cells()],
                path,
                "changed table",
            )


def editable_content(slide, page, path):
    def compact(text):
        return "".join(text.split())

    check(abs(page.rect.width - 960) < 0.1 and abs(page.rect.height - 540) < 0.1, path, "wrong PDF size")
    check(
        len(slide.shapes) == len(slide.placeholders) == len(slide.slide_layout.placeholders),
        path,
        "expected native placeholders",
    )
    text = page.get_textpage()
    for shape in slide.shapes:
        x, y = shape.left.pt, shape.top.pt
        box = pymupdf.Rect(x, y, x + shape.width.pt, y + shape.height.pt)
        check(
            not box.is_empty and box in pymupdf.Rect(-0.1, -0.1, 960.1, 540.1),
            path,
            "invalid dimensions on " + shape.name,
        )
        if shape.has_text_frame and shape.text.strip():
            actual = page.get_textbox(box + (-4, -4, 4, 5), textpage=text)
            check(
                compact(shape.text) in compact(actual), path, "missing or clipped text in " + shape.name
            )
        if shape.has_table:
            drawing = compact(page.get_text())
            check(
                all(compact(cell.text) in drawing for cell in shape.table.iter_cells()),
                path,
                "table cells missing",
            )
        if shape.has_chart:
            workbook(shape, path)


def page_content(slide, page, path, i):
    editable_content(slide, page, path)
    check(bool(page.get_text().strip()) == (i not in (19, 65)), path, "unexpected empty or nonempty page")
    if i not in (19, 65):
        check(slide.shapes.title is not None, path, "missing title")
    if i in (21, 28, 50) or 30 <= i <= 42:
        check("SAMPLE DATA" in page.get_text(), path, "missing example data label")
    if i in (18, 19):
        still = "library" if i == 18 else "home"
        images = [
            s.image.blob
            for s in slide.shapes
            if s.shape_type == MSO_SHAPE_TYPE.PLACEHOLDER and s.element.tag.endswith("}pic")
        ]
        check(
            images == [(ROOT / f"posts/stills/{still}.png").read_bytes()] and page.get_images(),
            path,
            "incorrect website picture",
        )
    check(sum(s.has_chart for s in slide.shapes) == int(i in CHARTS), path, "expected native chart")
    check(sum(s.has_table for s in slide.shapes) == int(i in TABLES), path, "expected native table")
    links = page.get_links()
    if i == 2:
        jumps = [
            s.click_action.target_slide.name.lower().replace(" ", "-")
            for s in slide.shapes
            if s.click_action.action == PP_ACTION.NAMED_SLIDE
        ]
        check(jumps == [ROLES[n - 1] for n in CONTENTS], path, "incorrect PowerPoint contents links")
        check(
            [a["page"] + 1 for a in links if "page" in a] == CONTENTS,
            path,
            "incorrect PDF contents links",
        )
    if i == 62:
        urls = {WEB + "/", *URLS}
        check(
            {r.target_ref for r in slide.part.rels.values() if r.is_external} == {WEB, *URLS},
            path,
            "contact links",
        )
        check({a.get("uri") for a in links} == urls, path, "PDF contact links")


def validate(root):
    folder = root / "slides"
    gallery = (folder / "README.md").read_text()
    for mode in ("dark", "light"):
        main = folder / f"mhhc-slides-16x9-{mode}.pptx"
        deck_file = deck(main, len(STEMS))
        local = folder / mode
        check(
            sorted(p.stem for p in local.glob("*.pptx"))
            == sorted(p.stem for p in (local / "previews").glob("*.png"))
            == STEMS,
            local,
            "incomplete layout set",
        )
        with pymupdf.open(main.with_suffix(".pdf")) as doc:
            check(len(doc) == len(STEMS), main, "wrong PDF length")
            for i, (slide, page, stem) in enumerate(zip(deck_file.slides, doc, STEMS, strict=True), 1):
                path = local / (stem + ".pptx")
                preview = local / "previews" / (stem + ".png")
                check(
                    slide.slide_layout == deck_file.slide_layouts[i - 1]
                    and slide.slide_layout.name == mode.title() + " / " + slide.name
                    and slide.name.lower().replace(" ", "-") == ROLES[i - 1],
                    path,
                    "wrong master layout or order",
                )
                for file in (path, preview):
                    check(f"({file.relative_to(folder)})" in gallery, file, "missing from gallery")
                page_content(slide, page, path, i)
                single(path, slide)
                with Image.open(preview) as image:
                    check(
                        image.size == (1280, 720) and image.format == "PNG", preview, "wrong dimensions"
                    )
                    extremes = image.convert("L").getextrema()
                    check(
                        (extremes[1] - extremes[0] > 75) == (i != 65), preview, "incorrect blank preview"
                    )
    return "65 layouts per theme, 130 standalone PPTX files and previews, editable tables, chart workbooks and PDF links"


def rendered(folder):
    count = 0
    for mode in ("dark", "light"):
        singles = sorted((folder / mode).glob("*.pptx"))
        with TemporaryDirectory() as tmp, pymupdf.open(folder / f"mhhc-slides-16x9-{mode}.pdf") as whole:
            check(len(singles) == len(whole) == 65, folder, "missing gallery pages")
            impress_pdfs(Path(tmp), singles)
            for page, file in zip(whole, singles, strict=True):
                with pymupdf.open(Path(tmp) / (file.stem + ".pdf")) as doc:
                    check(len(doc) == 1, file, "individual slide has more than one page")
                    check(
                        page.get_pixmap().samples == doc[0].get_pixmap().samples,
                        file,
                        "render differs from deck",
                    )
                count += 1
    return f"{count} individual slides rendered in Impress and matched their full-deck pages"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true")
    print("PASS", validate(ROOT), flush=True)
    if parser.parse_args().render:
        print("PASS", rendered(ROOT / "slides"))
