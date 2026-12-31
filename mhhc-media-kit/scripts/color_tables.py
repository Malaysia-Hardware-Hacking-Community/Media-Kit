"""Derive colour references and swatches from the DTCG tokens."""

import csv
import json
from pathlib import Path

from resvg_py import svg_to_bytes

BRAND = Path(__file__).resolve().parents[1] / "brand"
COLOR = BRAND / "color"
METHOD = (
    "CMYK uses naive conversion, not colour-managed. For these greys, C, M and Y are zero. "
    "K equals 100 × (1 − R/255). Screen RGB cannot guarantee printed colour. "
    "Use K-only black artwork and ask the printer for an ICC profile and proof. "
    "Use rich black on large areas only with a printer recipe. MISSING – decision needed."
)


def build():
    tokens = json.loads((COLOR / "tokens.json").read_text())
    palette = []
    css = {"light": [], "dark": []}
    lum = {}
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1460" viewBox="0 0 1200 1460">',
        '<rect width="1200" height="1460" fill="#f4f4f4"/>',
    ]
    fonts = BRAND / "typography/fonts/static"
    mono = "Martian Mono" if fonts.exists() else "monospace"
    sans = "Archivo" if fonts.exists() else "sans-serif"

    def label(x, y, text, size=20, face=mono, weight=400):
        svg.append(
            f'<text x="{x}" y="{y}" font-family="{face}" font-weight="{weight}" '
            f'font-size="{size}" fill="#101010">{text}</text>'
        )

    label(60, 98, "Colour reference", 64, sans, 610)
    label(939, 92, "MHHC  /  01")
    for x, text in zip((60, 293, 590, 765, 955), ("SAMPLE", "TOKEN", "HEX", "RGB", "CMYK %")):
        label(x, 163, text, 17)
    for group, values in tokens.items():
        for key, token in values.items():
            name = f"{group}.{key}"
            hexval = token["$value"]["hex"]
            prefix = "" if group in css else group + "-"
            css["dark" if group == "dark" else "light"].append(f"  --mhhc-{prefix}{key}: {hexval};")
            v = int(hexval[1:3], 16)
            c = v / 255
            lum[name] = c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
            rgb = f"{v} {v} {v}"
            cmyk = f"0 0 0 {100 * (1 - c):.1f}"
            y = 184 + 79 * len(palette)
            palette.append([name, hexval, rgb, f"0° 0% {100 * c:.1f}%", f"{lum[name]:.6f}", cmyk])
            svg += [
                f'<path d="M60 {y}h1080" stroke="#aaaaaa"/>',
                f'<rect x="60" y="{y + 10}" width="196" height="59" fill="{hexval}" stroke="#aaaaaa"/>',
            ]
            label(293, y + 48, name, 26, sans, 550)
            for x, val in zip((590, 765, 955), (hexval, rgb, cmyk)):
                label(x, y + 47, val, 18)
    label(60, 1417, "sRGB   /   CMYK estimates use K only. Request a print proof.", 17)
    svg.append("</svg>")
    source = "\n".join(svg) + "\n"
    (COLOR / "palette-swatches.svg").write_text(source)
    (COLOR / "palette-swatches.png").write_bytes(
        svg_to_bytes(
            svg_string=source,
            font_files=sorted(map(str, fonts.rglob("*.ttf"))),
            skip_system_fonts=fonts.exists(),
            sans_serif_family="DejaVu Sans",
            monospace_family="DejaVu Sans",
        )
    )
    (COLOR / "tokens.css").write_text(
        ":root {\n" + "\n".join(css["light"]) + "\n}\n.mhhc-dark {\n" + "\n".join(css["dark"]) + "\n}\n"
    )
    head = ["Token", "Hex", "RGB", "HSL", "Luminance", "CMYK %"]
    with (COLOR / "palette.csv").open("w", newline="") as out:
        csv.writer(out, lineterminator="\n").writerows(
            [head + ["Method"]] + [row + ["naive conversion, not colour-managed"] for row in palette]
        )
    table = "\n".join("| " + " | ".join(row) + " |" for row in [head, ["---"] * 6] + palette)
    (COLOR / "palette.md").write_text(
        "# Monochrome palette\n\n"
        + METHOD
        + "\n\n"
        + table
        + "\n\nThe original globe contains translucent greys. Its solid colourways use logo black or white. "
        "Observed website colours are reference values only. No accent is defined.\n"
    )
    lines = [
        "# WCAG 2 contrast",
        "",
        (
            "Linearise each sRGB component, then use (lighter luminance + 0.05) / (darker luminance + 0.05). "
            "Ratios use unrounded luminance. Both rule colours are decorative lines only, not text."
        ),
        "",
        "| Foreground | Background | Ratio | AA normal text (≥ 4.5) | AA large text (≥ 3.0) | Non-text UI (≥ 3.0) |",
        "|---|---|---|---|---|---|",
    ]
    for fg, a in lum.items():
        for bg, b in lum.items():
            ratio = (max(a, b) + 0.05) / (min(a, b) + 0.05)
            ratings = " | ".join("Pass" if ratio >= threshold else "Fail" for threshold in (4.5, 3, 3))
            lines.append(f"| {fg} | {bg} | {ratio:.2f} | {ratings} |")
    (COLOR / "contrast.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    build()
