"""Render in isolation. Only restore derived files matching the reviewed checksum list."""

import argparse
import shutil
import subprocess
import sys
import tempfile
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEPS = [
    "export_logos.py --trace",
    "logo_fidelity.py",
    "instantiate_fonts.py",
    "export_specimens.py",
    "color_tables.py",
    "export_posters.py --build",
    "build_slides.py",
    "build_banners.py",
    "export_banners.py",
    "export_social.py --build",
    "build_guidelines.py",
    "export_designs.py --build",
    "build_slide_library.py",
    "build_briefing.py",
    "build_posts.py --build",
    "build_stories.py --build",
    "verify_library.py --render",
]
INPUTS = (
    "scripts/*.py",
    "assets/**/*",
    "brand/color/tokens.json",
    "brand/logo/favicon/mhhc-favicon.svg",
    "brand/typography/typography.json",
    "brand/typography/fonts/SHA256SUMS",
    "brand/typography/fonts/*/*",
    "templates/social/artwork/*.svg",
    "slides/artwork/*.svg",
    "slides/hackdev-ble-ctf/artwork/*.png",
    "posts/stills/*",
    "posts/website/stories/artwork/*.svg",
    "guidelines/brand-guidelines.md",
)


def checksum(path):
    return sha256(path.read_bytes()).hexdigest()


def release():
    records = {}
    for row in (ROOT / "docs/exports.sha256").read_text().splitlines():
        digest, name = row.split("  ")
        path = Path(name)
        if path.is_absolute() or ".." in path.parts or path in records or len(digest) != 64:
            raise ValueError(f"Invalid manifest entry {name}")
        records[path] = digest
    if not records:
        raise ValueError("Empty export list")
    return records


def compare(expected, directory):
    changed = {
        name
        for name, digest in expected.items()
        if not (directory / name).is_file() or checksum(directory / name) != digest
    }
    for folder in {p.parent for p in expected}:
        for file in (directory / folder).glob("*"):
            name = file.relative_to(directory)
            if (
                file.is_file()
                and name not in expected
                and file.suffix
                in {".pdf", ".png", ".webp", ".jpg", ".ico", ".svg", ".pptx", ".ttf", ".zip"}
                and not any(name.match(pattern) for pattern in INPUTS)
            ):
                raise ValueError(f"Unreviewed output {name}. Move it to a separate folder.")
    return sorted(changed)


def generate(directory):
    inputs = set()
    for pattern in INPUTS:
        for source in ROOT.glob(pattern):
            if not source.is_file():
                continue
            path = source.relative_to(ROOT)
            inputs.add(path)
            (directory / path.parent).mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, directory / path)
    for step in STEPS:
        print(f"BUILD {step}", flush=True)
        proc = subprocess.run(
            [sys.executable, "-B", "scripts/" + step.split()[0], *step.split()[1:]],
            cwd=directory,
            check=False,
            capture_output=True,
            text=True,
        )
        if proc.returncode:
            raise RuntimeError(proc.stdout + proc.stderr)
    return {
        p.relative_to(directory): checksum(p)
        for p in sorted(directory.rglob("*"))
        if p.is_file() and p.relative_to(directory) not in inputs
    }


def restore(directory, differences):
    audit = ROOT / ".audit"
    if audit.is_symlink():
        raise ValueError("Unsafe backup directory")
    audit.mkdir(exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix="before-repair-", dir=audit))
    for name in differences:
        target = ROOT / name
        if target.resolve() != target or not target.resolve().is_relative_to(ROOT):
            raise ValueError(f"Unsafe output {name}")
        if target.exists():
            (backup / name.parent).mkdir(parents=True, exist_ok=True)
            shutil.copyfile(target, backup / name)
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
            temp.write((directory / name).read_bytes())
        Path(temp.name).replace(target)
        print("RESTORED", name)
    print("Prior files saved in", backup)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repair", action="store_true", help="Back up and restore verified exports, then recheck."
    )
    args = parser.parse_args()
    expected = release()
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        fresh = generate(stage)
        changed = sorted(p for p in set(expected) | set(fresh) if fresh.get(p) != expected.get(p))
        if changed:
            raise SystemExit(
                "Build differs from reviewed exports. No files replaced.\n" + "\n".join(map(str, changed))
            )
        drift = compare(expected, ROOT)
        if drift and not args.repair:
            raise SystemExit("Working exports differ:\n" + "\n".join(map(str, drift)))
        if drift:
            restore(stage, drift)
    for check in ("test_validation.py", "validate_media_kit.py"):
        subprocess.run([sys.executable, "-B", ROOT / "scripts" / check], check=True)
    print(f"PASS {len(expected)} clean build hashes match")


if __name__ == "__main__":
    main()
