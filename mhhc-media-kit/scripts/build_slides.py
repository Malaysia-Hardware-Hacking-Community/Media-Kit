"""Build the MHHC 16:9 master, editable samples, and previews."""

import json
import os
import subprocess
from io import BytesIO
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import pikepdf
from lxml import etree as ET
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.shapes import PP_PLACEHOLDER as PH
from pptx.opc.constants import CONTENT_TYPE as CT
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.opc.packuri import PackURI
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.parts.slide import SlideLayoutPart
from pptx.shapes.shapetree import SlideShapes
from pptx.util import Pt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "templates/slides"
STEM = "mhhc-slides-16x9"
CONTACTS = {
    "Linktree": "https://linktr.ee/myhardwarehacking",
    "Discord": "https://discord.gg/MngQ7NM4b2",
    "LinkedIn": "https://www.linkedin.com/company/myhardwarehacking/",
    "GitHub": "https://github.com/Malaysia-Hardware-Hacking-Community",
    "YouTube": "https://www.youtube.com/@mhhc-org",
}
LOCALES = {"en-US": "English", "ms-MY": "Bahasa Melayu", "zh-CN": "简体中文", "ta-IN": "தமிழ்"}
TITLE = ("title", "[TITLE]", 48, 94, 864, 76)
LAYOUTS = {
    "Title slide": [
        ("title", "[TITLE]", 48, 191, 864, 88),
        ("subtitle", "[SUBTITLE]", 48, 288, 864, 90),
        ("body", "[PRESENTER]", 48, 454, 570, 46),
        ("date", "[DATE]", 648, 460, 264, 32),
    ],
    "Section divider": [
        ("title", "[SECTION TITLE]", 48, 303, 864, 86),
        ("index", "[01]", 48, 97, 864, 178),
        ("subtitle", "[SECTION DESCRIPTION]", 48, 412, 864, 80),
    ],
    "Title and content": [TITLE, ("content", "[CONTENT]", 48, 191, 864, 300)],
    "Two columns": [
        TITLE,
        ("heading", "[LEFT HEADING]", 48, 193, 411, 51),
        ("body", "[LEFT CONTENT]", 48, 257, 411, 234),
        ("heading", "[RIGHT HEADING]", 501, 193, 411, 51),
        ("body", "[RIGHT CONTENT]", 501, 257, 411, 234),
    ],
    "Image with caption": [
        ("heading", "[TITLE]", 660, 116, 252, 99),
        ("picture", "[IMAGE]", 48, 109, 576, 384),
        ("body", "[CAPTION]", 660, 229, 252, 192),
        ("label", "[CREDIT]", 660, 455, 252, 37),
    ],
    "Agenda": [TITLE] + [("item", f"[TOPIC {n + 1}]", 149, 193 + 79 * n, 763, 57) for n in range(4)],
    "Quote": [
        ("title", "[QUOTATION]", 48, 195, 864, 219),
        ("label", "[ATTRIBUTION]", 48, 464, 864, 35),
    ],
    "Code or terminal": [
        TITLE,
        ("code", "[CODE OR COMMAND]", 72, 199, 816, 150),
        ("output", "[OUTPUT]", 72, 379, 816, 101),
    ],
    "Closing and contact": [
        ("title", "[CONTACT]", 48, 181, 864, 80),
        *[("url", url, 224, 286 + 44 * n, 688, 36) for n, url in enumerate(CONTACTS.values())],
    ],
}
ARCHIVO = "Archivo"
MONO = "Martian Mono"
STYLES = {
    "title": (ARCHIVO, 54, "ink"),
    "heading": (ARCHIVO, 27, "ink"),
    "subtitle": (ARCHIVO, 28, "dim"),
    "body": (ARCHIVO, 22, "ink"),
    "content": (ARCHIVO, 24, "ink"),
    "item": (ARCHIVO, 29, "ink"),
    "url": (MONO, 14, "ink"),
    "code": (MONO, 18, "ink"),
    "output": (MONO, 18, "dim"),
    "index": (MONO, 100, "dim"),
    "label": (MONO, 14, "dim"),
    "date": (MONO, 15, "dim"),
    "brand": ("Michroma", 15, "ink"),
    "quote": (ARCHIVO, 118, "ink"),
}


def style(shape, role, text, palette):
    face, size, tone = STYLES[role]
    align = "r" if role in ("date", "brand") else "l"
    bold = int(role in ("title", "heading", "quote"))
    tracking = -round(size * 3) if bold else 0
    font_style(shape, text, palette[tone], face, size, align, bold, tracking)


