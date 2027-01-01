"""Independent release checks for source artwork and rendered sheets."""

import base64
import io
import re
from hashlib import sha256
from itertools import pairwise, product

import pymupdf
import zxingcpp
from artwork import FONT, LOCALES, ROOT, TOKENS
from lxml import etree as ET
from PIL import Image, ImageChops, ImageStat
from resvg_py import svg_to_bytes

COLORS = {item["$value"]["hex"] for group in TOKENS.values() for item in group.values()}
FACES = sorted(map(str, (FONT / "static").rglob("*.ttf"))) + [str(FONT / "michroma/Michroma-Regular.ttf")]
QR = "https://linktr.ee/qr/ebdfe52f-1db1-4280-9c43-04b14bb833bd"
THEMES = ("black-on-paper", "white-on-ink")
POINTS = 72 / 25.4


def check(condition, path, reason):
    if not condition:
        raise ValueError(f"{path}: {reason}")


def scan(image, path, has_qr=True):
    codes = zxingcpp.read_barcodes(image, formats=zxingcpp.BarcodeFormat.QRCode)
    check(
        [c.text for c in codes] == ([QR] if has_qr else []),
        path,
        "expected the original MHHC Linktree redirect" if has_qr else "unexpected QR code on bunting",
    )


def read_svg(path):
    doc = ET.parse(path, ET.XMLParser(resolve_entities=False, no_network=True))
    svg = doc.getroot()
    check(not doc.docinfo.doctype and "viewBox" in svg.attrib, path, "invalid SVG header")
    ids = svg.xpath("//@id")
    check(len(ids) == len(set(ids)), path, "duplicate id")
    for node in svg.iter():
        tag = ET.QName(node).localname
        check(tag not in ("script", "foreignObject", "style"), path, "unexpected active content")
        for attr, value in node.items():
            if attr in ("stroke", "fill") and value != "none":
                c = value if len(value) != 4 else "#" + "".join(v * 2 for v in value[1:])
                check(c in COLORS, path, "unrecognised colour " + value)
            if ET.QName(attr).localname == "href":
                if value.startswith("data:image/png;base64,"):
                    check(tag == "image", path, "unexpected embedded image")
                    if node.get("data-still"):
                        key = node.get("data-still")
                        check(
                            path.is_relative_to(ROOT / "posts/website")
                            and re.fullmatch(r"[a-z]+(?:-mobile)?|(?:workbench|booth)-(?:ms|zh|ta)", key)
                            and node.getparent().get("id") == f"screenshot-{key}",
                            path,
                            "unauthorised still",
                        )
                        expected = ROOT / f"posts/stills/{key}.png"
                    else:
                        check(node.getparent().get("id") == "qr", path, "unexpected image")
                        expected = ROOT / "assets/malaysiahardwarehacking.png"
                    check(
                        base64.b64decode(value.split(",")[1], validate=True) == expected.read_bytes(),
                        path,
                        "unexpected image content",
                    )
                else:
                    check(
                        value.startswith("#") and value[1:] in ids, path, "external or missing reference"
                    )
            if "url(" in value:
                check(value.startswith("url(#") and value[5:-1] in ids, path, "unresolved reference")
        if "data-master" in node.attrib:
            name = node.get("data-master")
            check(
                re.fullmatch(
                    r"mhhc-(logo-full|logo-horizontal|mark)-(black|white)-on-transparent.svg", name
                ),
                path,
                "unapproved master",
            )
            for group in [node, *node.iterancestors()]:
                transform = group.get("transform", "")
                match = re.fullmatch(r"translate\([-+.0-9]+ [-+.0-9]+\) scale\(([.0-9]+)\)", transform)
                check(not transform or (match and float(match[1]) > 0), path, "distorted logo")
                check(
                    not set(group.attrib)
                    & {"style", "opacity", "visibility", "display", "clip-path", "mask"},
                    path,
                    "hidden or clipped logo",
                )
            master = ET.parse(ROOT / "brand/logo/svg" / name).getroot()
            check(
                len(node) == 1
                and ET.tostring(node[0], method="c14n", exclusive=True)
                == ET.tostring(master[0], method="c14n", exclusive=True),
                path,
                "logo geometry or fill changed",
            )
    view = list(map(float, svg.get("viewBox").split()))
    check(len(view) == 4 and min(view[2:]) > 0, path, "bad viewBox")
    png = svg_to_bytes(
        svg_string=ET.tostring(svg, encoding="unicode"),
        width=320,
        dpi=96,
        font_files=FACES,
        skip_system_fonts=True,
    )
    check(Image.open(io.BytesIO(png)).getbbox(), path, "blank render")
    return svg


