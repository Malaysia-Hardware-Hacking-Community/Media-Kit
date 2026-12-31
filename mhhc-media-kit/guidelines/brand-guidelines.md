# Brand guidelines

![MHHC®](../brand/logo/svg/mhhc-logo-full-white-on-transparent.svg)

Malaysia Hardware Hacking Community

Use this kit to announce an event, prepare a talk or print signs for the community. Start with the approved artwork, then replace the template copy with confirmed details.

## Choose the mark

![Official horizontal lockup](../brand/logo/svg/mhhc-logo-horizontal-black-on-transparent.svg)

The official horizontal lockup is `Revised_MHHC_Banner_*`. The globe sits beside the stripe panel and the full name. It has no MHHC® below the globe. The older `MHHC_Banner_Logo_*` with a second wordmark is legacy. Keep it for reference only.

| Corrected artwork in assets/MHHC_Standard | Vector or icon | Use |
|---|---|---|
| MHHC_Logo_Black_Transparent.png | [Stacked](../brand/logo/svg/mhhc-logo-full-black-on-transparent.svg) | Main MHHC® signature |
| Revised_MHHC_Banner_Black.png | [Horizontal](../brand/logo/svg/mhhc-logo-horizontal-black-on-transparent.svg) | Wide headers |
| MHHC_Logo_Asset.png | [Globe](../brand/logo/svg/mhhc-mark-black-on-transparent.svg) | Where the full name is already present |
| Website public/favicon.svg | [Favicon](../brand/logo/favicon/mhhc-favicon.svg) | Small icons only |

See [RENAMES.md](../RENAMES.md). The original transparent names reversed the colour words. Corrected copies in assets name the artwork. For light backgrounds choose black-on-transparent, black-on-paper or black-on-white. For dark backgrounds use white-on-transparent, white-on-ink or white-on-black. Use [SVG](../brand/logo/svg/) or [vector PDF](../brand/logo/pdf/) for large print. The [index](../docs/asset-index.md) lists PNG, WebP, JPEG and ICO files.

### Clearspace and minimum width

PROPOSED – needs Gabe's approval. Keep one unit of empty space around visible artwork. Scale the unit with the full file width. See the [diagrams and proofs](../brand/logo/logo-usage-specs.md).

| Artwork | One unit | Screen | Print |
|---|---|---|---|
| Stacked | Half the H height, 140/2048 | 256 px | 45 mm |
| Horizontal | One letter height, 40/2000 | 560 px | 90 mm |
| Globe | Two centre line intervals, 94/2000 | 192 px | 34 mm |

## Keep the artwork intact

These examples show mistakes. Use the original SVG at its own proportions.

![Eight incorrect logo treatments](img/donts.png)

- Do not stretch, squash or rotate the mark.
- Do not change the colourway, or add shadows, outlines or glows.
- Keep the globe and lettering in place. Keep the ® in the stacked lockup.
- Put a solid, contrasting surface behind the artwork. Do not redraw it or typeset a substitute.

The project name can appear in a heading. Use the logo file wherever a signature is needed.

## Monochrome palette

Use ink for text, paper for backgrounds and soft for secondary surfaces. Dim is secondary text. Rule is for decorative lines only. No accent colour is defined.

| Token | Hex | RGB | CMYK % |
|---|---|---|---|
| light.ink | #101010 | 16 16 16 | 0 0 0 93.7 |
| light.paper | #f4f4f4 | 244 244 244 | 0 0 0 4.3 |
| light.soft | #e6e6e6 | 230 230 230 | 0 0 0 9.8 |
| light.dim | #444444 | 68 68 68 | 0 0 0 73.3 |
| light.rule | #aaaaaa | 170 170 170 | 0 0 0 33.3 |
| dark.ink | #ececec | 236 236 236 | 0 0 0 7.5 |
| dark.paper | #101010 | 16 16 16 | 0 0 0 93.7 |
| dark.soft | #202020 | 32 32 32 | 0 0 0 87.5 |
| dark.dim | #bcbcbc | 188 188 188 | 0 0 0 26.3 |
| dark.rule | #787878 | 120 120 120 | 0 0 0 52.9 |
| logo.black | #000000 | 0 0 0 | 0 0 0 100.0 |
| logo.white | #ffffff | 255 255 255 | 0 0 0 0.0 |
| observed.border | #686868 | 104 104 104 | 0 0 0 59.2 |
| observed.selection | #3b3b3b | 59 59 59 | 0 0 0 76.9 |
| observed.favicon | #222222 | 34 34 34 | 0 0 0 86.7 |

CMYK values use naive conversion, not colour-managed. For greys K is 100 × (1 − R/255). Use the printer's ICC profile for production. The observed values record website controls, selection and favicon colours. They are not accents.

[Colour tables](../brand/color/palette.md) · [Design tokens](../brand/color/tokens.json) · [CSS](../brand/color/tokens.css)

## Contrast and type

| Foreground on its paper | Light | Dark | Use |
|---|---|---|---|
| Ink | 17.30 | 16.11 | All text |
| Dim | 8.86 | 10.02 | Secondary text |
| Rule | 2.11 | 4.31 | Decoration only |

Aim for at least 4.5 for normal text and 3.0 for large text. Consult the [complete contrast matrix](../brand/color/contrast.md) when changing surfaces.

