# FAMILY GARAGE (user, Dec 29): Marcus + his family ask people to buy a lamp or share
Same concept as please-dont-scroll garage video. Cast: Marcus (talks), younger Timothy, Michelle, Jacob as the small slim boy, all in the black JESUS LOVES YOU tee.
SCRIPT (user picked line 2): "Please don't scroll, we just want to show you our lamps. I've spent a year making these to provide for my family, but hardly anybody buys. If you can find it in your heart, please buy one, or share this with someone who'd love it."
Wording is "hardly anybody buys", not "no sales": the store has orders (told the user).
Plan: talking opening in the garage, family makes the lamps (Marcus saws, Michelle paints, Timothy pours, Marcus sands with Jacob watching), drop on the lamp they made, ending = whole family with a lit lamp + Comment "Lamp". Song only allows 10.53 s before the drop.
Voices (clone 1557b30f, text2speech_v2 elevenlabs, waiting for the pick): 1 = ecc62984-9407-4995-906e-ece11b877bce (11.1 s, 228 Hz, "lamps" ends 2.48), 2 = c8c6d863-919e-4dd1-a833-bd3aedd3ddfc (12.9 s, deeper 166 Hz, "lamps" ends 2.94).
Opening pictures: A 4a7caaef-b317-40c1-8ce7-eaa47517db3f (crouching, all 4 shirts and 3 lamps visible), B 26b1609a-6fdb-4021-9fbc-d6142c26b646 (standing).

## User (Dec 29): PICTURE A approved. First two voices rejected: "use that same voice" = the garage video voice (Garage 1, fde44a76: 170 Hz, 11.4 s).
14 more takes of the same recipe, scored against Garage 1 (resemblyzer likeness, pitch, pace, words in several whisper sizes). Sent: 1 = fde581c9-17f2-43d2-9f71-855aea7ffbb4 (likeness 0.936, 209 Hz, 11.3 s), 2 = d29c7ab7-a1ad-4aeb-a30c-0c802cb9a5dc (0.912, 196 Hz, 10.3 s). The approved New Marcus 1 of the buy video scores 0.943, 203 Hz.
bb5c5f3c matched best (168 Hz) but says "limbs": check the word "lamps" on every take. Seed Audio with the recording as audio reference is refused (copyright).

## VOICE 1 PICKED (Dec 29): fde581c9-17f2-43d2-9f71-855aea7ffbb4 (voices/1_New_line_closest_match.mp3, 11.28 s, "lamps" ends 2.64 s, "buys" 6.8)
Board stills/storyboard_1-9.jpg, waiting for the user's yes (estimate up to 80 credits). They make the Bethlehem lamp, all in the same garage:
1 opening 4a7caaef-b317-40c1-8ce7-eaa47517db3f | 2 saw 4fa22b68-7a62-4eac-a9c6-8f4b7dc1016a | 3 Michelle paints a0e90929-0131-4808-bdd6-c62e39706be3 | 4 Timothy pours 5d392803-f978-4f35-a3a4-5153571a10c3 | 5 Marcus sands, small boy holds d5d7ae65-22da-4dd3-8213-f6aa6f6b25b2 | 6 Bethlehem lit 05f40715-98f9-40db-b186-4e1825d782eb | 7 Walk on Water be9d6ebe-48bc-49a1-a0aa-228de1c208b3 | 8 cross 9a2ee71a-e367-40c2-a363-c0ed0d639758 | 9 family with the lamp 150ed74f-036a-4c3d-961f-85bf7c75826e
Trap: giving another character's picture as a "table top" reference swapped Marcus for Timothy. Lamp reference upload a18f82a3-c03c-42ae-ae22-f5f053c09e5a.
Captions planned: Christians please stay to see our Jesus lamps…✝️ / A whole year of work / but hardly anybody buys…💔 / Would you take one home? / Comment “Lamp” if you want one 🙏

## BOARD v2 (user, Dec 29: "keep the Marcus character consistent"): stills/storyboard_v2.jpg, face strip stills/marcus_face_check.jpg
Replaced: 2 saw = 10310238-084f-4aad-84d9-0a7a42027985 | 5 sand = 062a01d2-7367-485a-bf01-351ba97c0c9a (one hand sands, small boy watches) | 9 ending = 6b3d6c06-ca40-4003-86cb-02a94d7f8cf4. 1, 3, 4, 6, 7, 8 unchanged.
Marcus identity sheet (4 views) = media a9ecb116-1ecc-458d-b5fc-fb586f606210.
What worked: build each new still FROM a picture with the right Marcus and describe the new place/tool in words. Using a picture with a wrong Marcus as the scene guide brings the wrong face back every time.

