"""Export from the three traced masters. Use --trace only to recover the masters."""

import argparse
import hashlib
import io
import os
import shutil
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image
from resvg_py import svg_to_bytes

ROOT = Path(__file__).resolve().parents[1]
LOGO = ROOT / "brand/logo"
SOURCES = {
    "logo-full": "MHHC_Logo_Black_Transparent.png",
    "logo-horizontal": "Revised_MHHC_Banner_Black.png",
    "mark": "MHHC_Logo_Asset.png",
}
BACKGROUNDS = {"white": "#ffffff", "black": "#000000", "ink": "#101010", "paper": "#f4f4f4"}


def render(svg, width):
    return Image.open(io.BytesIO(svg_to_bytes(svg_string=svg, width=width, skip_system_fonts=True)))


def trace(name):
    image = Image.open(ROOT / "assets/MHHC_Standard" / SOURCES[name])
    width, height = image.size
    bitmap = io.BytesIO()
    image.getchannel("A").point(lambda a: 0 if a >= 128 else 255, "1").save(bitmap, "PPM")
    raw = subprocess.check_output(
        ["potrace", "-s", "-t", "2", "-O", "0.25", "-o", "-", "-"], input=bitmap.getvalue()
    )
    optimized = subprocess.check_output(["svgo", "-i", "-", "-o", "-", "-p", "5"], input=raw)
    xml = ET.fromstring(optimized)
    paths = "".join(f'<path d="{path.attrib["d"]}"/>' for path in xml)
    if not paths or any(set(p.attrib) != {"d"} for p in xml):
        raise ValueError("SVGO did not flatten the paths")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}"><g fill="#000000">{paths}</g></svg>\n'
    )


def export(trace_sources=False):
    for folder in ("src", "png", "jpg", "webp", "svg", "pdf", "m0dul0"):
        (LOGO / folder).mkdir(exist_ok=True)
    for name in SOURCES:
        src = LOGO / f"src/mhhc-{name}-black-on-transparent.svg"
        if trace_sources:
            src.write_text(trace(name))
        master = src.read_text()
        for ink, solid, base in [("black", "white", "paper"), ("white", "black", "ink")]:
            prefix = f"mhhc-{name}-{ink}-on-"
            artwork = master.replace("#000000", BACKGROUNDS[ink])
            if ink == "white":
                (LOGO / f"src/{prefix}transparent.svg").write_text(artwork)
            for bg in ("transparent", solid):
                svg = artwork
                if bg == solid:
                    rect = f'<rect width="100%" height="100%" fill="{BACKGROUNDS[bg]}"/>'
                    svg = svg.replace("<g ", rect + "<g ")
                source = LOGO / f"svg/{prefix}{bg}.svg"
                source.write_text(svg)
                pdf = LOGO / f"pdf/{prefix}{bg}.pdf"
                subprocess.run(
                    ["inkscape", source, f"--export-filename={pdf}"],
                    check=True,
                    env={**os.environ, "SOURCE_DATE_EPOCH": "1767225600"},
                )
            for width in (256, 512, 1024, 2048, 4096):
                img = render(artwork, width)
                stem = f"{prefix}transparent-{width}w"
                img.save(LOGO / f"png/{stem}.png")
                if width == 2048:
                    img.save(LOGO / f"webp/{stem}.webp", lossless=True)
                    for bg in (solid, base):
                        rgb = Image.new("RGB", img.size, BACKGROUNDS[bg])
                        rgb.paste(img, mask=img.getchannel("A"))
                        rgb.save(LOGO / f"png/{prefix}{bg}-2048w.png")
                        rgb.save(LOGO / f"jpg/{prefix}{bg}-2048w.jpg", quality=96)
    for suffix, ink in [("", "black"), ("-White", "white")]:
        shutil.copyfile(
            ROOT / f"assets/M0DUL0_Standard/M0DUL0-Logo{suffix}-Transparent.png",
            LOGO / f"m0dul0/mhhc-m0dul0-{ink}-on-transparent-300w.png",
        )
    favicon = LOGO / "favicon"
    svg = (favicon / "mhhc-favicon.svg").read_text()
    for width in (180, 192, 512):
        render(svg, width).save(favicon / f"mhhc-favicon-{width}w.png")
    render(svg, 64).save(favicon / "mhhc-favicon.ico", sizes=[(n, n) for n in (16, 32, 48, 64)])
    outputs = sorted(
        f
        for d in ("src", "png", "svg", "webp", "pdf", "jpg", "favicon", "m0dul0")
        for f in (LOGO / d).iterdir()
    )
    (LOGO / "exports.sha256").write_text(
        "".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(LOGO)}\n" for f in outputs)
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", action="store_true")
    export(parser.parse_args().trace)
