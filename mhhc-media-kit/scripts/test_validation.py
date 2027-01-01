"""Negative controls for the automated release checks. Never alter released files."""

import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import build_posts
import instantiate_fonts
import pikepdf
import pymupdf
import rebuild
import verify_brand
import verify_briefing
import verify_deck
import verify_library
import verify_posts
import verify_stories
from artwork import ROOT, locale_png
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from verify_artwork import POINTS, design_source, read_svg, scan, sheet, template
from verify_baseline import pixels


class ValidationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)

    def test_renamed_pixels_and_qr(self):
        wrong = self.work / "MHHC_Logo_White_Transparent.ico"
        shutil.copyfile(ROOT / "assets/MHHC_Favicons/MHHC_Logo_Black_Transparent.ico", wrong)
        with self.assertRaisesRegex(ValueError, "artwork"):
            pixels(wrong)
        with self.assertRaisesRegex(ValueError, "Linktree"):
            scan(Image.new("RGB", (400, 400), "white"), wrong)

    def test_no_staging_fallback(self):
        staged = self.work / ".audit/slides/templates/slides"
        shutil.copytree(ROOT / "templates/slides", staged)
        with self.assertRaises(FileNotFoundError):
            verify_deck.validate(self.work)

    def test_swapped_slide_download(self):
        deck = Presentation(ROOT / "slides/mhhc-slides-16x9-dark.pptx")
        wrong = ROOT / "slides/dark/02-table-of-contents.pptx"
        with self.assertRaisesRegex(ValueError, "wrong individual layout"):
            verify_library.single(wrong, deck.slides[0])

    def test_briefing_rules_and_points(self):
        file = ROOT / "slides/hackdev-ble-ctf/hackdev-ble-ctf-briefing.pdf"
        with pymupdf.open(file) as pdf:
            visible = " ".join(word for page in pdf for word in page.get_text().split())
        verify_briefing.rules(file, visible, "")
        for original in (
            "250",
            "immediate disqualification",
            "one shared",
            "no AI",
            "no time limit",
            "10 PTS",
            "CTFd leaderboard",
            "first place only",
            "HackDev will confirm",
            "good luck",
        ):
            with self.subTest(original):
                self.assertIn(original.lower(), visible.lower())
                with self.assertRaisesRegex(ValueError, "missing briefing"):
                    verify_briefing.rules(file, visible.lower().replace(original.lower(), ""), "")
        for note in (
            "30 min per batch",
            "Web-based AI allowed",
            "RM500",
            "M0DUL0CTF{example}",
            "Most solves wins",
            "No cash or hardware prizes",
        ):
            with self.subTest(note), self.assertRaisesRegex(ValueError, "restricted material"):
                verify_briefing.rules(file, visible, note)

    def test_briefing_toolkits(self):
        rows = "Linux\nBlueZ and gratttool\nWindows\nWAMBLE\nmacOS\nWAMBLE or WHAD"
        verify_briefing.toolkits("slide 5", rows)
        for old, new in (("WAMBLE", ""), ("WHAD", "WHID"), ("WAMBLE", "WAMBLE or WHAD")):
            with self.subTest(new), self.assertRaisesRegex(ValueError, "toolkits"):
                verify_briefing.toolkits("slide 5", rows.replace(old, new, 1))

    def test_briefing_qr(self):
        png = ROOT / "slides/hackdev-ble-ctf/previews/slide-09.png"
        with Image.open(png) as image, self.assertRaisesRegex(ValueError, "unexpected or missing QR"):
            verify_briefing.qr(image, png, 8)
        with self.assertRaisesRegex(ValueError, "unexpected or missing QR"):
            verify_briefing.qr(Image.new("RGB", (1280, 720), "white"), png, 9)

    def test_missing_slide_image(self):
        path = self.work / "broken.pptx"
        with ZipFile(ROOT / "slides/dark/01-main-slide.pptx") as src, ZipFile(path, "w") as broken:
            for entry in src.namelist():
                if not entry.startswith("ppt/media/"):
                    broken.writestr(entry, src.read(entry))
        with self.assertRaisesRegex(ValueError, "missing Office part"):
            verify_library.deck(path, 1)

    def test_empty_website_picture(self):
        path = ROOT / "slides/light/19-full-image.pptx"
        slide = Presentation(path).slides[0]
        slide.shapes[0].height = Pt(0)
        with (
            pymupdf.open(ROOT / "slides/mhhc-slides-16x9-light.pdf") as doc,
            self.assertRaisesRegex(ValueError, "invalid dimensions"),
        ):
            verify_library.page_content(slide, doc[18], path, 19)

    def test_chart_workbook_drift(self):
        slide = Presentation(ROOT / "slides/light/37-column-chart.pptx").slides[0]
        shape = next(s for s in slide.shapes if s.has_chart)
        shape.chart._chartSpace.xpath(".//c:ser/c:val//c:pt/c:v")[0].text = "999"
        with self.assertRaisesRegex(ValueError, "worksheet disagree"):
            verify_library.workbook(shape, "column chart")

    def test_altered_site_capture(self):
        folder = self.work / "stills"
        shutil.copytree(ROOT / "posts/stills", folder)
        shutil.copyfile(folder / "events.png", folder / "library.png")
        with self.assertRaisesRegex(ValueError, "capture changed"):
            verify_posts.captures(folder)

    def test_text_over_site_capture(self):
        path = ROOT / "posts/website/carousel/src/01-home-black-on-paper.svg"
        svg = read_svg(path)
        svg.find('.//*[@id="caption"]').set("y", "740")
        with self.assertRaisesRegex(ValueError, "overlaps still"):
            verify_posts.text_bounds(svg, path, 1080, 1350)

    def test_volunteer_post_rejects_artwork_and_changed_copy(self):
        folder = self.work / "community"
        (folder / "src").mkdir(parents=True)
        blank = Path("backgrounds/src/post-1080x1350-ink-neutral.svg")
        (self.work / blank.parent).mkdir(parents=True)
        shutil.copyfile(ROOT / "posts" / blank, self.work / blank)
        path = folder / "src" / f"{verify_posts.VOLUNTEER}.svg"
        source = (ROOT / "posts/community/src" / path.name).read_text()
        path.write_text(source.replace("</svg>", '<circle cx="50" cy="50" r="12"/></svg>'))
        with self.assertRaisesRegex(ValueError, "expected only text"):
            verify_posts.post(folder, verify_posts.VOLUNTEER, None)
        path.write_text(source.replace("NO SALARIES", "SALARIES"))
        with self.assertRaisesRegex(ValueError, "volunteer disclaimer copy"):
            verify_posts.post(folder, verify_posts.VOLUNTEER, None)

    def test_repeatable_site_tour(self):
        original = ROOT / "posts/website/carousel"
        for image in original.glob("*.png"):
            shutil.copyfile(image, self.work / image.name)
        with patch.object(build_posts, "TOUR", self.work):
            build_posts.tour_pdf()
        self.assertEqual(
            rebuild.checksum(self.work / "website-tour.pdf"),
            rebuild.checksum(original / "website-tour.pdf"),
        )

    def test_blank_backgrounds_match_published_layers(self):
        posts = ROOT / "posts"
        references = {
            "story-1080x1920-ink-neutral": "website/stories/src/01-up-or-down-white-on-ink.svg",
            "story-1080x1920-paper-neutral": "website/stories/src/02-encoder-black-on-paper.svg",
            "post-1080x1350-ink-neutral": "community/src/show-your-build-white-on-ink.svg",
            "post-1080x1350-paper-neutral": "community/src/bench-notes-black-on-paper.svg",
        }
        for stem, source in references.items():
            with self.subTest(background=stem):
                svg = read_svg(posts / source)
                svg[:] = svg.xpath('./*[@id="background" or *[@id="halftone"]]')
                reference = self.work / f"{stem}.svg"
                svg.getroottree().write(reference)
                expected = locale_png(reference, "en", 1080)
                self.assertTrue((posts / f"backgrounds/{stem}.png").read_bytes() == expected)

    def test_blank_rejects_extra_artwork(self):
        folder = self.work / "backgrounds"
        shutil.copytree(ROOT / "posts/backgrounds", folder)
        path = folder / "src/story-1080x1920-ink-neutral.svg"
        path.write_text(path.read_text().replace("</svg>", "<text>MHHC</text></svg>"))
        with self.assertRaisesRegex(ValueError, "blank canvas"):
            verify_posts.backgrounds(folder)

    def test_story_upload_ends_with_community(self):
        with ZipFile(ROOT / "posts/website/stories/up-or-down-mhhc-stories.zip") as archive:
            frames = archive.namelist()
        self.assertEqual(len(frames), 6)
        self.assertTrue(all(name.endswith(".png") for name in frames))
        self.assertEqual(frames[-1], "06-community-black-on-paper.png")

    def test_story_order(self):
        folder = self.work / "stories"
        shutil.copytree(
            ROOT / "posts/website/stories",
            folder,
            ignore=shutil.ignore_patterns("src", "artwork", "ms", "ta", "zh"),
        )
        pngs = sorted(folder.glob("*.png"))
        with ZipFile(next(folder.glob("*.zip")), "w") as archive:
            for png in reversed(pngs):
                archive.write(png, png.name)
        with self.assertRaisesRegex(ValueError, "incorrect ZIP contents or order"):
            verify_stories.distribution(folder)

    def test_story_sandbox_link(self):
        folder = self.work / "stories"
        shutil.copytree(
            ROOT / "posts/website/stories",
            folder,
            ignore=shutil.ignore_patterns("src", "artwork", "ms", "ta", "zh"),
        )
        with pymupdf.open(next(folder.glob("*.pdf"))) as doc:
            page = doc[4]
            link = page.get_links()[0]
            link["uri"] = "https://myhardwarehacking.org/"
            page.update_link(link)
            doc.saveIncr()
        with self.assertRaisesRegex(ValueError, "wrong full-page link 05"):
            verify_stories.distribution(folder)

    def test_story_control_clearance(self):
        path = next((ROOT / "posts/website/stories/src").glob("01-*.svg"))
        svg = read_svg(path)
        svg.find('.//*[@id="website"]').set("y", "1770")
        with self.assertRaisesRegex(ValueError, "Story controls"):
            verify_stories.clearance(svg, path)

    def test_story_label_clearance(self):
        path = next((ROOT / "posts/website/stories/ta/src").glob("02-*.svg"))
        svg = read_svg(path)
        svg.find('.//*[@id="wheel"]').set("x", "177")
        with self.assertRaisesRegex(ValueError, "wheel overlaps encoder-label"):
            verify_posts.text_bounds(svg, path, 1080, 1920)

    def test_story_missing_glyph(self):
        path = next((ROOT / "posts/website/stories/zh/src").glob("01-*.svg"))
        svg = read_svg(path)
        svg.find('.//*[@id="headline-1-zh"]').text += "\u0378"
        with self.assertRaisesRegex(ValueError, "missing glyph"):
            verify_stories.native_text(svg, path, "zh")

    def test_story_wrong_language_link(self):
        folder = self.work / "ms"
        shutil.copytree(ROOT / "posts/website/stories/ms", folder, ignore=shutil.ignore_patterns("src"))
        with pymupdf.open(next(folder.glob("*.pdf"))) as doc:
            link = doc[0].get_links()[0]
            link["uri"] = link["uri"].replace("/ms/", "/")
            doc[0].update_link(link)
            doc.saveIncr()
        with self.assertRaisesRegex(ValueError, "wrong full-page link 01"):
            verify_stories.distribution(folder, "ms")

    def test_no_fallback_font_packing(self):
        shutil.copytree(
            instantiate_fonts.FONTS, self.work / "fonts", ignore=shutil.ignore_patterns("static")
        )
        with (
            patch.object(instantiate_fonts, "FONTS", self.work / "fonts"),
            patch("fontTools.ttLib.tables.otBase.have_uharfbuzz", False),
            self.assertRaisesRegex(ImportError, "uharfbuzz"),
        ):
            instantiate_fonts.main()

    def test_token_substitution_and_missing_contrast(self):
        folder = self.work / "brand/color"
        shutil.copytree(ROOT / "brand/color", folder)
        chart = folder / "contrast.md"
        chart.write_text("\n".join(chart.read_text().splitlines()[:-1]))
        with self.assertRaisesRegex(ValueError, "contrast matrix"):
            verify_brand.validate(self.work)
        data = folder / "tokens.json"
        data.write_text(data.read_text().replace("#101010", "#101011"))
        with self.assertRaisesRegex(ValueError, "tokens.json"):
            verify_brand.validate(self.work)

    def test_logo_and_guide_changes(self):
        original = ROOT / "templates/posters/src/mhhc-poster-a4-portrait-event-black-on-paper.svg"
        copy = self.work / original.name
        copy.write_text(original.read_text().replace('fill="#000000"', 'fill="#444444"', 1))
        with self.assertRaisesRegex(ValueError, "logo geometry"):
            read_svg(copy)
        copy.write_text(original.read_text().replace("display:none", "display:inline", 1))
        with self.assertRaisesRegex(ValueError, "guides"):
            template(copy, read_svg(copy))
        copy.write_text(
            original.read_text().replace("data:image/png;base64,", "https://example.invalid/")
        )
        with self.assertRaisesRegex(ValueError, "external"):
            read_svg(copy)

    def test_orphan_exports_fail(self):
        (self.work / "stale.pdf").write_bytes(b"stale")
        with self.assertRaisesRegex(ValueError, "Unreviewed output"):
            rebuild.compare({Path("first.pdf"): "missing"}, self.work)

    def test_no_qr_on_bunting_even_if_valid(self):
        source = ROOT / "designs/src"
        poster = next(source.glob("*poster*"))
        for path in source.glob("*rollup*"):
            svg = read_svg(path)
            svg.append(read_svg(poster).find('.//*[@id="qr"]'))
            with self.assertRaisesRegex(ValueError, "QR allowed only"):
                design_source(path, svg)
        with (
            Image.open(ROOT / f"designs/previews/{poster.stem}.png") as image,
            self.assertRaisesRegex(ValueError, "unexpected QR"),
        ):
            scan(image, poster, has_qr=False)

    def test_campaign_copy_and_weight(self):
        path = next((ROOT / "designs/src").glob("*poster*"))
        for field in ("website", "date", "venue"):
            svg = read_svg(path)
            svg.find(f'.//*[@id="{field}"]').text = "changed"
            with self.assertRaisesRegex(ValueError, "copy"):
                design_source(path, svg)
        svg = read_svg(path)
        svg.find('.//*[@id="hackdev"]').set("letter-spacing", "0")
        with self.assertRaisesRegex(ValueError, "Canva"):
            template(path, svg)
        svg = read_svg(path)
        svg.find('.//*[@id="date"]').set("fill", "#ececec")
        with self.assertRaisesRegex(ValueError, "AA text"):
            template(path, svg)

    def test_bunting_text_and_texture(self):
        path = next((ROOT / "designs/src").glob("*rollup*community*"))
        svg = read_svg(path)
        url = svg.find('.//*[@id="website"]')
        url.text = "wrong.example"
        with self.assertRaisesRegex(ValueError, "copy"):
            design_source(path, svg)
        url.text = "myhardwarehacking.org"
        url.set("y", "1850")
        with self.assertRaisesRegex(ValueError, "text-free"):
            design_source(path, svg)
        svg.remove(svg.find('./{*}g[@id="halftone"]'))
        with self.assertRaisesRegex(ValueError, "halftone"):
            design_source(path, svg)

    def test_missing_poster_trim(self):
        path = next((ROOT / "designs/pdf").glob("*poster*"))
        (self.work / "pdf").mkdir()
        with pikepdf.open(path) as pdf:
            del pdf.pages[0].obj["/TrimBox"]
            pdf.save(self.work / "pdf" / path.name)
        with self.assertRaisesRegex(ValueError, "trimbox"):
            sheet(self.work, path.stem, (303 * POINTS, 426 * POINTS))

    def test_repair_only_changed_exports_and_keep_backup(self):
        target = self.work / "kit"
        target.mkdir()
        first, second = Path("first.png"), Path("second.png")
        (target / first).write_bytes(b"edited")
        for path in (first, second):
            (self.work / path).write_bytes(b"reviewed")
        expected = {p: rebuild.checksum(self.work / p) for p in (first, second)}
        diff = rebuild.compare(expected, target)
        self.assertEqual(diff, [first, second])
        with patch.object(rebuild, "ROOT", target):
            rebuild.restore(self.work, diff)
        self.assertEqual(rebuild.compare(expected, target), [])
        self.assertEqual(next(target.glob(".audit/before-repair-*/first.png")).read_bytes(), b"edited")

    def test_no_repair_when_build_differs(self):
        with (
            patch.object(rebuild, "release", return_value={Path("a"): "old"}),
            patch.object(rebuild, "generate", return_value={Path("a"): "new"}),
            patch.object(rebuild, "restore") as restore,
            patch("sys.argv", ["check", "--repair"]),
        ):
            with self.assertRaisesRegex(SystemExit, "No files replaced"):
                rebuild.main()
            restore.assert_not_called()


if __name__ == "__main__":
    unittest.main()
