# Episode 3 — frame plan

80 frames, 8 per scene, 1280×720, 16:9. Realistic 3D anime. No readable text in any frame.

**Status:** shot list only. Nothing is generated until the script in `DRAFT_ep03_script.md` is approved.

**Numbering:** per-scene, `ep03_scNN_f01.jpg`–`f08.jpg`, the same as Episode 2. (Episode 1 runs one global f01–f80 across the episode, which is why a naive per-scene check reports it as mostly missing. From Episode 2 on, per-scene.) Frames must be normalised to 1280×720 immediately after generation — five reshot Episode 1 frames missed that pass and sat at 1365×768 for weeks. See `qc/QC_REPORT.md`.

**Sync discipline:** this episode is shot as **chains, not batches** — within a scene each frame is generated with the previous frame as reference, and each prompt is written as a delta from it. The user's note on Episodes 1 and 2 was that some in-between frames read as out of sync; the cause is eight prompts per scene written in parallel from one paragraph, so Episode 3 does not do that. See `SERIES_PRODUCTION_GUIDE.md` section 5.

**Per-scene sync register (fill in before generating that scene):** standing positions, light compass, and every prop in play with its position. Nothing moves between frames unless the beat moves it.

**Reference discipline:** every prompt carries `qc/consistency/refs/style_ref_ep01.jpg` plus the per-character reference. Set masters are passed as layout authority so rooms do not reinvent themselves.

**Set masters — shoot these before anything else in their set:**
- **The agency floor** — scene 2, f09. The authority for the whole episode: exposed services in the ceiling, long white desks in rows, big windows on two sides, no partitions, one structural pillar near the printer. Reused in scenes 4, 7, 9 and 10.
- **The lift** — scene 1, f01. Brushed steel, unlit button panel, one mirror. Returns twice.
- **The glass meeting room** — scene 5, f33. Glass on three sides, long table, whiteboard wall. Returns in scene 10, and in Episodes 5, 9 and 10.
- **The boardroom** — scene 6, f41.
- **The third-floor reception** — scene 8, f57. Deliberately beige and joyless: it is the punchline.

## Wardrobe and continuity locks

- **Marcus (disguise, all episode):** black surgical mask, oversized black hoodie with the hood up, dark sunglasses indoors, scar on his **left** brow, stubble. The mask stays on for all ten scenes. He is *not* styled as cool — the hoodie is one size too big and the sunglasses are cheap.
- **Elena:** black tailored waistcoat over a black sleeveless top, black trousers, thin gold chain and pendant, matte red-brown lip, blunt chin-length bob, beauty mark above the **right** lip. Upright, minimal movement. Under the influence she is dressing for a merger, so this episode she adds nothing yet — she acquires the heavier necklace in Episode 5.
- **Chloe:** white this episode, head to toe — the bible's leather is her default, but scene 6 says she wears white "in the way that people with staff wear white". Layered gold necklaces stay on regardless. Long blonde side-parted waves, sunglasses pushed up into her hair indoors, near-permanent smirk, phone always in hand.
- **Ruan** (new, one episode): 34, senior designer, soft build, short sides and a floppy front, wedding ring, lanyard. Never styled as a clown — the joke is that he is entirely serious.
- **Mr. Ndlovu:** grey bucket hat, olive field jacket, grey trousers, grey-flecked moustache, eating a sandwich very slowly one corner at a time. He says "Mm" twice and nothing else.

**Open wardrobe question:** `CHARACTER_BIBLE.md` gives Mr. Ndlovu brown trousers; the Episode 2 master frame has him in grey. He is a background running beat, so my recommendation is to align the bible to what is already on screen rather than reshoot — but it is your call, and I have not edited the bible.

## The no-text rule, where this episode will break

The usual defect is in the background, not on the subject, and this episode is full of text-bearing objects: **two whiteboards, a fifty-page contract, a brass name plate, lift buttons with floor numbers, a computer monitor, agency signage, a courier's clipboard, a written invitation, and a card with the roses.** Every one of those is declared blank, illegible, angled away or out of focus in the prompt, and checked at full size afterwards. The whiteboard gags are the hard cases — a diagram can carry a heart, a box and an arrow with no lettering at all, so the board is drawn in pure shape language.

---

## Scene 1 — The Lift (0:00–1:06)

| Frame | Shot | Notes |
|---|---|---|
| f01 | **Lift master.** Interior in brushed steel, both men reflected. Marcus centre in the full disguise, a woman in a grey gym top and ponytail to his left, Mr. Ndlovu in the far corner with a sandwich | Set authority; passed as reference to the rest of the scene |
| f02 | Lobby mirror insert: the disguise from the front, hood up, glasses, mask — one figure only | No lobby signage, no directory board |
| f03 | Close: the woman's hand flat on his forearm, her face turned up to him, warm and certain; he is rigid, arms at his sides | Her kindness has to look genuine for the joke to land |
| f04 | Over Marcus's shoulder: lift doors open on the third floor, she steps out with a gym bag, half-turned, saying something kind | Floor indicator must stay unreadable — bare metal, no numerals |
| f05 | Mr. Ndlovu close: bucket hat, heavy-lidded eyes down, moustache, a sandwich corner at his mouth | He has not reacted to anything |
| f06 | Marcus turned toward him, palms slightly out, mid-explanation through the mask | The mask moving while he talks is the visual gag |
| f07 | Insert: the button panel, **blank oval buttons, no numerals**, his gloved thumb hovering | Hardest no-text frame in the scene — check at full size |
| f08 | **Master reprise.** Wider: doors open onto the fourth floor, the open plan glowing beyond, Marcus small at the back of the lift | Hands the episode to Scene 2 |

