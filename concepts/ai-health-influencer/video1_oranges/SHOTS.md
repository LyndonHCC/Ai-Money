# Video 1: shot plan (copies the motions of reel 2264843940978327)

Waiting for the user's yes before rendering. Voice: `voices/Similar_voice_2.mp3` (seconds below are voice time).

| Shot | Reference seconds | Motion | Voice | Still job |
|---|---|---|---|---|
| 1 | 0-2.75 | Standing, oranges in low open palm, other hand comes in from the left of the picture and sprinkles cinnamon, he looks down | 0.3-2.4 | 7bd6e614-147e-4424-a50a-5d2edc25d44e |
| 2 | 2.75-8.0 | Pushes the oranges right up to the lens, holds, pulls back, talks (same take as 1) | 3.1-6.0 | a6179629-c6ba-46f0-b105-a544b699c0eb |
| 3 | 8.0-10.0 | Standing at the counter, tips bowl of oranges into the jar | 6.6-7.8 | d166e34c-e41c-43f3-bf23-0a5b6c2989aa |
| 4 | 10.0-11.93 | Tips in half a teaspoon of cinnamon, looks at camera | 8.0-9.9 | ef6dee59-f59c-4c4f-bef6-d9e1d899dc93 |
| 5 | 11.93-12.97 | Close-up, squeezes half a lemon | 10.1-11.2 | ef2e0432-d945-4214-a5da-fb6f95974612 |
| 6 | 12.97-13.97 | Pours the glass of water | 11.6-12.7 | e83f9cf3-3f16-4be1-89a6-e4313eb47a08 |
| 7 | 13.97-17.03 | Jar on the base, hand on lid, blends | 12.9-14.9 | 0c671bd3-062f-4793-ac21-a96781196d3b |
| 8 | not in reference | Sets a small glass down beside eggs and toast | 15.4-18.2 | e1422a4c-050b-4950-91c4-98585b2f5b7e |
| 9 | 17.03-26.3 | Selfie: glass pushed to the lens, pulled back to the chest | 18.8-27.2 | 77e0a2f8-cd0b-4133-b72f-934e6c92f91f |
| 10 | 26.3-31.5 | Selfie talking, ending | 27.9-34.2 | 2b5132d7-5b91-46a6-9495-6dbb168f9c69 |

Prompt notes: "clear light blue eyes" and "the jar has no writing" in every take; lid stays on, jar never lifts. Shots 1 and 2 are ONE take; the cinnamon must arrive from the sprinkling hand. Grade: saturation about 10 percent down, no sharpening. Anchor: 3c19ecd4-fab0-4c31-9071-7aae98f1e4ef.
Render plan: captions cleaned off the reference, Genjutsu per shot, WAN for shot 8, lips from the locked voice on every talking shot, Topaz 1080p. Estimate about 200 credits, stop and ask at 240.

## RESULT v1 (Dec 29): `final/Oranges_cinnamon_v1_1080p.mp4` (34.3 s, 1029 frames, -14.7 LUFS)
Reusable for every spin-off: `kit/drivers/` = the caption-free reference shots (24 fps, padded), uploaded as media t1 3395c47f-08c4-4e27-bbbe-d43e585296c4, t3 354735d2-c2ad-4224-b064-6aa2a930716d, t4 63e34dab-c06b-4fe1-8795-02ce9466577c, t5 cd3c79bf-2b9a-478c-be61-c088b079b542, t6 2b80fa8e-e772-4f44-818d-329175d854d7, t7 c21cd33a-0e30-4fce-95d0-4bc51d569ddd, t9 9ec7642d-60af-45ff-b6a9-e92a80ca46ad, t10 99d6cc08-305e-4353-b6d3-0aa2722ca86a. `kit/caps.py` + `burn.py` = captions in the reference style (Instrument Sans SemiBold tight + Instrument Serif Italic key words, word by word, soft dark shadow for the white shirt); needs words.json from faster-whisper.
- Renders: Genjutsu flash 720p, one per shot, count 1, all usable first try: 1 ede640c9, 3 e20c28c7, 4 4b8baaaa, 5 1e4b3ad0, 6 069d59e7, 7 ec4fe63e, 9 54f0f91b, 10 c03b0a2f. Breakfast = WAN 2.7 4 s with the voice, 05fb088d.
- Lips: sync_so on counter block 6668654c (segments, one per shot; it drops 1 frame at a segment gap), hook 3bf1ac1f, glass 9090c3c0, ending f9559735. Topaz 11131317 (about 16 credits for 34 s) + 06f29b42.
- Cuts (30 fps frames): 180, 238, 301, 342, 384, 454, 555, 825.
- Cost about 255 credits: FLUX clean 31, WAN 12, Genjutsu 86, lips 108, Topaz 17. Next recipe: no clean needed, so about 215.
- Known small flaws: water level barely rises in the jar and a dark red lump shows on the oranges for 0.7 s as the blender starts (frames 404-424): put liquid + dry cinnamon in those two stills next time. Tall glass in the selfie although he says small glass. Reference foam on the oranges is fake and was left out on purpose.
- WAN returns 718x1282: resize before joining. After a raw/lip-synced join never leave raw talking frames at the end of a shot.

## v2: lip sync fix (Dec 29) = final/Oranges_cinnamon_v2_1080p.mp4
User: "there's parts where the lip syncing gets lost". Cause: sync_so left a held grin / stuck mouth on several words and did not change the lemon shot; v1 was sent without a per-shot lip check.
Fix: every talking shot except cinnamon and water is now a WAN 2.7 720p piece (2-4 s, one 9 s) driven by the locked voice (`kit/lip_takes/`), start picture = our own frame. Same voice, cuts, captions, mix.
| final frames | take | job |
|---|---|---|
| 0-87 hook line 1 | k1 | 21aee4c9-ab04-4e59-8cda-b19850a01172 |
| 88-179 pharmacy line | h2 | 61f47927-4091-42ed-8514-787e703cf9a5 |
| 180-237 oranges | o1 | de4e3dff-e4af-42ac-ac16-b20832b23686 |
| 301-341 lemon | l1 | 60dd5d23-a6f0-4adc-bb91-1144c349bd4c |
| 384-453 blender | b1 | e2774758-2ba4-473e-a7e8-ea2690cd75cb |
| 555-824 glass selfie | n2 | c98c980d-55a3-4e3b-be27-6ea9363f1479 |
| 825-944 ending A | ea2 | 9492289d-e531-4c1e-99dc-2b64a44cfa3d |
| 945-1028 ending B (starts on A's last frame) | eb2 | 06be8f89-81f5-431c-8ae7-7fc3cb9f0408 |
Topaz fe91bde2-a748-4868-ac33-e2f19e068026. Checks: a word strip of every shot (kit/wordstrip.py) and tools/video_qa/lipstuck.py. Correlation scores stay low (0.2-0.65) on this fast speech, also on the real Jones video, so the strip decides.
