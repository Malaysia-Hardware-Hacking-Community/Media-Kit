"""Build desktop fonts from the pinned Google Fonts originals."""

import hashlib
import json
import shutil
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables.otBase import USE_HARFBUZZ_REPACKER
from fontTools.varLib.instancer import instantiateVariableFont

TYPE = Path(__file__).resolve().parents[1] / "brand/typography"
FONTS = TYPE / "fonts"


def name_instance(font, family, weight):
    style = {400: "Regular", 700: "Bold"}.get(weight, str(weight))
    desktop = family if weight in (400, 700) else f"{family} {weight}"
    postscript = family.replace(" ", "") + "-" + style
    names = font["name"]
    fields = {
        1: desktop,
        2: "Bold" if weight == 700 else "Regular",
        3: f"{names.getDebugName(5)};MHHC;{postscript}",
        4: f"{family} {style}",
        6: postscript,
        16: family,
        17: style,
    }
    names.removeNames(nameID=25)
    for key, value in fields.items():
        names.setName(value, key, 3, 1, 0x409)
    # Desktop apps use the style-link flags as well as the weight class.
    table = font["OS/2"]
    table.fsSelection = (table.fsSelection & ~0x60) | (0x20 if weight == 700 else 0x40)
    font["head"].macStyle = 1 if weight == 700 else 0


def main():
    originals = {
        p.relative_to(FONTS).as_posix()
        for p in FONTS.glob("*/*")
        if p.suffix == ".ttf" or p.name == "OFL.txt"
    }
    for row in (FONTS / "SHA256SUMS").read_text().splitlines():
        digest, filename = row.split("  ")
        if (
            filename not in originals
            or hashlib.sha256((FONTS / filename).read_bytes()).hexdigest() != digest
        ):
            raise ValueError(f"Missing, changed or duplicate original: {filename}")
        originals.remove(filename)
    if originals:
        raise ValueError(f"Untracked originals: {sorted(originals)}")

    families = json.loads((TYPE / "typography.json").read_text())["families"]
    for slug, spec in families.items():
        folder = FONTS / slug
        if "SIL Open Font License, Version 1.1" not in (folder / "OFL.txt").read_text():
            raise ValueError(f"Check the licence for {slug}")
        with TTFont(folder / spec["file"]) as source:
            cmap = source.getBestCmap()
            assert ord("®") in cmap and ord("A") in cmap, slug
            assert (ord("马") in cmap) == (slug == "noto-sans-sc"), slug
            assert (ord("த") in cmap) == (slug == "noto-sans-tamil"), slug
        if "static" not in spec:
            continue
        target = FONTS / "static" / slug
        target.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(folder / "OFL.txt", target / "OFL.txt")
        for weight in spec["static"]:
            font = TTFont(folder / spec["file"], recalcTimestamp=False)
            font.cfg[USE_HARFBUZZ_REPACKER] = True
            axes = {"wght": weight}
            if "wdth" in spec:
                axes["wdth"] = spec["wdth"]
            instantiateVariableFont(font, axes, inplace=True)
            name_instance(font, spec["family"], weight)
            output = target / f"{spec['family'].replace(' ', '')}-{weight}.ttf"
            font.save(output)
            with TTFont(output) as check:
                assert "fvar" not in check and check["OS/2"].usWeightClass == weight, output
                assert check["OS/2"].usWidthClass == 5, output
            print(output.name, axes, output.stat().st_size, "bytes", flush=True)

    sizes = [p.stat().st_size for p in FONTS.rglob("*.ttf")]
    if max(sizes) >= 50 * 1024**2:
        raise ValueError("Check the font sizes against the 50 MiB repository warning")
    print(f"{len(sizes)} fonts, {sum(sizes):,} bytes")


if __name__ == "__main__":
    main()
