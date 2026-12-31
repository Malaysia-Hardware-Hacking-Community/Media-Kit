"""Shared live SVG layers and print exports. All print coordinates are millimetres."""

import base64
import json
import os
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

import pikepdf
import pymupdf
from lxml import etree as ET

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "brand/typography/fonts"
TYPE = json.loads((ROOT / "brand/typography/typography.json").read_text())
LOCALES = TYPE["locales"]
TOKENS = json.loads((ROOT / "brand/color/tokens.json").read_text())
THEMES = {"black-on-paper": "light", "white-on-ink": "dark", "black-on-white": "light"}
LINK = "linktr.ee/myhardwarehacking"


class Page:
    def __init__(self, w, h, theme, title, unit="mm"):
        self.w, self.h = w, h
        self.colors = {k: v["$value"]["hex"] for k, v in TOKENS[THEMES[theme]].items()}
        self.ink = theme.split("-")[0]
        if theme == "black-on-white":
            self.colors["paper"] = "#ffffff"
        self.parts = [
            (
                '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
                'xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
                'xmlns:sodipodi="http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd" '
                f'width="{w}{unit}" height="{h}{unit}" viewBox="0 0 {w} {h}">'
            ),
            f"<title>{escape(title)}</title>",
            f'<rect id="background" width="{w}" height="{h}" fill="{self.colors["paper"]}"/>',
        ]
        self.lang = "en"

    def guides(self, trim, safe, stand=0):
        for name, offset in [
            ("bleed", 0 if trim else 3),
            ("trim", trim),
            ("safe", safe),
            *([("stand-overlap", 0)] if stand else []),
        ]:
            y = self.h - stand if name == "stand-overlap" else offset
            height = self.h - y - (stand if name == "safe" and stand else offset)
            self.parts.append(
                f'<g id="guide-{name}" inkscape:groupmode="layer" inkscape:label="PROPOSED / {name}" '
                'sodipodi:insensitive="true" style="display:none">'
                f'<rect x="{offset}" y="{y}" width="{self.w - 2 * offset}" height="{height}" '
                f'fill="none" stroke="{self.colors["dim"]}" stroke-width="0.4" stroke-dasharray="3 2"/></g>'
            )

    def logo(self, kind, x, y, width, name="logo"):
        file = ROOT / f"brand/logo/svg/mhhc-{kind}-{self.ink}-on-transparent.svg"
        svg = file.read_text()
        body = svg[svg.index("<g ") : svg.index("</svg>")]
        scale = width / (2048 if kind == "logo-full" else 2000)
        self.parts.append(
            f'<g id="{name}" data-master="{file.name}" '
            f'transform="translate({x} {y}) scale({scale})">{body}</g>'
        )

    def qr(self, x, y, size):
        data = base64.b64encode((ROOT / "assets/malaysiahardwarehacking.png").read_bytes()).decode()
        border = size * 0.10
        self.parts.append(
            f'<g id="qr" transform="translate({x} {y})"><title>MHHC / {LINK}</title>'
            f'<rect x="{-border}" y="{-border}" width="{size * 1.2}" height="{size * 1.2}" fill="#ffffff"/>'
            f'<image width="{size}" height="{size}" xlink:href="data:image/png;base64,{data}"/></g>'
        )

    def rule(self, x, y, length, thickness):
        self.parts.append(
            f'<path d="M{x} {y}h{length}" stroke="{self.colors["rule"]}" '
            f'stroke-width="{thickness}" fill="none"/>'
        )

    def languages(self, layout):
        for self.lang, spec in LOCALES.items():
            display = "inline" if self.lang == "en" else "none"
            self.parts.append(
                f'<g id="locale-{self.lang}" xml:lang="{self.lang}" inkscape:groupmode="layer" '
                f'inkscape:label="{spec["name"]}" style="display:{display}">'
            )
            layout()
            self.parts.append("</g>")
        self.lang = "en"

    def text(self, name, x, y, value, size, role="body", color="ink", anchor="start"):
        loc = LOCALES[self.lang]
        family = loc["stack"]
        weight, spacing = 400, 0
        stroke = ""
        if role == "canva":
            treatment = TYPE["roles"]["canva"]
            family = treatment["family"]
            spacing = treatment["trackingEm"] * size
            stroke = (
                f' stroke="{self.colors[color]}" stroke-width="{treatment["strokeEm"] * size}"'
                ' stroke-linejoin="miter" stroke-miterlimit="3"'
            )
        elif role == "display":
            weight, spacing = loc["displayWeight"], loc["trackingEm"] * size
        elif role == "heading":
            weight, spacing = 550, -0.026 * size
        elif role in ("native", "native-display"):
            # Selecting Noto directly keeps the display weight when a line mixes scripts.
            family = loc["family"]
            if role == "native-display":
                weight = loc["displayWeight"]
                if self.lang != "ta":
                    spacing = loc["trackingEm"] * size
        elif role == "mono":
            family = "Martian Mono, monospace"
        elif role == "brand":
            family = "Michroma, Archivo, sans-serif"
        if self.lang != "en":
            name += "-" + self.lang
            if value.startswith("["):
                value = "[" + self.lang.upper() + " " + value[1:]
        self.parts.append(
            f'<text id="{name}" inkscape:label="{name}" x="{x}" y="{y}" font-size="{size}" '
            f'font-family={quoteattr(family)} font-weight="{weight}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}" fill="{self.colors[color]}"{stroke}>{escape(value)}</text>'
        )

    def save(self, path):
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text("\n".join(self.parts + ["</svg>", ""]))


