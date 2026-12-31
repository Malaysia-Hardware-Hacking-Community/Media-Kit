"""Render editable type specimens with the bundled static faces."""

import json
from pathlib import Path
from xml.etree import ElementTree as ET

import resvg_py
from fontTools.ttLib import TTFont

TYPE = Path(__file__).resolve().parents[1] / "brand/typography"
FONTS = TYPE / "fonts"
SPEC = json.loads((TYPE / "typography.json").read_text())
SAMPLES = {
    "en": (
        206,
        315,
        40,
        [
            "We want anyone in Malaysia to be able to hack hardware.",
            "Take something apart, trace how it works, change it and",
            "show someone else what you learned.",
        ],
    ),
    "ms": (
        158,
        302,
        42,
        [
            "Sesiapa pun boleh mencuba.",
            "Buka, kaji dan ubah suai perkakasan.",
            "Kongsi apa yang anda pelajari.",
        ],
    ),
    "zh": (
        204,
        338,
        42,
        [
            "我们希望在马来西亚，无论谁都能学会动手改装硬件。",
            "拆开一件东西，弄懂它怎样运作，试着改一改，",
            "再把发现教给别人。",
        ],
    ),
    "ta": (
        178,
        307,
        36,
        [
            "மலேசியாவில் யாரும் வன்பொருளை மாற்றக் கற்கலாம்.",
            "பிரித்துப் பாருங்கள். மாற்றிச் சோதித்து,",
            "கற்றதைப் பகிருங்கள்.",
        ],
    ),
}


def specimen(number, code, locale, faces):
    brand = SPEC["roles"]["brand"]["family"]
    mono = SPEC["roles"]["mono"]["family"]
    family, weight = locale["family"], locale["displayWeight"]
    title_size, baseline, size, lines = SAMPLES[code]
    svg = ET.Element(
        "svg",
        xmlns="http://www.w3.org/2000/svg",
        viewBox="0 0 1600 1080",
        width="1600",
        height="1080",
        lang=code,
    )
    ET.SubElement(svg, "title").text = f"MHHC typography / {locale['name']}"
    ET.SubElement(svg, "rect", width="1600", height="1080", fill="#f4f4f4")
    ET.SubElement(svg, "rect", y="880", width="1600", height="200", fill="#101010")
    ET.SubElement(svg, "path", d="M64 115H1536 M64 404H1536 M64 591H1536", stroke="#aaaaaa")

    def text(x, y, sample, font=mono, px=22, w=400, fill="#101010", tracking=0):
        missing = set(map(ord, sample)) - faces[font, w]
        if missing:
            raise ValueError(f"{font} {w} lacks {missing} in {sample}")
        ET.SubElement(
            svg,
            "text",
            {
                "x": str(x),
                "y": str(y),
                "fill": fill,
                "font-family": font,
                "font-size": str(px),
                "font-weight": str(w),
                "letter-spacing": str(round(tracking * px, 3)),
            },
        ).text = sample

    text(64, 76, "MHHC", brand, 38)
    text(410, 74, "TYPE SPECIMEN")
    text(1280, 74, code.upper())
    text(1458, 74, f"0{number}/04")
    for y, role, face, w in (
        (188, "DISPLAY", family, weight),
        (466, "BRAND", brand, 400),
        (658, "TEXT", family, 400),
        (954, "MONO", mono, 400),
    ):
        text(64, y, role, fill="#ececec" if y > 880 else "#101010")
        text(64, y + 50, f"{face} / {w}", "Archivo", 26, fill="#bcbcbc" if y > 880 else "#444444")
    text(410, baseline, locale["name"], family, title_size, weight, tracking=locale["trackingEm"])
    text(410, 526, "MHHC®", brand, 72)
    text(935, 526, "M0DUL0", brand, 72)
    for i, line in enumerate(lines):
        text(410, round(665 + i * size * locale["bodyLineHeight"]), line, family, size)
    for x, sample in [(410, "0123456789"), (860, "0xFF"), (1090, "5 V"), (1290, "100 mA")]:
        text(x, 1002, sample, mono, 50, fill="#ececec")
    ET.indent(svg)
    return ET.tostring(svg, encoding="unicode") + "\n"


def main():
    paths = sorted((FONTS / "static").glob("*/*.ttf")) + [FONTS / "michroma/Michroma-Regular.ttf"]
    faces = {}
    for path in paths:
        with TTFont(path) as font:
            faces[font["name"].getBestFamilyName(), font["OS/2"].usWeightClass] = set(font.getBestCmap())
    folder = TYPE / "specimens"
    folder.mkdir(exist_ok=True)
    for i, (code, locale) in enumerate(SPEC["locales"].items(), 1):
        source = specimen(i, code, locale, faces)
        (folder / f"{code}.svg").write_text(source)
        png = resvg_py.svg_to_bytes(
            svg_string=source, skip_system_fonts=True, font_files=[str(p) for p in paths]
        )
        (folder / f"{code}.png").write_bytes(png)


if __name__ == "__main__":
    main()
