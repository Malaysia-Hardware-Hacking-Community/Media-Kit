# File names

Use lowercase ASCII and hyphens. Name the artwork first, then its background. Use `black-on-transparent`, `white-on-transparent`, `black-on-white`, `white-on-black`, `black-on-paper` or `white-on-ink`. Avoid bare black, white, regular and inverted. Use `neutral` for backgrounds without artwork.

- Logos follow `mhhc-<asset>[-<variant>]-<colourway>[-<size>].<ext>`. Use logo for the stacked MHHC® lockup, logo-horizontal for the official revised lockup without MHHC® below the globe, and mark for the globe. Other assets are favicon, wordmark, qr and m0dul0. Reserve full, mono and outline for actual variants. A raster width is written as `2048w`. One example is `mhhc-logo-full-black-on-transparent.svg`.
- Templates follow `mhhc-<type>-<size>-<description>-<colourway>[-<locale>].<ext>`. Print sizes include `a3`, `800x2000mm` and `2131x5962pt`. Social files include pixel dimensions such as `1512x256`. Put en, ms, zh or ta last for separate exports. A source with four language layers needs no suffix.
- An individual slide uses the same number and purpose for its PowerPoint and PNG. For example, `slides/dark/01-main-slide.pptx` pairs with `slides/dark/previews/01-main-slide.png`. The folder names the theme.
- For finished posts, match each PNG to its SVG under `src/`. Carousel and Story filenames begin with the two-digit reading order. The matching Story ZIP and PDF share a descriptive name. The website stills retain short page names, with `-mobile` for the phone view.
- Keep legacy horizontal traces in `brand/logo/src/legacy/` if ever needed. Only the revised horizontal lockup belongs in new designs.
- Original and corrected historical names under assets, fonts, documentation, scripts, proofs, diagrams, previews, checksum lists, colour and typography data, website favicon files, slide decks and fixed banner filenames keep their source or task-specific names. Use descriptive lowercase names where possible.