## Scene 2 — Open Plan (1:06–2:12)

Agency floor authority: f09.

| Frame | Shot | Notes |
|---|---|---|
| f09 | **Floor master.** Wide from the lift lobby down the length of the open plan: rows of long white desks, exposed ceiling services, windows both sides, the pillar near the printer | Passed as reference to every other frame in the episode's interior scenes |
| f10 | The room going quiet: low angle along a desk row, four heads turned, one chair still spinning | Nobody grinning — the horror is that they mean it |
| f11 | Ruan mid-collision with the structural pillar, coffee held clear, eyes still on Marcus off-frame | Motion blur on the pillar edge is fine, his face must be sharp |
| f12 | Ruan bounced back against the pillar, one hand up in apology, apologising to the pillar itself | |
| f13 | Ruan offering his own chair with both hands, slightly bowed | |
| f14 | Ruan holding out a lunchbox, lid off, hopeful | Container is blank — no branding, no label |
| f15 | Insert: a pair of smart shoes pushed across the carpet by his foot toward Marcus | |
| f16 | Marcus at his own desk, mask on, monitor angled away from camera and dark, the room soft and turned toward him behind | Monitor carries **no interface, no lettering** |

## Scene 3 — The Collision (2:12–3:18)

| Frame | Shot | Notes |
|---|---|---|
| f17 | **Collision master.** The corridor junction by the printer: Elena and Marcus mid-impact, the folder opening, pages starting to fly, her coffee lifting off | Both faces sharp, pages as a shape not as paper with writing |
| f18 | High angle straight down: fifty pages across the carpet in both directions, one cup on its side | Every page face-down or blank |
| f19 | Low insert: coffee spreading into the pile, cup rolling, the tablet on the floor face down and intact | |
| f20 | Elena close: arrested, looking at him, mouth slightly open, folder gone | The first time she has ever looked for longer than a second and a half |
| f21 | Two-shot standing in the pages: she has not looked down once; he is bent forward already | |
| f22 | Her hand half raised, mid-check, as though confirming he is real | |
| f23 | Marcus crouching, gathering pages, looking up at her, mask | |
| f24 | Wide down the corridor: Elena centred, Marcus low among the pages, four staff stopped in the background | |

## Scene 4 — The Promotion (3:18–4:24)

| Frame | Shot | Notes |
|---|---|---|
| f25 | **Office master.** Small empty office: one table, two chairs, one whiteboard on the far wall, bare walls, window onto the floor | Set authority; the emptiness is the joke |
| f26 | Elena closing the door behind them with her foot, one hand still on the folder | The decisive door |
| f27 | Marcus standing, hands in the hoodie pocket, sunglasses down, waiting | |
| f28 | Elena seated across the table, fingers steepled, mid-sentence, entirely level | |
| f29 | Insert: the whiteboard — one dense illegible scribble of grey-green marker, **underlined twice**, no letterforms at all | The most dangerous frame in the episode for text |
| f30 | Marcus close behind the mask, chin lifted, doing the arithmetic that is not going to work | |
| f31 | Elena sliding a plain folder across the table toward him, one finger on it | Folder is unmarked |
| f32 | Through the office window from the corridor: the two of them small inside, three staff watching from outside | |

## Scene 5 — The Glass Room (4:24–5:30)

Glass room authority: f33.

| Frame | Shot | Notes |
|---|---|---|
| f33 | **Glass room master.** From the corridor, through the glass: six people, long table, whiteboard wall, the diagram already drawn | Set authority; reused in Scene 10 |
| f34 | Whiteboard detail: a heart in the centre, a box drawn round it, an arrow out of the box to a blank rectangle — **pure shape language, no words anywhere** | |
| f35 | The strategist drawing with a marker, coffee in the other hand, unbothered confidence | |
| f36 | Elena seen through the glass, mid-argument about a font, two people leaning in | |
| f37 | Marcus in the corridor, his reflection doubling over the room behind him | |
| f38 | Inside the room: one person pointing at the heart, three heads nodding, one shaking | |
| f39 | Marcus close, head tilted, reading the diagram through the glass, glasses reflecting the board | |
| f40 | Wide: the corridor in the foreground dark, the glass room lit, the city beyond, Marcus small at the edge | |

## Scene 6 — The Client (5:30–6:36)

