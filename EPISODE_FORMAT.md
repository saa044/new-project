# Episode format (locked)

**This file is the detail behind hard lock HL-1 in `SERIES_PRODUCTION_GUIDE.md`.** The guide holds the complete rule set, including HL-2 to HL-10 (no readable text, two references plus a prohibition clause, chain-not-batch, no extreme close-ups, one voice per role, the approval gate, never force-push). Where the two files disagree, the guide wins.

| Item | Standard |
|---|---|
| Episodes per season | 10 |
| Runtime per episode | **660 s (11:00)** — locked by the user on 2026-12-29 (HL-1) |
| Scenes per episode | 10 |
| Scene length | 66 s nominal |
| Frames per scene | 8 |
| Frames per episode | 80 |
| Image aspect | 16:9 |
| Video | 1280×720, 24 fps, H.264, AAC stereo 48 kHz ~192 kbps |
| Subtitles | Burned in only if the user asks; no readable text inside frames either way |
| Titles | Title card + minimal end card |
| Music | Original underscore generated locally; no licensed tracks |

## Timing model

- Each scene holds its frames evenly, with ~0.6 s cross-fades between them.
- Scene length = max(66 s, audio length + 1.2 s). If the audio for a scene runs past 64.8 s, the scene and the episode grow; log the change in the episode's `STATUS.md` and `scene_seconds.json`.
- Scene audio = narration clip, then that scene's character lines in script order, with short gaps.
- **Air is redistributed, never dumped.** `spread_pauses()` in the build script pushes each scene's leftover seconds into its natural sentence pauses, capped at 1.35 s per gap. Episode 1's first cut failed here: all the slack piled up at scene end, giving 33-second silences and a 61% voice share. Never ship a scene whose air sits in one block.
- **If a scene's audio exceeds 64.8 s, fit it with a pitch-preserving tempo change of at most 4%** (`atempo`). Do not grow the episode. Episodes 1 and 3 stayed at or under 3.4% without complaint; Episode 3's Scene 4 approached 6.9% and was re-recorded short instead, because above ~4% the fit is audible.
- **Overrun order of preference:** trim the text and re-record, then a fit of at most 4%. Never grow the episode.

## Voice budget (added after Episode 1's failed cut)

The narrator reads at **3.23 words per second** (measured over 1,481 words and 459.0 s of Episode 3's masters; the earlier 3.1 figure came from the first 27 clips). One 66 s scene therefore needs **about 194 words of spoken text** — narration plus dialogue — to land at 92–96% voice with air for the jokes. Word estimates still drift by up to ±4 s per scene, so the checker is a gate, not a measurement: measure the recorded clips afterwards.

| Check | Standard |
|---|---|
| Words per scene | 185–200 (430–480 per scene if the scene is fully dialogue-driven) |
| Estimated voice per scene | 55–64.8 s |
| Episode voice share | 92–96% of 660 s |
| Longest single silence | under 3 s |

Run `python3 check_script_budget.py episodes/episodeNN/DRAFT_epNN_script.md` before asking for approval. A script that fails this check is not ready, however good the writing is.

## Script standard

- Header block: episode number and title, the 10-scene format, frame count, point of view and the no-on-screen-text rule.
- Scene headings: `## Scene N — Title (mm:ss–mm:ss)`.
- Narration: first person, the episode's POV character. Quoted speech is separated out and performed by the character's own voice.
- Narration-only text must be under ~1,500 characters so it fits one speech call.
- Drafts live in the episode folder as `DRAFT_epNN_script.md`. On approval, the same text is stored as `script.txt`; nothing is generated before that.

## Frame rules

- Style: **realistic 3D anime**, 16:9, natural lighting, bright consistent palette. Locked 2026-12-29; the key art is an identity reference only, not a style reference.
- Every prompt carries the series style reference frame plus the per-character reference for anyone in the frame.
- No readable text anywhere: phone screens, notification stacks, TV graphics, coffee cups, notebooks, signage and vehicle plates are blank, blurred or angled away.
- Check every frame at full size, not just on the contact sheet.
- **Blank documents:** describe the structure as well as the blankness ("plain grey newsprint, faint empty column rules, no letter", "a page of grey rules, a blank rectangle at the foot"), or the structure fills with type. Check every text-bearing object at 300% crop.
- **Set masters:** shoot each set once as an empty room with at most one figure in it, then build the scene's other frames against that master. Crowded wide shots are what collapse into flat illustration — group scenes must be staged in singles, two-shots and POV frames instead.

## Delivery

```
episodes/episodeNN/
  script.txt              approved script
  STATUS.md               running log
  CHARACTER_BIBLE.md      episode bible (wardrobe, sets, background cast)
  scene_seconds.json      final per-scene lengths
  images/                 frames
  narration_text/         per-scene narration text
  audio/                  speech masters
  build/                  regenerable intermediates
  magnetic_epNN_final.mp4 approved final
```
