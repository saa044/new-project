# Episode 1 — "The Anomaly" — status

**Current stage:** script in review. Nothing has been generated.

## Checklist

| Step | State | Notes |
|---|---|---|
| Season outline | Done | [`../../SERIES_PLAN.md`](../../SERIES_PLAN.md) |
| Episode 1 script draft | **Done — v1 for review** | `DRAFT_ep01_script.md` |
| Script approved by user | **Yes — 2026-12-29** | 660 s cut, realistic 3D anime |
| Script stored as `script.txt` | **Done** | v2 comedy pass applied 2026-12-29; same timings |
| Series character bible | Done | [`../../CHARACTER_BIBLE.md`](../../CHARACTER_BIBLE.md) |
| Episode character bible | Done (draft) | `CHARACTER_BIBLE.md` |
| Character reference frames | **Done** | 8 character refs + series style frame in `qc/consistency/refs/` |
| Voice auditions (Marcus, Naledi, Dev, Mrs. Vance) | **Done** | `voice-00` Marcus, `voice-01` Naledi, `voice-02` Dev, `voice-03` Mrs. Vance |
| Frame plan (80 frames) | **Done** | `FRAME_PLAN.md` |
| Frames generated | **80 of 80** | All rejects cleared; awaiting your acceptance of the set |
| Contact sheets reviewed | **All 10 scenes** | `qc/ep01_scene01_sheet.jpg`, `ep01_scene02_sheet.jpg`, `ep01_scene03_sheet.jpg`; all frames checked at full size |
| Scene acceptance (10 scenes) | Awaiting the user's acceptance |
| Narration + dialogue audio | **Complete**: 10 narration + 17 dialogue clips, 10 scene mixes |
| Draft build | **v3 rebuilt 2026-12-29** after the frame fix — 660.00 s, 720p24, max silence 2.5 s, mean −26.0 dB, peak −7.9 dB |
| Final build | Awaiting sign-off on draft v3 |
| Uploaded to Drive | Draft uploaded to the Episode 01 folder |

## Sign-off

**Accepted by the user 2026-12-29:** "1 and 2 is good, some in between images are out of sync, but not worth doing them over." Episodes 1 and 2 are approved as delivered, with the in-between sync drift accepted rather than reshot.

The drift note is recorded as a production lesson, not an episode defect: see `SERIES_PRODUCTION_GUIDE.md` section 5 (still-to-still sync) and the per-scene sync register now required in each episode's `FRAME_PLAN.md`.

## Log

