"""Place editable fields on real MHHC PowerPoint layouts. Dimensions are in points."""

from functools import cache
from io import BytesIO

from artwork import ROOT, TYPE, Page
from build_slides import ARCHIVO, MONO, empty_layout, font_style, sample
from export_designs import URL, halftone
from lxml import etree as ET
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.shapes import PP_PLACEHOLDER as PH
from pptx.oxml.ns import qn
from pptx.shapes.shapetree import SlideShapes
from pptx.util import Pt
from resvg_py import svg_to_bytes
from slide_data import populate

OUT = ROOT / "slides"
WEIGHT = TYPE["roles"]["canva"]


@cache
def weave(mode):
    """Use the bunting's woven halftone. Keep it off the data and reading pages."""
    page = Page(960, 540, "white-on-ink", "MHHC", "px")
    page.parts = page.parts[:2]
    halftone(page, page.h)
    svg = "".join(page.parts[:2]) + '<g opacity="0.24">' + "".join(page.parts[2:]) + "</g></svg>"
    if mode == "light":
        svg = svg.replace("#bcbcbc", "#787878").replace("#444444", "#aaaaaa")
    return svg_to_bytes(svg_string=svg, width=1920)


@cache
def illustration(name, mode):
    if name.endswith(".png"):
        return (ROOT / "posts/stills" / name).read_bytes()
    file = OUT / f"artwork/{name}.svg"
    if not file.exists():
        file = ROOT / f"templates/social/artwork/{name}.svg"
    svg = file.read_text()
    if mode == "dark":
        svg = svg.replace("#101010", "#ececec").replace("#ffffff", "#101010")
    return svg_to_bytes(svg_string=svg, width=1280)


class Layout:
    def __init__(self, prs, name, mode, colors):
        self.prs, self.mode, self.colors = prs, mode, colors
        self.layout = empty_layout(prs.slide_master, name, mode, colors)
        self.shapes = SlideShapes(self.layout.shapes._spTree, self.layout)
        self.pictures = {}
        self.data_key = None
        self.links = {}

    def field(self, name, kind, x, y, w, h):
        tree = self.shapes._spTree
        idx = len(self.layout.placeholders)
        tree.add_placeholder(tree._next_shape_id, name, kind, "horz", "full", idx)
        ph = self.layout.shapes[-1]
        ph.left, ph.top, ph.width, ph.height = map(Pt, (x, y, w, h))
        return ph

    def text(
        self, name, value, x, y, w, h, size, *, bold=False, face=ARCHIVO, tone="ink", align="l", link=None
    ):
        kind = {"Title": PH.TITLE, "Subtitle": PH.SUBTITLE}.get(name, PH.BODY)
        ph = self.field(name, kind, x, y, w, h)
        color = self.colors[tone]
        tracking = -3 * size if bold else 0
        if face == "Michroma":
            # Impress drops the outline, so divide the weight between bold and the stroke.
            bold = True
            tracking = round(size * 100 * WEIGHT["trackingEm"])
        font_style(ph, value, color, face, size, align, int(bold), tracking)
        if face == "Michroma":
            attrs = ph.element.xpath(".//a:defRPr")[0]
            line = ET.Element(qn("a:ln"), w=str(int(Pt(size * WEIGHT["strokeEm"] * 2 / 3))))
            ET.SubElement(ET.SubElement(line, qn("a:solidFill")), qn("a:srgbClr"), val=color)
            ET.SubElement(line, qn("a:miter"), lim="300000")
            attrs.insert(0, line)
        if link:
            self.links[ph.placeholder_format.idx] = link
        return ph

    def mono(self, name, value, x, y, w, size=13, *, align="l", tone="dim", link=None):
        self.text(name, value, x, y, w, 1.6 * size, size, face=MONO, tone=tone, align=align, link=link)

    def block(self, x, y, w=864, h=0.8, tone="rule"):
        box = self.shapes.add_shape(MSO_SHAPE.RECTANGLE, *map(Pt, (x, y, w, h)))
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor.from_string(self.colors[tone])
        box.line.fill.background()
        box.element.remove(box.element.find(qn("p:style")))
        box.name = "Rule" if min(w, h) < 2 else "Panel"

    def logo(self, kind, x, y, w):
        ink = "white" if self.mode == "dark" else "black"
        pixels = 256 if w <= 90 else 1024
        path = ROOT / f"brand/logo/png/mhhc-{kind}-{ink}-on-transparent-{pixels}w.png"
        mark = self.shapes.add_picture(str(path), Pt(x), Pt(y), Pt(w))
        mark.name = "MHHC"
        mark.element.nvPicPr.cNvPr.set("descr", "Malaysia Hardware Hacking Community")

    def texture(self):
        bg = self.shapes.add_picture(BytesIO(weave(self.mode)), Pt(0), Pt(0), Pt(960), Pt(540))
        bg.name = "MHHC halftone"
        bg.element.nvPicPr.cNvPr.set("descr", "")

    def picture(self, label, art, x, y, w, h=None):
        ph = self.field(label, PH.PICTURE, x, y, w, h if h else 0.7 * w)
        self.pictures[ph.placeholder_format.idx] = art

    def header(self, section, title, note="", *, sample_data=False):
        self.text("Title", title, 48, 77, 864, 60, 40, bold=True)
        self.logo("mark", 43, 13, 45)
        self.mono("Section", section.upper(), 98, 27, 540)
        self.text("Community", "MHHC", 740, 24, 172, 28, 16, face="Michroma", align="r")
        self.block(48, 62)
        self.block(48, 482)
        self.mono("Caption", note or URL, 48, 497, 624, 12, link=None if note else "https://" + URL)
        if sample_data:
            self.mono("Data label", "SAMPLE DATA", 676, 497, 236, 12, align="r", tone="ink")
        elif note:
            self.mono("Website", URL, 676, 497, 236, 12, align="r", link="https://" + URL)

    def finish(self):
        sample(self.prs, self.layout)
        slide = self.prs.slides[-1]
        slide.name = self.layout.name.split(" / ", 1)[1]
        for idx, art in self.pictures.items():
            ph = slide.placeholders[idx]
            name = ph.name
            pic = ph.insert_picture(BytesIO(illustration(art, self.mode)))
            if art == "home.png":
                # Fit the full 16:10 site inside the 16:9 picture placeholder.
                pic.crop_top = pic.crop_bottom = 0
                pic.left, pic.top, pic.width, pic.height = map(Pt, (48, 0, 864, 540))
            pic.name = name
            pic.element.nvPicPr.cNvPr.set("descr", name)
        if self.data_key:
            empty = slide.shapes[-1]
            populate(slide, self.data_key, self.colors)
            frame = slide.shapes[-1]
            frame.name = empty.name
            frame.element.nvGraphicFramePr.nvPr.append(empty.element.xpath(".//p:ph")[0])
            slide.shapes._spTree.remove(empty.element)
        for idx, target in self.links.items():
            slide.placeholders[idx].click_action.hyperlink.address = target
        return slide
