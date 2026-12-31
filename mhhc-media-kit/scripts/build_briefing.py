"""Publish the HackDev player briefing from local, participant-safe artwork."""

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

import zxingcpp
from build_slides import CONTACTS, ROOT, base_presentation, office_package, render
from export_designs import URL
from PIL import Image
from pptx.enum.shapes import PP_PLACEHOLDER as PH
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml import parse_xml
from pptx.util import Pt
from slide_files import actions
from slide_layout import Layout

OUT = ROOT / "slides/hackdev-ble-ctf"
STEM = "hackdev-ble-ctf-briefing"
NAME = "HackDev Convergence v1.0 | BLE CTF briefing"
REFERENCE = "https://docs.silabs.com/bluetooth/4.0/bluetooth-general-gatt-protocol/"
TOPICS = (
    "Your hosts",
    "The challenge",
    "The shared board",
    "Flag submissions",
    "Dynamic scoring",
    "Competition rules",
    "Allowed documentation",
    "How to win",
)


def qr_image():
    code = zxingcpp.create_barcode(REFERENCE, zxingcpp.BarcodeFormat.QRCode, ec_level="M")
    bitmap = zxingcpp.write_barcode_to_image(code, scale=12, add_quiet_zones=True)
    stream = BytesIO()
    Image.frombytes("L", bitmap.shape[::-1], bytes(bitmap)).save(stream, "PNG")
    stream.seek(0)
    return stream


def frame(prs, palette, mode, title, section):
    n = len(prs.slides) + 1
    s = Layout(prs, TOPICS[n - 3] if n > 2 else "Contents", mode, palette[mode])
    s.text("Title", title, 46, 77, 868, 63, 42, bold=True)
    s.logo("mark", 42, 11, 48)
    s.mono("Section", section.upper(), 99, 27, 545, 13)
    s.text("MHHC", "MHHC", 731, 23, 181, 32, 17, face="Michroma", align="r")
    s.block(48, 62)
    s.block(48, 482)
    s.mono("Event", "HACKDEV CONVERGENCE  /  BLE CTF", 48, 497, 565, 12)
    s.mono("Page", f"{n:02} / {len(TOPICS) + 3:02}", 746, 497, 166, 12, align="r")
    return s


def finish(s, notes, *, picture=None):
    if picture:
        label, source, box = picture
        idx = s.field(label, PH.PICTURE, *box).placeholder_format.idx
    slide = s.finish()
    if picture:
        pic = slide.placeholders[idx].insert_picture(source)
        pic.name = label
        pic.element.nvPicPr.cNvPr.set("descr", label)
    slide.notes_slide.notes_text_frame.text = notes
    return slide


