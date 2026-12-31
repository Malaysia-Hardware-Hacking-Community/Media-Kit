# Event, recruitment and workshop posters

[Editable SVGs](src/) · [Print PDFs](pdf/) · [Outlined PDFs](outlined/) · [Previews](previews/) · [Printer notes](PRINT-NOTES.md)

Each layout comes in A4, A3 and A2, in portrait and landscape, on light and dark backgrounds. The 36 templates share a ruled header, a separate globe and a Linktree QR with a white margin.

1. [Install the fonts](../../brand/typography/README.md). Save a copy of an SVG outside the generated folders. In Inkscape open **Layers and Objects**.
2. Show one language and hide the other three. English is visible initially. The English, Bahasa Melayu, 简体中文 and தமிழ் layers include editable placeholders. Replace all brackets, labels and the language sample. The two-letter prefixes identify untranslated fields.
3. Edit title, subtitle, details and footer separately. Keep the URL short. The [Canva treatment](../../brand/typography/README.md#match-the-canva-lettering) is for Latin titles. Use the appropriate Noto display weight without a stroke for Chinese and Tamil titles. Recheck line breaks and margins.
4. Keep the QR plate clear. It opens the community Linktree through the redirect in the original file. Put event registration in its own link field.
5. Export the page with guides hidden. In the kit, run `python scripts/export_posters.py` to export existing sources. Adding `--build` replaces the 36 standard SVGs with blank templates. Keep custom designs separate.

The A4 dark event sheet has three extra locale proofs. For a print run, follow the [preflight checklist](PRINT-NOTES.md).
