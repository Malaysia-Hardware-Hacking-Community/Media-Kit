"""Export the MHHC Stories in reading order. Use --build to restore their editable art."""

import argparse
from typing import NamedTuple
from xml.sax.saxutils import escape

from build_posts import INK, PAPER, POSTS, canvas, export_pngs, lines, linked_pdf, still
from export_designs import URL
from story_copy import COPY

OUT = POSTS / "website/stories"
MOUSE = "/resources/repair/salvage/mice-keyboards/"
BUILD = "/resources/builds/#rotary-encoder-input"


class Scene(NamedTuple):
    name: str
    x: int
    y: int
    leading: int
    path: str


SCENES = (
    Scene("up-or-down", 57, 570, 156, MOUSE),
    Scene("encoder", 58, 539, 126, MOUSE),
    Scene("signals", 71, 574, 0, BUILD),
    Scene("volume", 64, 548, 0, BUILD),
    Scene("sandbox", 64, 536, 0, "/sandbox/#build-rotary-encoder-input"),
    Scene("community", 59, 529, 0, "/"),
)


def frame(n, title, theme):
    p = canvas(title, theme, "story")
    p.logo("logo-horizontal", 57, 217, 560)
    p.text("series", 1016, 318, f"{n:02} / {len(SCENES):02}", 34, "mono", anchor="end")
    gap = 14
    step = (952 + gap) // len(SCENES)
    for i in range(len(SCENES)):
        color = p.colors["ink" if i < n else "rule"]
        p.parts.append(f'<path d="M{64 + i * step} 389h{step - gap}" stroke="{color}" stroke-width="6"/>')
    p.rule(64, 1550, 952, 2)
    p.text("website", 64, 1622, URL, 32, "mono")
    return p


def art(p, name, x, y, width, height):
    drawing = (OUT / f"artwork/{name}.svg").read_text()
    drawing = drawing.replace("<svg ", f'<svg x="{x}" y="{y}" width="{width}" height="{height}" ', 1)
    if p.ink == "white":
        drawing = drawing.replace("#101010", p.colors["ink"])
    if name == "mouse" and p.lang != "en":
        description = {
            "ms": "Tetikus dengan roda tatal di antara anak panah ke atas dan ke bawah",
            "zh": "带滚轮的鼠标，两侧的箭头分别指向上方和下方",
            "ta": "மேல், கீழ் அம்புகளுக்கு இடையே உருள் சக்கரமுள்ள சுட்டி",
        }
        drawing = (
            drawing.split("<title>")[0]
            + f"<title>{escape(description[p.lang])}</title>"
            + drawing.split("</title>")[1]
        )
    p.parts.append(drawing.replace("#ffffff", p.colors["paper"]))


def label(p, name, x, y, text, size, anchor="start"):
    role = "native-display" if p.lang in ("zh", "ta") else "mono"
    p.text(name, x, y, text, size, role, anchor=anchor)


def wheel(p):
    # Balance the longer Tamil label against the shorter wheel label.
    shift = 17 if p.lang == "ta" else 0
    art(p, "wheel", 177 - shift, 694, 726, 674)
    wheel_name, encoder, size = {
        "en": ("WHEEL", "ENCODER", 36),
        "ms": ("RODA", "PENGEKOD", 31),
        "zh": ("滚轮", "编码器", 40),
        "ta": ("சக்கரம்", "குறியாக்கி", 31),
    }[p.lang]
    label(p, "wheel-label", 64, 907, wheel_name, size)
    label(p, "encoder-label", 1016, 1192, encoder, size, "end")
    p.parts.append(
        f'<path fill="none" stroke="#101010" stroke-width="4" d="M64 933h{113 - shift}l71 71M{834 - shift} 1070l63 63h{119 + shift}"/>'
    )