def font_style(shape, text, color, face, size, align="l", bold=0, tracking=0):
    tx = parse_xml(f"""<p:txBody {nsdecls("p", "a")}>
      <a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0" anchor="t" wrap="square"><a:noAutofit/></a:bodyPr>
      <a:lstStyle><a:lvl1pPr marL="0" indent="0" algn="{align}">
        <a:spcBef><a:spcPts val="0"/></a:spcBef><a:buNone/>
        <a:defRPr sz="{size * 100}" b="{bold}" spc="{tracking}">
          <a:solidFill><a:srgbClr val="{color}"/></a:solidFill>
          <a:latin typeface="{face}"/><a:ea typeface="Noto Sans SC"/><a:cs typeface="Noto Sans Tamil"/>
        </a:defRPr>
      </a:lvl1pPr></a:lstStyle>
      <a:p><a:r><a:t>{escape(text)}</a:t></a:r></a:p>
    </p:txBody>""")
    shape.element.replace(shape.element.txBody, tx)


def empty_layout(master, name, mode, colors):
    number = len(master.slide_layouts) + 1
    part = SlideLayoutPart(
        PackURI(f"/ppt/slideLayouts/slideLayout{number}.xml"),
        CT.PML_SLIDE_LAYOUT,
        master.part.package,
        parse_xml(f"""<p:sldLayout {nsdecls("a", "r", "p")} type="cust" preserve="1">
          <p:cSld><p:spTree>
            <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
            <p:grpSpPr/>
          </p:spTree></p:cSld>
        </p:sldLayout>"""),
    )
    part.relate_to(master.part, RT.SLIDE_MASTER)
    rel = master.part.relate_to(part, RT.SLIDE_LAYOUT)
    ET.SubElement(
        master._element.sldLayoutIdLst,
        qn("p:sldLayoutId"),
        {"id": str(2147483648 + number), qn("r:id"): rel},
    )
    layout = part.slide_layout
    layout.name = f"{mode.title()} / {name}"
    if mode == "dark":
        override = ET.SubElement(layout._element, qn("p:clrMapOvr"))
        mapping = dict(master._element.find(qn("p:clrMap")).attrib)
        mapping.update(bg1="dk1", tx1="lt2", hlink="lt2", folHlink="lt2")
        ET.SubElement(override, qn("a:overrideClrMapping"), mapping)
    layout.background.fill.solid()
    layout.background.fill.fore_color.rgb = RGBColor.from_string(colors["paper"])
    return layout


def create_layout(master, name, mode, colors):
    layout = empty_layout(master, name, mode, colors)
    shapes = SlideShapes(layout.shapes._spTree, layout)

    def block(x, y, w=864, h=0.8, color="rule"):
        box = shapes.add_shape(MSO_SHAPE.RECTANGLE, *map(Pt, (x, y, w, h)))
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor.from_string(colors[color])
        box.line.fill.background()
        box.element.remove(box.element.find(qn("p:style")))
        box.name = "Rule" if color == "rule" else "Background"

    def label(role, text, x, y, w, h=32):
        shape = shapes.add_textbox(*map(Pt, (x, y, w, h)))
        style(shape, role, text, colors)
        shape.name = text

    if name in ("Title slide", "Closing and contact"):
        ink = "black" if mode == "light" else "white"
        source = ROOT / f"brand/logo/png/mhhc-logo-horizontal-{ink}-on-transparent-2048w.png"
        logo = shapes.add_picture(str(source), Pt(46), Pt(14), Pt(396))
        logo.name = "Malaysia Hardware Hacking Community"
        logo.element.nvPicPr.cNvPr.set("descr", logo.name)
    else:
        label("brand", "MHHC", 710, 29, 202)
        block(48, 68)
    if name == "Title slide":
        block(48, 434)
    if name == "Two columns":
        block(480, 193, 0.8, 300)
    if name == "Image with caption":
        block(48, 109, 576, 384, "soft")
        label("label", "[IMAGE]", 300, 290, 120)
    if name == "Agenda":
        for n in range(4):
            label("label", f"{n + 1:02}", 48, 202 + n * 79, 90)
            block(48, 178 + n * 79)
    if name == "Quote":
        label("quote", "“", 44, 81, 165, 130)
        block(48, 434)
    if name == "Code or terminal":
        block(48, 178, 864, 315, "soft")
        block(72, 358, 816)
    if name == "Closing and contact":
        for n, channel in enumerate(CONTACTS):
            label("label", channel, 48, 286 + n * 44, 169)
            block(48, 273 + n * 44)

    fields = LAYOUTS[name]
    if name not in ("Title slide", "Closing and contact"):
        fields = [*fields, ("label", "[SECTION]", 48, 30, 618, 32)]
    for idx, (role, text, x, y, w, h) in enumerate(fields):
        kind = (
            PH.TITLE
            if idx == 0
            else {
                "subtitle": PH.SUBTITLE,
                "picture": PH.PICTURE,
                "content": PH.OBJECT,
            }.get(role, PH.BODY)
        )
        tree = shapes._spTree
        ph_name = f"Contact {idx}" if role == "url" else text
        tree.add_placeholder(tree._next_shape_id, ph_name, kind, "horz", "full", idx)
        shape = layout.shapes[-1]
        shape.left, shape.top, shape.width, shape.height = map(Pt, (x, y, w, h))
        if kind != PH.PICTURE:
            style(shape, role, text, colors)
    return layout


