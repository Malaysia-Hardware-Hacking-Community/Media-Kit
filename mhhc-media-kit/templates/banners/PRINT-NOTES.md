# Roll-ups and horizontal banners

[Editable SVGs](src/) · [Live PDFs](pdf/) · [Outlined PDFs](outlined/) · [Previews](previews/)

| Format | Page size | Source and status |
|---|---|---|
| Primary roll-up | 2131 × 5962 pt, about 751.77 × 2103.26 mm | Decided by the [vendor blank](../../assets/Roll_Up_76cm_W_x_200_cm_H_%20MHHC_Bunting_Design_BLANK.pdf). The nominal product name is 76 × 200 cm. |
| Alternate roll-ups | 800 × 2000 and 850 × 2000 mm | PROPOSED – confirm with printer. The [vendor size guide](https://www.mycustomstickers.com.my/roll-up-banner-size-guide-malaysia) also lists 60 and 120 cm widths, omitted here. |
| Horizontal banner | 3000 × 1000 mm | PLACEHOLDER SIZE. The actual size is MISSING – decision needed. |

The classic sheet follows the [v2 arrangement](../../assets/MHHC_Standard/Roll_Up_76cm_W_x_200_cm_H_%20MHHC_Bunting_Designv2.pdf) with revised horizontal logos above and below the stacked MHHC® mark and QR. Its 240 mm QR is smaller to preserve 106 ppi. Event sheets have four language layers. The QR in these templates opens the MHHC Linktree. The classic sheet contains no live type.

## Edit

1. Install [the fonts](../../brand/typography/README.md). In Inkscape select one visible language. Replace the language sample and all bracketed fields. Use the locale display font for translated titles.
2. Keep the artwork clear of the guides. Preserve the QR margin and check the website and other links before printing.
3. Run `python scripts/export_banners.py` to render the SVG sources. The build command `python scripts/build_banners.py --width 3000 --height 1000` replaces all standard sources and sets horizontal dimensions in mm. Save custom copies separately.

## Printer checklist

PROPOSED – needs Gabe's approval. Allow a 3 mm bleed guide inside the page, 50 mm safe margins and 100 mm bottom stand overlap on roll-ups. The full background reaches the outer edge. No added bleed or crop marks. Use vector artwork and 100–150 ppi or better for placed images. Check QR scans at viewing distance.

The blank defines no separate bleed, trim or stand dimensions. MISSING – decision needed. Confirm the final page, bleed, safe zones, bottom stand overlap, material, file format, colour mode and proof with the printer. All exports are RGB. Ask about K-only artwork, PDF/X and ICC profiles before any CMYK conversion in [Scribus](https://www.scribus.net/).