def build(lang, folder, suffix):
    native = lang in ("zh", "ta")
    for n, (scene, copy) in enumerate(zip(SCENES, COPY[lang], strict=True), 1):
        theme = INK if n % 2 else PAPER
        title = copy.title or copy.headline.replace("\n", "" if lang == "zh" else " ")
        p = frame(n, title, theme)
        p.lang = lang
        if lang != "en":
            p.parts.append(f'<g id="locale-{lang}" xml:lang="{lang}">')
        x, y, leading = scene.x, scene.y, scene.leading
        if lang == "ms" and n == 1:
            x, y, leading = 70, 587, 119
        if native:
            x = 60
        if lang == "ta":
            # Leave room for the marks below the Tamil baseline.
            y -= 16
            if n == 2:
                leading = 142
        role = "native-display" if native else "canva"
        if leading:
            lines(p, "headline", x, y, copy.headline.splitlines(), copy.size, leading, role)
        else:
            p.text("headline", x, y, copy.headline, copy.size, role)

        match scene.name:
            case "up-or-down":
                art(p, "mouse", 65, 767, 950, 590)
            case "encoder":
                wheel(p)
            case "signals":
                signals(p)
            case "volume":
                art(p, "dial", 43, 666, 983, 688)
                volume(p)
            case "sandbox":
                still(p, "workbench" + suffix, 64, 599, 952)
            case "community":
                still(p, "booth" + suffix, 64, 579, 952)

        lines(
            p,
            "caption",
            64,
            1421,
            copy.caption.splitlines(),
            copy.caption_size,
            69,
            "native" if native else "heading",
        )
        last = n == len(SCENES)
        label(p, "topic", 1016 if last else 942, 1621, copy.cue, 32 if native else 28, "end")
        if not last:
            p.parts.append(
                f'<path stroke="{p.colors["ink"]}" stroke-width="5" fill="none" d="M966 1609h46m-18-18 18 18-18 18"/>'
            )
        if lang != "en":
            p.parts.append("</g>")
        p.save(folder / f"src/{n:02}-{scene.name}-{theme}{suffix}.svg")


def signals(p):
    for i, (lead, y) in enumerate((("A", 691), ("B", 1063))):
        first = {"en": "{} FIRST", "ms": "{} DAHULU", "zh": "{} 先上升", "ta": "முதலில் {}"}
        label(p, f"lead-{i}", 64, y, first[p.lang].format(lead), 38)
        p.rule(315, y - 15, 701, 2)
        for j, channel in enumerate("AB"):
            low = y + 121 + 125 * j
            start = 261 if channel == lead else 361
            p.text(f"channel-{i}-{channel}", 64, low - 16, channel, 54, "mono")
            p.parts.append(
                f'<path stroke="{p.colors["ink"]}" stroke-width="10" fill="none" '
                f'd="M151 {low}H{start}v-70h200v70h200v-70h200v70H1016"/>'
            )
        p.parts.append(
            f'<path stroke="{p.colors["dim"]}" stroke-dasharray="6 10" stroke-width="3" '
            f'd="M261 {y + 33}v240M361 {y + 33}v240"/>'
            f'<circle cx="261" cy="{y + 51 + 125 * i}" r="18" fill="{p.colors["ink"]}"/>'
        )


def volume(p):
    p.parts.append(
        '<g id="volume" transform="translate(0 -35)" fill="#101010"><path d="M647 715h31l49-40v140l-49-40h-31Z"/>'
        '<path fill="none" stroke="#101010" stroke-width="12" stroke-linecap="round" '
        'd="M758 712q30 33 0 66M788 686q57 59 0 118M819 660q82 85 0 170"/></g>'
    )


def export(lang, rebuild):
    folder = OUT if lang == "en" else OUT / lang
    suffix = "" if lang == "en" else "-" + lang
    home = "https://" + URL + ("" if lang == "en" else "/" + lang)
    if rebuild:
        build(lang, folder, suffix)
    bundle = "up-or-down-mhhc-stories" + suffix
    export_pngs(folder, bundle + ".zip", lang)
    title = (
        "Up or down?"
        if lang == "en"
        else COPY[lang][0].headline.replace("\n", "" if lang == "zh" else " ")
    )
    linked_pdf(
        folder / (bundle + ".pdf"), "MHHC / " + title, 1440, [home + scene.path for scene in SCENES]
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Restore original SVGs before export")
    rebuild = parser.parse_args().build
    for lang in COPY:
        export(lang, rebuild)
