# HackDev Convergence v1.0

**30 January 2027 · Xsolla Curine Academy, Kuala Lumpur**

MHHC is the hardware hacking collaborator. The date, venue and activity follow [HackDev’s programme](https://hackdev.my/convergence) and [MHHC’s event record](https://github.com/Malaysia-Hardware-Hacking-Community/org-website/blob/d4fa87395eed02effa80810a64bf5bfaa7930d1f/src/data/events.json#L394-L415).

![The A3 poster, the HackDev roll-up and the reusable community roll-up shown at equal height](previews/overview.png)

## Choose a file

[Open the four-page proof](review.pdf) to compare the designs offline. In a PDF viewer, select any design on the first page to zoom in. Use the separate outlined files below for print.

| Design | Screen | Outlined PDF for printing | Live text PDF | Editable SVG |
|---|---|---|---|---|
| HackDev A3 poster | [Share PNG](previews/mhhc-poster-a3-hackdev-white-on-ink-share.png) | [Print](outlined/mhhc-poster-a3-hackdev-white-on-ink.pdf) | [Text](pdf/mhhc-poster-a3-hackdev-white-on-ink.pdf) | [Source](src/mhhc-poster-a3-hackdev-white-on-ink.svg) |
| HackDev bunting | [Preview](previews/mhhc-rollup-2131x5962pt-hackdev-white-on-ink.png) | [Print](outlined/mhhc-rollup-2131x5962pt-hackdev-white-on-ink.pdf) | [Text](pdf/mhhc-rollup-2131x5962pt-hackdev-white-on-ink.pdf) | [Source](src/mhhc-rollup-2131x5962pt-hackdev-white-on-ink.svg) |
| Reusable MHHC bunting | [Preview](previews/mhhc-rollup-2131x5962pt-community-white-on-ink.png) | [Print](outlined/mhhc-rollup-2131x5962pt-community-white-on-ink.pdf) | [Text](pdf/mhhc-rollup-2131x5962pt-community-white-on-ink.pdf) | [Source](src/mhhc-rollup-2131x5962pt-community-white-on-ink.svg) |

Both buntings put [myhardwarehacking.org](https://myhardwarehacking.org) beneath the [stacked MHHC® logo](../brand/logo/svg/mhhc-logo-full-white-on-transparent.svg). They use a woven halftone across the full sheet, with no text below the address and no QR code. The event date sits above the HackDev title. The community edition can stay in use after the event.

The poster uses the same halftone on the dark panel. It combines the new vector master with the [original MHHC QR](../assets/malaysiahardwarehacking.png). The code labelled **MHHC LINKS** opens the community Linktree. The printed address **hackdev.my/convergence** leads to the event programme.

## Print and edit

- The [full poster proof](previews/mhhc-poster-a3-hackdev-white-on-ink.png) includes 3 mm bleed per edge. The PDF page is 303 × 426 mm with a 297 × 420 mm TrimBox. The sharing image is cropped to that box at 1485 × 2100 px. See [poster preflight](../templates/posters/PRINT-NOTES.md).
- The roll-ups match the vendor blank at 2131 × 5962 pt, about 751.77 × 2103.26 mm. Use actual size. The 50 mm side margins and 100 mm stand overlap are PROPOSED – needs Gabe's approval. Confirm the [printer checklist](../templates/banners/PRINT-NOTES.md) before ordering. The PDFs use RGB and have no crop marks.
- Install the [kit fonts](../brand/typography/README.md) before opening the SVGs in Inkscape. The extra-bold appearance uses editable Michroma with a same-colour stroke. The original logo stays intact. Copy your edits outside the generated folders.
- The **Halftone** layer holds the dots as vector paths. Preview a sample at actual size on the intended material to check dot gain and moiré. Keep the print artwork at full size and let the printer check the screening.

From the kit directory, run `python -B scripts/export_designs.py` to render the three SVGs. The `--build` option recreates the SVGs first and overwrites edits. Run [release validation](../README.md#verify-and-rebuild) to check the exports against the reviewed designs.