def export_print(folder, dpi=96, sources=None):
    for sub in ("pdf", "outlined", "previews"):
        (folder / sub).mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        config = Path(tmp) / "fonts.conf"
        config.write_text(
            f"<fontconfig><dir>{escape(str(FONT / 'static'))}</dir>"
            f"<dir>{escape(str(FONT / 'michroma'))}</dir>"
            f"<cachedir>{escape(tmp)}/cache</cachedir></fontconfig>"
        )
        # Parallel exports must not connect to a shared Inkscape desktop session.
        env = dict(
            os.environ,
            DBUS_SESSION_BUS_ADDRESS="unix:path=/nonexistent",
            FONTCONFIG_FILE=str(config),
            SOURCE_DATE_EPOCH="1767225600",
            TZ="UTC",
        )

        def convert(source):
            xml = ET.parse(source, ET.XMLParser(resolve_entities=False, no_network=True))
            trim = xml.find('.//*[@id="guide-trim"]/{*}rect')
            if trim is None:
                raise ValueError(f"{source.name}: missing trim guide")
            inset = float(trim.get("x")) * 72 / 25.4
            for guide in xml.xpath('//*[starts-with(@id,"guide-")]'):
                guide.getparent().remove(guide)
            local = Path(tmp) / source.name
            xml.write(local, encoding="utf-8")
            for sub in ("pdf", "outlined"):
                dest = Path(tmp) / f"{source.stem}-{sub}.pdf"
                flags = ["--export-text-to-path"] if sub == "outlined" else []
                result = subprocess.run(
                    [
                        "inkscape",
                        local,
                        f"--export-filename={dest}",
                        *flags,
                    ],
                    check=False,
                    capture_output=True,
                    env=env,
                    text=True,
                )
                if result.returncode or not dest.exists():
                    raise RuntimeError(f"{source.name}: {result.stderr}")
                if inset:
                    with pikepdf.open(dest, allow_overwriting_input=True) as pdf:
                        page = pdf.pages[0]
                        w, h = map(float, page.mediabox[2:])
                        page.trimbox = [inset, inset, w - inset, h - inset]
                        page.bleedbox = page.mediabox
                        pdf.save(dest, deterministic_id=True)
            return source.stem

        if sources is None:
            sources = sorted((folder / "src").glob("*.svg"))
        with ThreadPoolExecutor(max_workers=3) as pool:
            for stem in pool.map(convert, sources):
                for sub in ("pdf", "outlined"):
                    file = Path(tmp) / f"{stem}-{sub}.pdf"
                    with pymupdf.open(file) as doc:
                        if len(doc) != 1:
                            raise ValueError(f"{stem}: expected a single page")
                        if sub == "pdf":
                            doc[0].get_pixmap(dpi=dpi).save(Path(tmp) / f"{stem}.png")
                for sub in ("pdf", "outlined"):
                    (Path(tmp) / f"{stem}-{sub}.pdf").replace(folder / sub / f"{stem}.pdf")
                (Path(tmp) / f"{stem}.png").replace(folder / "previews" / f"{stem}.png")


def locale_png(source, code, width):
    from resvg_py import svg_to_bytes

    doc = ET.parse(source, ET.XMLParser(resolve_entities=False, no_network=True))
    for group in doc.xpath('//*[starts-with(@id,"locale-")]'):
        if group.get("id") != f"locale-{code}":
            group.getparent().remove(group)
        else:
            group.set("style", "display:inline")
    fonts = sorted((FONT / "static").glob("*/*.ttf")) + [FONT / "michroma/Michroma-Regular.ttf"]
    return svg_to_bytes(
        svg_string=ET.tostring(doc, encoding="unicode"),
        width=width,
        dpi=96,
        font_files=list(map(str, fonts)),
        skip_system_fonts=True,
    )
