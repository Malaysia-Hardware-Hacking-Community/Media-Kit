"""Verify the participant-facing HackDev briefing independently of its builder."""

import re
from zipfile import ZipFile

import pymupdf
import zxingcpp
from artwork import ROOT
from PIL import Image
from pptx.enum.action import PP_ACTION
from verify_artwork import check
from verify_deck import URLS
from verify_library import WEB, deck, editable_content

REFERENCE = "https://docs.silabs.com/bluetooth/4.0/bluetooth-general-gatt-protocol/"
END_LINKS = {"Website": WEB, "LinkedIn": URLS[2], "Discord": URLS[1]}
SLIDES = 11
STARTS = (("Easy", 8, 100), ("Medium", 8, 250), ("Hard", 4, 500))
REQUIRED = (
    "hackdev",
    "30 january 2027",
    "m0dul0ctf{value}",
    "20 challenges",
    "one shared esp32 for the whole ctf",
    "dynamic scoring",
    "starting points by difficulty",
    "the new value applies to earlier solves",
    "no time limit",
    "no ai of any kind",
    "no write-ups",
    "only toolkit documentation and ble documentation are allowed",
    "any rule breach means immediate disqualification and no credit",
    "minimum per solve 10 pts",
    "first place on the official ctfd leaderboard wins",
    "solve as many challenges as you can",
    "don’t cheat",
    "first place only. hackdev will confirm the prize",
    "no cash prize. the board stays here",
    "whad needs compatible hardware",
    "some challenges require linux and bluez",
    "how to win",
    "good luck",
    "after the ctf myhardwarehacking.org linkedin discord",
)
FORBIDDEN = (
    r"sun\s?ctf|\brm\s?\d+|per batch|top 3|30 min|first blood|web-based ai|static scoring|"
    r"you (?:can|may) use ai|(?<!no )\bai (?:is )?allowed|sample data|\[[a-z][^]]+\]|"
    r"most (?:challenges solved|solves) wins|no (?:cash or hardware )?prizes|whid|"
    r"https?://|docs/(?:writeups|hints)|customized_flag_map|ble_ctf_commands|"
    r"m0dul0ctf\{(?!value\})[^}]+\}"
)


def rules(path, visible, notes):
    copy = " ".join(visible.lower().split())
    for level, count, score in STARTS:
        row = f"{level.lower()} / {count} challenges {score} pts"
        check(row in copy, path, "missing briefing score " + level)
    for term in REQUIRED:
        check(term in copy, path, "missing briefing copy " + term)
    check(
        not re.search(FORBIDDEN, copy + " " + " ".join(notes.lower().split())),
        path,
        "old event, placeholder or restricted material",
    )


def toolkits(path, visible):
    rows = "linux bluez and gratttool windows wamble macos wamble or whad"
    check(rows in " ".join(visible.lower().split()), path, "incorrect platform toolkits on slide 5")


def qr(image, path, number):
    codes = zxingcpp.read_barcodes(image, formats=zxingcpp.BarcodeFormat.QRCode)
    check(
        [code.text for code in codes] == ([REFERENCE] if number == 9 else []),
        path,
        "unexpected or missing QR",
    )


def validate(root):
    folder = root / "slides/hackdev-ble-ctf"
    path = folder / "hackdev-ble-ctf-briefing.pptx"
    prs = deck(path, SLIDES)
    with ZipFile(path) as package:
        images = {package.read(key) for key in package.namelist() if key.startswith("ppt/media/")}
        for name in ("esp32-laptop.png", "esp32-cable.png"):
            check((folder / "artwork" / name).read_bytes() in images, path, "missing original " + name)

    previews = sorted((folder / "previews").glob("*.png"))
    check(
        [p.name for p in previews] == [f"slide-{i:02}.png" for i in range(1, SLIDES + 1)],
        folder,
        "preview set",
    )
    gallery = (folder / "README.md").read_text()
    for file in (path, path.with_suffix(".pdf"), *previews):
        check(f"({file.relative_to(folder)})" in gallery, file, "missing from gallery")
    for level, count, score in STARTS:
        check(f"| {level} | {count} | {score} |" in gallery, folder, "gallery score " + level)
    pages = {s.slide_id: i for i, s in enumerate(prs.slides)}
    visible, notes = [], []
    with pymupdf.open(path.with_suffix(".pdf")) as doc:
        check(len(doc) == SLIDES, path, "PDF page count")
        for i, (slide, page, png) in enumerate(zip(prs.slides, doc, previews, strict=True), 1):
            check(
                slide.slide_layout == prs.slide_layouts[i - 1] and slide.shapes.title is not None,
                png,
                "layout or title",
            )
            check(
                slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip(),
                png,
                "missing speaker notes",
            )
            notes.append(slide.notes_slide.notes_text_frame.text)
            editable_content(slide, page, png)
            visible.append(page.get_text())
            links = page.get_links()
            jumps = [
                pages[s.click_action.target_slide.slide_id]
                for s in slide.shapes
                if s.click_action.action == PP_ACTION.NAMED_SLIDE
            ]
            expected = list(range(2, 10)) if i == 2 else [1] if i > 2 else []
            check(
                jumps
                == expected
                == [link["page"] for link in links if link["kind"] == pymupdf.LINK_GOTO],
                png,
                "incorrect contents or return links",
            )
            if 2 <= i <= 9:
                check(f"{i:02} / {SLIDES}" in visible[-1], png, "incorrect page number")
            urls = [REFERENCE, REFERENCE] if i == 9 else []
            if i == SLIDES:
                urls = list(END_LINKS.values())
                check(
                    {
                        s.name: s.click_action.hyperlink.address
                        for s in slide.shapes
                        if s.click_action.action == PP_ACTION.HYPERLINK
                    }
                    == END_LINKS,
                    png,
                    "end card destinations",
                )
            check(
                {r.target_ref for r in slide.part.rels.values() if r.is_external} == set(urls)
                and [a.get("uri") for a in links if a["kind"] != pymupdf.LINK_GOTO] == urls,
                png,
                "unexpected reference link",
            )
            with Image.open(png) as image:
                check(image.size == (1280, 720) and image.format == "PNG", png, "preview dimensions")
                qr(image, png, i)
            pix = page.get_pixmap(dpi=96)
            qr(Image.frombytes("RGB", (pix.width, pix.height), pix.samples), doc.name, i)
    toolkits(path, visible[4])
    rules(path, " ".join(visible), " ".join(notes))
    return "11 HackDev slides, notes, navigation, setup photos, toolkits, scores, winner, BLE documentation QR and end card"


if __name__ == "__main__":
    print("PASS", validate(ROOT))
