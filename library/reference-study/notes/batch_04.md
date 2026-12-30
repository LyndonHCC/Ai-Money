# Batch 04 notes: reference reels (what makes them work, how to prompt the remake)

Status of items: all 10 are competitor/viral material, none are our own renders. Two are already-CLEANED motion drivers derived from references (rain-slip-motion-ref-clean = BubbleBow reel with UI partly blurred out; target-motion-ref-clean = umbrella-ref-1 cropped with blur patches over the UI). The BubbleBow rain-slip source and the Hershey's "Jayden Daily Health" clip are themselves AI-generated ads (Instagram "AI content" label on the Hershey clip; BubbleBow has AI tells: perfect splash, wrong physics), which is useful: they show what a viral AI ad gets away with. Sharpness numbers on the 360-wide refs/ copies are not comparable to the 720 files.

---

### dog-hoodie-ref — "Dog Moms, don't walk, RUN to Target" (fake-store fakeout → we actually sell them)
- Concept / format: "RUN to [store]" retail hype + twist caption ("Just kidding we actually sell them!") + multi-scene lifestyle showcase. Product: kangaroo-pouch pet-carrier hoodie (sherpa fleece, front pouch holds a small dog). Buyer: women 20-35, small-dog "dog moms".
- Hook (0-1.5 s): woman in grey half-zip holds a white Maltipoo and a Stanley-style tumbler, mouth wide open in a big shocked "O", eyes wide, looking off-camera right; Target red wall + caption "Dog Moms, don't walk RUN to Target 😱". Sound: The Ronettes "Be My Baby" from frame 0. Then a whip-pan (1.5-2.5 s, motion peak 1.9 px) down the aisle to the Target sign and a hoodie rack. Product first visible ~2.5 s (rack: black/brown/blue/pink hoodies), touched 4.0 s, worn with the dog in the pouch at 5.5 s.
- Beat sheet: 0-1.4 shocked face + dog; 1.4-2.8 whip-pan down aisle to the display; 2.8-5.4 she grabs a brown hoodie off the rack (one long take, 5.43 s); 5.43-7.87 at home in the brown hoodie, lifts the dog and lowers it into the pouch (caption flips to "Just kidding we actually sell them! 😂"); 7.87-9.57 park walk, blue hoodie, corgi in pouch; 9.57-11.0 couch, cream hoodie, puppy in pouch; 11.0-12.8 kitchen, black hoodie, Boston terrier peeks out; CTA caption "Comment "dog" if you want one! 😚".
- Pacing: 6 shots, first shot is long (5.4 s, a continuous move), then 1.4-2.4 s lifestyle shots; mean 2.15 s. Motion energy peaks in the whip-pan (1.0-2.5 s), then low steady (~0.5 px) for the showcase.
- Camera & look: handheld iPhone, 60 fps source, eye-level, natural store fluorescent then warm home light, saturation moderate (72), shake 1.07. Reads real because of the whip-pan with motion blur, mixed lighting per location, real dog movement, slightly messy store shelves.
- People & emotion: one woman (same face in every shot, different hoodie each time). Emotion is BIG only in the hook (theatrical gasp); everything after is calm, soft, smiling down at the dog.
- Sound: licensed song only ("Be My Baby"), -13.8 LUFS, flat dynamics (LRA 1.5, gap 5.9 dB), no voice, no foley.
- Captions/CTA: hook caption with 😱, twist caption with 😂, CTA "Comment "dog" if you want one!" (comment-keyword funnel).
- WHY IT WORKS: (1) borrows Target's credibility, then twists it so viewers rewatch; (2) the shocked face + a dog in arms in frame 0 is a double pattern-interrupt; (3) shows 4 colours × 4 dog breeds = every viewer sees "their" dog; (4) product benefit (hands-free dog cuddling) is visible without words; (5) comment-keyword CTA drives algorithm engagement.
- PROMPTING TAKEAWAYS: hook still = mid-gasp (mouth open, brows up) with the dog already in arms, looking off-frame toward the aisle; whip-pan must be ~1 s right-to-left with heavy motion blur, landing framed on the display; the pouch-drop beat needs a start still (dog held at chest) and an end still (dog's head out of the pouch, paws on the rim) or the model will merge dog and fabric; keep the dog's breed/size fixed per shot; one store-look still per store shot (Target red, ceiling signage). Risk: hoodie colour drift and dog limbs inside the pouch: say "only the dog's head and front paws show above the pouch rim".

### gta-lamp-ref-a — "DON'T show this to a GTA FAN" money-stack levitating lamp (part A, the hand demo)
- Concept / format: "DON'T show this to a [fan]" gift hook + jump-cut product demo. Product: magnetic levitating LED lamp shaped like a $100-bill brick (GTA money stack) on a black hexagon base. Buyer: gamers 16-35 and gift buyers (GF/mom shopping for a gamer).
- Hook (0-1.5 s): two hands slide the money brick onto the hex base, quick jump cuts at 0.23 / 0.83 / 1.13 s alternating the lamp lit blue and unlit; F1 neon sign + red orb lamp in a warm gaming-room bokeh behind. Caption "DON'T show this to a GTA FAN 🤫". Ice Cube "You Know How We Do It" (GTA-era West Coast rap) under it. Product is visible from frame 0.
- Beat sheet: 0-2.3 rapid jump cuts of placing/aligning the brick (lit/unlit flicker); 2.3-5.4 more jump cuts finding the float point, hands hover; 5.4-10.2 one long take: hands pull away, brick floats and glows white-cool, fingers poke near it to show nothing holds it.
- Pacing: 10 shots in 5.4 s (mean 1.0 s, shortest 0.23 s), then a 4.8 s held take. Motion peaks at 3.5 s and 5.0 s (hands moving), then near zero as it floats.
- Camera & look: handheld close, table level, shallow depth (background bokeh), warm red/orange practicals vs cool LED brick; saturated (115); real because of fingers, cable at the back of the base, slight jitter.
- People: only hands and a white-shirt torso. No faces, no emotion beats.
- Sound: rap song only, -15.3 LUFS (whisper picked up the lyric "you know how to do it"). No foley.
- Captions/CTA: one caption the whole video; handle on screen.
- WHY IT WORKS: (1) "DON'T show this to a GTA fan" = identity callout + reverse psychology; (2) the levitation is a visual "how?" that makes people watch to the float; (3) lit/unlit jump cuts create rhythm with the beat; (4) the brick is an in-game icon, instant recognition for the niche.
- PROMPTING TAKEAWAYS: this is mostly an editing trick; render one clean take of the hands placing and releasing the brick (start still with hands on the brick above the base, end still with the brick floating 2-3 cm above the base, hands gone) and build the jump cuts locally. Risk: AI makes the brick rest on the base; write "a visible gap of about 2 cm of air between the brick and the base, a soft glow under it" and check every frame. Keep the money-print texture and blue band consistent (attach the product still).

### gta-lamp-ref-b — same lamp, part B (dark-room glow + GTA gameplay setting)
- Concept / format: same ad, the "mood" half: lamp floating in a dark gaming room, then colour-changing (warm orange) in front of monitors playing GTA V. Likely the later portion of the same reel (starts on the floating white brick).
- Hook (0-1.5 s): floating white brick, finger taps the base area, caption as in A. At 1.73 s hard cut to a dark room: F1 neon + red orb, the brick glowing, rotating slowly on the base.
- Beat sheet: 0-1.73 bright desk float; 1.73-4.5 dark room, brick spins in place (levitation lamps rotate); 4.5-10 desk in front of 2 monitors showing GTA V street scenes, brick glows orange and spins, handheld orbit/push-in close to the brick (motion peak 8-9.5 s); caption "Link 🔗 in bio" from 4.5 s.
- Pacing: 3 shots, mean 3.3 s, long dwell shots for the mood.
- Camera & look: very dark (brightness 38) with extremely saturated orange (198), lamp as the key light, monitor glow; handheld orbit. Reads real: noisy dark footage, reflections on the desk, real game footage on the monitors.
- Sound: same rap song, -13.6 LUFS, flat.
- CTA: "Link 🔗 in bio".
- WHY IT WORKS: shows the product in its real use context (night gaming desk) and that it changes colour and rotates; GTA on screen ties the gift to the game without saying it.
- PROMPTING TAKEAWAYS: the slow rotation must be smooth and on its own axis, floating above a fixed base ("rotates slowly in place about one turn every 4 s, never moves sideways, never touches the base"); dark scene: "the lamp is the brightest object, room lit only by the lamp and the monitors". Risk: AI brightens dark scenes and invents text on the bill; use a dark still and protect with a gamma pass after.

### hold-the-product-stop-buying_walmart-candy_ref — "Stop buying chocolate" talking-head (AI UGC health creator)
- Concept / format: direct-to-camera "Stop buying X" myth-buster, product held up as a prop; UGC talking head in a store aisle. Category: health/nutrition content (account "Jayden Daily Health", Instagram labels it AI content). Buyer: health-curious 18-35.
- Hook (0-1.5 s): Hershey's bar held right up to the lens covering the lower frame, he says "Stop buying chocolate." (0-1.44 s) with a slight push toward the camera; candy aisle behind. Captions appear word by word in mixed sans + serif italic ("Stop buying *chocolate*").
- Beat sheet: 0-1.47 bar to camera + "Stop buying chocolate"; 1.47-3.97 flips the bar to the Nutrition Facts, points at it, "First ingredient in most milk chocolate bars"; 3.97-5.53 lowers the bar, "is sugar, not cocoa"; 5.53+ next line starts (clip cut).
- Pacing: 4 shots in 5.7 s (jump cuts between sentences, mean 1.4 s). Speech starts at 0.0 s, no dead air.
- Camera & look: selfie-style eye level, medium close-up, centred face, steady (shake 0.37), bright flat fluorescent store light, candy shelves sharp. Reads real: selfie framing, bar wrapper creases, natural speech gestures. AI tells are minor (very clean skin, perfect hair).
- People & emotion: one man, calm, confident, small eyebrow raises; emotion = authority, not excitement.
- Sound: voice with quiet music bed (speech-floor gap 14.9 dB, -14 LUFS, 8.4 onsets/s = fast speech). Lines: "Stop buying chocolate." 0-1.4; "First ingredient in most milk chocolate bars is sugar," 1.4-4.8; "not cocoa." 4.8-5.6.
- Captions/CTA: kinetic word-by-word captions with the key word in a serif italic; bio caption "Comment YES for more recipes".
- WHY IT WORKS: (1) a command ("Stop buying") + a famous brand in frame 0; (2) the speech starts on frame 0; (3) the proof (label) is shown on camera within 2 s; (4) captions make it work sound-off; (5) comment keyword CTA.
- PROMPTING TAKEAWAYS: format for a talking-head product ad: product within 20 cm of the lens at frame 0, first word at 0.0 s, line ≤1.5 s; jump cut every sentence (~1.5-2.5 s); speech ~3 words/s; WAN line sheet with word times; casual-authority voice, no hype. Risk: label text garbles in AI; keep the label close-ups short or composite a real label. Show that a fully AI talking head with clean lip sync can pass as UGC when the voice and caption pacing are tight.

### pov-hate-work-flip-figure_snoopy_ref — "POV: you hate work" Snoopy middle-finger figure (prank gift)
- Concept / format: POV caption + unbox + three "victims" pressing the figure and cracking up; reaction-montage gag gift. Product: Snoopy vinyl figure with sunglasses, press the head and the arms flip middle fingers. Buyer: adults 25-50 buying office/white-elephant gifts.
- Hook (0-1.5 s): POV hands on a lap open a clear zip bag; Snoopy in sunglasses with a grumpy look already visible through the plastic at frame 0; Christmas desk props (Snoopy doghouse, tree, US flag). Caption "POV: you hate work 😏🐾". Audio: original cartoon a-cappella song (starts ~0.1 s).
- Beat sheet: 0-3.0 unbox, figure pulled out and set on the desk (motion peak 1.5-2.5 s); 3.0-5.88 office man at keyboard, presses the head (~4.5 s), arms flip, he bursts into laughter, hand to chin (5.0-5.8); 5.88-9.08 kitchen: hand sets it down, mom in Christmas sweater presses it (~7.5), she and the teen crack up (8.3-9.0, teen covers mouth); 9.08-10.62 close-up product on a coffee table, hand presses the head, fingers flip, man behind laughs; caption "Check my profile if you need one 🤍🎁".
- Pacing: 4 shots, 2.6 s mean; each reaction take = setup 1 s → press → laugh peak ~1 s after the press.
- Camera & look: handheld phone, natural window light, warm cozy Christmas homes/office, moderate saturation (71), deep focus. Reads real: ordinary people, real laughs, imperfect framing, consistent product.
- People & emotion: 4 people + POV hands; the laughs are genuine and BIG (head back, mouth open, covering mouth), but the setup faces are neutral/busy. The contrast "bored at work → laughing" is the payoff.
- Sound: original song + laughter, -14.2 LUFS, true peak +1.8 (clipped), quiet share 3% (a silent first frame). No dialogue.
- Captions/CTA: "POV: you hate work 😏🐾" then "Check my profile if you need one 🤍🎁"; hashtags #giftideas #snoopy #funnyreels.
- WHY IT WORKS: (1) rude-but-cute product, the reveal is a laugh line; (2) three different relatable victims (office, family, friend) = social proof by reaction; (3) every take ends on a laugh, so the pacing is joke-joke-joke; (4) the final close-up shows the mechanism clearly for the buyer; (5) holiday decor makes it a timely gift.
- PROMPTING TAKEAWAYS: each reaction take needs start still (arms down) + end still (arms up, person laughing); write times "press at 1.2 s, arms flip by 1.4 s, laugh starts 1.6 s, head back by 2.2 s"; the arms must not be up before the press (check before/after the press frame). Laugh size: big, real (mouth open, eyes squeezed, hand to face) but short; setup faces neutral. Keep the figure the same size on every surface with a contact shadow.

### rain-slip-motion-ref-clean — BubbleBow "Cute & dry" rain slip + truck splash (cleaned driver; source is itself an AI ad)
- Concept / format: problem-first slapstick hook: girl in a pink Hello-Kitty set slips on a wet NYC sidewalk, a truck sends a wave of muddy water over her. Product: kawaii/pink raincoat-umbrella fashion (bubblebow.store). Buyer: girls 14-25, kawaii aesthetic. This file is a partially cleaned motion driver (UI blurred, but the IG handle/caption still visible in later frames).
- Hook (0-1.5 s): she walks fighting a pink umbrella in the rain (0-0.6), loses her footing, falls back flat on the pavement by ~1.0 s (motion 1.8-1.9 px in the first second). Product (her outfit/umbrella) visible at frame 0.
- Beat sheet: 0-0.7 walk + umbrella tug; 0.7-1.2 slip and fall; 1.5-2.0 sits stunned, the box truck approaches; 2.0-2.6 truck splash, brown wave covers her; 2.6-3.4 aftermath, sitting in muddy water.
- Pacing: one continuous 3.4 s shot, two energy peaks (fall 0.5 s, splash 2.5 s).
- Camera & look: locked, low wide street-level, flat grey overcast, low saturation (38), wet reflections. AI tells: physics too clean, splash looks CG, face consistent but doll-like.
- People & emotion: one girl; small-medium pained/startled expressions, open mouth on the splash.
- Sound: no audio track in this clean file.
- Captions/CTA: "Cute & dry 🌧️🎀 bubblebow.store" (irony: she is the opposite of dry).
- WHY IT WORKS: double misfortune (fall, then splash) = comedic escalation in 3 s; the pink outfit pops against the grey city; irony caption sets up the "solution" product.
- PROMPTING TAKEAWAYS: needs a start still (walking with umbrella) and a seated end still; write the fall path ("feet slide forward, she sits down hard on her bottom at 1.0 s, arms out, umbrella falls to her right") and the splash time ("truck passes at 2.0 s, muddy brown wave hits her at 2.2 s, water stays on the ground"). Risk: modest framing (short skirt + low camera can trip filters and look exploitative): use leggings/longer skirt and keep the camera at waist height.

### running-to-get-the-box_target_ref — "Boys are so hard to gift" (dad sprints to the laser-tag box)
- Concept / format: "running to get the box" retail hype hook (already in our hook library). Product: Neon Rivals at-home laser tag set (4 blasters + vests). Buyer: parents of boys 6-14, gift season.
- Hook (0-1.5 s): man in a grey flag-print hoodie and navy cap walks toward the camera down a Target toy aisle (0-0.5), spots the shelf and breaks into a run with a big "O" mouth (0.5-1.0), lunges at the shelf (1.0-1.5). Caption ""Boys are so hard to gift" 🔫😭" in quotes = sarcasm. Product boxes line the left shelf from frame 0; box pulled and shown at 2.0-3.3 s.
- Beat sheet: 0-0.5 walk; 0.5-1.4 sprint (motion 1.8-2.0 px); 1.4-2.0 grab; 2.0-3.3 holds the box to camera with a huge shocked grin, says "Oh wow!" (~2.0-2.6).
- Pacing: one 3.3 s take (cut at 3.3 is the end), all energy, peak at 1.0-1.5 s.
- Camera & look: handheld, eye level from the aisle end, follows him as he comes close; bright flat store light; sharp. Reads real: store clutter, shoppers far back, phone wobble (shake 1.32).
- People & emotion: one dad, BIG comedic excitement (overacted on purpose, cartoon "O" face, wide eyes).
- Sound: "original audio" = his voice + store/footsteps under a music-ish bed; -13.7 LUFS, LRA 20 (a quiet start then a loud "Oh wow!"), 10.5 onsets/s.
- Captions/CTA: sarcastic quote caption; no CTA in this cut.
- WHY IT WORKS: (1) a grown man sprinting in Target is absurd and funny; (2) the caption names the buyer's pain (boys are hard to gift) and the sprint answers it; (3) product shown big and bright at the end, glowing box art; (4) 3.3 s → high completion rate.
- PROMPTING TAKEAWAYS: measured numbers from our notes: run ≈3.4 steps/s, ~4 m in ~0.8 s; say "breaks into a sprint at 0.5 s"; give a mid-stride pose still; emotion here is intentionally big (the exception to "keep it small"); end still = box held at chest, front to camera, filling ~40% of frame width. Shelf realism rule: our product in one bay only.

### target-motion-ref-clean — cleaned driver of umbrella-ref-1 (Grinch umbrella)
- Not a separate reference: umbrella-ref-1 cropped to the picture with blurred patches over the UI icons and caption area. The first ~1.0 s is a frozen frame (motion 0.0) inherited from the screen recording. Use for motion only; trim the frozen first second or the remake starts with a static second. See umbrella-ref-1 for the analysis.

### umbrella-ref-1 — "Christmas Moms RUN to Target…" (Grinch wraparound umbrella)
- Concept / format: shocked-mom retail discovery + point-and-pan to the product on the shelf. Product: Grinch "wraparound umbrella" (bubble umbrella with clear curtain) in a Grinch gift box. Buyer: moms 25-45, Christmas/Grinch fans.
- Hook (0-1.5 s): screen recording opens on a FROZEN 1.0 s frame (silent) of a crouching woman with hand over mouth and the other hand pointing at the shelf, wide shocked eyes; motion starts ~1.0 s. Caption "Christmas Moms RUN to Target… 😱🎄☔". Sound: "You're a Mean One, Mr. Grinch" (Thurl Ravenscroft) from ~1.0 s.
- Beat sheet: 0-1.0 frozen (recording artefact); 1.0-2.4 she holds the gasp, small head bob, grin grows behind the hand; 2.47 cut, pointing harder; 2.8-3.1 whip-pan along her pointing arm to the shelf (motion peak 4.2 px at 2.5-3.0); 3.13-4.23 Grinch boxes close, camera drifts down the box art ("A little mischief. A lot of cover.").
- Pacing: 4 shots in 4.2 s; product reveal at ~3.0 s; the whip-pan is the energy spike.
- Camera & look: handheld, low (crouched with her), store toy aisle, flat light, real phone softness and motion blur.
- People & emotion: one mom, big-but-real surprise (hand over mouth, eyes wide, smile behind fingers). Held long, not theatrical acting.
- Sound: licensed Grinch song only; -15.2 LUFS; silent first second.
- Captions/CTA: "Link in bio ☔", search chip "Grinch umbrella Target".
- WHY IT WORKS: the face holds you 2 s, the point creates curiosity ("what is she pointing at?"), the pan pays it off; Grinch IP + song = instant holiday recognition; Target-shelf placement implies a real retail product.
- PROMPTING TAKEAWAYS: start still = crouched, hand over mouth, index finger pointing right toward the shelf; the pan must follow the arm direction to the RIGHT and land on our box at ~0.5 s of pan; the box close-up needs its own still (box art readable). Trim the frozen first second from any driver. Risk: Genjutsu copies the Grinch box shape onto ours.

### umbrella-ref-2 — "If you are a NFL mom you NEED this…" (Costco cart-POV reach for the box)
- Concept / format: cart-POV "reach for the box" (already in our hook library), product: NFL team bubble umbrella (Umbri.dry). Buyer: NFL moms.
- Hook (0-1.5 s): from inside a Costco cart (red rail + child's head at bottom), a woman in a camel trench and red scarf stretches to a high shelf of identical umbrella boxes (0-0.6), pulls one down (0.6-1.2), turns with it. Caption "If you are a NFL mom you NEED this… 🤫🏈". Song: Alex Warren "Ordinary".
- Beat sheet: 0-0.6 reach; 0.6-1.2 pull box; 1.2-1.9 jog to the cart holding the box at chest, big smile; 1.9-2.45 pushes the box toward the lens (product fills the right side).
- Pacing: one 2.45 s take, motion rises steadily to the end (0.2→0.8 px).
- Camera & look: locked handheld in the cart, Costco warehouse fluorescents, Christmas garland on racks, shoppers far back; slightly soft phone footage.
- People & emotion: one woman, warm genuine smile growing, small laugh at the end; casual.
- Sound: song only, -15.2 LUFS, flat (gap 3.3 dB).
- Captions/CTA: bio "If you want one. Comment "umbrella"…" + search chip "NFL fan umbrella".
- WHY IT WORKS: (1) the identity callout "NFL mom" + "NEED"; (2) a wall of boxes = popular/sold-in-stores social proof; (3) the box is pushed into the lens, ending on the product; (4) 2.5 s, loops cleanly.
- PROMPTING TAKEAWAYS: our measured notes apply (reach at a comfortable eye-level shelf, 3.4 steps/s jog, smile from ~2.5 s of a 4 s version); cart rail must stay at the bottom edge; end still with the box filling the right half and her face top right.

---

## Batch patterns
- All 10 items are competitor/viral references (two are cleaned driver copies of references); none are our own renders. Two sources are AI-made ads themselves (Hershey talking head, BubbleBow slip), proving AI UGC can go viral when pacing and captions are tight.
- Hook types: (a) identity callout + reverse psychology ("DON'T show this to a GTA fan", "If you are a NFL mom you NEED this", "Dog Moms don't walk RUN to Target", "Christmas Moms RUN to Target") — 5 of 8 unique refs; (b) command/myth ("Stop buying chocolate"); (c) POV joke ("POV: you hate work"); (d) slapstick problem (rain slip).
- Store credibility: 5 of 8 unique refs are set in or open in a big-box store (Target ×3, Costco, Walmart-style aisle). "RUN to Target" is a repeat formula.
- Product visible from frame 0 in 7 of 8 (in hand, on shelf, or in the bag); the "payoff" reveal/demo lands at 2.0-3.0 s (dog hoodie 2.5, laser tag 2.0, Grinch 3.0, Costco box 1.9, Snoopy flip 4.5 in the first reaction).
- Length: short hooks 2.5-4.2 s (single take or 2-4 shots), full ads 10-13 s. Mean shot length 1.0-2.7 s; reaction/lifestyle shots 1.4-3.2 s; jump-cut demos go down to 0.2-0.3 s.
- Energy curve: motion peaks almost always in the first 1-3 s (sprint, whip-pan, fall, unbox) at 1.8-4.2 px/frame, then drops to ~0.2-0.6 px for the product showcase.
- The whip-pan along a gaze/point to the product is a recurring transition (dog hoodie 1.5-2.5 s, Grinch 2.8-3.1 s).
- Emotion size: hooks use BIG surprise faces (open-mouth "O", hand over mouth, sprinting) but held/real; showcase and setup shots are calm and small; payoff laughs are big and short (Snoopy). Rule: big emotion only on the hook beat and the payoff beat.
- Sound: 7 of 9 audio tracks are a licensed/trending song with no voice (Be My Baby, Ice Cube, Grinch song, Alex Warren). Only 2 use speech (talking head; "Oh wow!"). Loudness clusters at -13.6 to -15.3 LUFS, LRA 1-3 (flat, compressed), several true peaks above 0 dBTP (clipped). Character foley is almost never audible in these refs.
- Captions: 1-line top-third caption with 1-3 emojis on every ref; a caption swap marks the twist or the CTA (dog hoodie, Snoopy). Kinetic word-by-word captions on the talking head.
- CTA: comment-keyword ("Comment "dog"", "Comment "umbrella"", "Comment YES") in 4 refs; "Link in bio"/"Check my profile" in 3.
- Realism cues: handheld shake 0.3-1.3 px (higher on run/pan shots, ~2.5 on the whip-pan), natural mixed lighting per location, store clutter, real hands, motion blur on fast moves, ordinary non-glam faces; saturation ~55-75 for daylight/store footage (only the neon lamp ad goes to 115-200).
- Multi-variant showcase (4 colours × 4 dogs; 3 victims for Snoopy) is used to widen who sees themselves in the ad.
- Screen-recorded refs can contain frozen frames (umbrella-ref-1 first 1.0 s) and silent starts: trim before using as a driver.
