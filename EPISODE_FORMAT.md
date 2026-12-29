# Episode format (locked)

| Item | Standard |
|---|---|
| Episodes per season | 10 |
| Runtime per episode | **660 s (11:00)** — locked by the user on 2026-12-29 |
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
