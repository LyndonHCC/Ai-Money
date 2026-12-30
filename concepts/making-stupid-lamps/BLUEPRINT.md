# "Making STUPID Christian lamps" (BLUEPRINT, locked Dec 24)

The user's own video, saved as the locked master for split testing. `master.mov` is the file exactly as uploaded
(1080x1920, 24 fps, 323 frames, 13.46 s, -12.1 LUFS). Never edit or overwrite it; every variant is a new file
in its own folder here (`v01_<what-changed>/`).

Files: `master.mov`, `audio.m4a` (original soundtrack, copied without re-encoding), `take_sheet.jpg`,
`take_frames/T01-T10.jpg` (full-size first frame of each take).

## Takes (hard cuts, 24 fps, 0-based frames)
| Take | Frames | Time (s) | What happens |
|---|---|---|---|
| T01 | 0-78 | 0.00-3.29 | Living room, boy kneeling, blue gloves, tweezers hold a small figurine over a clear tub of green/gold swirled resin. Mother (rose hijab, long mauve dress, black crossbody bag, white sneakers) walks in from the back left, passes behind him to the right and out, talking. He looks up at her from about 2.6 s. |
| T02 | 79-100 | 3.29-4.21 | Garage workshop, yellow router on a wood block, chips flying. |
| T03 | 101-126 | 4.21-5.29 | Floral wallpaper, painting a small figurine, white glove, paint pots. |
| T04 | 127-153 | 5.29-6.42 | Basement, pours clear resin from a measuring jug onto the Saves Peter block. |
| T05 | 154-175 | 6.42-7.33 | Basement, sands the top of the same block with an orbital sander. |
| T06 | 176-214 | 7.33-8.96 | Praying lamp (green light), dining table, Bible, portraits, cross, lace curtain. |
| T07 | 215-238 | 8.96-9.96 | Walking on Water lamp (blue), quilt, dominoes, bead bracelets, dresser. |
| T08 | 239-264 | 9.96-11.04 | Saves Peter lamp, wood table, floral sofa, portraits. |
| T09 | 265-296 | 11.04-12.38 | Praying lamp, porch at night, plaid runner. |
| T10 | 297-322 | 12.38-13.46 | Walking on Water lamp, dresser, doily, family photo, candles. |

## Captions (white condensed sans, black outline, centred, exact text and emojis)
- T01-T05, lower middle (about 49-55 % of height), two lines, with the quote marks:
  `“Making STUPID Christian` / `lamps is a waste of time 🤮🙄”`
- T06-T10, upper (about 27-30 % of height):
  `Would you want some?` / `Handmade by me 🥹🙏🏾`

## Sound
- Mother's line, about 0.0-2.5 s: "Nobody wants a stupid Christian lamp, Marcus." (whisper hears the name as
  "market"; the name is taken from the Marcus series, so confirm it by ear.) The name in the line always
  follows the character's name.
- The rest of the soundtrack runs under all 10 takes. Keep the original audio unless a variant changes the line.

## Characters and fixed assets
- Hero: Jesus Lamp Kid (`characters/jesus-lamp-kid/`, anchor job a0f263f0). Black tee with gold cross and
  JESUS / LOVES / YOU; black zip hoodie over it in T01; dark jeans.
- Mother: rose hijab, mauve long dress, black crossbody, white sneakers. Voice: Marcus Mom
  (`characters/marcus-mom/`).
- Lamps: Praying, Walking on Water, Saves Peter (masters 978919e8, a472f978, 0695d6f9). Design never changes.

## Split-test rules
1. **One variable per variant.** Everything not listed as the change stays exactly as the master: takes, cut
   frames, camera, motion, lamps, rooms, captions, soundtrack.
2. Variables to test: (a) his shirt (colour or print), (b) the mother (outfit, then a different woman),
   (c) the hero (a different character in the same actions; Jacob is in `characters/jacob-lamp-kid/`),
   then (d) room, (e) caption, (f) the lamps shown.
3. Re-render only the takes that show the changed thing: shirt or hero = T01-T05; mother = T01; lamps shown =
   T06-T10. Splice whole takes into the master by frame range and copy the audio.
4. Shirt variants: same font and words unless the print is the variable.
5. Drivers must be caption-free. This master has captions burned in: clean the takes first (compare clean
   against the master frame by frame through every action), then re-add the captions. A variant that splices
   a take rebuilds that take's caption to match.
6. Method: stills as edits of the take frames, Genjutsu flash 480p, lip pass for any new line, Topaz 1080p.
7. Name files `v<NN>_<variable>_<value>_1080p.mp4` and log each in the table below.

## LAMP ROTATION (user rule, Dec 24: carried over from the egg-thrown hook)
The user wants the same six lamp photos showcased in a rotating order here, and the hero working on them, like in the
egg-thrown hook. Photos: `../egg-thrown-hook/lamps/E1-E6` (looks to keep exactly: the lamp table in that BLUEPRINT.md).
- **The lamp he works on** is the same lamp in all four working takes: T01 (figurine in the tweezers), T03 (figurine he
  paints), T04 (block he pours), T05 (block he sands). T02 (router, plain wood) never changes.
- **The five end showcases** (T06-T10): slot 1 = the lamp he worked on, slots 2-5 = the next four in the ring
  E1 > E2 > E3 > E4 > E5 > E6 > E1. Rooms, camera, slot lengths and captions stay as in the master.
- Unlike the egg hook, the shirt stays BLACK here (the user did not ask for a shirt change), so only the lamps change.
- T04/T05 keep the master's wide low block (same shape, angle, place); only the scene inside and the edge colour change.

