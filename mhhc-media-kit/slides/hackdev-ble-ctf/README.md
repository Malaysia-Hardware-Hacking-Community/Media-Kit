# HackDev Convergence v1.0 · BLE CTF

**30 January 2027 · Xsolla Curine Academy, Kuala Lumpur**

[PowerPoint with speaker notes](hackdev-ble-ctf-briefing.pptx) · [Presentation PDF](hackdev-ble-ctf-briefing.pdf) · [All PNGs](previews/)

## Player briefing

Everyone shares one ESP32. Pick any of the 20 challenges in any order. There is no time limit. CTFd records your official score.

| Difficulty | Challenges | Starting points per challenge |
|---|---:|---:|
| Easy | 8 | 100 |
| Medium | 8 | 250 |
| Hard | 4 | 500 |

Scoring is dynamic. As more players solve a challenge, its value can drop for everyone, including earlier solvers. There are no cash or hardware prizes. The ESP32 stays at the station.

**Any rule breach means immediate disqualification and no credit.** No AI of any kind. No write-ups, walkthroughs or other people’s solutions. Only toolkit documentation and BLE documentation are allowed.

## Preview the slides

Select any image for the full-size slide.

| 01 · Opening | 02 · Contents |
|---|---|
| [![BLE Capture the Flag at HackDev](previews/slide-01.png)](previews/slide-01.png) | [![Eight topics in the player briefing](previews/slide-02.png)](previews/slide-02.png) |
| **03 · Hosts** | **04 · The challenge** |
| [![Gabe Chew Zhan Hong, MHHC and M0DUL0](previews/slide-03.png)](previews/slide-03.png) | [![20 independent challenges on the ESP32](previews/slide-04.png)](previews/slide-04.png) |
| **05 · Shared board** | **06 · Submissions** |
| [![Shared ESP32 with USB power and BLE communication](previews/slide-05.png)](previews/slide-05.png) | [![Board and CTFd submission formats](previews/slide-06.png)](previews/slide-06.png) |
| **07 · Dynamic scoring** | **08 · Competition rules** |
| [![Easy starts at 100, Medium at 250 and Hard at 500](previews/slide-07.png)](previews/slide-07.png) | [![No AI or write-ups. Any breach means immediate disqualification](previews/slide-08.png)](previews/slide-08.png) |
| **09 · Allowed documentation** | **10 · Station reference** |
| [![Toolkit help and the QR code for BLE documentation](previews/slide-09.png)](previews/slide-09.png) | [![Shared board, scoring, permitted references and rules](previews/slide-10.png)](previews/slide-10.png) |

## Present or edit

- Open the PDF for projection. In PowerPoint Slide Show or the PDF, select a topic on slide 2. Select **MHHC** at the top right of slides 3–10 to return.
- On slide 9 the QR code and reference title open the same [Silicon Labs BLE documentation](https://docs.silabs.com/bluetooth/4.0/bluetooth-general-gatt-protocol/). Use local toolkit help for gratttool and BlueZ. Leave slide 10 on screen during play.
- [Install the desktop fonts](../../brand/typography/README.md) before editing a copy of the PowerPoint. Its ten slides have editable text and presenter notes. The two [original setup photos](artwork/) come from slide 7 of MHHC’s supplied Canva briefing.
- The previews use LibreOffice Impress. Check the PDF for spacing after opening the deck in another app.

From the kit directory, run `python -B scripts/verify_briefing.py` to check the release. Running `python -B scripts/build_briefing.py` replaces the generated presentation, PDF and previews. Save personal edits separately.
