# Marcus's Bible mugs in front of a Starbucks: rude-people concepts (Dec 29)
User: ad deal with Starbucks; rude / destructive viral hooks applied to the mugs, Marcus, plan and pictures first. No video until yes. The rude people are always CUSTOMERS or passers-by, never Starbucks workers.

## Proof (Instagram plays, Dec 29; strips in proof/)
| Reel | Plays | Hook |
|---|---|---|
| luke.makes.lamps DhfyXT6oHIM | 6.23M in 1 day | people walk past his table; caption "Everyone walks right past my table" |
| kaimakeslamps Deejao8iRvS | 2.81M | child knocks the work over on a sidewalk rug, voice "Get a real job, loser."; "What everyone sees / What no one sees" |
| faithcrafts1 DW46QtNDu-C (repost DXSJTGwjqiH 111K) | 652K | customer smashes the work on the table; caption "Nobody will ever buy your stupid Christian lamps, please stop making them.."; song, no voice |
| celin_ewatson Dhgbv7aO-7d | 583K in 1 day | "3, 2, 1" reveal, crowd leaves, teen kicks it over, maker kneels; "This happened today..." |
| holymugs2 Df-_LH5BV0k (MUGS) | 244K | child drops a mug, mom: "It's okay, sweetie, no one is going to buy this one anyway." |
| kindredlamps Dhd4TIKso6m (mugs) | 244K | "Making Black History mugs is NOT art" |

## Concepts and pictures (nano_banana_2)
1. Smash: start 371e5c49-2cf1-430c-81a4-2373d09bafee, smash e2518372-f202-4202-ae74-942846122398 -> handle fix 433fd128-e720-4a86-80de-2ae507984018
2. Reveal kicked over: start 61b6e3aa-9f25-4da7-b91b-7e1685abbcf3, after 24390993-1366-4ac5-a992-557e9d05e878 -> one-mug fix d7d9d52c-088d-42f6-a770-d846e4feaaec (broken mug still ~1.5x too big: fix before render)
3. Businessman: start 47aade99-7123-4a3e-9732-9f6e50e0633f, after 4c250df4-8234-4ef9-9d71-2c8bc9abf211 (first try with "kicked" was flagged)
4. Coffee dumped in the mug: 34c50f0a-0bf3-4b1a-8348-42b562a16cdf (our own idea; still to fix: necklace off, coffee colour)
After each hook: the approved making clips and new coffee clips from concepts/christian-mugs, "Ordinary" with the bass hit on the first finished mug.

## Making concepts 1 and 3 (user yes Dec 29; "1 and 3", asked at up to 45 credits each)
Voices (elevenlabs_v4 presets), waiting for the user's pick: Lady 1 Nora 2a28bd00-15ef-45bf-b861-b1e2a524a87d, 2 Helena 0a9db219-de31-4c74-855d-5f194d408fac, 3 Sloane 20f01d6f-34cc-497f-91a9-8337c547b680; Businessman 1 Mark 1884d4e8-5002-406b-9360-e21dc5074026, 2 Harrison 12ee171e-4d7a-429f-9ed3-737d37bf1f95, 3 Holden 303dbb84-49b4-41e5-a742-973bc49ccff0.
Concept 3 start still fixed (empty mugs, standing sign): d81a40ae-85dc-48f8-8b8e-89aef1d85c4c; its end still must be re-made as an edit of this one.
Render plan: WAN 2.7 720p, start + end still, the picked voice as audio_references (voice, lips and action in one take), then approved making + coffee clips from concepts/christian-mugs.

### Voices round 2 (user rule Dec 29: "use Higgsfield to make a nearly similar voice to the reference video voices at all times"; the preset voices above are out)
References: man = Deejao8iRvS "Get a real job, loser" (demucs vocals, clean); lady = the mean mom of the mug reel holymugs2 Df-_ifrBAgo "Please, stop making these mugs. Go get a real job instead." (the smash reel DW46QtNDu-C has only a song). Her song was removed by lining up a song-only reel of the same page (Df8vItJBmSp) and subtracting it (scripts/song_subtract.py, -12 dB), then demucs: fully clean.
Made with seed_audio_1_5 + the reference as audio_references (media lady a9036a3a-af34-4554-959a-c5249354b02b, man d2c0bc9e-837c-43f5-b34e-8e77f9c7bf8a). Likeness score: Lady A 15e35aa0-11bc-4aac-92f4-f52e9b81c20b (0.75, also says "Please stop making these mugs"), Lady B e6c00e12-6dc0-4a75-9af2-f929ad4d968a (0.69), Businessman A ad9d5e2a-0a5e-44a8-a680-54422af703db (0.80), B e6a57d9e-0843-443f-b545-753469cb64a7 (0.70, lower pitch). Rejected: whispery 87c2ab31, 35a848eb. A real clone needs a free voice slot (3 of 3 used).

## DELIVERED (Dec 29)
User picks: Lady A; for the man "the business man's line" = the reference man's own line and voice, "Get a real job, loser" (clean reference slice, not a new voice).
- Video 1 (15.03 s): WAN 2.7 720p 5 s start-image only + voice, pick 8ee85d5b-85ae-4bae-8e6e-96f4a955bbc9 (938e80c6 lost the sign), Topaz c9935581-814a-473a-81cc-ca5cf5956c72, smash on frame 51.
- Video 3 (14.07 s): start still with his chest to the camera (ed6509e3-ca39-44fd-a1cd-70cdea38f643) because the shirt text garbled at the side angle; WAN 2.7 1080p 4 s, pick 77a01476-b6d4-4df6-9529-71566cb0f2e2 (35176973 lost the sign and hid his mouth), break on frame 25. "Both mugs break completely" avoids an odd rolling mug.
- LESSON: breaking a mug = WAN with a START image only and "the instant it hits ... it SHATTERS into chunky ceramic shards with white insides"; no end image needed.
- Build: scripts/build.py (song under the voice at half level, bass hit on the first finished mug: 9.63 s / 8.70 s). Making + coffee clips from concepts/christian-mugs.

## v2 openings (Dec 29): real eye contact and lips that fit
User on v1: lips off, the lady looks past him, "AI slop"; motions must follow the reference in every video.
- Lady: start still f326ecb7-a310-4b47-b123-2318b272005b (faces 60 cm apart, same distance from camera), WAN 2.7 1080p 5 s with voice 0d2c1c7a. Used take 7de54707-0386-44af-8c9b-7ad1a6275185, hit frame 37. Moves from the reference: shake it, slam it, open hands, lean in, walk off. Rejected b9a9e4f8 (face leaves frame), cc7370fb (second bowl pops out, lips move in the pause).
- Businessman: old wide kick (77a01476, frames 0-43), then a CUT to a close face to face shot for the line: still 78988877-8d43-4c1d-8dbe-e53eadee929a, voice ba4f7dcc (s3.wav from 1.3 s), take 78bfc1ad-19fa-4efc-9d44-354ee734d15e frames 3-77. Rejected 26aeeb55 (stuck cartoon laugh: never write "grin" plus "pointing" for an insult).
- lipcheck.py cannot track near-profile faces (1-44 % found): judge by a 10-20 fps mouth strip and the closed lips on b / p / m against the 50 ms voice level. Lips lead 0.05-0.08 s here.
- Build: build.py 1 ... 37, build.py 3 ... 25 (same hook lengths 146 / 119).
