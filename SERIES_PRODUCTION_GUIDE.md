# Series Production Guide (reusable, story-free)

This guide records the production system behind the Evan & Vivian series: formats, visual rules, voice casting, the build pipeline, review rules, Drive organisation and cleanup practice. It deliberately contains no plot, scene content or story beats. Use it as the template for a new series, then replace the cast, settings and story.

---

## 1. Series format

| Item | Standard used |
|---|---|
| Episodes per season | 10 |
| Runtime per episode | About 10–11 minutes (final builds target 600 s, or 660 s for the early 11-minute cut) |
| Scenes per episode | 10 |
| Scene length | 60 s (10-minute format). Early 11-minute format used 66 s per scene. |
| Images per scene | 8 (80 per episode) from Episode 6 onward. Episodes 4 and earlier used 2–4 per scene. |
| Video | 1280×720, 24 fps, H.264, AAC audio (stereo 48 kHz, about 192 kbps) |
| Subtitles | Burned in for early episodes only; no readable on-screen text in later episodes |
| Title / end overlay | Title card and a minimal end card (early episodes) |

Keep scene timing in `scene_seconds.json` per episode. Each scene holds its frames evenly, with cross-fades (about 0.6 s).

## 2. Script standard

- Each episode script has a header block stating: episode number, the 10-scene format, the frame count, the point of view and the no-on-screen-text rule.
- Scenes are headed `## Scene N — Title (mm:ss–mm:ss)`.
- Narration is in the first-person voice of the episode's narrator. Quoted dialogue is separate and is performed by the character voice that speaks it.
- Keep each scene under about 1,500 characters so it fits a single speech call.
- Scripts are drafted first and reviewed by the user. No frames, narration or audio are generated until the user explicitly approves the script. "Continue" alone is not approval.
- Once approved, store the script as `script.txt` in the episode folder and add a `STATUS.md`.

## 3. Visual style and consistency

- **Style:** realistic 3D anime, 16:9, natural lighting and a consistent palette (not dark or gloomy). Include a style reference frame from the series in every generation prompt, so later episodes match earlier ones.
- **Character references:** keep a reference image per recurring character in `qc/consistency/refs/`. Use these as reference inputs for every frame that features that character.
- **Reference budget: two images, never more.** A generation prompt takes the style frame plus **at most one** character reference — two references total. Every reference added past that competes with the style instruction and the model resolves the conflict by collapsing to flat 2D anime, which is the single most expensive failure in the format because it is invisible until you compare the frame to the master. Episode 3 lost four frames to a three-reference prompt that produced a perfectly good drawing of a completely different series.
- **Every prompt carries a prohibition clause.** References tell the model what to draw; they do not tell it what to stop drawing. The style holds only when the prompt also says what is banned: *"no line art, no ink outlines, no flat colour fills, no cel shading, no lettering."* A prompt with references and no prohibitions drifts toward anime line art within a scene or two, and the drift is gradual enough to survive review. Prohibitions are part of the style prefix, not an optional extra.
- **Do not ask for extreme close-ups of recurring characters.** A tight crop of a face is where identity, skin shading and style all fail simultaneously, and it fails in a way that reads as a different actor. Episode 3 abandoned the format after two attempts. When the script needs intimacy, use a **shadowed or backlit medium close-up** — the character turned or half-lit, features described by silhouette and rim light rather than rendered at full size — and let the frame earn its closeness from the light instead of the crop.
- **Character bible:** one `CHARACTER_BIBLE.md` per episode. It lists each character's hair, clothing, distinguishing features, age range and setting. It is the authority when a frame conflicts with the references.
- **Adults only** for the main cast. No nudity.
- **Romance and intimacy:** keep sensual but non-graphic. Charged moments, touch and a kiss are fine. No explicit content.
- **No readable text** in any frame or video. This covers papers, labels, plaques, signs, screens and bottle labels. Check every frame at full size for readable marks.
- **Common failures to check for:**
  - Style drift away from realistic 3D anime (toward flat 2D anime, photorealism, or a darker look) in later frames. Restyle using the episode style prefix.
  - Blank or garbled labels, pages and screens. Regenerate them.
  - Character identity drift (for example, hair length or colour, or missing grey at the temples) against the bible.
  - Source-image dependencies within the same batch. Generate the source first; dependent frames fail with "Source image not found" if run in the same batch.
  - Transient generation errors. Retry the frame.
- **Vehicle rule (set by the user for one episode):** when a standing rule changes a vehicle type, apply it only to new frames. Do not regenerate accepted frames unless the user asks.

## 4. Review and acceptance process

1. Generate the frames for one scene (8 frames).
2. Build a contact sheet (`qc/epN_sceneNN_sheet.jpg`) and view it. Scan it as a flipbook first, left to right, looking only for sync drift between adjacent frames (section 5) — geography, wardrobe state, props, light. Judge the frames themselves afterwards; the drift is invisible frame by frame.
3. Read any frame that is flagged at full size.
4. Fix flagged frames, then re-check the changed frames at full size.
5. Get the user's acceptance for the scene and record it in `STATUS.md`.
6. Repeat for each scene. After all scenes are accepted, record "all frames accepted".
7. Only then build audio and video.

