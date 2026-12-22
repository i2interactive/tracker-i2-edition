# i2 DECK changes

Polyend's own changes stay in `CHANGELOG.md`; this file only lists the i2 edition.

## 0.6.0 (released Dec 22, 2026): built on Tracker CE 1.1.0
- i2 DECK now runs on Polyend's **Tracker CE 1.1.0** (Dec 15, 2026): faster screens and boot, stereo samples, USB storage and stereo USB audio on the original Tracker, the dual-pane file manager.
- **The SD card needs CE 1.1's `/System` folder** (fonts, help texts, effects, themes). Without it the Tracker shows "SD /System/ content outdated". See INSTALL, Part 2b.
- The i2 DECK keyboard sits beside CE 1.1's USB audio: one USB device with MIDI, serial, the keyboard, RawHID and (when turned on in Config > USB) stereo audio. While Config > USB > Storage has the Tracker mounted as a drive, the keyboard is off; pads come back when you leave Storage.
- The Tracker's built-in font is Roboto Mono again ("Original"); Liberation Sans, which 0.5 was designed with, is "New" in Config > General > Display font. Key names fit in both: pads give names 57 px (was 55), SETUP's KEYS reads "Shortcuts" and OPTM "Optimized Media" (SETUP decks REV 3).
- i2 DECK reloads its dot fonts each time it opens (CE 1.1's JPG previews use the same display memory).
- Release builds attach the CE SD card content (`PolyendTracker_CE_SD_Card.zip`) next to the i2 `.ptf`.

## 0.5.0 (released Nov 24, 2026)
- Every key shows its full name on the screen (Ripple Delete, Match Frame, Previous Marker) instead of a 4-letter code. Short names are big and bold; longer ones wrap to two or three lines, and a word too long for the pad is split with a hyphen. Names in deck files can be up to 23 characters and keep their case.
- The live band shows the pressed key's name and the shortcut it sent.
- All built-in decks are REV +1 (CUT gets REV 1), so the card's files are replaced once and kept as `<name>-old.txt`. `grade-wheels/grade.txt` is REV 10 with the same names: copy it to the card by hand.
- Hold Shift in a deck to see how full the screen's display memory is. If a frame gets close to the Tracker's limit, key blocks fall back to short codes (right-hand block first) instead of the screen dropping layers.
- The right-hand key blocks are drawn with a display-chip shift (VERTEX_TRANSLATE_X), which halves what their text costs.
- Test harness: real Tracker font widths and Liberation Sans rendering; checks that every built-in key name fits.

## 0.4.1 (released Nov 18, 2026)
- i2 GRADE WHEELS (`tools/i2deck/grade-wheels`): Lift / Gamma / Gain / Offset, Contrast and Sat in DaVinci Resolve (free and Studio, Mac and Windows) from GRADE's new WHEELS page, through a helper app that drives Resolve's controls with the mouse. The new `grade.txt` goes on the SD card by hand (REV 9).
- GRADE, Resolve: on Windows the deck turns Num Lock on before number pad keys (the printer lights moved the playhead with Num Lock off).
- GRADE, Resolve: LITE flashes PRINTER LIGHTS ON / OFF; turning an offset dial while they're off flashes a reminder. Dials renamed OFS ALL / OFS RED / OFS GRN / OFS BLU. Built-in `grade.txt` REV 4.

## 0.4.0 (released Nov 17, 2026; runs on Ian's Tracker)
- MIXER deck on MASTER: a Mackie Control surface for the Premiere and Resolve mixers.
- FILE and SETUP decks on FILE and CONFIG.
- Boot splash on the original Tracker.
- HUB deck labels match the Creative Hub 1.22 MIDI map.
- Fix: FX1 opens HUB and FX2 opens STATIC, as printed on the Tracker (they were swapped).

## 0.3
- GRADE: Premiere Color Mode side, with a Resolve / Premiere switch.
- STATIC: the radio is audible, plus a GLITCH page.
- Lock: File and Config are locked; hold Shift + Rec for 2 seconds to unlock.
- NOTE, INSTRUMENT, FX1, FX2 open CUT, GRADE, HUB, STATIC. PATTERN opens the normal Tracker.

## 0.2 (tested on hardware, Nov 14, 2026)
- New full-screen interface: home screen, CUT, GRADE, HUB and STATIC decks.
- HOME on screen button 8 in every deck. Mac / Win switch.
- Fixes the black screen from the first build.

## 0.1
- Controller mode and the first experiments.
