"""Compare original Git blobs, corrected copies, every icon frame and the sticker ZIP."""

import re
import subprocess
from zipfile import ZipFile

from PIL import Image, ImageStat
from rebuild import checksum
from verify_artwork import check

BASE = "47add2aadd572b19555524a253faded3925a76bb"


def pixels(path):
    with Image.open(path) as img:
        images = [img]
        if img.format == "ICO":
            check(img.ico.sizes() == {(16, 16), (32, 32), (48, 48)}, path, "icon sizes")
            images = [img.ico.getimage(size) for size in img.ico.sizes()]
        for frame in images:
            alpha = frame.convert("RGBA").getchannel("A")
            mask = alpha.point(lambda a: 255 if a >= 128 else 0)
            check(
                mask.getbbox() and alpha.getextrema()[0] == 0,
                path,
                "missing visible or transparent pixels",
            )
            value = ImageStat.Stat(frame.convert("L"), mask).mean[0]
            check(
                value > 180 if "White" in path.name else value < 60,
                path,
                f"wrong artwork at {frame.size}",
            )


def validate(root):
    repo = root.parent
    listing = subprocess.check_output(["git", "ls-tree", "-r", BASE], cwd=repo, text=True)
    entries = {
        name: info.split()[2] for info, name in (line.split("\t", 1) for line in listing.splitlines())
    }
    actual = subprocess.check_output(
        ["git", "hash-object", "--no-filters", "--stdin-paths"],
        cwd=repo,
        input="".join(f"{p}\n" for p in entries),
        text=True,
    ).splitlines()
    audit = (root / "docs/audit.md").read_text()
    rows = re.findall(r"^\| `([^`]+)` \| `([^`]+)` \| .*?\| `([0-9a-f]{64})` \|$", audit, re.MULTILINE)
    check(
        BASE in audit and len(rows) == 53 and {r[0] for r in rows} == set(entries), "audit.md", "coverage"
    )
    renames = (root / "RENAMES.md").read_text()
    changes = re.findall(
        r"^\| `([^`]+)` \| `([^`]+)` \| [^|]+ \| `(\w+)` \| `(\w+)` \|$", renames, re.MULTILINE
    )
    mapping = {old: new for old, new, _, _ in changes}
    check(len(mapping) == len(set(mapping.values())) == 19, "RENAMES.md", "expected 19 unique renames")
    for (name, blob), value in zip(entries.items(), actual, strict=True):
        check(blob == value, name, "original differs from baseline")
    for old, cur, digest in rows:
        check(checksum(repo / old) == digest, old, "audit SHA-256")
        dest = (
            "../" + old
            if (repo / old).name in (".DS_Store", "README.md")
            else "assets/" + mapping.get(old, old)
        )
        check(cur == dest and (root / cur).resolve().is_relative_to(repo), cur, "audit path")
        if old != "MHHC_Stickers.zip":
            check(checksum(root / cur) == digest, cur, "corrected bytes")
    for old, new, digest, blob in changes:
        file = root / "assets" / new
        check(entries[old] == blob and checksum(file) == digest, new, "rename hashes")
        if old.endswith(".jpg"):
            check(new.endswith(".png") and Image.open(file).format == "PNG", new, "incorrect extension")
        else:
            pixels(file)
        if old not in mapping.values():
            check(not (root / "assets" / old).exists(), old, "stale name")
    archive = "MHHC_Stickers.zip"
    sticker = dict(re.findall(r"^\| `([^`]+)` \| `([^`]+)` \|$", renames, re.MULTILINE))
    with ZipFile(repo / archive) as original, ZipFile(root / "assets" / archive) as copy:
        expected = [sticker.get(n, n) for n in original.namelist()]
        check(
            len(sticker) == 4 and len(set(expected)) == 12 and expected == copy.namelist(),
            archive,
            "entries",
        )
        for name, other in zip(original.namelist(), expected):
            data = copy.read(other)
            check(original.read(name) == data, other, "ZIP payload changed")
            if other.startswith("MHHC_Stickers/") and other.endswith(".png"):
                check(data == (root / "assets" / other).read_bytes(), other, "sticker mismatch")
    check(
        (root / "README.md").read_bytes().startswith((repo / "README.md").read_bytes()),
        "README.md",
        "original text",
    )
    return f"{len(entries)} baseline blobs, 19 renames and 12 archive entries"
