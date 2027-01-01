# MHHC media kit QA

The release is isolated under `mhhc-media-kit/`. P01–P11 use local branches in sequence. The review branch is `media-kit/hackdev-2027`. The 19 approved corrections apply to copies inside [assets](../assets/). Every baseline path is intact. The first kit was merged upstream at `761eca9`. The library, posts and HackDev briefing were merged by `e770127`.

## Results

| P11 check | Result | Evidence |
|---|---|---|
| 01 Preservation | Pass | 53 original Git blobs, 53 audit rows, 19 byte-identical renames and 12 matching ZIP payloads. [Mapping](../RENAMES.md). |
| 02 Structure | Pass | [Index](asset-index.md) links the logo, colour, type, template and guide folders. |
| 03 Naming | Pass | [Rules and exceptions](naming-convention.md). Colourways name artwork before background. |
| 04 SVG | Pass | XML, references, IDs, colours, viewBox, resvg render and embedded logo geometry. |
| 05 Logo | Pass | [Native proofs](../brand/logo/proofs/fidelity.md). Silhouette change is 0.343% stacked, 0.726% horizontal, 0.438% globe. Checked the ® and five upper stems separately. |
| 06 Colour | Pass | Independent three-channel luminance calculation checks all 225 ratios, threshold verdicts, CSS and 15 tokens. Rule colours fail normal body contrast. |
| 07 Type | Pass | Five OFLs, 11 original checksums, 11 desktop instances and six original fonts. Inspected Simplified Chinese and Tamil specimens and template proofs. |
| 08 Posters | Pass | 36 editable sources, 72 PDFs, 39 preview scans. A4, A3 and A2 pages have 3 mm bleed per edge. Each PDF has an explicit TrimBox. |
| 09 Slides | Pass in LibreOffice | 18 native layouts, 22 slides, 22 previews, matching import copy and ten clickable PDF links. No repair request. |
| 10 Banners | Pass | Nine editable sheets, 18 PDFs and 12 previews. Primary MediaBox, CropBox, TrimBox and BleedBox all measure 2131 × 5962 pt. Compared v2 visually with the classic layout. |
| 11 Social | Pass | [109 PNGs](../templates/social/sizes.csv) match 31 sources. Discord overlay zones and LinkedIn quarter-width clearance pass. |
| 12 Handbook | Pass | Eight A4 pages, embedded brand fonts and illustrations, original collaboration statement and local links. |
| 13 Rebuild and QR | Pass | All 497 kit exports matched clean regeneration. All 141 template PDF and PNG scans matched the actual reference QR payload. Campaign results follow below. |
| 14 Hygiene | Pass | No additional Finder files, unexpected symlinks, known key patterns or dependency on paid services. Upstream OFL whitespace is preserved. |
| 15 Decisions | Recorded | See the consolidated list below. |

## First designs

The [HackDev poster and two buntings](../designs/README.md) add 15 files to the export checks. The [review PDF](../designs/review.pdf) opens on an overview with three internal links. Its first page rendered identically to the [overview PNG](../designs/previews/overview.png) at 108 dpi.

