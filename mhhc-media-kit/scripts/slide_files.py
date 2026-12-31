"""Publish a themed PowerPoint library, PDF, and editable individual slides."""

import re
from io import BytesIO
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

from build_slides import office_package, render
from PIL import Image
from pptx import Presentation
from pptx.enum.action import PP_ACTION
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.opc.packuri import PackURI
from pptx.oxml.ns import qn


def _detach(owner, ids):
    """Index the native IDs by part and disconnect every child in one pass."""
    nodes = {}
    for node in list(ids):
        nodes[owner.part.rels.pop(node.rId).target_part] = node
        ids.remove(node)
    return nodes


def _individuals(source, folder, stems, thumbnails):
    # Work on one private copy. python-pptx writes only reachable parts, so connecting
    # one slide and one layout excludes every other slide's charts and images.
    deck = Presentation(source)
    master = deck.slide_master
    slides = list(deck.slides)
    slide_ids = deck._element.sldIdLst
    layout_ids = master._element.sldLayoutIdLst
    slide_nodes = _detach(deck, slide_ids)
    layout_nodes = _detach(master, layout_ids)
    for slide, stem, thumb in zip(slides, stems, thumbnails, strict=True):
        # Internal jumps only make sense in the full deck. Keep external links.
        jumps = {r.rId for r in slide.part.rels.values() if r.reltype == RT.SLIDE}
        if jumps:
            for link in slide._element.xpath(".//a:hlinkClick | .//a:hlinkHover"):
                if link.get(qn("r:id")) in jumps:
                    link.getparent().remove(link)
            for rid in jumps:
                slide.part.rels.pop(rid)
        layout = slide.slide_layout
        slide.part.partname = PackURI("/ppt/slides/slide1.xml")
        layout.part.partname = PackURI("/ppt/slideLayouts/slideLayout1.xml")
        for owner, ids, nodes, part, kind in (
            (deck, slide_ids, slide_nodes, slide.part, RT.SLIDE),
            (master, layout_ids, layout_nodes, layout.part, RT.SLIDE_LAYOUT),
        ):
            node = nodes[part]
            node.set(qn("r:id"), owner.part.relate_to(part, kind))
            ids.append(node)
        deck.core_properties.title = "MHHC • " + layout.name
        raw = BytesIO()
        deck.save(raw)
        (folder / f"{stem}.pptx").write_bytes(office_package(raw, thumb))
        _detach(deck, slide_ids)
        _detach(master, layout_ids)


def actions(prs):
    pages = {s.slide_id: i for i, s in enumerate(prs.slides)}
    for i, slide in enumerate(prs.slides):
        for shape in slide.placeholders:
            link = shape.click_action
            if link.action == PP_ACTION.NAMED_SLIDE:
                dest = pages[link.target_slide.slide_id]
            elif link.action == PP_ACTION.HYPERLINK:
                # Impress already exports the link for a picture placeholder.
                if shape.element.tag == qn("p:pic"):
                    continue
                dest = link.hyperlink.address
            else:
                continue
            x, y = shape.left.pt, prs.slide_height.pt - shape.top.pt
            yield i, [x, y - shape.height.pt, x + shape.width.pt, y], dest


def export(prs, stems, mode, output):
    """Render one full theme once and publish its corresponding individual files."""
    if mode not in ("light", "dark") or len(prs.slide_masters) != 1:
        raise ValueError("Expected one light or dark slide master")
    if not stems or len(stems) != len(prs.slides) or len(set(stems)) != len(stems):
        raise ValueError("Expected one unique file stem per slide")
    if not all(re.fullmatch(r"[0-9]{2,}(-[a-z0-9]+)+", stem) for stem in stems):
        raise ValueError("Expected numbered, hyphenated file stems")
    folder = output / mode
    previews = folder / "previews"
    previews.mkdir(parents=True, exist_ok=True)
    deck = output / f"mhhc-slides-16x9-{mode}.pptx"
    with TemporaryDirectory() as tmp:
        source = Path(tmp) / deck.name
        prs.save(source)
        pages = render(
            source, deck.with_suffix(".pdf"), source.parent / "slide", len(stems), actions=actions(prs)
        )
        thumbnails = []
        for page, stem in zip(pages, stems, strict=True):
            preview = previews / f"{stem}.png"
            copyfile(page, preview)
            with Image.open(preview) as image:
                thumb = BytesIO()
                image.thumbnail((320, 180))
                image.convert("RGB").save(thumb, "JPEG", quality=94)
                thumbnails.append(thumb.getvalue())
        deck.write_bytes(office_package(source, thumbnails[0], len(stems)))
        _individuals(source, folder, stems, thumbnails)
