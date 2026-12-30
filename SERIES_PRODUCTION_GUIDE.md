# Series Production Guide

The production system behind the series: formats, visual rules, voice casting, the build pipeline, review practice, Drive organisation and cleanup. **It contains no plot, no scene content and no story beats.** Use it as the template for a new series, then replace the cast, settings and story.

Every rule below falls into one of two classes, and the class is marked on the rule:

- **[LOCK]** — a hard lock. Decided by the user, or bought at the cost of a shot episode. Do not change it, soften it, or "improve" it within a series. Changing a lock requires the user's explicit instruction, and the change is recorded here with a date.
- **[RULE]** — earned practice. Follow it by default; it may be revised as evidence arrives.

---

## 0. Hard locks

These are the non-negotiables. If anything in this document contradicts them, the lock wins.

| # | Lock | Why it is locked |
|---|---|---|
| **HL-1** | **660 s per episode. Ten scenes. Eight frames per scene. Eighty frames. 1280×720, 24 fps.** No episode grows to fit its script; the script is fitted to the episode. | The runtime was renegotiated three times early in the series. Every renegotiation invalidated work already built. |
| **HL-2** | **No readable text anywhere in any frame** — papers, screens, signs, labels, plaques, whiteboards, name plates, phone screens, badges, cheque amounts, contracts, cards. Blank, angled away, out of focus, or declared blank in the prompt. | The user's instruction, repeated as a standing rule across episodes. |
| **HL-3** | **Adults only. Sensual, never graphic.** | The user's instruction. |
| **HL-4** | **Two reference images per prompt, maximum** — the series style frame plus one character or one scene frame — **and every prompt carries a prohibition clause.** | Above two references the model abandons the style to resolve the conflict, silently. See §3. |
| **HL-5** | **A scene is shot as a chain, never as a parallel batch.** Master first, then each frame against the frame before it. | Parallel prompts are the root cause of the format's dominant defect class. See §5. |
| **HL-6** | **No extreme close-ups of recurring characters.** Intimacy is shot backlit, shadowed, or turned — medium, not tight. | Tight faces fail identity, skin and style simultaneously, and read as a different actor. |
| **HL-7** | **One fixed narrator voice for the whole series; one distinct voice per speaking role; no voice ID used for two characters; a role is auditioned and cast before any of its lines are generated.** | Casting drift is unfixable after the fact — the audio has to be re-recorded, and the actor's absence is audible. |
| **HL-8** | **Nothing is generated before the script is approved.** A contact sheet's acceptance is per scene. "Continue", "go on", or silence is not approval. | The approval gate is the only place the user can stop an expensive wrong turn for free. |
| **HL-9** | **A prompt that needs a caption to work is a prompt that has failed.** If the beat only lands with an explanation attached, rewrite the beat. | Applies to gags and to continuity: neither may be propped up in prose the audience never sees. |
| **HL-10** | **Never force-push a working branch, and never rewrite published history to tidy it.** Recover with fetch, compare, reapply, commit. | Recovery cost is minutes; a lost history is unbounded. |

---

## 1. Series format

| Item | Standard |
|---|---|
| Episodes per season | 10 |
| Runtime per episode | **660 s (11:00)** — [LOCK] HL-1 |
| Scenes per episode | 10, nominal 66 s each |
| Frames per scene | 8 |
| Frames per episode | 80 |
| Image aspect | 16:9 |
| Video | 1280×720, 24 fps, H.264 High, yuv420p, setsar=1 |
| Audio | AAC stereo 48 kHz, ~192 kbps |
| Loudness | mean ≈ −26 dB, peak ≤ −7 dB |
| Subtitles | Burned in only on the user's instruction; the no-text rule applies to frames regardless |
| Music | original underscore generated locally; no licensed tracks |

Keep per-scene timing in `scene_seconds.json`. Frames hold evenly with ~0.6 s cross-fades. Zoom 1.0→1.06, alternating direction per scene so consecutive scenes do not breathe in unison.

**Format history, for reference only:** earlier cuts used 2–4 frames per scene, 11-minute shows at 66 s per scene, and a 10-minute show at 60 s per scene. Every change was expensive and none of them is available any more. HL-1 exists because of this table's history, not in spite of it.

## 2. Scripting and the word budget