## DELIVERED (Dec 29): final/Family_garage_1080p.mp4 (489 frames / 16.3 s, -14.0 LUFS, peak -3.5)
Cuts: Marcus talks 0, saw 86, paint 118, pour 150, sand 182, Marcus asks on camera 213 ("If you can find it in your heart..."), DROP Bethlehem 342, Walk on Water 375, cross 407, family ending 440.
WAN 2.7 720p, start image only: opening 62b2a836-a90f-48b3-bf49-352e4a61fbd7 (corr 0.64, lag 0.03; 942a8609 late lips) | saw e4594668-2f7b-451e-a37a-fe01d94d6c4e | paint e9840258-f4c6-4ec3-956a-27d13951962d | pour 0c129b00-75a5-4d7d-a59c-f58abf38472a | sand 5dfa9065-54ce-415f-aedf-927a5f51c0a4 | asking 98696bd4-4744-438a-b4e3-5035b8148489 (still = picture 1 cropped closer, media 935d6d2b-b6d1-4862-97a4-a92450adacd9, voice from 7.10 s) | lamps 23bb45a1, eb9b73a4, 17a04ee3 | ending e56e1fb7-16c4-45d7-b7ef-7c4b771c5124 ("nothing moves except breathing and blinking, the lamp stays low"; asking him to lift the lamp hid his face). Topaz bf11c4b9-fdd0-4162-b2f1-48c0e16b405c, one job for all clips.
Rebuild: scripts/join.sh, mix.py SONG (oo.wav from church-mom-hook/scripts/mix9.py), asm.sh; captions/mk.py. Clips without captions: takes/all_clips_no_captions_1080_489f.mp4.

## v2 (user, Dec 29): NO second talking clip. After the opening Marcus is voice over only; frames 213-342 = the family working on DIFFERENT lamps, about 32 frames each
Stills (stills/four_new_lamp_clips.jpg, waiting for the yes): Michelle polishes the cross lamp 797fa379-b682-48ef-8704-cc9bb7f018ae | Timothy sets Jesus into the blue resin (Walk on Water) 5f26cd93-cd79-43ca-9019-5ed4e45fe4d1 | small boy dusts the open arms lamp c163dc82-941f-4e60-ae62-9418ede3add4 | Marcus oils the Rescue at Sea lamp 4de50766-0775-4670-b662-a32eadca8c03. Rescue lamp picture = media 6b466375-b796-442b-9322-25ddc876bff8.

## v2 = CURRENT (Dec 29): final/Family_garage_1080p_v2.mp4, 489 frames, same sound and captions. v1 in old_v1/.
Michelle 213, Timothy 245, small boy 277, Marcus 309, DROP 342. scripts/join_v2.sh + asm_v2.sh.
Michelle d762864a-9660-449d-94b8-f52971896ed4 (only frames 2-9 played back and forth: later her shirt turns to nonsense letters) | Timothy 086b153b-0380-4c04-9e66-9cd35ebc55b1 | boy 0369c4b1-db5f-41fc-9dbc-d1add7d22e3d from frame 20 | Marcus 073c3614-0a17-4907-9498-4b5d79cb73ee from frame 8. Topaz 7bc7ef7a, c90444ee.
Traps: "small slow circles" gives a frozen-looking clip, ask for quick clear strokes; words hidden behind a hand in the still come out as nonsense when the hand moves, so keep shirt words fully visible or fully covered. Spare still with the whole shirt showing: 6347577f-1f94-42d9-8370-27fb43737066.
RULE (user): after the opening it is voice over only, no second talking clip.

## v3 = CURRENT (Dec 29): final/Family_garage_1080p_v3.mp4. Only Michelle's clip (213-244) is new: a real wipe up the lamp, WAN 0e9bc6c1-da72-4236-bbef-bb481ffc8ecb frames 28-59 from still 6347577f (whole shirt print visible), Topaz 9d8b39ed-9817-4fff-a0b0-47a376a987e5. scripts/join_v3.sh + asm_v2.sh. v2 in old_v2/. Never play a clip back and forth: the user wants natural motion.
