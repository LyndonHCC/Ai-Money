# EGG THROWN HOOK: blueprint (user rule, Dec 23, LOCKED)

The user's own reference, saved as the master blueprint. Future versions swap the CHARACTER (and later the shirt colour / table for split tests) and keep everything else: takes, cut times, camera, captions with the same emojis, the song, the line and sounds.
Same family as "Mom scolds in Kitchen": hook, then the making montage, then lamp showcases.

## Measured facts
- 349 frames at 24 fps (14.54 s), 1080x1920, audio -8.4 LUFS (loud pop song with lyrics under everything, never silent).
- Hard cuts (frame): 75, 121, 137, 169, 196, 213, 252, 276, 302, 334.
- Spoken line: stand character, smiling and waving, "Hi, you want a lamp?" 0.00-1.06 s (whisper on the vocals stem: Hi 0-0.42, you 0.58, want 0.58-0.74, a 0.74-0.82, lamp 0.82-1.06).
- Higgsfield audio analysis: egg splat at ~1.0-1.7 s, sniffling and sobbing in the car take (~3-4 s), table saw ~5-6 s, orbital sander ~7-8 s, song lyrics throughout.

## Take table
| # | Frames | Time | Shot |
|---|--------|------|------|
| 1 | 0-75 | 0-3.12 | Filmed from inside a car as it rolls up to a roadside lamp stand (brick house, cream table cloth with blue cross trim, sign "Handmade Christian Lamps / For Sale / $175", four glowing resin lamps). Character stands behind the table in a black hoodie + black JESUS LOVES YOU tee, waves, hands up, says the line; an egg is thrown from the car (hand crosses frame ~1.1 s), egg lands on his head ~1.6 s and runs down his face while he stands frozen. Caption 1. |
| 2 | 75-121 | 3.12-5.04 | Close-up, character sitting in a car seat crying hard, egg dripping off face and tee. Caption 2. |
| 3 | 121-137 | 5.04-5.71 | Close-up, painting a tiny figurine scene (donkey, seated men) on a floral couch arm, sad face. Caption 3. |
| 4 | 137-169 | 5.71-7.04 | Table saw, safety glasses, feeds a wood block. Caption 3. |
| 5 | 169-196 | 7.04-8.17 | Pours white resin from a pitcher into a clear acrylic tank with a Jesus figure on blue waves + burl wood base. Caption 3. |
| 6 | 196-213 | 8.17-8.88 | Sands the finished lamp with an orbital sander in a garage. Caption 3. |
| 7 | 213-252 | 8.88-10.50 | SHOWCASE 1: Garden-prayer lamp (Jesus praying under olive tree, green glow) on a dark dining table. Caption 4. |
| 8 | 252-276 | 10.50-11.50 | SHOWCASE 2: Walking-on-Water lamp on a patchwork quilt with dominoes and bead bracelets. |
| 9 | 276-302 | 11.50-12.58 | SHOWCASE 3: Saves-Peter lamp on a wooden table. |
| 10 | 302-334 | 12.58-13.92 | SHOWCASE 4: Garden-prayer lamp at night on a plaid cloth. |
| 11 | 334-349 | 13.92-14.54 | SHOWCASE 5: Walking-on-Water lamp on a dresser with a doily. |

## Captions (same wording and emojis in every version)
1. 0-3.12 s: "This happened to me yesterday...." + 😔💔 (two lines, top third)
2. 3.12-5.04 s: "I should just give up" + 🥺 (one line, upper third)
3. 5.04-8.88 s: "Can you please be honest ?" + 🙏🏽🥺 (two lines; lower than 1 and 2)
4. 8.88-14.54 s: "Is this something you would buy ?" + ❤️‍🩹🥺 (two lines)
White condensed bold with black outline (same style as the Mom scolds captions, `concepts/mom-scolds-in-kitchen/jacob_v1/captions/mk2.py`).

## How to make a version RIGHT THE FIRST TIME (rewritten Dec 23 after v1 failed)
Everything reusable is in `drivers/`: six ready driver clips (24 fps, padded) and Jacob's approved still for every take. Do NOT clean the reference again.
1. DRIVERS: use `drivers/T1..T6`. T1, T2 and T6 are built from the RAW reference with only the caption letters replaced, because the AI caption clean had destroyed the egg in flight, the splat, the yolk and eggshell in the car, the cardboard sign edge and the moss lamp under the sander.
2. STILLS for a new character: edit Jacob's stills ("change ONLY the person / shirt colour"), never the frames of the heavy reference man (his body comes back). T1 works best with TWO stills with the sign visible: wave + impact (adding the drip still made the hit 2-4 frames late). Attach a close-up crop of the shirt print to every render, and check each still for: readable shirt print + small cross, the $175 sign, egg on T1 impact and T2, the grey statue in moss in T6.
3. RENDER: Genjutsu flash 480p, count 2-3 for T1, 1-2 for the rest. Prompts name: the exact shirt words, the exact sign words, "ONE egg bursts on the forehead at 1.42 s, nothing falls past", the body type, the skin tone of the throwing hand (medium-dark brown in the reference), "no captions". No WAN piece in T1 (it redraws the shirt and invents its own throw).
4. CHECK T1 against the reference frame by frame at frames 2, 14, 25, 28, 32-38, 48, 56, 72: hand at 25, egg up at 28, impact at 34 (+/- 1), yolk running by 42, sign and shirt in all of them.
5. AUDIO (`drivers/aud.py`): instrumental only 0-1.10 s (under the new greeting) and 3.05-4.75 s (under the sob); everywhere else the RAW track, so the real egg splat at 1.4 s, saw and sander stay. -14 LUFS. New voices are auditioned with the user first.
6. Upscale FLUX Precise 1080p, then captions from `captions/` (praying hands = medium-dark skin tone 1f64f-1f3fe like the reference).

