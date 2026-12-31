"""Lay out the handbook from the Markdown and draw the labelled misuse examples."""

import re
from base64 import b64encode

import markdown
from artwork import FONT, ROOT, Page
from resvg_py import svg_to_bytes
from weasyprint import HTML

GUIDE = ROOT / "guidelines"


def examples():
    panel = Page(1440, 900, "black-on-paper", "Incorrect logo treatments", "px")
    master = (ROOT / "brand/logo/src/mhhc-logo-full-black-on-transparent.svg").read_text()
    body = master[master.index("<g ") : master.index("</svg>")]
    for i, label in enumerate(
        (
            "Stretch",
            "Rotate",
            "Recolour",
            "Add effects",
            "Rearrange",
            "Remove ®",
            "Lose contrast",
            "Redraw",
        )
    ):
        x, y = 360 * (i % 4), 450 * (i // 4)
        panel.parts.append(f'<g transform="translate({x + 28} {y + 10})">')
        panel.parts.append('<rect width="304" height="304" fill="#ffffff"/>')
        shape = body
        if i == 0:
            shape = f'<g transform="translate(0 360) scale(1 .65)">{body}</g>'
        elif i == 1:
            shape = f'<g transform="rotate(-20 1024 1024)">{body}</g>'
        elif i == 2:
            shape = body.replace("#000000", "#aaaaaa")
        elif i == 3:
            shape = f'<g transform="translate(45 45)">{body.replace("#000000", "#aaaaaa")}</g>{body}'
        elif i == 4:
            shape = (
                f'<g transform="translate(0 305)">{body}</g>'
                '<rect y="1875" width="2048" height="330" fill="#ffffff"/>'
                '<clipPath id="type-only"><rect y="1550" width="2048" height="400"/></clipPath>'
                f'<g transform="translate(0 -1510)" clip-path="url(#type-only)">{body}</g>'
            )
        elif i == 5:
            shape += '<rect x="1750" y="1570" width="230" height="310" fill="#ffffff"/>'
        elif i == 6:
            shape = (
                "".join(
                    f'<rect y="{n}" width="2048" height="64" fill="#444444"/>'
                    for n in range(0, 2048, 115)
                )
                + body
            )
        else:
            shape += (
                '<rect x="715" y="165" width="610" height="1240" fill="#ffffff"/>'
                '<path d="M1020 130V1480" stroke="#000000" stroke-width="80"/>'
            )
        panel.parts.append(f'<g transform="translate(12 12) scale(.135)">{shape}</g>')
        panel.text(f"warning-{i}", 0, 350, "DON’T", 23, "mono", "dim")
        panel.text(f"example-{i}", 0, 399, label, 37, "heading")
        panel.parts.append("</g>")
    source = GUIDE / "img/donts.svg"
    panel.save(source)
    source.with_suffix(".png").write_bytes(
        svg_to_bytes(
            svg_path=str(source),
            skip_system_fonts=True,
            font_files=sorted(map(str, (FONT / "static").rglob("*.ttf"))),
        )
    )


def handbook():
    source = (GUIDE / "brand-guidelines.md").read_text()
    html = markdown.markdown(source, extensions=["tables"])
    html = re.sub(r'href="(?!https:)[^"]+"', 'class="local"', html)

    def embed_image(match):
        file = (GUIDE / match[1]).resolve()
        if not file.is_relative_to(ROOT):
            raise ValueError("Image outside the kit")
        mime = {".svg": "svg+xml", ".png": "png"}[file.suffix]
        return f'src="data:image/{mime};base64,{b64encode(file.read_bytes()).decode()}"'

    html = re.sub(r'src="([^"]+)"', embed_image, html)
    faces = ""
    for name, weight, path in (
        ("Archivo", 400, "static/archivo/Archivo-400.ttf"),
        ("Archivo", 600, "static/archivo/Archivo-610.ttf"),
        ("Archivo", 700, "static/archivo/Archivo-700.ttf"),
        ("Michroma", 400, "michroma/Michroma-Regular.ttf"),
        ("Martian Mono", 400, "static/martian-mono/MartianMono-400.ttf"),
        ("Noto Sans SC", 400, "static/noto-sans-sc/NotoSansSC-400.ttf"),
        ("Noto Sans Tamil", 400, "static/noto-sans-tamil/NotoSansTamil-400.ttf"),
    ):
        faces += (
            f'@font-face{{font-family:"{name}";font-weight:{weight};src:url("{(FONT / path).as_uri()}")}}'
        )
    css = """
    @page { size: A4; margin: 24mm 18mm 22mm; background:#f4f4f4;
      @top-left {content:"MHHC"; font: 12pt Michroma}
      @top-right {content:"MEDIA KIT   /   BRAND GUIDELINES"; font: 8pt "Martian Mono"}
      @bottom-left {content:"myhardwarehacking.org"; font: 8pt "Martian Mono"}
      @bottom-right {content:counter(page,decimal-leading-zero); font: 8pt "Martian Mono"} }
    @page:first {background:#101010; color:#ececec}
    body { margin:0; color:#101010; font:11.3pt/1.45 Archivo,"Noto Sans SC","Noto Sans Tamil" }
    h1,h2 {border-top:1pt solid #aaa; margin:0 0 8mm; padding-top:6mm; font:600 32pt/1 Archivo;
           letter-spacing:-.035em}
    h1 {font-size:52pt; color:#ececec; border-color:#787878}
    h1 ~ p { color:#ececec; font-size:15pt }
    h2 {break-before:page}
    h2 ~ p {color:#101010; font-size:11.3pt}
    h3 {font:600 17pt/1.1 Archivo; margin:7mm 0 2mm; letter-spacing:-.02em}
    p,ul,ol {margin:0 0 4mm} li {margin-bottom:1.8mm}
    a {color:inherit; text-underline-offset:2pt} code {font:8pt "Martian Mono"; overflow-wrap:anywhere}
    table {border-collapse:collapse;width:100%;font:9pt/1.25 Archivo,"Noto Sans SC","Noto Sans Tamil";margin:4mm 0}
    th,td {padding:2.4mm 1.3mm; text-align:left; border-bottom:.55pt solid #aaa}
    th {background:#e6e6e6} img {display:block; width:100%;margin:4mm auto}
    img[alt="MHHC®"] {width:113mm; margin:8mm auto 12mm}
    img[alt="M0DUL0"] {width:48mm; margin:0}
    blockquote {font:600 16pt/1.15 Archivo;margin:8mm 0;padding:5mm;border-left:2pt solid #101010}
    """
    page = f'<html lang="en"><title>MHHC brand guidelines</title><style>{faces}{css}</style>{html}</html>'
    HTML(string=page, base_url=GUIDE.as_uri() + "/").write_pdf(GUIDE / "brand-guidelines.pdf")


if __name__ == "__main__":
    examples()
    handbook()