| Frame | Shot | Notes |
|---|---|---|
| f41 | **Boardroom master.** Long table, Chloe arriving in the doorway in white with two assistants behind her, Elena rising | Set authority |
| f42 | Chloe close: sunglasses pushed up into blonde waves, sharp liner, smirk, gold necklaces | |
| f43 | Insert: the contract on the table, a thick stack, **pages blank or edge-on so no line is readable**, a pen beside it | |
| f44 | Chloe reading it, holding it up in one hand, phone in the other, bored | |
| f45 | Over Chloe's shoulder onto Elena: being looked straight past | |
| f46 | Chloe seated at last — somebody has moved the chair — legs crossed, white suit, entirely at home | |
| f47 | Elena standing, jaw tight, hands flat on the table | |
| f48 | Wide from the far end of the table: the two of them facing off, Marcus at the end in the mask, the assistants flanking | |

## Scene 7 — The Asset (6:36–7:42)

| Frame | Shot | Notes |
|---|---|---|
| f49 | **Window master.** Elena at the window with her back to camera, late-afternoon light, Marcus a dark shape in the near foreground | |
| f50 | Over her shoulder: the city through the glass, her reflection faint in it | |
| f51 | Her mid-turn, profile caught, one hand still on the frame | |
| f52 | Close: the cold half of her face, mouth finishing the word "investment" | |
| f53 | Marcus at his desk, cheekbone portrait, reflected in a dark monitor, mask still on | No interface on the screen |
| f54 | Insert: a small brass plate on the desk edge, **blank metal, caught by light, angled** | A name plate is text by definition — keep it empty and oblique |
| f55 | Her hand on the window frame, gold chain across the wrist, rings | |
| f56 | Wide at dusk: the empty floor, cleaning lights on, the two of them still standing apart among the dark desks | |

## Scene 8 — Two Hundred Roses (7:42–8:48)

The random beat. Wide, bright, and played completely straight.

| Frame | Shot | Notes |
|---|---|---|
| f57 | **Reception master.** The third-floor reception: beige, nine men in their fifties standing very still, a courier with a trolley of roses | Clipboard is face-down |
| f58 | The accounts desk buried in roses, stems wrapped, colour-blocked by accident | |
| f59 | One man at payroll with a rose tucked behind his ear, glowing with it, doing paperwork | The best joke in the episode; he must not be winking at it |
| f60 | Stairwell: a man carrying three bouquets up, roses already left on two landings | No floor numerals on the wall |
| f61 | Reception phone off the hook, receiver dangling over a bouquet, nobody picking it up | |
| f62 | The windowsill lined with roses sorted by colour, four men's backs to camera, arranging | |
| f63 | Lift interior: roses on the floor, one polished shoe stepping delicately around them | |
| f64 | Wide of the third floor: nine men and a finance department working among two hundred roses, one sniffing one with his eyes closed | |

## Scene 9 — The Terms (8:48–9:54)

| Frame | Shot | Notes |
|---|---|---|
| f65 | Marcus at his desk in low gold dusk light, mask, hood down at last, tired | |
| f66 | Close on the dark monitor: his reflection with the mask, one eye visible | The whole episode in one frame |
| f67 | Insert: a plain envelope face down on the desk, his hand not touching it | The written invitation he never reads |
| f68 | Elena perched on the edge of his desk, one hand on the chair back, explaining the brand asset | |
| f69 | **Corner office.** Wide: it is small, one window onto a car park, one desk, no door | |
| f70 | Marcus in the doorway of it, unimpressed, hands in pockets | |
| f71 | Elena pointing down the corridor toward the stairs, entirely sincere | |
| f72 | Two-shot at dusk: staff leaving in the background, Marcus still at the desk, Elena already gone | |

## Scene 10 — The Battlefield (9:54–11:00)

| Frame | Shot | Notes |
|---|---|---|
| f73 | **Glass room reprised.** From the corridor: Elena standing alone in it, jacket still on, phone to her ear | |
| f74 | Marcus in the corridor foreground, out of focus, watching her through the glass | |
| f75 | Elena behind the glass, phone lowered, looking straight out — at him | |
| f76 | Insert: her open palm with something written on it, **smudged to illegibility, a stroke not a word** | The no-text rule again, in close-up |
| f77 | Insert: the same palm, a shorter second mark below the first | |
| f78 | Chloe on her phone elsewhere — penthouse evening light, two paces and back, restless | Establishes the phone call she is on |
| f79 | Through the glass: Marcus's reflection laid over Elena, both of them still | |
| f80 | **Closing beat.** Wide: the corridor empty, Elena small behind the lit glass with the phone at her ear, Marcus almost out of frame walking away | Wordless hook, same construction as Episode 2's f80 |

---

## Shot order

1. Masters first: f01 (lift), f09 (floor), f25 (office), f33 (glass room), f41 (boardroom), f57 (reception), plus f69 (corner office) — seven frames, one batch.
2. Then per scene, in order: fill in that scene's sync register, generate f01, then chain f02→f08 off their predecessors. Contact sheet, flipbook scan for drift, full-size check, fix, then log acceptance.
3. Text-hazard frames reviewed at full size individually even when their sheet passes: f07, f18, f29, f34, f43, f54, f61, f67, f76.
