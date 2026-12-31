# MHHC slide templates

[PowerPoint deck](mhhc-slides-16x9.pptx) · [Google Slides import](mhhc-slides-16x9-google-slides.pptx) · [PDF](mhhc-slides-16x9.pdf) · [PNG previews](previews/)

For the [full PowerPoint library](../../slides/README.md), choose from 65 layouts in each theme. Each layout has a one-slide download and a PNG preview.

## Start a talk

1. Install [the five font families](../../brand/typography/README.md) before opening the deck. The PPTX files do not embed fonts. Use the [static weights and Michroma](../../brand/typography/fonts/) on desktop systems.
2. Save a copy of the 16:9 deck. In PowerPoint, choose **Home → New Slide** or **Layout**. Select a light or dark layout under the MHHC master. In Impress, start by duplicating the matching sample.
3. Replace the bracketed text. Keep titles on one line where possible. In the image layout, use the picture placeholder to insert an image and add alt text. Supply the caption and credit.
4. Duplicate slide 9 or 18 to preserve the five clickable community links. The contact layout provides prompts for new slides.
5. Remove unused samples. Reopen the exported PDF and check line breaks, links and glyphs before sharing.

| Layout | Light | Dark |
| --- | ---: | ---: |
| Title slide | 1 | 10 |
| Section divider | 2 | 11 |
| Title and content | 3 | 12 |
| Two columns | 4 | 13 |
| Image with caption | 5 | 14 |
| Agenda | 6 | 15 |
| Quote | 7 | 16 |
| Code or terminal | 8 | 17 |
| Closing and contact | 9 | 18 |

Slides 19 through 22 demonstrate English, Bahasa Melayu, 简体中文 and தமிழ். Use Archivo for Latin text, Noto Sans SC for Chinese and Noto Sans Tamil for Tamil. Michroma carries the MHHC label. Martian Mono sets identifiers, dates, URLs and code.

The [type scale](../../brand/typography/type-scale.md) and spacing are PROPOSED – needs Gabe's approval. The cover and contact layouts use the official revised horizontal lockup.

## Import into Google Slides

1. Open a presentation and choose **File → Import slides → Upload**.
2. Select the Google Slides import copy. Its contents are identical to the PowerPoint deck.
3. Choose the slides, enable **Keep original theme** and select **Import slides**.
4. Compare both themes against the PDF. Check the font menu for Archivo, Michroma, Martian Mono, Noto Sans SC and Noto Sans Tamil. Inspect Chinese and Tamil shaping, picture placement, line breaks and contact links.

Google Slides import and font availability are UNVERIFIED – needs manual check. Microsoft PowerPoint was also unavailable for a native application check. The PDF and previews show the LibreOffice rendering.

## Rebuild

Run `python scripts/build_slides.py` from the kit root. The script uses python-pptx, the bundled typefaces, LibreOffice Impress, pikepdf and Poppler's `pdftoppm`. It regenerates both decks, the PDF and 22 previews at 1280 × 720 px. Save edited copies elsewhere before rebuilding.
