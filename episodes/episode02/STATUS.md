# Episode 2 — The Rules of Attraction — status

**Runtime target:** 660 s · 10 scenes × 66 s · 80 frames · 1280×720, 24 fps.
**Script:** APPROVED 2026-12-29 (`script.txt`). Voice budget checked before approval: 624 s estimated (95%), no scene under 55 s.

## Sign-off

**Accepted by the user 2026-12-29:** "1 and 2 is good, some in between images are out of sync, but not worth doing them over." Episode 2 is approved as delivered; the in-between sync drift is accepted rather than reshot. The wordless image card at the open and the absent end card were approved with the episode.

## Progress

| Stage | State |
|---|---|
| Script | **Approved** |
| Voice budget check | **Passed** — `check_script_budget.py` |
| Casting | Zoe added as `voice-05` |
| Narration | **10/10 recorded** (468.6 s) |
| Dialogue | **46/46 recorded** (123.6 s) |
| Frames | **80/80 complete** |
| Scene audio | **Built** — 660.00 s, every scene on its exact slot |
| Silence check | **Passed** — 90% voice, longest silence 2.83 s |
| Build | **Draft built** — 660.00 s, 720p24, mean −26.0 dB |

## Log

- **2026-12-29** — **Scene 10 complete and the episode is shot: 80/80 frames.** Full board at `qc/ep02_full_board.jpg`.
  - **Build bug caught and fixed:** `build_episode02.py` was still globbing `ep01_scNN_*` for segment frames and reported "expected 8 frames, found 0". One-line fix; worth recording because the failure was silent in effect and loud in message — had it defaulted instead of erroring, every scene would have rendered the wrong episode's stills.
  - **Draft built:** 10 segments of exactly 66.00 s, concatenated to 660.00 s, mixed with the series underscore ducked under speech, normalised to a mean of −26.0 dB with a −7.1 dB peak. Verified 1280×720, 24 fps, H.264, AAC 48 kHz stereo at 193 kb/s. Uploaded to Drive as `magnetic_ep02_draft_v1.mp4` (`1LZ1g3ciNXqIX6zP6xZkFPi_bAX_W5QNU`).
  - `f80` is the final image of the episode and does the hook's work without a word: the marker circle empty on the floor in the foreground, Marcus small at the window, and Zoe standing very still behind a bench across the room.

- **2026-12-29** — **Scene 9 complete** (72/80), sheet at `qc/ep02_scene09_sheet.jpg`. No jokes in this scene and none needed; the distance between them — six measured paces of bench — is the content.
  - No rejects. The mug and the kettle were both specified plain; the kettle carries its limescale and its trailing cable, which is the running detail the script makes a joke of in Scene 4.
  - `f70` is the payoff: she suppresses a smile and says thank you in a very small voice. It has to be warm without becoming romantic, because the show does not go there until Episode 10.

- **2026-12-29** — **Scene 8 complete** (64/80), sheet at `qc/ep02_scene08_sheet.jpg`. Four rules are written on the whiteboard and none of them is legible — the board is oblique, cropped or glared out in every frame. Dev's conviction carries it; the dialogue carries the rules.
  - No rejects. All three whiteboard frames were checked at full size for stray writing, which is the highest-risk surface in the episode: a board is an object that exists to be written on.
  - `f63` answers rule four — Zoe pulling her sleeve over her knuckles while Dev points a marker at camera. Second legible use of the tell, and it is now firmly planted for Episode 6.

- **2026-12-29** — **Scene 7 complete** (56/80), sheet at `qc/ep02_scene07_sheet.jpg`.
  - **Rejected and reshot:** `f51` came back as a medium shot of Marcus holding his phone over a stack of papers — wrong shot entirely, and a phone in hand is a screen in the edit. Reshot as the intended high-angle insert: blank pages face down, brass clip, pen, envelope, no people.
  - The paper is never shown legibly in this scene by design. It appears face down, blank side to camera, or soft. The joke is Dev's description of it, not the document.
  - `f56` is the scene's turn: the one moment in the episode where Marcus is quietly flattered, by a man who has no idea he has done it.

