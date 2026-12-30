# Jesus lamps: video concept library

Every video concept made for the Jesus resin lamps (resin lamps). Each entry says what happens, what we swapped, the approved version and where the files and full method notes are. Full job IDs and lessons are in CLAUDE.md under the section names given.

## Fixed assets (use in every concept)
- Hero: **Jesus Lamp Kid** (`characters/jesus-lamp-kid/`, anchor job a0f263f0). Black teen, black hoodie over a "JESUS / LOVES / YOU" tee, bead cross bracelet. Attach the anchor to every still he is in.
- Mother: **Marcus Mom** voice clone `be1d0084-5a0a-4dba-8a9f-bce7a1e3be5b` (`characters/marcus-mom/`, text2speech_v2 minimax). Boy voice clone `1557b30f-6cfa-4c0c-86a1-3b30bc7943f6` (never delete).
- Lamp masters: Praying 978919e8, Walking on Water a472f978, Saves Peter 0695d6f9.
- Rules: no on-screen text; reference motion drives the render (Genjutsu); a WAN lip pass for every visible speaking face; fix defects at the source with Higgsfield, never local pastes; -14 LUFS; Jesus portrait/cross/Bible decor in every room.

## Concepts

| # | Concept | Story / beats | Reference | Approved version | Files | CLAUDE.md section |
|---|---------|---------------|-----------|------------------|-------|-------------------|
| 1 | **Kid makes the lamps** | Kid cuts, sands, paints and pours the resin lamp, ends on the lit lamps. Saw and sander sounds from the library. | kindredlamps reel | v7 | `deliverables/christian-lamps-video/` | "CHARACTER: JESUS LAMP KID" |
| 2 | **Marcus mom: "Nobody wants those stupid Christian lamps, Marcus."** | Dismissive mother (paid-ad hook), the lamps win in the end. Takes: mother walks by, painting figures, bandsaw, laundry pour, sander. | kindredlamps "stupid black culture lamps" | v9 (3D figures) / v8 (saw + sander sound) | `deliverables/marcus-mom-lamp-video/` | "Marcus mom lamp video", v4 to v10 |
| 2a | Marcus, girl version ("Michelle") | Kid becomes a similar girl, mother says "Michelle". | same | v10 | same folder | "Marcus mom lamp v10 GIRL" |
| 2b | Marcus, room swaps | Islamic-calligraphy living room, fridge crescent-and-star magnet, original kitchen + one sign (split tests). | same | v11, v12, v13 | same folder | "Marcus / Mom-hijab ROOM SWAP", "fridge magnet" |
| 3 | **Hijab kitchen** | Red-hijab mother walks past the boy at the fridge saying "Nobody wants a stupid Christian lamp, Marcus." Star magnet fixed on the fridge. 3 s. | kindredlamps "black history lamps" kitchen reel | **v7** (reference path + star locked) | `deliverables/hijab-kitchen-video/` | "Hijab kitchen ... video", v1 to v7 |
| 4 | **Church table smash** | Customer asks "Did you make this?", boy: "Yes, I make them by hand", customer smashes the lamp; montage of the craft. Recast as a Muslim customer in v6. | faithwoodcarvings "So this happened yesterday" | v6 (picture), v5 (sounds) | `deliverables/church-table-lamp-video/` | "Church-table lamp video", v1 to v6 |
| 5 | **Grandma + kid cry** | Grandmother in the snow selfie, kid at a restaurant table bows his head and wipes his eye. Silent. | faithwoodcarvings "tell my dad his Christian lamps are NOT ugly" | v1 | `deliverables/grandma-kid-cry-video/` | "Grandma + Jesus-lamp kid cry video" |
| 6 | **Market drink throw** | Woman asks "Can you make these?", boy answers, she throws her iced drink and laughs. Her voice = the reference's own audio. | faithwoodcarvings market reel | A v7 | `deliverables/market-egg-videos/final/` | "Market + egg videos", Market A v3 to v7 |
| 8 | **MOM SCOLDS IN KITCHEN (BLUEPRINT)** | The user's own finished video, locked master for this style: mother says "Nobody wants a stupid Christian lamp, [Name]." over the kitchen take, then craft takes (paint, bandsaw, resin pour, sander) and five lamp showcases, song over everything, captions. New versions only change characters (and at most the environment). | user's own video | blueprint v1 | `concepts/mom-scolds-in-kitchen/` | "MOM SCOLDS IN KITCHEN blueprint" |
| 9 | **STRUGGLE CONCEPT (BLUEPRINT)** | "The struggle vs ..." six craft/crying takes of Marcus making a lamp, then "The savior" with four lamp showcases, song only. Hero lamp and showcase set rotate per version for split tests. | user's own video | none yet | `concepts/struggle-concept/` | "STRUGGLE CONCEPT" |
| 7 | **Egg from the car** | Man in a car shouts, an egg is thrown, he laughs. Off-camera cloned voice. | faithwoodcarvings egg reel | B v1 | same folder | "Market + egg videos" |

## Method that works for every Jesus-lamp concept
1. FLUX-clean the whole reference (short prompt), cut every take as a driver (padded to 73 frames).
2. Higgsfield `video_analysis_create` (deep) on the reference for words, tone, gestures.
3. One still per take as an EDIT of the reference frame (nano_banana_2 or gpt_image_2_6) with the kid anchor and lamp master attached; lamp keeps the reference lamp's shape and position.
4. Genjutsu flash 480p count 2 per take (1080p for readable text/faces), pick by side-by-side.
5. Speech: cloned voice -> WAN 2.7 lip piece from render frames; check the entry frames and every word; no re-rolls of an approved lip take.
6. Topaz 1080p, H.264, reference audio or rebuilt sounds at -14 LUFS.

## Open ideas not yet made
- Everyday family-room and den/basement versions of the Marcus and hijab videos (split-test options 2 and 3).
- Market A re-render of the throw with "tan blazer in every frame".
- Lamp-page banner clean-up on the store.

Egg-thrown hook (Jacob, `concepts/egg-thrown-hook/`): jacob_v2 approved Dec 23. Next versions alternate the lamp he is working on (E1-E6) and his shirt colour; see its BLUEPRINT "VARIATION PLAN".

Peek hook + new places (Marcus AND Michelle, `concepts/peek-hook-new-places/`, branch `claude/sharp-sagan-0fjlm7`): floor-level resin-tub hook, mom peeks in and says the line, working clips, then the showcase on the beat drop of "Ordinary"; plus the same line in new places (bedroom door, garage door, car, basement, laundry, bathroom, porch, shed). Dec 25: 5 videos made (kitchen Marcus, kitchen Michelle, bedroom Marcus with the cross lamp, driveway Marcus with Walk on Water, garage Michelle with Bethlehem); 5 more places have one picture each. Method and job IDs in its BLUEPRINT.md.