### Typography

For Latin campaign titles use Michroma with the extra-bold appearance of the Canva artwork. The editable treatment adds a same-colour stroke. Keep that treatment off the logo itself. Michroma Regular 400 carries unembellished brand labels. Use Martian Mono 400 for identifiers, dates, code and URLs.

| Language | Text stack | Display / body |
|---|---|---|
| English and Bahasa Melayu | Archivo, Arial, sans-serif | 590 / 400 |
| 简体中文 | Archivo, Noto Sans SC, PingFang SC, Microsoft YaHei, sans-serif | 700 / 400 |
| தமிழ் | Archivo, Noto Sans Tamil, Tamil Sangam MN, sans-serif | 620 / 400 |

Use Archivo 610 on opening titles and 550 on subheadings. For Chinese and Tamil headings switch to the local display face. Allow a line height of 1.24 for Chinese and 1.42 for Tamil. Check vowel signs and punctuation at print size.

Install [the bundled fonts](../brand/typography/fonts/) before editing. Keep the SIL Open Font License 1.1 and notices beside every family. See the [type specimens](../brand/typography/README.md) and [proposed scale](../brand/typography/type-scale.md).

## Choose a template

| Medium | Format | Starting point |
|---|---|---|
| Announcement or workshop | A4, A3 or A2, both orientations | [Posters](../templates/posters/README.md) |
| Presentation | 16:9, 18 layouts and 22 samples | [Slides](../templates/slides/README.md) |
| Roll-up | 2131 × 5962 pt, alternates 800 or 850 × 2000 mm | [Banners](../templates/banners/PRINT-NOTES.md) |
| Wide banner | 3000 × 1000 mm PLACEHOLDER SIZE | [Source sheets](../templates/banners/src/) |
| LinkedIn | 400 × 400 logo, 1512 × 256 cover, 2000 × 600 legacy ratio | [Social](../templates/social/README.md) |
| LinkedIn posts | 1080 × 1080, 1080 × 1350, 1200 × 627 | [Exports](../templates/social/png/) |
| Discord | 1920 × 1080 backgrounds, 1080 × 1080 announcement UNVERIFIED | [Social sources](../templates/social/src/) |

### Language

The website supports English, Bahasa Melayu, 简体中文 and தமிழ். Editable text templates have one layer per language or separate slides. Choose one language per export. Replace the bracketed fields, sample language name and unused labels. Ask a fluent reader to check translated copy.

### Before sharing

Keep the centre of Discord invites clear. Keep the left quarter of a LinkedIn cover free of important artwork. Check mobile cropping. Open the slide PDF beside an imported deck to check line breaks and fonts. Google Slides and native PowerPoint rendering are UNVERIFIED.

## Prepare for print

PROPOSED – needs Gabe's approval and printer confirmation.

1. Check the final size. Use 3 mm of bleed on each side of posters. Keep important artwork at least 10 mm inside trim.
2. Use the [blank roll-up](../../Roll_Up_76cm_W_x_200_cm_H_%20MHHC_Bunting_Design_BLANK.pdf) at its exact page size of 2131 × 5962 pt. Keep the 3 mm bleed guide inside the page. Allow 50 mm at the sides and 100 mm at the bottom for the stand.
3. Use vector logos. Keep raster images at least 300 ppi for posters and 100–150 ppi or better for large signs.
4. Where present, place the original QR on white with its quiet zone. Use at least 30 mm on A4. The code points through a Linktree redirect to the community page. Scan at the intended viewing distance.
5. Check the live and outlined PDFs. The RGB exports exclude guides and crop marks. Confirm the printer's file format, imposition, ICC profile and proof before converting to CMYK or PDF/X.
6. Use K-only black for black artwork when separating for print. Use rich black on large areas only with the printer's recipe.

See the [poster checklist](../templates/posters/PRINT-NOTES.md) and [stand checklist](../templates/banners/PRINT-NOTES.md).

## Collaboration and attribution

The community's [original statement](../README.md) applies to this kit.

> WE DO NOT WISH TO IMPOSE A LICENSE ON OUR WORK AND ALL WE ASK FOR IS PROPER COLLABORATION.

Coordinate third-party use with MHHC. Contact the community through [Linktree](https://linktr.ee/myhardwarehacking), [Discord](https://discord.gg/MngQ7NM4b2), [LinkedIn](https://www.linkedin.com/company/myhardwarehacking/), [GitHub](https://github.com/Malaysia-Hardware-Hacking-Community) or [YouTube](https://www.youtube.com/@mhhc-org).

### M0DUL0

![M0DUL0](../brand/logo/m0dul0/mhhc-m0dul0-black-on-transparent-300w.png)

Use the [two original 300 px files](../brand/logo/m0dul0/) for reference. M0DUL0 usage rules and any additional attribution terms are MISSING – decision needed.

### Open decisions

- PROPOSED – needs Gabe's approval. Clearspace, minimum sizes, campaign stroke, type scale, poster safe zone, QR size, roll-up margins and cover safe area.
- MISSING – decision needed. Metadata and duplicate archive retention, print specifications and wide banner dimensions, any accent colour and a logo variant of the Discord banner.
- UNVERIFIED. Native PowerPoint and Google Slides, exact LinkedIn overlap and Discord announcement, icon and event image sizes.
