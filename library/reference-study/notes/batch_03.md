# Batch 03 notes (14 items)

## Our own renders / drafts (skipped deep analysis)
- unsure_b5c220fa — OURS: AI render, 1080x1920 24 fps, exactly 5.0 s, one take, no UI. Four girls in Santa hats lean out of an SUV window at a lit house and tip red Starbucks cups so coffee streams down the door; voice "Oh my god, look at those lights!" 0.66-3.66 s. Glossy, very sharp (lapvar 3019), oversaturated (sat 134 vs ~60 in real refs).
- unsure_cd4d60fa / unsure_edd58bf7 / unsure_fa8e4b1e — OURS: three takes of the same AI shot (5.0 s, no UI). Woman in a reindeer sweater in a passenger seat points at a lit house with a sleigh display, Starbucks cup in her hand, same line "Oh my god, look at those lights!". cd4d60fa also has a camera move that breaks the framing at 3.0-4.5 s and coffee spilling on her lap. edd58bf7/fa8e4b1e have a coffee "splash" frozen on the cup (AI artefact) and are mastered very hot (-6 LUFS, true peak +0.1).
- unsure_dc0cd005 / unsure_e45c90be — OURS: team heated-pod sideline renders (Cowboys #88, Packers #12, Patriots #11, Chiefs #15 pods on a high-school sideline bench, product bag hand-out, pods popping on one by one). No UI, 1080 30 fps. Audio is a flat rain/hiss bed (centroid 3.7-3.8 kHz, speech-floor gap only 6.5 dB) — this is the "constant hiss" mistake CLAUDE.md warns about. dc0cd005 is a 4.5 s cut, e45c90be the 8.8 s version ending on the four-pod wide.
- unsure_e40e989c — OURS: AI "Santa-hoodie puppy traffic stop" (man in a Santa-hoodie with a dachshund puppy in the pocket, cops with guns raised, then laughing; second shot a cop selfie). 12.8 s, 2 shots, very soft (lapvar 61), LRA 14.8 (uneven mix).
- costco-motion-ref-blurred — a deliberately blurred/letterboxed copy of the Costco "reach for the box" hook (2.5 s, no audio, lapvar 5.5). Only usable for motion timing (reach 0-0.9, pull 0.9-1.3, run-in with box 1.3-2.5 s). Not analysed further.

---

### unsure_bf53eb44 — "Then TWO more moms asked" (Shield Umbrella, soccer-practice moms)
- Concept / format: social-proof UGC skit ("the only dry mom at soccer practice"), mid-story episode of a series ("Then TWO more moms asked") → product demo (folds into my bag) → price CTA. Product: clear-curtain personal rain umbrella that folds small. Buyer: sports/soccer moms.
- Hook (0-1.5 s): already-open umbrella with a clear curtain over a cozy mom in a camp chair with a mug, and FOUR jealous moms crowding into frame behind/around her with mock-angry faces; caption "Then TWO more moms asked 😯"; spoken "Okay, where did you get that?" (0.11-2.11 s). Product is visible from frame 0.
- Beats: 0-2.7 jealous moms + question (product open) · cut 2.71 close-up of the handle/button (fold demo) 2.7-3.65 · 3.65-6.43 she collapses the curtain, stuffs it into her handbag ("Folds into my bag 🙂"), moms gape · 6.43-9.26 she holds the folded umbrella to camera, points down: "Get yours, $34.99 + free shipping" (5.99-8.39 s), winks · 9.26-9.46 tail.
- Pacing: 5 shots, mean 1.9 s (min 0.2). Motion peaks 3.5-4.5 s (fold/stuff action, 3.4 px), otherwise calm talking-head energy.
- Camera & look: handheld phone, eye level, slightly low, overcast flat daylight, rainy grass and chain-link fence behind, muted color (sat 50), mild shake. Real because: real wet ground, ordinary hoodies, imperfect framing, people half-cut at edges.
- People & emotion: 5 women. Hero is relaxed and smug (small smile, a wink at the end). The other four play BIG mock-shock faces (open mouths, wide eyes) — the contrast is the joke.
- Sound: two spoken lines (question + price CTA) over light song/ambience; -13.4 LUFS, gap 16 dB, no dead air. The voice-over CTA is talking straight to the viewer.
- Captions: episode caption → "Folds into my bag 🙂" → "Get yours! $34.99 + FREE shipping 🤫". Price on screen = conversion CTA.
- WHY IT WORKS: (1) envy/social proof — real moms want it; (2) solves an obvious pain on screen (rain) in a relatable setting; (3) shows portability, the main objection, in 3 s; (4) a direct price + free-shipping close; (5) series framing ("then two more") makes viewers want the earlier parts.
- PROMPTING TAKEAWAYS: keep exactly 5 people with the hero seated centre-left; write the onlookers' expression as "exaggerated playful mock-outrage, open mouths" but the hero's as "calm, pleased half-smile". The fold-into-bag beat is the riskiest (clear plastic + hands + bag): needs start still (open curtain bunched) and end still (bag holding the folded umbrella), with "clear soft PVC crumples, no rigid shapes". The 0.2 s shot near 9.26 is a leftover — ignore. Lines: "Okay, where did you get that?" 0.1-2.1 s; CTA 6.0-8.4 s to camera (WAN lip piece, faces are large enough).

### unsure_cfcdf4f2 — "DON'T show this to a Sports mom before CHRISTMAS" (@thefindsdepot1 heated pod)
- Concept / format: "Don't show this to a ___" gift hook + multi-angle showcase of a heated full-body pod umbrella. Product: clear-curtain umbrella with an orange heater ring and tripod. Buyer: sports moms / holiday gift buyers.
- Hook (0-1.5 s): woman standing on cold metal bleachers at a night game whips a closed black umbrella overhead and it snaps open (1.0-1.5 s); stadium lights, Christmas garland on the press box; caption "DONT show this to a Sports mom before CHRISTMAS 🎄⚽". Product revealed in the first second.
- Beats: 0-1.83 open the umbrella overhead · 1.83-3.23 close-up of her Uggs as the clear curtain drops to the bleacher and its black hem lands (2.0-3.2) · 3.23-4.03 wide: she is inside the full pod · 4.03-5.23 POV finger presses the heater button (red nails, red knit cuff, rain on glass) · 5.23-9.07 sitting in the pod, heater ring glows (5.5 s), she takes off her hood/puffer, puts on a red beanie, reveals a red plaid sweater = "it's warm in here" · 9.07-10.73 POV holding the handle, looking out over a rainy field and other spectators · 10.73-12.37 second woman in the pod laughing hysterically next to a cold husband · 12.37-12.97 wide from behind, a pod among the crowd.
- Pacing: 8 shots, mean 1.6 s (0.6-3.8). Motion peaks at the open (2.3 px at 2.5-3 s) and at the end laugh shot (1.0-1.25). The long 3.8 s "warming up" shot is the calm centre.
- Camera & look: handheld phone, mostly locked medium-wide; night blue-hour + stadium floods for the first 9 s, then grey daylight. Muted color (sat 62), deep focus, real rain drops on lens. Real because: real crowds in the stands, imperfect lighting, wet metal.
- People & emotion: one hero (calm, cozy, small satisfied smile, looks up at the heater). Big emotion only at 10.7-12.4 s (open-mouthed laugh) to contrast with the cold husband.
- Sound: song-based (no speech found), -14.1 LUFS, dense (onsets 6/s), gap 11.8 dB.
- Captions: the "DONT show this to a…" line stays on screen for the whole video; IG handle watermark.
- WHY IT WORKS: (1) curiosity/gift-guilt hook framed for a narrow identity ("sports mom"); (2) satisfying mechanical reveal (snap open, curtain drop) in the first 3 s; (3) the outfit change (puffer off, cozy sweater) PROVES warmth without words; (4) contrast shot (warm laughing woman vs cold husband); (5) seasonal Christmas cues.
- PROMPTING TAKEAWAYS: the open + curtain drop is the riskiest beat (Genjutsu needs the reference driver; per CLAUDE.md always give an end still with the pod fully open and the curtain to the ground, and "clear curtain, round heater ring, pole into the exact centre"). The heater-on beat needs a dark/lit still pair. The outfit-change shot: give start (puffer, hood) and end (beanie, red plaid sweater) stills in the same framing. Night shots: write "blue-hour stadium floodlights, not glossy".

### unsure_eaa50c53 — "What people think we sell vs What we actually sell" (hoophamper.us)
- Concept / format: "idea vs real product" comedy contrast. Product: over-door basketball-hoop laundry hamper with mesh bag and pull-cord bottom. Buyer: moms of boys / basketball-kid families (Christmas).
- Hook (0-1.5 s): from behind, a mom tapes a cheap white laundry basket to a door (hands up, basket wobbling) in a navy basketball-themed kid's room with a Christmas tree and a big basketball rug; caption "What people think we sell 🏀😂". Real product appears at 4.5 s.
- Beats: 0-2.3 she tapes the basket on and tosses clothes · 2.3-4.5 the basket falls, she kicks it across the rug · cut 4.5 "VS…" she hangs the real hoop over the door and lets the mesh bag drop (4.5-6.5) · 6.53-9.07 "What we actually sell 😍🏀": boy shoots clothes into the hoop · 9.07-11.97 quick product close-ups (clothes through the rim, POV down into the net, the backboard) · 11.97-14.2 "Comment 'Hamper' if you want one!! 🏀": a hand pulls the bottom cord and the clothes fall into a white basket.
- Pacing: 9 shots, mean 1.6 s; the first shot is a long 4.5 s gag, then the cuts speed up to 0.5-0.7 s in the montage (9-12 s). Motion rises steadily to a peak of 2.3 px at ~12 s.
- Camera & look: handheld phone, wide from the bed corner, bright window light, muted real colours (sat 75), slight shake.
- People & emotion: mom (shown from behind, frustrated physical comedy: the kick) and a boy (~7, playful shot with a little hop). No faces needed.
- Sound: song with a lyric ("And I'm feeling good", 2.3-7.3 s) = mood track; -14.1 LUFS, LRA 9.7. (CLAUDE.md: our remakes swap in foley: tape, cloth, basket fall, kick, net, cord.)
- Captions/CTA: three-part caption arc (think → VS… → actually) + "Comment 'Hamper' if you want one!!" — comment-bait CTA, search chip "Basketball hoop hamper for bedrooms".
- WHY IT WORKS: (1) the bad DIY version is funny and relatable (every parent has tried it); (2) the "VS…" beat is a clear switch to the real product; (3) a kid using it proves the fun; (4) the cord-release ending shows the hidden feature (empties into a basket); (5) the comment CTA boosts engagement.
- PROMPTING TAKEAWAYS: tape must be clearly visible (CLAUDE.md lesson); the basket fall and kick timing must be written in seconds (fall ~2.5 s, kick ~3.2-3.8 s) or Genjutsu runs late; mount = numbered steps (grip, lift, hook over top edge, release, mesh drops). Keep ONE room (same pennants, string lights, rug) across all shots; dark takes brighten in AI renders — check. Montage close-ups 0.5-0.7 s each: render ≥3 s and trim.

### 321-countdown-reference — "Hello Kitty fans, this is for you" (BubbleBow 3-2-1 blanket reveal)
- Concept / format: 3-2-1 blanket reveal of a pallet of boxes in a store aisle (Target-style, pink Hello Kitty aisle), then a product shot. Product: Hello Kitty umbrella. Buyer: Hello Kitty fans, moms of girls.
- Hook (0-1.5 s): two women and a toddler girl in matching pink Hello Kitty clothes, holding a big pink Hello Kitty blanket over a small pallet; caption "Hello Kitty fans, this is for you 🎀". The fandom callout is the hook.
- Beats: countdown under music ~0.5-2.5 s ("two, one" heard) · lift 2.6-3.0 s, blanket pulled to frame-left showing the boxes · cut 3.03 s to a hand opening the pink umbrella on a wet street (0.74 s).
- Pacing: 2 shots; 3.0 s reveal + 0.74 s product. Motion calm until the pull (2.1 px at 3.5 s).
- Camera & look: phone, locked, eye level, mid-wide, bright flat store lighting, muted (sat 62); low-res screen recording (360x780).
- People & emotion: 3 people, warm casual smiles; the lift is a small, casual pull (no big cheer).
- Sound: song + voices, quiet (-23.5 LUFS), gap 16 dB. This is the CLAUDE.md "real women count at ~265 Hz, voice ~16 dB over the room" benchmark.
- Captions/CTA: fandom caption; search chip "Hello Kitty umbrella", store link in description.
- WHY IT WORKS: (1) names an identity (fans) in the first frame; (2) matching outfits make it look like a themed drop/event; (3) the countdown creates a 3-second suspense; (4) a toddler adds warmth; (5) an immediate product-in-use cut after the reveal.
- PROMPTING TAKEAWAYS: blanket must drape over a box-shaped pallet, not a cone; lift time ~2.6-3.0 s and direction (to frame-left); state exact cast count (2 women + 1 toddler held on the hip). Voices: relaxed, ~265 Hz, with room tone, not studio-clean.

### countdown-321-pallet-reveal_store_ref — "NIKE x ARMY" pallet reveal
- Concept / format: collab-drop 3-2-1 blanket reveal. Product: Nike x U.S. Army shoeboxes (2 × 12 stack). Buyer: sneaker/military fans.
- Hook: collab name as caption over the store sign "NIKE x ARMY ⭐" + two people in camo peeking from behind an olive blanket that hides a tall stack on a pallet; countdown starts at 0.0 s ("Three…").
- Beats (whisper + CLAUDE.md): "Three, two, one" 0-2.5 s with pauses, faces get more excited each count; "Let's see how this comes out!" ~2.7-3.9 s; blanket flung up and back at ~3.95 s; boxes visible 4.0-4.3 s; both cheer with arms up to 4.97 s.
- Pacing: one 4.97 s take. Motion flat (0.2 px) until the fling (1.23 at 4.0-4.5 s).
- Camera & look: phone, locked, symmetric eye-level, store spotlights, black feature wall; low-res repost.
- People & emotion: woman + man, growing excitement: smiles → bigger grins → shouted line → arms-up cheer.
- Sound: two voices over a song, loud and compressed (-12.8 LUFS, gap only 6.9 dB, onsets 7.5/s).
- Captions: the collab name only; IG handle.
- WHY IT WORKS: (1) a "collab drop" frame makes the product feel exclusive/limited; (2) suspense of a hidden tall stack; (3) the countdown invites viewers to count along; (4) the payoff is quantity (a tower of boxes) plus a cheer.
- PROMPTING TAKEAWAYS: blanket hem must hide the box bottoms in the start still; fling path "up and back over the stack toward the top-left". Countdown and line need WAN lips (two faces). The reveal tends to fire early in WAN: write "no box visible before 3.9 s".

### countdown-321-pyramid-reveal_nike_ref — "NIKE just dropped DOOMSDAY shoes"
- Concept / format: 3-2-1 reveal of a shoebox PYRAMID at a store launch event, with a crowd of fans filming and cosplayers (Marvel Doom/Loki/Thor) behind. Product: Nike Doomsday shoes.
- Hook (0-1.5 s): huge velvet-draped pyramid with a metal emblem centre-frame, crowd of phones raised in the foreground; caption "NIKE just dropped DOOMSDAY shoes ⚡😱". Event-scale "you are there" feeling.
- Beats (CLAUDE.md measured): "3" 0.25 s, "2" 1.25, "1" 2.2; "Let's see how it comes out" 2.56-3.96; blanket lifts 3.54 s; pyramid fully visible ~4.3 s; cheer to 5.25.
- Pacing: one 5.27 s take; motion very low until the lift (0.7 at 4.0 s).
- Camera & look: phone held up high over the crowd (crowd heads/phones in the lower third = proof of real event), green accent lights, dark store.
- People & emotion: two staff (big guys in black) count with exaggerated anticipation, then arms-up cheering; crowd hands up.
- Sound: song + voices, -12.9 LUFS, dense (9 onsets/s), gap 8 dB.
- WHY IT WORKS: (1) hype event framing (cosplay, crowd, phones) = scarcity and status; (2) big physical reveal; (3) "just dropped" news framing; (4) foreground phones make it feel like real fan footage.
- PROMPTING TAKEAWAYS: keep the foreground crowd/phones (realism cue) but they leak easily into other content; blanket = heavy velvet that slides off upward-back; check that the reveal pyramid stays the same box count; keep crowd hands moving, not frozen.

## Batch patterns
- Only 6 of 14 items were real competitor references; 8 were our own renders/copies (no UI, exact 5.0 s or 1080x1920, oversaturated sat 113-134 vs refs 50-88). Quick tell: real refs have app UI/captions and saturation ~50-90.
- Hook types: (a) identity callout caption ("Hello Kitty fans", "Don't show this to a sports mom", "NIKE just dropped") 3/6; (b) countdown suspense 3/6; (c) comedy contrast "what people think vs what we sell" 1/6; (d) envy/social proof (moms crowding) 1/6.
- Product visible from frame 0 in 5/6 (hidden under a blanket in the 3 countdowns, but the SHAPE is visible). The full reveal lands at 1.0 s (umbrella pop), 3.0-4.0 s (countdowns: 3.0, 3.54, 3.95 s), 4.5 s (idea vs result).
- Countdowns are single takes of 3.8-5.3 s, numbers ~1 s apart (0.25/1.25/2.2 s), a spoken line ~1.2-1.4 s long, the lift 0.4 s after the line starts, then a cheer of ~1 s. Motion is flat (~0.2 px) until the lift, then 4-10x.
- Showcase reels are 9.5-14.2 s with 5-9 shots, mean shot length 1.6-1.9 s; the first shot is the longest (1.8-4.5 s, the hook gag) and the montage before the CTA speeds up to 0.5-0.8 s shots.
- Motion energy peaks at the product's mechanical moment (umbrella pop / curtain drop / fold / basket fall / blanket fling), never at the start.
- Real-footage look: handheld phone, mild shake (0.03-0.46), flat daylight or store light, saturation 50-88, ordinary clothes, people cropped at edges, weather (rain on lens, wet ground), crowds with phones.
- Emotion size: the hero is small and calm (satisfied smile, wink, casual pull); BIG emotion is given to secondary people (jealous moms, laughing woman, cheering staff) or only at the payoff. Contrast is the joke.
- Sound: refs sit at -12.8 to -14 LUFS when music-led (quiet screen-recorded one -23.5), gap between speech peaks and floor 7-16 dB, never dead silence. Our renders were -6 LUFS (too hot) or a hiss bed with a 6.5 dB gap.
- Speech: only 2 of 6 refs have spoken lines a viewer needs (question + price CTA; countdown + "Let's see how it comes out"). Most rely on captions + song.
- Captions: one persistent hook caption (whole video) or a 3-step caption arc (think → VS… → actually); CTAs are either price+free shipping or "Comment 'X'". Our remakes drop captions by user rule, so the hook must read without text (make the situation self-explaining).
- Product proof beats repeat: portability (fold into bag), warmth (take off a puffer), kid using it, hidden feature (cord release), quantity (tower of boxes).
- Seasonal cues (Christmas garland, Santa hats, holiday sweaters) appear in 3/6 refs and in all of our recent renders.
