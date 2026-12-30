# Voice cast — Magnetic

Authoritative record. One fixed narrator voice for the whole series; every other speaking role gets its own distinct ID. A role is cast by audition (two candidates, user picks) before any of its audio is generated.

Status: every speaking role through Episode 4 is cast — Marcus, Naledi, Dev, Mrs. Vance, Zoe, Elena, Chloe, Ruan, Mr. Ndlovu, Maya. Still uncast: the radio presenter.

| Role | Character | Type | Voice ID | Status |
|---|---|---|---|---|
| Narrator / POV | Marcus Vance | Series | `voice-00` | **Cast** 2026-12-29 — audition text = Ep 1 Scene 1 opening |
| Supporting | Naledi (barista) | Ep 1, Ep 10 | `voice-01` | **Cast** 2026-12-29 — audition text = Ep 1 Scenes 4–5 barista lines |
| Supporting | Dev Patel | Series | `voice-02` | **Cast** 2026-12-29 — audition text = Ep 1 Scene 9 diagnosis |
| Supporting | Mrs. Vance (landlord) | Ep 1, 5, 9 | `voice-03` | **Cast** 2026-12-29 — audition text = Ep 1 Scene 10 door speech |
| Lead female | Maya Lin | Series (from Ep 4) | `voice-10` | **Cast** 2026-12-29 — audition text = Ep 4 Scene 6 "you're a weather event" + the Scene 10 deal |
| Supporting | Elena Sterling | Series (from Ep 3) | `voice-06` | **Cast** 2026-12-29 — audition text = Ep 3 Scene 3–4 promotion lines |
| Supporting | Chloe Beaumont | Series (from Ep 3) | `voice-07` | **Cast** 2026-12-29 — audition text = Ep 3 Scene 6 boardroom lines |
| Supporting | Zoe Miller | Series (from Ep 2) | `voice-05` | **Cast** 2026-12-29 |
| Minor | Ruan (senior designer) | Ep 3 | `voice-08` | **Cast** 2026-12-29 — audition text = Ep 3 Scene 2 pillar apology |
| Minor | Mr. Ndlovu (bucket hat) | Ep 3, Ep 10 | `voice-09` | **Cast** 2026-12-29 — two "Mm"s in Ep 3; his one word ("Morning") lands in Ep 10 |
| Supporting | Radio / news presenter | Ep 1, 7 | *not cast* | Possibly dropped — Episode 1 paraphrases the broadcast in narration |

## ## Generated masters

- `episodes/episode01/audio/narration_sc01..10.mp3` — narrator, `voice-00`, 304.5 s total.
- `episodes/episode01/audio/dlg_*.mp3` — dialogue clips, named by scene and role. All 17 mapped in `DIALOGUE_PLAN.json`.

## Rules

- Marcus narrates every episode in first person; his dialogue and narration share one voice ID.
- No ID is reused across characters, including unnamed speaking roles.
- When a role is cast, replace *pending* with the ID and add the audition date and the script sample used.
- `DIALOGUE_PLAN.json` mirrors this file; if the two ever disagree, this file wins.

| ZOE MILLER | Ep 2 | `voice-05` | young, warm, fast; giddy to mortified in one line |
| MAYA LIN | Ep 4 | `voice-10` | level, dry, unimpressed; the only voice in the series that never rises to meet him. Never warm — warm is the one thing she is not doing |