## VARIATION PLAN (user rule, Dec 23, after approving jacob_v2: "this variation was done well")
jacob_v2 is the APPROVED master and its method (the recipe above) is how every following version is rendered. Each new version changes TWO things and nothing else:
1. THE LAMP HE IS WORKING ON alternates between the six user photos in `lamps/` (page buttons are still visible in some crops: remove them when making the clean master still).
2. JACOB'S SHIRT COLOUR changes per version. Same JESUS LOVES YOU print, same block font, same size and place, same small cross. This overrides the "always black tee" rule for Jacob in THIS concept only.
Everything else stays: face, slim build, black zip hoodie, W1 greeting voice, sob, egg throw, takes, cuts, captions and emojis, song.

### Lamps
| ID | Lamp | Look to keep exactly |
|---|---|---|
| E1 | Crucifixion | clear block, walnut top with green moss edge, wooden cross with small plaque (illegible in the photo: no invented words), Jesus with crown of thorns and cream loincloth, wrists roped, golden smoke, green-gold moss base, light oak plinth |
| E2 | Arms open | burl top and base, white snow-like rock edges, white robe + cream sash, arms raised and open, wispy smoke, cool white light |
| E3 | Statue in moss | tall block, red burl top and base, bright green moss, grey robed statue, one open hand |
| E4 | Sacred Heart | burl top and base, white/grey rock edges, purple-pink-yellow sunset inside, gold sunburst halo, red heart on the chest, cream robe + burgundy cloak, stone pedestal, white smoke (the small wooden crucifix beside it is a prop, not the product) |
| E5 | Saves Peter | burl top and base, blue rock edges, water line, Jesus (cream robe, plum sash) pulling up Peter (olive tunic, grey beard) |
| E6 | Walking on water | burl top and base, blue rock edges, rippled water surface, Jesus (cream robe, plum sash) one hand raised, blue boulders below |
E1, E3 and E5 are the same photos as L1, L3 and L6 of the struggle concept. E2, E4 and E6 are new.

### Where the worked-on lamp appears (all three must be the SAME lamp in one version)
T3 = he paints THAT lamp's figure; T5 = he pours resin around THAT figure in the tank; T6 = he sands THAT finished lamp. T4 (wood block) needs only the new shirt.
A new lamp needs its own T6 guide (`T6_lamp_guide.png` is only the statue) and edited T3/T5/T6 stills. The drivers still show the reference's lamp: if it leaks into a render, change the lamp in the DRIVER first (method: CLAUDE.md "Marcus mom lamp v9").

### Shirt colours
The user has not named the colours. PROPOSED, all dark enough for the gold print: burgundy, navy, forest green, royal purple, chocolate brown, charcoal.
Make a new `shirt_crop` per colour, attach it to every render, name the colour in every prompt, and check the shirt in T1-T6 (egg and yolk must still read on it).

### Proposed order (not confirmed by the user)
| Version | Working lamp | Shirt |
|---|---|---|
| jacob_v2 (made) | mixed, as in the reference (T6 = statue in moss) | black |
| A1 | E1 crucifixion | burgundy |
| A2 | E2 arms open | navy |
| A3 | E3 statue in moss | forest green |
| A4 | E4 Sacred Heart | royal purple |
| A5 | E5 saves Peter | chocolate brown |
| A6 | E6 walking on water | charcoal |
Test note: lamp and shirt change together, so results show which VIDEO wins, not whether the lamp or the shirt did it.

### Reuse and open points
- USER RULE (Dec 23): the five lamps at the END change in every version too. Default fill: slot 1 = the lamp he worked on, slots 2-5 = the next four in the ring E1 > E2 > ... > E6 > E1 (so each version leaves one lamp out). Same slot lengths, camera and sets as the reference, only the lamp changes.
- Re-render T1-T6 AND the five showcases per version. Captions and the `aud.py` soundtrack are reused.
- The four lamps on the stand in T1: the user did not ask to change them, so they stay as in jacob_v2.

## Versions
- jacob_v1 (rejected: garbled shirt, invented egg drop). jacob_v2 = USER-APPROVED master (Dec 23).