- **2026-12-29** — Draft build assembled with `build_episode01.py`: 10 scene segments of exactly 66.00 s each (8 stills, alternating 6% zoom, 0.6 s cross-fades), concatenated to 660.00 s, underscore synthesised by `compose_music.py` (original, 660 s, mean −27 dB) and ducked under speech with a sidechain compressor. Final mix normalised to a mean of −26.0 dB, peak −7.2 dB. Output verified with ffprobe: 1280x720, 24 fps, H.264 High, AAC 48 kHz stereo at 193 kb/s. Draft uploaded to Drive as `magnetic_ep01_draft_v1.mp4` (`1l_c_VC5eStLoraUTtG-6GrhKPdag5oa_`). Renders are gitignored — they live in Drive.
- **2026-12-29** — Dialogue pass one: 10 of 17 clips generated — Marcus in scenes 1, 3, 5, 6, 7, Naledi in scenes 4 and 5 (the muffin escalation, ending on "Three muffins."). Clip lengths logged in `DIALOGUE_PLAN.json`. Remaining: Marcus scene 8, the five-line Dev alternation in scene 9, and Mrs. Vance's door speech in scene 10.
- **2026-12-29** — f76 reshot with a young man's hand; the frame set is now clean of rejects. Narration generated for all ten scenes in `voice-00`. Measured with mutagen: 28.0, 31.9, 31.1, 35.0, 26.7, 30.4, 33.2, 35.7, 17.3, 35.2 s — 304.5 s total against 660 s of scene time.
- **2026-12-29** — Scene 10 built and the frame set completed: 80/80. Corridor master first (f73), then the peephole run, the key turning, and the door opening. f67 and f71 were both fixed (blank screen, younger hand). **f76 is the last reject** — his hand braced on the door rendered old and wrinkled. One reshoot and the frame set is done.
- **2026-12-29** — Scene 9 built at night. f64 fixed: the flat is no longer mirrored — bed on the brick wall, desk with the monitor along it, three plants on the right sill. f60's hair relaxed to dark brown rather than true black; logged as a minor drift and left, since it reads as lamp warmth. Two new rejects: **f67** shows faint content on the phone screen instead of a blank glow (a rule break, not just a taste call) and **f71**'s hand reads older than Marcus's. Also noted: f68's legs are bare where he should be in sweatpants.
- **2026-12-29** — Scene 8 built, including a new bathroom master (f59). f53 was reshot and now has a young man's hand. Two fresh rejects, both queued: **f60** (the mirror close-up) rendered his hair a lighter brown than the black in every other frame, and **f64** mirrored the flat — the bed has moved under the window instead of sitting against the brick wall. Both are continuity errors, not taste calls.
- **2026-12-29** — Scene 7 built. Mr. Ndlovu got a proper reference frame (`qc/consistency/refs/mr_ndlovu.jpg`) before he entered the episode, so the runner stays consistent for the season. f54 was rejected on identity and expression — it returned a paler, younger man wearing a faint smile when the beat needs a tired man declining a call — and reshot against f52 plus his portrait. **f53 is still a reject:** the hand holding the phone reads as an elderly man's. Reshoot queued.
- **2026-12-29** — Scene 6 built on the street master. f43 was reshot: the first version had the two women turning but no Marcus in frame, so the turn had no object. Now both women stare down the pavement at him as he walks away, oblivious. Shopfronts, awnings and shutters checked at full size for text — all clean.
- **2026-12-29** — Scene 5 built against the café master, with a one-off identity reference for the keys woman (f36) so she holds across five frames. f37 first came back with the receipt gag but without her returning to her seat, so it was reshot to carry both beats in one frame. Name tags, receipt and key fob all checked at full size: blank.
- **2026-12-29** — Café restyle per the user ("restyle to match"). The old shop master pulled the model toward soft cartoon 3D; a rebuilt master with the style frame as reference swung to flat 2D. The fix was to shoot the master as an empty room with a single figure — multi-character wides are what collapse into illustration. New master is realistic 3D, and f28, f29, f30 and f31 were rebuilt from it. f31 was also restaged from Marcus's point of view at the door, so the room stares straight back: the gag now reads in one look. Old f31 kept out of the set.
- **2026-12-29** — Scene 4 built. The shop master (f27) first came back as flat 2D anime with a wordmark on the espresso machine — rejected for style drift and text, regenerated in 3D. The badge on the final machine was illegible but smudged, so it was softened with a local blur rather than a third reshoot. f31 (the room going silent) missed its staging: the women sit chatting instead of turning toward the door, and a retry produced near-identical staging. Flagged for a different camera setup next turn — low angle from beside the counter, door glare in the foreground, each woman's head direction specified.
- **2026-12-29** — Scene 3 frames generated from a dedicated street master (f17). Two rejects refixed: f18's dog-owner first came back in sports underwear rather than running kit (wardrobe/standards failure), and f21 rendered the pedestrians without Marcus in shot so the gag had no subject. Both regenerated and re-checked.
- **2026-12-29** — Scene 2 frames generated (8/8) with the new hard-hat gag on the television. f03 wardrobe fixed. Scene 2 review sheet built.
- **2026-12-29** — Comedy pass (v2) per the user: gag-bank engine written, Mr. Ndlovu added as the running random beat, Episode 1 rewritten with stronger laughs and a "three muffins" button. Frame plan updated for the new visual gags. Scene 1's frames remain valid — only its narration text changed.
- **2026-12-29** — Scene 1 frames generated. Three (f03, f05, f08) were regenerated against f01 as the set reference after the first pass flipped the flat's layout — bed on the wall, desk with dark monitor, three plants on the right sill. Contact sheet reviewed; acceptance still pending.
- **2026-12-29** — Script approved. Format reset to the 660 s cut (10 × 66 s). Style locked to realistic 3D anime. Eight character references and the series style frame generated and checked. 80-frame plan written. Scene 1 started.
- **2026-12-29** — Four Episode 1 voices auditioned and cast: `voice-00` Marcus/narrator, `voice-01` Naledi, `voice-02` Dev, `voice-03` Mrs. Vance. Recorded in `../../VOICE_CAST.md` and `../../DIALOGUE_PLAN.json`.
- **2026-12-29** — Season outline and cast locked. Workspace scaffolded from the production guide. Episode 1 drafted to the 10-scene / 8-frame / 600 s format. Drive tree created for all ten episodes. Four Episode 1 voices sent to audition. No generation started, per the approval rule.

## Audio QA

| Scene | Narration | Scene slot |
|---|---|---|
| 1 | 28.0 s | 66 s |
| 2 | 31.9 s | 66 s |
| 3 | 31.1 s | 66 s |
| 4 | 35.0 s | 66 s |
| 5 | 26.7 s | 66 s |
| 6 | 30.4 s | 66 s |
| 7 | 33.2 s | 66 s |
| 8 | 35.7 s | 66 s |
| 9 | 17.3 s | 66 s |
| 10 | 35.2 s | 66 s |

