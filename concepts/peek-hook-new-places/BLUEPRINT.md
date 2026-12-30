# PEEK HOOK + NEW PLACES (user concept, Dec 25)
Close-up from the floor: the kid lowers Jesus and Peter into a glowing resin tub, mom looks in and says "Nobody wants a stupid Christian lamp, [Name]." Then working clips, then lamp showcase on the beat drop of "Ordinary".
Sister of `mom-scolds-in-kitchen` and `making-stupid-lamps` (main). What is new here: the floor-level hook, a Marcus AND a Michelle version, and the same line in new places.

## Reference (`reference.mov`, 3.27 s, one shot, 78 usable frames at 24 fps)
Mom peeks from the doorway at 0.5-1.0 s, talks 0.00-2.82 s, the kid glances up ~1.5 s, turns to her ~2.0 s, she turns away ~3.0 s. It has no working clips and no showcase: those come from our own videos.

## Timeline (24 fps)
| Part | Marcus | Michelle |
|---|---|---|
| Hook | 0-77 | 0-77 |
| Working clips | v7 114-134, v7 135-163, v9 130-155, v9 155-175 | v10 80-105, 105-130, 130-155, 155-175 |
| DROP = first lamp | frame 171 (7.13 s) | frame 173 (7.21 s) |
| Showcase, 26 frames each = 2 beats | Rescue, Bethlehem, Open Arms, Garden Prayer, Walk on Water | Rescue, Walk on Water, Open Arms, Garden Prayer, Bethlehem |
| End | 301 (12.54 s) | 303 (12.63 s) |
Sources, all caption-free (exact ranges in `scripts/body.sh`): v7 = deliverables/christian-lamps-video v7, v9 / v10 = deliverables/marcus-mom-lamp-video, showcase also from day-counter-garage/source_garage_no_caption.mp4.

## Song ("Ordinary", 110 bpm, one beat = 0.544 s = 13 frames)
- `audio/ordinary_clean_drop_at_7.62s.mp3` has no voice on it. The bass stops at 7.23 s and hits at 7.62 s. Built from the struggle video (0-8.9 s) + the Day 3 video (after), which overlap at +3.209 s.
- RULE: song start = 7.62 s minus the time of the first showcase frame. Change the hook or working length and only this start point moves (`scripts/mixv.py NAME DROPFRAME ENDFRAME`).
- Under mom's line the singing is removed (instrumental), full song from 3.1 s. -14 LUFS.

## Captions (`captions/`, overlay after the upscale)
Until the drop: "Making STUPID Christian / lamps is a waste of time" + sick face, laughing face (as in the reference). From the drop: "Would you want some? / Handmade by me" + teary face, praying hands.

## Voice
Marcus Mom clone (MiniMax). Both lines have the exact words, 205 / 200 Hz (reference mom 207), word times within about 0.15 s of the reference. Jobs: Marcus f0ec1282-fd46-473e-bea3-0c56132afad3, Michelle 21be0058-386f-4863-a897-164512e0e770.

## Stills (Higgsfield jobs)
Marcus start d91d6382-8006-43cc-ac6e-70dee128a7a5, mom talks cbb623fd-72bf-42f0-8140-173ccb1b5713 | Michelle start 367a002f-8602-479a-a989-dd6347c76c74, mom talks 80935141-fb58-4ca3-acf2-55d198c0d656
Bedroom door 52c2ca1a-5311-4a85-afa9-9063b1e41510 | garage door f5c1f219-66d0-4766-bc26-0d00f55bf39d | driveway car 2697f25d-9ee8-45b1-ab36-959659cde094

## NEW PLACES (same line, same song, only the hook changes)
| # | Place | What mom does | Sound that ends the hook |
|---|---|---|---|
| 1 | Bedroom at night (still made) | opens the door, looks at the lamp, says it, shuts the door | door shut |
| 2 | Garage (still made) | opens the house door above the steps, says it, shuts it | door shut |
| 3 | Driveway (still made) | says it from the car window, window goes up, drives off | car pulls away |
| 4 | Basement | from the top of the stairs, then switches off the light: only the resin glows | light click |
| 5 | Laundry room | drops the basket on the dryer, says it, walks out | basket drop |
| 6 | Bathroom | knocks, opens, sees the tub on the bath mat, shuts the door | door shut |
| 7 | Front porch | comes home with grocery bags, says it while stepping past him | screen door |
| 8 | Backyard shed | slides the window or door open, says it, slides it shut | slide |
The shut door / light-off is the cut into the first working clip.