| Version | Works on + end 1 (T06) | End 2 (T07) | End 3 (T08) | End 4 (T09) | End 5 (T10) |
|---|---|---|---|---|---|
| L1 | E1 crucifixion | E2 arms open | E3 statue in moss | E4 Sacred Heart | E5 saves Peter |
| L2 | E2 arms open | E3 statue in moss | E4 Sacred Heart | E5 saves Peter | E6 walking on water |
| L3 | E3 statue in moss | E4 Sacred Heart | E5 saves Peter | E6 walking on water | E1 crucifixion |
| L4 | E4 Sacred Heart | E5 saves Peter | E6 walking on water | E1 crucifixion | E2 arms open |
| L5 | E5 saves Peter | E6 walking on water | E1 crucifixion | E2 arms open | E3 statue in moss |
| L6 | E6 walking on water | E1 crucifixion | E2 arms open | E3 statue in moss | E4 Sacred Heart |

Clean lamp images to attach (egg hook A1 stills, no page buttons): E1 05f469a3-a807-46ec-bcfd-e1e200ff1b1e,
E2 a27c5d55-77f8-49bc-82a3-4eea70117c20, E3 16060360-807b-43e3-9c81-b00635b512fa, E4 3e4a9bab-c94b-4c1e-928f-bd7d6d7dad5e,
E5 bb5f5772-7a8b-41da-860d-690a2c861f3e. E6 still needs one.
Uploaded master frames (2 frames into each take): T01 clean f40fce6a-a1ff-4983-92e6-d9e253a614ed, T03 bdd6a1b2-8b33-4268-afb1-c1fbb01fc6eb,
T04 69570710-e431-4cab-93de-2861070c88ad, T05 424f8a7e-b571-42e0-88c5-47cfdd56dbc1, T06 6dabea48-787f-46a5-a88c-4c65d0e919dc,
T07 a84fadf1-44a9-4d58-97d4-3c1438a2241f, T08 b4a2ebb2-3258-4311-9777-2139f9e604d1, T09 b624a3af-80d8-430c-8adf-d747f50d8e6e,
T10 97bdd04c-cfd4-4aa2-afc0-2e10dfa97d3b.

## Variant log
| Variant | Changed | File | Result of the test |
|---|---|---|---|
| master | - | `master.mov` | |
| v01 | Mother: heavyset, about 47, red hijab and long red dress (bag and sneakers kept) | `v01_mother_heavyset_red/v01_mother_heavyset_red_1080p.mp4` | delivered Dec 24, waiting for the user's verdict |
| L1 | Lamps: crucifixion worked on, ends E1-E5 | `L1_crucifixion/` | stills made Dec 24, waiting for the user's approval, nothing rendered |

## How v01 was made (reuse for every mother / character variant)
Ready files are in `kit/`: T01 driver with no caption (upload e7e98d98-fa6f-4378-9d91-f3a23f3c95e4), voice-only T01 audio (first 2 s: upload c918e95c-565e-4b30-a82f-9c51efff69d3), the exact caption as a transparent PNG (overlay at y=840), join and finish scripts.
1. Stills: nano_banana_2 edits of master frame 36 (new person), then frame 0 with that still as image 2. Ask for a clearly DIFFERENT face, or the model just makes the original woman heavier. Jobs 18589409 (mid), 3af118d3 (start).
2. Motion: Genjutsu flash 480p count 2 with the driver + both stills (4 credits each). Right first try, frame-exact timing. Pick 445a2dab.
3. Lips: the Genjutsu mouth is too small. sync_so (12 credits) changed almost nothing and softened the picture: SKIP IT. Go straight to WAN 2.7 720p 2 s, start = render frame 0, end = render frame 47, voice-only audio, count 2-3. Pick b1a1ace8.
4. Join: WAN 47 frames at 24 fps + render from frame 47. WAN is much sharper: match sharpness and colour, ease the light over the last 24 frames (`join_lips.py`).
5. Topaz 1080p (7570b1b7), then `finish.sh`: caption, takes 2-10 from the master, master audio copied byte for byte. Untagged 720p input comes back from Topaz tagged bt709 with bt601 values (red turned orange): decode it as bt601.
- FLUX caption clean flagged this clip as nsfw; the local caption removal in the driver was good enough because the caption goes back over the same spot.

## L1 stills (nano_banana_2 edits of the master frames, T01 finished with gpt_image_2_6)
T01 93f41505-57a5-4913-8f6a-9644a308b5c5 | T03 f8f3b8bc-9717-4a6a-9554-9ddd2f5006e3 | T04 da408c16-a4b5-4607-b240-4d34c1bd9f0e |
T05 3cbf9643-cd23-43a6-ba8a-d5deea241acc | T06 4c98c952-e23e-4bdd-a603-ea700c47b4c2 | T07 58095fc8-a29b-4c54-b175-7eede39b729d |
T08 4a383f17-b5fe-4822-9abf-b99d1d41fb61 | T09 9ad26a19-95a6-402e-8c4d-a681d11f7309 | T10 561291ef-7af2-484f-a7a8-fe717786eda8
- T01: nano let the tweezers cross the crossbar; gpt_image_2_6 made them grip the top of the cross first try. Use gpt for grip fixes.
- The small cross inside the O of YOU in T05 is in the master too: keep it.
- Render prompts: "figurine fixed and rigid inside the resin" (T04, T05); "smoke is still, inside solid resin" (T06, T07, T09).
- T01 needs the WAN lip piece again (same voice slice as v01); T02 and the audio come from the master.