304.5 s of narration in a 660 s cut, and dialogue adds roughly 55 s more. The cut will therefore breathe: frames hold, the underscore carries the gaps. That suits the dry tone, but it is a choice worth seeing once before we commit to it. If it feels slack, the fix is shorter scene holds, not faster narration.

## User feedback on the draft (2026-12-29)

> "The voice on episode 1 does not work, too many long blank spaces where you only hear background music play."

**Confirmed by measurement.** Voice is 400.9 s of 660 s (61%). Dead air per scene ran 18.8–33.6 s, sitting at the end of each scene. Two separate faults:

1. **Mix fault (fixed).** The underscore sat only about 5 dB under speech, so the gaps read as "a music track playing by itself" rather than room air. Music bed lowered 11 dB (`MUSIC_GAIN_DB`), mix rebuilt and remuxed → `magnetic_ep01_draft_v2.mp4`.
2. **Script fault (fix drafted, awaiting approval).** The v2 script is written at 3.1 words/s, which cannot fill 66 s scenes. Remedy is roughly 180 s of added narration, one paragraph per scene — see `script_v3_voice_pass.md`. Nothing recorded is discarded and no frames change.

## Voice pass v3 — what changed

User note: too much air, music playing on its own. Fixed in three moves:

1. **Ten added narration paragraphs recorded** (`nar_extra_scNN.mp3`, 220.4 s total), appended inside their own scenes. No existing clip moved, no frame regenerated.
2. **Scene audio rebalanced.** Three scenes overran their 66 s slot after the addition; each was pulled back with a 0.5–3.4% pitch-preserving tempo fit (`atempo`), which keeps the runtime exact and is not audible at these ratios.
3. **Air redistributed.** `spread_pauses()` in `build_episode01.py` takes each scene's remaining slack and pushes it into the natural sentence pauses, capped at 1.35 s per gap. Previously all the slack piled up at the end of the scene, which is why it felt like the episode kept stopping.

| | Before (v2) | After (v3) |
|---|---|---|
| Voice in 660 s | 400.9 s (61%) | 645.7 s (98%) |
| Longest stillness | 33.6 s | **2.5 s** |
| Gaps over 5 s | 10 | **0** |
| Runtime | 660.00 s | 660.00 s |

Draft v3: `magnetic_ep01_draft_v3.mp4`, uploaded to Drive.

## QC correction (2026-12-29)

Five reshot frames (`f31`, `f53`, `f67`, `f71`, `f76`) had never been normalised and were sitting at 1365×768 and 1376×768 instead of 1280×720. The exported video was unaffected — the build scales and crops every still — but the delivered frame assets were off-spec. All five corrected, affected sheets and the full board regenerated and reviewed, and the episode rebuilt from the corrected frames: **660.00 s, 1280×720, 24 fps, H.264 High, AAC 48 kHz stereo 192 kb/s, mean −26.0 dB, peak −7.9 dB**, three scene tempo fits as before (sc 3 at 1.034×, sc 4 at 1.029×, sc 10 at 1.005×). Sources ZIP rebuilt with the corrected frames. See `qc/QC_REPORT.md`.

## Draft build notes

- Every scene lands on its exact 66.00 s slot, so the episode is exactly 11:00.
- Speech occupies 32–47 s of each scene; the rest is held frames and underscore. This is the pacing choice flagged earlier — it plays deliberate rather than rushed, but it is the first thing to judge when you watch.
- Encoder preset for the draft was `veryfast`; the final pass re-encodes at `medium` for a cleaner still-image render.

## Open items

1. Scene 1 is mid-generation: f01 exists, f02–f08 need the next turn (image cap is 10 per turn).
2. Title card / end card: keep the guide's default, or open straight on the cold open? Not yet decided.
3. ~~**f03 fix.**~~ Fixed: regenerated with a grey tee. Matches f01/f04/f05.
4. **f01 note:** the desk monitor reads as a bright blank screen; every other frame has it dark. Harmless (no text) but flagged for a continuity regenerate if you want it consistent.
5. **f24 note:** the café reads as quiet at the end of the street; Marcus is small in frame approaching it. If you want it busier (people inside, chairs out), say so and I will re-stage it.
6. ~~**Style drift.**~~ Resolved: café interiors rebuilt to the realistic finish and now match the street and the flat.
7. ~~**f31 reject.**~~ Fixed and restaged as a POV shot.
8. **f08 note:** composition is weighted to the window and the plants; Marcus is small at the left of frame. Works as an establishing shot, but say the word and I will re-push him toward centre.