- **2026-12-29** — **Scene 6 complete** (48/80), sheet at `qc/ep02_scene06_sheet.jpg`. Bus-stop master shot from the window; Mr. Ndlovu holds his fixed wardrobe across both frames.
  - **Rejected and reshot (2):** `f43` and `f44` both came back with a filled-in timetable on the bus-stop pole — small, but real lettering, and exactly the kind of background detail the rule exists for. Both reshot with a blank rectangular plate. This is the third text catch of the episode and the second one hiding in the background rather than the subject.
  - `f42` keeps the stopwatch dial soft and angled away. Legible numerals would break the rule on an object whose whole function is numerals.
  - `f47` is the joke of the scene in silhouette: Dev in his lab coat at the window, both arms up, marshalling a plane onto a runway, while a seventy-year-old man below continues to eat an egg.

- **2026-12-29** — **Scene 5 complete** (40/80), sheet at `qc/ep02_scene05_sheet.jpg`. Every frame built against the lab master; the corridor beyond matches the Scene 3 lobby.
  - No rejects. `f37` carries the sleeve-over-knuckles gesture exactly as the bible specifies — this is the plant that pays off in Episode 6 when Zoe sabotages the grounding rig, so it had to be legible rather than decorative.
  - `f34` is the closest work in the episode: the horror has to sit inside politeness. She is not a joke here; the situation is.
  - `f40` stages the three of them far apart in a room that is visibly too big for the scene. That separation is the drama: the only person she cannot reach is the one she is standing in the same room with.

- **2026-12-29** — **Scene 4 complete** (32/80), sheet at `qc/ep02_scene04_sheet.jpg`. **The lab master is shot and locked** (`f25`): four benches, one window, shelf wall, blank whiteboard, kettle, speckled floor, no figures. Every frame in this room from Episode 6 onwards references it.
  - **Rejected and reshot:** `f27`, the CRT insert, came back with a small brand-style marking printed on the bezel. Small enough to argue about, which is exactly why the rule says no exception for small text. Reshot with a plain casing; the screen is one flat white trace and nothing else.
  - `f28` is the episode's visual gag and came out exactly right: the muffin under cling film on a square of velvet with a blank card on a tiny easel, lit like a crown jewel.
  - The electrodes read as small pads with wires at the temples, which is correct for the period and avoids looking like a headset.

- **2026-12-29** — **Scene 3 complete** (24/80), sheet at `qc/ep02_scene03_sheet.jpg`. Corridor master shot first; Dev, Marcus and Zoe all built against it. Zoe's first appearance holds the wardrobe spec exactly: cream oversized knit, black camisole, tortoiseshell rounds, binder clip in the fringe, ink on the fingers.
  - No rejects this scene. `f22`, the aftermath insert, was checked at full size specifically because a dark object on the floor could have been a phone showing content — it is the upturned mug, and the clipboard sheets are genuinely blank.
  - `f21` keeps the tray in Zoe's hands as the tea leaves the mug. The scripted version had both hands empty; the render is better, because it reads as the exact instant she loses control rather than a second after it.

- **2026-12-29** — **Scene 2 complete** (16/80), sheet at `qc/ep02_scene02_sheet.jpg`. Street built from Episode 1's master, so the bin, lamppost and dead traffic light stand in the same places.
  - **Rejected and reshot:** `f16` first came back in a cold blue dusk palette on a different street, with the crowd staged as a line of figures facing camera — it broke morning continuity and the crowd rule at once. Reshot warm, with Marcus over-the-shoulder in the near foreground and the five figures small and mostly seen from behind.
  - **Accepted, noted:** `f14` keeps a faint recycling triangle on the bin. It is a symbol rather than lettering, it is pale, and the frame is the best still in the episode — the dog is the joke.
  - The tape measure in `f10` is deliberately out of focus: numbers are text, and a legible tape would break the rule in the most boring possible way.