def open_briefing(prs, palette):
    s = Layout(prs, "BLE CTF briefing", "dark", palette["dark"])
    s.texture()
    s.text("Title", "BLE CTF", 43, 162, 538, 112, 76, face="Michroma")
    s.mono("Event", "HACKDEV CONVERGENCE v1.0", 48, 34, 593, 15, tone="ink")
    s.mono("Kind", "PLAYER BRIEFING", 648, 34, 264, 15, tone="ink", align="r")
    s.block(48, 75)
    s.text("Subtitle", "Bluetooth Low Energy\nCapture the Flag", 48, 291, 488, 113, 34, bold=True)
    s.logo("logo-full", 548, 91, 382)
    s.block(48, 466)
    s.text("Date", "30 January 2027", 48, 482, 305, 39, 22, bold=True)
    s.mono("Venue", "Xsolla Curine Academy, Kuala Lumpur", 356, 487, 556, 15, align="r", tone="ink")
    finish(
        s,
        "Welcome to the MHHC hardware station at HackDev Convergence. We’re playing Capture the Flag on a physical Bluetooth Low Energy board. Let’s go through the setup and the rules before anyone starts.",
    )

    s = frame(prs, palette, "light", "Table of contents", "Player briefing")
    for i, topic in enumerate(TOPICS):
        x, y = 48 + 446 * (i // 4), 148 + 79 * (i % 4)
        s.block(x, y, 418)
        s.mono(f"Page {i + 3}", f"{i + 3:02}", x, y + 26, 55, 16)
        s.text(topic, topic, x + 62, y + 18, 356, 49, 27, bold=True)
    finish(
        s,
        "We’ll cover the equipment, how to record a solve, how points change and which resources you may use. Each topic opens its slide. Select the MHHC label to come back here.",
    )

    s = frame(prs, palette, "dark", "Meet your hosts", "Malaysia Hardware Hacking Community")
    s.text("Speaker", "Gabe Chew Zhan Hong", 47, 166, 552, 64, 36, bold=True)
    s.mono("Handle", "GLUPPLER", 49, 232, 416, 16)
    s.text("Role", "Founder and chairman of MHHC\nand the M0DUL0 CTF team", 48, 286, 562, 82, 25)
    s.block(48, 390, 500)
    s.text("Support", "For equipment help, ask the MHHC crew.", 48, 414, 521, 49, 22)
    logo = s.shapes.add_picture(
        str(ROOT / "assets/M0DUL0_Standard/M0DUL0-Logo-White-Transparent.png"), Pt(586), Pt(117), Pt(299)
    )
    logo.name = "M0DUL0"
    logo.element.nvPicPr.cNvPr.set("descr", "M0DUL0 CTF team logo")
    s.mono("Team", "M0DUL0 CTF TEAM", 566, 367, 338, 16, align="ctr", tone="ink")
    finish(
        s,
        "MHHC brings together students, hobbyists and professionals in Malaysia to learn about hardware through hands-on projects. Our M0DUL0 CTF team is here to help with the station. Please bring any equipment or rules questions to us.",
    )


def play(prs, palette):
    s = frame(prs, palette, "light", "The BLE challenge", "Format")
    s.text("Count", "20", 39, 119, 349, 183, 142, bold=True)
    s.text("Count label", "challenges", 48, 300, 410, 59, 35, bold=True)
    s.text(
        "Setting",
        "Find flags on the ESP32 at this station using Bluetooth Low Energy.",
        48,
        378,
        433,
        81,
        22,
    )
    s.text("Order", "Solve them in any order.", 489, 422, 422, 50, 21, bold=True, align="ctr")
    finish(
        s,
        "There are 20 independent challenges. Pick any challenge in CTFd. The BLE part runs locally on the ESP32 at this station. Each flag you find needs a submission in CTFd for official credit.",
        picture=(
            "An ESP32 connected to a laptop for USB power",
            str(OUT / "artwork/esp32-cable.png"),
            (500, 91, 337, 337),
        ),
    )

    s = frame(prs, palette, "light", "One shared ESP32 for the whole CTF", "Setup")
    s.text(
        "Connection",
        "USB powers the board. Your laptop communicates with it over BLE.",
        48,
        153,
        477,
        65,
        22,
    )
    for i, (system, toolkit) in enumerate(
        [("Linux", "BlueZ and gratttool"), ("Windows", "WAMBLE"), ("macOS", "WAMBLE or WHAD")]
    ):
        y = 229 + 51 * i
        s.block(48, y, 446)
        s.mono(system, system, 48, y + 15, 131, 16)
        s.text(system + " toolkit", toolkit, 185, y + 10, 319, 40, 23, bold=True)
    s.block(48, 382, 446)
    s.text(
        "Compatibility",
        "WHAD needs compatible hardware.\nSome challenges require Linux and BlueZ.",
        48,
        400,
        485,
        67,
        20,
    )
    s.mono("Board", "DEVICE   M0DUL0CTF", 499, 430, 413, 17, tone="ink", align="ctr")
    finish(
        s,
        "Keep the single ESP32 plugged into the station laptop for USB power. It communicates over BLE as M0DUL0CTF, with zeros in M0DUL0. Windows and macOS players can use WAMBLE. On macOS, WHAD is another option with compatible hardware. Some challenges require Linux and BlueZ. Ask the MHHC crew about equipment if you need help.",
        picture=(
            "The shared ESP32 connected by USB to a laptop",
            str(OUT / "artwork/esp32-laptop.png"),
            (533, 143, 322, 322),
        ),
    )

    s = frame(prs, palette, "dark", "One flag, two submissions", "Submitting a flag")
    for i, (tag, title, copy) in enumerate(
        [
            (
                "01   /   ESP32",
                "Send the raw value",
                "Give the board the value exactly as you found it, without a wrapper.",
            ),
            (
                "02   /   CTFd",
                "Submit the wrapped flag",
                "Put the same value between the braces and submit it in CTFd.",
            ),
        ]
    ):
        x = 48 + 447 * i
        s.block(x, 155, 417, 2, "ink")
        s.mono(f"Destination {i}", tag, x, 179, 407, 15)
        s.text(f"Action {i}", title, x, 230, 416, 68, 28, bold=True)
        s.text(f"Description {i}", copy, x, 302, 397, 96, 21)
    s.mono("Device format", "value", 48, 417, 405, 20, tone="ink")
    s.mono("Scoring format", "M0DUL0CTF{value}", 495, 417, 417, 20, tone="ink")
    finish(
        s,
        "Send the raw value to the board first. Then submit it in the matching CTFd challenge using the format on the right. Replace the word value with your own result, keeping the braces. CTFd records the official solve. The board’s progress is shared.",
    )

    s = frame(prs, palette, "light", "Dynamic scoring", "Starting points by difficulty")
    s.text("Time", "No time limit", 627, 90, 285, 43, 24, bold=True, align="r")
    for i, (level, count, points) in enumerate([("Easy", 8, 100), ("Medium", 8, 250), ("Hard", 4, 500)]):
        x = 48 + 222 * i
        s.block(x, 149, 198, 2, "ink")
        s.mono(level, f"{level.upper()} / {count} CHALLENGES", x, 165, 198, 13)
        s.text(level + " points", str(points), x - 3, 192, 117, 88, 60, bold=True)
        s.mono(level + " unit", "PTS", x + 116, 234, 77, 16, tone="ink")
    s.block(714, 149, 198, 124, "ink")
    s.mono("Minimum label", "MINIMUM PER SOLVE", 728, 165, 173, 13, tone="paper")
    s.text("Minimum", "10", 725, 192, 87, 88, 60, bold=True, tone="paper")
    s.mono("Minimum unit", "PTS", 808, 234, 85, 16, tone="paper")
    s.block(48, 289)
    s.text(
        "Points",
        "As more people solve a challenge, its value can drop. The new value applies to earlier solves too.",
        48,
        308,
        515,
        107,
        21,
    )
    s.text(
        "Score",
        "CTFd tracks your official score. The board’s counter is shared.",
        602,
        308,
        310,
        107,
        21,
    )
    s.block(48, 412)
    s.mono("Ranking label", "WINNER", 48, 436, 143, 15)
    s.text(
        "Ranking", "First place on the official CTFd leaderboard wins.", 195, 427, 717, 48, 23, bold=True
    )
    finish(
        s,
        "There is no time limit. Each Easy challenge starts at 100 points, Medium at 250 and Hard at 500. A challenge can drop to a minimum of 10 points. Earlier solvers get the updated value too. Solve as many challenges as you can. The official CTFd leaderboard determines first place, including ties. The shared board’s counter cannot rank individual players.",
    )


def rules(prs, palette):
    s = frame(prs, palette, "dark", "No AI. No write-ups.", "Competition rules")
    for i, (tag, details) in enumerate(
        [
            ("AI", "No AI of any kind, including chatbots, AI search summaries and coding assistants."),
            (
                "WRITE-UPS",
                "Do not use write-ups, walkthroughs or someone else’s solution to help you solve a challenge.",
            ),
            ("REFERENCES", "Only toolkit documentation and BLE documentation are allowed."),
        ]
    ):
        y = 141 + 82 * i
        s.block(48, y)
        s.mono(f"Rule {i + 1}", tag, 48, y + 28, 204, 16)
        s.text(f"Restriction {i + 1}", details, 259, y + 15, 648, 66, 21)
    s.block(48, 396, 864, 69, "ink")
    s.text(
        "Penalty",
        "Any rule breach means immediate disqualification and no credit.",
        66,
        413,
        828,
        47,
        25,
        bold=True,
        tone="paper",
        align="ctr",
    )
    finish(
        s,
        "No AI at all during the CTF, including for general questions, scripting, debugging or autocomplete. Disable AI features before you begin. No write-ups or solution guides may assist your solves. Use only toolkit documentation and Bluetooth Low Energy documentation. Any breach means immediate disqualification. You receive no credit or reward.",
    )

    s = frame(prs, palette, "light", "Allowed documentation", "References")
    s.mono("Toolkit number", "01   /   TOOLKIT", 48, 158, 520, 15)
    s.text("Toolkit", "Manuals and built-in help", 47, 198, 530, 55, 29, bold=True)
    s.text(
        "Toolkit docs",
        "You can look up how to use WAMBLE,\nWHAD, BlueZ or gratttool.",
        48,
        257,
        515,
        81,
        22,
    )
    s.block(48, 329, 515)
    s.mono("BLE number", "02   /   BLE", 48, 354, 515, 15)
    s.text("BLE docs", "Silicon Labs GATT reference", 47, 395, 538, 58, 29, bold=True, link=REFERENCE)
    s.mono("QR caption", "SCAN FOR BLE DOCS", 594, 423, 318, 14, align="ctr", tone="ink")
    ref = finish(
        s,
        "Use only the documentation or built-in help for your toolkit and the BLE protocol documentation. A write-up is off limits even if it appears alongside a manual. The QR code opens the Silicon Labs GATT reference. No AI features are allowed.",
        picture=("Open Silicon Labs BLE GATT documentation", qr_image(), (625, 149, 256, 256)),
    )
    ref.shapes[-1].click_action.hyperlink.address = REFERENCE

    s = Layout(prs, TOPICS[-1], "dark", palette["dark"])
    s.texture()
    s.text("Title", "HOW TO WIN", 45, 78, 597, 81, 49, face="Michroma")
    s.mono("Event", "HACKDEV CONVERGENCE v1.0  /  BLE CTF", 48, 30, 644, 14, tone="ink")
    s.text("MHHC", "MHHC", 721, 26, 191, 30, 17, face="Michroma", align="r")
    s.block(48, 64)
    s.mono("Count", "20 CHALLENGES  /  1 ESP32", 604, 88, 308, 14, align="r", tone="ink")
    s.mono("Time", "NO TIME LIMIT", 604, 118, 308, 14, align="r", tone="ink")
    for i, (label, value) in enumerate(
        [
            ("GOAL", "Solve as many challenges as you can."),
            ("FAIR PLAY", "Don’t cheat. No AI. No write-ups."),
            ("WINNER", "First place on the CTFd leaderboard wins."),
            ("PRIZE", "First place only. HackDev will confirm the prize."),
        ]
    ):
        y = 159 + 57 * i
        s.block(48, y)
        s.mono(f"Label {i}", label, 48, y + 18, 168, 15, tone="ink")
        s.text(f"Summary {i}", value, 221, y + 12, 691, 43, 24, bold=True)
    s.block(48, 393, 864, 71, "ink")
    s.text(
        "Penalty",
        "Any rule breach means immediate disqualification.",
        67,
        410,
        826,
        47,
        27,
        bold=True,
        tone="paper",
        align="ctr",
    )
    s.mono("References", "Toolkit and BLE documentation only.", 49, 489, 485, 14, tone="ink")
    s.mono(
        "Prize details", "No cash prize. The board stays here.", 522, 489, 390, 14, align="r", tone="ink"
    )
    finish(
        s,
        "Follow every rule and solve as many challenges as you can. Cheating or breaking any rule means immediate disqualification, no credit and no prize. Only the player in first place on the official CTFd leaderboard gets a prize. HackDev will confirm the prize. There is no cash prize and the shared ESP32 stays at the station. Leave this slide on screen during play.",
    )


def end_card(prs, palette):
    s = Layout(prs, "End card", "dark", palette["dark"])
    s.texture()
    s.mono("Event", "HACKDEV CONVERGENCE v1.0  /  BLE CTF", 48, 30, 644, 14, tone="ink")
    s.text("MHHC", "MHHC", 721, 26, 191, 30, 17, face="Michroma", align="r")
    s.block(48, 64)
    s.logo("mark", 383, 57, 194)
    s.text("Title", "GOOD LUCK", 38, 237, 884, 107, 78, face="Michroma", align="ctr")
    s.text("Support", "Questions? Ask the MHHC crew.", 48, 355, 864, 62, 27, bold=True, align="ctr")
    s.block(48, 443)
    s.mono("Contact label", "AFTER THE CTF", 48, 475, 175, 14)
    s.mono("Website", URL, 253, 471, 339, 17, tone="ink", link="https://" + URL)
    for name, x in [("LinkedIn", 606), ("Discord", 775)]:
        s.mono(name, name, x, 471, 137, 17, align="r", tone="ink", link=CONTACTS[name])
    finish(
        s,
        "Any last questions about the rules or equipment? Good luck, everyone. After the CTF, you can find the community through the links below. During play, use only toolkit and BLE documentation.",
    )


def presentation():
    prs, palette = base_presentation()
    prs.core_properties.title = NAME
    open_briefing(prs, palette)
    play(prs, palette)
    rules(prs, palette)
    end_card(prs, palette)
    slides = list(prs.slides)
    for shape in slides[1].placeholders:
        if shape.name in TOPICS:
            shape.click_action.target_slide = slides[TOPICS.index(shape.name) + 2]
    for slide in slides[2:]:
        for shape in slide.placeholders:
            if shape.name == "MHHC":
                shape.click_action.target_slide = slides[1]
    # python-pptx creates a separate Office theme the first time it adds notes.
    notes_theme = prs.notes_master.part.part_related_by(RT.THEME)
    notes_theme._element = parse_xml(prs.slide_master.part.part_related_by(RT.THEME).blob)
    return prs


def build():
    prs = presentation()
    previews = OUT / "previews"
    previews.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp:
        source = Path(tmp) / (STEM + ".pptx")
        prs.save(source)
        pages = render(
            source,
            OUT / (STEM + ".pdf"),
            previews / "slide",
            len(prs.slides),
            actions=actions(prs),
            title=NAME,
        )
        thumbnail = BytesIO()
        with Image.open(pages[0]) as image:
            image.thumbnail((320, 180))
            image.convert("RGB").save(thumbnail, "JPEG", quality=94)
        (OUT / source.name).write_bytes(office_package(source, thumbnail.getvalue(), len(prs.slides)))


if __name__ == "__main__":
    build()