Track what is done in each episode's `STATUS.md`: scripts, frame status by scene, fixes, acceptance, audio checks, build and upload.

## 5. Still-to-still sync

The format holds each still for about 8.85 s and zooms 1.0→1.06, so the audience reads eight independently generated images as one continuous minute. Any variable a viewer tracks across a scene therefore has to stay put unless the script moves it. This is the format's dominant defect class: **six of the seven defects accepted in Episodes 1 and 2 were continuity drift, not rendering failures.** The user's note on the first two episodes — "some in-between images are out of sync, but not worth doing them over" — is this, and it is worth designing against rather than fixing after.

**The eight things that drift, in order of how visible they are:**

1. **Geography.** He is at the desk in one frame and at the window in the next, with no path between them. The most jarring, because the room is the one thing the eye is anchoring on.
2. **Body position and eyeline.** Who is facing whom, and who is looking at whom, flips between adjacent frames.
3. **Wardrobe state.** Hood up, hood down, jacket on, sleeves rolled — within one scene.
4. **Props.** The cup changes hand, the phone vanishes, the folder appears, the roses are a different number.
5. **Light direction and time of day.** Each prompt says "warm light" and the sun comes from a different compass point in each frame.
6. **Surface state.** Monitor on or off, whiteboard empty or complete, bed made or unmade.
7. **Hair and face.** Fringe, glasses on or off, stubble length, which brow carries the scar.
8. **Extras.** The same three background figures teleport or change clothes.

**Rules that stop it:**

- **Shoot a scene as a chain, not a batch.** Generate the master, then pass the master as a reference to the next frame, then that frame to the one after it. Parallel batches are the cause: eight prompts written from the same script paragraph each invent their own room. Slower, and the only thing that reliably holds position and props.
- **Write each prompt as a delta from the previous frame, not a fresh description.** Say what changed and what must not: "same desk, same window behind camera-left, cup now in his left hand."
- **One room, one horizon, per scene.** Keep the camera inside a 90° arc of the master, and repeat the standing positions verbatim in every prompt of the scene ("he is at the desk; the door is behind him; the window is camera-left").
- **A light compass and a props register per scene.** Both go in the frame plan before any generation: where the light comes from, and every prop in play with its position. A prop moves only when the script moves it.
- **Check the sheet like a flipbook before judging any frame.** Place the eight frames side by side and scan for teleports first. The contact sheet is the only place this error is visible — each frame is convincing on its own, which is exactly why it survives full-size review.
- **Design beats that do not need to be continuous.** Two stills cannot show continuous action, so write the scene so nothing has to cross the frame: hold on the *reaction* rather than the movement, and if a character must move, cut to a wide and establish a new master afterwards. Half of the sync errors seen so far were shot lists asking a still to depict motion.
- **Attribution drift is the drift nobody checks for.** The eight visible variables are all properties of the frame; this one is a property of the *plan*. A dialogue scene has two people in it, and a frame described as "Elena's reaction" gets generated, accepted, and placed against the line it was written for — and then, three frames later, the sheet has the listener reacting to their own question and the speaker silent. It reads as a bad edit rather than a bad image, so nobody flags the frame. The cause is prose: frame notes written as "she reacts" or "he looks away" do not record *who spoke last*. Fix it in the frame plan: every frame is numbered against **one** line, and the note states speaker, listener and where the listener's eyeline is. Read the sheet in script order and check that the eyeline alternates the way the dialogue does.
- **Accept and record the residue.** With eight stills a scene, some drift is inherent. When it is small and the frame is otherwise right, log it in the episode's `STATUS.md` under accepted-not-fixed rather than reshoot — but only for drift the audience will read as a beat, never for a costume change or a teleport.

## 6. Voice casting

- The narrator keeps one fixed voice ID across the whole series.
- The point-of-view character usually uses the narrator's voice for their own dialogue, unless the series changes point of view for a particular episode. If it does, record that change in the cast record.
- Every other speaking role gets its own distinct, consistent voice ID. A new speaking role must be auditioned and cast before its dialogue is generated.
- Use separate IDs for named and unnamed speaking roles. Do not reuse IDs across different characters.
- Record the cast in `VOICE_CAST.md` and the dialogue map in `DIALOGUE_PLAN.json` (role, voice ID, and the lines for each master clip).
- Voice audition: each new voice is auditioned with about 15 seconds of script text, and the user picks from two candidates.
- Casting for this series (reusable only if the series returns to the same characters):
  - Narrator / point-of-view character: `voice-00` (masculine, en-US).
  - Lead female: `voice-01`.
  - Supporting roles were assigned `voice-02` to `voice-09`, `voice-11`, `voice-12` and `voice-13` as they were introduced. See `VOICE_CAST.md`.

## 7. Build pipeline