## Render plan
1. Kitchen hook: clean the reference (keep mom's face and the glow, compare frame by frame), Genjutsu 480p count 2 with start + mom-talks stills, WAN lip piece over the whole line (audio = the voice only), upscale 1080p, then `body.sh`, `pv.sh` pattern, captions.
2. New places have no reference motion: WAN from the still with timed beats (door opens 0.0-0.5, line 0.5-2.8, door shut by 3.2), first and last frame both given.

## FINISHED VERSIONS (Dec 25) and the method that worked
| File | Place / kid | Lamp he or she works on | First lit lamp frame (24 fps) |
|---|---|---|---|
| `final/1_kitchen_Marcus.mp4` | kitchen peek (reference motion) | Rescue (Jesus and Peter) | 177 |
| `final/2_kitchen_Michelle.mp4` | kitchen peek | Rescue | 179 |
| `final/3_bedroom_Marcus.mp4` | bedroom, mom opens and shuts the door | crucifixion (struggle clips t4, t1, t5) | 182 |
| `final/4_driveway_Marcus.mp4` | driveway, mom leans out of the car window | Walk on Water, blue resin (church-table clips) | 174 |
| `final/5_garage_Michelle.mp4` | garage, door above the steps | Bethlehem: Mary and Joseph (3 new Michelle clips) | 179 |
RULE (user, Dec 25): the lamp in the tub, the working clips and the first lit lamp are the SAME design, and every video uses a different design and different working clips from our past videos.

**Kitchen:** Genjutsu flash 480p driven by the RAW reference with its caption (`ref24.mp4`, first 78 frames at 24 fps): no caption, logo or reference face leaked. Marcus 641257a5-2bfe-447b-85a3-c9627dec5dbc, Michelle c5715e28-18da-4eae-a809-0f57cd4cf843. Lips: WAN 2.7 720p 3 s from render frame 24 (30 fps). First takes used an end frame with her mouth OPEN and the mouth stayed open; fix = edit only her lips CLOSED on the end frame (2812aa3b..., 67da9696...) and "FROM 1.9 s TO THE END SHE IS SILENT". Picks Marcus 8de079a4-00bf-4675-bff9-3fb58363fb74, Michelle 1b647feb-ea78-4da9-974a-978a63d04ed5. Match the WAN colours to the render (gain about 1.09 / 1.03 / 1.02 on B G R).
**New places, two WAN pieces:** A (2 s) door shut -> mom in the doorway; B (4 s, voice at 0.30 s) mom talks -> door shut again. Start and end pictures are edits of ONE picture (knob on the side opposite the hinges). All worked first time. A is trimmed from 0.2 s and sped up 1.35-1.5x.
| Place | A | B picked | pictures shut / open / end |
|---|---|---|---|
| Bedroom | 2ecf8bdb-dda3-489d-8f6f-f64deda2534a | f91096c6-7590-4c48-a07b-72b1262af1dc (voice 0.12 s earlier) | c4e2b54f / d4d9cd32 / 1685f996 |
| Driveway | de12f9b9-2b40-4efa-b1f0-7250fdc94300 (reversed) | 86d99743-f911-4dff-a400-b1cb84d90262 | d11fcddd / a6745d62 / d11fcddd |
| Garage | d1d4e5e4-d367-441a-b04d-2bc8f49ddaac (reversed) | f6721477-1a8c-4ebb-8bc2-85bbbde831e7 | 7eff63ac / 3b30936b / 7eff63ac |
WAN returns 716x1284 from these 2k pictures: scale to 720 and crop to 1280 before joining.
**ENTRANCE RULE (Dec 25):** never render mom's entrance forwards. WAN does not land exactly on its end picture, so her face popped at the join (driveway, garage). Render it BACKWARDS: start picture = the exact frame where the talking take begins, end picture = door shut / window empty, prompt "closes her mouth, stands still, then shuts the door", then reverse the clip.
Slow a short clean part of a working clip instead of showing the part where a figurine deforms (Mary's neck stretched while she went into the cup).
**Length limit:** the song copy has only 7.62 s before the drop, so hook + working clips must be 182 frames or less (hook about 104 + three working clips of 24).
Scripts: `scripts/v1/` (`mixe.py` = voice + song for any hook length, `body2.sh`, `fin.sh`). Michelle clips: paint Mary e00c4057, cup a74d94b1, bandsaw 555d2a45.
Cost: 198 credits for everything (two kitchens about 59, three places about 42 each incl. fixes, the rest = store pictures and five extra place pictures). Quote 40 per new place, not 25.

## NEXT PLACES: pictures made (`stills/new5/`), not rendered
Basement Michelle c81f9b3b-de79-4795-8d12-7f5c0b3a7baf (Garden Prayer; fix the floating olive tree) | laundry Marcus 5e61144f-173c-4edc-9d2c-9ec4191990d8 (Sacred Heart; make the figurine smaller, it covers the shirt) | bathroom Michelle 509912ad-bd83-4241-bd93-6735638ca0eb (Open Arms) | porch Marcus 2fdb56ce-3feb-471d-9b1d-57e915fafd9e (Moss Garden) | shed Michelle 36f2886c-7f01-41f5-b491-a85169cb01b0 (Rescue)

## Store

## WORKING-CLIP ORDER (user rule, Dec 25): saw -> light painting -> pour (with the pouring SOUND) -> sanding
- Saw = standing at the bandsaw with the pile of wood shreds (v9 / v10 frames 105-130). Painting, pour and sanding always show the lamp THAT video is about. Then the beat drop and the finished lamps.
- Frames: v9 / v10 105-130, 80-105, 130-155, 155-175 (v9, v10 are 175 frames long). Pour sound: `scripts/v1/mixp.py` (song dips, library pour on the pour clip only).
- Kitchens re-cut in this order: `final/v2_saw_paint_pour_sand/`. Bedroom, driveway and garage need new clips; pictures in `stills/seq_v2/` (edits of the approved pour / sand / paint frames, only the lamp changed): cross pour d9f9de4d-b0c6-422e-bfde-a787e7d31b11, cross sand 691bdc7d-fb88-4256-bc1f-c74f375e713a, water paint 9124252b-4201-4a2f-bb10-68d7e4b60ada, water pour 6ca1ad74-c4d7-44c0-be8e-a240cd5d02b9, water sand 6c6ce784-c0f1-492c-8a56-68d992710cc5, Bethlehem pour 9c17ac25-d5f1-42a4-a8aa-0920a4a706d4, Bethlehem sand 731af358-1b97-46af-b7b1-1ba5b0754319. Drive them with the matching v9 / v10 clip in Genjutsu.
- The place hooks are 104-110 frames, so four clips do not fit in the 7.62 s before the drop: repeat one bar (2.18 s) of the instrumental at the start.

## MOM'S LIPS (user corrections, Dec 25: "isn't realistic, doesn't flow" / "there's a stop in her line")
- The WAN lip pieces of the first versions held one toothy mouth, and mom stood staring after the line. FIX: use the WHOLE Genjutsu render driven by the reference (Marcus 641257a5-2bfe-447b-85a3-c9627dec5dbc). Her mouth, her lean-in and her walking off all come from the reference mom; no WAN piece on top.
- NEVER cut a gap into the voice to match the mouth. Keep the approved line in one piece and bend the PICTURE to it: `scripts/v1/retime.py` (120 fps interpolation, keep her closed lips on the "p" of stupid and the "mp" of lamp, pull the wide-open mouth onto the name).
- Check with `scripts/v1/lipstrip.py` (labelled mouth strip with the sound level) on the finished file, against the reference mom.
- The mom picture given to Genjutsu decides whether she talks: a pouting still gives a frozen pout in every render. Give a picture of her mid-word with an open mouth.
- FINAL KITCHENS (Dec 25): `final/v3_lips/1_kitchen_Marcus_v4.mp4`, `2_kitchen_Michelle_v4.mp4`. Michelle hook = Genjutsu f881ff83-4b9d-410b-86bb-4ec0b9a17a65 (raw reference 76afa3ab-08ef-4686-8561-163865c2fd5b + Michelle still 367a002f-8602-479a-a989-dd6347c76c74 + mom mouth-open close-up 3e35a9aa-6a78-4350-b00c-5b3897419d91 + shirt close-up 43a55fea-6bdb-4f67-8093-f1c9f8db0ad6). Without the shirt close-up the tee came out plain black. Voice = the approved Marcus take up to "lamp," + "Michelle" from the approved Michelle take, no gap.
- Failed on the way: driving with our own Marcus render (mom's face too soft, mouth froze), FLUX "change only the kid" (Michelle's face and hair changed).

## LIPS v5 (Dec 25; user on v4: "the words are on overdrive ... not in sync"). THIS REPLACES THE RETIME METHOD ABOVE
- MISTAKE: v4 bent the picture to the voice (up to 3x speed near the name), so her face raced. NEVER time-warp a talking face.
- METHOD: the Genjutsu hook stays at normal speed (Marcus 641257a5 untouched, Michelle f881ff83 at an even 1.06x), Topaz 1080p, cut a 360x360 close-up of mom (x580 y490), enlarge to 1080, `sync_so` with the approved voice on its own (0.04 s start, padded to 3.5 s, sync_mode cut_off, active_speaker_detection = a point on her face at frame 24), then put the whole close-up back in place (`scripts/v1/back.sh`). Only her face changes; no visible edge. Jobs 51542c58-f48c-439f-aeb4-bf43cc96037d (Marcus), 3b68efa6-58e3-40cd-8f84-784f4aa42146 (Michelle). 12.6 credits each. Finals `final/v5_natural_lips/`.
- Known small flaw: on the widest words the inside of her mouth is a soft pink-white shape without separate teeth (Marcus frames 21-26 and 39-43).
- `intone` (Higgsfield Intone) costs 64 CREDITS A CLIP and re-acts the shot (stretches to whole seconds, changes framing, she stops walking off): do not use it for this. 256 credits were lost on 4 runs because the price was not checked first. ALWAYS run estimate_video_cost before the first use of any model.