def sample(prs, layout, lang=None):
    slide = prs.slides.add_slide(layout)
    for shape in slide.placeholders:
        source = layout.placeholders.get(shape.placeholder_format.idx)
        shape.name = source.name
        if shape.placeholder_format.type == PH.PICTURE:
            continue
        shape.text = source.text
        if source.text.startswith("https://"):
            run = shape.text_frame.paragraphs[0].runs[0]
            run.hyperlink.address = source.text
            run.font.underline = False
        if lang and shape == slide.shapes.title:
            shape.text = LOCALES[lang]
            run = shape.text_frame.paragraphs[0].runs[0]
            props = run._r.get_or_add_rPr()
            props.set("lang", lang)
            if lang in ("zh-CN", "ta-IN"):
                props.set("spc", "0")
                run.font.name = "Noto Sans SC" if lang == "zh-CN" else "Noto Sans Tamil"
                ET.SubElement(props, qn("a:ea"), typeface="Noto Sans SC")
                ET.SubElement(props, qn("a:cs"), typeface="Noto Sans Tamil")


def base_presentation():
    data = json.loads((ROOT / "brand/color/tokens.json").read_text())
    palette = {
        key: {k: v["$value"]["hex"][1:].upper() for k, v in data[key].items()}
        for key in ("light", "dark")
    }
    prs = Presentation()
    prs.slide_width, prs.slide_height = Pt(960), Pt(540)
    prs._element.sldSz.set("type", "screen16x9")
    prs.core_properties.title = "MHHC slide templates"
    prs.core_properties.author = prs.core_properties.last_modified_by = "MHHC"
    prs.core_properties.comments = ""
    for tag in ("created", "modified"):
        node = prs.core_properties._element.find("{http://purl.org/dc/terms/}" + tag)
        prs.core_properties._element.remove(node)
    master = prs.slide_master
    master.name = "MHHC"
    for layout in list(prs.slide_layouts):
        prs.slide_layouts.remove(layout)
    for shape in list(master.shapes)[2:]:
        master.shapes._spTree.remove(shape.element)
    for shape, (role, text, x, y, w, h) in zip(master.shapes, LAYOUTS["Title and content"], strict=True):
        shape.left, shape.top, shape.width, shape.height = map(Pt, (x, y, w, h))
        style(shape, role, text, palette["light"])
    theme_part = master.part.part_related_by(RT.THEME)
    theme = parse_xml(theme_part.blob)
    light, dark = palette.values()
    scheme = theme.find(".//" + qn("a:clrScheme"))
    theme.set("name", "MHHC")
    scheme.set("name", "MHHC")
    values = [
        light["ink"],
        light["paper"],
        dark["soft"],
        dark["ink"],
        light["dim"],
        dark["dim"],
        light["rule"],
        dark["rule"],
        light["soft"],
        dark["soft"],
        light["ink"],
        light["dim"],
    ]
    for color, value in zip(scheme, values, strict=True):
        color.clear()
        ET.SubElement(color, qn("a:srgbClr"), val=value)
    fonts = theme.find(".//" + qn("a:fontScheme"))
    fonts.set("name", "MHHC")
    for group in fonts:
        group.clear()
        for script, face in [("latin", ARCHIVO), ("ea", "Noto Sans SC"), ("cs", "Noto Sans Tamil")]:
            ET.SubElement(group, qn("a:" + script), typeface=face)
    theme_part.blob = ET.tostring(theme)
    return prs, palette


def presentation():
    prs, palette = base_presentation()
    master = prs.slide_master
    for mode, colors in palette.items():
        for name in LAYOUTS:
            sample(prs, create_layout(master, name, mode, colors))
    for lang in LOCALES:
        sample(prs, prs.slide_layouts[0], lang)
    return prs