- **Narration:** one speech call per scene for narration-only text, plus one call per quoted line for each character. Narration clips use the narrator's voice with all quoted speech removed.
- **Scene audio:** each scene is its narration clip followed by that scene's character lines in script order, with short gaps. Scene length is the larger of the target scene length and the audio length plus about 1.2 s.
- **Frames to video:** each scene is built from its frames with a slow zoom (Ken Burns effect) and cross-fades, then concatenated.
- **Music:** an original underscore is generated locally (for example, a looped ambient track). No licensed music.
- **Build scripts:** one script per episode (`build_episodeNN.py`). Adapt the previous one rather than writing from scratch. Hard-code the dialogue order in a `DIALOGUE_ORDER` map and keep it in script order.
- **Build modes:** a preview or draft run, then a `--final` run once the user approves the build.
- **Verification:** check the output with ffprobe (duration, resolution, codec) and volumedetect (mean and peak levels). Typical targets were mean around −25 to −28 dB and peak below 0 dB.
- **Audio QA:** measure narration and dialogue clip lengths. Confirm that clips with the same text are not identical. Check distinct voices for distinct characters.

## 8. Google Drive organisation

- Project root folder for the series, with one subfolder per episode, named `Episode NN - Title`.
- Each episode folder contains: the final MP4, the sources ZIP (frames and scripts), and the cast/status notes.
- Place a `Production` folder beside the episode folders, with an `Archive` subfolder for superseded files and a `START_HERE.md` index.
- Keep file IDs stable. Moving a file keeps its ID, so references stay valid.
- **Deletion rule:** use trash, never permanent deletion, unless the user explicitly asks for permanent deletion. Before trashing anything, list the files with their IDs and get the user's confirmation.
- **Replacing a file:** replace the file under the same ID only when the user approves the re-render.
- Keep the current finals and sources in every episode folder.

## 9. Workspace layout

```
<series-root>/
  README.md                  project overview and scene map (early episodes)
  PROJECT_CONTEXT.md         current scope and build status
  SERIES_PLAN.md             season outline and production status
  EPISODE_FORMAT.md          required episode format and timing
  VOICE_CAST.md              voice IDs by role (authoritative)
  DIALOGUE_PLAN.json         dialogue masters and roles
  DRIVE_README.md            Drive folder links and status
  CLEANUP_LOG.md             every cleanup action, with reason
  build_episodeNN.py         per-episode build scripts
  compose_music.py           original underscore generator
  qc/                        contact sheets, consistency references, QC files
    consistency/refs/        one reference image per recurring character
  assets/                    music and shared assets
  episodes/episodeNN/
    script.txt               approved script
    STATUS.md                running status log
    CHARACTER_BIBLE.md       per-episode character bible
    VOICE_CAST.md            per-episode cast (if new voices were added)
    scene_seconds.json       per-scene lengths
    images/                  final frames
    narration_text/          per-scene narration text
    audio/ or voice_work/    generated speech masters
    build/                   intermediates (regenerable)
    <final>.mp4              approved final video
```

## 10. Workspace cleanup rules

- Remove only regenerable intermediates (caches, scene segments that the build script regenerates), verified byte-identical duplicates, and superseded drafts or versions.
- Keep all finals, approved sources, scripts, accepted frames and the user's templates.
- Log every removal in `CLEANUP_LOG.md`: what was removed, why, and how it was verified.
- Do not clean up without user request.

## 11. Lessons learned

- Confirm the frame count and runtime before building. Early episodes changed format several times (2 to 4 to 8 frames per scene; 11 to 10 minutes), so each format change needs a written standard.
- Check frames at full size for unreadable text and style drift. Contact sheets alone miss blank or garbled labels.
- A reference image per character is essential. Without it, hair and clothing drift between episodes.
- When a frame is regenerated, rebuild its contact sheet. Stale sheets caused confusion.
- Keep a single authoritative cast file. The cast was updated mid-series, and the status notes were the only way to find which voice was used where.
- Log all fixes and acceptance in `STATUS.md` as they happen, not at the end.
- Generate each scene as a reference chain, not a parallel batch. In Episodes 1 and 2 nearly every defect that survived to the draft was a still that disagreed with its neighbour about where someone was standing or what they were holding, and the cause was eight prompts written in parallel from one script paragraph. See section 5.
- Long generation batches can fail on individual frames. Retry the failed frame and verify it, rather than rebuilding the whole batch.
- Drive listings are truncated for large folders. Use per-folder queries (by parent folder ID) when checking contents.

## 12. Checklist for a new series

1. Agree the format: episode count, runtime, scenes per episode, frames per scene, resolution and frame rate.
2. Write the season outline. Keep it as an outline until each episode's script is drafted.
3. Build the character bible and the reference images for each recurring character before generating any frames.
4. Cast the narrator and each speaking role with auditioned voices. Record them in `VOICE_CAST.md`.
5. Draft the first script. Get explicit user approval before generating anything.
6. Generate frames scene by scene. Review each scene and record the acceptance.
7. Generate narration and dialogue. Check distinct voices and clip lengths.
8. Build the video with a draft run, then the final run after approval. Verify with ffprobe and volumedetect.
9. Upload to the episode's Drive folder. Keep the file ID in `DRIVE_README.md`.
10. Repeat from step 5 for each episode.