def logos():
    folder = ROOT / "brand/logo"
    check(
        sha256((folder / "favicon/mhhc-favicon.svg").read_bytes()).hexdigest()
        == "b66433c62dd52382159530d3e54264c64e8ff61f234b3686fc876c03c17e381d",
        folder,
        "favicon changed",
    )
    check(
        Image.open(folder / "favicon/mhhc-favicon.ico").ico.sizes() == {(w, w) for w in (16, 32, 48, 64)},
        folder,
        "ICO sizes",
    )
    rows = (folder / "exports.sha256").read_text().splitlines()
    check(len(set(rows)) == 97, folder, "incomplete export checksum list")
    for row in rows:
        digest, name = row.split("  ")
        path = folder / name
        check(
            path.resolve().is_relative_to(folder) and sha256(path.read_bytes()).hexdigest() == digest,
            name,
            "logo export checksum",
        )
        if path.suffix == ".pdf":
            with pymupdf.open(path) as pdf:
                check(not pdf[0].get_images() and pdf[0].get_drawings(), name, "vector paths required")
        if path.suffix in (".png", ".webp", ".jpg"):
            img = Image.open(path)
            check(img.width == int(re.search(r"-(\d+)w\.", name)[1]), path, "width")
            if "transparent" in name:
                check("A" in img.getbands() and img.getchannel("A").getextrema()[0] == 0, path, "alpha")
                lum = ImageStat.Stat(img.convert("L"), img.getchannel("A")).mean[0]
                check(lum < 6 if "black-on" in name else lum > 249, path, "artwork polarity")
    for key, file in [
        ("logo-full", "MHHC_Logo_Black_Transparent"),
        ("mark", "MHHC_Logo_Asset"),
        ("logo-horizontal", "Revised_MHHC_Banner_Black"),
    ]:
        ref = Image.open(ROOT / f"assets/MHHC_Standard/{file}.png").getchannel("A")
        for ink in ("black", "white"):
            src = folder / f"src/mhhc-{key}-{ink}-on-transparent.svg"
            check(
                b"<image" not in src.read_bytes() and b"<text" not in src.read_bytes(), src, "paths only"
            )
            dst = Image.open(io.BytesIO(svg_to_bytes(svg_path=str(src), width=ref.width))).getchannel("A")
            masks = [a.point(lambda v: 255 if v >= 128 else 0) for a in (ref, dst)]
            delta = ImageChops.difference(*masks)
            check(ImageStat.Stat(delta).mean[0] < 2.55, src, "silhouette drift above 1%")
            if key == "logo-full":
                check(
                    ImageStat.Stat(delta.crop((1750, 1600, 1920, 1760))).mean[0] < 10,
                    src,
                    "registered mark",
                )
            y = {"mark": 300, "logo-full": 180, "logo-horizontal": 135}[key]
            for mask in masks:
                line = list(
                    mask.crop(
                        (0, y, mask.width if key != "logo-horizontal" else 368, y + 1)
                    ).get_flattened_data()
                )
                check(sum(a != b for a, b in pairwise(line)) == 10, src, "globe must have five stems")
    return "97 logo exports, three silhouettes, registered mark, five globe stems and favicon"


def sheet_matrix():
    for size, dims in [("a4", (216, 303)), ("a3", (303, 426)), ("a2", (426, 600))]:
        for orient, kind, theme in product(
            ("portrait", "landscape"), ("event", "recruitment", "workshop"), THEMES
        ):
            w, h = dims if orient == "portrait" else dims[::-1]
            yield "posters", f"mhhc-poster-{size}-{orient}-{kind}-{theme}", (w * POINTS, h * POINTS)
    for size, dims in [
        ("2131x5962pt", (2131, 5962)),
        ("800x2000mm", (800 * POINTS, 2000 * POINTS)),
        ("850x2000mm", (850 * POINTS, 2000 * POINTS)),
    ]:
        for theme in THEMES:
            yield "banners", f"mhhc-rollup-{size}-event-{theme}", dims
    yield "banners", "mhhc-rollup-2131x5962pt-classic-black-on-white", (2131, 5962)
    for theme in THEMES:
        yield (
            "banners",
            f"mhhc-banner-horizontal-placeholder-size-{theme}",
            (3000 * POINTS, 1000 * POINTS),
        )