def impress_pdfs(tmp, sources):
    fonts = ROOT / "brand/typography/fonts"
    config = tmp / "fonts.conf"
    config.write_text(f"""<fontconfig>
        <dir>{escape(str(fonts / "static"))}</dir><dir>{escape(str(fonts / "michroma"))}</dir>
        <cachedir>{escape(str(tmp / "cache"))}</cachedir>
    </fontconfig>""")
    env = dict(os.environ, FONTCONFIG_FILE=str(config), SAL_DISABLE_OPENCL="1", TZ="UTC")
    subprocess.run(
        [
            "soffice",
            "-env:UserInstallation=" + (tmp / "profile").as_uri(),
            "--headless",
            "--convert-to",
            "pdf:impress_pdf_Export",
            "--outdir",
            tmp,
            *sources,
        ],
        check=True,
        env=env,
    )


def render(source, pdf_path, target, count, contacts=(), actions=(), title="MHHC slide templates"):
    impress_pdfs(source.parent, [source])
    with pikepdf.open(source.with_suffix(".pdf")) as pdf:
        if len(pdf.pages) != count:
            raise ValueError(f"Expected {count} slides, rendered {len(pdf.pages)}")
        for i in contacts:
            page = pdf.pages[i]
            assert {str(link.A.URI) for link in page.Annots} == set(CONTACTS.values())
        # Impress exports text hyperlinks but omits shape actions.
        for index, rect, dest in actions:
            page = pdf.pages[index]
            link = pikepdf.Dictionary(
                Type=pikepdf.Name.Annot, Subtype=pikepdf.Name.Link, Rect=rect, Border=[0, 0, 0]
            )
            if isinstance(dest, int):
                link.Dest = pikepdf.Array([pdf.pages[dest].obj, pikepdf.Name.Fit])
            else:
                link.A = pikepdf.Dictionary(S=pikepdf.Name.URI, URI=dest)
            if "/Annots" not in page:
                page.Annots = pikepdf.Array()
            page.Annots.append(pdf.make_indirect(link))
        del pdf.docinfo
        pdf.docinfo.Title = title
        pdf.docinfo.Author = "MHHC"
        for record, key in ((pdf.Root, "/Metadata"), (pdf.trailer, "/ID"), (pdf.trailer, "/DocChecksum")):
            if key in record:
                del record[key]
        pdf.save(pdf_path, deterministic_id=True)
    subprocess.run(
        ["pdftoppm", "-png", "-scale-to-x", "1280", "-scale-to-y", "720", pdf_path, target],
        check=True,
    )
    return sorted(target.parent.glob(target.name + "-*.png"), key=lambda p: int(p.stem.split("-")[-1]))


def office_package(source, thumbnail=None, count=1):
    """Fix timestamps throughout the Office package, including chart workbooks."""
    result = BytesIO()
    with ZipFile(source) as src, ZipFile(result, "w") as out:
        for entry in sorted(src.namelist()):
            data = src.read(entry)
            if entry.endswith(".xlsx"):
                data = office_package(BytesIO(data))
            elif entry == "docProps/core.xml" and not thumbnail:
                core = ET.fromstring(data)
                for stamp in core.findall("{http://purl.org/dc/terms/}*"):
                    core.remove(stamp)
                data = ET.tostring(core, encoding="UTF-8", xml_declaration=True, standalone=True)
            elif thumbnail and entry == "docProps/thumbnail.jpeg":
                data = thumbnail
            elif thumbnail and entry == "docProps/app.xml":
                data = (
                    '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
                    "<Application>python-pptx</Application><PresentationFormat>16:9</PresentationFormat>"
                    f"<Slides>{count}</Slides></Properties>"
                ).encode()
            out.writestr(ZipInfo(entry), data, compress_type=ZIP_DEFLATED)
    return result.getvalue()


def build(tmp):
    prs = presentation()
    source = tmp / (STEM + ".pptx")
    prs.save(source)
    preview = OUT / "previews"
    preview.mkdir(exist_ok=True, parents=True)
    render(source, OUT / (STEM + ".pdf"), preview / "slide", len(prs.slides), (8, 17))
    thumbnail = BytesIO()
    with Image.open(preview / "slide-01.png") as cover:
        cover.thumbnail((320, 180))
        cover.convert("RGB").save(thumbnail, "JPEG", quality=94)
    deck = OUT / source.name
    deck.write_bytes(office_package(source, thumbnail.getvalue(), len(prs.slides)))
    copyfile(deck, OUT / (STEM + "-google-slides.pptx"))
    result = Presentation(deck)
    assert len(result.slide_layouts) == 18 and len(result.slides) == 22
    assert result.slide_width == 12192000 and result.slide_height == 6858000


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        build(Path(directory))