- **2026-12-29** — **Scene 1 complete** (8/80 frames), contact sheet at `qc/ep02_scene01_sheet.jpg`. The flat uses Episode 1's master as layout authority: bed on the brick wall, desk with the dark monitor, three plants with the dead one in the middle, plus three days of mess.
  - **Rejected and reshot:** `f04` came back with cursive scribbles on the paper — illegible, but clearly writing, which breaks the no-readable-text rule. Reshot as a completely blank ruled sheet.
  - **Logged, not fixed:** `f06` (Dev on the phone) has a softly blurred background of glassware that reads closer to a bar than a laboratory. It was deliberately shot tight so the room would not be invented before its master frame. When the lab master is shot in scene 4, `f06` can be re-shot against it for free consistency.
  - **Logged, not fixed:** `f03` has the duvet draped on the sofa rather than around his waist, and `f07` stages him on the bed instead of at an open wardrobe. Both read correctly; neither is worth a generation unless you disagree.

- **2026-12-29** — Dialogue pass 5 complete: all 46 clips in (123.6 s). Scene audio built with `build_episode02.py`. **No tempo fitting was needed** — unlike Episode 1, every scene fit its 66 s slot on the first pass, because the script was written to the measured budget instead of to a page count.
- **2026-12-29** — **Silence check passed before a single frame was generated.** 592.1 s of voice in 660 s (90%), longest single silence 2.83 s, against Episode 1's original 61% and 33.6 s. This is the check that should have existed before Episode 1 was built; it now runs at the audio stage, before frames are paid for.

- **2026-12-29** — Dialogue pass 4: scene 7 closed, scene 8 complete (Dev's rules, delivered as one long unbroken read on purpose — it should sound like a man reciting a safety briefing), scene 9 up to Marcus's "you did the induction very well". 40/46 clips, 109.6 s.

- **2026-12-29** — Dialogue pass 3: scene 5 closed, scene 6 complete (the five-line control exchange with Dev's "he is the best one we have"), scene 7 up to "how many samples are there?". 30/46 clips, 73.9 s.

- **2026-12-29** — Dialogue pass 2: scene 3 closed, scene 4 complete (the six-line muffin exchange, which is the visual gag's whole script), scene 5 up to Zoe's "and the other thing?". 20/46 clips, 54.3 s.

- **2026-12-29** — Dialogue pass 1: scene 1 complete (six-line Dev/Marcus exchange), scene 2's single line, and the first three lines of scene 3 including Zoe's clipboard proposal (6.2 s, the longest single line so far). 26.9 s across ten clips. Measured pace is running nearer 2.2 words/s for dialogue than the 3.1 used for narration, because each clip carries its own lead-in — the projected episode voice share is therefore 92–95%, not 88%, and may need a small tempo fit on the densest scenes.

- **2026-12-29** — Script approved. Narration recorded in ten clips, 468.6 s total (71% of runtime before dialogue is added). Dialogue is 46 lines across three speakers — Marcus 19, Dev 19, Zoe 8 — which is far denser than Episode 1's 17 lines; it needs five recording passes under the ten-clips-per-turn cap.
- **2026-12-29** — Zoe auditioned and cast as `voice-05` (feminine, `en`). She carries the clipboard proposal in Scene 3 and the mortification in Scene 5, so her read must survive both.

## Notes carried from Episode 1

- Max single silence must stay under 3 s; `spread_pauses()` handles it, but the script is the real control.
- The lab is a **series set** (returns in Episodes 6 and 9). Shoot the empty master first, one figure maximum, then build singles against it.
- Zoe's sleeve-over-knuckles tell is the plant for Episode 6. It must appear in at least two of her frames.
- The muffin on the velvet cushion is the episode's visual gag and needs its own close insert, with the label card blank and angled away.
- No readable text: whiteboard rules, muffin card, monitors.
