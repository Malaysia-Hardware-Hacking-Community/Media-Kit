"""Export the seven MHHC Stories in reading order. Use --build to restore their editable art."""

import argparse
from zipfile import ZipFile, ZipInfo

from artwork import Page, locale_png
from build_posts import INK, PAPER, POSTS, lines, linked_pdf, save, still
from export_designs import URL, halftone

OUT = POSTS / "website/stories"
MOUSE = "/resources/repair/salvage/mice-keyboards/"
BUILD = "/resources/builds/#rotary-encoder-input"
LINKS = (
    MOUSE,
    MOUSE,
    BUILD,
    BUILD,
    "/sandbox/#build-rotary-encoder-input",
    "/",
    "/resources/repair/salvage/",
)


def frame(n, title, theme):
    p = Page(1080, 1920, theme, "MHHC / " + title, "px")
    p.parts.append('<g opacity="0.4">' if theme == INK else '<g opacity="0.19">')
    halftone(p, p.h)
    p.parts.append("</g>")
    p.logo("logo-horizontal", 57, 217, 560)
    p.text("series", 1016, 318, f"{n:02} / 07", 34, "mono", anchor="end")
    for i in range(7):
        color = p.colors["ink" if i < n else "rule"]
        p.parts.append(f'<path d="M{64 + i * 138} 389h124" stroke="{color}" stroke-width="6"/>')
    p.rule(64, 1550, 952, 2)
    p.text("website", 64, 1622, URL, 32, "mono")
    return p


def art(p, name, x, y, width, height):
    drawing = (OUT / f"artwork/{name}.svg").read_text()
    drawing = drawing.replace("<svg ", f'<svg x="{x}" y="{y}" width="{width}" height="{height}" ', 1)
    if p.ink == "white":
        drawing = drawing.replace("#101010", p.colors["ink"])
    p.parts.append(drawing.replace("#ffffff", p.colors["paper"]))


def cue(p, label):
    p.text("topic", 942, 1621, label, 28, "mono", anchor="end")
    p.parts.append(
        f'<path stroke="{p.colors["ink"]}" stroke-width="5" fill="none" d="M966 1609h46m-18-18 18 18-18 18"/>'
    )


def build():
    p = frame(1, "How does your mouse know which way you scroll?", INK)
    lines(p, "headline", 57, 570, ["UP OR", "DOWN?"], 150, 156, "canva")
    art(p, "mouse", 65, 767, 950, 590)
    lines(p, "caption", 64, 1421, ["How does your mouse know", "which way you scroll?"], 60, 69)
    cue(p, "LOOK INSIDE")
    save(p, OUT, "01-up-or-down")

    p = frame(2, "Meet the encoder", PAPER)
    lines(p, "headline", 58, 539, ["MEET THE", "ENCODER"], 118, 126, "canva")
    art(p, "wheel", 177, 694, 726, 674)
    p.text("wheel-label", 64, 907, "WHEEL", 36, "mono")
    p.text("encoder-label", 1016, 1192, "ENCODER", 36, "mono", anchor="end")
    p.parts.append(
        '<path fill="none" stroke="#101010" stroke-width="4" d="M64 933h113l71 71M834 1070l63 63h119"/>'
    )
    lines(
        p,
        "caption",
        64,
        1421,
        ["This wheel turns a tiny encoder.", "It sends two signals, A and B."],
        58,
        69,
    )
    cue(p, "FOLLOW THE SIGNALS")
    save(p, OUT, "02-encoder")

    p = frame(3, "Which signal rises first?", INK)
    p.text("headline", 71, 574, "A OR B?", 148, "canva")
    signals(p)
    lines(
        p,
        "caption",
        64,
        1421,
        ["Your mouse checks which rises first.", "Scroll back and the order flips."],
        54,
        69,
    )
    cue(p, "WHAT IF...")
    save(p, OUT, "03-signals")

    p = frame(4, "A volume knob", PAPER)
    p.text("headline", 64, 548, "TURN IT UP", 106, "canva")
    art(p, "dial", 43, 666, 983, 688)
    volume(p)
    lines(
        p,
        "caption",
        64,
        1421,
        ["Use an encoder as a volume knob.", "What else could you control?"],
        56,
        69,
    )
    cue(p, "TRY IT")
    save(p, OUT, "04-volume")

    p = frame(5, "Try the rotary encoder in the MHHC Sandbox", INK)
    p.text("headline", 64, 536, "TRY IT OUT", 106, "canva")
    still(p, "workbench", 64, 599, 952)
    lines(p, "caption", 64, 1421, ["Try MHHC’s encoder build online.", "No hardware needed."], 56, 69)
    cue(p, "MHHC SANDBOX")
    save(p, OUT, "05-sandbox")

    p = frame(6, "Malaysia Hardware Hacking Community", PAPER)
    p.text("headline", 59, 529, "MEET MHHC", 97, "canva")
    still(p, "worktable", 64, 579, 952)
    lines(
        p,
        "caption",
        64,
        1421,
        ["We’re the Malaysia Hardware Hacking", "Community. Ask us anything on Discord."],
        51,
        69,
    )
    cue(p, "YOU DECIDE")
    save(p, OUT, "06-community")

    p = frame(7, "Which device should we open next?", INK)
    p.text("headline", 70, 551, "YOU PICK.", 119, "canva")
    p.text("question", 64, 661, "Which one should we open next?", 57, "heading")
    art(p, "fan", 75, 754, 440, 490)
    art(p, "earbuds", 525, 820, 526, 408)
    p.text("fan-label", 279, 1287, "FAN", 42, "mono", anchor="middle")
    p.text("earbuds-label", 791, 1287, "EARBUDS", 42, "mono", anchor="middle")
    p.text("reply", 540, 1475, "Reply with your pick.", 56, "heading", anchor="middle")
    p.text("topic", 1016, 1621, "MHHC", 30, "mono", anchor="end")
    save(p, OUT, "07-you-pick")


def signals(p):
    for i, (lead, y) in enumerate((("A", 691), ("B", 1063))):
        p.text(f"lead-{i}", 64, y, lead + " FIRST", 38, "mono")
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


def export():
    with ZipFile(OUT / "up-or-down-mhhc-stories.zip", "w") as archive:
        for src in sorted((OUT / "src").glob("*.svg")):
            png = OUT / (src.stem + ".png")
            data = locale_png(src, "en", 1080)
            png.write_bytes(data)
            archive.writestr(ZipInfo(png.name), data)
    linked_pdf(
        OUT / "up-or-down-mhhc-stories.pdf",
        "MHHC / Up or down?",
        1440,
        ["https://" + URL + path for path in LINKS],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Restore original SVGs before export")
    if parser.parse_args().build:
        build()
    export()
