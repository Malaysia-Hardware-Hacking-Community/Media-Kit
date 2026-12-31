"""Render the native canvas and compare the silhouettes, including internal gaps."""

from export_logos import LOGO, ROOT, SOURCES, render
from PIL import Image, ImageChops, ImageStat

SIZES = {"logo-full": (140, 256, 45), "logo-horizontal": (40, 560, 90), "mark": (94, 192, 34)}


def compare(name, filename):
    src = Image.open(ROOT / "assets/MHHC_Standard" / filename).getchannel("A")
    svg = (LOGO / f"src/mhhc-{name}-black-on-transparent.svg").read_text()
    dst = render(svg, src.width).getchannel("A")
    if src.size != dst.size:
        raise ValueError(name + " canvas mismatch")
    proofs = LOGO / "proofs"
    delta = ImageChops.difference(src, dst)
    delta.save(proofs / f"{name}-difference.png")
    ImageChops.invert(Image.blend(src, dst, 0.5)).save(proofs / f"{name}-overlay.png")
    masks = [i.point(lambda v: 255 if v >= 128 else 0) for i in (src, dst)]
    error = ImageStat.Stat(ImageChops.difference(*masks)).mean[0] / 255
    if error > 0.01:
        raise ValueError(f"{name} silhouette error {error:.3%} exceeds 1% of canvas")
    margin, pixels, mm = SIZES[name]
    for unit, width in [("screen", pixels), ("print", round(mm * 300 / 25.4))]:
        render(svg, width).save(proofs / f"{name}-{unit}.png", dpi=(300, 300))
    left, top, right, bottom = masks[0].getbbox()
    x, y = left - margin, top - margin
    w, h = right - left + 2 * margin, bottom - top + 2 * margin
    diagram = svg.replace(
        f'viewBox="0 0 {src.width} {src.height}"', f'viewBox="{x} {y} {w} {h}"'
    ).replace(
        "</svg>",
        f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" '
        f'fill="none" stroke="#444444" stroke-width="2" stroke-dasharray="12 8"/>'
        f'<rect x="{left}" y="{y}" width="{margin}" height="{margin}" fill="#aaaaaa"/></svg>',
    )
    (LOGO / f"clearspace/{name}.svg").write_text(diagram)
    return (
        f"| {name} | {filename} | {src.width} × {src.height} | {error:.3%} | "
        f"{1 - delta.histogram()[0] / (src.width * src.height):.3%} | "
        f"{ImageStat.Stat(delta).mean[0] / 255:.3%} |\n"
    )


if __name__ == "__main__":
    for folder in ("proofs", "clearspace"):
        (LOGO / folder).mkdir(exist_ok=True)
    results = "".join(compare(k, v) for k, v in SOURCES.items())
    (LOGO / "proofs/fidelity.md").write_text(
        """# Native-size fidelity

Compare the resvg alpha channel with the corrected PNG in assets/MHHC_Standard.
Silhouette differences count pixels that cross alpha 128, divided by the full canvas.
Any change includes antialiasing. Mean error is the average absolute alpha difference divided by 255.
The difference images show error as light pixels on black. Overlays average the silhouettes on white.

| Master | Reference | Pixels | Silhouette | Any change | Mean error |
|---|---|---|---|---|---|
"""
        + results
        + """
Potrace 1.16 traced the alpha mask. SVGO 4.1.0 flattened paths. The exports use solid ink in place of variable raster greys. White copies share the same paths.
See [visual review and sizes](../logo-usage-specs.md) for the verdict on these masters.
"""
    )
    print(results)