- Header block: episode number and title, the format line (`10 scenes × 66 s = 660 s · 8 frames per scene (80) · 1280×720, 24 fps`), point of view, cast with voice IDs or `uncast`, the three-beat comedy engine, and the continuity paragraph.
- Scene headings: `## Scene N — Title (mm:ss–mm:ss)`, then `**NARRATION**` and `**DIALOGUE**`, dialogue as `ROLE: "line"`.
- Narration is first person, past tense, and performed by the narrator's voice. Quoted lines are performed by their own character voice. Narration-only text must stay under ~1,500 characters so it fits a single speech call.
- Drafts live in the episode folder as `DRAFT_epNN_script.md`; on approval the same text is stored as `script.txt`.

**Budget by measurement, never by estimate.**

- The narrator's pace is **3.23 words per second**, measured across 1,481 words and 459.0 s of master clips. That is 194 words per 60 s of speech.
- Target per scene: **55–64.8 s of speech** inside a 66 s slot. Below 55 s a scene sags; above 64.8 s it cannot fit without a tempo fit.
- Target per episode: **90–93% voice**. Every second of silence is air the audience notices.
- Practical scene mix: 130–160 narration words plus 4–6 short dialogue lines. Dialogue costs roughly 3.2 s per line plus 0.35–0.55 s of gap.
- Run `python3 check_script_budget.py episodes/episodeNN/DRAFT_epNN_script.md` before asking for approval. A script that fails the check is not ready, however good the writing is.
- **Word estimates drift up to ±4 s per scene.** The checker is a gate, not a measurement: measure the recorded clips before trusting the number.
- **Cut the words the pictures already say.** A line describing a frame that is on screen is a wasted second, and those seconds are what force tempo fits. Cut narration, not detail: the picture carries the detail.
- **When a scene overruns, trim the text and re-record; do not stretch the audio.** A tempo fit is acceptable up to ~1.04×; beyond that it is audible and the performance starts to sound wrong. This one rule cost one re-record in one episode and saved the joke that scene existed for.

## 3. Visual style and consistency

- **Style:** realistic 3D anime — photographic skin, real fabric weave, natural light, consistent palette, never dark or gloomy. 16:9. The style reference frame goes into every prompt. The key art is an identity reference only.
- **Opener, verbatim, in every prompt:** *"A frame from a live-action film shot on 35mm — photographic skin, real fabric weave, no line art, no ink outlines, no flat colour fills, no cel shading."*
- **Character references:** one reference image per recurring character in `qc/consistency/refs/`. Used whenever that character is in frame.

**[LOCK] HL-4 — the reference budget and the prohibition clause.** Two images per prompt: the style frame plus one more. The prohibition clause is not decoration; without it the model drifts toward anime line art inside a scene or two, and the drift is gradual enough to pass review frame by frame. A prompt with three or more references returns a competent illustration *of the wrong series*.

**[LOCK] HL-6 — no extreme close-ups of faces.** When the script wants intimacy, shoot a shadowed or backlit medium close-up: the subject turned, half-lit, features carried by silhouettes and rim light. Let the frame earn its closeness from the light, not from the crop.

**The chain/reference split. [RULE, learned the expensive way]** Chaining a frame to its predecessor holds geography and props and *loses the face*: at close range a chained frame renders the character as generic anime, because the previous frame is a picture, not an identity. So:

- passing **the previous frame** = geography, wardrobe state, props, light;
- passing **the character reference** = identity, skin, face;
- at close range, the character reference wins. At wide range it does not matter.

When a frame needs both and only two references are allowed, prefer the character reference and restate the geography **in words** as a delta ("same bench, same pond behind him, bandstand clipped at the right edge").

**The blank-document recipe. [RULE]** Papers must be described as *blank paper*, and their structure must be described too, or the model fills the structure with type: *"plain grey newsprint with faint empty column rules, not one letter, not one word, not one headline."* The same applies to notebooks ("open, completely blank pages"), contracts ("a page of grey rules, no letters anywhere, a blank rectangle at the foot"), phone screens ("dark and blank"), and meters ("a needle, a face with no numbers"). Any instrument, dial, badge, lanyard, or document is a text risk until it is declared blank.

**Stains, not smudges. [RULE]** Writing that must be destroyed cannot be "smudged" or "blurred handwriting" — the model renders it as fluent cursive. It must be a **rubbed-in ink stain with no letterforms**.

