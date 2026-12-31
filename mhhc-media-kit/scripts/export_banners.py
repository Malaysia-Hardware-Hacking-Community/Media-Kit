"""Export the editable sheets at their page sizes with non-printing guides removed."""

from artwork import export_print, locale_png
from build_banners import BANNERS

if __name__ == "__main__":
    export_print(BANNERS, dpi=30)
    example = BANNERS / "src/mhhc-rollup-2131x5962pt-event-white-on-ink.svg"
    for code in ("ms", "zh", "ta"):
        (BANNERS / f"previews/{example.stem}-{code}.png").write_bytes(locale_png(example, code, 888))
