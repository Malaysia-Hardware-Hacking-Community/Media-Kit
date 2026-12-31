# Up or down? · MHHC Stories

**English** · [Bahasa Melayu](ms/README.md) · [简体中文](zh/README.md) · [தமிழ்](ta/README.md)

**How does your mouse know which way you scroll?** See what the wheel turns, try it in the MHHC Sandbox and meet the people behind it.

[Upload ZIP](up-or-down-mhhc-stories.zip) · [Six-page PDF with links](up-or-down-mhhc-stories.pdf) · [Editable SVGs](src/) · [Blank backgrounds](../../backgrounds/README.md) · [All Story downloads](../../README.md#up-or-down--six-stories)

Unzip the download and select **01 through 06** in order. Each PNG is 1080 × 1920 px. Open any frame below for the full-size image.

[<img src="01-up-or-down-white-on-ink.png" width="352" alt="01. Up or down? A mouse sits between opposing arrows. How does your mouse know which way you scroll?">](01-up-or-down-white-on-ink.png)
[<img src="02-encoder-black-on-paper.png" width="352" alt="02. Meet the encoder. The scroll wheel turns a small part beside it. That part sends two signals, A and B.">](02-encoder-black-on-paper.png)
[<img src="03-signals-white-on-ink.png" width="352" alt="03. A or B? The first trace shows A rising before B. Reverse the wheel and B rises first. The mouse reads the order.">](03-signals-white-on-ink.png)
[<img src="04-volume-black-on-paper.png" width="352" alt="04. Turn it up. A rotary encoder beside a speaker symbol could control volume. What else could you control?">](04-volume-black-on-paper.png)
[<img src="05-sandbox-white-on-ink.png" width="352" alt="05. Try it out. MHHC’s 3D Sandbox shows an encoder, a breadboard and an Arduino Nano. No hardware needed.">](05-sandbox-white-on-ink.png)
[<img src="06-community-black-on-paper.png" width="352" alt="06. Meet MHHC. Two people pose with a plush toy at CyberDSA 2026, Booth 6041. Ask the Malaysia Hardware Hacking Community a question on Discord.">](06-community-black-on-paper.png)

## Posting order

The sequence works without stickers. In the PDF, tap a page to visit the site. Add any interactive links in the app.

| Frame | Post in this order | Edit |
|---|---|---|
| 01 · Up or down? | Let people guess before the reveal. | [Mouse](src/01-up-or-down-white-on-ink.svg) |
| 02 · Meet the encoder | The [MHHC mouse guide](https://myhardwarehacking.org/resources/repair/salvage/mice-keyboards/) shows where the wheel meets the encoder. | [Parts](src/02-encoder-black-on-paper.svg) |
| 03 · A or B? | The white dot marks the first rising edge. The lead switches when the wheel reverses. | [Signals](src/03-signals-white-on-ink.svg) |
| 04 · Turn it up | Ask what else a dial could control. A volume knob is one example. | [Dial](src/04-volume-black-on-paper.svg) |
| 05 · Try it out | Add a **Try the Sandbox** link to the [rotary encoder build](https://myhardwarehacking.org/sandbox/#build-rotary-encoder-input). Place it over the open grid above the parts. | [Sandbox](src/05-sandbox-white-on-ink.svg) |
| 06 · Meet MHHC | Close with the [MHHC homepage](https://myhardwarehacking.org/) or add a [Join Discord](https://discord.gg/MngQ7NM4b2) link over the matching footer. Keep the event credit visible. | [Booth](src/06-community-black-on-paper.svg) |

## Artwork and checks

The [mouse illustration and parts](artwork/) stay editable. The wheel and encoder module use the MHHC website’s salvage and parts pictograms at `4ba0376`. The traces illustrate the quarter-cycle offset in the [MHHC encoder lesson](https://myhardwarehacking.org/resources/builds/#rotary-encoder-input) and [NI’s quadrature reference](https://www.ni.com/docs/en-US/csh?context=nidaqmx_measfunds_quadencoders). The volume knob is a project idea. The Sandbox lesson demonstrates the encoder signals.

The [Sandbox workbench](../../stills/workbench.png) and [CyberDSA 2026 booth photo](../../stills/booth.png) come from the public site on 31 December 2026. The photo shows [MHHC at Booth 6041](https://myhardwarehacking.org/events/cyberdsa-2026/). The [capture record](../../stills/sources.json) includes the pages and image checksums.

Install the [kit fonts](../../../brand/typography/README.md) before editing a copy in Inkscape. From `mhhc-media-kit/`, run `python -B scripts/build_stories.py` to export the current SVGs in all four languages. Adding `--build` replaces those SVGs with the originals. Run `python -B scripts/verify_stories.py` to check the sequence, artwork, margins, ZIP and PDF.