def sheet(folder, stem, dims, has_qr=True, dots=0):
    poster = "poster" in stem
    stand = "rollup" in stem
    for kind in ("pdf", "outlined"):
        path = folder / kind / (stem + ".pdf")
        with pymupdf.open(path) as doc:
            page = doc[0]
            check(len(doc) == 1 and page.rotation == 0, path, "single unrotated page")
            for box in ("mediabox", "cropbox", "bleedbox", "trimbox"):
                inset = 3 * POINTS if poster and box == "trimbox" else 0
                expected = (inset, inset, dims[0] - inset, dims[1] - inset)
                check(
                    max(abs(x - y) for x, y in zip(getattr(page, box), expected)) < 0.1,
                    path,
                    f"wrong {box}",
                )
            check(
                bool(page.get_text()) == (kind == "pdf" and "classic" not in stem),
                path,
                "live/outlined text",
            )
            drawings = page.get_drawings()
            check(
                len(drawings) > 2
                and not any(
                    d["dashes"] and d["dashes"].startswith("[ ") and d["dashes"] != "[ ] 0"
                    for d in drawings
                ),
                path,
                "unexpected guides or missing vectors",
            )
            images = page.get_image_info()
            bounds = [b[:4] for b in page.get_text("blocks")]
            dot_count = 0
            for d in drawings:
                if dots and d["type"] == "s" and d["lineCap"] == (1, 1, 1):
                    grey = round(255 * d["color"][0])
                    check(
                        grey in (68, 120, 188)
                        and (grey != 188 or (stand and d["rect"].y0 > page.rect.height * 0.73))
                        and 0.4 * POINTS <= d["width"] <= 6 * POINTS
                        and all(i[0] == "l" and abs(i[2] - i[1]) < 0.02 for i in d["items"]),
                        path,
                        "invalid halftone dots",
                    )
                    dot_count += len(d["items"])
                elif d["rect"].width < page.rect.width * 0.99:
                    bounds.append(d["rect"])
            check(dot_count == dots, path, "missing or changed printed halftone")
            bounds.extend(im["bbox"] for im in images)
            side = (13 if poster else 50) * POINTS
            bottom = 100 * POINTS if stand else side
            for x0, y0, x1, y1 in bounds:
                check(
                    min(x0, y0, page.rect.width - x1) >= side - 0.1
                    and page.rect.height - y1 >= bottom - 0.1,
                    path,
                    "artwork crosses safe zone",
                )
            check(len(images) == int(has_qr), path, "unexpected image count")
            if has_qr:
                width = pymupdf.Rect(images[0]["bbox"]).width
                check(
                    width >= 30 * POINTS - 0.1
                    and images[0]["width"] * 72 / width >= (300 if poster else 100),
                    path,
                    "QR size or resolution",
                )
            pix = page.get_pixmap(dpi=96 if poster else 30)
            scan(Image.frombytes("RGB", (pix.width, pix.height), pix.samples), path, has_qr)
    preview = folder / "previews" / (stem + ".png")
    with Image.open(preview) as img:
        check(
            max(abs(n - m * (96 if poster else 30) / 72) for n, m in zip(img.size, dims)) < 1.1,
            preview,
            "preview size",
        )
        scan(img, preview, has_qr)


