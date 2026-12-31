"""Read-only release validation. Run from any directory. Fail on any discrepancy."""

import re
import sys
from urllib.parse import unquote

import pymupdf
from artwork import ROOT
from PIL import Image
from rebuild import compare, release
from verify_artwork import (
    check,
    designs,
    logos,
    read_svg,
    scan,
    sheet,
    sheet_matrix,
    social,
    template,
)


def inventory():
    for item in (
        "README.md",
        "RENAMES.md",
        "docs/qa-report.md",
        "docs/asset-index.md",
        "docs/naming-convention.md",
        "docs/audit.md",
        "designs/README.md",
        "slides/README.md",
        "slides/hackdev-ble-ctf/README.md",
        "posts/README.md",
        "posts/backgrounds/README.md",
        "posts/website/stories/README.md",
        "posts/website/stories/ms/README.md",
        "posts/website/stories/zh/README.md",
        "posts/website/stories/ta/README.md",
        "guidelines/brand-guidelines.md",
        "brand/logo/proofs/fidelity.md",
        "brand/logo/logo-usage-specs.md",
        "templates/social/README.md",
    ):
        check((ROOT / item).is_file(), item, "missing release document")
    links = 0
    for file in ROOT.rglob("*"):
        name = file.relative_to(ROOT)
        if name.parts[0] in (".audit", ".venv", "node_modules") or "__pycache__" in name.parts:
            continue
        check(not file.is_symlink(), name, "unexpected symlink")
        check(
            file.name not in (".DS_Store", "__MACOSX", "Thumbs.db", ".env")
            and file.suffix not in (".pem", ".key", ".tmp"),
            name,
            "unexpected private or temporary file",
        )
        if not file.is_file():
            continue
        if name.parts[0] != "assets" and "fonts" not in name.parts:
            check(
                file.name in ("README.md", "RENAMES.md", "PRINT-NOTES.md")
                or re.fullmatch(r"[a-z0-9._-]+", file.name),
                name,
                "filename",
            )
            if file.name.startswith("mhhc-") and "favicon" not in file.name and "slides" not in file.name:
                check(
                    re.search(
                        r"-(?:black-on-(?:transparent|white|paper)|white-on-(?:transparent|black|ink)|neutral)(?:-|\.)",
                        file.name,
                    ),
                    name,
                    "colourway missing",
                )
        if file.suffix in (".md", ".py", ".json", ".css", ".svg"):
            check(
                not re.search(
                    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{36}|AKIA[A-Z0-9]{16}",
                    file.read_text(),
                ),
                name,
                "possible credential",
            )
        if file.suffix == ".md":
            for dest in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if dest.startswith(("https://", "http://")):
                    continue
                target = (file.parent / unquote(dest.split("#")[0])).resolve()
                check(target.is_relative_to(ROOT.parent) and target.exists(), name, f"broken link {dest}")
                links += 1
    for file in ("docs/audit.md", "docs/asset-index.md", "guidelines/brand-guidelines.md"):
        content = (ROOT / file).read_text()
        check(
            "Revised_MHHC_Banner_*" in content
            and "MHHC_Banner_Logo_*" in content
            and "legacy" in content,
            file,
            "official and legacy status",
        )
    with pymupdf.open(ROOT / "guidelines/brand-guidelines.pdf") as guide:
        check(
            len(guide) == 8 and all(page.get_text().strip() for page in guide), guide.name, "page count"
        )
        text = "".join(page.get_text() for page in guide)
        check(
            "简体中文" in text and "தமிழ்" in text and "PROPER COLLABORATION" in text,
            guide.name,
            "locale or attribution missing",
        )
        check(
            guide[2].get_images() and guide[7].get_images() and guide[0].get_drawings(),
            guide.name,
            "illustrations missing",
        )
    return f"{links} internal links, names, attribution, eight handbook pages and file hygiene"


def vectors():
    count = 0
    for directory in ("brand", "templates", "guidelines", "designs", "slides"):
        for path in sorted((ROOT / directory).rglob("*.svg")):
            svg = read_svg(path)
            if directory in ("templates", "designs") and path.parent.name == "src":
                template(path, svg)
            count += 1
    return (
        f"{count} SVGs parsed and rendered, local references, live text colours, guides and logo geometry"
    )


def print_sheets():
    count = 0
    for section, name, size in sheet_matrix():
        sheet(ROOT / "templates" / section, name, size)
        count += 1
    extra = 0
    for section in ("posters", "banners"):
        for p in (ROOT / "templates" / section / "previews").glob("*-ink-??.png"):
            scan(Image.open(p), p)
            extra += 1
    check(extra == 6, "previews", "language proofs missing")
    return f"{count} sheets, {2 * count} PDFs, {3 * count + extra} QR scans including six additional locale previews"


def exports():
    expected = release()
    changed = compare(expected, ROOT)
    check(not changed, "exports", "missing or changed\n" + "\n".join(map(str, changed)))
    return f"{len(expected)} reviewed file hashes"


if __name__ == "__main__":
    import verify_baseline
    import verify_brand
    import verify_briefing
    import verify_deck
    import verify_library
    import verify_posts
    import verify_stories

    tests = [
        lambda: verify_baseline.validate(ROOT),
        inventory,
        logos,
        lambda: verify_brand.validate(ROOT),
        vectors,
        print_sheets,
        lambda: verify_deck.validate(ROOT),
        lambda: verify_library.validate(ROOT),
        lambda: verify_briefing.validate(ROOT),
        lambda: verify_posts.validate(ROOT),
        lambda: verify_stories.validate(ROOT),
        social,
        designs,
        exports,
    ]
    failed = 0
    for test in tests:
        try:
            print("PASS", test(), flush=True)
        except (ValueError, OSError, KeyError, RuntimeError, SyntaxError) as error:
            print("FAIL", type(error).__name__, error, file=sys.stderr, flush=True)
            failed += 1
    sys.exit(bool(failed))