**Known image failures, and the counter:**

| Failure | Counter |
|---|---|
| Style collapse to flat 2D | ≤2 refs + prohibition clause; character ref at close range |
| Lettering leaks onto paper, signage, screens | blank-document recipe, full-size check at 300% |
| Reflections duplicate people | avoid mirror/water reflection framing, or accept only where physically inevitable |
| Crowd faces repeat as a stamp | hold crowds in soft focus or from behind; stage groups as singles and two-shots |
| "Two people layered in glass" resolves as a two-shot and the second subject loses costume | name every exclusion explicitly, including who is *not* in the frame |
| Extreme close-up identity failure | HL-6 — turn the subject, backlight it |

**Set masters. [RULE]** Shoot each set once, early, with at most one figure in it, and pass that frame downstream as the layout authority for every scene in that set. Crowded wides are what collapse into illustration; groups are staged in singles, two-shots and POV frames instead.

**Vehicle and wardrobe change rule: [RULE]** when a standing rule changes a vehicle, a costume, or a set feature, apply it to new frames only. Accepted frames are never regenerated unless the user asks.

## 4. Review and acceptance process

1. Generate one scene (8 frames), chained.
2. Build `qc/epNN_sceneNN_sheet.jpg` and look at it as a flipbook first — left to right, scanning only for drift: geography, wardrobe, props, light, extras, eyeline. Judge the pictures afterwards; drift is invisible frame by frame and obvious in sequence.
3. Check every frame that carries a text risk at **300% crop** of the risk area, not at full frame size. A contract, a notebook and a newspaper all pass at 1280×720 and fail at 300%.
4. Fix flagged frames, then re-check the changed frames, and **rebuild the sheet** — a stale sheet has caused a second review of the wrong image.
5. Get the user's acceptance for the scene and record it in `STATUS.md`, including what was accepted-not-fixed.
6. Repeat per scene. When all scenes are accepted, record "all frames accepted".
7. Only then generate audio, then build. [LOCK] HL-8.

`STATUS.md` is the running record: script state, per-scene frame status, fixes with reasons, acceptance, audio timing, build numbers, upload ID. It is written as the work happens, not reconstructed at the end.

## 5. Still-to-still sync

The format holds each still for ~8.85 s and pushes in slowly, so the audience reads eight independent images as one continuous minute. Every variable a viewer tracks across a scene must stay put unless the script moves it. In practice this is the format's dominant defect class: most defects that reach a draft are continuity drift rather than rendering failure, and drift is cheap to design out and expensive to notice.

**What drifts, in order of visibility:**

1. **Geography** — he is at the desk in one frame and at the window in the next, with no path between them.
2. **Body position and eyeline** — who faces whom, who looks at whom.
3. **Wardrobe state** — hood up or down, coat on or off, sleeves rolled, hat in hand or on head.
4. **Props** — the cup changes hand, the phone vanishes, the folder appears, the count changes.
5. **Light direction and time of day** — "warm light" from a different compass point in every frame.
6. **Surface state** — screen on or off, whiteboard empty or full, bed made or unmade.
7. **Hair and face** — fringe, glasses, stubble, which brow carries the scar.
8. **Extras** — background figures teleport or change clothes.

**Rules that stop it:**

- **[LOCK] HL-5 — chain, not batch.** Master first, then each frame against the one before it, and no parallel batches within a scene.
- **Write each prompt as a delta from the previous frame.** State what changed and what must not: "same bench, same pond behind camera-left, newspaper now flat on the slats beside his thigh."
- **One room, one horizon.** Keep the camera inside a 90° arc of the master and repeat the standing positions verbatim in every prompt of the scene.
- **A light compass and a props register per scene,** both written into the frame plan before generation. A prop moves only when the script moves it. Repeating one light compass across a whole scene is what makes eight frames look lit by one sun.
- **A legitimate reverse is not a flip.** When the camera crosses to the opposite side, fixed landmarks mirror. Record the reversal in `STATUS.md` so it is never "corrected" later.
- **Design beats that do not need continuity.** Two stills cannot depict continuous action: hold the reaction, not the movement, and if a character must move, cut to a wide and re-establish.
- **Attribution drift is the drift nobody checks for.** A frame noted as "her reaction" is generated, accepted, and placed against the line it was written for — and three frames later the listener is reacting to their own question while the speaker is silent. It reads as a bad edit, not a bad image, so the frame never gets flagged. The cause is prose that omits who spoke last. Every frame is numbered against **one** line, and its note states speaker, listener and eyeline.
- **Accept and record the residue.** With eight stills a scene, some drift is inherent. Log small drift in `STATUS.md` as accepted-not-fixed rather than reshoot — but only for drift the audience reads as a beat, never a costume change or a teleport.

