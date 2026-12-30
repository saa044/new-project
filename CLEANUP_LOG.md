# Cleanup log

Every removal, with the reason and how it was verified. Nothing is removed without the user asking.

| Date | Item | Action | Reason | Verified |
|---|---|---|---|---|
| 2026-12-30 | `qc/consistency/refs/keyart_crops/` — 6 files, 788 KB (420×500 head-and-shoulders crops of the key art) | Deleted | Regenerable intermediates. They were identity inputs for image generation only and are never used as frames; the six `refs/*.jpg` (944×1124) built from them are the authority and were kept. | `qc/consistency/refs/magnetic_cast_keyart.jpg` (2688×1512) is retained as the sole original, so every crop is one `convert -crop` away. `refs/README.md` updated to say so. |
| 2026-12-30 | Build intermediates: per-scene segment MP4s, scene WAVs, `assets/underscore_ep01.wav`, `magnetic_ep03_draft.mp4`, sources ZIPs | **Nothing to delete — already absent** | These are gitignored by design and were never committed. The checkout was rebuilt by the environment between sessions and untracked files did not survive. | Working tree clean before this pass; `episodes/*/build/` holds only `.gitkeep`. The Episode 3 draft MP4 and the sources ZIP are safe in Drive (`magnetic_ep03_draft_v1.mp4`, `1ZLpjd8m78u8sWwOQn2u5QUDDFAe1JD8D`); the sources ZIP was **regenerated from tracked files and uploaded** on this date after the audit found it had never been sent. Every other deletion candidate (underscore, segments, scene WAVs) is produced by the build scripts on demand. |
| 2026-12-30 | *Considered and kept:* `qc/ep01–ep03` per-scene contact sheets (11.8 MB), `ep0X_full_board.jpg`, `ep03_masters_sheet.jpg`, `ep01/script_v3_voice_pass.md`, `ep01/nar_extra_sc*.mp3`, delivered-episode `build_episodeNN.py` | Kept | The sheets are named in each `STATUS.md` as the review record for accepted scenes, and deleting them would leave the acceptance logs pointing at nothing. `script_v3_voice_pass.md` holds the dead-air analysis behind a user-requested fix. `nar_extra_sc*.mp3` are read by `build_episode01.py` and are not spare. The older build scripts are the only way to rebuild a delivered episode. | Cross-checked by reference: nothing in the kept set is orphaned, and nothing in the removed set is referenced by a script or a log. |

## Standing rules

- Remove only regenerable intermediates (build segments, caches), verified byte-identical duplicates, and superseded drafts.
- Keep all finals, approved scripts, accepted frames and user templates.
- Drive: trash only, never permanent deletion, and only after listing the affected files with their IDs for the user's confirmation.
