# Media-Kit
our designs and images for MHHC

WE DO NOT WISH TO IMPOSE A LICENSE ON OUR WORK AND ALL WE ASK FOR IS PROPER COLLABORATION.

## HackDev Convergence · 30 January 2027

[![A3 HackDev poster, event bunting and reusable MHHC bunting](designs/previews/overview.png)](designs/previews/overview.png)

[Zoomable proof PDF](designs/review.pdf) · [Poster](designs/previews/mhhc-poster-a3-hackdev-white-on-ink-share.png) · [HackDev bunting](designs/previews/mhhc-rollup-2131x5962pt-hackdev-white-on-ink.png) · [MHHC bunting](designs/previews/mhhc-rollup-2131x5962pt-community-white-on-ink.png) · [Print files and editable sources](designs/README.md)

## Media kit layout

Start with the [asset index](docs/asset-index.md). The [audit](docs/audit.md) records the 53 original files at commit `47add2a`. The [naming convention](docs/naming-convention.md) applies to new work.

The build order is filename corrections, logos, colour, typography, posters, slides, banners, social graphics, guidelines, then validation.

See [filename corrections](RENAMES.md) before copying any transparent logo.

Read the [brand guidelines](guidelines/brand-guidelines.md) or [open the PDF](guidelines/brand-guidelines.pdf).

## Choose an asset

- [Master logos and minimum sizes](brand/logo/logo-usage-specs.md) · [Colour](brand/color/palette.md) · [Install fonts](brand/typography/README.md)
- [Posters](templates/posters/README.md) · [Slide deck](templates/slides/README.md) · [Roll-ups and banners](templates/banners/PRINT-NOTES.md) · [Social graphics](templates/social/README.md)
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

The first command renders a fresh copy in a temporary directory, compares it to [reviewed SHA-256 values](docs/exports.sha256), checks the working files, runs the regression tests and runs the validators. Use the second command only to restore missing or changed generated files. It rebuilds first, refuses a different output set or hash, backs up changed copies under `.audit/`, replaces reviewed exports and validates again. It never edits the original collection or updates its own expected results.

For a deliberate design change, review the new proofs and affected checksums together. Correct the source of a failing check and add a failing example to [the regression tests](scripts/test_validation.py). Keep generated exports, source files and reviewed hashes in the same revision. Changes in fonts, image libraries and PDF engines can change bytes. Diagnose those differences before refreshing any checksum.