## 6. Voice casting

- **[LOCK] HL-7.** One narrator voice for the series. The POV character normally speaks in the narrator's voice; if an episode changes POV, record it in the cast file. Every other speaking role gets its own ID, never shared.
- Record the cast in `VOICE_CAST.md` (role, character, type, voice ID, cast date, and the audition text used) and the line map in `dialogue_plan_epNN.json` (source of truth for clip order and role keys).
- Audition every new role with ~15 s of real script text; the user picks from two candidates. Never generate a line for an uncast role.
- Write the voice's characterisation into `VOICE_CAST.md` in one line — what the voice is *doing*. A description that only says "warm" cannot be acted against.
- Sanity-check after recording: distinct voices for distinct characters, no accidental ID reuse, and no two clips with identical text that are byte-identical.

## 7. Build and audio pipeline

- **Narration:** one speech call per scene of narration-only text. **Dialogue:** one call per quoted line, in the speaker's voice.
- **Scene assembly:** narration, a 0.55 s gap, then the scene's lines in script order with 0.35 s gaps, then a 0.50 s tail.
- **Air is redistributed, never dumped.** Spread the leftover seconds of the 66 s slot into natural sentence pauses, capped at ~1.35 s per gap, and spread the scene to ~64.8 s. A first cut shipped with all the slack piled at scene ends: 33-second silences and 61% voice. Never ship a scene whose air sits in one block.
- **Overrun order of preference:** trim the text and re-record; then a pitch-preserving `atempo` fit of at most ~1.04×; never grow the episode beyond HL-1.
- **Frames to video:** per-scene segment with slow zoom and 0.6 s cross-fades, `setsar=1`, yuv420p, then concatenate. Build scripts are derived from the previous episode's (`build_episodeNN.py`) and read the dialogue plan rather than embedding a hand-typed order.
- **Music:** original underscore, bed ducked under speech (−11 dB, sidechain), no licensed music.
- **Verification, always:** duration exactly 660.00 s; 1280×720; 24 fps; H.264 + AAC 48 kHz stereo; mean ≈ −26 dB and peak ≤ −7 dB; file size recorded. Then a final listen of at least two scenes including the longest silence.
- **Package before uploading:** `magnetic_epNN_sources.zip` containing frames, audio, narration text, script, frame plan, dialogue plan, `scene_seconds.json`, `STATUS.md`.

## 8. Google Drive organisation

- One project root folder, one subfolder per episode named `Episode NN - Title`, plus `Production` (with an `Archive` subfolder and a `START_HERE.md`) beside them.
- Episode folder contents: the final or latest MP4, the sources ZIP, and the status notes.
- Keep file IDs stable — moving a file preserves its ID, so links stay valid. Keep the IDs in `DRIVE_README.md`.
- **Replace a file in place under the same ID** only when the user approves the re-render; otherwise upload a new versioned file and archive the superseded one.
- **Deletion rule:** trash, never permanent deletion, unless the user explicitly asks for permanent deletion. List files with IDs and get confirmation first.
- Drive listings truncate on large folders: query per folder by parent ID when checking contents.

## 9. Workspace layout

