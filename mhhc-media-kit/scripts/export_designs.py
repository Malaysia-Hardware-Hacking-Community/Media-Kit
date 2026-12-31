"""Export the poster and QR-free buntings. Use --build to recreate their editable sources."""

import argparse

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


def paper(p, y):
    p.colors = {k: v["$value"]["hex"] for k, v in TOKENS["light"].items()}
    p.parts.append(
        f'<g id="details"><rect width="{p.w}" y="{y}" height="{p.h - y}" fill="{p.colors["paper"]}"/>'
    )


def poster():
    p = Page(303, 426, "white-on-ink", "HackDev Convergence v1.0 / Hardware hacking with MHHC")
    p.guides(3, 13)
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
    if event:
        p.text("type", 56, 101, "HARDWARE HACKING", 20, "mono")
        p.text("version", w - 56, 101, "v1.0", 20, "mono", anchor="end")
        p.rule(56, 145, w - 112, 1.5)
        p.text("hackdev", 53, 279, "HACKDEV", 82.72, "canva")
        p.text("convergence", 54, 356, "CONVERGENCE", 52.85, "canva")
        p.logo("logo-full", x - 404, 462, 780)
        p.text("website", x, 1345, URL, 41, "mono", anchor="middle")
        paper(p, 1480)
        p.text("date", x, 1640, DATE, 59, "mono", anchor="middle")
        p.text("venue", x, 1735, "Xsolla Curine Academy", 49, "heading", anchor="middle")
        p.text("city", x, 1798, "Kuala Lumpur", 45, "heading", anchor="middle")
        p.rule(56, 1860, w - 112, 1.5)
        p.text("programme", x, 1950, EVENT, 30, "mono", anchor="middle")
    else:
        p.logo("logo-horizontal", 52, 63, w - 104, "masthead")
        p.logo("logo-full", x - 404, 373, 780)
        p.text("website", x, 1290, URL, 41, "mono", anchor="middle")
        paper(p, 1440)
        for i, line in enumerate(["MALAYSIA", "HARDWARE", "HACKING", "COMMUNITY"]):
            p.text(f"name-{i}", x, 1590 + 110 * i, line, 62, "canva", anchor="middle")
    p.parts.append("</g>")
    p.save(OUT / f"src/{EVENT_STAND if event else COMMUNITY_STAND}.svg")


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
        # MuPDF gives placed pages a different resource name on each run.
        canvas.clean_contents()
        _, resources = proof.xref_get_key(canvas.xref, "Resources")
        content = canvas.read_contents()
        for ref, name, parent, _ in canvas.get_xobjects():
            if not parent:
                resources = resources.replace(f"/{name} ", f"/Sheet{ref} ")
                content = content.replace(f"/{name} ".encode(), f"/Sheet{ref} ".encode())
        proof.xref_set_key(canvas.xref, "Resources", resources)
        proof.update_stream(canvas.get_contents()[0], content)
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
