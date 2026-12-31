# MHHC media kit QA

The release is isolated under `mhhc-media-kit/`. P01–P11 use local branches in sequence. The 19 approved corrections apply to copies inside [assets](../assets/). Every baseline path is intact. No push, upload or merge was made.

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
| 08 Posters | Pass | 36 editable sources, 72 PDFs, 39 preview scans. A4, A3 and A2 pages have 3 mm bleed per edge. |
| 09 Slides | Pass in LibreOffice | 18 native layouts, 22 slides, 22 previews, matching import copy and ten clickable PDF links. No repair request. |
| 10 Banners | Pass | Nine editable sheets, 18 PDFs and 12 previews. Primary MediaBox, CropBox, TrimBox and BleedBox all measure 2131 × 5962 pt. Compared v2 visually with the classic layout. |
| 11 Social | Pass | [109 PNGs](../templates/social/sizes.csv) match 31 sources. Discord overlay zones and LinkedIn quarter-width clearance pass. |
| 12 Handbook | Pass | Eight A4 pages, embedded brand fonts and illustrations, original collaboration statement and local links. |
| 13 Rebuild and QR | Pass | All 497 kit exports matched clean regeneration. All 141 scans of the print PDFs and PNGs matched the actual reference QR payload. |
| 14 Hygiene | Pass | No additional Finder files, unexpected symlinks, known key patterns or dependency on paid services. Upstream OFL whitespace is preserved. |
| 15 Decisions | Recorded | See the consolidated list below. |

## Reproduction

Run the [verification commands](../README.md#verify-and-rebuild) from the kit directory. The tested environment used CPython 3.14.10 with [pinned packages](../requirements.txt), Potrace 1.16, SVGO 4.1.0, Inkscape 1.4.4, Cairo 1.18.6, LibreOffice 26.8.3.1 and Poppler 26.11.0. The scripts use the bundled static fonts. Byte stability applies to this toolchain.

```text
PASS 53 baseline blobs, 19 renames and 12 archive entries
PASS 97 logo exports, three silhouettes, registered mark, five globe stems and favicon
PASS 15 tokens, 225 contrast pairs, five licensed families and 11 desktop faces
PASS 45 sheets, 90 PDFs, 141 QR scans including six additional locale previews
PASS 18 native layouts, 22 slides, 22 previews, both deck copies and ten PDF links
PASS 31 social sources and 109 PNGs, platform limits and reserved areas
```

The supplied QR in malaysiahardwarehacking.png encodes [a Linktree redirect](https://linktr.ee/qr/ebdfe52f-1db1-4280-9c43-04b14bb833bd). On 31 December 2026 a live GET returned HTTP 302 to `https://linktr.ee/myhardwarehacking?utm_source=qr_code`, followed by HTTP 200. Offline checks verify the exact encoded URL and the image bytes. A future redirect change requires a live check before printing.

## Defects addressed

- High. Two-colour name swaps could reverse the artwork twice. Verified blobs, measured alpha-masked luminance at every icon size, and used a single mapping for the corrected copies.
- High. A trial deck check accepted a staging copy. Validation now opens only the release files. A negative test removes the deck in a temporary kit.
- Medium. The QR caption crossed the proposed A4 safe margin. Moved it inward. The original QR margin was small, so each placed image now has an additional white plate.
- Medium. In preliminary slide exports, hyperlinks were dark on dark and some target addresses changed. The dark mapping now sets link colours and all ten targets are verified.
- Medium. The first PDF build used absolute image paths to name resources. Embedding the image bytes in the handbook render fixed the hash mismatch across directories.
- Medium. Parallel Inkscape jobs failed on the shared desktop bus. Each headless process now runs without that bus. One thread renders the PDF previews. A clean build reproduced all 497 kit files.
- Medium. The locale preview renderer needed explicit 96 dpi for millimetres. The brand checker now tests Chinese and Tamil coverage directly. The Discord background was moved clear of the top overlay.
- Low. LibreOffice emitted tagging diagnostics on both the sample and a stock deck. PDF syntax, visible content and links passed. Accessibility tagging was not certified.

## Decisions for Gabe and the printer

- PROPOSED – needs Gabe's approval. [Logo clearspace and minimum sizes](../brand/logo/logo-usage-specs.md), [type scale](../brand/typography/type-scale.md), 0.099 em Michroma treatment based on the Canva artwork, 10 mm poster safe area and 30 mm minimum A4 QR.
- PROPOSED – confirm with the printer. 3 mm bleed, 50 mm side clearance, 100 mm roll-up stand overlap, 100–150 ppi or higher for large-format images, and the 800 and 850 mm alternate widths.
- MISSING – decision needed. Confirm actual stand coverage, printer marks, bleed, final horizontal size, file format, ICC profile, proof, CMYK or PDF/X and any rich black recipe. The 3000 × 1000 mm horizontal sheet is a PLACEHOLDER SIZE.
- MISSING – decision needed. Decide whether to remove tracked Finder metadata or the duplicate ZIP in the original collection. Confirm M0DUL0 and any additional third-party usage terms. No accent is defined. Confirm whether a separate branded Discord banner is wanted.
- PROPOSED – keep the left quarter of the LinkedIn cover clear. Exact platform overlap is UNVERIFIED. Discord announcement size is UNVERIFIED. Icon and scheduled-event sizes are UNVERIFIED and omitted.
- UNVERIFIED – needs manual check. Native PowerPoint rendering, Google Slides import and font availability, physical proofs and installed stand coverage.
