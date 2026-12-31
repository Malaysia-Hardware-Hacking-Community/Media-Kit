# MHHC typography

For editable templates, install Michroma and the desktop faces below. The [type scale](type-scale.md) lists proposed sizes. The [font settings](typography.json) give the website weights, line heights and fallback order.

## Choose a font

| Role | Family | Weight | Files and licence |
|---|---|---|---|
| Latin brand and project names | Michroma | 400 | [Regular](fonts/michroma/Michroma-Regular.ttf) · [OFL](fonts/michroma/OFL.txt) |
| English and Malay text, headlines | Archivo | 400 body, 550 subheading, 590 display, 610 opening, 700 bold | [Desktop](fonts/static/archivo/) · [OFL](fonts/archivo/OFL.txt) |
| Identifiers, code and readouts | Martian Mono | 400 | [Desktop](fonts/static/martian-mono/) · [OFL](fonts/martian-mono/OFL.txt) |
| Simplified Chinese | Noto Sans SC | 400 body, 700 display | [Desktop](fonts/static/noto-sans-sc/) · [OFL](fonts/noto-sans-sc/OFL.txt) |
| Tamil | Noto Sans Tamil | 400 body, 620 display, 700 bold | [Desktop](fonts/static/noto-sans-tamil/) · [OFL](fonts/noto-sans-tamil/OFL.txt) |

Use the locale stack for Chinese or Tamil brand lines. Use the logo files for artwork. The typeset names on the specimens demonstrate the fonts.

| Language | Text and display stack | Editable source | Proof |
|---|---|---|---|
| English | `Archivo, Arial, sans-serif` | [SVG](specimens/en.svg) | [PNG](specimens/en.png) |
| Bahasa Melayu | `Archivo, Arial, sans-serif` | [SVG](specimens/ms.svg) | [PNG](specimens/ms.png) |
| 简体中文 | `Archivo, "Noto Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif` | [SVG](specimens/zh.svg) | [PNG](specimens/zh.png) |
| தமிழ் | `Archivo, "Noto Sans Tamil", "Tamil Sangam MN", sans-serif` | [SVG](specimens/ta.svg) | [PNG](specimens/ta.png) |

The mono stack is `"Martian Mono", monospace`. The website calls its script subsets Noto SC and Noto Tamil. The kit uses the full family names.

## Install the desktop fonts

Choose [Michroma Regular](fonts/michroma/Michroma-Regular.ttf) and all 11 TTF files in the [static folders](fonts/static/). Installing both the variable and static copies of one family can cause apps to select the wrong weight.

- **Windows**. Select the TTF files in each folder, right-click and choose **Install**.
- **macOS**. Open **Font Book**. Drag the selected files into the window and choose **Install**.
- **Linux**. Copy the selected files to `~/.local/share/fonts/mhhc/`. Run `fc-cache -f`.

Restart the editor. In PowerPoint, install the fonts on every machine that edits or presents the deck. In Google Slides, check **More fonts** after import. A local installation does not guarantee availability there. Compare the imported slides with the supplied PDF before presenting.

For software with variable font support, the [originals](fonts/) include Archivo Italic. Set the axes explicitly. Archivo defaults to weight 600 and Noto Sans SC to 100.

## Rebuild and verify

Run these commands from the kit directory. The build uses the bundled originals offline.

```sh
(cd brand/typography/fonts && sha256sum -c SHA256SUMS)
python3 scripts/instantiate_fonts.py
python3 scripts/export_specimens.py
```

The build uses fontTools 4.69.1, uharfbuzz 0.57.0 and resvg-py 0.6.0. The font script checks the source hashes and licence text before instancing. It requires HarfBuzz to pack the OpenType layout tables consistently. The specimen script checks character coverage, then renders only with the bundled faces. The SVGs keep live text. Use the PNGs to compare line breaks and glyph shapes after installation.

All width axes use `wdth=100`. Noto Sans SC has no width axis. Martian Mono's original default is 112.5. At width 100, all 224 shared glyph advances at weight 400 matched the site's pinned Fontsource 5.3.1 Latin file. Only six matched at 112.5. A side-by-side comparison with the site's web fonts also confirmed the proportions of the five families.

The 400 and 700 faces share a family in older desktop menus as Regular and Bold. Intermediate faces appear under their numeric weight, such as Archivo 590. Apps that support typographic families group them under the base family. The script sets distinct full names, identifiers and PostScript names. The six originals and eleven desktop fonts total 41,810,780 bytes. The largest is the 17,772,300-byte Noto Sans SC original. Every file is below 50 MiB.

## Sources and licences

The [Google Fonts snapshot](https://github.com/google/fonts/tree/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl) supplies Michroma 1.100, Archivo 2.001 in both styles, Martian Mono 1.000, Noto Sans SC 2.004-H2 and Noto Sans Tamil 2.004. [SHA256SUMS](fonts/SHA256SUMS) covers all six untouched TTF files and their five licences. The Chinese source matches the digest in the site's `scripts/subset-han.py`.

All five families include the SIL Open Font License, Version 1.1. Keep each copyright notice and its OFL.txt with any redistributed copy. Static instances retain the family names. The Noto Sans SC licence reserves the name “Source”, which the desktop faces do not use.

The [website stylesheet](https://github.com/Malaysia-Hardware-Hacking-Community/org-website/blob/d4fa87395eed02effa80810a64bf5bfaa7930d1f/src/styles/global.css) defines the roles. [Opening.astro](https://github.com/Malaysia-Hardware-Hacking-Community/org-website/blob/d4fa87395eed02effa80810a64bf5bfaa7930d1f/src/components/Opening.astro) supplies the four sample passages. [i18n.ts](https://github.com/Malaysia-Hardware-Hacking-Community/org-website/blob/d4fa87395eed02effa80810a64bf5bfaa7930d1f/src/lib/i18n.ts) supplies the language names.

## Match the Canva lettering

The existing stacked logo is the reference for the extra-bold appearance. Keep the logo intact. For Latin campaign titles, the kit uses editable Michroma Regular with a matching fill and stroke. The [upstream Michroma files](https://github.com/google/fonts/tree/main/ofl/michroma) provide weight 400 only.

PROPOSED – needs Gabe's approval. On the first H, the corrected 2048 px reference shows a 64 px stem and a 281 px cap at alpha 128. In the font these measure 192 and 1536 units on a 2048-unit em. A centred stroke of 0.099 em gives a stem-to-cap ratio of 0.227, close to 64/281. Add 0.10 em of tracking. In proofs, 0.045 em let the E and V join in HACKDEV. The wider spacing keeps their outlines separate. This approximates the exported artwork. The original Canva settings are unknown. Use Michroma for Latin lettering only. For translated headings choose the local display family and remove the stroke.
