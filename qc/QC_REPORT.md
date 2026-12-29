# QC report — episodes 1 and 2

Run 2026-12-29, after the episode 2 draft build. Every frame and every audio master checked programmatically, not by eye.

## Frame dimensions

| Episode | Frames | 1280×720 | Off-spec |
|---|---|---|---|
| 1 | 80 | **80** | 0 — see below |
| 2 | 80 | 80 | 0 |

**Defect found and fixed:** five Episode 1 frames were never normalised and had been sitting in the repository at the wrong size since they were generated — `f31`, `f53`, `f67`, `f71` and `f76`, all reshot frames, four of them at 1365×768 and one at 1376×768. They were caught because the audit compared every file against the spec instead of trusting the earlier "80/80 normalised" note in `STATUS.md`.

Why it did not break the episode: the build scales each still to 2560×1440 and centre-crops before the Ken Burns move, so the exported video was always 1280×720. But the delivered **frames** — the actual image assets in the sources ZIP — were off-spec, and the aspect crop inside the build differed slightly from what the frame now shows. All five are corrected, the affected contact sheets and the full board regenerated and reviewed, and Episode 1 rebuilt from the corrected frames at 660.00 s with an unchanged voice mix.

**Lesson:** normalising after a reshoot has to be part of the reshoot, not a separate pass. The five that slipped were exactly the five that were replaced.

## Frame naming

- **Episode 1:** global numbering, `ep01_scNN_fNN.jpg` where N runs 01–80 across the episode (scene 2 starts at f09).
- **Episode 2:** per-scene numbering, `ep02_scNN_fNN.jpg` with f01–f08 in every scene.

Both are complete and gap-free. The inconsistency is worth knowing before writing any tool that walks the image folder — a naive scene-by-scene check reports Episode 1 as 90% missing.

## Audio masters

| Episode | Clips | Breakdown | Runtime |
|---|---|---|---|
| 1 | 37 | 10 narration + 10 voice-pass additions + 17 dialogue | 609.3 s of source |
| 2 | 56 | 10 narration + 46 dialogue | 592.1 s of source |

Episode 1's source total exceeds its 660 s cut because the voice-pass additions run slightly long and three scenes were fitted with sub-3.5% tempo changes at build time. Episode 2 needed no fitting.

## Delivery spec

| Item | Episode 1 | Episode 2 |
|---|---|---|
| Runtime | 660.00 s | 660.00 s |
| Video | 1280×720, 24 fps, H.264 High | same |
| Audio | AAC 48 kHz stereo, 193 kb/s | 193 kb/s |
| Mean level | −26.0 dB | −26.0 dB |
| Peak | −7.9 dB | −7.1 dB |
| Longest silence | 2.5 s | 2.83 s |
| Voice share | 98% | 90% |

## Known and accepted, not fixed

- **Episode 1 `f68`** — legs bare where he should be in sweatpants. Reads correctly on screen.
- **Episode 1 `f01`** — the desk monitor is a bright blank screen. Brightness draws the eye more than it should.
- **Episode 1 `f60`** — hair settles at dark brown under the warm bulb rather than true black.
- **Episode 2 `f06`** — Dev's phone-call background reads nearer a bar than a laboratory; re-shoot against the lab master if the episode is ever re-cut.
- **Episode 2 `f14`** — a faint recycling triangle on the municipal bin. Symbol, not lettering.
- **Episode 2 `f03`/`f07`** — duvet on the sofa rather than round his waist; staged on the bed rather than at a wardrobe.

## Not checked here

Text detection is done by eye at full size, not programmatically. That is how `f04`, `f27`, `f43` and `f44` in Episode 2 were caught, and it remains the single most likely defect class in this series.
