"""Export the poster and QR-free buntings. Use --build to recreate their editable sources."""

import argparse
from collections import defaultdict
from math import cos, exp, sin

import pymupdf
from artwork import ROOT, TOKENS, Page, export_print
from build_banners import PRIMARY

OUT = ROOT / "designs"
URL = "myhardwarehacking.org"
EVENT = "hackdev.my/convergence"
DATE = "30 January 2027"
POSTER = "mhhc-poster-a3-hackdev-white-on-ink"
EVENT_STAND = "mhhc-rollup-2131x5962pt-hackdev-white-on-ink"
COMMUNITY_STAND = "mhhc-rollup-2131x5962pt-community-white-on-ink"


def halftone(p, height):
    poster = height < p.h
    columns = 102
    pitch = p.w / columns
    ratio = height / p.w
    paths = defaultdict(list)
    dim = TOKENS["light"]["dim"]["$value"]["hex"]
    for row in range(-20, int(height / pitch / 0.866) + 22):
        for col in range(-8, columns + 9):
            x = (col + (0.5 if row % 2 else 0)) / columns
            y = row * 0.866 / columns
            y += 0.12 * cos(4 * x - y * 1.2)
            x += 0.04 * sin(6 * y + 2 * x)
            if not (-0.006 < x < 1.006 and -0.006 < y < ratio + 0.006):
                continue
            edge = exp(-(((abs(x - 0.5) - 0.55) / 0.22) ** 2))
            wave = cos(9 * (y - 0.2 * x + 0.12 * cos(2 * x + 4 * y)))
            shade = (0.13 + 0.86 * edge) * (0.78 + 0.22 * wave)
            if poster:
                level = shade * (1 - 0.42 * exp(-(((y - 0.12) / 0.18) ** 2)))
            else:
                t = ratio - y
                foot = max(0, min(1, (0.94 - t) / 0.29))
                phase = t - 0.18 * cos(3.5 * x + 0.35) - 0.1 * sin(4 * x + 3 * t) - 0.51
                rib = exp(-((phase / 0.14) ** 2)) + 0.53 * exp(-(((phase + 0.27) / 0.17) ** 2))
                level = (1 - foot) * shade + foot * (0.16 + 0.75 * rib + 0.19 * sin(phase * 55))
                level *= (
                    1 - 0.67 * exp(-(((y - 1.86) / 0.14) ** 2)) - 0.33 * exp(-(((y - 0.13) / 0.1) ** 2))
                )
            size = round(max(0, min(1, level)) * 12)
            if not size:
                continue
            if not poster and size >= 10 and foot > 0.8:
                ink, scale = p.colors["dim"], (size - 4) / 11
            elif size >= 9:
                ink, scale = p.colors["rule"], (size - 3) / 12
            else:
                ink, scale = dim, (size + 1) / 12
            # Round caps on short segments keep thousands of dots in a few editable paths.
            paths[ink, scale].append(f"M{x * p.w:.2f} {y * p.w:.2f}h.002")
    p.parts.append(
        '<g id="halftone" inkscape:label="Halftone" inkscape:groupmode="layer" fill="none" stroke-linecap="round">'
    )
    for (ink, scale), segments in sorted(paths.items()):
        p.parts.append(
            f'<path stroke="{ink}" stroke-width="{scale * pitch:.3f}" d="{"".join(segments)}"/>'
        )
    p.parts.append("</g>")


def paper(p, y):
    p.colors = {k: v["$value"]["hex"] for k, v in TOKENS["light"].items()}
    p.parts.append(
        f'<g id="details"><rect width="{p.w}" y="{y}" height="{p.h - y}" fill="{p.colors["paper"]}"/>'
    )


def poster():
    p = Page(303, 426, "white-on-ink", "HackDev Convergence v1.0 / Hardware hacking with MHHC")
    p.guides(3, 13)
    halftone(p, 326)
    p.text("kicker", 18, 24, "MALAYSIA HARDWARE HACKING COMMUNITY", 5, "mono")
    p.text("version", 285, 24, "v1.0", 5, "mono", anchor="end")
    p.rule(18, 32, 267, 0.35)
    p.text("hackdev", 16.3, 70, "HACKDEV", 34.62, "canva")
    p.text("convergence", 17.5, 98, "CONVERGENCE", 22.05, "canva")
    p.logo("logo-full", 47.5, 108, 208)
    paper(p, 326)
    p.text("date", 18, 353, DATE, 15, "mono")
    p.text("venue", 18, 370, "Xsolla Curine Academy, Kuala Lumpur", 9, "heading")
    p.text("session", 18, 387, "Hands-on hardware hacking with MHHC", 7.8)
    p.rule(18, 395, 267, 0.35)
    p.text("website", 18, 408, URL, 5.9, "mono")
    p.text("programme", 285, 408, EVENT, 5.9, "mono", anchor="end")
    p.qr(238.5, 339, 41)
    p.text("qr-label", 259, 390, "MHHC LINKS", 4, "mono", anchor="middle")
    p.parts.append("</g>")
    p.save(OUT / f"src/{POSTER}.svg")