- The A3 poster uses the new vector lockup and the original QR at 620 ppi. The TrimBox is 297 × 420 mm on a 303 × 426 mm page. Seven scans cover the two print PDFs, full preview, trimmed PNG, overview and the first two pages of the review PDF.
- Both roll-ups use the stacked MHHC® master and `myhardwarehacking.org`. All four print PDFs have zero raster images. The source files contain no QR group. No code was detected in the four PDFs, two PNGs or two review pages. Poppler independently rendered the outlined sheets with the same scan results.
- The [updated designs](https://github.com/Malaysia-Hardware-Hacking-Community/Media-Kit/tree/media-kit/hackdev-2027/mhhc-media-kit/designs) use a common vector halftone. The print files contain 12,414 dots on the poster and 32,796 per bunting. Bright dots appear only below the website. No text remains in the bunting footers. The poster footer and QR were pixel-identical to the first proof at commit `15934b6`.
- The initial twelve regression tests include altered copy, a valid QR inserted on a bunting, a missing texture layer, unwanted footer text, changed letter spacing, a missing TrimBox, a damaged palette and a missing font dependency. A separate end-to-end repair trial restored a missing sharing image and a changed bunting PDF in a disposable copy. The backup retained the changed bytes.

## Slide library and finished posts

- [PowerPoint library](../slides/README.md) adds two decks, two PDFs, 130 individual presentations, 130 PNGs and a gallery. Each theme has one master with 65 layouts. The eight contents destinations work in the decks and PDFs. The validator checks Office part references and external link preservation in individual slides. Graphic frames keep their native data. The five chart workbooks match the plotted values in each theme. The six editable tables include the Gantt schedule.
- Each standalone PowerPoint opened in Impress and matched its full-deck page pixel for pixel at 72 dpi. The check uses the bundled fonts and a temporary LibreOffice profile. Only slide 65 is deliberately blank. The full image layout shows the entire homepage. Both contact slides retain six destinations.
- The original [posts](../posts/README.md) add 13 editable SVGs and matching PNGs plus a six-page website tour. All six document pages match their PNGs at 96 dpi and link to the corresponding live page. Eight original [website captures](../posts/stills/sources.json) serve as offline inputs. They matched across two consecutive Chromium captures on 31 December 2026. The production revision is unknown.
- The first 512 output hashes stay fixed. These two collections add 292 outputs. The first 19 regression tests cover the earlier cases plus a swapped slide, a missing PowerPoint image, a zero-height screenshot, a changed chart value, a replaced site capture, text covering a screenshot and a repeated carousel export.
- Run `python -B scripts/verify_library.py --render` to repeat the 130 individual opens. Run `python -B scripts/verify_posts.py` for stills, placement and PNG/PDF comparisons. The normal rebuild uses local captures and makes no website requests.

## HackDev BLE CTF briefing

- The [eleven-slide player briefing](../slides/hackdev-ble-ctf/README.md) uses the [HackDev event date and venue](https://hackdev.my/convergence). The host and both setup photographs come from the supplied MHHC Canva presentation. Slides 4 and 5 show one shared ESP32. The original presentation remains unchanged.
- The MHHC-BLE guide and local WAMBLE README at `f91ac53` informed the setup. WAMBLE supports Windows and macOS. The project reports more live testing on macOS and some challenges require Linux and BlueZ. [WHAD’s compatibility note](https://whad.io/install.html) lists macOS and Linux. WHAD also requires [compatible hardware](https://whad.readthedocs.io/en/latest/device/compat.html). No live radio or hardware test was part of this release.
- The eight Easy, eight Medium and four Hard challenges start at 100, 250 and 500 points respectively. The organizer set a minimum of 10 points per challenge. [CTFd dynamic scoring](https://docs.ctfd.io/docs/custom-challenges/dynamic-value/) also updates earlier solves. First place on the official CTFd leaderboard wins. HackDev will confirm the first-place prize. There is no cash or board giveaway. The reviewed importer still specifies fixed awards. This kit does not configure CTFd or verify the live event.
- Only toolkit and BLE documentation are permitted during play. The slide 9 link and QR open the [Silicon Labs GATT reference](https://docs.silabs.com/bluetooth/4.0/bluetooth-general-gatt-protocol/). The deck avoids linking players to challenge material. The end card keeps the [MHHC website](https://myhardwarehacking.org/), LinkedIn and Discord under “After the CTF”. Both social destinations match the community homepage. The Discord invite identified MHHC. LinkedIn declined the automated visit with HTTP 999, so its live page remains unverified.
- The packaged PowerPoint reopened in Impress. All eleven pages matched the PDF pixel for pixel at 72 dpi. PDF syntax checks passed. The QR decoded at 640 × 360, 960 × 540, 1280 × 720 and 1920 × 1080. Native PowerPoint display, Canva import and physical projector scanning remain unverified.
- Run `python -B scripts/verify_briefing.py` to check editable fields, notes, setup photos, eight contents links, nine return links, scores, rules, toolkit choices, the documentation QR and three closing links. The 22 regression tests include incorrect platform assignments, changed scores, missing winning conditions, stale rules and misplaced QR codes. The briefing adds 13 generated files. Only the slide library index changed among the earlier 804 exports.

## Blank post and Story backgrounds

The [background pack](../posts/backgrounds/README.md) adds 17 exports. The eight opaque PNGs match their editable SVGs. The ZIP contains exactly those eight PNGs. Each SVG contains a title, a solid surface and a halftone. The tests also compare the ink and paper Story and portrait PNGs with the corresponding layers in the published artwork.

## Up or down? · MHHC Stories

- The [four editions](../posts/README.md#up-or-down--six-stories) each contain six 1080 × 1920 PNGs, six editable SVGs, a PNG-only ZIP and a PDF. The original English files retain their checksums. The Malay, Simplified Chinese and Tamil editions add 42 exports. Each ZIP ends with the CyberDSA booth photo on frame 06. Each PDF page matches its PNG at 96 dpi.
- The [rotary encoder bench and booth card](../posts/stills/sources.json) matched across two Chromium captures per language on 31 December 2026. The eight earlier website images remain unchanged. All four booth cards retain the event credit and number 6041. Both pictogram sheets matched the website source at `4ba0376`.
- Inkscape opened the editable frames with the kit fonts. Selecting Noto Sans SC and Noto Sans Tamil directly preserved their display weights. The Tamil signal headline starts with Tamil text to avoid a collision in the mixed-script raster rendering. The tests check font coverage, headline treatment, 12 px of space around the diagrams, and 250 px above and 280 px below the content. In-app controls can vary by device.
- The ZIP and PDF syntax checks passed. A 390 × 844 browser loaded all 16 distinct PDF destinations in the intended language. Each Sandbox opened the encoder build in 3D. Each homepage displayed the booth card and a Discord invitation. These checks cover rendering and destinations. A native-speaker review of the copy is still open.
- The 31 regression tests include a reversed ZIP, links to the wrong page or language, misplaced labels, missing glyphs and unwanted content on a blank background. Run `node posts/capture.mjs` to check 16 captures offline and `python -B scripts/verify_stories.py` to check the rendered sequences.

## Volunteer disclaimer

The [volunteer post](../posts/README.md#volunteer-disclaimer) uses the 1080 × 1350 ink background. The validator checks the wording and rejects graphics over the halftone. All ten lines fit within a centered square crop in both the PNG and Inkscape.

## Reproduction

Run the [verification commands](../README.md#verify-and-rebuild) from the kit directory. The tested environment used CPython 3.14.10 with [pinned packages](../requirements.txt), Potrace 1.16, SVGO 4.1.0, Inkscape 1.4.4, Cairo 1.18.6, LibreOffice 26.8.3.1 and Poppler 26.11.0. The scripts use the bundled static fonts. Byte stability applies to this toolchain.

```text
PASS 53 baseline blobs, 19 renames and 12 archive entries
PASS 97 logo exports, three silhouettes, registered mark, five globe stems and favicon
PASS 15 tokens, 225 contrast pairs, five licensed families and 11 desktop faces
PASS 45 sheets, 90 PDFs, 141 QR scans including six additional locale previews
PASS 18 native layouts, 22 slides, 22 previews, both deck copies and ten PDF links
PASS 31 social sources and 109 PNGs, platform limits and reserved areas
PASS HackDev poster and two QR-free roll-ups, vector halftones, logo, date, URL, lettering, review links and seven poster QR scans
PASS 65 layouts per theme, 130 standalone PPTX files and previews, editable tables, chart workbooks and PDF links
PASS 16 website captures, eight blank backgrounds, 14 editable posts, 14 PNGs and six carousel PDF pages
PASS 11 HackDev slides, notes, navigation, setup photos, toolkits, scores, winner, BLE documentation QR and end card
PASS six ordered Stories in four languages, glyphs, mobile margins, linked PDFs and matching upload ZIPs
PASS 892 reviewed file hashes
```

The supplied QR in malaysiahardwarehacking.png encodes [a Linktree redirect](https://linktr.ee/qr/ebdfe52f-1db1-4280-9c43-04b14bb833bd). On 31 December 2026 a live GET returned HTTP 302 to `https://linktr.ee/myhardwarehacking?utm_source=qr_code`, followed by HTTP 200. Offline checks verify the exact encoded URL and the image bytes. A future redirect change requires a live check before printing.

## Defects addressed

- High. Two-colour name swaps could reverse the artwork twice. Verified blobs, measured alpha-masked luminance at every icon size, and used a single mapping for the corrected copies.
- High. A trial deck check accepted a staging copy. Validation now opens only the release files. A negative test removes the deck in a temporary kit.
- Medium. The QR caption crossed the proposed A4 safe margin. Moved it inward. The original QR margin was small, so each placed image now has an additional white plate.
- Medium. In preliminary slide exports, hyperlinks were dark on dark and some target addresses changed. The dark mapping now sets link colours and all ten targets are verified.
- Medium. The first PDF build used absolute image paths to name resources. Embedding the image bytes in the handbook render fixed the hash mismatch across directories.
- Medium. Parallel Inkscape jobs failed on the shared desktop bus. Each headless process now runs without that bus. One thread renders the PDF previews. A clean build reproduced all 497 kit files.
- Medium. At 0.045 em tracking the extra-bold E and V touched. The final proof uses 0.10 em across Latin campaign titles. The validator checks the ink gaps between all seven HACKDEV letters and all eleven CONVERGENCE letters in both outlined event sheets.
- Medium. The initial poster TrimBox included bleed. The exporter now derives it from the trim guide and checks four page boxes on each PDF.
- Medium. A clean install without uharfbuzz packed the GPOS and GSUB tables differently in all eleven desktop fonts. The build now pins uharfbuzz 0.57.0 and explicitly requires the HarfBuzz repacker. The artwork and reviewed hashes were unchanged.
- Low. Random names for the placed PDF pages changed otherwise identical proofs. Stable resource names fixed repeatability without changing the rendered overview.
- Medium. The locale preview renderer needed explicit 96 dpi for millimetres. The brand checker now tests Chinese and Tamil coverage directly. The Discord background was moved clear of the top overlay.
- Low. LibreOffice emitted tagging diagnostics on both the sample and a stock deck. PDF syntax, visible content and links passed. Accessibility tagging was not certified.

## Decisions for Gabe and the printer

- PROPOSED – needs Gabe's approval. [Logo clearspace and minimum sizes](../brand/logo/logo-usage-specs.md), [type scale](../brand/typography/type-scale.md), 0.099 em Michroma stroke and 0.10 em tracking based on the Canva artwork, 10 mm poster safe area and 30 mm minimum A4 QR.
- PROPOSED – confirm with the printer. 3 mm bleed, 50 mm side clearance, 100 mm roll-up stand overlap, 100–150 ppi or higher for large-format images, and the 800 and 850 mm alternate widths.
- MISSING – decision needed. Confirm actual stand coverage, printer marks, bleed, final horizontal size, file format, ICC profile, proof, CMYK or PDF/X and any rich black recipe. The 3000 × 1000 mm horizontal sheet is a PLACEHOLDER SIZE.
- MISSING – decision needed. Decide whether to remove tracked Finder metadata or the duplicate ZIP in the original collection. Confirm M0DUL0 and any additional third-party usage terms. No accent is defined. Confirm whether a separate branded Discord banner is wanted.
- PROPOSED – keep the left quarter of the LinkedIn cover clear. Exact platform overlap is UNVERIFIED. Discord announcement size is UNVERIFIED. Icon and scheduled-event sizes are UNVERIFIED and omitted.
- UNVERIFIED – needs manual check. Native PowerPoint rendering, Google Slides import and font availability, physical proofs and installed stand coverage.
