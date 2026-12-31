# Up or down? · MHHC Stories

**How does your mouse know which way you scroll?** See what the wheel turns, try it in the MHHC Sandbox and pick the next device to explore.

[Upload ZIP](up-or-down-mhhc-stories.zip) · [Seven-page PDF with links](up-or-down-mhhc-stories.pdf) · [Editable SVGs](src/) · [All MHHC posts](../../README.md)

Unzip the download and select **01 through 07** in order. Each PNG is 1080 × 1920 px. Open any frame below for the full-size image.

[<img src="01-up-or-down-white-on-ink.png" width="352" alt="01. Up or down? A mouse sits between opposing arrows. How does your mouse know which way you scroll?">](01-up-or-down-white-on-ink.png)
[<img src="02-encoder-black-on-paper.png" width="352" alt="02. Meet the encoder. The scroll wheel turns a small part beside it. That part sends two signals, A and B.">](02-encoder-black-on-paper.png)
[<img src="03-signals-white-on-ink.png" width="352" alt="03. A or B? The first trace shows A rising before B. Reverse the wheel and B rises first. The mouse reads the order.">](03-signals-white-on-ink.png)
[<img src="04-volume-black-on-paper.png" width="352" alt="04. Turn it up. A rotary encoder beside a speaker symbol could control volume. What else could you control?">](04-volume-black-on-paper.png)
[<img src="05-sandbox-white-on-ink.png" width="352" alt="05. Try it out. MHHC’s 3D Sandbox shows an encoder, a breadboard and an Arduino Nano. No hardware needed.">](05-sandbox-white-on-ink.png)
[<img src="06-community-black-on-paper.png" width="352" alt="06. Meet MHHC. People gather around a worktable at Physical AI Malaysia 2026. Ask the Malaysia Hardware Hacking Community a question on Discord.">](06-community-black-on-paper.png)
[<img src="07-you-pick-white-on-ink.png" width="352" alt="07. You pick. Which should we open next, a handheld fan or a pair of earbuds? Reply with your pick.">](07-you-pick-white-on-ink.png)

## Posting order

The sequence works without stickers. In the PDF, tap a page to visit the site. For interactive Stories, add links and polls in the app.

| Frame | Post in this order | Edit |
|---|---|---|
| 01 · Up or down? | Let people guess before the reveal. | [Mouse](src/01-up-or-down-white-on-ink.svg) |
| 02 · Meet the encoder | The [MHHC mouse guide](https://myhardwarehacking.org/resources/repair/salvage/mice-keyboards/) shows where the wheel meets the encoder. | [Parts](src/02-encoder-black-on-paper.svg) |
| 03 · A or B? | The white dot marks the first rising edge. The lead switches when the wheel reverses. | [Signals](src/03-signals-white-on-ink.svg) |
| 04 · Turn it up | Ask what else a dial could control. A volume knob is one example. | [Dial](src/04-volume-black-on-paper.svg) |
| 05 · Try it out | Add a **Try the Sandbox** link to the [rotary encoder build](https://myhardwarehacking.org/sandbox/#build-rotary-encoder-input). Place it over the open grid above the parts. | [Sandbox](src/05-sandbox-white-on-ink.svg) |
| 06 · Meet MHHC | Invite questions through [Join Discord](https://discord.gg/MngQ7NM4b2) on the [MHHC homepage](https://myhardwarehacking.org/). Keep the event credit visible. | [Worktable](src/06-community-black-on-paper.svg) |
| 07 · You pick | Collect replies or place a **Fan** / **Earbuds** poll over “Reply with your pick.” | [End card](src/07-you-pick-white-on-ink.svg) |

When the votes are in, share the [handheld fan guide](https://myhardwarehacking.org/resources/repair/salvage/handheld-neck-fans/) or the [earbuds guide](https://myhardwarehacking.org/resources/repair/salvage/bluetooth-earbuds-speakers/).

## Artwork and checks

The [mouse illustration and parts](artwork/) stay editable. The wheel, encoder module, fan and earbuds use the MHHC website’s salvage and parts pictograms at `4ba0376`. The traces illustrate the quarter-cycle offset in the [MHHC encoder lesson](https://myhardwarehacking.org/resources/builds/#rotary-encoder-input) and [NI’s quadrature reference](https://www.ni.com/docs/en-US/csh?context=nidaqmx_measfunds_quadencoders). The volume knob is a project idea. The Sandbox lesson demonstrates the encoder signals.

The [Sandbox workbench](../../stills/workbench.png) and [Physical AI Malaysia 2026 worktable](../../stills/worktable.png) come from the public site on 31 December 2026. The [capture record](../../stills/sources.json) includes the pages and image checksums.

Install the [kit fonts](../../../brand/typography/README.md) before editing a copy in Inkscape. From `mhhc-media-kit/`, run `python -B scripts/build_stories.py` to export the current SVGs. Adding `--build` replaces those SVGs with the originals. Run `python -B scripts/verify_stories.py` to check the sequence, artwork, margins, ZIP and PDF.