def rollup(event):
    w, h = PRIMARY
    x = w / 2
    p = Page(
        w,
        h,
        "white-on-ink",
        "MHHC / " + ("HackDev Convergence v1.0" if event else "Malaysia Hardware Hacking Community"),
    )
    p.guides(0, 50, 100)
    halftone(p, h)
    if event:
        p.text("date", 56, 101, DATE, 20, "mono")
        p.text("version", w - 56, 101, "v1.0", 20, "mono", anchor="end")
        p.rule(56, 145, w - 112, 1.5)
        p.text("hackdev", 53, 279, "HACKDEV", 82.72, "canva")
        p.text("convergence", 54, 356, "CONVERGENCE", 52.85, "canva")
    else:
        p.logo("logo-horizontal", 52, 63, w - 104, "masthead")
    p.logo("logo-full", x - 404, 558 if event else 484, 780)
    p.text("website", x, 1450 if event else 1390, URL, 41, "mono", anchor="middle")
    p.save(OUT / f"src/{EVENT_STAND if event else COMMUNITY_STAND}.svg")


def stable_resources(page):
    """MuPDF generates new resource names for placed pages and images on each run."""
    doc = page.parent
    page.clean_contents()
    _, resources = doc.xref_get_key(page.xref, "Resources")
    content = page.read_contents()
    placed = [(ref, name) for ref, name, parent, _ in page.get_xobjects() if not parent]
    placed.extend((img[0], img[7]) for img in page.get_images())
    for ref, name in placed:
        resources = resources.replace(f"/{name} ", f"/Sheet{ref} ")
        content = content.replace(f"/{name} ".encode(), f"/Sheet{ref} ".encode())
    doc.xref_set_key(page.xref, "Resources", resources)
    doc.update_stream(page.get_contents()[0], content)


def proofs():
    with pymupdf.open() as proof:
        canvas = proof.new_page(width=1316, height=900)
        canvas.draw_rect(canvas.rect, color=None, fill=(230 / 255,) * 3)
        stems = (POSTER, EVENT_STAND, COMMUNITY_STAND)
        links = []
        x = 30
        for stem in stems:
            with pymupdf.open(OUT / f"outlined/{stem}.pdf") as pdf:
                clip = pdf[0].trimbox
                if stem == POSTER:
                    pdf[0].get_pixmap(clip=clip, dpi=127).save(OUT / f"previews/{stem}-share.png")
                width = 840 * clip.width / clip.height
                links.append(pymupdf.Rect(x, 30, x + width, 870))
                canvas.show_pdf_page(links[-1], pdf, 0, clip=clip)
                x += width + 30
        canvas.get_pixmap(dpi=108).save(OUT / "previews/overview.png")
        stable_resources(canvas)
        for index, stem in enumerate(stems, 1):
            with pymupdf.open(OUT / f"outlined/{stem}.pdf") as pdf:
                proof.insert_pdf(pdf)
            if stem == POSTER:
                proof[index].set_cropbox(proof[index].trimbox)
            proof[0].insert_link({"kind": pymupdf.LINK_GOTO, "from": links[index - 1], "page": index})
        titles = ["Overview", "HackDev poster", "HackDev bunting", "MHHC bunting"]
        proof.set_toc([[1, title, n] for n, title in enumerate(titles, 1)])
        proof.save(OUT / "review.pdf", garbage=4, deflate=True, no_new_id=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true")
    if parser.parse_args().build:
        poster()
        rollup(True)
        rollup(False)
    export_print(OUT, 96, [OUT / f"src/{POSTER}.svg"])
    export_print(OUT, 30, [OUT / f"src/{stem}.svg" for stem in (EVENT_STAND, COMMUNITY_STAND)])
    proofs()
