# COFFEE THROWN AT THE BOOTH (user, Dec 27) - expands `../nobody-stopped/` (Marcus v2)
Same booth, shirt and order, but he offers the CROSS lamp (Jesus on the cross) and the SECOND passer-by throws a cup of coffee at him (shock factor). Coffee keeps dripping off him in every convention shot. The cross lamp must also be in the showcase. Throw reference: `deliverables/market-egg-videos/final/A_market_drink_FINAL_1080p_v7*.mp4`.
Pictures (nano_banana_2): 1 offers f7437921-9835-4540-a4a9-4801d46ccc95, 2 about to throw 002c2c59-88f5-42e3-85e8-58299aa403df, 3 soaked d5a92fc2-d083-40cb-afe1-b5fa4c4e1641, 4 packs wet 95f30282-73e1-4d37-af7a-f2badb1fbc0b. Cross lamp reference upload 7b02be3e-23d4-4bc7-b6f5-a18bc62a6969. Cross pour d9f9de4d, cross sand 691bdc7d (peek-hook seq_v2), saw = q1.
Plan: A Genjutsu 720p (driver 315f727c-b71f-4505-81f5-913135d228b7) walker 1 passes; B WAN start = picture 2, the throw; C WAN soaked and dripping, man walks off; D Genjutsu pack (driver 1fd52aef-9551-4d7c-afab-9c9174a5b0b1); then saw, paint, pour, sand, drop on the cross lamp. Song + work sounds as in the floor hook v4 + coffee splash.
STATUS: DELIVERED Dec 27.

## RESULT (Dec 27): final/Someone_threw_coffee_on_me_Marcus_1080p.mp4 (477 frames, 15.9 s, silent talk, "Ordinary")
- Timeline @30: hook 0-156 (walker passes, man walks in, coffee lands at frame 77), pack wet 156-206, saw 206, paint 233, pour 260, sand 287, DROP 314 (10.47 s) cross, walk on water, garden, rescue, open arms. -14.2 LUFS, peak -1.0.
- Hook = 3 chained pieces, each starting on a real frame of the one before: Genjutsu booth e52007d7 (frames 14-53) -> WAN fbe483a4 (0-22, man walks in with the cup) -> WAN ca999476 (0-92, lid pops off, splash, he drips, man leaves). WAN output comes out about 5 percent darker each time: hook.py matches brightness at each join. Topaz e6eebdce.
- Pack WAN b93e600c (Topaz f5ad6829), paint WAN 5f145160 (b3bd3f28), pour 5215b93e (0e63d4b4), sand ea78f837 (a3e49bd6).
- LESSONS: (1) WAN start+end pictures and long timed prompts hid jump cuts (frame-diff over 14): start picture only + "one single unbroken shot, no cuts" fixed it; always run scripts/jd.py. (2) Check the cup: upside down, two cups, or coffee leaving a cup with its lid on. "The lid pops off and flies away" looked the most real. (3) Genjutsu flagged the soaked packing picture as nsfw twice; WAN took it. (4) Genjutsu paint driver turned the crucifix into a standing figure; WAN from the still kept it.
- Splash sound: Epidemic 63408d62 (second hit, 1.22-2.2 s) on frame 77, floor splash e964eb2b at 3.7 s.

## V2 PLAN (Dec 27)
- User: change the first person; the splash looked fake; the throw must look rude like the market iced-coffee reference (`drvA`, media ef015114-1231-4d92-ae2a-034ee08f6695); no splash sound.
- User correction: the reference is ONLY an example of the emotion and how the drink hits. Marcus stays in the SAME place and angle as v1 (beside the table, holding out the cross lamp). A front-of-table version was rejected.
- Look: cold rude face, fast one-arm whip, THIN watery iced coffee for a blink, damp matte shirt, few drops, he is stunned. Not thick, not glossy, no big puddle.
- Pictures: new first person 86ada149-306a-44b3-a5c6-212f80156dc4, rude man de76a371-65e1-414e-8220-8e28c3a64a90, throw d5ed02d1-97db-4143-b9e4-9ff57387a2c9 (alt 5e0f410d-bc1a-4baa-adb0-f79bc5169b02), after 217fecff-ff36-46db-ab8d-9789d646c908.
- Rest of the video unchanged. STATUS: DELIVERED Dec 27.

## V2 RESULT: final/Someone_threw_coffee_on_me_Marcus_1080p_v2.mp4 (same length, cuts and drop as v1; splash sound removed)
- Hook @30: woman passes eddfc3c0 (frames 24-57) -> man walks up and glares ca8e7912 -> turns to leave dae16f69 -> whips back and throws 648c12e4 (frames 14-57; it has a jump at 59). Joined and colour matched per frame by scripts/hook3.py. Topaz eeeeb715.
- WHY v1 AND THE WAN THROWS LOOKED FAKE: thick liquid, sprays up, cup still full after the throw. WHAT WORKED: Genjutsu driven by the REAL reference throw, mirrored and shifted/scaled so its seller sits exactly where Marcus stands (scripts/drv.py, takes/throw_driver_aligned.mp4), with our three pictures (before, throw, after) as image refs. It kept our place and pose and copied the real liquid, arm and flinch; cup ends empty. Count 2 (the other take gave the man a white sleeve).
