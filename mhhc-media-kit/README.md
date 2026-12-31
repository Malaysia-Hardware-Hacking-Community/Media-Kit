# Media-Kit
our designs and images for MHHC

WE DO NOT WISH TO IMPOSE A LICENSE ON OUR WORK AND ALL WE ASK FOR IS PROPER COLLABORATION.

## Up or down? · Six MHHC Stories

How does your mouse know which way you scroll? Follow the wheel to the MHHC Sandbox and meet the community on Discord.

Choose a language to preview the six frames, download a ZIP or open the linked PDF.

[<img src="posts/website/stories/01-up-or-down-white-on-ink.png" width="194" alt="English · Up or down?">](posts/website/stories/README.md)
[<img src="posts/website/stories/ms/01-up-or-down-white-on-ink-ms.png" width="194" alt="Bahasa Melayu · Atas atau bawah?">](posts/website/stories/ms/README.md)
[<img src="posts/website/stories/zh/01-up-or-down-white-on-ink-zh.png" width="194" alt="简体中文 · 往上滚，还是往下滚？">](posts/website/stories/zh/README.md)
[<img src="posts/website/stories/ta/01-up-or-down-white-on-ink-ta.png" width="194" alt="தமிழ் · மேலா, கீழா?">](posts/website/stories/ta/README.md)

[English](posts/website/stories/README.md) · [Bahasa Melayu](posts/website/stories/ms/README.md) · [简体中文](posts/website/stories/zh/README.md) · [தமிழ்](posts/website/stories/ta/README.md) · [All Story downloads](posts/README.md#up-or-down--six-stories)

## Blank backgrounds for posts and Stories

[Preview all eight backgrounds](posts/backgrounds/README.md) · [Download the PNG pack](posts/backgrounds/mhhc-backgrounds-neutral.zip) · [Edit the SVGs](posts/backgrounds/src/)

Use the ink or paper halftone on a Story, portrait, square or wide canvas. Each background is free of text, logos and guides.

## Presentations and posts

| [PowerPoint library](slides/README.md) | [Website tour](posts/README.md) | [Community posts](posts/README.md#community-posts) |
|---|---|---|
| [![Dark main slide with the MHHC logo](slides/dark/previews/01-main-slide.png)](slides/README.md) | [![MHHC online with a desktop view of the website](posts/website/carousel/01-home-black-on-paper.png)](posts/website/carousel/website-tour.pdf) | [![Show your build with an Arduino Uno illustration](posts/community/show-your-build-white-on-ink.png)](posts/README.md#community-posts) |
| [Dark deck](slides/mhhc-slides-16x9-dark.pptx) · [Light deck](slides/mhhc-slides-16x9-light.pptx) | [Six-page PDF](posts/website/carousel/website-tour.pdf) · [16 stills](posts/stills/) | [Editable graphics](posts/community/src/) |

Browse [65 layouts in both themes](slides/README.md#pick-a-layout) or preview the [dark PDF](slides/mhhc-slides-16x9-dark.pdf) and [light PDF](slides/mhhc-slides-16x9-light.pdf). For a single website feature, choose a [square, portrait, wide or story post](posts/README.md#standalone-website-posts).

## HackDev Convergence · 30 January 2027

[BLE CTF player briefing](slides/hackdev-ble-ctf/README.md) · [PowerPoint with speaker notes](slides/hackdev-ble-ctf/hackdev-ble-ctf-briefing.pptx) · [Presentation PDF](slides/hackdev-ble-ctf/hackdev-ble-ctf-briefing.pdf) · [End card](slides/hackdev-ble-ctf/previews/slide-11.png)

| [Briefing](slides/hackdev-ble-ctf/README.md) | [Starting points](slides/hackdev-ble-ctf/previews/slide-07.png) | [Competition rules](slides/hackdev-ble-ctf/previews/slide-08.png) |
|---|---|---|
| [![HackDev BLE CTF cover](slides/hackdev-ble-ctf/previews/slide-01.png)](slides/hackdev-ble-ctf/README.md) | [![Dynamic scores for Easy, Medium and Hard](slides/hackdev-ble-ctf/previews/slide-07.png)](slides/hackdev-ble-ctf/previews/slide-07.png) | [![No AI or write-ups. Any breach means immediate disqualification](slides/hackdev-ble-ctf/previews/slide-08.png)](slides/hackdev-ble-ctf/previews/slide-08.png) |

[![A3 HackDev poster, event bunting and reusable MHHC bunting](designs/previews/overview.png)](designs/previews/overview.png)

[Zoomable proof PDF](designs/review.pdf) · [Poster](designs/previews/mhhc-poster-a3-hackdev-white-on-ink-share.png) · [HackDev bunting](designs/previews/mhhc-rollup-2131x5962pt-hackdev-white-on-ink.png) · [MHHC bunting](designs/previews/mhhc-rollup-2131x5962pt-community-white-on-ink.png) · [Print files and editable sources](designs/README.md)

## Media kit layout

Start with the [asset index](docs/asset-index.md). The [audit](docs/audit.md) records the 53 original files at commit `47add2a`. The [naming convention](docs/naming-convention.md) applies to new work.

The build order is filename corrections, logos, colour, typography, posters, slides, banners, social graphics, guidelines, finished designs, slide library, HackDev briefing, posts, Stories and validation.

See [filename corrections](RENAMES.md) before copying any transparent logo.

Read the [brand guidelines](guidelines/brand-guidelines.md) or [open the PDF](guidelines/brand-guidelines.pdf).

## Choose an asset

- [Master logos and minimum sizes](brand/logo/logo-usage-specs.md) · [Colour](brand/color/palette.md) · [Install fonts](brand/typography/README.md)
- [Posters](templates/posters/README.md) · [Starter slide deck](templates/slides/README.md) · [Full slide library](slides/README.md) · [Roll-ups and banners](templates/banners/PRINT-NOTES.md) · [Social templates](templates/social/README.md) · [Finished posts](posts/README.md)
- [Validation evidence and open decisions](docs/qa-report.md)

All paths refer to this directory. The collection in [assets](assets/) contains corrected working copies. Original files remain in the parent repository. Save custom designs outside generated folders.

## Verify and rebuild

Use the parent Git checkout with the baseline commit available. From this directory, run the following commands on Linux.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B scripts/test_validation.py
python -B scripts/validate_media_kit.py
```

The validator is read-only and fails on missing files, drift and failed checks. The [QA report](docs/qa-report.md) lists the tested versions. To rebuild, put Inkscape, Potrace, SVGO, LibreOffice Impress and Poppler on PATH. WeasyPrint requires Pango, HarfBuzz and Fontconfig. LibreOffice needs a local process pipe. No platform account is required.

```sh
python -B scripts/rebuild.py
python -B scripts/rebuild.py --repair
```

The first command reopens all individual slides in Impress, renders a fresh copy in a temporary directory, compares it to [reviewed SHA-256 values](docs/exports.sha256), checks the working files, runs the regression tests and runs the validators. Use the second command only to restore missing or changed generated files. It rebuilds first, refuses a different output set or hash, backs up changed copies under `.audit/`, replaces reviewed exports and validates again. It never edits the original collection or updates its own expected results.

For a deliberate design change, review the new proofs and affected checksums together. Correct the source of a failing check and add a failing example to [the regression tests](scripts/test_validation.py). Keep generated exports, source files and reviewed hashes in the same revision. Changes in fonts, image libraries and PDF engines can change bytes. Diagnose those differences before refreshing any checksum.