def template(path, svg, *, text_only=False):
    stem = path.stem
    print_file = "mm" in svg.get("width")
    size = tuple(float(svg.get(k)[:-2]) for k in ("width", "height"))
    check(tuple(map(float, svg.get("viewBox").split())) == (0, 0, *size), path, "canvas mismatch")
    if print_file:
        if "templates" in path.parts:
            dims = {name: d for _, name, d in sheet_matrix()}[stem]
            check(max(abs(n * POINTS - m) for n, m in zip(size, dims)) < 0.1, path, "physical canvas")
        guides = {
            e.get("id")
            for e in svg.xpath('//*[starts-with(@id,"guide-")]')
            if e.get("style") == "display:none" and "true" in e.attrib.values()
        }
        required = {"guide-safe", "guide-trim", "guide-bleed"}
        if "rollup" in stem:
            required.add("guide-stand-overlap")
        check(guides == required, path, "locked guides")
    if "templates" in path.parts and svg.findall(".//{*}text"):
        langs = [g.get("id")[7:] for g in svg.xpath('//*[starts-with(@id,"locale-")]')]
        check(sorted(langs) == ["en", "ms", "ta", "zh"], path, "missing language")
    if not text_only and "neutral" not in stem:
        check(svg.xpath("//*[@data-master]"), path, "missing logo")
    bg = svg[1].get("fill")
    check(
        bg
        == (
            "#101010"
            if "white-on-ink" in stem or "neutral" in stem
            else "#f4f4f4"
            if "black-on-paper" in stem
            else "#ffffff"
        ),
        path,
        "background",
    )
    panel = svg.find('./{*}g[@id="details"]')
    if panel is not None:
        check(panel[0].get("fill") == "#f4f4f4", path, "details panel must use paper")
    for text in svg.findall(".//{*}text"):
        surface = bg
        if panel is not None:
            on_paper = float(text.get("y")) > float(panel[0].get("y"))
            check(on_paper == (text.getparent() is panel), path, "text on wrong panel")
            if on_paper:
                surface = panel[0].get("fill")
        allowed = ("#ececec", "#bcbcbc") if surface == "#101010" else ("#101010", "#444444")
        check(text.get("fill") in allowed, path, "use AA text tokens")
        if text.get("stroke"):
            check(
                text.get("font-family") == "Michroma"
                and text.get("stroke") == text.get("fill")
                and abs(float(text.get("letter-spacing")) / float(text.get("font-size")) - 0.1) < 1e-6
                and abs(float(text.get("stroke-width")) / float(text.get("font-size")) - 0.099) < 1e-6,
                path,
                "Canva treatment",
            )
    for qr in svg.xpath('//*[@id="qr"]'):
        plate, code = qr[1], qr[2]
        check(
            plate.get("fill") == "#ffffff"
            and float(plate.get("width")) >= 1.19 * float(code.get("width")),
            path,
            "QR backing",
        )


def design_source(path, svg):
    poster = "poster" in path.stem
    event = "hackdev" in path.stem
    check(
        svg.xpath('./*[@id="logo"]/@data-master') == ["mhhc-logo-full-white-on-transparent.svg"],
        path,
        "main stacked MHHC logo required",
    )
    check(
        len(svg.xpath('//*[@id="qr"]')) == len(svg.findall(".//{*}image")) == int(poster),
        path,
        "QR allowed only on the poster",
    )
    layer = svg.find('./{*}g[@id="halftone"]')
    check(
        layer is not None
        and layer.get("stroke-linecap") == "round"
        and svg.index(layer) < svg.index(svg.find('./{*}g[@id="logo"]'))
        and sum(p.get("d", "").count("h.002") for p in layer) == (12414 if poster else 32796),
        path,
        "missing vector halftone",
    )
    lines = svg.findall(".//{*}text")
    copy = {t.get("id"): t.text for t in lines}
    expected = {"website": "myhardwarehacking.org"}
    if event:
        expected.update(
            version="v1.0",
            hackdev="HACKDEV",
            convergence="CONVERGENCE",
            date="30 January 2027",
        )
        if poster:
            expected["kicker"] = "MALAYSIA HARDWARE HACKING COMMUNITY"
            expected["venue"] = "Xsolla Curine Academy, Kuala Lumpur"
            expected["programme"] = "hackdev.my/convergence"
            expected["session"] = "Hands-on hardware hacking with MHHC"
            expected["qr-label"] = "MHHC LINKS"
        titles = ["hackdev", "convergence"]
    else:
        titles = []
        check(
            svg.xpath('./*[@id="masthead"]/@data-master')
            == ["mhhc-logo-horizontal-white-on-transparent.svg"],
            path,
            "missing official masthead",
        )
    if not poster:
        check(
            svg.find('./{*}g[@id="details"]') is None and all(float(t.get("y")) < 1500 for t in lines),
            path,
            "bunting footer must be text-free",
        )
    check(copy == expected, path, "event or community copy")
    check([t.get("id") for t in lines if t.get("stroke")] == titles, path, "missing extra-bold lettering")
    return [t.text for t in lines]