```
<series-root>/
  README.md                  project overview
  PROJECT_CONTEXT.md         current scope and build status
  SERIES_PLAN.md             season outline and per-episode production status
  EPISODE_FORMAT.md          the locked format (HL-1) and timing model
  SERIES_PRODUCTION_GUIDE.md this file
  VOICE_CAST.md              voice IDs by role (authoritative)
  DIALOGUE_PLAN.json         dialogue masters and roles
  DRIVE_README.md            Drive folder links, file IDs, status
  CLEANUP_LOG.md             every cleanup action with reason
  CHARACTER_BIBLE.md         series bible (identity, wardrobe, sets)
  CONTINUITY.md              rulings on contradictions, with dates
  build_episodeNN.py         per-episode build (--audio / --video / --assemble)
  check_script_budget.py     word-budget gate
  measure_audio.py           per-scene measurement of generated clips
  compose_music.py           original underscore generator
  qc/                        contact sheets, full boards, QC report
    consistency/refs/        one reference image per recurring character + style frame
  assets/                    music and shared assets
  episodes/episodeNN/
    DRAFT_epNN_script.md     draft, then script.txt once approved
    FRAME_PLAN.md            80 frames, set masters, lighting compass, props register
    STATUS.md                running status log
    CHARACTER_BIBLE.md       per-episode bible where it differs from the series one
    dialogue_plan_epNN.json  line order and role keys
    scene_seconds.json       final per-scene lengths
    images/                  frames, per-scene numbering
    narration_text/          per-scene narration text (source of truth for re-records)
    audio/                   speech masters
    build/                   regenerable intermediates
    <final>.mp4              approved video
    magnetic_epNN_sources.zip delivery package
```

## 10. Workspace cleanup rules

- Remove only regenerable intermediates, verified byte-identical duplicates, and superseded drafts.
- Keep all finals, approved sources, scripts, accepted frames and the user's templates.
- Log every removal in `CLEANUP_LOG.md`: what, why, how it was verified.
- Do not clean up without the user asking.

## 11. Lessons learned

- **Formats change and cost money.** Write the format down once, lock it (HL-1), and fit the work to it.
- **Word budgets are estimates until the clips exist.** Measure, always. A scene estimated to fit came in 2.5 s over and cost a re-record.
- **A tempo fit above ~1.04× is audible.** Prefer the trim.
- **Two references and a prohibition clause**, or the style goes.
- **Chain for geography, character-reference for faces.** They are not interchangeable, and the failure looks like a good frame.
- **Blank documents need their structure described**, or the structure fills with type. Check at 300%.
- **A stale contact sheet causes a second review of the wrong image.** Rebuild it whenever a frame changes.
- **Keep one authoritative cast file.** Cast notes scattered across status logs are how a voice ID gets reused.
- **Log fixes and acceptance as they happen.** Reconstructed logs are wrong logs.
- **Drive listings truncate.** Query by parent folder ID.
- **An ambiguous "continue" is not an approval (HL-8).** A session where the user says "continue" after a script is presented will be read as permission if the agent is not strict about it; one episode's first two scenes were shot that way and had to be flagged afterwards. When approval is genuinely unclear, ask in one line rather than generating.
- **Expect the local git history to be reset under you.** The remote is authoritative: fetch, compare, re-apply, commit, push. Never force-push (HL-10).
- **Generated files are large.** Video and audio stay out of Git; the package goes to Drive. **Package and upload in the same sitting** — a sources ZIP that is built but not uploaded does not exist anywhere safe, because untracked files do not survive a workspace rebuild. One episode's ZIP was built, logged as done, and lost exactly this way.
- **A cleanup pass starts with an audit, not a `rm`.** Compare what the scripts and logs actually reference before removing a file: an intermediate that a build reads, or a sheet an acceptance log names, is not spare.

## 12. Checklist for a new series

1. Agree and record the format — episode count, runtime, scenes, frames per scene, resolution, frame rate, loudness. Treat it as HL-1 from that moment.
2. Write the season outline; keep it an outline until each episode is drafted.
3. Build the series bible (identity, wardrobe, sets) and one reference image per recurring character, plus a style reference frame.
4. Cast the narrator and every speaking role by audition; record IDs and characterisations in `VOICE_CAST.md`.
5. Draft the episode script to the word budget; run `check_script_budget.py`; get **explicit** approval before generating anything.
6. Write the frame plan: set masters, light compass, props register, and one line attribution per frame.
7. Shoot scene by scene, chained, ≤2 refs with prohibitions. Review as a flipbook, check text risks at 300%, get per-scene acceptance.
8. Record narration and dialogue in cast voices; measure every clip; fit or trim overruns.
9. Build: audio → video → assemble; verify duration, resolution, codec and loudness.
10. Package sources, upload to the episode's Drive folder, record the file ID, archive the superseded version.
11. Repeat from step 5.
