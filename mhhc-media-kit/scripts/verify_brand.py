"""Compare DTCG, CSS, WCAG ratios and the desktop faces with the pinned website roles."""

import json
import re

from fontTools.ttLib import TTFont
from rebuild import checksum
from verify_artwork import check

LIGHT = {"ink": "101010", "paper": "f4f4f4", "soft": "e6e6e6", "dim": "444444", "rule": "aaaaaa"}
DARK = {"ink": "ececec", "paper": "101010", "soft": "202020", "dim": "bcbcbc", "rule": "787878"}
NAMED = {
    "logo": {"black": "000000", "white": "ffffff"},
    "observed": {"border": "686868", "selection": "3b3b3b", "favicon": "222222"},
}
STATIC = {
    "archivo": [400, 550, 590, 610, 700],
    "martian-mono": [400],
    "noto-sans-sc": [400, 700],
    "noto-sans-tamil": [400, 620, 700],
}


def contrast(a, b):
    def lum(hex6):
        acc = 0.0
        for i, w in ((0, 0.2126), (2, 0.7152), (4, 0.0722)):
            s = int(hex6[i : i + 2], 16) / 255
            acc += w * (s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4)
        return acc

    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def validate(root):
    base = root / "brand/color"
    data = json.loads((base / "tokens.json").read_text())
    css = (base / "tokens.css").read_text()
    expected = {"light": LIGHT, "dark": DARK, **NAMED}
    check(set(data) == set(expected), base, "token groups")
    colors = {}
    for group, values in expected.items():
        check(set(values) == set(data[group]), base, group)
        for name, hx in values.items():
            token = data[group][name]
            check(
                token["$description"]
                and token["$type"] == "color"
                and token["$value"]
                == {
                    "colorSpace": "srgb",
                    "hex": "#" + hx,
                    "components": [n / 255 for n in bytes.fromhex(hx)],
                },
                base / "tokens.json",
                name,
            )
            block = ".mhhc-dark" if group == "dark" else ":root"
            var = group + "-" + name if group in NAMED else name
            check(
                f"--mhhc-{var}: #{hx};" in css.split(block + " {")[1].split("}")[0],
                base / "tokens.css",
                var,
            )
            colors[f"{group}.{name}"] = hx
    table = base / "contrast.md"
    seen = set()
    for line in table.read_text().splitlines():
        if not re.match(r"^\| [a-z]+\.", line):
            continue
        fg, bg, value, *ratings = line.strip("|").strip().split(" | ")
        ratio = contrast(colors[fg], colors[bg])
        check(
            (fg, bg) not in seen
            and value == f"{ratio:.2f}"
            and ratings == ["Pass" if ratio >= n else "Fail" for n in (4.5, 3, 3)],
            table,
            fg + " on " + bg,
        )
        seen.add((fg, bg))
    check(len(seen) == len(colors) ** 2, table, "incomplete contrast matrix")
    types = root / "brand/typography"
    spec = json.loads((types / "typography.json").read_text())
    fonts = types / "fonts"
    originals = {p.relative_to(fonts).as_posix() for p in fonts.glob("*/*") if p.is_file()}
    check(len(originals) == 11, fonts, "original font and licence count")
    for line in (fonts / "SHA256SUMS").read_text().splitlines():
        digest, filename = line.split("  ")
        check(filename in originals and checksum(fonts / filename) == digest, fonts, filename)
        originals.remove(filename)
    check(not originals, fonts, "missing original hash")
    for slug in ("michroma", *STATIC):
        license = fonts / slug / "OFL.txt"
        check("SIL Open Font License, Version 1.1" in license.read_text(), license, "missing OFL")
        face = spec["families"][slug]
        check((fonts / slug / face["file"]).is_file(), slug, "missing face")
        with TTFont(fonts / slug / face["file"]) as font:
            chars = font.getBestCmap()
            check(
                ord("®") in chars
                and (ord("马") in chars) == (slug == "noto-sans-sc")
                and (ord("த") in chars) == (slug == "noto-sans-tamil"),
                slug,
                "glyph coverage",
            )
        if slug in STATIC:
            folder = fonts / "static" / slug
            check((folder / "OFL.txt").read_bytes() == license.read_bytes(), folder, "licence copy")
            check(STATIC[slug] == face["static"], slug, "desktop weights")
            for weight in STATIC[slug]:
                file = folder / (face["family"].replace(" ", "") + f"-{weight}.ttf")
                with TTFont(file) as font:
                    check(
                        "fvar" not in font
                        and font["OS/2"].usWeightClass == weight
                        and font["OS/2"].usWidthClass == 5,
                        file,
                        "static instance",
                    )
    for key, family in [
        ("en", "Archivo"),
        ("ms", "Archivo"),
        ("zh", "Noto Sans SC"),
        ("ta", "Noto Sans Tamil"),
    ]:
        check(family in spec["locales"][key]["stack"], types, key)
    return (
        f"{len(colors)} tokens, {len(seen)} contrast pairs, five licensed families and 11 desktop faces"
    )