def designs():
    folder = ROOT / "designs"
    for name in ("poster-a3-hackdev", "rollup-2131x5962pt-hackdev", "rollup-2131x5962pt-community"):
        stem = f"mhhc-{name}-white-on-ink"
        poster = name.startswith("poster")
        dims = (303 * POINTS, 426 * POINTS) if poster else (2131, 5962)
        src = folder / f"src/{stem}.svg"
        svg = read_svg(src)
        content = design_source(src, svg)
        check(
            all(
                abs(float(svg.get(k).removesuffix("mm")) * POINTS - d) < 0.1
                for k, d in zip(("width", "height"), dims)
            ),
            src,
            "design dimensions",
        )
        sheet(folder, stem, dims, has_qr=poster, dots=12414 if poster else 32796)
        with pymupdf.open(folder / f"pdf/{stem}.pdf") as doc:
            check(doc[0].get_text().splitlines() == content, doc.name, "live PDF text")
            fonts = {f[3].split("+")[-1] for f in doc[0].get_fonts()}
            required = {"MartianMono-Regular"}
            if "hackdev" in stem:
                required.add("Michroma-Regular")
            check(required <= fonts, doc.name, "substituted display font")
        if "hackdev" in stem:
            with pymupdf.open(folder / f"outlined/{stem}.pdf") as doc:
                titles = [d for d in doc[0].get_drawings() if d["type"] == "fs"]
                check(len(titles) == 2, doc.name, "missing outlined titles")
                for line, letters in zip(titles, ("HACKDEV", "CONVERGENCE")):
                    pad = line["width"]
                    clip = line["rect"] + (-pad, -pad, pad, pad)
                    pix = doc[0].get_pixmap(
                        clip=clip, colorspace=pymupdf.csGRAY, dpi=240 if poster else 96
                    )
                    ink = Image.frombytes("L", (pix.width, pix.height), pix.samples).point(
                        lambda v: 255 if v > 128 else 0
                    )
                    check(
                        sum(a != b for a, b in pairwise(ink.getprojection()[0])) == len(letters) * 2,
                        doc.name,
                        "touching letters in " + letters,
                    )
    for name, size in (
        ("mhhc-poster-a3-hackdev-white-on-ink-share", (1485, 2100)),
        ("overview", (1974, 1350)),
    ):
        path = folder / f"previews/{name}.png"
        with Image.open(path) as image:
            check(image.size == size, path, "proof dimensions")
            scan(image, path)
    with pymupdf.open(folder / "review.pdf") as proof:
        check(
            len(proof) == 4 and [a["page"] for a in proof[0].get_links()] == [1, 2, 3],
            proof.name,
            "review navigation",
        )
        for i, page in enumerate(proof):
            pix = page.get_pixmap(dpi=(108, 127, 30, 30)[i])
            scan(Image.frombytes("RGB", (pix.width, pix.height), pix.samples), proof.name, i < 2)
    return "HackDev poster and two QR-free roll-ups, vector halftones, logo, date, URL, lettering, review links and seven poster QR scans"


def social():
    folder = ROOT / "templates/social"
    files = list((folder / "src").glob("*.svg"))
    check(len(files) == 31, folder, "social sources")
    rows = ["file,width,height,bytes"]
    for src in sorted(files):
        w, h = map(int, src.stem.split("-")[2].split("x"))
        for code in LOCALES if "locale-en" in src.read_text() else ("",):
            path = folder / "png" / (src.stem + (f"-{code}" if code else "") + ".png")
            n = path.stat().st_size
            im = Image.open(path)
            check(im.size == (w, h) and n < (5000000 if code else 3000000), path, "pixel or file size")
            if "cover" in src.stem:
                check(len(im.crop((0, 0, 378, h)).getcolors() or []) == 1, path, "left quarter")
            if "neutral" in src.stem:
                area = (0, 0, w, 96) if "server" in src.stem else (600, 200, 1320, 880)
                check(len(im.crop(area).getcolors() or []) == 1, path, "overlay clearance")
            rows.append(f"{path.name},{w},{h},{n}")
    check(
        len(rows) == 110 and rows == (folder / "sizes.csv").read_text().splitlines(),
        folder,
        "export matrix",
    )
    return "31 social sources and 109 PNGs, platform limits and reserved areas"
